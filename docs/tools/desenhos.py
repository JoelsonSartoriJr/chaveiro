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
            f"Corpo {fmt(OW)} × {fmt(OH)} × {fmt(TOT)} mm (+ alça). +X é a ESQUERDA de quem olha a tela. Tracejado = oculto.", S, "1/4")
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
# FOLHA 2 — cortes
# ======================================================================
def folha2():
    S = 9.0
    f = Fig(1200, 1010, "keychan — cortes A-A e B-B (camadas)",
            "A-A: corte vertical pelo centro (x = 0).   B-B: corte horizontal pelo botão (y = +8).   Hachurado = peça impressa.", S, "2/4")
    a = V(f, 90, 200 + OH / 2 * S + 20, S, 1, -1)       # (Z,Y)
    a.title(TOT / 2, OH / 2 + 13.5, "CORTE A-A", "frente → tampa")
    Z = {"frente": (0, FRONT), "tela": (FRONT, Z_BRD), "placas": (Z_BRD, Z_PCB), "placa perf": (Z_PF, Z_PF + PERF[2]),
         "bateria": (D - BAT[2], D), "tampa": (D, TOT)}
    bz0, bz1 = Z["bateria"]
    # peça impressa — frente
    for sg in (1, -1):
        a.rect(0, sg * WIN[1] / 2, FRONT, sg * OH / 2, 0, HATCH)                     # frente (fora da janela)
        a.rect(FRONT, sg * (MOL_I[1] / 2), FRONT + 3.0, sg * (MOL_O[1] / 2), 0, HATCH)  # moldura
        # parede lateral com rasgo USB-C e ranhura
        y0, y1 = sorted((sg * IH / 2, sg * OH / 2))
        u0, u1 = USB_Z - USB[1] / 2, USB_Z + USB[1] / 2
        a.rect(0, y0, u0, y1, 0, HATCH)
        a.rect(u1, y0, D, y1, 0, HATCH)
        g0, g1 = sorted((sg * IH / 2, sg * (IH / 2 + GRV_D)))
        a.rect(RIDGE_Z - GRV_H / 2, g0, RIDGE_Z + GRV_H / 2, g1, 0, f'fill="#ffffff" stroke="{PUR}" stroke-width="1"')
        # tampa: aba + friso
        t0, t1 = sorted((sg * (YE - TAB_T), sg * YE))
        a.rect(D - LIP_H, t0, D, t1, 0, HATCH)
        f0, f1 = sorted((sg * (YE - 0.05), sg * (YE - 0.05 + FRISO_T)))
        a.rect(RIDGE_Z - 0.5, f0, RIDGE_Z + 0.5, f1, 0, HATCH)
    a.rect(D, -OH / 2, TOT, OH / 2, 0, HATCH)
    # componentes (não hachurados)
    a.rect(*Z["tela"][:1], -DISP[1] / 2, Z["tela"][1], DISP[1] / 2, 0, f'fill="{NAVY}" stroke="{PUR}" stroke-width="1"')
    a.rect(Z_BRD, ESP_Y1 - ESP[1], Z_PCB, ESP_Y1, 0, f'fill="#5F5E5A" stroke="{INK}" stroke-width="1"')
    a.rect(Z_BRD, TP_Y0, Z_PCB, TP_Y0 + TP[1], 0, f'fill="#3B8BD4" stroke="{INK}" stroke-width="1"')
    a.rect(Z_PF, -PERF[1] / 2, Z_PF + PERF[2], PERF[1] / 2, 0, f'fill="#F1D9A8" stroke="#B8802B" stroke-width="1"')
    a.rect(bz0, -BAT[1] / 2, bz1, BAT[1] / 2, 0.8, f'fill="#CFEBDD" stroke="#0F6E56" stroke-width="1.2"')
    a.line(-2, 0, TOT + 2, 0)
    # letras
    letras = [("A", FRONT / 2), ("B", (FRONT + Z_BRD) / 2), ("C", (Z_BRD + Z_PCB) / 2), ("D", Z_PF + PERF[2] / 2),
              ("E", (bz0 + bz1) / 2), ("F", D + LID / 2)]
    for L, z in letras:
        x, y = a.p(z, OH / 2)
        f.raw(f'<line x1="{x:.1f}" y1="{y-6:.1f}" x2="{x:.1f}" y2="{y-30:.1f}" stroke="{GRAY}" stroke-width="0.8"/>')
        f.raw(f'<circle cx="{x:.1f}" cy="{y-40:.1f}" r="10" fill="#ffffff" stroke="{PUR}" stroke-width="1.2"/>')
        f.text(x, y - 40, L, 11, "middle", 700, PUR)
    # cotas em Z (corrente)
    cad = [0, FRONT, Z_BRD, Z_PCB, Z_PF, Z_PF + PERF[2], bz0, bz1, TOT]
    for i in range(len(cad) - 1):
        w = cad[i + 1] - cad[i]
        a.dim((cad[i], -OH / 2), (cad[i + 1], -OH / 2), 26, "", False)
        x, y = a.p((cad[i] + cad[i + 1]) / 2, -OH / 2)
        if w * S < 30:
            f.text(x, y + 26 + 20, fmt(w), 9, "middle", 400, INK2, -90)
        else:
            f.text(x, y + 26 + 12, fmt(w), 10, "middle", 400, INK2)
    a.dim((0, -OH / 2), (TOT, -OH / 2), 90, fmt(TOT))
    a.dim((TOT, -OH / 2), (TOT, OH / 2), 34, fmt(OH))
    a.dim((0, IH / 2), (0, OH / 2), -22, fmt(WALL), True)
    a.leader(RIDGE_Z, IH / 2 + 0.3, *(a.p(RIDGE_Z, IH / 2)[0] + 40, a.p(RIDGE_Z, IH / 2)[1] - 72), "ranhura 20 × 1,4 × 0,6")
    a.leader(USB_Z, IH / 2 + 0.6, *(a.p(USB_Z, IH / 2)[0] - 40, a.p(USB_Z, IH / 2)[1] - 72), "rasgo USB-C", "end")

    # ---- B-B
    b = V(f, 560, 225 + IW / 2 * S + 40, S, 1, -1)      # (Z,X)  +X para cima
    b.title(TOT / 2, OW / 2 + 12.5, "CORTE B-B", "plano y = +8 (pela lingueta); +X para cima")
    for sg in (1, -1):
        b.rect(0, sg * WIN[0] / 2, FRONT, sg * OW / 2, 0, HATCH)
        b.rect(FRONT, sg * MOL_I[0] / 2, FRONT + 3.0, sg * MOL_O[0] / 2, 0, HATCH)
    b.rect(0, -OW / 2, D, -IW / 2, 0, HATCH)                   # parede -X
    b.rect(0, IW / 2, LZ0 - SLOT, OW / 2, 0, HATCH)            # parede +X (até a fenda)
    b.rect(LZ0, IW / 2, D, OW / 2, 0, HATCH)                    # lingueta + parede
    b.rect(D, -OW / 2, TOT, OW / 2, 0, HATCH)
    b.rect(BTN_Z - 1, BTN_TIP + 0.15 - 0.0, BTN_Z + 1, IW / 2, 0, HATCH)   # pino da lingueta
    b.rect(Z["tela"][0], -DISP[0] / 2, Z["tela"][1], DISP[0] / 2, 0, f'fill="{NAVY}" stroke="{PUR}" stroke-width="1"')
    b.rect(Z_BRD, -ESP[0] / 2, Z_PCB, ESP[0] / 2, 0, f'fill="#5F5E5A" stroke="{INK}" stroke-width="1"')
    b.rect(Z_PF, -PERF[0] / 2, Z_PF + PERF[2], PERF[0] / 2, 0, f'fill="#F1D9A8" stroke="#B8802B" stroke-width="1"')
    b.rect(bz0, -BAT[0] / 2, bz1, BAT[0] / 2, 0.8, f'fill="#CFEBDD" stroke="#0F6E56" stroke-width="1.2"')
    b.rect(BTN_Z - BTN[1] / 2, BTN_TIP - BTN[2], BTN_Z + BTN[1] / 2, BTN_TIP, 0, f'fill="#B4B2A9" stroke="{INK}" stroke-width="1"')
    b.line(-2, 0, TOT + 2, 0)
    b.dim((TOT, -OW / 2), (TOT, OW / 2), 34, fmt(OW))
    b.dim((LZ0 - SLOT, OW / 2), (LZ0, OW / 2), -22, fmt(SLOT), True)
    b.dim((LZ0, OW / 2), (LZ1, OW / 2), -44, fmt(LZ1 - LZ0))
    x, y = b.p(BTN_Z, BTN_TIP - BTN[2] / 2)
    f.raw(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x-70:.1f}" y2="{y+46:.1f}" stroke="{INK2}" stroke-width="0.8"/>')
    f.text(x - 74, y + 46, f"botão tátil {fmt(BTN[0])}×{fmt(BTN[1])}×{fmt(BTN[2])}", 10, "end", 400, INK2)
    x, y = b.p(BTN_Z, (BTN_TIP + IW / 2) / 2 + 0.2)
    f.raw(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x-95:.1f}" y2="{y-16:.1f}" stroke="{INK2}" stroke-width="0.8"/>')
    f.text(x - 99, y - 16, "pino 2 × 2 (folga 0,15 do botão)", 10, "end", 400, INK2)
    # legenda
    lx, ly = 560, 705
    f.text(lx, ly, "CAMADAS (Z a partir da frente)", 12, "start", 700)
    linhas = [("A", "frente impressa (parede da frente + moldura)", f"0 → {fmt(FRONT)}   (moldura até {fmt(FRONT+3)})"),
              ("B", f"tela Waveshare 1,69\" (vidro até a ponta dos espaçadores)", f"{fmt(FRONT)} → {fmt(Z_BRD)}   ({fmt(DISP[2])})"),
              ("C", "ESP32 (cima) e TP4056 (baixo), componentes para a tela", f"{fmt(Z_BRD)} → {fmt(Z_PCB)}   ({fmt(BOARDS_T)})"),
              ("—", "folga (módulos rentes à placa)", f"{fmt(Z_PCB)} → {fmt(Z_PF)}   ({fmt(PERF_GAP)})"),
              ("D", "placa perfurada", f"{fmt(Z_PF)} → {fmt(Z_PF+PERF[2])}   ({fmt(PERF[2])})"),
              ("—", "folga p/ pontas de solda + fita isolante", f"{fmt(Z_PF+PERF[2])} → {fmt(bz0)}   ({fmt(BACK_CLR)})"),
              ("E", "bateria LiPo 103450", f"{fmt(bz0)} → {fmt(bz1)}   ({fmt(BAT[2])})"),
              ("F", "tampa", f"{fmt(D)} → {fmt(TOT)}   ({fmt(LID)})")]
    for i, (L, t, z) in enumerate(linhas):
        y = ly + 26 + i * 22
        f.text(lx + 6, y, L, 11, "start", 700, PUR)
        f.text(lx + 30, y, t, 11, "start", 400, INK)
        f.text(lx + 560, y, z, 11, "end", 400, INK2)
    f.text(lx, ly + 26 + 8 * 22 + 8, f"Total: {fmt(TOT)} mm.  Espaço útil dentro do corpo: {fmt(IW)} × {fmt(IH)} × {fmt(D-FRONT)} mm.", 11, "start", 600)
    f.save("tec-02-cortes.svg")


