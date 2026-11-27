"""Case do keychan (Bambu Lab A1) — gera jobs/<nome>.json para o SolidCraft.
Ajuste as medidas abaixo (meça as suas peças!) e rode, de dentro de cad/:
    python3 gen_case.py case      (com o runner.sh aberto num Terminal)
    python3 exportar.py out/case.stl

Eixos: X = largura, Y = altura (alça em +Y), Z = profundidade a partir da frente (Z=0).
Olhando a tela de frente, +X fica à ESQUERDA."""
import json, sys
name = sys.argv[1] if len(sys.argv) > 1 else "case"
C = []
def c(cmd, **p): C.append({"command": cmd, "params": p} if p else {"command": cmd})
def rr(cx, cy, w, h, r): c("sketch.rectangle.rounded", p0=[round(cx-w/2,3), round(cy-h/2,3)], p1=[round(cx+w/2,3), round(cy+h/2,3)], radius=r)
def rect(x0, y0, x1, y1): c("sketch.rectangle.two_point", p0=[round(min(x0,x1),3), round(min(y0,y1),3)], p1=[round(max(x0,x1),3), round(max(y0,y1),3)])
def body_cut(plane, off, draw, dist, tgt, nm):
    c("sketch.create", plane=plane, offset=off, name=nm); draw(); c("sketch.finish")
    c("solid.extrude", distance=dist, operation="cut", targets=[tgt], name=nm)
def body_join(plane, off, draw, dist, tgt, nm):
    c("sketch.create", plane=plane, offset=off, name=nm); draw(); c("sketch.finish")
    c("solid.extrude", distance=dist, operation="join", targets=[tgt], name=nm)

# ---------------- peças (mm) — confira com paquímetro ----------------
BAT = (34.2, 50.4, 10.4)       # bateria JYH LIP103450 (L, A, espessura) com folga
DISP = (31.5, 39.0, 6.0)       # tela Waveshare 1.69": PCB 31.5x39; vidro até a ponta dos espaçadores
ESP = (18.0, 22.5)             # ESP32-C3 Super Mini
TP = (17.0, 27.6)              # TP4056 USB-C
BOARDS_T = 4.4                 # placa + USB-C (componentes virados para a tela)
BTN = (6.0, 3.0, 5.0)          # botão tátil 3x6x5 (comprimento, espessura, altura com haste)
PERF = (33.0, 50.8, 1.6)       # placa perfurada cortada com 13 x 20 furos (passo 2,54)
PERF_GAP = 0.3                 # módulos colados/soldados rente à placa
BACK_CLR = 1.2                 # pontas de solda + fita isolante atrás da placa

WALL, FRONT, LID = 1.3, 1.2, 1.2
FIT = 0.2                      # folga da tampa por lado
IW, IH, IR = 35.0, 52.5, 2.3   # interno: bateria + folga; raio limitado pelos cantos da bateria
OW, OH, OR = IW+2*WALL, IH+2*WALL, 4.2
Z_BRD = FRONT + DISP[2]        # começo da camada das placas
Z_PCB = Z_BRD + BOARDS_T       # costas dos módulos
Z_PF = Z_PCB + PERF_GAP        # face da placa perfurada (apoia nas colunas)
D = Z_PF + PERF[2] + BACK_CLR + BAT[2]   # profundidade da caixa
USB_Z = Z_PCB - 1.0 - 1.6      # centro dos USB-C
TP_Y0 = -IH/2 + 0.15           # TP4056 embaixo (USB-C para baixo)
TP_Y1 = TP_Y0 + TP[1] + 0.4
ESP_Y1 = IH/2 - 0.15           # ESP32 em cima (USB-C para cima)
ESP_Y0 = ESP_Y1 - ESP[1] - 0.4
BTN_Y = 8.0                    # botão na lateral +X (esquerda olhando de frente), ao lado do ESP32
BTN_Z = Z_PF - BTN[1]/2          # botão deitado na placa perfurada
BTN_TIP = IW/2 - 0.75          # ponta da haste
LIP_H = 2.5
RIDGE_Z = D + LID - (LID + LIP_H/2)

