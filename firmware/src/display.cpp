#include "display.h"
#include <SPI.h>
#include <Adafruit_GFX.h>
#include "app.h"
#include "config.h"

namespace display {
namespace {
Adafruit_ST7789 tft(&SPI, PIN_TFT_CS, PIN_TFT_DC, PIN_TFT_RST);

constexpr uint16_t LILAC = 0x9B7F, GRAY = 0x7BEF, DARK = 0x39E7;
constexpr int16_t EYE_X = SCREEN_W / 2, EYE_Y = 190, EYE_R = 48;
constexpr uint32_t BLINK_OPEN_MS = 2200, BLINK_CLOSED_MS = 140;

bool eyeClosed = false;
uint32_t nextBlink = 0;
uint32_t lastDone = UINT32_MAX;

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
}  // namespace

void begin() {
  ledcAttach(PIN_TFT_BL, 5000, 8);
  ledcWrite(PIN_TFT_BL, 0);  // apagada até o primeiro desenho
  SPI.begin(PIN_TFT_SCLK, -1, PIN_TFT_MOSI, -1);
  tft.init(SCREEN_W, SCREEN_H);
  tft.setSPISpeed(KEYCHAN_SPI_HZ);
  tft.setRotation(KEYCHAN_ROTATION);
  tft.invertDisplay(app::invert);
}

Adafruit_ST7789 &panel() { return tft; }
void setBacklight(uint8_t level) { ledcWrite(PIN_TFT_BL, level); }
void setInvert(bool on) { tft.invertDisplay(on); }

void showIdle() {
  tft.fillScreen(ST77XX_BLACK);
  const uint16_t c = app::apReady ? ST77XX_GREEN : ST77XX_RED;
  tft.fillCircle(14, 16, 5, c);
  tft.setTextSize(1);
  tft.setTextColor(c);
  tft.setCursor(26, 12);
  if (app::apReady) {
    tft.print("WiFi: " KEYCHAN_AP_SSID);
    centered("192.168.4.1", 46, 2, ST77XX_WHITE);
    centered("senha: " KEYCHAN_AP_PASS, 70, 1, GRAY);
  } else {
    tft.print("WiFi falhou");
  }
  tft.drawFastHLine(20, 92, SCREEN_W - 40, DARK);
  drawEye(false);
  eyeClosed = false;
  nextBlink = millis() + BLINK_OPEN_MS;
}

void serviceIdle(uint32_t now) {
  if ((int32_t)(now - nextBlink) < 0) return;
  eyeClosed = !eyeClosed;
  nextBlink = now + (eyeClosed ? BLINK_CLOSED_MS : BLINK_OPEN_MS + random(0, 1500));
  drawEye(eyeClosed);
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
    const int16_t w = (int32_t)(SCREEN_W - 44) * (done > total ? total : done) / total;
    if (w > 0) tft.fillRoundRect(22, 138, w, 10, 5, LILAC);
  }
  char s[32];
  if (total) snprintf(s, sizeof(s), "%lu/%lu %s", (unsigned long)done, (unsigned long)total, unit);
  else snprintf(s, sizeof(s), "%lu %s", (unsigned long)done, unit);
  tft.fillRect(0, 158, SCREEN_W, 12, ST77XX_BLACK);
  centered(s, 164, 1, GRAY);
}

void showMessage(const char *text) {
  tft.fillScreen(ST77XX_BLACK);
  centered(text, SCREEN_H / 2, 2, GRAY);
}

void sleep() {
  ledcWrite(PIN_TFT_BL, 0);
  tft.enableSleep(true);
}
}  // namespace display
