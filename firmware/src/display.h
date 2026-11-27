// Tela ST7789 240x280: telas do sistema (olho, progresso, mensagens).
#pragma once
#include <Arduino.h>
#include <Adafruit_ST7789.h>

namespace display {
void begin();                                   // liga o SPI e a tela (luz de fundo apagada)
Adafruit_ST7789 &panel();                       // acesso direto (usado pelo anim.cpp)
void setBacklight(uint8_t level);               // 0..255
void setInvert(bool on);

void showIdle();                                // olho + dados da rede
void serviceIdle(uint32_t now);                 // pisca o olho
void showProgress(const char *title);           // tela com barra
void updateProgress(uint32_t done, uint32_t total, const char *unit);
void showMessage(const char *text);
void sleep();                                   // apaga tudo antes do sono profundo
}  // namespace display
