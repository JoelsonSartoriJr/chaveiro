"""Gera docs/img/trilhas.svg: placa perfurada 13x20, frente e verso, com as trilhas."""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "trilhas.svg")
FONT = 'font-family="Helvetica,Arial,sans-serif"'
def T(x, y, s, size=12, anchor="start", w=400, col="#2c2c2a"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" dominant-baseline="central" {FONT}>{s}</text>'
def R(x, y, w, h, rx=3, fill="#fff", stroke="#2c2c2a", sw=1, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def C(x, y, r, fill="#fff", stroke="#2c2c2a", sw=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def PL(pts, col, sw, dash=None, op=1):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"

COLS = "ABCDEFGHIJKLM"
P = 22
W, H = 1180, 700
Y0 = 132
FX, BX = 70, 440            # x da placa na frente e no verso
RED, BLK, LIL, SIL = "#E24B4A", "#2C2C2A", "#7F77DD", "#B4B2A9"

def hole(c, r, back=False, x0=None):
    """c: letra A..M ou índice 0..12; r: linha 1..20."""
    ci = COLS.index(c) if isinstance(c, str) else c
    x0 = (BX if back else FX) if x0 is None else x0
    col = (12 - ci) if back else ci
    return x0 + P / 2 + col * P, Y0 + P / 2 + (r - 1) * P
def path(spec, back):
    return [hole(s[0], int(s[1:]), back) for s in spec]

def board(back):
    x0 = BX if back else FX
    bw, bh, n = 13 * P, 20 * P, 2 * P
    o = []
    if back:
        o.append(f'<path d="M{x0+n} {Y0} H{x0+bw} V{Y0+bh} H{x0} V{Y0+n} H{x0+n} Z" fill="#F4E3C1" stroke="#BA7517" stroke-width="1.5"/>')
    else:
        o.append(f'<path d="M{x0} {Y0} H{x0+bw-n} V{Y0+n} H{x0+bw} V{Y0+bh} H{x0} Z" fill="#F4E3C1" stroke="#BA7517" stroke-width="1.5"/>')
    for ci, L in enumerate(COLS):
        x, _ = hole(ci, 1, back)
        o.append(T(x, Y0 - 12, L, 11, "middle", 700, "#854F0B"))
        for r in range(1, 21):
            if L in "LM" and r <= 2: continue
            x, y = hole(ci, r, back)
            o.append(C(x, y, 4, "#fff", "#BA7517", .9))
    for r in range(1, 21):
        _, y = hole(0, r, back)
        o.append(T(x0 - 10, y, str(r), 10, "end", col="#854F0B"))
    return "".join(o)

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', R(0, 0, W, H, 14, "#ffffff", "none"),
     T(30, 30, "keychan — todas as trilhas da placa perfurada (13 × 20 furos)", 18, w=700),
     T(30, 54, "Furos com nome de batalha naval: colunas A–M, linhas 1–20. No verso a placa está virada, então as letras ficam espelhadas.", 12, col="#5F5E5A"),
     T(FX + 143, 78, "FRENTE — lado dos componentes", 14, "middle", 700), T(FX + 143, 96, "(o lado virado para a tela)", 11, "middle", col="#5F5E5A"),
     T(BX + 143, 78, "VERSO — lado da solda", 14, "middle", 700), T(BX + 143, 96, "(o lado virado para a bateria)", 11, "middle", col="#5F5E5A")]
o.append(board(False)); o.append(board(True))

# ---------------- FRENTE ----------------
xl, _ = hole(2, 1); xr, _ = hole(10, 1)
ex0 = hole("D", 1)[0] - P * 0.55; ex1 = hole("J", 1)[0] + P * 0.55
o.append(R(ex0, Y0 - 2, ex1 - ex0, 8.9 * P, 6, "#2C2C2A", "#2C2C2A", 1, 'opacity=".82"'))
o.append(R((ex0 + ex1) / 2 - 1.75 * P, Y0 - 10, 3.5 * P, 2.6 * P, 4, SIL, "#5F5E5A"))
o.append(T((ex0 + ex1) / 2, Y0 + 5.6 * P, "ESP32", 14, "middle", 700, "#fff"))
left = ["G5", "G6", "G7", "G8", "G9", "G10", "G20", "G21"]; right = ["5V", "GND", "3V3", "G4", "G3", "G2", "G1", "G0"]
used = {"G5", "G6", "G7", "5V", "GND", "3V3", "G4", "G3", "G1", "G0"}
for i in range(8):
    for colL, lab, anch, dx in (("D", left[i], "start", 8), ("J", right[i], "end", -8)):
        x, y = hole(colL, i + 2)
        u = lab in used
        o.append(C(x, y, 5.5, "#E8C547" if u else "#5F5E5A", "#854F0B"))
        o.append(T(x + dx, y, lab, 10, anch, 700 if u else 400, "#fff" if u else "#888780"))
tx0 = hole("G", 1)[0] - 3.35 * P; tx1 = hole("G", 1)[0] + 3.35 * P; ty0 = hole("A", 10)[1] - 0.4 * P
o.append(R(tx0, ty0, tx1 - tx0, Y0 + 20 * P - ty0 + 2, 6, "#378ADD", "#185FA5", 1, 'opacity=".85"'))
o.append(R((tx0 + tx1) / 2 - 1.75 * P, Y0 + 17.6 * P, 3.5 * P, 2.7 * P, 4, SIL, "#5F5E5A"))
o.append(T((tx0 + tx1) / 2, Y0 + 14.8 * P, "U2 TP4056", 14, "middle", 700, "#fff"))
pads = []
for i, (lab, col) in enumerate((("OUT+", RED), ("B+", RED), ("B−", BLK), ("OUT−", BLK))):
    px = tx0 + (i + .5) * (tx1 - tx0) / 4; py = ty0 + 12
    pads.append((px, py))
    o += [R(px - 14, py - 8, 28, 16, 3, "#fff", col, 1.5), T(px, py, lab, 9, "middle", 700, col)]
bx, by6 = hole("B", 6); _, by9 = hole("B", 9)
o.append(R(FX + 2, by6 - 10, 2 * P - 6, by9 - by6 + 20, 4, "#CECBF6", LIL, 1.5))
o.append(R(FX - 12, (by6 + by9) / 2 - 9, 14, 18, 2, LIL, LIL))
o.append(T(FX + P - 2, (by6 + by9) / 2, "SW1", 10, "middle", 700, "#3C3489"))
o += [C(bx, by6, 5, LIL, "#3C3489"), C(bx, by9, 5, BLK, BLK)]
# P1/P2: pernas curtas dos pads do TP4056 até a placa
c10 = hole("C", 10); l11 = hole("L", 11)
o.append(PL([pads[0], (c10[0], pads[0][1]), c10], RED, 4)); o.append(C(c10[0], c10[1], 5, RED, RED))
o.append(PL([pads[3], (l11[0], pads[3][1]), l11], BLK, 4)); o.append(C(l11[0], l11[1], 5, BLK, BLK))
# F5: fios da tela entram nestes furos
TELA = [("VCC", "K4", "#7F77DD"), ("GND", "M5", "#B4B2A9"), ("DIN", "C3", "#639922"), ("CLK", "K5", "#EF9F27"),
        ("CS", "C4", "#E3C036"), ("DC", "K8", "#378ADD"), ("RST", "K9", "#E24B4A"), ("BL", "K6", "#888780")]
for nome, spec, col in TELA:
    x, y = hole(spec[0], int(spec[1:]))
    o.append(C(x, y, 6, col, "#2C2C2A", 1.2))
for lab, x, y, col in (("P1", c10[0] - 40, c10[1] + 2, RED), ("P2", l11[0] + 2, l11[1] + 22, BLK), ("F3", FX - 2, by9 + 24, LIL)):
    o += [C(x + 14, y, 10, col, col), T(x + 14, y + 1, lab, 9, "middle", 700, "#fff")]
x, y = hole("C", 3); o.append(T(x - 10, y, "tela", 9, "end", 700, "#3B6D11"))

# ---------------- VERSO ----------------
for colL in "DJ":
    for r in range(2, 10):
        lab = (left if colL == "D" else right)[r - 2]
        x, y = hole(colL, r, True)
        o.append(C(x, y, 6, "#D3D1C7" if lab in used else "#EDEBE5", "#888780"))
for spec in ["B6", "B9", "C10", "L11"] + [t[1] for t in TELA]:
    x, y = hole(spec[0], int(spec[1:]), True)
    o.append(C(x, y, 6, "#D3D1C7", "#888780"))
TR = [("T1", "#7F77DD", ["B6", "A6", "A5", "A4", "A3", "A2", "A1", "B1", "C1", "D1", "D2"], "A4", -26, 0),
      ("T2", RED, ["C10", "D10", "E10", "F10", "G10", "H10", "H9", "H8", "H7", "H6", "H5", "H4", "H3", "H2", "I2", "J2"], "H6", 0, 0),
      ("T3", "#2C2C2A", ["B9", "A9", "A10", "A11", "A12", "B12", "C12", "D12", "E12", "F12", "G12", "H12", "I12", "J12", "K12", "L12", "M12"], "F12", 0, 22),
      ("T3", "#2C2C2A", ["L11", "L12"], None, 0, 0),
      ("T3", "#2C2C2A", ["M12", "M11", "M10", "M9", "M8", "M7", "M6", "M5", "M4", "M3", "L3", "K3", "J3"], "M8", -26, 0),
      ("T4", "#7F77DD", ["K4", "J4"], None, 0, 0), ("T5", "#EF9F27", ["K5", "J5"], None, 0, 0), ("T6", "#888780", ["K6", "J6"], None, 0, 0),
      ("T7", "#378ADD", ["K8", "J8"], None, 0, 0), ("T8", "#E24B4A", ["K9", "J9"], None, 0, 0),
      ("T9", "#639922", ["C3", "D3"], None, 0, 0), ("T10", "#E3C036", ["C4", "D4"], None, 0, 0)]
for lab, col, spec, tag, dx, dy in TR:
    pts = path(spec, True)
    o.append(PL(pts, SIL, 11)); o.append(PL(pts, col, 4))
    if tag:
        x, y = hole(tag[0], int(tag[1:]), True)
        o += [C(x + dx, y + dy, 11, col, col), T(x + dx, y + dy + 1, lab, 9, "middle", 700, "#fff")]
for spec, lab, dx in (("D2", "G5", 14), ("J3", "GND", -12), ("J2", "5V", -12), ("B6", "botão", 12), ("B9", "botão", 12), ("L11", "OUT−", -12), ("C10", "OUT+", 12)):
    x, y = hole(spec[0], int(spec[1:]), True)
    o.append(T(x + dx, y - 12, lab, 9, "end" if dx < 0 else "start", 700, "#5F5E5A"))
o.append(T(BX + 143, Y0 + 20 * P + 22, "Pontes T4–T10: do furo do fio da tela até o pino ao lado.", 10, "middle", col="#5F5E5A"))
o.append(T(FX + 143, Y0 + 20 * P + 22, "Amarelo = pino do ESP32 · bolinha colorida = fio da tela · P = perna do TP4056.", 10, "middle", col="#5F5E5A"))

# ---------------- LISTA ----------------
lx, ly = 790, 100
rows = [("FRENTE (pernas e fios)", None, None),
        ("P1", RED, "OUT+ do TP4056 → furo C10 (perna curta)"),
        ("P2", BLK, "OUT− do TP4056 → furo L11 (perna curta)"),
        ("F3", LIL, "botão: terminais nos furos B6 e B9"),
        ("F4", RED, "bateria: vermelho → B+, preto → B−"), ("", None, "(direto no TP4056, fora da placa)"),
        ("F5", "#378ADD", "tela: cada fio num furo"), ("", None, "VCC→K4  GND→M5  DIN→C3  CLK→K5"), ("", None, "CS→C4  DC→K8  RST→K9  BL→K6"),
        (None, None, None),
        ("VERSO (todas as trilhas)", None, None),
        ("T1", "#7F77DD", "G5: B6–A6…A1–B1–C1–D1–D2"),
        ("T2", RED, "5V: C10–D10…H10–H9…H2–I2–J2"),
        ("T3", BLK, "GND: B9–A9…A12–B12…M12"), ("", None, "L11–L12 · M12–M11…M3–L3–K3–J3"),
        ("T4", "#7F77DD", "3V3: K4–J4"), ("T5", "#EF9F27", "G4: K5–J5"), ("T6", "#888780", "G3: K6–J6"),
        ("T7", "#378ADD", "G1: K8–J8"), ("T8", "#E24B4A", "G0: K9–J9"), ("T9", "#639922", "G6: C3–D3"), ("T10", "#E3C036", "G7: C4–D4"),
        (None, None, None),
        ("Teste com multímetro (bip)", None, None),
        ("", None, "bipa: C10↔J2 · B6↔D2 · B9↔J3 · L11↔J3"), ("", None, "bipa: M5↔J3 · cada furo da tela ↔ seu pino"),
        ("", None, "NÃO bipa: J2 (5V) ↔ J3 (GND)"), ("", None, "NÃO bipa: J4 (3V3) ↔ J3 (GND)"),
        ("", None, "NÃO bipa: furos vizinhos de trilhas diferentes")]
for k, col, txt in rows:
    if k is None and txt is None: ly += 10; continue
    if col is None and txt is None:
        o.append(T(lx, ly, k, 13, w=700)); ly += 22; continue
    if k:
        o += [C(lx + 10, ly, 10, col, col), T(lx + 10, ly + 1, k, 9, "middle", 700, "#fff")]
    o.append(T(lx + 28, ly, txt, 11.5, w=700 if k else 400, col="#2c2c2a" if k else "#444441")); ly += 20
o.append("</svg>")
open(OUT, "w").write("\n".join(o))
print("ok", os.path.abspath(OUT))
