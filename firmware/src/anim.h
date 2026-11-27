// Imagem/animação guardada na flash (partição "anim") e tocada na tela.
//
// Formato: 1º setor = cabeçalho (magic, escala, nº de quadros, atrasos);
// depois os quadros em RGB565 big-endian, um atrás do outro.
// Escala 1 = 240x280; escala 2 = 120x140 ampliado 2x (cabe 4x mais quadros).
#pragma once
#include <Arduino.h>

namespace anim {
bool begin();                 // acha a partição; false se não existir
uint32_t capacity();          // bytes livres para quadros
uint16_t frames();            // quadros da animação tocando (0 = nenhuma)
void erase();                 // apaga (volta ao olho)

// Recepção — chamadas pela tarefa de rede. Retornam nullptr se ok, ou o motivo do erro.
const char *rxBegin(int client, unsigned scale, unsigned count);
const char *rxFrame(int client, unsigned delayMs);
const char *rxData(int client, const uint8_t *data, size_t len, bool *frameDone);
const char *rxEnd(int client);
void rxAbort(int client);     // cliente caiu no meio
bool receiving();
uint16_t rxDone();
uint16_t rxTotal();

// Reprodução — chamadas pelo loop.
bool load();                  // lê o cabeçalho; false se não houver animação válida
void service(uint32_t now);   // desenha o próximo quadro na hora certa
}  // namespace anim
