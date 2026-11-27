// keychan: ESP32-C3 Super Mini + tela ST7789 240x280.
// Rede WiFi própria, página em http://192.168.4.1, imagem/animação na flash.
// Regra: só o loop() desenha; a tarefa de rede só muda as variáveis de estado.
#include <Arduino.h>
#include <Adafruit_ST7789.h>
#include <Preferences.h>
#include <SPI.h>
#include <Update.h>
#include <WebServer.h>
#include <WebSocketsServer.h>
#include <WiFi.h>
#include <driver/gpio.h>
#include <esp_partition.h>
#include <esp_sleep.h>
#include "config.h"
#include "web_page.h"  // gerado por scripts/prebuild.py

// ---------------- estado ----------------
enum class Mode : uint8_t { Eye, Play, Recv, Update };
volatile Mode mode = Mode::Eye;
volatile bool modeDirty = true, briDirty = true, invDirty = false, busy = false;
volatile uint8_t bri = BRIGHTNESS_DEFAULT;
volatile bool inv = KEYCHAN_INVERT;
volatile uint32_t otaDone = 0, otaTotal = 0;
bool apReady = false, otaRejected = false;
void setMode(Mode m) { mode = m; modeDirty = true; }

Preferences prefs;
Adafruit_ST7789 tft(&SPI, PIN_TFT_CS, PIN_TFT_DC, PIN_TFT_RST);
WebServer http(80);
WebSocketsServer ws(81);

// ---------------- tela ----------------
constexpr uint16_t LILAC = 0x9B7F, GRAY = 0x7BEF;
constexpr int16_t EYE_X = SCREEN_W / 2, EYE_Y = 190, EYE_R = 48;
bool eyeClosed = false;
uint32_t nextBlink = 0, lastDone = UINT32_MAX;

void centered(const char *s, int16_t cy, uint8_t size, uint16_t color) {
  int16_t x1, y1;
  uint16_t w, h;
  tft.setTextSize(size);
  tft.getTextBounds(s, 0, 0, &x1, &y1, &w, &h);
  tft.setCursor((SCREEN_W - (int16_t)w) / 2 - x1, cy - (int16_t)h / 2 - y1);
  tft.setTextColor(color);
  tft.print(s);
}

void drawEye(bool closed) {
  tft.fillRect(EYE_X - EYE_R - 2, EYE_Y - EYE_R - 2, 2 * EYE_R + 5, 2 * EYE_R + 5, ST77XX_BLACK);
  if (closed) {
    for (int8_t d = 0; d < 3; d++) {
      tft.drawLine(EYE_X - EYE_R, EYE_Y - 1 + d, EYE_X, EYE_Y + 3 + d, ST77XX_WHITE);
      tft.drawLine(EYE_X, EYE_Y + 3 + d, EYE_X + EYE_R, EYE_Y - 1 + d, ST77XX_WHITE);
    }
    return;
  }
  tft.fillCircle(EYE_X, EYE_Y, EYE_R, ST77XX_WHITE);
  tft.fillCircle(EYE_X, EYE_Y, EYE_R * 52 / 100, LILAC);
  tft.fillCircle(EYE_X, EYE_Y, EYE_R * 24 / 100, ST77XX_BLACK);
  tft.fillCircle(EYE_X - EYE_R / 6, EYE_Y - EYE_R / 6, EYE_R / 8, ST77XX_WHITE);
}

void showIdle() {
  tft.fillScreen(ST77XX_BLACK);
  if (apReady) {
    centered("WiFi: " KEYCHAN_AP_SSID, 20, 1, ST77XX_GREEN);
    centered("192.168.4.1", 46, 2, ST77XX_WHITE);
    centered("senha: " KEYCHAN_AP_PASS, 70, 1, GRAY);
  } else {
    centered("WiFi falhou", 20, 1, ST77XX_RED);
  }
  drawEye(eyeClosed = false);
  nextBlink = millis() + 2200;
}

