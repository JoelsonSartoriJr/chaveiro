# Eletrônica: ligações, pinagem e placa perfurada

## Esquema de ligação

![Esquema de ligação](img/esquema.svg)

Regras do projeto:

- Vermelho = positivo; preto tracejado = GND. O GND da tela, o OUT− do
  TP4056 e o botão vão no mesmo GND.
- A tela é alimentada pelo **3V3** do ESP32 (**nunca** pelo 5V).
- **Sem diodo de proteção:** OUT+ do TP4056 vai direto no pino 5V do ESP32. Por
  isso o USB-C de **cima** (ESP32) só pode ser usado com a bateria
  **desconectada**.

## Pinagem (ESP32-C3 Super Mini)

Vem de `firmware/src/config.h`.

| Sinal | GPIO | Fio da tela | Observação |
| ----- | ---- | ----------- | ---------- |
| VCC | 3V3 | roxo | nunca no 5V |
| GND | GND | branco | |
| SCLK (CLK) | 4 | laranja | SPI a 40 MHz (20 MHz se aparecer chuvisco) |
| MOSI (DIN) | 6 | verde | |
| CS | 7 | amarelo | |
| DC | 1 | azul | |
| RST | 0 | vermelho | |
| BL | 3 | cinza | brilho por PWM |
| Botão | 5 | | para o GND; segurar 1,5 s desliga |
| LED azul | 8 | | ativo em nível baixo (aceso = rede no ar) |

Alimentação: TP4056 OUT+ → **5V**, OUT− → **GND**. Bateria: vermelho → B+,
preto → B−; o fio amarelo (sensor de temperatura) não é usado, isole a ponta.

## Placa perfurada 13 × 20

![Placa perfurada](img/tec-04-placa.svg)

Os furos têm nome de batalha naval: colunas **A–M** (da esquerda) e linhas
**1–20** (de cima), vistos pelo lado dos componentes (o lado virado para a tela).

| Item | Posição |
| ---- | ------- |
| ESP32 | pinos nas colunas **D** e **J**, linhas 2 a 9 (G5 em D2, 5V em J2); USB-C rente à borda de cima |
| TP4056 | USB-C rente à borda de baixo, centralizado, colado com fita dupla face |
| Pernas do TP4056 | **OUT+ → C10**, **OUT− → L11** (B+ e B− ficam livres para a bateria) |
| Botão | deitado na borda esquerda, terminais em **B6** e **B9** |
| Canto cortado | 2 × 2 furos (5,08 × 5,08) em cima à direita, por onde descem os fios da bateria |

## Ligações furo a furo

Quem liga em quem, estilo Wokwi:

![Diagrama estilo Wokwi](img/wokwi.svg)

Mapa de todas as trilhas, frente e verso:

![Trilhas da placa](img/trilhas.svg)

| Trilha | Liga | Caminho |
| ------ | ---- | ------- |
| T1 | botão → G5 | B6 – A6 – A5 – A4 – A3 – A2 – A1 – B1 – C1 – D1 – D2 |
| T2 | OUT+ → 5V | C10 – D10 – E10 – F10 – G10 – H10 – H9 … H3 – H2 – I2 – J2 |
| T3 | GND | B9 – A9 – A10 – A11 – A12 – B12 – … – L12 – M12; L11 – L12; M12 – M11 … M4 – M3 – L3 – K3 – J3 |
| T4 a T10 | pontes da tela | K4–J4 (3V3), K5–J5 (G4), K6–J6 (G3), K8–J8 (G1), K9–J9 (G0), C3–D3 (G6), C4–D4 (G7) |

A tela entra pelos furos K4 (VCC), M5 (GND), C3 (DIN), K5 (CLK), C4 (CS), K8 (DC),
K9 (RST) e K6 (BL). A **linha 11 fica vazia** de propósito: é a faixa de
segurança entre o 5V (linha 10) e o GND (linha 12).

## Testes com o multímetro (antes de ligar)

| Tem que bipar | **NÃO** pode bipar |
| ------------- | ------------------ |
| C10 ↔ J2 (5V) | **J2 (5V) ↔ J3 (GND)** |
| B6 ↔ D2 (botão–G5) | **J4 (3V3) ↔ J3 (GND)** |
| B9 ↔ J3, L11 ↔ J3, M5 ↔ J3 (GND) | **J2 (5V) ↔ J4 (3V3)** |
| cada furo da tela ↔ seu pino | furos vizinhos de trilhas diferentes |

## Energia

- Autonomia estimada: **~15 h** com WiFi e tela acesos (bateria de 1800 mAh).
- Desligado (sono profundo), o LED vermelho de power do ESP32 gasta ~1–2 mA. Para
  durar meses desligado, retire esse LED com o ferro de solda.
- Carregar: USB-C de **baixo** (TP4056); o LED vermelho do carregador acende
  enquanto carrega.
