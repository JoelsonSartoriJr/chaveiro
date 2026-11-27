// Botão de liga/desliga e LED da placa.
// Segurar o botão 1,5 s: tela e WiFi apagam e o ESP32 dorme (sono profundo).
// Apertar de novo: acorda (reinicia) e volta a mostrar a última imagem.
#pragma once
#include <Arduino.h>

namespace power {
void begin();                 // chamar primeiro no setup()
void service(uint32_t now);   // chamar no loop()
}  // namespace power
