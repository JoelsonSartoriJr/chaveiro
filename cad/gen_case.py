"""Case do keychan: medidas, modelagem (SolidCraft) e arquivos para a Bambu Lab A1.
    python3 cad/gen_case.py   ->  cad/keychan_case.sc e cad/imprimir/ (2 STLs + .3mf)
Eixos: X = largura, Y = altura (alça em +Y), Z = profundidade a partir da frente (Z=0).
Olhando a tela de frente, +X fica à ESQUERDA."""
import json, os, shutil, struct, subprocess, sys, tempfile, zipfile
C = []
def c(cmd, **p): C.append({"command": cmd, "params": p} if p else {"command": cmd})
def rr(cx, cy, w, h, r): c("sketch.rectangle.rounded", p0=[round(cx-w/2,3), round(cy-h/2,3)], p1=[round(cx+w/2,3), round(cy+h/2,3)], radius=r)
def rect(x0, y0, x1, y1): c("sketch.rectangle.two_point", p0=[round(min(x0,x1),3), round(min(y0,y1),3)], p1=[round(max(x0,x1),3), round(max(y0,y1),3)])
def body(op, plane, off, draw, dist, tgt, nm):
    c("sketch.create", plane=plane, offset=off, name=nm); draw(); c("sketch.finish")
    c("solid.extrude", distance=dist, operation=op, targets=[tgt], name=nm)
body_cut = lambda *a: body("cut", *a)
body_join = lambda *a: body("join", *a)

# ---------------- peças (mm) — confira com paquímetro ----------------
BAT = (34.2, 50.4, 10.4)       # bateria JYH LIP103450 (L, A, espessura) com folga
DISP = (31.5, 39.0, 6.0)       # tela Waveshare 1.69": PCB 31.5x39; vidro até a ponta dos espaçadores
ESP = (18.0, 22.5)             # ESP32-C3 Super Mini
TP = (17.0, 27.6)              # TP4056 USB-C
BOARDS_T = 4.4                 # placa + USB-C (componentes virados para a tela)
PERF = (33.0, 50.8, 1.6)       # placa perfurada cortada com 13 x 20 furos (passo 2,54)
PERF_GAP = 0.3                 # módulos rente à placa
BACK_CLR = 1.2                 # pontas de solda + fita isolante atrás da placa

FRONT, LID = 1.2, 1.2           # frente e fundo da tampa
IW, IH, IR = 34.8, 51.4, 1.3    # cavidade da bateria/placas: bateria + 0,6 / 1,0
OW, OH, OR = 40.0, 56.0, 6.0    # contorno "seixo" (cantos R6, parede mínima ~1 mm no canto)
RF, RB = 3.0, 2.0               # frente e costas abauladas (filetes)
POCKET = (DISP[0]+0.6, DISP[1]+0.6, 1.0)   # bolso justo da tela
WIN = (28.8, 33.6, 4.0)         # janela da tela (L, A, raio)
WIN_CH = 0.8                    # chanfro da janela
USB = (9.4, 3.6, 1.7)           # rasgos USB-C (L, A, raio)
LY, LR, LH, LT = OH/2+2.6, 3.6, 1.7, 4.0   # alça centralizada: centro, raio, raio do furo, espessura
Z_BRD = FRONT + DISP[2]         # começo da camada das placas
Z_PCB = Z_BRD + BOARDS_T        # costas dos módulos
Z_PF = Z_PCB + PERF_GAP         # face da placa perfurada (apoia nas colunas)
D = Z_PF + PERF[2] + BACK_CLR + BAT[2]   # da frente até as costas da bateria
TOT = D + LID                   # espessura total
LCUP = 4.5                      # altura da tampa-concha
ZS = TOT - LCUP                 # emenda frente/tampa
TG = (1.0, 2.0, 0.15)           # língua da tampa: espessura, altura, folga por lado
TG_X, TG_Y = 11.0, 17.0         # meia-largura das línguas (cima/baixo, laterais)
USB_Z = Z_PCB - 1.0 - 1.6       # centro dos USB-C
X = 50                          # tampa ao lado da frente, na mesa

