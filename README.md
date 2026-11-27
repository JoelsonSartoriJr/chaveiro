# keychan

Chaveiro com tela de 1,69" que mostra uma foto ou GIF. Cria a própria rede WiFi
(`keychan` / `keychan123`); a imagem é enviada pela página `http://192.168.4.1`
e fica salva na flash.

<img src="docs/img/referencia.jpg" alt="Referência" width="320">

| | |
| - | - |
| Case | 40 × 56 × 26,3 mm (62,2 com a alça), formato "seixo" com frente e costas abauladas; 2 peças em PLA, sem suportes |
| Tela | 240 × 280 px, ST7789V2, SPI 40 MHz |
| Memória | 1 imagem, ou animação de até 10 quadros 240×280 / 40 quadros 120×140 |
| Autonomia | ~13–15 h ligado (estimativa; D1 corta um pouco do fim da carga) |

Dois USB-C: **J1** (em cima, ESP32) grava o firmware; **J2** (embaixo, TP4056)
carrega a bateria. O diodo D1 isola os dois, então J1 pode ser usado com a
bateria ligada, mas não carrega.

## Eletrônica

### Lista de materiais

| Ref | Qtd | Peça | Observação |
| --- | --- | ---- | ---------- |
| U1 | 1 | ESP32-C3 Super Mini | 22,5 × 18 mm; J1 = USB-C de gravação |
| U2 | 1 | TP4056 USB-C com proteção | 27,6 × 17 mm; J2 = USB-C de carga |
| U3 | 1 | Waveshare 1,69" LCD (ST7789V2) | PCB 31,5 × 39,0, 6,0 mm até a ponta dos espaçadores |
| BT1 | 1 | LiPo JYH LIP103450, 3,7 V 1800 mAh | máx. 50,4 × 34,2 × 10,4 mm |
| D1 | 1 | Diodo Schottky 1N5819 (ou 1N5817), 1 A, DO-41 | queda ~0,2 V no modo diodo; ~0,6 V = diodo comum, não use |
| PCB1 | 1 | Placa perfurada 2,54 mm | 13 × 20 furos (33,0 × 50,8), canto L1–M2 cortado |
| — | 16 | Pinos de barra (só o metal) | U1 rente à placa |
| — | — | Fio 26–30 AWG, fita dupla face, fita kapton, argola | |

### Esquema

![Esquema elétrico](docs/img/esquema.svg)
![Diagrama estilo Wokwi](docs/img/wokwi.svg)

### Ligações (netlist)

| Rede | U1 | Outros pinos | Furos na PCB1 | Fio de U3 |
| ---- | -- | ------------ | ------------- | --------- |
| VBAT | — | BT1+ → U2 B+, BT1− → U2 B− | direto no U2 | — |
| VOUT | — | U2 OUT+ → D1 anodo | perna do D1 | — |
| +5V | 5V | D1 catodo (faixa) | C10 → T1 → J2 | — |
| GND | GND | U2 OUT−, U3 GND | T2 (L11, M5 → J3) | branco |
| +3V3 | 3V3 | U3 VCC | K4–J4 | roxo |
| SCLK | GPIO4 | U3 CLK | K5–J5 | laranja |
| MOSI | GPIO6 | U3 DIN | C3–D3 | verde |
| CS | GPIO7 | U3 CS | C4–D4 | amarelo |
| DC | GPIO1 | U3 DC | K8–J8 | azul |
| RST | GPIO0 | U3 RST | K9–J9 | vermelho |
| BL | GPIO3 | U3 BL (PWM) | K6–J6 | cinza |
| LED | GPIO8 | LED azul de U1 | — | — |

Fio amarelo (NTC) da BT1: isolado, sem uso.

### Placa perfurada

Furos: colunas **A–M** (esquerda → direita), linhas **1–20** (cima → baixo),
vistos pelo lado dos componentes (virado para a tela).

![Placa perfurada](docs/img/tec-02-placa.svg)
![Trilhas](docs/img/trilhas.svg)

| Trilha (verso) | Rede | Caminho |
| -------------- | ---- | ------- |
| T1 | +5V | C10 – D10 … H10 – H9 … H2 – I2 – J2 |
| T2 | GND | L11 – L12 – M12 – M11 … M3 – L3 – K3 – J3 |
| T3–T9 | sinais de U3 | pontes curtas da tabela de ligações |