void showProgress(const char *title) {
  tft.fillScreen(ST77XX_BLACK);
  centered(title, 116, 2, ST77XX_WHITE);
  tft.drawRoundRect(20, 136, SCREEN_W - 40, 14, 7, GRAY);
  lastDone = UINT32_MAX;
}

void updateProgress(uint32_t done, uint32_t total, const char *unit) {
  if (done == lastDone) return;
  lastDone = done;
  if (total) {
    const int16_t w = (int32_t)(SCREEN_W - 44) * min(done, total) / total;
    if (w > 0) tft.fillRoundRect(22, 138, w, 10, 5, LILAC);
  }
  char s[32];
  snprintf(s, sizeof(s), "%lu/%lu %s", (unsigned long)done, (unsigned long)total, unit);
  tft.fillRect(0, 158, SCREEN_W, 12, ST77XX_BLACK);
  centered(s, 164, 1, GRAY);
}

// ---------------- imagem/animação na partição "anim" ----------------
// 1º setor = cabeçalho; depois os quadros em RGB565 big-endian.
// Escala 1 = 240x280; escala 2 = 120x140 ampliado 2x (4x mais quadros).
constexpr uint32_t SECTOR = 4096, MAGIC = 0x3241434B;  // "KCA2"
constexpr uint16_t MAX_FRAMES = 512;
struct Header {
  uint32_t magic;
  uint8_t scale, reserved;
  uint16_t count;
  uint32_t frameBytes;
  uint16_t delays[MAX_FRAMES];
};
static_assert(sizeof(Header) <= SECTOR, "cabeçalho maior que um setor");
constexpr size_t HEAD = offsetof(Header, delays);

const esp_partition_t *part = nullptr;
Header rx, play;                       // rx: tarefa de rede; play: loop
volatile int rxClient = -1;
volatile uint16_t rxCount = 0, playing = 0;
uint32_t rxLeft = 0, rxOff = 0, rxErased = 0, nextAt = 0;
uint16_t idx = 0;
alignas(4) uint8_t buf[4800];
uint16_t line[SCREEN_W];

uint32_t frameBytes(uint8_t s) { return (uint32_t)(SCREEN_W / s) * (SCREEN_H / s) * 2; }
uint32_t capacity() { return part ? part->size - SECTOR : 0; }
void eraseAnim() { if (part) esp_partition_erase_range(part, 0, SECTOR); }

bool loadAnim() {
  playing = 0;
  if (!part) return false;
  esp_partition_read(part, 0, &play, HEAD);
  if (play.magic != MAGIC || (play.scale != 1 && play.scale != 2) || !play.count || play.count > MAX_FRAMES ||
      play.frameBytes != frameBytes(play.scale) || SECTOR + (uint32_t)play.count * play.frameBytes > part->size)
    return false;
  esp_partition_read(part, HEAD, play.delays, play.count * 2);
  playing = play.count;
  idx = 0;
  nextAt = millis();
  return true;
}

void drawFrame(uint16_t i) {
  const uint32_t base = SECTOR + (uint32_t)i * play.frameBytes;
  tft.startWrite();
  tft.setAddrWindow(0, 0, SCREEN_W, SCREEN_H);
  if (play.scale == 1) {
    for (uint32_t done = 0; done < play.frameBytes; done += sizeof(buf)) {
      const uint32_t n = min<uint32_t>(sizeof(buf), play.frameBytes - done);
      esp_partition_read(part, base + done, buf, n);
      tft.writePixels((uint16_t *)buf, n / 2, true, true);
    }
  } else {
    constexpr uint16_t sw = SCREEN_W / 2, rowBytes = sw * 2, rowsPer = sizeof(buf) / rowBytes;
    for (uint16_t row = 0; row < SCREEN_H / 2; row += rowsPer) {
      const uint16_t r = min<uint16_t>(rowsPer, SCREEN_H / 2 - row);
      esp_partition_read(part, base + (uint32_t)row * rowBytes, buf, (uint32_t)r * rowBytes);
      for (uint16_t j = 0; j < r; j++) {
        const uint16_t *src = (const uint16_t *)(buf + j * rowBytes);
        for (uint16_t x = 0; x < sw; x++) line[2 * x] = line[2 * x + 1] = src[x];
        tft.writePixels(line, SCREEN_W, true, true);
        tft.writePixels(line, SCREEN_W, true, true);
      }
    }
  }
  tft.endWrite();
}