# ---------------- Frente ----------------
c("sketch.create", plane="XY", name="Contorno"); rr(0, 0, OW, OH, OR); c("sketch.finish")
c("solid.extrude", distance=ZS, operation="new", body_name="Frente", name="Corpo")
c("solid.fillet", edges=[[0, -OH/2, 0]], radius=RF, body="Frente")
c("solid.fillet", edges=[[0, -OH/2, ZS]], radius=0.4, body="Frente")
body_cut("XY", FRONT, lambda: rr(0, 0, *POCKET), DISP[2], "Frente", "Bolso tela")
body_cut("XY", Z_BRD, lambda: rr(0, 0, IW, IH, IR), ZS, "Frente", "Interior")
body_cut("XY", 0, lambda: rr(0, 0, *WIN), FRONT+1, "Frente", "Janela tela")
c("solid.chamfer", edges=[[0, -WIN[1]/2, 0]], distance=WIN_CH, body="Frente")
usb = lambda: rr(0, -USB_Z, *USB)                                 # XZ: y do esboço = -Z
body_cut("XZ", -(OH/2+1), usb, (OH-IH)/2+2, "Frente", "USB-C carregar (TP4056)")
body_cut("XZ", IH/2-1, usb, (OH-IH)/2+2, "Frente", "USB-C programar (ESP32)")
t, h, f = TG
def rebaixo():                                                    # canal da língua, dentro da parede
    rect(-TG_X-0.5, IH/2-0.5, TG_X+0.5, IH/2+t+f); rect(-TG_X-0.5, -IH/2+0.5, TG_X+0.5, -IH/2-t-f)
    rect(IW/2-0.5, -TG_Y-0.5, IW/2+t+f, TG_Y+0.5); rect(-IW/2+0.5, -TG_Y-0.5, -IW/2-t-f, TG_Y+0.5)
body_cut("XY", ZS-h-0.3, rebaixo, h+1.3, "Frente", "Canal tampa")
def ranhura(): rect(-TG_X+1.5, IH/2, TG_X-1.5, IH/2+t+f+0.4); rect(-TG_X+1.5, -IH/2, TG_X-1.5, -IH/2-t-f-0.4)
body_cut("XY", ZS-h/2-0.6, ranhura, 1.2, "Frente", "Ranhura trava")
body_cut("YZ", -(OW/2+1), lambda: rect(-6, ZS-1.2, 6, ZS+1), 2.2, "Frente", "Entalhe abrir")
def colunas():                                                    # apoio da placa (3 cantos; o 4º
    a, b = IW/2, IH/2                                             #  fica livre para os fios da bateria)
    rect(a-2.5, b-2.5, a+0.5, b+0.5); rect(a-2.5, -b+2.5, a+0.5, -b-0.5); rect(-a+2.5, -b+2.5, -a-0.5, -b-0.5)
body_join("XY", FRONT, colunas, Z_PF-FRONT, "Frente", "Colunas placa")
body_join("XY", 0, lambda: rect(-LR, OH/2-5, LR, LY), LT, "Frente", "Alca base")
body_join("XY", 0, lambda: c("sketch.circle.center", center=[0, LY], radius=LR), LT, "Frente", "Alca aro")
body_cut("XY", 0, lambda: c("sketch.circle.center", center=[0, LY+0.3], radius=LH), LT+1, "Frente", "Alca furo")

# ---------------- Tampa-concha (deitada, costas na mesa, língua para cima) ----------------
c("sketch.create", plane="XY", name="Tampa"); rr(X, 0, OW, OH, OR); c("sketch.finish")
c("solid.extrude", distance=LCUP, operation="new", body_name="Tampa", name="Tampa")
c("solid.fillet", edges=[[X, -OH/2, 0]], radius=RB, body="Tampa")
c("solid.fillet", edges=[[X, -OH/2, LCUP]], radius=0.4, body="Tampa")
body_cut("XY", LID, lambda: rr(X, 0, IW, IH, IR), LCUP, "Tampa", "Interior tampa")
def lingua():
    rect(X-TG_X, IH/2, X+TG_X, IH/2+t); rect(X-TG_X, -IH/2, X+TG_X, -IH/2-t)
    rect(X+IW/2, -TG_Y, X+IW/2+t, TG_Y); rect(X-IW/2, -TG_Y, X-IW/2-t, TG_Y)
