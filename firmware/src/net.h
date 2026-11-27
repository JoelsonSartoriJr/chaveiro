// Rede WiFi própria + página (HTTP 80) + envio de imagens (WebSocket 81)
// + atualização de firmware pelo WiFi (POST /update).
#pragma once
#include <Arduino.h>

namespace net {
void begin();                       // cria a rede e inicia a tarefa de rede
uint32_t updateDone();              // bytes de firmware já recebidos
uint32_t updateTotal();             // tamanho total do firmware (0 = desconhecido)
}  // namespace net
