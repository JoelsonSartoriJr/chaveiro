#include "power.h"
#include <WiFi.h>
#include <esp_sleep.h>
#include <driver/gpio.h>
#include "app.h"
#include "config.h"
#include "display.h"

namespace power {
namespace {
bool armed = false;      // só vale depois de soltar (o aperto que acordou não conta)
uint32_t downAt = 0;

void sleepNow() {
  logf("desligando\n");
  display::showMessage("Desligando...");
  delay(400);
  display::sleep();
  WiFi.mode(WIFI_OFF);
  digitalWrite(PIN_LED, HIGH);
  ledcDetach(PIN_TFT_BL);  // segura a luz de fundo apagada durante o sono
  pinMode(PIN_TFT_BL, OUTPUT);
  digitalWrite(PIN_TFT_BL, LOW);
  gpio_hold_en((gpio_num_t)PIN_TFT_BL);
  gpio_deep_sleep_hold_en();
  while (digitalRead(PIN_BTN) == LOW) delay(10);  // espera soltar
  delay(50);
  gpio_pullup_en((gpio_num_t)PIN_BTN);
  gpio_pulldown_dis((gpio_num_t)PIN_BTN);
  esp_deep_sleep_enable_gpio_wakeup(1ULL << PIN_BTN, ESP_GPIO_WAKEUP_GPIO_LOW);
  esp_deep_sleep_start();
}
}  // namespace

void begin() {
  gpio_deep_sleep_hold_dis();
  gpio_hold_dis((gpio_num_t)PIN_TFT_BL);
  pinMode(PIN_BTN, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, HIGH);
}

void service(uint32_t now) {
  // LED: aceso = rede no ar; piscando = falha na rede.
  digitalWrite(PIN_LED, app::apReady || ((now / 120) & 1) ? LOW : HIGH);

  if (digitalRead(PIN_BTN) != LOW) {
    armed = true;
    downAt = 0;
    return;
  }
  if (!armed) return;
  if (!downAt) downAt = now;
  if (now - downAt >= HOLD_OFF_MS && !app::busy) sleepNow();
}
}  // namespace power