# ======================================================================
# FOLHA 3 — peças impressas
# ======================================================================
def folha3():
    S = 8.0
    f = Fig(1200, 1160, "keychan — peças impressas: Frente (por dentro) e Tampa",
            "Frente vista por TRÁS (aberta): aqui +X fica à DIREITA.  Tracejado = oculto.", S, "3/4")
    oyF = 215 + (LY + LR) * S
    fr = V(f, 270, oyF, S, 1, -1)
    fr.title(0, LY + LR + 6, "FRENTE — vista por dentro")
    fr.rect(LX - LR, OH / 2 - 1.2, LX + LR, LY, 0, OUTL)
    fr.circ(LX, LY, LR)
    fr.rect(-OW / 2, -OH / 2, OW / 2, OH / 2, OR)
    fr.rect(LX - LR + 0.2, OH / 2 - 0.9, LX + LR - 0.2, OH / 2 + 0.5, 0, f'fill="{BODY}" stroke="none"')
    fr.circ(LX, LY + 0.3, 1.7, WHITE)
    fr.rect(-IW / 2, -IH / 2, IW / 2, IH / 2, IR, WHITE)
    fr.rect(-MOL_O[0] / 2, -MOL_O[1] / 2, MOL_O[0] / 2, MOL_O[1] / 2, MOL_O[2], OUTL)
    fr.rect(-MOL_I[0] / 2, -MOL_I[1] / 2, MOL_I[0] / 2, MOL_I[1] / 2, MOL_I[2], WHITE)
    fr.rect(-WIN[0] / 2, -WIN[1] / 2, WIN[0] / 2, WIN[1] / 2, WIN[2], f'fill="#F1EFE8" stroke="{PUR}" stroke-width="1.2"')
    # colunas (3 cantos; o 4º, em cima à ESQUERDA nesta vista, fica livre para os fios)
    a, bb = IW / 2, IH / 2
    for sx_, sy_ in ((1, 1), (1, -1), (-1, -1)):
        x0, x1 = sorted((sx_ * (a - 2.5), sx_ * a))
        y0, y1 = sorted((sy_ * (bb - 2.5), sy_ * bb))
        fr.rect(x0, y0, x1, y1, 0, f'fill="{PUR}" fill-opacity="0.35" stroke="{PUR}" stroke-width="1.2"')
    fr.text(-a + 3.5, bb - 3.3, "livre", 9, col=INK2)
    # pino da lingueta (por dentro)
    fr.rect(BTN_TIP + 0.15, BTN_Y - 1, a, BTN_Y + 1, 0, f'fill="{PUR}" stroke="none"')
    # ocultos
    fr.rect(a, LY0 - SLOT, OW / 2, LY1 + SLOT, 0, HID)
    fr.rect(a, LY0, OW / 2, LY1, 0, HID)
    fr.rect(-OW / 2, -NOTCH_W / 2, -a, NOTCH_W / 2, 0, HID)
    for sg in (1, -1):
        y0, y1 = sorted((sg * bb, sg * OH / 2))
        fr.rect(-USB[0] / 2, y0, USB[0] / 2, y1, 0, HID)
        g0, g1 = sorted((sg * bb, sg * (bb + GRV_D)))
        fr.rect(-GRV_W / 2, g0, GRV_W / 2, g1, 0, f'fill="none" stroke="{PUR}" stroke-width="1"')
    fr.line(-OW / 2 - 4, 0, OW / 2 + 4, 0)
    fr.line(0, -OH / 2 - 4, 0, OH / 2 + 4)
    # cotas
    fr.dim((-OW / 2, -OH / 2), (OW / 2, -OH / 2), 28)
    fr.dim((-IW / 2, -IH / 2), (IW / 2, -IH / 2), 52, fmt(IW) + " interno")
    fr.dim((-OW / 2, -OH / 2), (-OW / 2, OH / 2), -34)
    fr.dim((-IW / 2, -IH / 2), (-IW / 2, IH / 2), -62, fmt(IH) + " interno")
    fr.dim((OW / 2, -OH / 2), (OW / 2, LY + LR), 64, fmt(LY + LR + OH / 2) + " c/ alça")
    fr.dim((MOL_O[0] / 2, -3), (-MOL_O[0] / 2, -3), 0, fmt(MOL_O[0]) + " moldura")
    fr.dim((OW / 2 + 0.0, LY0), (OW / 2, LY1), 22, fmt(LY1 - LY0) + " lingueta", True)
    fr.dim((OW / 2, 0), (OW / 2, BTN_Y), 22, fmt(BTN_Y))
    fr.dim((-USB[0] / 2, OH / 2), (USB[0] / 2, OH / 2), -16, fmt(USB[0]), True)
    x, y = fr.p(-OW / 2, 0)
    x, y = fr.p(a - 1.25, bb - 1.25)
    fr.leader(a - 1.25, -bb + 1.25, *(fr.p(a, -bb)[0] + 40, fr.p(a, -bb)[1] + 12), "coluna 3×3 (2,5 visíveis)")
    fr.leader(a - 0.4, BTN_Y, *(fr.p(a, BTN_Y)[0] - 70, fr.p(a, BTN_Y)[1] + 40), "pino 2×2", "end")

    # ---------------- TAMPA ----------------
    tx = 900
    tp = V(f, tx, 215 + OH / 2 * S + 6, S, 1, -1)
    tp.title(0, OH / 2 + 4, "TAMPA — vista por dentro", "(impressa deitada, abas para cima)")
    tp.rect(-OW / 2, -OH / 2, OW / 2, OH / 2, OR)
    for sg in (1, -1):
        y0, y1 = sorted((sg * (YE - TAB_T), sg * YE))
        tp.rect(-TAB_W / 2, y0, TAB_W / 2, y1, 0, HATCH)
        g0, g1 = sorted((sg * YE, sg * (YE + FRISO_T)))
        tp.rect(-FRISO_W / 2, g0, FRISO_W / 2, g1, 0, HATCH)
    tp.line(-OW / 2 - 4, 0, OW / 2 + 4, 0)
    tp.line(0, -OH / 2 - 4, 0, OH / 2 + 4)
    tp.dim((-OW / 2, -OH / 2), (OW / 2, -OH / 2), 26)
    tp.dim((-TAB_W / 2, YE - 4.2), (TAB_W / 2, YE - 4.2), 0, fmt(TAB_W) + " aba")
    tp.dim((-FRISO_W / 2, YE - 8), (FRISO_W / 2, YE - 8), 0, fmt(FRISO_W) + " friso")
    tp.dim((OW / 2, -OH / 2), (OW / 2, OH / 2), 34)
    tp.dim((OW / 2 - 0.0, -YE), (OW / 2, YE), 62, fmt(2 * YE) + " (entre abas)")

    # corte da tampa (Y horizontal, Z vertical)
    ts = V(f, tx, 845, S, 1, -1)    # (Y,Z) Z para cima, z=0 = face externa da tampa
    ts.title(0, LIP_H + LID + 7, "TAMPA — corte pelo centro (x = 0)")
    ts.rect(-OH / 2, 0, OH / 2, LID, 0.5, HATCH)
    for sg in (1, -1):
        y0, y1 = sorted((sg * (YE - TAB_T), sg * YE))
        ts.rect(y0, LID, y1, LID + LIP_H, 0, HATCH)
        g0, g1 = sorted((sg * (YE - 0.05), sg * (YE - 0.05 + FRISO_T)))
        ts.rect(g0, LID + LIP_H / 2 - 0.5, g1, LID + LIP_H / 2 + 0.5, 0, HATCH)
    ts.dim((OH / 2, 0), (OH / 2, LID), 26, fmt(LID), True)
    ts.dim((OH / 2, LID), (OH / 2, LID + LIP_H), 26, fmt(LIP_H), True)
    ts.dim((-OH / 2, 0), (OH / 2, 0), 22)

    # detalhe do encaixe (zoom)
    Sd = 30.0
    zd = V(f, 120 - 24.6 * Sd, 985, Sd, 1, -1)     # (Y, Z) em coordenadas da CAIXA: Z cresce para cima
    zd.text(24.6, 5.2, "DETALHE DO ENCAIXE (corte, zoom)", 13, "start", 700, dy=-26)
    zd.text(24.6, 5.2, f"escala ≈ {Sd/3.78:.0f}:1", 10, "start", 400, INK2, dy=-10)
    # coordenadas: Z de D-4 a D+1.2 ; Y de 24.6 a 28
    z0 = D - 4.0
    # parede (Y 26.25..27.55), Z de z0..D  -> usamos v = Z - D + 4
    def Zv(zz):
        return zz - D + 4.0
    zd.rect(IH / 2, 0, OH / 2, Zv(D), 0, HATCH)
    zd.rect(IH / 2, Zv(RIDGE_Z - GRV_H / 2), IH / 2 + GRV_D, Zv(RIDGE_Z + GRV_H / 2), 0, f'fill="#ffffff" stroke="{PUR}" stroke-width="1"')
    zd.rect(24.6, Zv(D), OH / 2, Zv(TOT), 0, HATCH)
    zd.rect(YE - TAB_T, Zv(D - LIP_H), YE, Zv(D), 0, HATCH)
    zd.rect(YE - 0.05, Zv(RIDGE_Z - 0.5), YE - 0.05 + FRISO_T, Zv(RIDGE_Z + 0.5), 0, HATCH)
    zd.rect(24.6, 0, BAT[1] / 2, Zv(D), 0, f'fill="#CFEBDD" stroke="#0F6E56" stroke-width="1"')
    zd.dim((IH / 2 + GRV_D, Zv(RIDGE_Z - GRV_H / 2)), (IH / 2 + GRV_D, Zv(RIDGE_Z + GRV_H / 2)), 28, fmt(GRV_H))
    zd.dim((YE - 0.05 + FRISO_T, Zv(D - LIP_H)), (YE, Zv(D - LIP_H)), 24, fmt(FRISO_T) + " friso", True)
    zd.dim((YE, Zv(D - LIP_H)), (IH / 2, Zv(D - LIP_H)), 52, fmt(FIT), True)
    zd.leader(IH / 2 + GRV_D / 2, Zv(RIDGE_Z + GRV_H / 2) - 0.05, *(zd.p(IH / 2 + GRV_D, Zv(RIDGE_Z))[0] + 120, zd.p(IH / 2, Zv(RIDGE_Z))[1] + 4), f"ranhura {fmt(GRV_W)} × {fmt(GRV_H)}, fundo {fmt(GRV_D)}")
    x, y = zd.p(YE - TAB_T / 2, Zv(D - 2.3))
    f.raw(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x-60:.1f}" y2="{y+4:.1f}" stroke="{INK2}" stroke-width="0.8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{INK2}"/>')
    f.text(x - 64, y + 4, f"aba {fmt(TAB_T)} × {fmt(TAB_W)}", 10, "end", 400, INK2)
    x, y = zd.p(YE + 0.7, Zv(D) + 0.5)
    f.text(x + 4, y, "tampa", 10, "start", 400, INK2)
    x, y = zd.p(IH / 2 + 0.2, 0.3)
    nt = ["NOTAS", f"• Cavidade {fmt(IW)} × {fmt(IH)} (R{fmt(IR)}); parede {fmt(WALL)}; frente {fmt(FRONT)}.",
          f"• Moldura da tela {fmt(MOL_I[0])} × {fmt(MOL_I[1])} por dentro, 3 de altura.",
          "• 3 colunas 3×3 apoiam a placa; o 4º canto fica livre p/ os fios.",
          f"• Entalhe p/ abrir: {fmt(NOTCH_W)} de largura, na lateral direita (−X).",
          f"• Abas da tampa {fmt(TAB_W)} × {fmt(TAB_T)} × {fmt(LIP_H)}; friso {fmt(FRISO_W)} × {fmt(FRISO_T)}.",
          f"• Folga da tampa: {fmt(FIT)} por lado (parâmetro FIT)."]
    for i, t in enumerate(nt):
        f.text(640, 965 + i * 21, t, 11, "start", 700 if i == 0 else 400, INK if i == 0 else INK2)
    f.save("tec-03-pecas.svg")