void serviceAnim(uint32_t now) {
  if (!playing || (int32_t)(now - nextAt) < 0) return;
  drawFrame(idx);
  if (play.count == 1) { nextAt = now + 0x7FFFFFFF; return; }  // imagem parada
  nextAt += play.delays[idx];
  if ((int32_t)(millis() - nextAt) > 500) nextAt = millis();
  if (++idx >= play.count) idx = 0;
}

// ---------------- WebSocket: "BEGIN:escala,quadros" -> ready; "F:atraso" + bytes -> ack; "END" -> done ----------------
void wsSend(uint8_t num, const char *type, const char *reason = nullptr) {
  char b[64];
  snprintf(b, sizeof(b), reason ? "{\"type\":\"%s\",\"reason\":\"%s\"}" : "{\"type\":\"%s\"}", type, reason);
  ws.sendTXT(num, b);
}

void rxStop() { rxClient = -1; rxLeft = 0; busy = false; }

void failRx(uint8_t num, const char *reason) {
  wsSend(num, "error", reason);
  rxStop();
  setMode(Mode::Eye);  // a anterior já foi apagada
}

void onText(uint8_t num, const char *msg) {
  unsigned a = 0, b = 0;
  if (sscanf(msg, "BEGIN:%u,%u", &a, &b) == 2) {
    if (mode == Mode::Update || (rxClient >= 0 && rxClient != num)) return wsSend(num, "error", "busy");
    if ((a != 1 && a != 2) || b < 1 || b > MAX_FRAMES) return wsSend(num, "error", "args");
    if (!part || SECTOR + b * frameBytes(a) > part->size) return wsSend(num, "error", "space");
    memset(&rx, 0, sizeof(rx));
    rx.scale = a, rx.count = b, rx.frameBytes = frameBytes(a);
    rxLeft = 0;
    rxCount = 0;
    rxOff = rxErased = SECTOR;
    rxClient = num;
    eraseAnim();  // se o envio cair no meio, volta ao olho
    busy = true;
    setMode(Mode::Recv);
    wsSend(num, "ready");
  } else if (sscanf(msg, "F:%u", &a) == 1) {
    if (num != rxClient || rxLeft || rxCount >= rx.count) return failRx(num, "seq");
    rx.delays[rxCount] = constrain(a, 20u, 60000u);
    rxLeft = rx.frameBytes;
  } else if (!strcmp(msg, "END")) {
    if (num != rxClient || rxLeft || rxCount != rx.count) return failRx(num, "seq");
    rx.magic = MAGIC;
    esp_partition_write(part, 0, &rx, HEAD + rx.count * 2);  // cabeçalho por último
    rxStop();
    setMode(Mode::Play);
    wsSend(num, "done");
  }
}

void onData(uint8_t num, const uint8_t *data, size_t len) {
  if (num != rxClient || !rxLeft) return;
  len = min<size_t>(len, rxLeft);
  while (rxErased < rxOff + len) {  // apaga à frente (64 KB quando dá)
    const uint32_t step = (rxErased % 0x10000 == 0 && rxErased + 0x10000 <= part->size) ? 0x10000 : SECTOR;
    if (esp_partition_erase_range(part, rxErased, step) != ESP_OK) return failRx(num, "flash");
    rxErased += step;
  }
  if (esp_partition_write(part, rxOff, data, len) != ESP_OK) return failRx(num, "flash");
  rxOff += len;
  if ((rxLeft -= len)) return;
  rxCount = rxCount + 1;
  char b[32];
  snprintf(b, sizeof(b), "{\"type\":\"ack\",\"n\":%u}", rxCount);
  ws.sendTXT(num, b);
}

