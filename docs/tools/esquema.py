#!/usr/bin/env python3
"""Gera docs/img/esquema.svg: esquema elétrico do keychan (designadores iguais ao README)."""
import os

INK, BOX, FILL, PWR, MUT = "#1a1a1a", "#840000", "#FFFDF0", "#B3261E", "#6b6b6b"
F = 'font-family="Helvetica,Arial,sans-serif"'
o = []


def T(x, y, s, size=11, anc="middle", w=400, col=INK):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anc}" dominant-baseline="central" {F}>{s}</text>')


def L(*pts, col=INK, sw=1.6):
    o.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>')


def dot(x, y):
    o.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{INK}"/>')


def part(x0, y0, x1, y1, ref, name, sub=""):
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{FILL}" stroke="{BOX}" stroke-width="1.8"/>')
    T((x0 + x1) / 2, y0 - 26, ref, 13, w=700, col=BOX)
    T((x0 + x1) / 2, y0 - 11, name, 11)
    if sub:
        T((x0 + x1) / 2, y1 + 14, sub, 10, col=MUT)


def pin(x, y, side, name, num=""):
    """Pino de 20 px para fora da caixa; side = 'L' ou 'R'. Devolve a ponta."""
    tip = x - 20 if side == "L" else x + 20
    L((x, y), (tip, y))
    T(x + (7 if side == "L" else -7), y, name, 11, "start" if side == "L" else "end", 600)
    if num:
        T((x + tip) / 2, y - 8, num, 9, col=MUT)
    return tip


def gnd(x, y):
    L((x, y), (x, y + 10))
    for i, w in enumerate((12, 8, 4)):
        L((x - w, y + 10 + 4 * i), (x + w, y + 10 + 4 * i))


def label(x, y, net, side):
    """Rótulo de rede (bandeira) com a ponta em (x, y)."""
    w = 8 + 7 * len(net)
    d = -1 if side == "L" else 1
    pts = [(x, y), (x + d * 8, y - 8), (x + d * (8 + w), y - 8), (x + d * (8 + w), y + 8), (x + d * 8, y + 8), (x, y)]
    L(*pts, col=PWR, sw=1.3)
    T(x + d * (8 + w / 2), y, net, 10, w=700, col=PWR)


W, H = 1000, 660
# ---------------- BT1 bateria ----------------
bx = 80
L((bx, 200), (bx, 225)); L((bx - 16, 225), (bx + 16, 225)); L((bx - 9, 233), (bx + 9, 233), sw=3)
L((bx - 16, 245), (bx + 16, 245)); L((bx - 9, 253), (bx + 9, 253), sw=3); L((bx, 253), (bx, 280))
T(bx - 22, 218, "+", 13, w=700); T(bx - 26, 150, "BT1", 13, "start", 700, BOX)
T(bx - 26, 166, "LiPo 3,7 V", 11, "start"); T(bx - 26, 180, "1800 mAh", 10, "start", col=MUT)
T(bx - 26, 300, "amarelo (NTC):", 9, "start", col=MUT); T(bx - 26, 312, "isolado, sem uso", 9, "start", col=MUT)

# ---------------- U2 TP4056 ----------------
part(190, 160, 330, 320, "U2", "TP4056 USB-C", "J2 = USB-C de carga (embaixo)")
a = pin(190, 200, "L", "B+"); b = pin(190, 280, "L", "B−")
L((bx, 200), (a, 200)); L((bx, 280), (a, 280))
T((bx + a) / 2, 190, "VBAT", 10, w=700, col=PWR)
c = pin(330, 200, "R", "OUT+"); d = pin(330, 280, "R", "OUT−")

# ---------------- U1 ESP32-C3 ----------------
ux0, ux1 = 480, 660
part(ux0, 120, ux1, 470, "U1", "ESP32-C3 Super Mini", "J1 = USB-C de gravação (em cima)")
p5 = pin(ux0, 200, "L", "5V"); pg = pin(ux0, 280, "L", "GND"); p3 = pin(ux0, 400, "L", "3V3")
L((c, 200), (p5, 200)); L((d, 280), (pg, 280))
T((c + p5) / 2, 190, "+5V", 10, w=700, col=PWR)
dot(400, 280); gnd(400, 280)
label(p3, 400, "+3V3", "L")
sig = [("GPIO4", 160, "CLK", "SCLK", "laranja"), ("GPIO6", 195, "DIN", "MOSI", "verde"), ("GPIO7", 230, "CS", "CS", "amarelo"),
       ("GPIO1", 265, "DC", "DC", "azul"), ("GPIO0", 300, "RST", "RST", "vermelho"), ("GPIO3", 335, "BL", "BL (PWM)", "cinza")]
dx0, dx1 = 820, 950
part(dx0, 120, dx1, 470, "U3", "Tela 1,69\" ST7789V2", "240 × 280, SPI, cabo de 8 fios")
for g, y, dn, net, cor in sig:
    e = pin(ux1, y, "R", g)
    f = pin(dx0, y, "L", dn)
    L((e, y), (f, y))
    T((e + f) / 2, y - 8, net, 9, w=700)
    T((e + f) / 2, y + 8, cor, 8, col=MUT)
v = pin(dx0, 400, "L", "VCC"); label(v, 400, "+3V3", "L")
gd = pin(dx0, 440, "L", "GND"); L((gd, 440), (gd - 20, 440)); gnd(gd - 20, 440)

# SW1 no GPIO5, LED interno no GPIO8
s = pin(ux1, 380, "R", "GPIO5")
L((s, 380), (720, 380), (720, 470))
o.append(f'<circle cx="720" cy="474" r="3" fill="none" stroke="{INK}" stroke-width="1.4"/>'
         f'<circle cx="720" cy="504" r="3" fill="none" stroke="{INK}" stroke-width="1.4"/>')
L((728, 478), (740, 500)); L((720, 507), (720, 515)); gnd(720, 515)
T(748, 482, "SW1", 12, "start", 700, BOX); T(748, 497, "tátil 6×3×5", 10, "start", col=MUT)
p8 = pin(ux0, 440, "L", "GPIO8"); T(p8 - 6, 440, "LED azul (na placa)", 9, "end", col=MUT)

# ---------------- notas e carimbo ----------------
T(40, 36, "keychan — esquema elétrico", 18, "start", 700)
T(40, 58, "Pull-up do SW1 interno (INPUT_PULLUP). Luz de fundo da tela por PWM no GPIO3. Rede GND única.", 11, "start", col=MUT)
notes = ["1. Sem diodo entre +5V e o VBUS de J1: com BT1 ligada, NUNCA use J1. Carga só por J2; firmware pelo WiFi.",
         "2. U3 é alimentada pelo +3V3 de U1 (nunca pelo +5V).",
         "3. Pinagem definida em firmware/src/config.h."]
for i, n in enumerate(notes):
    T(40, 545 + 18 * i, n, 11, "start", 600 if i == 0 else 400, PWR if i == 0 else INK)
y = H - 52
o.append(f'<rect x="30" y="{y}" width="{W-60}" height="34" fill="none" stroke="{INK}"/>')
for t, x in (("keychan", 30), ("esquema elétrico", 230), ("designadores = BOM do README", 480), ("folha 1/1", 820)):
    if x > 30:
        L((x, y), (x, y + 34), sw=1)
    T(x + 10, y + 17, t, 11, "start", 700 if x == 30 else 400)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       f'<rect width="{W}" height="{H}" fill="#fff"/>{"".join(o)}</svg>')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "esquema.svg")
open(out, "w", encoding="utf-8").write(svg)
print("ok esquema.svg")
