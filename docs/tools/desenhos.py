#!/usr/bin/env python3
"""Gera os desenhos técnicos cotados de docs/img/tec-*.svg.

As medidas NÃO são copiadas: o script lê o bloco "peças" de cad/gen_case.py e
usa as mesmas variáveis (OW, OH, D, BAT, DISP...). Mudou uma medida lá? Rode
de novo:   python3 docs/tools/desenhos.py
Só usa a biblioteca padrão do Python."""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "img")
SRC = open(os.path.join(HERE, "..", "..", "cad", "gen_case.py"), encoding="utf-8").read()

# ---------- medidas = bloco "peças" do gen_case.py ----------
_sec = SRC.split("# ---------------- peças")[1].split("# ---------------- Frente")[0]
_sec = "\n".join(_sec.split("\n")[1:])
M = {}
exec(_sec, M)
globals().update({k: v for k, v in M.items() if k.isupper() or k in ("D",)})

# medidas que no gen_case.py estão escritas dentro dos comandos: conferidas no texto
for lit in ("LX, LY, LR = 12.0, OH/2+2.8, 3.6", "rr(0, 0, 28.8, 33.6, 4)", "rr(0, -USB_Z, 9.4, 3.6, 1.7)",
            "DISP[0]+2.2", "DISP[0]+0.6", "rect(-6, D-1.3, 6, D+1)", "rect(X-11, ye-0.8, X+11, ye)",
            "rect(-10, -(RIDGE_Z+0.7), 10, -(RIDGE_Z-0.7))", "rect(X-9, -(rz+0.5), X+9, -(rz-0.5))",
            "a-2.5, b-2.5, a+0.5, b+0.5", "radius=1.7", "BTN_Y-3, BTN_Y+3, BTN_Z-3.5, BTN_Z+4.5",
            "solid.fillet\", edges=[[0, -OH/2, 0]], radius=1.5"):
    assert lit in SRC, f"gen_case.py mudou: não achei  {lit}"
LX, LR = 12.0, 3.6
LY = OH / 2 + 2.8
WIN = (28.8, 33.6, 4.0)             # janela da tela (L, A, raio)
MOL_O = (DISP[0] + 2.2, DISP[1] + 2.2, 1.5)   # moldura: contorno externo
MOL_I = (DISP[0] + 0.6, DISP[1] + 0.6, 1.0)   # moldura: contorno interno
USB = (9.4, 3.6)                    # rasgo USB-C (L, A)
TOT = D + LID
YE = IH / 2 - FIT                   # face externa das abas da tampa
TAB_W, TAB_T, FRISO_W, FRISO_T = 22.0, 0.8, 18.0, 0.55
GRV_W, GRV_H, GRV_D = 20.0, 1.4, 0.6    # ranhura na parede
NOTCH_W = 12.0
LZ0, LZ1 = BTN_Z - 3.5, BTN_Z + 4.5      # lingueta (Z)
LY0, LY1 = BTN_Y - 3, BTN_Y + 3          # lingueta (Y)
SLOT = 0.6
PITCH = 2.54

INK, INK2, PUR = "#2c2c2a", "#5F5E5A", "#534AB7"
BODY, NAVY, GRAY = "#E4DCFA", "#262057", "#888780"
F = 'font-family="Helvetica,Arial,sans-serif"'
OUTL = f'fill="{BODY}" stroke="{PUR}" stroke-width="1.6" stroke-linejoin="round"'
HATCH = f'fill="url(#h)" stroke="{PUR}" stroke-width="1.2"'
WHITE = f'fill="#ffffff" stroke="{PUR}" stroke-width="1.2"'
HID = f'fill="none" stroke="{GRAY}" stroke-width="1" stroke-dasharray="5 3"'
CEN = f'stroke="{GRAY}" stroke-width="0.8" stroke-dasharray="14 3 2 3"'


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


