# Firmware, case 3D e desenhos: para quem vai mexer

## Gravar pela primeira vez (USB)

> Só com a **bateria desconectada**: o projeto não tem diodo de proteção, e o
> USB do ESP32 jogaria 5 V direto na bateria.

```bash
cd firmware
pio run -t upload        # grava pelo USB-C do ESP32
pio device monitor       # logs (USB Serial/JTAG)
```

Na primeira vez a tela começa no "olho". Depois disso, use a
[atualização pelo WiFi](USO.md#atualizar-o-firmware-pelo-wifi): `pio run` gera
`firmware/.pio/build/keychan/firmware.bin`.

Nome e senha da rede (opcional): copie `firmware/.env.example` para
`firmware/.env`. Esse arquivo fica fora do git; a senha precisa de 8+ caracteres.

```env
AP_SSID=keychan
AP_PASS=keychan123
```

Ambiente (`firmware/platformio.ini`): `espressif32@8.0.0`, placa
`esp32-c3-devkitm-1`, framework Arduino, bibliotecas *Adafruit ST7735 and
ST7789* e *WebSockets*. O `scripts/prebuild.py` lê o `.env` e embute
`web/index.html` compactado (gzip) em `src/web_page.h`, arquivo gerado a cada
build (fora do git).

## Ajustes

A pinagem e os ajustes ficam em `firmware/src/config.h`. Também dá para mudar
por `build_flags` no `platformio.ini`:

| Flag | Padrão | Para quê |
| ---- | ------ | -------- |
| `-DKEYCHAN_SPI_HZ=20000000` | 40 MHz | chuvisco ou cores erradas |
| `-DKEYCHAN_ROTATION=2` | 0 | tela de cabeça para baixo |
| `-DKEYCHAN_INVERT=0` | 1 | padrão da inversão de cores (a página troca e salva) |
| `-DKEYCHAN_LOG=0` | 1 | desliga os logs |

A tabela de pinos está em [ELETRONICA.md](ELETRONICA.md#pinagem-esp32-c3-super-mini).

## Código (`firmware/src/`)

| Arquivo | Faz |
| ------- | --- |
| `config.h` | pinagem e ajustes |
| `app.h/.cpp` | estado compartilhado (modo da tela, brilho...) e `logf()` |
| `main.cpp` | `setup()`/`loop()`: decide o que a tela mostra |
| `display.h/.cpp` | tela ST7789: olho, barras de progresso, mensagens |
| `anim.h/.cpp` | imagem/animação na flash (partição `anim`) e reprodução |
| `net.h/.cpp` | rede WiFi própria, página, envio por WebSocket, atualização (OTA) |
| `power.h/.cpp` | botão liga/desliga (sono profundo) e LED |
| `web_page.h` | **gerado** no build a partir de `firmware/web/index.html` (gzip) |

**Regra de ouro do código:** só o `loop()` desenha na tela; a tarefa de rede só
muda flags em `app::` (por exemplo, `app::setMode(Mode::Play)`).

### Como funciona

- **Envio da imagem:** a página decodifica, redimensiona e converte para RGB565
  no próprio celular. Depois manda por WebSocket (porta 81):
  1. `BEGIN:escala,quadros` → `ready`
  2. para cada quadro: `F:atraso_ms` + os bytes do quadro → `ack`
  3. `END` → `done`
- **Gravação na flash:** o ESP32 grava direto na partição `anim`, sem sistema de
  arquivos. O cabeçalho só é escrito no `END`: se o envio cair no meio, a tela
  volta ao olho.
- **Atualização:** `POST /update?size=N` (multipart) grava o firmware no outro
  slot (`app0`/`app1`) e reinicia.
- **HTTP:**

  | Rota | Para quê |
  | ---- | -------- |
  | `/` | página |
  | `/status` | JSON com o estado |
  | `/bri?v=10..255[&save=1]` | brilho |
  | `/inv?v=0\|1` | inverter cores |
  | `/eye` (POST) | voltar ao olho |
  | `/update` (POST) | atualizar o firmware |

- **Robustez:** a rede roda numa tarefa própria, então a página funciona mesmo
  se a tela falhar.

### Partições (`firmware/partitions.csv`, flash de 4 MB)

| Nome | Offset | Tamanho | Uso |
| ---- | ------ | ------- | --- |
| `nvs` | 0x9000 | 20 KB | configurações |
| `otadata` | 0xE000 | 8 KB | qual slot está ativo |
| `app0` | 0x10000 | 1,31 MB (0x150000) | firmware atual |
| `app1` | 0x160000 | 1,31 MB (0x150000) | espaço da atualização |
| `anim` | 0x2B0000 | 1,31 MB (0x150000) | imagem/animação |

Capacidade da `anim`: 240 × 280 × 2 bytes = 134.400 B por quadro (10 quadros =
1.344.000 B) ou 120 × 140 × 2 = 33.600 B (40 quadros = 1.344.000 B), de
1.376.256 B disponíveis.

## Case 3D e desenhos

Medidas e desenhos: [CASE.md](CASE.md).

| Arquivo | Faz |
| ------- | --- |
| `cad/imprimir/keychan_placa_A1.3mf` | Frente + Tampa prontas na mesa da Bambu Lab A1 |
| `cad/imprimir/keychan_frente.stl`, `keychan_tampa.stl` | as peças soltas |
| `cad/keychan_case.sc` | modelo editável do SolidCraft |
| `cad/gen_case.py` | **todas as medidas** e o script de modelagem |
| `cad/runner.sh` | roda o `solidcraft-cli` nos scripts de `cad/jobs/` |
| `cad/exportar.py` | separa o STL em peças e monta o `.3mf` da A1 |
| `docs/tools/desenhos.py` | desenhos técnicos `docs/img/tec-*.svg` (lê as medidas do `gen_case.py`) |
| `docs/tools/gerar_manual.py` | as 22 imagens do manual (`docs/img/manual/`) |
| `docs/tools/gerar_trilhas.py` | `docs/img/trilhas.svg` (mapa furo a furo) |
| `docs/tools/gerar_wokwi.py` | `docs/img/wokwi.svg` (diagrama do circuito) |

### Gerar o case e os desenhos

Para mudar uma medida (por exemplo, se a sua tela for mais fina), edite o topo
de `cad/gen_case.py` e rode:

```bash
# Terminal 1 (deixe aberto)
bash cad/runner.sh
# Terminal 2
cd cad
python3 gen_case.py case          # gera jobs/case.json -> out/case.sc e out/case.stl
python3 exportar.py out/case.stl  # atualiza cad/imprimir/
cd ..
python3 docs/tools/desenhos.py    # atualiza os desenhos técnicos com as medidas novas
```

As medidas ficam no topo de `gen_case.py`:

| Medida | O que é |
| ------ | ------- |
| `BAT` | bateria |
| `DISP` | tela; a espessura é do vidro até a ponta dos espaçadores |
| `ESP` | ESP32 |
| `TP` | TP4056 |
| `BTN` | botão |
| `PERF` | placa perfurada |
| `FIT` | folga da tampa |

O `DISP` é o que mais pesa na espessura do chaveiro.

O `desenhos.py` confere, ao rodar, se o texto do `gen_case.py` ainda tem as
medidas que ele espera; se alguém mudar um valor dentro dos comandos de
modelagem, ele avisa em vez de gerar um desenho errado.

Os demais desenhos:

```bash
python3 docs/tools/gerar_manual.py
python3 docs/tools/gerar_trilhas.py
python3 docs/tools/gerar_wokwi.py docs/img/wokwi.svg
```

O `docs/img/esquema.svg` é um desenho fixo.
