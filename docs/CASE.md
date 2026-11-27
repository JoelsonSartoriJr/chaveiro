# Case 3D: medidas e desenhos técnicos

Todas as medidas vêm de `cad/gen_case.py` e os desenhos desta página são
gerados dele por `docs/tools/desenhos.py`. Mudou uma medida? Gere de novo
(veja [FIRMWARE.md](FIRMWARE.md#gerar-o-case-e-os-desenhos)).

Unidade: **mm**. Eixos: **X** = largura, **Y** = altura (alça em +Y),
**Z** = profundidade a partir da frente (Z = 0). Olhando a tela de frente,
**+X fica à esquerda** (é por lá que fica o botão).

## Folha 1: vistas externas

![Vistas externas](img/tec-01-vistas.svg)

## Folha 2: cortes e camadas

![Cortes](img/tec-02-cortes.svg)

Empilhamento no eixo Z (da frente para a tampa):

| Camada | Z inicial → final | Espessura |
| ------ | ----------------- | --------- |
| Parede da frente | 0 → 1,2 | 1,2 |
| Tela (vidro até a ponta dos espaçadores) | 1,2 → 7,2 | 6,0 |
| ESP32 / TP4056 (componentes para a tela) | 7,2 → 11,6 | 4,4 |
| Folga (módulos rentes à placa) | 11,6 → 11,9 | 0,3 |
| Placa perfurada | 11,9 → 13,5 | 1,6 |
| Folga para pontas de solda e fita isolante | 13,5 → 14,7 | 1,2 |
| Bateria | 14,7 → 25,1 | 10,4 |
| Tampa | 25,1 → 26,3 | 1,2 |

## Folha 3: peças impressas

![Peças impressas](img/tec-03-pecas.svg)

## Cotas gerais

| Item | Medida |
| ---- | ------ |
| Externo (frente) | 37,6 × 55,1 × 25,1, raio dos cantos R4,2 |
| Externo com a tampa | 37,6 × 55,1 × 26,3 |
| Interno | 35,0 × 52,5 (R2,3) × 23,9 de profundidade útil |
| Parede / frente / tampa | 1,3 / 1,2 / 1,2 |
| Janela da tela | 28,8 × 33,6, R4, centrada (4,4 dos lados, 10,75 em cima e embaixo) |
| Moldura da tela | 33,7 × 41,2 por fora, 32,1 × 39,6 por dentro, 3 de altura |
| Rasgos USB-C (cima e baixo) | 9,4 × 3,6 (cantos R1,7), centro a 9,0 da frente |
| Lingueta do botão | 6 × 8 (Z de 6,9 a 14,9), centro em Y = +8, Z = 10,4; fendas de 0,6 |
| Pino da lingueta | 2 × 2, a 0,15 do botão |
| Alça | espessura 4, aro Ø7,2, furo Ø3,4, eixo a 12 do centro e a 6,8 da borda |
| Colunas da placa | 3 cantos, 3 × 3 (2,5 visíveis), do Z = 1,2 até 11,9 |
| Ranhura da tampa (cima e baixo) | 20 × 1,4, fundo de 0,6, centro em Z = 23,85 |
| Entalhe para abrir | 12 de largura, na lateral direita |
| Abas da tampa | 22 × 0,8 × 2,5, friso 18 × 0,55 |
| Folga da tampa (`FIT`) | 0,2 por lado |

## Conferência das peças (meça as suas!)

O case foi desenhado para estas peças. Se a sua for maior que o "limite",
ajuste a medida em `cad/gen_case.py` e gere de novo.

| Peça | Medida usada | Espaço no case | Folga |
| ---- | ------------ | -------------- | ----- |
| Bateria (L × A × esp.) | 34,2 × 50,4 × 10,4 | 35,0 × 52,5 × 10,4 | 0,8 / 2,1 |
| Tela (PCB) | 31,5 × 39,0 | moldura 32,1 × 39,6 | 0,3 por lado |
| Tela (espessura) | 6,0 | 6,0 | 0 (é a que mais pesa) |
| Placa perfurada | 33,0 × 50,8 × 1,6 | 35,0 × 52,5 | 1,0 / 0,85 por lado |
| ESP32-C3 Super Mini | 22,5 × 18 | camada de 4,4 com o USB-C | |
| TP4056 USB-C | 27,6 × 17 | camada de 4,4 com o USB-C | |
| Botão tátil (comp. × esp. × alt.) | 6 × 3 × 5 | lingueta 6 × 8 | |

## Impressão

| Ajuste | Valor |
| ------ | ----- |
| Impressora / material | Bambu Lab A1, PLA |
| Camada / paredes / preenchimento | 0,2 mm / 3 / 15 % |
| Suportes | nenhum |
| Frente | janela virada para a mesa (já está assim no `.3mf`) |
| Tampa | deitada, abas para cima |
| Tolerância típica FDM | ±0,2 mm |

Arquivo pronto: `cad/imprimir/keychan_placa_A1.3mf` (as duas peças na mesa).
Se o Bambu Studio perguntar "carregar como um objeto só?", responda **Não**.
