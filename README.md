# keychan

Chaveiro com tela colorida de 1,69" que mostra **suas fotos e GIFs**.

<img src="docs/img/referencia.jpg" alt="Referência visual" width="380">

Ele cria a **própria rede WiFi** (`keychan`). Você conecta o celular, abre
**`http://192.168.4.1`**, escolhe uma imagem ou GIF, e ela fica salva e animando
sozinha, mesmo depois de desligar e ligar. Não precisa de internet.

| Quero... | Vá para |
| -------- | ------- |
| Montar o meu (22 passos com desenhos) | [docs/MANUAL.md](docs/MANUAL.md) |
| Usar (mandar imagens, ligar/desligar, problemas) | [docs/USO.md](docs/USO.md) |
| Ver **medidas e desenhos técnicos do case** | [docs/CASE.md](docs/CASE.md) |
| Ver **ligações, pinagem e placa perfurada** | [docs/ELETRONICA.md](docs/ELETRONICA.md) |
| Mexer no código ou nos desenhos | [docs/FIRMWARE.md](docs/FIRMWARE.md) |

## Medidas principais

![Vistas do case, com cotas](docs/img/tec-01-vistas.svg)

| | |
| - | - |
| Caixa | **37,6 × 55,1 × 26,3 mm** (largura × altura × profundidade) |
| Com a alça | **61,5 mm** de altura total (a alça sobressai 6,4 mm, furo Ø3,4) |
| Janela da tela | 28,8 × 33,6 mm (R4) |
| Interior útil | 35,0 × 52,5 × 23,9 mm |
| Tela | Waveshare 1.69" IPS, ST7789V2, 240 × 280 px |
| Placa | ESP32-C3 Super Mini (22,5 × 18 mm) com WiFi próprio |
| Carregador | TP4056 USB-C (27,6 × 17 mm) |
| Bateria | LiPo 3,7 V 1800 mAh, 50,4 × 34,2 × 10,4 mm (**~15 h ligado**, estimativa) |
| Placa perfurada | 13 × 20 furos, 33,0 × 50,8 mm |
| Memória | 1 imagem ou animação: até 10 quadros 240×280 ou 40 em 120×140 |
| Impressão | 2 peças, Bambu Lab A1, PLA, 0,2 mm, sem suportes |

## Camadas (corte)

![Cortes A-A e B-B](docs/img/tec-02-cortes.svg)

## Circuito

![Diagrama do circuito](docs/img/wokwi.svg)

> **Atenção:** não use o USB-C de **cima** (ESP32) depois de soldar a bateria. O
> projeto não tem diodo de proteção. Carregue pelo USB-C de **baixo** e
> atualize o firmware pelo WiFi.

## Estrutura do projeto

```
keychan/
├── README.md
├── docs/
│   ├── MANUAL.md        montagem em 22 passos
│   ├── USO.md           uso, atualização e problemas
│   ├── CASE.md          medidas e desenhos técnicos do case
│   ├── ELETRONICA.md    pinagem, ligações e placa perfurada
│   ├── FIRMWARE.md      código, partições, como gerar tudo
│   ├── img/             desenhos (tec-*.svg técnicos, manual/, wokwi, trilhas, esquema)
│   └── tools/           scripts que geram os desenhos
├── firmware/            projeto PlatformIO (ESP32-C3)
│   ├── src/             código em módulos (config, display, anim, net, power)
│   ├── web/index.html   página que o chaveiro serve
│   ├── scripts/         prebuild.py (embute a página e lê o .env)
│   └── platformio.ini, partitions.csv, .env.example
└── cad/                 case 3D
    ├── imprimir/        .3mf da Bambu Lab A1 e os STLs
    ├── keychan_case.sc  modelo editável (SolidCraft)
    └── gen_case.py      todas as medidas + modelagem
```
