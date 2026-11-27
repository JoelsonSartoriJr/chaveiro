# keychan

Chaveiro com tela de 1,69" que mostra uma foto ou GIF. Cria a própria rede WiFi
(`keychan` / `keychan123`); a imagem é enviada pela página `http://192.168.4.1`
e fica salva na flash.

<img src="docs/img/referencia.jpg" alt="Referência" width="320">

| | |
| - | - |
| Case | 37,2 × 53,8 × 26,3 mm (60,2 com a alça), 2 peças em PLA, sem suportes |
| Tela | 240 × 280 px, ST7789V2, SPI 40 MHz |
| Memória | 1 imagem, ou animação de até 10 quadros 240×280 / 40 quadros 120×140 |
| Autonomia | ~15 h ligado (estimativa) |

> **Atenção:** não há diodo entre a bateria e o USB-C do ESP32 (J1, em cima).
> Com a bateria ligada, **nunca** use J1: carregue por J2 (embaixo) e atualize
> o firmware pelo WiFi.

## Eletrônica

### Lista de materiais

| Ref | Qtd | Peça | Observação |
| --- | --- | ---- | ---------- |
| U1 | 1 | ESP32-C3 Super Mini | 22,5 × 18 mm; J1 = USB-C de gravação |
| U2 | 1 | TP4056 USB-C com proteção | 27,6 × 17 mm; J2 = USB-C de carga |
| U3 | 1 | Waveshare 1,69" LCD (ST7789V2) | PCB 31,5 × 39,0, 6,0 mm até a ponta dos espaçadores |
| BT1 | 1 | LiPo JYH LIP103450, 3,7 V 1800 mAh | máx. 50,4 × 34,2 × 10,4 mm |
| SW1 | 1 | Botão tátil 6 × 3 × 5 mm, 2 terminais | pull-up interno |
| PCB1 | 1 | Placa perfurada 2,54 mm | 13 × 20 furos (33,0 × 50,8), canto L1–M2 cortado |
| — | 16 | Pinos de barra (só o metal) | U1 rente à placa |
| — | — | Fio 26–30 AWG, fita dupla face, fita kapton, argola | |

### Esquema

![Esquema elétrico](docs/img/esquema.svg)

### Ligações (netlist)

| Rede | U1 | Outros pinos | Furos na PCB1 | Fio de U3 |
| ---- | -- | ------------ | ------------- | --------- |
| VBAT | — | BT1+ → U2 B+, BT1− → U2 B− | direto no U2 | — |
| +5V | 5V | U2 OUT+ | C10 → T2 → J2 | — |
| GND | GND | U2 OUT−, SW1, U3 GND | T3 (B9, L11, M5 → J3) | branco |
| +3V3 | 3V3 | U3 VCC | K4–J4 | roxo |
| SCLK | GPIO4 | U3 CLK | K5–J5 | laranja |
| MOSI | GPIO6 | U3 DIN | C3–D3 | verde |
| CS | GPIO7 | U3 CS | C4–D4 | amarelo |
| DC | GPIO1 | U3 DC | K8–J8 | azul |
| RST | GPIO0 | U3 RST | K9–J9 | vermelho |
| BL | GPIO3 | U3 BL (PWM) | K6–J6 | cinza |
| BTN | GPIO5 | SW1 | B6 → T1 → D2 | — |
| LED | GPIO8 | LED azul de U1 | — | — |

Fio amarelo (NTC) da BT1: isolado, sem uso.

### Placa perfurada

Furos: colunas **A–M** (esquerda → direita), linhas **1–20** (cima → baixo),
vistos pelo lado dos componentes (virado para a tela).

![Placa perfurada](docs/img/tec-02-placa.svg)
![Trilhas](docs/img/trilhas.svg)

| Trilha (verso) | Rede | Caminho |
| -------------- | ---- | ------- |
| T1 | BTN | B6 – A6 … A1 – B1 – C1 – D1 – D2 |
| T2 | +5V | C10 – D10 … H10 – H9 … H2 – I2 – J2 |
| T3 | GND | B9 – A9 – A12 – B12 … M12; L11 – L12; M12 – M3 – L3 – K3 – J3 |
| T4–T10 | sinais de U3 | pontes curtas da tabela de ligações |

