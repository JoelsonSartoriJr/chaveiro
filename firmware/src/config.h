// Pinagem e ajustes do keychan. Tudo o que você pode querer mudar está aqui.
#pragma once
#include <Arduino.h>

// ---------------------------- Pinagem (ESP32-C3 Super Mini) ----------------------------
constexpr uint8_t PIN_TFT_SCLK = 4;   // CLK  (fio laranja)
constexpr uint8_t PIN_TFT_MOSI = 6;   // DIN  (fio verde)
constexpr uint8_t PIN_TFT_CS   = 7;   // CS   (fio amarelo)
constexpr uint8_t PIN_TFT_DC   = 1;   // DC   (fio azul)
constexpr uint8_t PIN_TFT_RST  = 0;   // RST  (fio vermelho)
constexpr uint8_t PIN_TFT_BL   = 3;   // BL   (fio cinza) — brilho por PWM
constexpr uint8_t PIN_BTN      = 5;   // botão para o GND: segurar = desliga, apertar = liga
constexpr uint8_t PIN_LED      = 8;   // LED azul da placa (ativo em nível baixo)

// ---------------------------- Tela ----------------------------
constexpr uint16_t SCREEN_W = 240, SCREEN_H = 280;
#ifndef KEYCHAN_ROTATION
#define KEYCHAN_ROTATION 0            // 0 ou 2 (tela de cabeça para baixo)
#endif
#if (KEYCHAN_ROTATION % 2) != 0
#error "KEYCHAN_ROTATION precisa ser 0 ou 2 (a tela é sempre 240x280 em pé)"
#endif
#ifndef KEYCHAN_SPI_HZ
#define KEYCHAN_SPI_HZ 40000000UL     // baixe para 20000000 se aparecer chuvisco
#endif
#ifndef KEYCHAN_INVERT
#define KEYCHAN_INVERT 1              // padrão da inversão de cores (a página troca e salva)
#endif

// ---------------------------- Rede ----------------------------
#ifndef KEYCHAN_AP_SSID
#define KEYCHAN_AP_SSID "keychan"     // normalmente vem do .env (scripts/prebuild.py)
#endif
#ifndef KEYCHAN_AP_PASS
#define KEYCHAN_AP_PASS "keychan123"
#endif
#ifndef KEYCHAN_AP_POWER
#define KEYCHAN_AP_POWER WIFI_POWER_MINUS_1dBm   // alcance curto de propósito (~1 m)
#endif

// ---------------------------- Outros ----------------------------
constexpr uint32_t HOLD_OFF_MS = 1500;   // tempo segurando o botão para desligar
constexpr uint8_t  BRIGHTNESS_DEFAULT = 200;
#ifndef KEYCHAN_LOG
#define KEYCHAN_LOG 1                    // logs no USB Serial/JTAG
#endif
