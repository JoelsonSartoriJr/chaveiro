# Pré-build: lê firmware/.env (AP_SSID/AP_PASS, fora do git) e embute web/index.html (gzip) em src/web_page.h.
Import("env")
import gzip, os

d = env.subst("$PROJECT_DIR")
f = os.path.join(d, ".env")
kv = dict(l.strip().split("=", 1) for l in open(f) if "=" in l and not l.startswith("#")) if os.path.isfile(f) else {}
ssid, pw = kv.get("AP_SSID", "keychan").strip(), kv.get("AP_PASS", "keychan123").strip()
if len(pw) < 8: print("keychan: AVISO: AP_PASS precisa de 8+ caracteres.")
env.Append(CPPDEFINES=[("KEYCHAN_AP_SSID", env.StringifyMacro(ssid)), ("KEYCHAN_AP_PASS", env.StringifyMacro(pw))])

gz = gzip.compress(open(os.path.join(d, "web", "index.html"), "rb").read(), 9, mtime=0)
h = "#pragma once\n#include <Arduino.h>\nstatic const uint8_t kIndexHtmlGz[] PROGMEM = {%s};\n" % ",".join(map(str, gz))
out = os.path.join(d, "src", "web_page.h")
if not os.path.isfile(out) or open(out).read() != h: open(out, "w").write(h)
print("keychan: AP %s, página %d bytes (gzip)" % (ssid, len(gz)))
