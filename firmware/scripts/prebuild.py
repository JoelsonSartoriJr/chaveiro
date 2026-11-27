"""Pré-build do keychan.

1. Lê keychan/.env (fora do git) e injeta AP_SSID/AP_PASS no firmware.
2. Compacta web/index.html (gzip) em src/web_page.h.
"""

Import("env")

import gzip
import os

PROJECT_DIR = env.subst("$PROJECT_DIR")


def parse_env(path):
    values = {}
    if not os.path.isfile(path):
        return values
    with open(path, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            if line.startswith("export "):
                line = line[7:].lstrip()
            key, value = (part.strip() for part in line.split("=", 1))
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
                value = value[1:-1]
            values[key] = value
    return values


creds = parse_env(os.path.join(PROJECT_DIR, ".env"))
ssid = creds.get("AP_SSID") or "keychan"
password = creds.get("AP_PASS") or "keychan123"
if len(password) < 8:
    print("keychan: AVISO: AP_PASS precisa de 8+ caracteres.")
env.Append(
    CPPDEFINES=[
        ("KEYCHAN_AP_SSID", env.StringifyMacro(ssid.replace("\\", "\\\\"))),
        ("KEYCHAN_AP_PASS", env.StringifyMacro(password.replace("\\", "\\\\"))),
    ]
)
print("keychan: AP SSID=%s" % ssid)

src = os.path.join(PROJECT_DIR, "web", "index.html")
dst = os.path.join(PROJECT_DIR, "src", "web_page.h")
with open(src, "rb") as handle:
    data = gzip.compress(handle.read(), 9, mtime=0)
rows = [", ".join("0x%02x" % b for b in data[i : i + 20]) for i in range(0, len(data), 20)]
header = (
    "// GERADO por scripts/prebuild.py a partir de web/index.html — não edite.\n"
    "#pragma once\n#include <Arduino.h>\n"
    "static const uint8_t kIndexHtmlGz[] PROGMEM = {\n  %s\n};\n" % ",\n  ".join(rows)
)
old = open(dst, encoding="utf-8").read() if os.path.isfile(dst) else ""
if old != header:
    with open(dst, "w", encoding="utf-8") as handle:
        handle.write(header)
print("keychan: página %d bytes (gzip)" % len(data))
