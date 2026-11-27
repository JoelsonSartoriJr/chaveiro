"""Gera as imagens do manual (docs/img/manual/passo-XX.svg). Rode: python3 docs/tools/gerar_manual.py"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "manual")
os.makedirs(OUT, exist_ok=True)
FONT = 'font-family="Helvetica,Arial,sans-serif"'
W, H = 860, 520
INK, MUT = "#2c2c2a", "#5F5E5A"
LIL, LILD, LILL = "#7F77DD", "#3C3489", "#EEEDFE"
RED, BLK, GRN, ORG, YEL, BLU, GRY, WHT = "#E24B4A", "#444441", "#639922", "#EF9F27", "#E3C036", "#378ADD", "#888780", "#B4B2A9"

def T(x, y, s, size=13, anchor="start", w=400, col=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" dominant-baseline="central" {FONT}>{s}</text>'
def R(x, y, w, h, rx=4, fill="#fff", stroke=INK, sw=1, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def C(x, y, r, fill="#fff", stroke=INK, sw=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def L(pts, col=INK, sw=2, dash=None, arrow=False):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else "") + (' marker-end="url(#ar)"' if arrow else "") + "/>")
def ARROW(x0, y0, x1, y1, col=LIL):
    return L([(x0, y0), (x1, y1)], col, 3, arrow=True)
def BADGE(x, y, s, col=LIL, tcol="#fff", size=12):
    w = len(s) * size * 0.58 + 22
    return R(x - w / 2, y - 13, w, 26, 13, col, col) + T(x, y, s, size, "middle", 700, tcol)

# ---------------- ícones de peças (caixa 44x34) ----------------
def icon(kind, x, y):
    o = []
    if kind == "esp":
        o += [R(x + 6, y + 2, 32, 30, 3, "#2C2C2A", "#2C2C2A"), R(x + 15, y, 14, 8, 2, WHT, MUT)]
    elif kind == "tp":
        o += [R(x + 4, y + 6, 36, 22, 3, BLU, "#185FA5"), R(x, y + 12, 9, 10, 2, WHT, MUT)]
    elif kind == "btn":
        o += [R(x + 12, y + 10, 20, 14, 2, "#CECBF6", LIL), R(x + 18, y + 4, 8, 6, 1, LIL, LIL)]
    elif kind == "tela":
        o += [R(x + 8, y + 1, 28, 33, 4, "#26215C", LIL)]
    elif kind == "bat":
        o += [R(x + 4, y + 4, 36, 26, 3, "#E1F5EE", "#0F6E56"), L([(x + 4, y + 10), (x - 2, y + 8)], RED, 2), L([(x + 4, y + 14), (x - 2, y + 14)], INK, 2), L([(x + 4, y + 18), (x - 2, y + 20)], YEL, 2)]
    elif kind == "placa":
        o += [R(x + 6, y + 1, 32, 32, 2, "#F4E3C1", "#BA7517")]
        o += [C(x + 12 + i * 7, y + 7 + j * 7, 1.4, "#fff", "#BA7517", .8) for i in range(4) for j in range(4)]
    elif kind == "fio":
        o += [L([(x + 4, y + 26), (x + 16, y + 8), (x + 28, y + 26), (x + 40, y + 8)], RED, 3)]
    elif kind == "fita":
        o += [C(x + 22, y + 17, 15, "#FAC775", "#854F0B"), C(x + 22, y + 17, 6, "#fff", "#854F0B")]
    elif kind == "ferro":
        o += [L([(x + 4, y + 30), (x + 30, y + 8)], MUT, 6), L([(x + 30, y + 8), (x + 40, y + 2)], "#BA7517", 3)]
    elif kind == "pinos":
        o += [L([(x + 10 + i * 8, y + 4), (x + 10 + i * 8, y + 30)], "#BA7517", 2.5) for i in range(4)]
    elif kind == "pc":
        o += [R(x + 6, y + 2, 32, 22, 2, "#E6F1FB", BLU), L([(x + 2, y + 28), (x + 42, y + 28)], INK, 3)]
    elif kind == "cel":
        o += [R(x + 13, y, 18, 34, 4, "#fff", INK), R(x + 16, y + 4, 12, 22, 1, LILL, LIL)]
    elif kind == "frente":
        o += [R(x + 6, y + 1, 32, 33, 7, "#E4DCFA", LIL), R(x + 12, y + 8, 20, 18, 3, "#26215C", LIL)]
    elif kind == "tampa":
        o += [R(x + 6, y + 1, 32, 33, 7, "#E4DCFA", LIL)]
    elif kind == "argola":
        o += [C(x + 22, y + 17, 13, "none", MUT, 3)]
    elif kind == "estilete":
        o += [L([(x + 4, y + 30), (x + 28, y + 6)], ORG, 7), L([(x + 28, y + 6), (x + 38, y + 0)], GRY, 3)]
    elif kind == "alicate":
        o += [L([(x + 6, y + 32), (x + 22, y + 14), (x + 30, y + 2)], "#D85A30", 4), L([(x + 38, y + 32), (x + 22, y + 14), (x + 14, y + 2)], "#D85A30", 4)]
    elif kind == "multi":
        o += [R(x + 10, y, 24, 34, 4, YEL, "#854F0B"), R(x + 14, y + 4, 16, 9, 1, "#fff", INK)]
    elif kind == "cola":
        o += [R(x + 4, y + 12, 26, 10, 3, GRY, INK), L([(x + 30, y + 17), (x + 40, y + 17)], INK, 2)]
    elif kind == "usb":
        o += [R(x + 4, y + 13, 14, 8, 3, WHT, MUT), L([(x + 18, y + 17), (x + 40, y + 17)], INK, 3)]
    return "".join(o)

def card(n, title, parts, art, warn=None, part=None):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1L9 5L1 9z" fill="context-stroke"/></marker></defs>',
         R(0, 0, W, H, 16, "#ffffff", "#D3D1C7"), R(0, 0, 250, H, 16, "#F7F5FE", "none", 0), R(234, 0, 16, H, 0, "#F7F5FE", "none", 0),
         C(64, 66, 40, LIL, LIL), T(64, 68, str(n), 40, "middle", 700, "#fff")]
    if part: o.append(T(120, 50, part, 11, "start", 700, LIL))
    words, lines, cur = title.split(), [], ""
    for wd in words:
        if len(cur + " " + wd) > 15 and cur: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur)
    for i, ln in enumerate(lines[:3]): o.append(T(120, 70 + i * 18, ln, 15, "start", 700))
    y = 140
    if parts:
        o.append(T(24, y, "Você vai precisar", 12, "start", 700, MUT)); y += 18
        for kind, name, q in parts:
            o += [R(20, y, 210, 42, 8, "#fff", "#D3D1C7"), icon(kind, 26, y + 4), T(78, y + 21, name, 12), T(220, y + 21, q, 13, "end", 700, LILD)]
            y += 48
    if warn:
        o += [R(270, H - 58, W - 290, 42, 10, "#FCEBEB", RED), T(290, H - 37, "⚠ " + warn, 13, "start", 700, "#791F1F")]
    o.append(art)
    o.append("</svg>")
    return "\n".join(o)

# ---------------- placa perfurada (vista do lado dos componentes) ----------------
P = 12.0  # px por furo (2,54 mm)
def board(x0, y0, p=P, esp=False, tp=False, btn=False, power=False, btnw=False, disp=False, bat=False, cut=True, hl=None, back=False):
    o = []
    bw, bh, n = 13 * p, 20 * p, 2 * p
    if cut and back:   # verso: o canto recortado aparece à esquerda
        o.append(f'<path d="M{x0+n} {y0} H{x0+bw} V{y0+bh} H{x0} V{y0+n} H{x0+n} Z" fill="#F4E3C1" stroke="#BA7517" stroke-width="1.5"/>')
    elif cut:
        o.append(f'<path d="M{x0} {y0} H{x0+bw-n} V{y0+n} H{x0+bw} V{y0+bh} H{x0} Z" fill="#F4E3C1" stroke="#BA7517" stroke-width="1.5"/>')
    else:
        o.append(R(x0, y0, bw, bh, 2, "#F4E3C1", "#BA7517", 1.5))
    hx = lambda c: x0 + p / 2 + c * p
    hy = lambda r: y0 + p / 2 + r * p
    for c in range(13):
        for r in range(20):
            if cut and r < 2 and ((c <= 1) if back else (c >= 11)): continue
            o.append(C(hx(c), hy(r), p * 0.2, "#fff", "#BA7517", .8))
    if back:
        o.append(R(x0 + 10, y0 + 14, bw - 20, bh - 28, 4, "#FAC775", "#854F0B", 1, 'opacity=".85"'))
        o.append(T(x0 + bw / 2, y0 + bh / 2, "fita isolante", 14, "middle", 700, "#633806"))
        return "".join(o), hx, hy
    if esp:
        hi = 'stroke-width="3"' if hl == "esp" else ""
        o.append(R(hx(6) - 3.55 * p, y0 - 0.1 * p, 7.1 * p, 8.9 * p, 5, "#2C2C2A", "#7F77DD" if hl == "esp" else "#2C2C2A", 3 if hl == "esp" else 1))
        o.append(R(hx(6) - 1.8 * p, y0 - 0.5 * p, 3.6 * p, 3 * p, 3, WHT, MUT))
        o.append(T(hx(6), y0 + 5.2 * p, "ESP32", p * .8, "middle", 700, "#fff"))
        for r in range(1, 9):
            o += [C(hx(3), hy(r), p * .28, "#E8C547", "#854F0B"), C(hx(9), hy(r), p * .28, "#E8C547", "#854F0B")]
        lab = ["G5", "G6", "G7", "", "", "", "", ""], ["5V", "GND", "3V3", "G4", "G3", "", "G1", "G0"]
        for i in range(8):
            if lab[0][i]: o.append(T(hx(3) + p * .45, hy(i + 1), lab[0][i], p * .5, "start", 700, "#fff"))
            if lab[1][i]: o.append(T(hx(9) - p * .45, hy(i + 1), lab[1][i], p * .5, "end", 700, "#fff"))
    if tp:
        o.append(R(hx(6) - 3.35 * p, y0 + 9.1 * p, 6.7 * p, 10.95 * p, 5, BLU, LIL if hl == "tp" else "#185FA5", 3 if hl == "tp" else 1))
        o.append(R(hx(6) - 1.8 * p, y0 + 17.6 * p, 3.6 * p, 2.6 * p, 3, WHT, MUT))
        o.append(T(hx(6), y0 + 14.5 * p, "TP4056", p * .8, "middle", 700, "#fff"))
        for i, (lb, col) in enumerate((("OUT+", RED), ("B+", RED), ("B−", BLK), ("OUT−", BLK))):
            px = hx(6) - 3.35 * p + (i + .5) * 6.7 * p / 4
            o += [R(px - .78 * p, y0 + 9.5 * p, 1.56 * p, 1.2 * p, 2, "#fff", col, 1.2), T(px, y0 + 10.1 * p, lb, p * .42, "middle", 700, col)]
    if btn:
        o.append(R(x0 + 2, hy(6.85) - 2.4 * p, 2 * p, 4.8 * p, 3, "#CECBF6", LIL, 3 if hl == "btn" else 1))
        o.append(R(x0 - 0.7 * p, hy(6.85) - 0.6 * p, 0.9 * p, 1.2 * p, 1, LIL, LIL))
    pad = lambda i: (hx(6) - 3.35 * p + (i + .5) * 6.7 * p / 4, y0 + 9.5 * p)
    if power:
        o.append(L([pad(0), (hx(2), pad(0)[1]), (hx(2), hy(9))], RED, p * .3))
        o.append(C(hx(2), hy(9), p * .3, RED, RED))
        o.append(L([pad(3), (hx(11), pad(3)[1]), (hx(11), hy(10))], BLK, p * .3))
        o.append(C(hx(11), hy(10), p * .3, BLK, BLK))
    if btnw:
        o += [C(hx(1), hy(5), p * .32, LIL, "#3C3489"), C(hx(1), hy(8), p * .32, BLK, BLK)]
    if bat:
        o.append(L([(hx(11.5), y0 - 3 * p), (hx(11.5), hy(1)), (hx(12), hy(3)), (hx(12), hy(8.3)), (pad(1)[0], hy(8.3)), pad(1)], RED, p * .32))
        o.append(L([(hx(12), y0 - 3 * p), (hx(12.4), hy(1.5)), (hx(12.4), hy(8.0) - 4), (pad(2)[0], hy(8.0) - 4), pad(2)], BLK, p * .32, "5 3"))
    return "".join(o), hx, hy

def disp_wires(hx, hy, p, x_from):
    cols = {"3V3": (3, LIL), "GND": (2, WHT), "G6": (-2, GRN), "G4": (4, ORG), "G7": (-3, YEL), "G1": (7, BLU), "G0": (8, RED), "G3": (5, GRY)}
    o = []
    for i, (name, (row, col)) in enumerate(cols.items()):
        if row > 0: tx, ty = hx(9), hy(row)
        else: tx, ty = hx(3), hy(-row)
        o.append(L([(x_from, 120 + i * 30), ((x_from + tx) / 2, 120 + i * 30), (tx, ty)], col, 3))
    return "".join(o)

# ---------------- desenhos de cada passo ----------------
AX, AY = 290, 80   # canto da área do desenho
def frente_front(x, y, s=4.2, win=True):
    o = [R(x, y, 37.6 * s, 55.1 * s, 4.2 * s, "#E4DCFA", LIL, 1.5)]
    o.append(R(x + (37.6 / 2 - 12 - 3.6) * s, y - 6.3 * s, 7.2 * s, 7.6 * s, 3.6 * s, "#E4DCFA", LIL, 1.5))
    o.append(C(x + (37.6 / 2 - 12) * s, y - 3.5 * s, 1.7 * s, "#fff", LIL))
    if win: o.append(R(x + 4.4 * s, y + 10.75 * s, 28.8 * s, 33.6 * s, 4 * s, "#26215C", LIL))
    return "".join(o)
def frente_back(x, y, s=4.2, posts=True):
    o = [R(x, y, 37.6 * s, 55.1 * s, 4.2 * s, "#E4DCFA", LIL, 1.5), R(x + 1.3 * s, y + 1.3 * s, 35 * s, 52.5 * s, 2.3 * s, "#F7F5FE", LIL)]
    o.append(R(x + (37.6 / 2 + 12 - 3.6) * s, y - 6.3 * s, 7.2 * s, 7.6 * s, 3.6 * s, "#E4DCFA", LIL, 1.5))
    o.append(C(x + (37.6 / 2 + 12) * s, y - 3.5 * s, 1.7 * s, "#fff", LIL))
    # lingueta do botão na parede da direita (vista por trás)
    o.append(L([(x + 37.6 * s - 0.6 * s, y + (27.55 - 11.6) * s), (x + 37.6 * s - 0.6 * s, y + (27.55 - 4.4) * s)], LIL, 3))
    if posts:
        for (px, py) in ((33.8, 1.3), (1.3, 51.3), (33.8, 51.3)):   # vista de trás: o canto livre fica em cima à esquerda
            o.append(R(x + px * s, y + py * s, 2.5 * s, 2.5 * s, 2, LIL, LIL))
    o.append(R(x + (18.8 - 16.8) * s, y + (27.55 - 20.6) * s, 33.6 * s, 41.2 * s, 2, "none", LIL, 1.5, 'stroke-dasharray="4 3"'))
    return "".join(o)

steps = []
# 1
def a1():
    o = [R(AX + 40, AY, 400, 330, 10, "#F1EFE8", MUT, 1.5)]
    o += [L([(AX + 40 + i * 40, AY), (AX + 40 + i * 40, AY + 330)], "#D3D1C7", 1) for i in range(1, 10)]
    o += [L([(AX + 40, AY + i * 33), (AX + 440, AY + i * 33)], "#D3D1C7", 1) for i in range(1, 10)]
    o.append(frente_front(AX + 150, AY + 70, 3.3))
    o.append(R(AX + 290, AY + 70, 37.6 * 3.3, 55.1 * 3.3, 14, "#E4DCFA", LIL, 1.5))
    o += [T(AX + 212, AY + 290, "Frente", 13, "middle", 700), T(AX + 352, AY + 290, "Tampa", 13, "middle", 700)]
    chips = ["A1", "PLA", "0,2 mm", "3 paredes", "15 %", "sem suporte"]
    x = AX + 30
    for c in chips:
        o.append(BADGE(x + len(c) * 4 + 12, AY + 362, c, LILL, LILD)); x += len(c) * 8 + 36
    return "".join(o)
steps.append((1, "Imprimir as 2 peças", [("pc", "keychan_placa_A1.3mf", "1"), ("frente", "PLA (~20 g)", "")], a1(), None, "IMPRIMIR"))
# 2
def a2():
    o = [frente_back(AX + 140, AY + 40, 4.6)]
    s = 4.6; x, y = AX + 140, AY + 40
    o += [ARROW(AX + 470, AY + 175, x + 37 * s + 6, y + 19.5 * s), T(AX + 470, AY + 145, "lingueta do botão:", 12, "middle", 700),
          T(AX + 470, AY + 161, "passe o estilete nas frestas", 11, "middle", col=MUT)]
    o += [ARROW(AX + 470, AY + 40, x + 18.8 * s, y + 0.5 * s), T(AX + 470, AY + 24, "furo USB-C de cima", 12, "middle", 700)]
    o += [ARROW(AX + 470, AY + 330, x + 18.8 * s, y + 55 * s), T(AX + 470, AY + 346, "furo USB-C de baixo", 12, "middle", 700)]
    o += [T(AX + 236, AY + 390, "Frente vista por trás (aberta). A lingueta tem que balançar solta.", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((2, "Limpar as rebarbas", [("frente", "Frente impressa", "1"), ("estilete", "Estilete", "1")], a2(), None, "IMPRIMIR"))
# 3
def a3():
    b, hx, hy = board(AX + 170, AY + 20, 15, cut=True)
    o = [b]
    o += [L([(AX + 150, AY + 20 + 20 * 15), (AX + 170 + 13 * 15 + 20, AY + 20 + 20 * 15)], RED, 2, "6 4"), L([(AX + 170 + 13 * 15, AY), (AX + 170 + 13 * 15, AY + 20 + 20 * 15 + 20)], RED, 2, "6 4")]
    o += [R(AX + 170 + 11 * 15, AY + 20, 30, 30, 2, "none", RED, 2, 'stroke-dasharray="4 3"'), T(AX + 170 + 12 * 15, AY + 6, "cortar 2×2", 11, "middle", 700, RED)]
    o += [T(AX + 120, AY + 170, "13 furos", 14, "end", 700), T(AX + 120, AY + 188, "de largura", 11, "end", col=MUT),
          T(AX + 470, AY + 170, "20 furos", 14, "start", 700), T(AX + 470, AY + 188, "de altura", 11, "start", col=MUT),
          T(AX + 270, AY + 360, "≈ 33 × 51 mm — corte no meio da fileira seguinte e lixe a borda", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((3, "Cortar a placa perfurada", [("placa", "Placa perfurada", "1"), ("alicate", "Alicate ou serra", "1")], a3(), None, "PREPARAR"))
# 4
def a4():
    o = [R(AX + 20, AY + 30, 90, 120, 8, "#26215C", LIL), T(AX + 65, AY + 90, "tela", 13, "middle", 700, "#fff")]
    cols = [LIL, WHT, GRN, ORG, YEL, BLU, RED, GRY]
    for i, c in enumerate(cols):
        o.append(L([(AX + 110, AY + 50 + i * 10), (AX + 300, AY + 50 + i * 10)], c, 3))
    o += [L([(AX + 230, AY + 30), (AX + 230, AY + 140)], RED, 2, "5 4"), T(AX + 230, AY + 20, "corte aqui (~6 cm da tela)", 12, "middle", 700, RED),
          T(AX + 330, AY + 90, "desencape 2 mm", 12, "start", col=MUT)]
    o += [R(AX + 20, AY + 220, 130, 90, 6, "#E1F5EE", "#0F6E56"), T(AX + 85, AY + 265, "bateria", 13, "middle", 700, "#085041")]
    for i, c in enumerate((RED, INK, YEL)):
        o.append(L([(AX + 150, AY + 245 + i * 18), (AX + 330, AY + 245 + i * 18)], c, 3))
    o += [R(AX + 330, AY + 236, 26, 46, 3, "#fff", MUT), L([(AX + 300, AY + 220), (AX + 300, AY + 310)], RED, 2, "5 4"),
          T(AX + 300, AY + 208, "corte o conector", 12, "middle", 700, RED),
          R(AX + 250, AY + 274, 24, 12, 3, "#FAC775", "#854F0B"), T(AX + 380, AY + 281, "amarelo: isole (não usa)", 12, "start", 700, "#854F0B"),
          T(AX + 380, AY + 245, "vermelho = +", 12, "start", 700, RED), T(AX + 380, AY + 263, "preto = −", 12, "start", 700, INK)]
    return "".join(o)
steps.append((4, "Preparar os fios", [("tela", "Tela 1.69\"", "1"), ("bat", "Bateria 1800 mAh", "1"), ("fita", "Fita isolante", "")], a4(), None, "PREPARAR"))
# 5
def a5():
    o = [R(AX + 20, AY + 60, 220, 140, 8, "#E6F1FB", BLU, 1.5), R(AX, AY + 205, 260, 14, 4, GRY, MUT),
         T(AX + 130, AY + 110, "$ cd firmware", 13, "middle", 700, "#0C447C"), T(AX + 130, AY + 134, "$ pio run -t upload", 13, "middle", 700, "#0C447C")]
    o += [L([(AX + 260, AY + 180), (AX + 340, AY + 180), (AX + 360, AY + 150), (AX + 420, AY + 150)], INK, 4)]
    o += [R(AX + 420, AY + 70, 120, 150, 8, "#2C2C2A", "#2C2C2A"), R(AX + 408, AY + 135, 22, 30, 4, WHT, MUT), T(AX + 480, AY + 150, "ESP32", 14, "middle", 700, "#fff")]
    o += [T(AX + 480, AY + 245, "a tela mostra o olho 👁", 12, "middle", col=MUT)]
    o += [BADGE(AX + 260, AY + 300, "SEM a bateria ligada", RED)]
    return "".join(o)
steps.append((5, "Gravar o firmware (1ª vez)", [("pc", "PC com PlatformIO", "1"), ("usb", "Cabo USB-C", "1"), ("esp", "ESP32-C3 Super Mini", "1")], a5(),
              "Só grave pelo USB do ESP32 com a bateria DESCONECTADA.", "GRAVAR"))
# 6
def a6():
    b, hx, hy = board(AX + 40, AY + 20, 15, esp=True, hl="esp"); o = [b]
    o += [R(AX + 320, AY + 40, 220, 150, 8, "#F7F5FE", "#D3D1C7"), T(AX + 430, AY + 60, "Detalhe de lado", 12, "middle", 700)]
    o += [R(AX + 340, AY + 110, 180, 10, 1, "#F4E3C1", "#BA7517"), R(AX + 350, AY + 96, 160, 8, 1, "#2C2C2A", "#2C2C2A")]
    o += [L([(AX + 365 + i * 22, AY + 86), (AX + 365 + i * 22, AY + 132)], "#BA7517", 3) for i in range(7)]
    o += [T(AX + 430, AY + 150, "pino sem o plástico preto:", 11, "middle", col=MUT), T(AX + 430, AY + 166, "ESP32 rente à placa, corte atrás", 11, "middle", col=MUT)]
    o += [T(AX + 430, AY + 230, "USB-C rente à borda de cima", 13, "middle", 700), T(AX + 430, AY + 250, "centralizado (fileiras a 6 furos)", 12, "middle", col=MUT),
          T(AX + 430, AY + 290, "solde: 5V, GND, 3V3, G0, G1,", 12, "middle"), T(AX + 430, AY + 308, "G3, G4, G5, G6, G7", 12, "middle")]
    return "".join(o)
steps.append((6, "Soldar o ESP32 na placa", [("esp", "ESP32-C3 Super Mini", "1"), ("pinos", "Pinos sem plástico", "16"), ("ferro", "Ferro de solda", "")], a6(), None, "SOLDAR"))
# 7
def a7():
    b, hx, hy = board(AX + 40, AY + 20, 15, esp=True, tp=True, hl="tp"); o = [b]
    o += [T(AX + 400, AY + 200, "TP4056 com os componentes", 13, "middle", 700), T(AX + 400, AY + 220, "para cima e o USB-C rente", 13, "middle", 700),
          T(AX + 400, AY + 240, "à borda de baixo", 13, "middle", 700), T(AX + 400, AY + 270, "cole com fita dupla face fina", 12, "middle", col=MUT),
          T(AX + 400, AY + 300, "OUT+ B+ B− OUT− ficam no meio", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((7, "Colar o TP4056", [("tp", "TP4056 USB-C", "1"), ("fita", "Fita dupla face", "")], a7(), None, "SOLDAR"))
# 8
def a8():
    b, hx, hy = board(AX + 60, AY + 20, 15, esp=True, tp=True, btn=True, hl="btn"); o = [b]
    o += [ARROW(AX + 10, AY + 200, AX + 52, hy(6.85)), T(AX + 10, AY + 220, "haste para fora", 11, "middle", 700, LILD)]
    o += [T(AX + 420, AY + 180, "Botão 3×6×5 deitado na", 13, "middle", 700), T(AX + 420, AY + 200, "borda esquerda, ao lado", 13, "middle", 700),
          T(AX + 420, AY + 220, "do ESP32", 13, "middle", 700), T(AX + 420, AY + 250, "a haste passa um pouco da borda", 12, "middle", col=MUT),
          T(AX + 420, AY + 270, "uma gota de cola segura", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((8, "Colar o botão", [("btn", "Botão tátil 3×6×5", "1"), ("cola", "Cola", "")], a8(), None, "SOLDAR"))
# 9
def a9():
    b, hx, hy = board(AX + 40, AY + 20, 15, esp=True, tp=True, btn=True, power=True); o = [b]
    o += [L([(AX + 330, AY + 150), (AX + 380, AY + 150)], RED, 4), T(AX + 390, AY + 150, "OUT+ → furo C10", 14, "start", 700, RED),
          L([(AX + 330, AY + 190), (AX + 380, AY + 190)], BLK, 4), T(AX + 390, AY + 190, "OUT− → furo L11", 14, "start", 700, BLK),
          T(AX + 390, AY + 240, "pernas curtas de fio", 12, "start", col=MUT), T(AX + 390, AY + 258, "(veja trilhas.svg)", 12, "start", col=MUT)]
    return "".join(o)
steps.append((9, "Pernas do TP4056", [("fio", "Fio fino (~1 cm)", "2")], a9(), None, "SOLDAR"))
# 10
def back_traces(x0, y0, p):
    """Verso da placa (espelhado) com as trilhas T1 e T2."""
    COLS = "ABCDEFGHIJKLM"
    def h(c, r): return x0 + p / 2 + (12 - COLS.index(c)) * p, y0 + p / 2 + (r - 1) * p
    bw, bh, n = 13 * p, 20 * p, 2 * p
    o = [f'<path d="M{x0+n} {y0} H{x0+bw} V{y0+bh} H{x0} V{y0+n} H{x0+n} Z" fill="#F4E3C1" stroke="#BA7517" stroke-width="1.5"/>']
    for ci, Lt in enumerate(COLS):
        o.append(T(h(Lt, 1)[0], y0 - 10, Lt, 9, "middle", 700, "#854F0B"))
        for r in range(1, 21):
            if Lt in "LM" and r <= 2: continue
            o.append(C(*h(Lt, r), p * .2, "#fff", "#BA7517", .8))
    for Lt in "DJ":
        for r in range(2, 10): o.append(C(*h(Lt, r), p * .3, "#D3D1C7", "#888780"))
    for spec in ("B6", "B9", "C10", "L11", "K4", "M5", "C3", "K5", "C4", "K8", "K9", "K6"): o.append(C(*h(spec[0], int(spec[1:])), p * .3, "#D3D1C7", "#888780"))
    def tr(spec, col):
        pts = [h(x[0], int(x[1:])) for x in spec]
        return L(pts, "#B4B2A9", p * .55) + L(pts, col, p * .22)
    o.append(tr(["B6", "A6", "A5", "A4", "A3", "A2", "A1", "B1", "C1", "D1", "D2"], LIL))
    o.append(tr(["C10", "D10", "E10", "F10", "G10", "H10", "H9", "H8", "H7", "H6", "H5", "H4", "H3", "H2", "I2", "J2"], RED))
    o.append(tr(["B9", "A9", "A10", "A11", "A12", "B12", "C12", "D12", "E12", "F12", "G12", "H12", "I12", "J12", "K12", "L12", "M12"], BLK))
    o.append(tr(["L11", "L12"], BLK))
    o.append(tr(["M12", "M11", "M10", "M9", "M8", "M7", "M6", "M5", "M4", "M3", "L3", "K3", "J3"], BLK))
    for a_, b_, col in (("K4", "J4", LIL), ("K5", "J5", ORG), ("K6", "J6", GRY), ("K8", "J8", BLU), ("K9", "J9", RED), ("C3", "D3", GRN), ("C4", "D4", YEL)):
        o.append(tr([a_, b_], col))
    for spec, lab, dx in (("D2", "G5", 10), ("J3", "GND", -10), ("J2", "5V", -10), ("B6", "botão", 10), ("B9", "botão", 10), ("L11", "OUT−", -10), ("C10", "OUT+", 10)):
        x, y = h(spec[0], int(spec[1:]))
        o.append(T(x + dx, y - p * .6, lab, 9, "end" if dx < 0 else "start", 700, MUT))
    return "".join(o)

def a10():
    o = [back_traces(AX + 60, AY + 20, 15), T(AX + 157, AY + 340, "VERSO (lado da solda, espelhado)", 12, "middle", 700)]
    o += [T(AX + 335, AY + 80, "T1 G5: B6→A6…A1→D1→D2", 12, "start", 700, LILD),
          T(AX + 335, AY + 102, "T2 5V: C10→linha 10→H10", 12, "start", 700, RED),
          T(AX + 335, AY + 120, "→coluna H→H2→I2→J2", 12, "start", 700, RED),
          T(AX + 335, AY + 142, "T3 GND: B9→A9…A12→linha 12", 12, "start", 700, BLK),
          T(AX + 335, AY + 160, "→M12→coluna M→M3→J3", 12, "start", 700, BLK),
          T(AX + 335, AY + 182, "T4–T10: pontes da tela", 12, "start", 700),
          T(AX + 335, AY + 215, "bip: J2 (5V) ↔ J3 (GND)", 12, "start", 700, RED), T(AX + 335, AY + 233, "NÃO pode bipar", 12, "start", 700, RED),
          T(AX + 335, AY + 268, "mapa furo a furo: trilhas.svg", 12, "start", col=MUT)]
    return "".join(o)
steps.append((10, "Fazer as trilhas", [("fio", "Fio fino desencapado", ""), ("ferro", "Ferro de solda", ""), ("multi", "Multímetro", "")], a10(), None, "SOLDAR"))
# 11
def a11():
    o = [R(AX + 0, AY + 100, 90, 140, 8, "#26215C", LIL), T(AX + 45, AY + 170, "tela", 13, "middle", 700, "#fff")]
    b, hx, hy = board(AX + 300, AY + 20, 15, esp=True, tp=True, btn=True, power=True, btnw=True); o.append(b)
    cols = [("VCC → K4", LIL, hx(10), hy(3)), ("GND → M5", WHT, hx(12), hy(4)), ("DIN → C3", GRN, hx(2), hy(2)), ("CLK → K5", ORG, hx(10), hy(4)),
            ("CS → C4", YEL, hx(2), hy(3)), ("DC → K8", BLU, hx(10), hy(7)), ("RST → K9", RED, hx(10), hy(8)), ("BL → K6", GRY, hx(10), hy(5))]
    for i, (lb, c, tx, ty) in enumerate(cols):
        y = AY + 110 + i * 16
        o.append(L([(AX + 90, y), (AX + 190, y), (AX + 230, AY + 20 + 10 + i * 3), (tx, ty)], c, 2.5))
        lx, ly = AX + (i % 2) * 120, AY + 270 + (i // 2) * 22
        o += [R(lx, ly - 6, 14, 12, 2, c, c), T(lx + 20, ly, lb, 11, "start", 700)]
    o += [T(AX + 120, AY + 370, "cada fio num furo; a ponte até o pino é a trilha", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((11, "Ligar a tela", [("tela", "Tela", "8 fios")], a11(), None, "SOLDAR"))
# 12
def a12():
    o = [R(AX + 10, AY + 40, 140, 210, 10, "#2C2C2A", "#2C2C2A"), R(AX + 25, AY + 60, 110, 130, 6, "#26215C", LIL)]
    o += [C(AX + 80, AY + 125, 26, "#fff", "#fff"), C(AX + 80, AY + 125, 13, "#9B7FFF", "#9B7FFF"), C(AX + 80, AY + 125, 6, INK, INK)]
    o += [L([(AX + 80, AY + 250), (AX + 80, AY + 300), (AX + 20, AY + 300)], INK, 4), T(AX + 80, AY + 320, "USB do computador", 11, "middle", col=MUT)]
    o += [R(AX + 260, AY + 30, 130, 240, 16, "#fff", INK, 2), R(AX + 270, AY + 50, 110, 190, 4, LILL, LIL), T(AX + 325, AY + 80, "keychan", 12, "middle", 700, LILD),
          R(AX + 285, AY + 100, 80, 90, 6, "#26215C", LIL), BADGE(AX + 325, AY + 215, "Enviar", LIL)]
    checks = ["a tela mostra o olho", "a rede keychan aparece", "a imagem chega na tela", "segurar o botão desliga", "apertar de novo liga"]
    for i, c in enumerate(checks):
        o += [C(AX + 410, AY + 60 + i * 34, 10, "#EAF3DE", GRN), T(AX + 410, AY + 61 + i * 34, "✓", 12, "middle", 700, GRN), T(AX + 426, AY + 60 + i * 34, c, 12)]
    return "".join(o)
steps.append((12, "Testar (ainda sem bateria)", [("usb", "Cabo USB-C", "1"), ("cel", "Celular", "1")], a12(), None, "TESTAR"))
# 13
def a13():
    b, hx, hy = board(AX + 80, AY + 60, 13, esp=True, tp=True, btn=True, power=True, btnw=True, bat=True); o = [b]
    o += [R(AX + 230, AY - 10, 110, 40, 6, "#E1F5EE", "#0F6E56"), T(AX + 285, AY + 10, "bateria", 12, "middle", 700, "#085041")]
    o += [L([(AX + 80 + 13 * 13 - 6, AY + 30), (AX + 80 + 13 * 11.5, AY + 60)], RED, 3), T(AX + 360, AY + 80, "pelo canto cortado", 12, "start", 700),
          T(AX + 360, AY + 150, "vermelho → B+", 14, "start", 700, RED), T(AX + 360, AY + 175, "preto → B−", 14, "start", 700, BLK),
          T(AX + 360, AY + 210, "confira com o multímetro", 12, "start", col=MUT), T(AX + 360, AY + 228, "qual fio é o + antes", 12, "start", col=MUT)]
    return "".join(o)
steps.append((13, "Soldar a bateria", [("bat", "Bateria", "1"), ("multi", "Multímetro", "")], a13(),
              "Daqui em diante NUNCA ligue o USB-C do ESP32 (o de cima). Atualize pelo WiFi.", "SOLDAR"))
# 14
def a14():
    b, hx, hy = board(AX + 160, AY + 10, 15, back=True, cut=True); o = [b]
    o += [T(AX + 100, AY + 160, "verso da placa", 13, "end", 700), T(AX + 100, AY + 180, "(lado das soldas)", 11, "end", col=MUT),
          T(AX + 270, AY + 340, "cubra todas as pontas de solda: a bateria encosta aqui", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((14, "Isolar o verso", [("fita", "Fita isolante", "")], a14(), None, "SOLDAR"))
# 15
def a15():
    o = [frente_back(AX + 60, AY + 40, 4.6, posts=False)]
    o += [R(AX + 330, AY + 70, 31.5 * 3.6, 39 * 3.6, 6, "#26215C", LIL, 2), T(AX + 330 + 56, AY + 140, "tela", 13, "middle", 700, "#fff"), T(AX + 330 + 56, AY + 160, "vidro p/ baixo", 11, "middle", col="#CECBF6")]
    o += [ARROW(AX + 320, AY + 140, AX + 230, AY + 150), T(AX + 140, AY + 330, "Frente vista por trás", 12, "middle", col=MUT),
          T(AX + 440, AY + 270, "encaixe na moldura tracejada", 13, "middle", 700), T(AX + 440, AY + 290, "com o vidro virado para a janela", 12, "middle", col=MUT),
          T(AX + 440, AY + 310, "cabo para cima (para dentro)", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((15, "Encaixar a tela", [("frente", "Frente", "1"), ("tela", "Tela + placa", "1")], a15(), None, "MONTAR"))
# 16
def a16():
    o = [frente_back(AX + 60, AY + 40, 4.6)]
    o += [R(AX + 360, AY + 40, 33 * 3.4, 50.8 * 3.4, 3, "#F4E3C1", "#BA7517", 2), T(AX + 360 + 56, AY + 130, "placa", 13, "middle", 700, "#854F0B"),
          T(AX + 360 + 56, AY + 148, "componentes", 11, "middle", col="#854F0B"), T(AX + 360 + 56, AY + 162, "p/ baixo (tela)", 11, "middle", col="#854F0B")]
    o += [ARROW(AX + 350, AY + 130, AX + 250, AY + 140), T(AX + 140, AY + 330, "apoia nas 3 colunas (roxas)", 12, "middle", 700, LILD),
          T(AX + 440, AY + 270, "USB-C nos furos de cima e de baixo", 12, "middle", 700), T(AX + 440, AY + 290, "botão atrás da lingueta", 12, "middle", 700),
          T(AX + 440, AY + 315, "aperte a lingueta: tem que clicar", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((16, "Encaixar a placa", [("placa", "Placa montada", "1")], a16(), None, "MONTAR"))
# 17
def a17():
    s = 4.6
    o = [R(AX + 60, AY + 40, 37.6 * s, 55.1 * s, 4.2 * s, "#E4DCFA", LIL, 1.5), R(AX + 60 + 1.3 * s, AY + 40 + 1.3 * s, 35 * s, 52.5 * s, 2.3 * s, "#F4E3C1", "#BA7517")]
    o += [R(AX + 370, AY + 50, 34 * 3.2, 50 * 3.2, 6, "#E1F5EE", "#0F6E56", 2), T(AX + 370 + 54, AY + 130, "bateria", 13, "middle", 700, "#085041"),
          L([(AX + 380, AY + 50), (AX + 380, AY + 30)], RED, 3), L([(AX + 388, AY + 50), (AX + 388, AY + 30)], INK, 3)]
    o += [ARROW(AX + 360, AY + 140, AX + 260, AY + 150), T(AX + 470, AY + 250, "fios para cima, saindo pelo", 12, "middle", 700),
          T(AX + 470, AY + 270, "canto sem coluna", 12, "middle", 700), T(AX + 450, AY + 295, "nenhum fio por cima da bateria", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((17, "Colocar a bateria", [("bat", "Bateria (já soldada)", "1")], a17(), None, "MONTAR"))
# 18
def a18():
    s = 4.6
    o = [R(AX + 60, AY + 60, 37.6 * s, 55.1 * s, 4.2 * s, "#E4DCFA", LIL, 1.5), R(AX + 60 + 1.3 * s, AY + 60 + 1.3 * s, 35 * s, 52.5 * s, 2.3 * s, "#E1F5EE", "#0F6E56")]
    o += [R(AX + 330, AY + 30, 37.6 * 3.6, 55.1 * 3.6, 14, "#CECBF6", LIL, 2), R(AX + 330 + 26, AY + 36, 80, 6, 2, LIL, LIL), R(AX + 330 + 26, AY + 30 + 55.1 * 3.6 - 12, 80, 6, 2, LIL, LIL),
          T(AX + 330 + 68, AY + 130, "tampa", 13, "middle", 700, LILD), T(AX + 330 + 68, AY + 150, "abas para dentro", 11, "middle", col=LILD)]
    o += [ARROW(AX + 320, AY + 130, AX + 270, AY + 160), BADGE(AX + 160, AY + 40, "clique!", GRN), T(AX + 160, AY + 340, "aperte até travar em cima e embaixo", 12, "middle", 700)]
    return "".join(o)
steps.append((18, "Fechar a tampa", [("tampa", "Tampa", "1")], a18(), None, "MONTAR"))
# 19
def a19():
    o = [frente_front(AX + 160, AY + 90, 4.2)]
    o += [C(AX + 160 + (37.6 / 2 - 12) * 4.2, AY + 30, 26, "none", MUT, 4), T(AX + 270, AY + 30, "passe a argola pelo furo da alça", 13, "start", 700)]
    o += [T(AX + 450, AY + 180, "Pronto! 🎉", 22, "middle", 700, LILD)]
    o += [T(AX + 330, AY + 380, "entalhe de abrir: lateral direita · botão: lateral esquerda", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((19, "Colocar a argola", [("argola", "Argola de chaveiro", "1")], a19(), None, "MONTAR"))
# 20
def a20():
    o = [frente_front(AX + 120, AY + 70, 4.0)]
    o += [ARROW(AX + 40, AY + 170, AX + 116, AY + 170), T(AX + 40, AY + 150, "botão", 12, "middle", 700, LILD)]
    o += [R(AX + 120 + 13 * 4, AY + 70 + 55.1 * 4, 11 * 4, 14, 4, INK, INK), T(AX + 195, AY + 330, "USB-C de baixo = carregar", 12, "middle", 700)]
    o += [T(AX + 330, AY + 110, "segure 1,5 s", 16, "start", 700), T(AX + 330, AY + 132, "→ desliga", 14, "start", col=MUT),
          T(AX + 330, AY + 180, "aperte 1 vez", 16, "start", 700), T(AX + 330, AY + 202, "→ liga", 14, "start", col=MUT),
          T(AX + 330, AY + 250, "LED vermelho do carregador", 13, "start", 700), T(AX + 330, AY + 270, "aceso = carregando", 12, "start", col=MUT)]
    return "".join(o)
steps.append((20, "Ligar, desligar e carregar", [("usb", "Carregador USB-C", "1")], a20(), "O USB-C de CIMA (ESP32) não é para carregar.", "USAR"))
# 21
def a21():
    o = []
    for i, (tt, sub) in enumerate((("WiFi", "rede keychan"), ("192.168.4.1", "abra no navegador"), ("Escolher", "imagem ou GIF"), ("Enviar", "pronto!"))):
        x = AX + 10 + i * 140
        o += [R(x, AY + 40, 110, 200, 14, "#fff", INK, 2), R(x + 8, AY + 56, 94, 160, 4, LILL, LIL), T(x + 55, AY + 110, tt, 13, "middle", 700, LILD),
              T(x + 55, AY + 132, sub, 10, "middle", col=MUT), C(x + 55, AY + 270, 14, LIL, LIL), T(x + 55, AY + 271, str(i + 1), 12, "middle", 700, "#fff")]
        if i < 3: o.append(ARROW(x + 114, AY + 140, x + 136, AY + 140))
    o += [T(AX + 280, AY + 330, "senha padrão: keychan123 · celular a menos de 1 m", 12, "middle", col=MUT)]
    return "".join(o)
steps.append((21, "Mandar uma imagem", [("cel", "Celular", "1")], a21(), None, "USAR"))
# 22
def a22():
    o = [R(AX + 10, AY + 60, 200, 130, 8, "#E6F1FB", BLU, 1.5), R(AX - 5, AY + 195, 230, 12, 4, GRY, MUT),
         T(AX + 110, AY + 100, "$ cd firmware", 12, "middle", 700, "#0C447C"), T(AX + 110, AY + 122, "$ pio run", 12, "middle", 700, "#0C447C"),
         T(AX + 110, AY + 150, "firmware.bin", 12, "middle", col="#185FA5")]
    o += [ARROW(AX + 220, AY + 125, AX + 300, AY + 125), T(AX + 260, AY + 108, "manda pro", 10, "middle", col=MUT), T(AX + 260, AY + 145, "celular", 10, "middle", col=MUT)]
    o += [R(AX + 310, AY + 20, 130, 250, 16, "#fff", INK, 2), R(AX + 320, AY + 40, 110, 200, 4, LILL, LIL), T(AX + 375, AY + 80, "Atualizar", 12, "middle", 700, LILD),
          T(AX + 375, AY + 98, "firmware", 12, "middle", 700, LILD), BADGE(AX + 375, AY + 140, "Escolher .bin", LIL, size=10),
          R(AX + 330, AY + 180, 90, 8, 4, "#D3D1C7", "none"), R(AX + 330, AY + 180, 60, 8, 4, LIL, "none")]
    o += [T(AX + 470, AY + 110, "o chaveiro", 12, "start", 700), T(AX + 470, AY + 128, "reinicia sozinho", 12, "start", 700),
          T(AX + 470, AY + 160, "a imagem salva", 12, "start", col=MUT), T(AX + 470, AY + 176, "continua lá", 12, "start", col=MUT)]
    return "".join(o)
steps.append((22, "Atualizar pelo WiFi", [("pc", "PC (gera o .bin)", "1"), ("cel", "Celular no WiFi", "1")], a22(), None, "USAR"))

for n, title, parts, art, warn, part in steps:
    open(os.path.join(OUT, f"passo-{n:02d}.svg"), "w").write(card(n, title, parts, art, warn, part))
print(len(steps), "imagens em", os.path.abspath(OUT))
