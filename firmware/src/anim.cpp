#include "anim.h"
#include <esp_partition.h>
#include "app.h"
#include "config.h"
#include "display.h"

namespace anim {
namespace {
constexpr uint32_t SECTOR = 4096;
constexpr uint32_t DATA_OFF = SECTOR;         // quadros começam no 2º setor
constexpr uint16_t MAX_FRAMES = 512;
constexpr uint32_t MAGIC = 0x3241434B;        // "KCA2"

struct Header {
  uint32_t magic;
  uint8_t scale;
  uint8_t reserved;
  uint16_t count;
  uint32_t frameBytes;
  uint16_t delays[MAX_FRAMES];
};
static_assert(sizeof(Header) == 12 + 2 * MAX_FRAMES && sizeof(Header) <= SECTOR, "cabeçalho maior que um setor");
constexpr size_t HEADER_FIXED = offsetof(Header, delays);

const esp_partition_t *part = nullptr;

// Recepção (só a tarefa de rede mexe).
Header rx;
volatile int rxClient = -1;
volatile uint16_t rxDoneCount = 0;
uint32_t rxLeft = 0, rxOff = 0, rxErased = 0;

// Reprodução (só o loop mexe).
Header play;
volatile uint16_t playing = 0;
uint16_t idx = 0;
uint32_t nextAt = 0;
bool staticShown = false;
alignas(4) uint8_t buf[4800];
uint16_t line[SCREEN_W];

uint32_t frameBytesFor(uint8_t scale) { return (uint32_t)(SCREEN_W / scale) * (SCREEN_H / scale) * 2; }

bool valid(const Header &h) {
  return part && h.magic == MAGIC && (h.scale == 1 || h.scale == 2) && h.count >= 1 &&
         h.count <= MAX_FRAMES && h.frameBytes == frameBytesFor(h.scale) &&
         DATA_OFF + (uint32_t)h.count * h.frameBytes <= part->size;
}

// Apaga a flash à frente do que vai ser escrito (blocos de 64 KB quando dá: mais rápido).
bool ensureErased(uint32_t end) {
  while (rxErased < end) {
    uint32_t step = (rxErased % 0x10000 == 0 && rxErased + 0x10000 <= part->size) ? 0x10000 : SECTOR;
    if (esp_partition_erase_range(part, rxErased, step) != ESP_OK) return false;
    rxErased += step;
  }
  return true;
}

// Lê um quadro da flash e manda para a tela em blocos.
void drawFrame(uint16_t i) {
  Adafruit_ST7789 &tft = display::panel();
  const uint32_t base = DATA_OFF + (uint32_t)i * play.frameBytes;
  tft.startWrite();
  tft.setAddrWindow(0, 0, SCREEN_W, SCREEN_H);
  if (play.scale == 1) {
    for (uint32_t done = 0; done < play.frameBytes;) {
      uint32_t n = play.frameBytes - done;
      if (n > sizeof(buf)) n = sizeof(buf);
      esp_partition_read(part, base + done, buf, n);
      tft.writePixels((uint16_t *)buf, n / 2, true, true);  // já está em big-endian
      done += n;
    }
  } else {
    constexpr uint16_t sw = SCREEN_W / 2, sh = SCREEN_H / 2, rowBytes = sw * 2;
    constexpr uint16_t rowsPer = sizeof(buf) / rowBytes;
    for (uint16_t row = 0; row < sh;) {
      uint16_t r = sh - row < rowsPer ? sh - row : rowsPer;
      esp_partition_read(part, base + (uint32_t)row * rowBytes, buf, (uint32_t)r * rowBytes);
      for (uint16_t j = 0; j < r; j++) {
        const uint16_t *src = (const uint16_t *)(buf + j * rowBytes);
        for (uint16_t x = 0; x < sw; x++) line[2 * x] = line[2 * x + 1] = src[x];
        tft.writePixels(line, SCREEN_W, true, true);
        tft.writePixels(line, SCREEN_W, true, true);
      }
      row += r;
    }
  }
  tft.endWrite();
}
}  // namespace

bool begin() {
  part = esp_partition_find_first(ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_ANY, "anim");
  logf("anim: %lu KB\n", (unsigned long)(capacity() / 1024));
  return part != nullptr;
}

uint32_t capacity() { return part ? part->size - DATA_OFF : 0; }
uint16_t frames() { return playing; }

void erase() {
  if (part) esp_partition_erase_range(part, 0, SECTOR);
}

const char *rxBegin(int client, unsigned scale, unsigned count) {
  if (rxClient >= 0 && rxClient != client) return "busy";
  if (!part) return "space";
  if ((scale != 1 && scale != 2) || count < 1 || count > MAX_FRAMES) return "args";
  const uint32_t fb = frameBytesFor(scale);
  if (DATA_OFF + (uint32_t)count * fb > part->size) return "space";
  memset(&rx, 0, sizeof(rx));
  rx.scale = scale;
  rx.count = count;
  rx.frameBytes = fb;
  rxLeft = 0;
  rxOff = rxErased = DATA_OFF;
  rxDoneCount = 0;
  rxClient = client;
  erase();  // invalida a anterior: se o envio cair no meio, volta ao olho
  logf("rx %u quadros x%u\n", count, scale);
  return nullptr;
}

const char *rxFrame(int client, unsigned delayMs) {
  if (client != rxClient || rxLeft || rxDoneCount >= rx.count) return "seq";
  rx.delays[rxDoneCount] = delayMs < 20 ? 20 : delayMs > 60000 ? 60000 : delayMs;
  rxLeft = rx.frameBytes;
  return nullptr;
}

const char *rxData(int client, const uint8_t *data, size_t len, bool *frameDone) {
  *frameDone = false;
  if (client != rxClient || !rxLeft) return nullptr;  // ignora dados soltos
  if (len > rxLeft) len = rxLeft;
  if (!ensureErased(rxOff + len) || esp_partition_write(part, rxOff, data, len) != ESP_OK) return "flash";
  rxOff += len;
  rxLeft -= len;
  if (!rxLeft) {
    rxDoneCount = rxDoneCount + 1;
    *frameDone = true;
  }
  return nullptr;
}

const char *rxEnd(int client) {
  if (client != rxClient || rxLeft || rxDoneCount != rx.count) return "seq";
  rx.magic = MAGIC;
  esp_partition_write(part, 0, &rx, HEADER_FIXED + rx.count * 2);  // cabeçalho por último
  rxClient = -1;
  return nullptr;
}

void rxAbort(int client) {
  if (client != rxClient) return;
  rxClient = -1;
  rxLeft = 0;
}

bool receiving() { return rxClient >= 0; }
uint16_t rxDone() { return rxDoneCount; }
uint16_t rxTotal() { return rx.count; }

bool load() {
  playing = 0;
  if (!part) return false;
  esp_partition_read(part, 0, &play, HEADER_FIXED);
  if (!valid(play)) return false;
  esp_partition_read(part, HEADER_FIXED, play.delays, play.count * 2);
  playing = play.count;
  idx = 0;
  staticShown = false;
  nextAt = millis();
  logf("play %u quadros x%u\n", play.count, play.scale);
  return true;
}

void service(uint32_t now) {
  if (!playing || staticShown || (int32_t)(now - nextAt) < 0) return;
  drawFrame(idx);
  if (play.count == 1) {
    staticShown = true;
    return;
  }
  nextAt += play.delays[idx];
  if ((int32_t)(millis() - nextAt) > 500) nextAt = millis();  // não acumula atraso
  if (++idx >= play.count) idx = 0;
}
}  // namespace anim