# ======================================================================
# FOLHA 4 — placa perfurada
# ======================================================================
def folha4():
    S = 13.0
    f = Fig(1200, 1000, "keychan — placa perfurada 13 × 20 (lado dos componentes)",
            "Vista do lado virado para a tela (= olhar o chaveiro de frente). Coluna A à esquerda, linha 1 em cima. Passo 2,54 mm.", S, "4/4")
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
    v.text(cx, ey0 + 12.6, "ESP32-C3 Super Mini", 11, w=700, col="#ffffff")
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
    v.text(cx, ty0 + 10, "TP4056 USB-C", 11, w=700, col="#ffffff")
    v.text(cx, ty0 + TP[1] - 4.5, "USB-C", 9, col=INK)
    for i, nme in enumerate(["OUT+", "B+", "B−", "OUT−"]):
        x, y = v.p(tx0 + 1.8 + i * 4.4, ty0 + 1.4)
        v.f.text(x, y, nme, 8, "middle", 700, "#ffffff")
    # botão
    by = 17.4
    v.rect(-0.25, by - BTN[0] / 2, -0.25 + BTN[2], by + BTN[0] / 2, 0.3, f'fill="#B4B2A9" stroke="{INK}" stroke-width="1.2"')
    v.text(2.3, by, "botão", 9, w=700)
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
         ("ESP32-C3 Super Mini: 22,5 × 18", 600),
         ("  pinos nas colunas D e J, linhas 2 a 9 (G5 em D2, 5V em J2)", 400),
         ("  USB-C rente à borda de CIMA", 400),
         ("", 400),
         (f"TP4056 USB-C: {fmt(TP[1])} × {fmt(TP[0])}, colado com fita dupla face", 600),
         ("  USB-C rente à borda de BAIXO, centralizado", 400),
         ("  pernas: OUT+ → C10 · OUT− → L11 (B+ e B− ficam livres)", 400),
         ("", 400),
         (f"Botão tátil {fmt(BTN[0])} × {fmt(BTN[1])} × {fmt(BTN[2])}: deitado na borda ESQUERDA", 600),
         ("  terminais em B6 e B9; a haste passa ~0,25 mm da borda", 400),
         (f"  (centro a {fmt(by)} mm de cima = Y +{fmt(BTN_Y)} no case)", 400),
         ("", 400),
         ("Canto de cima à DIREITA (2 × 2 furos = 5,08 × 5,08): cortado,", 600),
         ("  por ali descem os fios da bateria (o 4º canto do case é livre)", 400),
         ("", 400),
         ("Fios/trilhas furo a furo: veja trilhas.svg e wokwi.svg", 400)]
    for i, (s_, w_) in enumerate(t):
        f.text(px, 150 + i * 23, s_, 11.5, "start", w_, INK if w_ >= 600 else INK2)
    f.save("tec-04-placa.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    folha1()
    folha2()
    folha3()
    folha4()