class Fig:
    def __init__(s, w, h, titulo, sub, S, folha):
        s.w, s.h, s.o = w, h, []
        s.text(30, 36, titulo, 18, "start", 700)
        s.text(30, 58, sub, 11, "start", 400, INK2)
        # carimbo
        y = h - 54
        s.o.append(f'<rect x="30" y="{y}" width="{w-60}" height="38" fill="none" stroke="{INK}" stroke-width="1"/>')
        cols = [("keychan — case 3D", 30), ("medidas em mm", 330), (f"escala ≈ {S/3.78:.1f}:1 (a 96 dpi)", 520),
                ("projeção do 3º diedro", 770), (f"folha {folha}", w - 150)]
        for t, x in cols:
            s.text(x + 10, y + 19, t, 11, "start", 600 if x == 30 else 400)
            if x != 30:
                s.o.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+38}" stroke="{INK}"/>')

    def text(s, x, y, t, size=11, anchor="middle", w=400, col=INK, rot=0):
        tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{col}" '
                   f'text-anchor="{anchor}" dominant-baseline="central" {F}{tr}>{t}</text>')

    def raw(s, x):
        s.o.append(x)

    def save(s, nome):
        defs = (f'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                f'<rect width="6" height="6" fill="#ffffff"/><line x1="0" y1="0" x2="0" y2="6" stroke="{PUR}" stroke-width="1.1"/></pattern></defs>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}">'
               f'<rect width="{s.w}" height="{s.h}" fill="#ffffff"/>{defs}{"".join(s.o)}</svg>')
        with open(os.path.join(OUT, nome), "w", encoding="utf-8") as fh:
            fh.write(svg)
        print("ok", nome)