void onWs(uint8_t num, WStype_t type, uint8_t *payload, size_t len) {
  if (type == WStype_CONNECTED) wsSend(num, "hello");
  else if (type == WStype_DISCONNECTED && num == rxClient) { rxStop(); setMode(Mode::Eye); }
  else if (type == WStype_BIN) onData(num, payload, len);
  else if (type == WStype_TEXT) {
    char msg[40];
    len = min(len, sizeof(msg) - 1);
    memcpy(msg, payload, len);
    msg[len] = 0;
    onText(num, msg);
  }
}

// ---------------- HTTP ----------------
void ok() { http.send(200, "text/plain", "ok"); }

void handleStatus() {
  static const char *names[] = {"eye", "play", "recv", "update"};
  char j[160];
  snprintf(j, sizeof(j), "{\"cap\":%lu,\"mode\":\"%s\",\"frames\":%u,\"bri\":%u,\"inv\":%d,\"fw\":\"%s\"}",
           (unsigned long)capacity(), names[(uint8_t)mode], playing, bri, inv, __DATE__);
  http.send(200, "application/json", j);
}

void handleUpload() {  // POST /update?size=N: grava no outro slot
  HTTPUpload &up = http.upload();
  if (up.status == UPLOAD_FILE_START) {
    if ((otaRejected = busy)) return;
    busy = true;
    otaDone = 0;
    otaTotal = http.arg("size").toInt();
    setMode(Mode::Update);
    Update.begin(UPDATE_SIZE_UNKNOWN);
  } else if (otaRejected) {
  } else if (up.status == UPLOAD_FILE_WRITE) {
    if (Update.write(up.buf, up.currentSize) == up.currentSize) otaDone = otaDone + up.currentSize;
  } else if (up.status == UPLOAD_FILE_END) {
    Update.end(true);
  } else if (up.status == UPLOAD_FILE_ABORTED) {
    Update.abort();
  }
}

void handleUpdate() {
  if (otaRejected) return http.send(409, "text/plain", "busy");
  const bool good = !Update.hasError() && Update.isFinished();
  http.sendHeader("Connection", "close");
  http.send(good ? 200 : 500, "text/plain", good ? "ok" : Update.errorString());
  if (good) { delay(500); ESP.restart(); }
  busy = false;
  setMode(Mode::Play);
}

void netTask(void *) {  // tarefa própria: a página funciona mesmo se a tela travar
  for (;;) { http.handleClient(); ws.loop(); vTaskDelay(1); }
}

void netBegin() {
  WiFi.persistent(false);
  WiFi.mode(WIFI_AP);
  WiFi.softAPConfig(IPAddress(192, 168, 4, 1), IPAddress(192, 168, 4, 1), IPAddress(255, 255, 255, 0));
  apReady = WiFi.softAP(KEYCHAN_AP_SSID, KEYCHAN_AP_PASS, 1, 0, 2);
  WiFi.setTxPower(KEYCHAN_AP_POWER);
  http.on("/", [] {
    http.sendHeader("Content-Encoding", "gzip");
    http.sendHeader("Cache-Control", "no-cache");
    http.send_P(200, "text/html; charset=utf-8", (const char *)kIndexHtmlGz, sizeof(kIndexHtmlGz));
  });
  http.on("/status", handleStatus);
  http.on("/eye", [] {
    if (busy) return http.send(409, "text/plain", "busy");
    eraseAnim();
    setMode(Mode::Eye);
    ok();
  });
  http.on("/bri", [] {
    bri = constrain(http.arg("v").toInt(), 10, 255);
    briDirty = true;
    if (http.hasArg("save")) prefs.putUChar("bri", bri);
    ok();
  });
  http.on("/inv", [] {
    inv = http.arg("v").toInt() != 0;
    invDirty = true;
    prefs.putBool("inv", inv);
    ok();
  });
  http.on("/update", HTTP_POST, handleUpdate, handleUpload);
  http.begin();
  ws.onEvent(onWs);
  ws.begin();
  xTaskCreate(netTask, "net", 8192, nullptr, 2, nullptr);
}