A linha 11 fica vazia de propósito: isola +5V (linha 10) de GND (linha 12).

**Teste com multímetro antes de energizar:** D1 no modo diodo, OUT+ → C10 ≈ 0,2 V
(ao contrário, aberto); C10↔J2, L11/M5↔J3 e
cada fio de U3↔seu pino têm que bipar; J2↔J3, J4↔J3 e J2↔J4 **não** podem.

## Montagem

1. **Imprimir** `cad/imprimir/keychan_placa_A1.3mf` (Bambu Lab A1, PLA, 0,2 mm,
   3 paredes, 15 %, sem suportes).
2. **Gravar** U1 sozinho pelo J1: `cd firmware && pio run -t upload`.
3. **Soldar** na PCB1: U1 (colunas D/J, linhas 2–9, USB-C na borda de cima),
   U2 colado com o USB-C na borda de baixo (OUT+ → D1 → C10 com a faixa no C10,
   OUT− → L11 com perna de fio; D1 deitado).
   Faça T1–T2 no verso e ligue os fios de U3 com as pontes T3–T9.
4. **Testar** sem bateria, pelo J1: olho na tela, rede `keychan`, imagem enviada.
   Tire o cabo.
5. **Bateria:** fios pelo canto cortado, vermelho em B+, preto em B−. Isole o
   verso com kapton.
6. **Fechar:** U3 na moldura (vidro para a janela), PCB1 com os componentes para
   a tela até as 3 colunas, BT1 por cima; encaixe a tampa-concha (línguas para dentro) até o clique.
   Para abrir: unha no entalhe da lateral direita.

![Vistas do case](docs/img/tec-01-vistas.svg)

## Uso

| | |
| - | - |
| Enviar imagem | Rede `keychan` → `http://192.168.4.1` → Escolher → Enviar (JPG, PNG, GIF animado…) |
| Ligar / desligar | Fica ligado enquanto houver carga; para desligar de vez, desconecte a bateria |
| Carregar | J2 (embaixo); LED vermelho = carregando |
| Atualizar firmware | `pio run -t upload` pelo J1, ou `pio run` e envie `firmware/.pio/build/keychan/firmware.bin` pela página |
| Brilho, inverter cores, voltar ao olho | Na página (ficam salvos) |

| Problema | Solução |
| -------- | ------- |
| Tela preta | Ligue BL direto no 3V3; se acender, confira SPI e VCC no +3V3 |
| Imagem em negativo | *Inverter cores* na página |
| Chuvisco | `-DKEYCHAN_SPI_HZ=20000000` em `build_flags` |
| Rede não aparece | LED azul piscando = falha no WiFi: desligue e ligue |
| Reinicia com a bateria fraca | Queda do D1 no fim da carga: carregue |
| Tampa dura ou solta | Mude a folga `TG` (3º valor) em `cad/gen_case.py` |

O chaveiro funciona até a bateria acabar (~13–15 h); a proteção do TP4056 corta
antes de descarregar demais. Depois é só carregar pelo J2.

## Código

```
firmware/  src/main.cpp   tudo (tela, animação na flash, WiFi/WebSocket/OTA)
           src/config.h   pinagem e ajustes (SPI, rotação, inversão, potência do WiFi)
           web/index.html página, embutida em gzip no build (scripts/prebuild.py)
           .env           AP_SSID / AP_PASS opcionais (copie de .env.example)
cad/       gen_case.py    medidas + modelo; gera keychan_case.sc e imprimir/
docs/      tools/         geram docs/img (desenhos.py, esquema.py, gerar_trilhas.py, gerar_wokwi.py)
```

Envio de imagem por WebSocket (porta 81): `BEGIN:escala,quadros` → `ready`;
por quadro `F:atraso_ms` + bytes RGB565 → `ack`; `END` → `done`. A partição
`anim` (1,3 MB) guarda o cabeçalho no 1º setor, escrito por último.

Mudou uma medida? `python3 cad/gen_case.py` (precisa do `solidcraft-cli`) e
`python3 docs/tools/desenhos.py`.