class V:
    """Vista: converte mm do modelo em px.  px = ox + sx*u*S ; py = oy + sy*v*S"""

    def __init__(s, f, ox, oy, S, sx=1, sy=-1):
        s.f, s.ox, s.oy, s.S, s.sx, s.sy = f, ox, oy, S, sx, sy

    def p(s, u, v):
        return s.ox + s.sx * u * s.S, s.oy + s.sy * v * s.S

    def rect(s, u0, v0, u1, v1, r=0, st=OUTL):
        a, b = s.p(u0, v0), s.p(u1, v1)
        x, y = min(a[0], b[0]), min(a[1], b[1])
        w, h = abs(a[0] - b[0]), abs(a[1] - b[1])
        rr = f' rx="{r*s.S:.1f}"' if r else ""
        s.f.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"{rr} {st}/>')

    def circ(s, u, v, r, st=OUTL):
        x, y = s.p(u, v)
        s.f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s.S:.1f}" {st}/>')

    def line(s, u0, v0, u1, v1, st=CEN):
        a, b = s.p(u0, v0), s.p(u1, v1)
        s.f.raw(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" {st}/>')

    def poly(s, pts, st=OUTL):
        s.f.raw('<polygon points="' + " ".join("%.1f,%.1f" % s.p(*q) for q in pts) + f'" {st}/>')

    def text(s, u, v, t, size=11, anchor="middle", w=400, col=INK, rot=0, dx=0, dy=0):
        x, y = s.p(u, v)
        s.f.text(x + dx, y + dy, t, size, anchor, w, col, rot)

    def cross(s, u, v, n=2.2):
        s.line(u - n, v, u + n, v)
        s.line(u, v - n, u, v + n)

    def dim(s, a, b, off, txt=None, out=False, rot_text=None, size=10, col=None):
        """Cota entre dois pontos do modelo. off>0: abaixo (horizontal) ou à direita (vertical)."""
        p0, p1 = s.p(*a), s.p(*b)
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy)
        d = (dx / L, dy / L)
        n = (-d[1], d[0])
        horiz = abs(dx) >= abs(dy)
        if (horiz and n[1] * off < 0) or (not horiz and n[0] * off < 0):
            n = (-n[0], -n[1])
        k = abs(off)
        q0 = (p0[0] + n[0] * k, p0[1] + n[1] * k)
        q1 = (p1[0] + n[0] * k, p1[1] + n[1] * k)
        INKc = col or INK2
        g = f'stroke="{INKc}" stroke-width="0.8"'
        if k > 0:
            for p, q in ((p0, q0), (p1, q1)):
                s.f.raw(f'<line x1="{p[0]+n[0]*3:.1f}" y1="{p[1]+n[1]*3:.1f}" x2="{q[0]+n[0]*4:.1f}" y2="{q[1]+n[1]*4:.1f}" {g}/>')
        A = 8.0
        ext = 14 if out else 0
        s.f.raw(f'<line x1="{q0[0]-d[0]*ext:.1f}" y1="{q0[1]-d[1]*ext:.1f}" x2="{q1[0]+d[0]*ext:.1f}" y2="{q1[1]+d[1]*ext:.1f}" {g}/>')
        for q, sg in ((q0, 1), (q1, -1)):
            sg = -sg if out else sg
            t = (q[0], q[1])
            b1 = (q[0] + d[0] * A * sg + n[0] * 2.6, q[1] + d[1] * A * sg + n[1] * 2.6)
            b2 = (q[0] + d[0] * A * sg - n[0] * 2.6, q[1] + d[1] * A * sg - n[1] * 2.6)
            s.f.raw(f'<polygon points="{t[0]:.1f},{t[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="{INKc}"/>')
        txt = txt if txt is not None else fmt(L / s.S)
        mx, my = (q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2
        if out and L < 30:
            mx, my = q1[0] + d[0] * 24, q1[1] + d[1] * 24
        if horiz:
            s.f.text(mx + n[0] * 9, my + n[1] * 9 if k else my - 9, txt, size, "middle", 400, INKc)
        else:
            if k:
                s.f.text(mx + n[0] * 9, my + n[1] * 9, txt, size, "middle", 400, INKc, -90)
            else:
                s.f.text(mx + 9, my, txt, size, "middle", 400, INKc, -90)

    def leader(s, u, v, tx, ty, txt, anchor="start", size=10):
        """Chamada: do ponto (u,v) do modelo até o ponto (tx,ty) em px."""
        x, y = s.p(u, v)
        s.f.raw(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{INK2}" stroke-width="0.8"/>')
        s.f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{INK2}"/>')
        s.f.text(tx + (4 if anchor == "start" else -4), ty, txt, size, anchor, 400, INK2)

    def title(s, u, v, t, sub=""):
        x, y = s.p(u, v)
        s.f.text(x, y, t, 13, "middle", 700)
        if sub:
            s.f.text(x, y + 16, sub, 10, "middle", 400, INK2)


# ======================================================================
# FOLHA 1 — vistas externas
# ======================================================================
def folha1():
    S = 7.0
    f = Fig(1200, 1010, "keychan — vistas externas do case",
            f"Corpo {fmt(OW)} × {fmt(OH)} × {fmt(TOT)} mm (+ alça). +X é a ESQUERDA de quem olha a tela. Tracejado = oculto.", S, "1/2")
    oyF = 400 + (LY + LR) * S
    fr = V(f, 560, oyF, S, -1, -1)           # frente (X,Y)
    lt = V(f, 330, oyF, S, -1, -1)           # lateral esquerda (Z,Y)
    tp = V(f, 560, 318, S, -1, -1)           # topo (X,Z)

    # ---------------- FRENTE ----------------
    fr.text(0, -OH / 2, "FRENTE", 13, w=700, dy=66)
    fr.rect(LX - LR, OH / 2 - 1.2, LX + LR, LY, 0, OUTL)
    fr.circ(LX, LY, LR)
    fr.rect(-OW / 2, -OH / 2, OW / 2, OH / 2, OR)
    fr.rect(LX - LR + 0.2, OH / 2 - 0.9, LX + LR - 0.2, OH / 2 + 0.5, 0, f'fill="{BODY}" stroke="none"')
    fr.circ(LX, LY + 0.3, 1.7, WHITE)
    fr.rect(-WIN[0] / 2, -WIN[1] / 2, WIN[0] / 2, WIN[1] / 2, WIN[2], f'fill="#F1EFE8" stroke="{PUR}" stroke-width="1.4"')
    fr.rect(-MOL_O[0] / 2, -MOL_O[1] / 2, MOL_O[0] / 2, MOL_O[1] / 2, MOL_O[2], HID)
    fr.line(-OW / 2 - 4, 0, OW / 2 + 4, 0)
    fr.line(0, -OH / 2 - 4, 0, OH / 2 + 4)
    fr.text(0, -11, "janela da tela", 10, col=INK2)
    # cotas
    fr.dim((OW / 2, -OH / 2), (-OW / 2, -OH / 2), 34)
    fr.dim((-OW / 2, -OH / 2), (-OW / 2, OH / 2), 40)
    fr.dim((OW / 2, -OH / 2), (OW / 2, LY + LR), -40, fmt(LY + LR + OH / 2) + " (com alça)")
    fr.dim((WIN[0] / 2, 6.5), (-WIN[0] / 2, 6.5), 0, fmt(WIN[0]))
    fr.dim((-9, -WIN[1] / 2), (-9, WIN[1] / 2), 0, fmt(WIN[1]))
    fr.dim((-OW / 2, -OH / 2 + 6.5), (-WIN[0] / 2, -OH / 2 + 6.5), 0, None, True, size=9)
    fr.dim((OW / 2, LY + LR), (LX, LY + LR), -14, fmt(OW / 2 - LX) + " (eixo)", True)
    fr.dim((LX - LR, LY + LR), (LX + LR, LY + LR), -30, "Ø" + fmt(2 * LR))
    x, y = fr.p(LX + 1.2, LY + 1.2)
    fr.leader(LX + 1.2, LY + 1.2, x + 70, y - 28, "furo Ø" + fmt(2 * 1.7), size=10)
    x, y = fr.p(-OW / 2 + 0.9, -OH / 2 + 0.9)
    fr.leader(-OW / 2 + OR * (1 - 0.7071), -OH / 2 + OR * (1 - 0.7071), x + 70, y + 22, "R" + fmt(OR), "end")

    # ---------------- LATERAL ESQUERDA ----------------
    lt.text(D / 2, -OH / 2, "LATERAL ESQUERDA", 13, w=700, dy=84)
    lt.text(D / 2, -OH / 2, "tampa ← → frente", 10, col=INK2, dy=100)
    lt.rect(0, OH / 2, 4, LY + LR, 0, OUTL)
    lt.rect(0, -OH / 2, D, OH / 2, 1.0)
    lt.rect(D, -OH / 2, TOT, OH / 2, 0.5, f'fill="#CFC6F2" stroke="{PUR}" stroke-width="1.6"')
    lt.rect(0.1, OH / 2 - 0.9, 3.9, OH / 2 + 0.5, 0, f'fill="{BODY}" stroke="none"')
    dk = f'fill="{NAVY}" stroke="none"'
    lt.rect(LZ0 - SLOT, LY0 - SLOT, LZ0, LY1 + SLOT, 0, dk)          # fenda de baixo (em Z)
    lt.rect(LZ0 - SLOT, LY1, LZ1, LY1 + SLOT, 0, dk)
    lt.rect(LZ0 - SLOT, LY0 - SLOT, LZ1, LY0, 0, dk)
    lt.rect(BTN_Z - 1, BTN_Y - 1, BTN_Z + 1, BTN_Y + 1, 0, HID)
    lt.cross(BTN_Z, BTN_Y)
    lt.line(-2, 0, TOT + 2, 0)
    lt.text(BTN_Z + 0.5, BTN_Y + 6.2, "lingueta do botão", 10, col=PUR, w=600)
    lt.dim((0, -OH / 2), (D, -OH / 2), 24)
    lt.dim((D, -OH / 2), (TOT, -OH / 2), 24, fmt(LID), True)
    lt.dim((0, -OH / 2), (TOT, -OH / 2), 50, fmt(TOT) + " total")
    lt.dim((0, OH / 2), (0, LY + LR), 32, fmt(LY + LR - OH / 2) + " alça", True)
    lt.dim((0, LY + LR), (4, LY + LR), -14, "4 (espessura)", True)
    lt.dim((0, -9), (BTN_Z, -9), 0, fmt(BTN_Z))
    lt.dim((18, 0), (18, BTN_Y), 0, fmt(BTN_Y))

    # ---------------- TOPO ----------------
    tp.text(0, TOT, "TOPO", 13, w=700, dy=-46)
    tp.rect(LX - LR, 0, LX + LR, 4, 0, f'fill="#CFC6F2" stroke="{PUR}" stroke-width="1.4"')
    tp.rect(-OW / 2, 0, OW / 2, D, 1.0)
    tp.rect(-OW / 2, D, OW / 2, TOT, 0.5, f'fill="#CFC6F2" stroke="{PUR}" stroke-width="1.6"')
    tp.rect(LX - LR + 0.15, 0.1, LX + LR - 0.15, 3.9, 0, f'fill="#CFC6F2" stroke="none"')
    tp.rect(-USB[0] / 2, USB_Z - USB[1] / 2, USB[0] / 2, USB_Z + USB[1] / 2, USB[1] / 2, f'fill="{NAVY}" stroke="none"')
    tp.line(0, -3, 0, TOT + 3)
    tp.text(0, USB_Z + 7.5, "rasgo USB-C (o de baixo é igual)", 10, col=INK2)
    tp.dim((OW / 2, TOT), (-OW / 2, TOT), -18)
    tp.dim((USB[0] / 2, USB_Z - 4.6), (-USB[0] / 2, USB_Z - 4.6), 0, fmt(USB[0]))
    tp.dim((-OW / 2 + 4, USB_Z - USB[1] / 2), (-OW / 2 + 4, USB_Z + USB[1] / 2), 0, fmt(USB[1]), True)
    tp.dim((-OW / 2 + 9, 0), (-OW / 2 + 9, USB_Z), 0, fmt(USB_Z))
    tp.dim((-OW / 2, 0), (-OW / 2, D), 32 + 0, fmt(D) + " corpo")

    # notas
    nx = 790
    notas = ["NOTAS",
             f"• Raio externo R{fmt(OR)}; interno R{fmt(IR)}; parede {fmt(WALL)}; frente {fmt(FRONT)}.",
             f"• Rasgos USB-C {fmt(USB[0])} × {fmt(USB[1])} (cantos R1,7), centro a {fmt(USB_Z)} da frente.",
             f"• Lingueta do botão: {fmt(LY1-LY0)} de largura, centro em Y = +{fmt(BTN_Y)} e Z = {fmt(BTN_Z)}.",
             "• Fendas em U de 0,6 mm; o pino de 2 × 2 mm (por dentro) aperta o botão.",
             f"• Alça: furo Ø{fmt(2*1.7)} na espessura de 4 mm, a {fmt(LY+LR-OH/2)} acima do corpo.",
             f"• Janela da tela {fmt(WIN[0])} × {fmt(WIN[1])} (R{fmt(WIN[2])}), centrada: 4,4 dos lados e {fmt((OH-WIN[1])/2)} em cima/embaixo.",
             "• Tolerância típica de impressão FDM: ±0,2 mm."]
    for i, t in enumerate(notas):
        f.text(nx, 420 + i * 21, t, 11, "start", 700 if i == 0 else 400, INK if i == 0 else INK2)
    f.save("tec-01-vistas.svg")


# ======================================================================
# FOLHA 2 — placa perfurada
# ======================================================================
def folha4():
    S = 13.0
    f = Fig(1200, 1000, "keychan — placa perfurada 13 × 20 (lado dos componentes)",
            "Vista do lado virado para a tela (= olhar o chaveiro de frente). Coluna A à esquerda, linha 1 em cima. Passo 2,54 mm.", S, "2/2")
    W, H = 13 * PITCH, 20 * PITCH
    ox, oy = 120, 125
    v = V(f, ox, oy, S, 1, 1)         # (x da esquerda, y de cima)
    v.rect(0, 0, W, H, 0, f'fill="#F1E1BC" stroke="#B8802B" stroke-width="1.6"')
    # canto cortado (2x2 furos, em cima à direita)
    v.rect(W - 2 * PITCH, 0, W + 0.05, 2 * PITCH, 0, f'fill="#ffffff" stroke="#B8802B" stroke-width="1.2" stroke-dasharray="6 3"')
    v.text(W - PITCH, PITCH, "cortar", 10, col="#8a5a12", w=600)
    # furos
    letras = "ABCDEFGHIJKLM"
    for c in range(13):
        for r in range(20):
            if c >= 11 and r < 2:
                continue
            x, y = v.p((c + 0.5) * PITCH, (r + 0.5) * PITCH)
            f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#ffffff" stroke="#B8802B" stroke-width="0.9"/>')
    for c in range(13):
        x, y = v.p((c + 0.5) * PITCH, 0)
        f.text(x, y - 12, letras[c], 11, "middle", 700, INK2)
    for r in range(20):
        x, y = v.p(0, (r + 0.5) * PITCH)
        f.text(x - 16, y, str(r + 1), 11, "middle", 700, INK2)
    # ESP32 (pinos nas colunas D e J, linhas 2–9)
    cx = (3.5 * PITCH + 9.5 * PITCH) / 2
    ey0 = 1.5 * PITCH - (ESP[1] - 7 * PITCH) / 2        # centraliza os 8 pinos no módulo
    v.rect(cx - ESP[0] / 2, ey0, cx + ESP[0] / 2, ey0 + ESP[1], 0.8, f'fill="#4a4946" fill-opacity="0.92" stroke="{INK}" stroke-width="1.2"')
    v.rect(cx - 4.5, ey0 - 0.7, cx + 4.5, ey0 + 6.6, 0.6, f'fill="#B4B2A9" stroke="{INK}" stroke-width="1"')
    v.text(cx, ey0 + 12.6, "U1 ESP32-C3 Super Mini", 11, w=700, col="#ffffff")
    v.text(cx, ey0 + 3.2, "USB-C", 9, col=INK)
    pins_l = ["G5", "G6", "G7", "G8", "G9", "G10", "G20", "G21"]
    pins_r = ["5V", "GND", "3V3", "G4", "G3", "G2", "G1", "G0"]
    usados = {"G5", "G6", "G7", "5V", "GND", "3V3", "G4", "G3", "G1", "G0"}
    for i in range(8):
        for col_, name, side in ((3, pins_l[i], "l"), (9, pins_r[i], "r")):
            x, y = v.p((col_ + 0.5) * PITCH, (1.5 + i) * PITCH)
            on = name in usados
            f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{"#EF9F27" if on else "#7a7974"}" stroke="{INK}" stroke-width="0.8"/>')
            tx = x + (9 if side == "l" else -9)
            f.text(tx, y, name, 9, "start" if side == "l" else "end", 700, "#ffffff" if on else "#d3d1c7")
    # TP4056
    tx0 = cx - TP[0] / 2
    ty0 = 23.95
    v.rect(tx0, ty0, tx0 + TP[0], ty0 + TP[1] - 0.75, 0.8, f'fill="#3B8BD4" fill-opacity="0.92" stroke="{INK}" stroke-width="1.2"')
    v.rect(cx - 4.5, ty0 + TP[1] - 0.75 - 6.6, cx + 4.5, ty0 + TP[1] - 0.75 + 0.75, 0.6, f'fill="#B4B2A9" stroke="{INK}" stroke-width="1"')
    v.text(cx, ty0 + 10, "U2 TP4056 USB-C", 11, w=700, col="#ffffff")
    v.text(cx, ty0 + TP[1] - 4.5, "USB-C", 9, col=INK)
    for i, nme in enumerate(["OUT+", "B+", "B−", "OUT−"]):
        x, y = v.p(tx0 + 1.8 + i * 4.4, ty0 + 1.4)
        v.f.text(x, y, nme, 8, "middle", 700, "#ffffff")
    # botão
    by = 17.4
    v.rect(-0.25, by - BTN[0] / 2, -0.25 + BTN[2], by + BTN[0] / 2, 0.3, f'fill="#B4B2A9" stroke="{INK}" stroke-width="1.2"')
    v.text(2.3, by, "SW1", 9, w=700)
    # pernas do TP4056 e furos da fiação
    for nm, col_, row, cc, colr in (("P1 OUT+", "C", 10, 2, "#E24B4A"), ("P2 OUT−", "L", 11, 11, "#2c2c2a")):
        x, y = v.p((cc + 0.5) * PITCH, (row - 0.5) * PITCH)
        f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.6" fill="none" stroke="{colr}" stroke-width="2"/>')
    x, y = v.p(2.5 * PITCH, 9.5 * PITCH)
    f.text(x - 10, y - 14, "C10 (OUT+)", 9, "end", 700, "#A32D2D")
    x, y = v.p(11.5 * PITCH, 10.5 * PITCH)
    f.text(x + 10, y + 14, "L11 (OUT−)", 9, "start", 700, INK)
    # centro e cotas
    v.line(cx, -3, cx, H + 3)
    v.dim((0, H), (W, H), 36, fmt(W) + "  (13 furos × 2,54)")
    v.dim((W, 0), (W, H), 44, fmt(H) + "  (20 furos × 2,54)")
    v.dim((0, 0), (PITCH, 0), -40, "2,54", True)
    v.dim((cx - ESP[0] / 2, 5 * PITCH), (cx + ESP[0] / 2, 5 * PITCH), 0, fmt(ESP[0]), col="#ffffff")
    v.dim((tx0, ty0 + 17.5), (tx0 + TP[0], ty0 + 17.5), 0, fmt(TP[0]), col="#ffffff")
    v.dim((W - 2 * PITCH, 0), (W, 0), -26, "5,08", True)
    v.dim((0, by - BTN[0] / 2), (0, by + BTN[0] / 2), -42, fmt(BTN[0]) + " botão")
    # posição vertical do ESP/TP
    # painel de texto
    px = 650
    t = [("POSIÇÕES (furo → mm a partir do canto de cima à esquerda)", 700),
         ("Os módulos ficam rentes à placa; confira com paquímetro.", 400),
         ("", 400),
         (f"Placa perfurada: {fmt(PERF[0])} × {fmt(PERF[1])} × {fmt(PERF[2])} (13 × 20 furos)", 600),
         (f"Folga na caixa: {fmt((IW-PERF[0])/2)} mm por lado (cabe em {fmt(IW)} × {fmt(IH)})", 400),
         ("", 400),
         ("U1 ESP32-C3 Super Mini: 22,5 × 18", 600),
         ("  pinos nas colunas D e J, linhas 2 a 9 (G5 em D2, 5V em J2)", 400),
         ("  USB-C rente à borda de CIMA", 400),
         ("", 400),
         (f"U2 TP4056 USB-C: {fmt(TP[1])} × {fmt(TP[0])}, colado com fita dupla face", 600),
         ("  USB-C rente à borda de BAIXO, centralizado", 400),
         ("  pernas: OUT+ → C10 · OUT− → L11 (B+ e B− ficam livres)", 400),
         ("", 400),
         (f"SW1 botão tátil {fmt(BTN[0])} × {fmt(BTN[1])} × {fmt(BTN[2])}: deitado na borda ESQUERDA", 600),
         ("  terminais em B6 e B9; a haste passa ~0,25 mm da borda", 400),
         (f"  (centro a {fmt(by)} mm de cima = Y +{fmt(BTN_Y)} no case)", 400),
         ("", 400),
         ("Canto de cima à DIREITA (2 × 2 furos = 5,08 × 5,08): cortado,", 600),
         ("  por ali descem os fios da bateria (o 4º canto do case é livre)", 400),
         ("", 400),
         ("Trilhas furo a furo: trilhas.svg · circuito: esquema.svg", 400)]
    for i, (s_, w_) in enumerate(t):
        f.text(px, 150 + i * 23, s_, 11.5, "start", w_, INK if w_ >= 600 else INK2)
    f.save("tec-02-placa.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    folha1()
    folha4()