body_join("XY", LCUP-0.01, lingua, h+0.01, "Tampa", "Lingua")
def friso(): rect(X-TG_X+2, IH/2+t-0.01, X+TG_X-2, IH/2+t+0.3); rect(X-TG_X+2, -IH/2-t+0.01, X+TG_X-2, -IH/2-t-0.3)
body_join("XY", LCUP+h/2-0.4, friso, 0.8, "Tampa", "Friso trava")

# ---------------- SolidCraft -> .sc, STLs e .3mf da A1 ----------------
HERE = os.path.dirname(os.path.abspath(__file__))
CLI = shutil.which("solidcraft-cli") or "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"
tmp = tempfile.mkdtemp()
job, stl = os.path.join(tmp, "case.json"), os.path.join(tmp, "case.stl")
json.dump({"commands": C}, open(job, "w"))
for out in (os.path.join(HERE, "keychan_case.sc"), stl):
    subprocess.run([CLI, "run", job, "--out", out, "--quiet"], check=True)

data = open(stl, "rb").read()
n = struct.unpack("<I", data[80:84])[0]
parts = {"Frente": ([], 0.0), "Tampa": ([], float(X))}
for i in range(n):
    t = struct.unpack("<12f", data[84+i*50: 132+i*50])[3:]
    parts["Tampa" if (t[0]+t[3]+t[6])/3 > X/2 else "Frente"][0].append(t)
allp = [t[i:i+3] for ts, _ in parts.values() for t in ts for i in (0, 3, 6)]
mn = [min(p[k] for p in allp) for k in range(3)]; mx = [max(p[k] for p in allp) for k in range(3)]
off = (128-(mn[0]+mx[0])/2, 128-(mn[1]+mx[1])/2, -mn[2])          # centro da mesa 256x256
dst = os.path.join(HERE, "imprimir"); os.makedirs(dst, exist_ok=True)
objs, items = [], []
for k, (nm, (ts, x0)) in enumerate(parts.items(), 1):
    with open(os.path.join(dst, f"keychan_{nm.lower()}.stl"), "wb") as f:
        f.write(nm.encode().ljust(80) + struct.pack("<I", len(ts)))
        for t in ts: f.write(struct.pack("<12fH", 0, 0, 0, *[v - x0 if j % 3 == 0 else v for j, v in enumerate(t)], 0))
    idx, tri = {}, []
    for t in ts:
        v = [idx.setdefault(tuple(round(a, 4) for a in t[j:j+3]), len(idx)) for j in (0, 3, 6)]
        if len(set(v)) == 3: tri.append(v)
    vs = "".join(f'<vertex x="{a}" y="{b}" z="{z}"/>' for a, b, z in idx)
    tr = "".join(f'<triangle v1="{a}" v2="{b}" v3="{z}"/>' for a, b, z in tri)
    objs.append(f'<object id="{k}" name="{nm}" type="model"><mesh><vertices>{vs}</vertices><triangles>{tr}</triangles></mesh></object>')
    items.append(f'<item objectid="{k}" transform="1 0 0 0 1 0 0 0 1 {off[0]:.4f} {off[1]:.4f} {off[2]:.4f}" printable="1"/>')
X3 = '<?xml version="1.0" encoding="UTF-8"?>\n'
with zipfile.ZipFile(os.path.join(dst, "keychan_placa_A1.3mf"), "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", X3 + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
               '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
               '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    z.writestr("_rels/.rels", X3 + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
               '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    z.writestr("3D/3dmodel.model", X3 + '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
               f'<metadata name="Title">keychan - Bambu Lab A1</metadata><resources>{"".join(objs)}</resources><build>{"".join(items)}</build></model>')
shutil.rmtree(tmp)
print("externo %.1f x %.1f x %.1f mm (+ alça);" % (OW, OH, D+LID), ", ".join(f"{k} {len(v[0])} tri" for k, v in parts.items()))
