#include "app.h"
#include <stdarg.h>
#include "config.h"
#include "hal/usb_serial_jtag_ll.h"

namespace app {
volatile Mode mode = Mode::Eye;
volatile bool modeDirty = true;
volatile uint8_t brightness = BRIGHTNESS_DEFAULT;
volatile bool brightnessDirty = true;
volatile bool invert = KEYCHAN_INVERT != 0;
volatile bool invertDirty = false;
volatile bool busy = false;
bool apReady = false;
Preferences prefs;
}  // namespace app

void logf(const char *fmt, ...) {
#if KEYCHAN_LOG
  char b[96];
  va_list ap;
  va_start(ap, fmt);
  int n = vsnprintf(b, sizeof(b), fmt, ap);
  va_end(ap);
  if (n <= 0) return;
  const uint8_t *p = (const uint8_t *)b;
  uint32_t left = n < (int)sizeof(b) ? n : sizeof(b) - 1;
  const uint32_t t0 = millis();
  while (left && millis() - t0 < 5) {
    if (!usb_serial_jtag_ll_txfifo_writable()) continue;
    uint32_t w = usb_serial_jtag_ll_write_txfifo(p, left);
    p += w;
    left -= w;
    usb_serial_jtag_ll_txfifo_flush();
  }
#else
  (void)fmt;
#endif
}