# ---------------- Frente ----------------
c("sketch.create", plane="XY", name="Contorno"); rr(0, 0, OW, OH, OR); c("sketch.finish")
c("solid.extrude", distance=D, operation="new", body_name="Frente", name="Corpo")
body_cut("XY", FRONT, lambda: rr(0, 0, IW, IH, IR), D, "Frente", "Interior")
c("solid.fillet", edges=[[0, -OH/2, 0]], radius=1.5, body="Frente")
c("solid.fillet", edges=[[0, -OH/2, D]], radius=0.4, body="Frente")
body_cut("XY", 0, lambda: rr(0, 0, 28.8, 33.6, 4), FRONT+1, "Frente", "Janela tela")
c("solid.chamfer", edges=[[0, -16.8, 0]], distance=0.5, body="Frente")
def moldura(): rr(0, 0, DISP[0]+2.2, DISP[1]+2.2, 1.5); rr(0, 0, DISP[0]+0.6, DISP[1]+0.6, 1)
body_join("XY", FRONT, moldura, 3.0, "Frente", "Moldura tela")
usb = lambda: rr(0, -USB_Z, 9.4, 3.6, 1.7)                  # XZ: y do esboço = -Z
body_cut("XZ", -(OH/2+1), usb, 3, "Frente", "USB-C carregar (TP4056)")
body_cut("XZ", OH/2-2, usb, 3, "Frente", "USB-C programar (ESP32)")
def lingueta():                                              # U recortado: dobradiça do lado de trás
    y0, y1, z0, z1 = BTN_Y-3, BTN_Y+3, BTN_Z-3.5, BTN_Z+4.5
    rect(y0-0.6, z0-0.6, y0, z1); rect(y1, z0-0.6, y1+0.6, z1); rect(y0, z0-0.6, y1, z0)
body_cut("YZ", IW/2-1, lingueta, 4, "Frente", "Lingueta botao")
body_join("YZ", BTN_TIP+0.15, lambda: rect(BTN_Y-1, BTN_Z-1, BTN_Y+1, BTN_Z+1), IW/2-BTN_TIP, "Frente", "Pino lingueta")
ranhura = lambda: rect(-10, -(RIDGE_Z+0.7), 10, -(RIDGE_Z-0.7))
body_cut("XZ", -(IH/2+0.6), ranhura, 0.6, "Frente", "Ranhura baixo")
body_cut("XZ", IH/2, ranhura, 0.6, "Frente", "Ranhura cima")
body_cut("YZ", -(OW/2+1), lambda: rect(-6, D-1.3, 6, D+1), 3, "Frente", "Entalhe abrir")
def colunas():                                                # apoio da placa perfurada (3 cantos;
    a, b = IW/2, IH/2                                         #  o 4º fica livre para os fios da bateria)
    rect(a-2.5, b-2.5, a+0.5, b+0.5); rect(a-2.5, -b+2.5, a+0.5, -b-0.5); rect(-a+2.5, -b+2.5, -a-0.5, -b-0.5)
body_join("XY", FRONT, colunas, Z_PF-FRONT, "Frente", "Colunas placa")
LX, LY, LR = 12.0, OH/2+2.8, 3.6                             # alça no canto de cima
body_join("XY", 0, lambda: rect(LX-LR, OH/2-1.0, LX+LR, LY), 4, "Frente", "Alca base")
body_join("XY", 0, lambda: c("sketch.circle.center", center=[LX, LY], radius=LR), 4, "Frente", "Alca aro")
body_cut("XY", 0, lambda: c("sketch.circle.center", center=[LX, LY+0.3], radius=1.7), 5, "Frente", "Alca furo")

# ---------------- Tampa (deitada, abas para cima) ----------------
X = 46
c("sketch.create", plane="XY", name="Tampa"); rr(X, 0, OW, OH, OR); c("sketch.finish")
c("solid.extrude", distance=LID, operation="new", body_name="Tampa", name="Tampa")
c("solid.fillet", edges=[[X, -OH/2, 0]], radius=1.0, body="Tampa")
ye = IH/2 - FIT
def abas(): rect(X-11, ye-0.8, X+11, ye); rect(X-11, -ye, X+11, -ye+0.8)
body_join("XY", LID, abas, LIP_H, "Tampa", "Abas encaixe")
rz = LID + LIP_H/2
body_join("XZ", ye-0.05, lambda: rect(X-9, -(rz+0.5), X+9, -(rz-0.5)), 0.55, "Tampa", "Friso cima")
body_join("XZ", -ye-0.5, lambda: rect(X-9, -(rz+0.5), X+9, -(rz-0.5)), 0.55, "Tampa", "Friso baixo")

import os; os.makedirs("jobs", exist_ok=True)
json.dump({"commands": C}, open(f"jobs/{name}.json", "w"), indent=1)
print(name, len(C), "comandos; externo %.1f x %.1f x %.1f mm (+ alça)" % (OW, OH, D+LID))
