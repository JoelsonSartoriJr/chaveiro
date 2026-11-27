# Manual de montagem do keychan

São **22 passos** em 6 partes, um desenho por passo. Siga na ordem. As medidas
do case estão em [CASE.md](CASE.md) e as ligações em [ELETRONICA.md](ELETRONICA.md).

| Parte | Passos | Tempo |
| ----- | ------ | ----- |
| Imprimir | 1–2 | ~1h30 (impressora) |
| Preparar | 3–4 | 15 min |
| Gravar o firmware | 5 | 5 min |
| Soldar e testar | 6–14 | ~1h |
| Montar | 15–19 | 10 min |
| Usar | 20–22 | |

> **Regra de ouro:** o chaveiro **não tem diodo de proteção**. O USB-C do ESP32
> (o de **cima**) só pode ser usado **antes de soldar a bateria** (passo 5).
> Depois disso, o firmware é atualizado **pelo WiFi** (passo 22) e o
> carregamento é sempre pelo USB-C de **baixo**.

## Todas as peças

| Qtd | Peça | Medida |
| --- | ---- | ------ |
| 1 | ESP32-C3 Super Mini | 22,5 × 18 mm |
| 1 | Tela Waveshare 1.69" LCD Module (ST7789V2, 240×280) | PCB 31,5 × 39,0; **6,0 mm** de espessura até a ponta dos espaçadores; cabo de 8 fios |
| 1 | Bateria LiPo JYH LIP103450-1800 (3,7 V, 1800 mAh) | 50 × 34 × 10 mm (máx. 50,4 × 34,2 × 10,4) |
| 1 | Carregador TP4056 **USB-C** com proteção | 27,6 × 17 mm; pinos B+ B− OUT+ OUT− |
| 1 | Botão tátil (de controle de carro) | 6 × 3 × 5 mm, 2 terminais |
| 1 | Placa perfurada, passo 2,54 mm | cortada em 13 × 20 furos (33,0 × 50,8 mm) |
| 16 | Pinos de barra macho (só o metal) | para soldar o ESP32 rente |
| — | Fio fino 26–30 AWG, fita dupla face fina, fita isolante, cola | |
| 1 | Argola de chaveiro | cabe no furo Ø3,4 da alça |
| 2 | Peças impressas: **Frente** e **Tampa** | `cad/imprimir/` |