// ---------------- botão (segurar = dormir, apertar = acordar) ----------------
bool armed = false;  // o aperto que acordou não conta
uint32_t downAt = 0;

void sleepNow() {
  tft.fillScreen(ST77XX_BLACK);
  centered("Desligando...", SCREEN_H / 2, 2, GRAY);
  delay(400);
  tft.enableSleep(true);
  WiFi.mode(WIFI_OFF);
  digitalWrite(PIN_LED, HIGH);
  ledcDetach(PIN_TFT_BL);  // luz de fundo presa em LOW durante o sono
  pinMode(PIN_TFT_BL, OUTPUT);
  digitalWrite(PIN_TFT_BL, LOW);
  gpio_hold_en((gpio_num_t)PIN_TFT_BL);
  gpio_deep_sleep_hold_en();
  while (digitalRead(PIN_BTN) == LOW) delay(10);
  delay(50);
  gpio_pullup_en((gpio_num_t)PIN_BTN);
  gpio_pulldown_dis((gpio_num_t)PIN_BTN);
  esp_deep_sleep_enable_gpio_wakeup(1ULL << PIN_BTN, ESP_GPIO_WAKEUP_GPIO_LOW);
  esp_deep_sleep_start();
}

void servicePower(uint32_t now) {
  digitalWrite(PIN_LED, apReady || ((now / 120) & 1) ? LOW : HIGH);  // aceso = rede no ar; piscando = falha
  if (digitalRead(PIN_BTN) != LOW) { armed = true; downAt = 0; return; }
  if (!armed) return;
  if (!downAt) downAt = now;
  if (now - downAt >= HOLD_OFF_MS && !busy) sleepNow();
}

// ---------------- setup / loop ----------------
void setup() {
  gpio_deep_sleep_hold_dis();
  gpio_hold_dis((gpio_num_t)PIN_TFT_BL);
  pinMode(PIN_BTN, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, HIGH);
  prefs.begin("keychan", false);
  bri = prefs.getUChar("bri", BRIGHTNESS_DEFAULT);
  inv = prefs.getBool("inv", KEYCHAN_INVERT);
  part = esp_partition_find_first(ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_ANY, "anim");
  netBegin();
  ledcAttach(PIN_TFT_BL, 5000, 8);
  ledcWrite(PIN_TFT_BL, 0);  // apagada até o primeiro desenho
  SPI.begin(PIN_TFT_SCLK, -1, PIN_TFT_MOSI, -1);
  tft.init(SCREEN_W, SCREEN_H);
  tft.setSPISpeed(KEYCHAN_SPI_HZ);
  tft.setRotation(KEYCHAN_ROTATION);
  tft.invertDisplay(inv);
  if (mode == Mode::Eye) setMode(Mode::Play);  // volta ao que estava salvo
}

void loop() {
  const uint32_t now = millis();
  servicePower(now);
  if (invDirty) { invDirty = false; tft.invertDisplay(inv); }
  if (modeDirty) {
    modeDirty = false;
    if (mode == Mode::Recv) showProgress("Recebendo...");
    else if (mode == Mode::Update) showProgress("Atualizando...");
    else if (mode == Mode::Eye || !loadAnim()) { mode = Mode::Eye; showIdle(); }
  }
  if (briDirty) { briDirty = false; ledcWrite(PIN_TFT_BL, bri); }  // depois do 1º desenho

  if (mode == Mode::Eye && (int32_t)(now - nextBlink) >= 0) {
    drawEye(eyeClosed = !eyeClosed);
    nextBlink = now + (eyeClosed ? 140 : 2200 + random(0, 1500));
  } else if (mode == Mode::Play) serviceAnim(now);
  else if (mode == Mode::Recv) updateProgress(rxCount, rx.count, "quadros");
  else if (mode == Mode::Update) updateProgress(otaDone / 1024, otaTotal / 1024, "KB");
  delay(1);
}
