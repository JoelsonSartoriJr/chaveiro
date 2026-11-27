// keychan — chaveiro com tela ST7789 240x280 no ESP32-C3 Super Mini.
//
// Cria a rede WiFi própria, serve a página em http://192.168.4.1, recebe
// imagens/animações e guarda na flash. Módulos:
//   config.h   pinagem e ajustes          app.*      estado compartilhado + log
//   display.*  tela (olho, progresso)     anim.*     imagem na flash + reprodução
//   net.*      WiFi, página, envio, OTA   power.*    botão liga/desliga + LED

#include <Arduino.h>
#include "anim.h"
#include "app.h"
#include "config.h"
#include "display.h"
#include "net.h"
#include "power.h"

namespace {
// Desenha a tela do modo atual (só o loop desenha).
void enterMode() {
  app::modeDirty = false;
  switch (app::mode) {
    case Mode::Eye:
      display::showIdle();
      break;
    case Mode::Recv:
      display::showProgress("Recebendo...");
      break;
    case Mode::Update:
      display::showProgress("Atualizando...");
      break;
    case Mode::Play:
      if (!anim::load()) {
        app::mode = Mode::Eye;
        display::showIdle();
      }
      break;
  }
}
}  // namespace

void setup() {
  power::begin();
  app::prefs.begin("keychan", false);
  app::brightness = app::prefs.getUChar("bri", BRIGHTNESS_DEFAULT);
  app::invert = app::prefs.getBool("inv", KEYCHAN_INVERT != 0);
  anim::begin();
  net::begin();  // primeiro a rede: a página funciona mesmo se a tela falhar
  display::begin();
  if (app::mode == Mode::Eye) app::setMode(Mode::Play);  // volta a tocar o que estava salvo
  logf("keychan pronto\n");
}

void loop() {
  const uint32_t now = millis();
  power::service(now);

  if (app::invertDirty) {
    app::invertDirty = false;
    display::setInvert(app::invert);
  }
  if (app::modeDirty) enterMode();
  if (app::brightnessDirty) {  // depois do 1º desenho: não mostra lixo ao ligar
    app::brightnessDirty = false;
    display::setBacklight(app::brightness);
  }

  switch (app::mode) {
    case Mode::Eye:
      display::serviceIdle(now);
      break;
    case Mode::Play:
      anim::service(now);
      break;
    case Mode::Recv:
      display::updateProgress(anim::rxDone(), anim::rxTotal(), "quadros");
      break;
    case Mode::Update:
      display::updateProgress(net::updateDone() / 1024, net::updateTotal() / 1024, "KB");
      break;
  }
  delay(1);
}
