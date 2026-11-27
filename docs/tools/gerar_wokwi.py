#!/usr/bin/env python3
"""Gera docs/img/wokwi.svg: diagrama do circuito no estilo Wokwi.
Uso: python3 gerar_wokwi.py saida.svg"""
import sys

W, H = 1180, 720
o = []
A = o.append
FONT = "font-family='Menlo,Consolas,monospace'"


def T(x, y, s, sz=11, anc="middle", col="#ddd", w=400):
    A(f"<text x='{x}' y='{y}' font-size='{sz}' text-anchor='{anc}' fill='{col}' font-weight='{w}' {FONT}>{s}</text>")


def R(x, y, w, h, fill, rx=4, st="none", sw=1):
    A(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{st}' stroke-width='{sw}'/>")


def pin(x, y):
    A(f"<rect x='{x-4}' y='{y-4}' width='8' height='8' rx='1.5' fill='#d9b35a' stroke='#8a6d22'/>")
    A(f"<circle cx='{x}' cy='{y}' r='1.8' fill='#5a4510'/>")


def wire(pts, col, edge=None, r=7):
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        def toward(ax, ay, bx, by, k):
            L = max(abs(bx - ax), abs(by - ay)) or 1
            k = min(k, L / 2)
            return ax + (bx - ax) / L * k, ay + (by - ay) / L * k
        a = toward(x1, y1, x0, y0, r); b = toward(x1, y1, x2, y2, r)
        d += f" L{a[0]},{a[1]} Q{x1},{y1} {b[0]},{b[1]}"
    d += f" L{pts[-1][0]},{pts[-1][1]}"
    A(f"<path d='{d}' fill='none' stroke='{edge or '#00000055'}' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round'/>")
    A(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'/>")
    for x, y in (pts[0], pts[-1]):
        A(f"<circle cx='{x}' cy='{y}' r='3' fill='{col}' stroke='#0006'/>")


# ---------- fundo (grade de pontos do Wokwi) ----------
A(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}'>")
A("<defs><pattern id='g' width='20' height='20' patternUnits='userSpaceOnUse'><circle cx='1' cy='1' r='1' fill='#c9c9c9'/></pattern></defs>")
R(0, 0, W, H, "#ececec", 0); R(0, 0, W, H, "url(#g)", 0)
T(24, 34, "keychan — diagrama do circuito (estilo Wokwi)", 18, "start", "#333", 700)
T(24, 54, "ESP32-C3 Super Mini · ST7789V2 1.69&quot; · TP4056 USB-C · LiPo 1800 mAh · botão 3×6×5", 11, "start", "#666")

# ---------- ESP32-C3 Super Mini ----------
EX, EY, EW, EH = 470, 210, 140, 340
R(EX + 42, EY - 16, 56, 30, "#b8bcc2", 6, "#7d8288", 1.5)          # USB-C
R(EX + 50, EY - 8, 40, 12, "#3a3d42", 4)
R(EX, EY, EW, EH, "#1d1f24", 8, "#000", 1.5)
R(EX + 35, EY + 120, 70, 70, "#2b2e34", 3, "#444")                   # chip
T(EX + 70, EY + 152, "ESP32-C3", 11, col="#bbb", w=700)
T(EX + 70, EY + 168, "SUPER MINI", 9, col="#888")
R(EX + 30, EY + 270, 80, 46, "#c9ccd1", 2, "#888")                  # antena cerâmica
T(EX + 70, EY + 298, "ANT", 9, col="#555")
for i, (bx, lab) in enumerate(((EX + 16, "BOOT"), (EX + 102, "RST"))):
    R(bx, EY + 24, 22, 14, "#e8e8e8", 2, "#999"); T(bx + 11, EY + 50, lab, 7, col="#999")
LEFT = ["G5", "G6", "G7", "G8", "G9", "G10", "G20", "G21"]
RIGHT = ["5V", "GND", "3V3", "G4", "G3", "G2", "G1", "G0"]
PY = [EY + 70 + i * 26 for i in range(8)]
P = {}
for i in range(8):
    y = PY[i]
    P["L" + LEFT[i]] = (EX + 10, y); P["R" + RIGHT[i]] = (EX + EW - 10, y)
    pin(EX + 10, y); pin(EX + EW - 10, y)
    T(EX + 22, y + 4, LEFT[i], 9, "start", "#eee")
    T(EX + EW - 22, y + 4, RIGHT[i], 9, "end", "#eee")
T(EX + 70, EY + EH + 18, "lado dos componentes", 10, col="#777")

# ---------- Display ST7789V2 1.69" ----------
DX, DY, DW, DH = 890, 170, 230, 330
R(DX, DY, DW, DH, "#1f4fa8", 10, "#163a7d", 1.5)
R(DX + 50, DY + 22, 160, 190, "#0b0b0e", 22, "#333", 2)           # vidro arredondado
R(DX + 58, DY + 30, 144, 174, "#111820", 16)
T(DX + 130, DY + 112, "240 × 280", 12, col="#6a8cff", w=700)
T(DX + 130, DY + 130, "ST7789V2", 10, col="#4e6cc7")
T(DX + 130, DY + 250, "1.69inch LCD", 12, col="#dfe8ff", w=700)
T(DX + 130, DY + 268, "Waveshare", 10, col="#a9bdf0")
DPIN = ["VCC", "GND", "DIN", "CLK", "CS", "DC", "RST", "BL"]
DPY = [DY + 60 + i * 26 for i in range(8)]
for i, n in enumerate(DPIN):
    P["D" + n] = (DX + 14, DPY[i]); pin(DX + 14, DPY[i]); T(DX + 26, DPY[i] + 4, n, 9, "start", "#fff")

# ---------- TP4056 USB-C ----------
TX, TY, TW, TH = 650, 70, 200, 74
R(TX - 18, TY + 22, 26, 30, "#b8bcc2", 5, "#7d8288", 1.5)           # USB-C
R(TX, TY, TW, TH, "#1a5fc2", 6, "#124890", 1.5)
R(TX + 70, TY + 24, 30, 26, "#222", 2); T(TX + 85, TY + 64, "TP4056", 10, col="#e6eeff", w=700)
R(TX + 112, TY + 28, 18, 18, "#222", 2)                              # DW01
A(f"<circle cx='{TX+30}' cy='{TY+16}' r='4' fill='#e33'/><circle cx='{TX+46}' cy='{TY+16}' r='4' fill='#3c3'/>")
for k, (n, x, y) in {"OUT+": ("OUT+", TX + 12, TY + TH - 10), "OUT-": ("OUT−", TX + 52, TY + TH - 10),
                     "B+": ("B+", TX + TW - 12, TY + 16), "B-": ("B−", TX + TW - 12, TY + TH - 16)}.items():
    P["T" + k] = (x, y); pin(x, y)
T(TX + 12, TY + TH - 18, "OUT+", 8, col="#fff"); T(TX + 52, TY + TH - 18, "OUT−", 8, col="#fff")
T(TX + TW - 24, TY + 20, "B+", 8, "end", "#fff"); T(TX + TW - 24, TY + TH - 12, "B−", 8, "end", "#fff")
T(TX + 95, TY - 8, "carregador (USB-C de baixo)", 10, col="#666")

# ---------- Bateria LiPo ----------
BX, BY = 950, 58
R(BX, BY, 190, 96, "#c7cbd1", 8, "#8c9096", 1.5)
R(BX + 6, BY + 6, 178, 84, "#2d6cdf", 6)
T(BX + 95, BY + 40, "LiPo 3.7V", 14, col="#fff", w=700)
T(BX + 95, BY + 58, "1800 mAh · LIP103450", 9, col="#dfe8ff")
P["BAT+"] = (BX + 2, BY + 28); P["BAT-"] = (BX + 2, BY + 70)

# ---------- Botão 3×6×5 ----------
KX, KY = 300, 110
R(KX, KY, 64, 40, "#2b2b2b", 4, "#111", 1.5)
A(f"<circle cx='{KX+32}' cy='{KY+20}' r='11' fill='#d84040' stroke='#7a1a1a' stroke-width='1.5'/>")
P["K1"] = (KX + 64 + 6, KY + 8); P["K2"] = (KX + 64 + 6, KY + 32)
for k in ("K1", "K2"):
    x, y = P[k]; A(f"<line x1='{KX+64}' y1='{y}' x2='{x}' y2='{y}' stroke='#aaa' stroke-width='3'/>"); pin(x, y)
T(KX + 32, KY - 8, "botão (acorda / desliga)", 10, col="#666")

# ---------- Fios ----------
RED, BLK = "#e53935", "#2a2a2a"
# bateria → TP4056
wire([P["BAT+"], (P["TB+"][0] + 40, P["BAT+"][1]), (P["TB+"][0] + 40, P["TB+"][1]), P["TB+"]], RED)
wire([P["BAT-"], (P["TB-"][0] + 40, P["BAT-"][1]), (P["TB-"][0] + 40, P["TB-"][1]), P["TB-"]], BLK)
# energia → ESP32 (sem diodo: OUT+ direto no 5V)
wire([P["TOUT+"], (P["TOUT+"][0], P["R5V"][1]), P["R5V"]], RED)
wire([P["TOUT-"], (P["TOUT-"][0], P["RGND"][1]), P["RGND"]], BLK)
# botão: G5 e GND
wire([P["LG5"], (440, P["LG5"][1]), (440, P["K2"][1]), P["K2"]], "#8e44ad")
wire([P["K1"], (625, P["K1"][1]), (625, 182), (P["TOUT-"][0], 182)], BLK)
A(f"<circle cx='{P['TOUT-'][0]}' cy='182' r='4.5' fill='{BLK}' stroke='#fff' stroke-width='1'/>")
# tela (cores iguais ao manual)
lanes = {"VCC": 860, "GND": 735, "CLK": 760, "BL": 785, "DC": 810, "RST": 835}
src = {"VCC": "R3V3", "GND": "RGND", "CLK": "RG4", "BL": "RG3", "DC": "RG1", "RST": "RG0"}
cor = {"VCC": "#9b59b6", "GND": "#f5f5f5", "CLK": "#f39c12", "BL": "#8a8f96", "DC": "#2e86de", "RST": "#e74c3c",
       "DIN": "#27ae60", "CS": "#f1c40f"}
for n, lx in lanes.items():
    s, d = P[src[n]], P["D" + n]
    wire([s, (lx, s[1]), (lx, d[1]), d], cor[n], "#0000008a" if n != "GND" else "#555")
for n, s, yb, lx in (("DIN", "LG6", 590, 870), ("CS", "LG7", 610, 878)):
    s, d = P[s], P["D" + n]
    wire([s, (430 - (10 if n == "CS" else 0), s[1]), (430 - (10 if n == "CS" else 0), yb), (lx, yb), (lx, d[1]), d], cor[n])

# ---------- Legenda ----------
LX, LY = 24, 470
R(LX, LY, 380, 230, "#ffffffd9", 8, "#ccc")
T(LX + 14, LY + 24, "Ligações", 13, "start", "#333", 700)
rows = [(RED, "OUT+ → 5V (sem diodo!)"), (BLK, "OUT− → GND · botão → GND"), ("#8e44ad", "botão → G5"),
        ("#9b59b6", "VCC → 3V3 (nunca 5V)"), ("#27ae60", "DIN → G6"), ("#f39c12", "CLK → G4"),
        ("#f1c40f", "CS → G7"), ("#2e86de", "DC → G1"), ("#e74c3c", "RST → G0"), ("#8a8f96", "BL → G3")]
for i, (c, s) in enumerate(rows):
    x = LX + 16 + (i % 2) * 182; y = LY + 50 + (i // 2) * 24
    A(f"<line x1='{x}' y1='{y-4}' x2='{x+22}' y2='{y-4}' stroke='#0006' stroke-width='5.5' stroke-linecap='round'/>")
    A(f"<line x1='{x}' y1='{y-4}' x2='{x+22}' y2='{y-4}' stroke='{c}' stroke-width='3.2' stroke-linecap='round'/>")
    T(x + 30, y, s, 10, "start", "#333")
T(LX + 14, LY + 182, "⚠ Com a bateria ligada, NÃO use o USB-C do ESP32.", 10, "start", "#c0392b", 700)
T(LX + 14, LY + 200, "Atualize pelo WiFi (OTA). Carregue pelo TP4056.", 10, "start", "#c0392b")
T(LX + 14, LY + 218, "Na placa perfurada: veja trilhas.svg", 10, "start", "#666")

A("</svg>")
open(sys.argv[1] if len(sys.argv) > 1 else "wokwi.svg", "w").write("\n".join(o))
print("ok")
