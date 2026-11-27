// Estado compartilhado entre o loop (tela) e a tarefa de rede.
// Regra: só o loop desenha na tela; a rede só muda estes flags.
#pragma once
#include <Arduino.h>
#include <Preferences.h>

enum class Mode : uint8_t { Eye, Play, Recv, Update };

namespace app {
extern volatile Mode mode;           // o que a tela mostra
extern volatile bool modeDirty;      // loop precisa redesenhar
extern volatile uint8_t brightness;
extern volatile bool brightnessDirty;
extern volatile bool invert;
extern volatile bool invertDirty;
extern volatile bool busy;           // recebendo imagem ou firmware: não desliga
extern bool apReady;                 // rede WiFi no ar
extern Preferences prefs;            // brilho e inversão salvos

inline void setMode(Mode m) { mode = m; modeDirty = true; }
}  // namespace app

// Log direto no USB Serial/JTAG (descarta se não houver computador lendo).
void logf(const char *fmt, ...);
