# Como usar o keychan

## Ligar, desligar e carregar

| Quero... | Faço |
| -------- | ---- |
| Desligar | Segure o **botão da lateral esquerda** por **1,5 s** ("Desligando...") |
| Ligar | Aperte o botão uma vez (volta mostrando a última imagem) |
| Carregar | USB-C de **baixo**. LED vermelho do carregador = carregando |
| Atualizar o firmware | Pela página, no WiFi (veja abaixo). **Nunca** pelo USB-C de cima |

Autonomia estimada: **~15 h ligado** (WiFi e tela acesos). Desligado, o LED
vermelho de power do ESP32 gasta ~1–2 mA e esvazia a bateria em algumas semanas.
Para durar meses desligado, retire esse LED com o ferro de solda.

## Mandar uma imagem ou GIF

1. Conecte o celular na rede **`keychan`** (senha **`keychan123`**). Fique a
   menos de ~1 m: o alcance é curto de propósito.
2. Abra **`http://192.168.4.1`**.
3. Toque em **Escolher imagem ou GIF**. Também dá para colar um link,
   arrastar ou usar Ctrl+V.
4. Ajuste na prévia e toque em **Enviar para o chaveiro**.

Opções da página:

- **Formatos:** qualquer imagem que o navegador abra (JPG, PNG, WebP, GIF,
  HEIC no iPhone, AVIF, BMP, SVG). O GIF animado é decodificado pela própria página.
- **Ajuste:**
  - *Preencher* corta as bordas.
  - *Caber* deixa barras pretas.
  - *Desfocado* usa um fundo borrado da própria imagem.
  - **Girar 90°** serve para fotos deitadas.
- **Animação:**
  - *Auto* usa 240×280 se couber; senão usa 120×140, ampliado 2×.
  - GIFs longos são reduzidos mantendo o tempo total.
  - Dá para mudar a **velocidade**.
- **Suavizar degradês:** evita "faixas" em céu e degradês.
- **Brilho** e **Inverter cores** ficam salvos.
- **Voltar ao olho** apaga a imagem salva.

Memória: **1 imagem ou animação**, com até **10 quadros em 240×280** ou **40 em
120×140** (cada opção ocupa 1.344.000 bytes dos 1.376.256 da partição).

> O **link** só funciona se o celular tiver internet (dados móveis) e o site
> permitir. Senão, salve a imagem e use **Escolher**.

## Atualizar o firmware pelo WiFi

1. No computador: `cd firmware && pio run`. O arquivo fica em
   `firmware/.pio/build/keychan/firmware.bin`.
2. Conecte o celular (ou um notebook) na rede `keychan` e abra `http://192.168.4.1`.
3. No cartão **Atualizar firmware pelo WiFi**, toque em **Escolher
   firmware.bin** e confirme.
4. Espere a barra chegar ao fim. O chaveiro mostra "Atualizando..." e
   reinicia sozinho, mantendo a imagem salva.

Se a conexão cair no meio, nada se perde: ele continua no firmware antigo. É só
tentar de novo, mais perto.

## Problemas comuns

| Sintoma | O que fazer |
| ------- | ----------- |
| Tela toda preta | Ligue o fio **BL** direto no 3V3. Se o fundo acender, o problema é SPI/pinagem: confira VCC no **3V3** e a ordem dos fios ([ELETRONICA.md](ELETRONICA.md#pinagem-esp32-c3-super-mini)). |
| Imagem em **negativo** | Na página, marque/desmarque **Inverter cores** (fica salvo). |
| Chuvisco ou cores estranhas | Grave com SPI mais lento: `-DKEYCHAN_SPI_HZ=20000000` (veja [FIRMWARE.md](FIRMWARE.md#ajustes)). |
| A rede `keychan` não aparece | LED azul da placa piscando rápido = falha ao criar a rede: desligue e ligue. Aproxime o celular. |
| Não liga pelo botão | Bateria vazia: carregue pelo USB-C de baixo. Confira OUT+ → 5V e OUT− → GND. |
| Desliga sozinho | A lingueta está apertando o botão o tempo todo: lixe o pino da lingueta ou calce menos o botão. |
| O botão não clica | Calce o botão com um pedaço de fita, ou aumente o pino da lingueta (`cad/gen_case.py`, [CASE.md](CASE.md)). |
| Tampa dura ou solta | Mude `FIT` (0,2 mm) em `cad/gen_case.py` e reimprima só a tampa. |
| A atualização falha | Fique a menos de 1 m e use o `firmware.bin` gerado por `pio run` (o arquivo começa com o byte `E9`). |
| Bateria esquentando ou estufada | **Desconecte já.** Confira se o USB-C de cima não foi usado com a bateria ligada. |

LED azul da placa ESP32: aceso fixo = rede no ar; piscando rápido = falha na rede.