**Ferramentas:** ferro de solda, alicate, estilete, multímetro, paquímetro (para
conferir as peças), computador com [PlatformIO](https://platformio.org/), celular.

> Antes de imprimir, confira com o paquímetro a bateria, a espessura da tela e
> as demais peças na tabela de [CASE.md](CASE.md#conferência-das-peças-meça-as-suas).

---

## Parte 1: Imprimir

### Passo 1: Imprimir as 2 peças

![Passo 1](img/manual/passo-01.svg)

1. Abra `cad/imprimir/keychan_placa_A1.3mf` no **Bambu Studio**. Se perguntar
   "carregar como um objeto só?", responda **Não**.
2. Impressora **Bambu Lab A1**, filamento **PLA**.
3. Camada **0,2 mm**, **3 paredes**, **15 %** de preenchimento, **sem suportes**.
4. Fatie e imprima. A Frente sai **com a janela virada para a mesa** (já está
   assim no arquivo) e a Tampa sai deitada.

### Passo 2: Limpar as rebarbas

![Passo 2](img/manual/passo-02.svg)

1. Tire fiapos da janela (28,8 × 33,6) e dos dois rasgos USB-C (9,4 × 3,6), em
   cima e embaixo.
2. Na **lingueta do botão** (o recorte em U de 0,6 mm na parede), passe o
   estilete nas frestas até ela balançar solta.

---

## Parte 2: Preparar

### Passo 3: Cortar a placa perfurada

![Passo 3](img/manual/passo-03.svg)

1. Conte **13 furos** de largura e **20 furos** de altura (33,0 × 50,8 mm).
2. Corte no meio da fileira seguinte e lixe as bordas.
3. Corte fora o **canto de cima à direita, 2 × 2 furos** (5,08 × 5,08 mm): por
   ali passam os fios da bateria.
4. Teste: a placa tem que entrar na Frente com ~1 mm de folga por lado (a
   cavidade tem 35,0 × 52,5 mm).

### Passo 4: Preparar os fios

![Passo 4](img/manual/passo-04.svg)

1. **Tela:** corte o cabo a ~6 cm da tela e desencape 2 mm de cada um dos 8 fios.
2. **Bateria:** corte o conector branco. Ela tem 3 fios:
   - vermelho = **+**
   - preto = **−**
   - amarelo = sensor de temperatura, **não usa**: isole a ponta com fita.

---

## Parte 3: Gravar o firmware

### Passo 5: Gravar o firmware (1ª vez)

![Passo 5](img/manual/passo-05.svg)

1. Ligue o ESP32 **sozinho** (sem nada soldado) no computador pelo USB-C.
2. No terminal: `cd firmware` e depois `pio run -t upload`.
3. Pronto quando aparecer `SUCCESS`. Detalhes em [FIRMWARE.md](FIRMWARE.md).

> Esta é a **única vez** que o USB-C do ESP32 é usado. Daqui para frente, as
> atualizações são pelo WiFi.

---

## Parte 4: Soldar e testar

O desenho da placa mostra o **lado dos componentes** (o que fica virado para a
tela), igual a olhar o chaveiro de frente. Os furos têm nome de batalha naval:
colunas **A–M** e linhas **1–20**, contando a partir do canto de cima à esquerda.

Posição das peças e medidas da placa:

![Placa perfurada](img/tec-04-placa.svg)

Quem liga em quem (um fio por ligação) e o mapa furo a furo:

![Diagrama estilo Wokwi](img/wokwi.svg)

![Trilhas da placa](img/trilhas.svg)

### Passo 6: Soldar o ESP32 na placa

![Passo 6](img/manual/passo-06.svg)

1. ESP32 com os **componentes para cima** e o **USB-C rente à borda de cima**.
   As fileiras de pinos dele caem nas **colunas D e J**, linhas **2 a 9**
   (G5 no furo D2, 5V no furo J2).
2. Tire o plástico preto dos pinos de barra. Passe cada pino pelo furo do ESP32
   e da placa, deixando o ESP32 **encostado** na placa.
3. Solde dos dois lados e corte as pontas que sobram atrás.
4. Só precisa soldar os pinos usados: **5V, GND, 3V3, G0, G1, G3, G4, G5, G6, G7**.

### Passo 7: Colar o TP4056

![Passo 7](img/manual/passo-07.svg)

1. TP4056 com os **componentes para cima** e o **USB-C rente à borda de baixo**,
   centralizado.
2. Cole com fita dupla face fina. Os pinos **OUT+ B+ B− OUT−** ficam virados
   para o meio da placa.

### Passo 8: Colar o botão

![Passo 8](img/manual/passo-08.svg)

1. Botão deitado na **borda esquerda**, ao lado do ESP32, com um terminal no
   furo **B6** e o outro no furo **B9** (dobre as perninhas ou solde um pedacinho
   de fio em cada terminal e passe pelo furo).
2. A **haste passa um pouco da borda** da placa (~0,25 mm): é ela que a lingueta aperta.
3. Uma gota de cola segura.

### Passo 9: Pernas do TP4056

![Passo 9](img/manual/passo-09.svg)

Os pinos do TP4056 não caem na grade da placa. Por isso, solde um pedacinho de
fio (~1 cm) em cada pino e passe pelo furo indicado:

| | Pino do TP4056 | Furo |
| - | -------------- | ---- |
| **P1** (vermelho) | **OUT+** | **C10** (à esquerda do TP4056) |
| **P2** (preto) | **OUT−** | **L11** (à direita do TP4056) |

Os pinos **B+ e B−** ficam livres por enquanto: a bateria entra direto neles no passo 13.

### Passo 10: Fazer as trilhas (no verso)

![Passo 10](img/manual/passo-10.svg)

Vire a placa. No verso as letras ficam **espelhadas** (A à direita, M à esquerda).
Faça estas três trilhas; as pontes da tela (T4–T10) ficam para o passo 11.

| Trilha | Liga | Caminho (furo a furo) |
| ------ | ---- | --------------------- |
| **T1** | botão → **G5** | B6 – A6 – A5 – A4 – A3 – A2 – A1 – B1 – C1 – D1 – D2 |
| **T2** | OUT+ → **5V** | C10 – D10 – E10 – F10 – G10 – H10 – H9 – H8 – H7 – H6 – H5 – H4 – H3 – H2 – I2 – J2 |
| **T3** | **GND** (botão, OUT−, tela, ESP32) | B9 – A9 – A10 – A11 – A12 – B12 – C12 – … – L12 – M12 |
| | | L11 – L12 |
| | | M12 – M11 – … – M4 – M3 – L3 – K3 – J3 |

O 5V (T2) passa **por baixo do ESP32**, na coluna H. A **linha 11 fica vazia**
de propósito: é a faixa de segurança entre o 5V (linha 10) e o GND (linha 12).

Como fazer uma trilha:

1. Deite um **fio desencapado** sobre os furos do caminho e solde em cada furo.
   Em trechos curtos, uma **ponte de solda** entre furos vizinhos também serve.
2. Entre trilhas diferentes sempre sobra pelo menos um furo vazio. **Não deixe
   a solda escorrer** para ele, nem para os pinos do ESP32 (colunas D e J).

### Passo 11: Ligar a tela (fios + pontes)

![Passo 11](img/manual/passo-11.svg)

1. Passe cada fio da tela **pelo furo indicado** (pelo lado dos componentes) e
   solde no verso.
2. No verso, faça a **ponte curta** do furo até o pino do ESP32 ao lado.

| Tela | Cor | Furo do fio | Ponte (verso) | Pino |
| ---- | --- | ----------- | ------------- | ---- |
| VCC | roxo | **K4** | T4: K4 – J4 | **3V3** (nunca 5V!) |
| GND | branco | **M5** | (já está na T3) | GND |
| DIN | verde | **C3** | T9: C3 – D3 | G6 |
| CLK | laranja | **K5** | T5: K5 – J5 | G4 |
| CS | amarelo | **C4** | T10: C4 – D4 | G7 |
| DC | azul | **K8** | T7: K8 – J8 | G1 |
| RST | vermelho | **K9** | T8: K9 – J9 | G0 |
| BL | cinza | **K6** | T6: K6 – J6 | G3 |

**Teste com o multímetro (modo bip), antes de seguir:**

| Tem que bipar | **NÃO** pode bipar |
| ------------- | ------------------ |
| C10 ↔ J2 (5V) | **J2 (5V) ↔ J3 (GND)** |
| B6 ↔ D2 (botão–G5) | **J4 (3V3) ↔ J3 (GND)** |
| B9 ↔ J3, L11 ↔ J3, M5 ↔ J3 (GND) | **J2 (5V) ↔ J4 (3V3)** |
| cada furo da tela ↔ seu pino (K4↔J4, C3↔D3…) | furos vizinhos de trilhas diferentes |

### Passo 12: Testar (ainda sem bateria)

![Passo 12](img/manual/passo-12.svg)

Ligue o USB-C do ESP32 no computador (a bateria **ainda não** está soldada) e confira:

- [ ] a tela mostra o **olho**
- [ ] o celular vê a rede **`keychan`** (senha `keychan123`)
- [ ] em `http://192.168.4.1` uma imagem enviada aparece na tela
- [ ] segurando o botão 1,5 s a tela apaga ("Desligando...")
- [ ] apertando de novo, liga

Se algo falhar, veja [Problemas comuns](USO.md#problemas-comuns) **antes** de
soldar a bateria. Depois do teste, **tire o cabo USB**.

### Passo 13: Soldar a bateria

![Passo 13](img/manual/passo-13.svg)

1. Confira com o multímetro qual fio é o **+**.
2. Passe os fios pelo **canto cortado** da placa e desça pela borda direita.
3. Solde **vermelho em B+** e **preto em B−**.
4. A tela liga sozinha.

> **A partir daqui, nunca mais ligue o USB-C de cima (ESP32).** Para carregar,
> use o de baixo. Para atualizar, use o WiFi (passo 22).

### Passo 14: Isolar o verso

![Passo 14](img/manual/passo-14.svg)

Cubra todas as pontas de solda do verso da placa com fita isolante ou kapton: a
bateria vai encostar ali. O case deixa 1,2 mm de folga atrás da placa para isso.

---

## Parte 5: Montar

Nos passos 15–17 você olha a Frente **por trás** (aberta), então esquerda e
direita aparecem trocadas em relação a olhar o chaveiro de frente
(veja a [folha 3](CASE.md#folha-3-peças-impressas)).

### Passo 15: Encaixar a tela

![Passo 15](img/manual/passo-15.svg)

Coloque a tela na moldura da Frente (32,1 × 39,6 mm por dentro), **vidro virado
para a janela**. Encaixe justo.

### Passo 16: Encaixar a placa

![Passo 16](img/manual/passo-16.svg)

1. Placa com os **componentes virados para a tela**.
2. Empurre até apoiar nas **3 colunas** dos cantos.
3. Confira: USB-C do ESP32 no rasgo de **cima**, USB-C do TP4056 no rasgo de
   **baixo**, botão logo atrás da **lingueta**.
4. Aperte a lingueta: tem que sentir o **clique** do botão.

### Passo 17: Colocar a bateria

![Passo 17](img/manual/passo-17.svg)

Deite a bateria sobre o verso da placa, **com os fios para cima**, saindo pelo
canto sem coluna. Nenhum fio pode ficar por cima da bateria.

### Passo 18: Fechar a tampa

![Passo 18](img/manual/passo-18.svg)

Coloque a Tampa com as **abas para dentro** e aperte até ouvir o **clique** em
cima e embaixo (o friso de 0,55 mm entra na ranhura da parede).

**Para abrir:** unha ou moeda no **entalhe da lateral direita** (olhando de frente).

### Passo 19: Colocar a argola

![Passo 19](img/manual/passo-19.svg)

Passe a argola pelo furo da alça (Ø3,4 mm). Pronto!

---

## Parte 6: Usar

### Passo 20: Ligar, desligar e carregar

![Passo 20](img/manual/passo-20.svg)

- **Desligar:** segure o botão (lateral esquerda) por **1,5 s**.
- **Ligar:** aperte uma vez.
- **Carregar:** USB-C de **baixo**. O LED vermelho do carregador acende
  enquanto carrega.

### Passo 21: Mandar uma imagem

![Passo 21](img/manual/passo-21.svg)

1. No celular, conecte no WiFi **`keychan`** (senha `keychan123`).
2. Abra **`http://192.168.4.1`**.
3. **Escolher imagem ou GIF** → ajuste na prévia → **Enviar para o chaveiro**.

Mais opções em [USO.md](USO.md).

### Passo 22: Atualizar pelo WiFi

![Passo 22](img/manual/passo-22.svg)

1. No computador: `cd firmware` e `pio run`. Gera
   `firmware/.pio/build/keychan/firmware.bin`.
2. Mande esse arquivo para o celular, ou use um notebook conectado na rede `keychan`.
3. Na página do chaveiro: **Atualizar firmware → Escolher firmware.bin**.
4. Ele grava, reinicia sozinho e mantém a imagem salva.
