#include "net.h"
#include <WiFi.h>
#include <WebServer.h>
#include <WebSocketsServer.h>
#include <Update.h>
#include "anim.h"
#include "app.h"
#include "config.h"
#include "web_page.h"  // gerado por scripts/prebuild.py a partir de web/index.html

namespace net {
namespace {
WebServer http(80);
WebSocketsServer ws(81);
volatile uint32_t otaDone = 0, otaTotal = 0;
bool otaRejected = false;

// ---------------- WebSocket: envio de imagem/animação ----------------
// Protocolo: "BEGIN:escala,quadros" -> ready; para cada quadro "F:atraso_ms" + bytes -> ack; "END" -> done.
void wsSend(uint8_t num, const char *type, const char *reason = nullptr) {
  char b[64];
  if (reason) snprintf(b, sizeof(b), "{\"type\":\"%s\",\"reason\":\"%s\"}", type, reason);
  else snprintf(b, sizeof(b), "{\"type\":\"%s\"}", type);
  ws.sendTXT(num, b);
}

void failRx(uint8_t num, const char *reason) {
  wsSend(num, "error", reason);
  anim::rxAbort(num);
  app::busy = false;
  app::setMode(Mode::Eye);  // a anterior já foi apagada
}

void onText(uint8_t num, const char *msg) {
  unsigned a = 0, b = 0;
  if (sscanf(msg, "BEGIN:%u,%u", &a, &b) == 2) {
    if (app::mode == Mode::Update) return wsSend(num, "error", "busy");
    if (const char *err = anim::rxBegin(num, a, b)) return wsSend(num, "error", err);
    app::busy = true;
    app::setMode(Mode::Recv);
    wsSend(num, "ready");
  } else if (sscanf(msg, "F:%u", &a) == 1) {
    if (const char *err = anim::rxFrame(num, a)) failRx(num, err);
  } else if (strcmp(msg, "END") == 0) {
    if (const char *err = anim::rxEnd(num)) return failRx(num, err);
    app::busy = false;
    app::setMode(Mode::Play);
    wsSend(num, "done");
  }
}

void onWsEvent(uint8_t num, WStype_t type, uint8_t *payload, size_t length) {
  switch (type) {
    case WStype_CONNECTED:
      wsSend(num, "hello");
      break;
    case WStype_DISCONNECTED:
      if (anim::receiving()) {
        anim::rxAbort(num);
        if (!anim::receiving()) {
          app::busy = false;
          app::setMode(Mode::Eye);
        }
      }
      break;
    case WStype_TEXT: {
      char msg[40];
      size_t n = length < sizeof(msg) - 1 ? length : sizeof(msg) - 1;
      memcpy(msg, payload, n);
      msg[n] = '\0';
      onText(num, msg);
      break;
    }
    case WStype_BIN: {
      bool frameDone = false;
      if (const char *err = anim::rxData(num, payload, length, &frameDone)) return failRx(num, err);
      if (frameDone) {
        char b[32];
        snprintf(b, sizeof(b), "{\"type\":\"ack\",\"n\":%u}", anim::rxDone());
        ws.sendTXT(num, b);
      }
      break;
    }
    default:
      break;
  }
}

// ---------------- HTTP ----------------
void handleRoot() {
  http.sendHeader("Content-Encoding", "gzip");
  http.sendHeader("Cache-Control", "no-cache");
  http.send_P(200, "text/html; charset=utf-8", (const char *)kIndexHtmlGz, sizeof(kIndexHtmlGz));
}

void handleStatus() {
  static const char *names[] = {"eye", "play", "recv", "update"};
  char json[200];
  snprintf(json, sizeof(json),
           "{\"cap\":%lu,\"mode\":\"%s\",\"frames\":%u,\"bri\":%u,\"inv\":%d,\"heap\":%lu,\"up\":%lu,\"fw\":\"%s\"}",
           (unsigned long)anim::capacity(), names[(uint8_t)app::mode], anim::frames(), app::brightness,
           app::invert ? 1 : 0, (unsigned long)ESP.getFreeHeap(), (unsigned long)(millis() / 1000), __DATE__);
  http.send(200, "application/json", json);
}

void handleEye() {
  if (app::busy) return http.send(409, "text/plain", "busy");
  anim::erase();
  app::setMode(Mode::Eye);
  http.send(200, "text/plain", "ok");
}

void handleBrightness() {
  int v = http.arg("v").toInt();
  app::brightness = v < 10 ? 10 : v > 255 ? 255 : v;
  app::brightnessDirty = true;
  if (http.hasArg("save")) app::prefs.putUChar("bri", app::brightness);
  http.send(200, "text/plain", "ok");
}

void handleInvert() {
  app::invert = http.arg("v").toInt() != 0;
  app::invertDirty = true;
  app::prefs.putBool("inv", app::invert);
  http.send(200, "text/plain", "ok");
}

// ---------------- Atualização de firmware (OTA) ----------------
// A página manda o firmware.bin para POST /update?size=N; grava no outro slot e reinicia.
void handleUpdateUpload() {
  HTTPUpload &up = http.upload();
  if (up.status == UPLOAD_FILE_START) {
    otaRejected = app::busy;
    if (otaRejected) return;
    app::busy = true;
    otaDone = 0;
    otaTotal = http.arg("size").toInt();
    app::setMode(Mode::Update);
    logf("ota: %lu bytes\n", (unsigned long)otaTotal);
    if (!Update.begin(UPDATE_SIZE_UNKNOWN)) logf("ota: begin falhou\n");
  } else if (otaRejected) {
    return;
  } else if (up.status == UPLOAD_FILE_WRITE) {
    if (Update.write(up.buf, up.currentSize) == up.currentSize) otaDone = otaDone + up.currentSize;
  } else if (up.status == UPLOAD_FILE_END) {
    Update.end(true);
  } else if (up.status == UPLOAD_FILE_ABORTED) {
    Update.abort();
  }
}

void handleUpdateDone() {
  if (otaRejected) return http.send(409, "text/plain", "busy");
  const bool ok = !Update.hasError() && Update.isFinished();
  http.sendHeader("Connection", "close");
  http.send(ok ? 200 : 500, "text/plain", ok ? "ok" : Update.errorString());
  if (ok) {
    logf("ota: ok, reiniciando\n");
    delay(500);
    ESP.restart();
  }
  app::busy = false;
  app::setMode(Mode::Play);  // volta ao que estava (ou ao olho)
}

// A rede roda numa tarefa própria: a página continua no ar mesmo se a tela travar.
void networkTask(void *) {
  for (;;) {
    http.handleClient();
    ws.loop();
    vTaskDelay(1);
  }
}
}  // namespace

void begin() {
  WiFi.persistent(false);
  WiFi.mode(WIFI_AP);
  WiFi.softAPConfig(IPAddress(192, 168, 4, 1), IPAddress(192, 168, 4, 1), IPAddress(255, 255, 255, 0));
  app::apReady = WiFi.softAP(KEYCHAN_AP_SSID, KEYCHAN_AP_PASS, 1, 0, 2);
  WiFi.setTxPower(KEYCHAN_AP_POWER);
  logf(app::apReady ? "wifi ok\n" : "wifi falhou\n");

  http.on("/", handleRoot);
  http.on("/status", handleStatus);
  http.on("/eye", handleEye);
  http.on("/bri", handleBrightness);
  http.on("/inv", handleInvert);
  http.on("/update", HTTP_POST, handleUpdateDone, handleUpdateUpload);
  http.onNotFound([] { http.send(404, "text/plain", "404"); });
  http.begin();
  ws.onEvent(onWsEvent);
  ws.begin();
  xTaskCreate(networkTask, "net", 8192, nullptr, 2, nullptr);
}

uint32_t updateDone() { return otaDone; }
uint32_t updateTotal() { return otaTotal; }
}  // namespace net