A linha 11 fica vazia de propósito: isola +5V (linha 10) de GND (linha 12).

**Teste com multímetro antes de energizar:** C10↔J2, B6↔D2, B9/L11/M5↔J3 e
cada fio de U3↔seu pino têm que bipar; J2↔J3, J4↔J3 e J2↔J4 **não** podem.

## Montagem

1. **Imprimir** `cad/imprimir/keychan_placa_A1.3mf` (Bambu Lab A1, PLA, 0,2 mm,
   3 paredes, 15 %, sem suportes). Solte a lingueta do botão com estilete.
2. **Gravar** U1 sozinho pelo J1: `cd firmware && pio run -t upload`.
3. **Soldar** na PCB1: U1 (colunas D/J, linhas 2–9, USB-C na borda de cima),
   U2 colado com o USB-C na borda de baixo (OUT+ → C10, OUT− → L11 com pernas
   de fio), SW1 deitado na borda esquerda (B6/B9, haste ~0,25 mm para fora).
   Faça T1–T3 no verso e ligue os fios de U3 com as pontes T4–T10.
4. **Testar** sem bateria, pelo J1: olho na tela, rede `keychan`, imagem enviada,
   botão desliga/liga. Tire o cabo.
5. **Bateria:** fios pelo canto cortado, vermelho em B+, preto em B−. Isole o
   verso com kapton.
6. **Fechar:** U3 na moldura (vidro para a janela), PCB1 com os componentes para
   a tela até as 3 colunas, BT1 por cima, tampa até o clique.

![Vistas do case](docs/img/tec-01-vistas.svg)

## Uso

| | |
| - | - |
| Enviar imagem | Rede `keychan` → `http://192.168.4.1` → Escolher → Enviar (JPG, PNG, GIF animado…) |
| Desligar / ligar | Segurar o botão 1,5 s / apertar |
| Carregar | J2 (embaixo); LED vermelho = carregando |
| Atualizar firmware | `pio run` e envie `firmware/.pio/build/keychan/firmware.bin` pela página |
| Brilho, inverter cores, voltar ao olho | Na página (ficam salvos) |

| Problema | Solução |
| -------- | ------- |
| Tela preta | Ligue BL direto no 3V3; se acender, confira SPI e VCC no +3V3 |
| Imagem em negativo | Botão *Inverter cores* |
| Chuvisco | `-DKEYCHAN_SPI_HZ=20000000` em `build_flags` |
| Rede não aparece | LED azul piscando = falha no WiFi: desligue e ligue |
| Desliga sozinho / botão não clica | Lixe ou calce o pino da lingueta |
| Tampa dura ou solta | Mude `FIT` em `cad/gen_case.py` |

Desligado, o LED de power do U1 gasta ~1–2 mA; retire-o para durar meses.

## Código

```
firmware/  src/main.cpp   tudo (tela, animação na flash, WiFi/WebSocket/OTA, botão)
           src/config.h   pinagem e ajustes (SPI, rotação, inversão, potência do WiFi)
           web/index.html página, embutida em gzip no build (scripts/prebuild.py)
           .env           AP_SSID / AP_PASS opcionais (copie de .env.example)
cad/       gen_case.py    medidas + modelo; gera keychan_case.sc e imprimir/
docs/      tools/         geram docs/img (desenhos.py, esquema.py, gerar_trilhas.py)
```

Envio de imagem por WebSocket (porta 81): `BEGIN:escala,quadros` → `ready`;
por quadro `F:atraso_ms` + bytes RGB565 → `ack`; `END` → `done`. A partição
`anim` (1,3 MB) guarda o cabeçalho no 1º setor, escrito por último.

Mudou uma medida? `python3 cad/gen_case.py` (precisa do `solidcraft-cli`) e
`python3 docs/tools/desenhos.py`.
