# Carcaça do PS2 Slim SCPH-90000 para impressão 3D

Réplica da carcaça original (230 × 152 × 28 mm com os pés), sem logos da Sony. Recebe a placa-mãe, a fonte, o leitor de disco e a ventoinha originais.

[English version](README.md)

![Console original à esquerda, modelo à direita](images/original_vs_model.png)

**Ainda não foi impressa nem montada de verdade.** O encaixe e a montagem só foram conferidos no computador. Imprima o teste primeiro.

**[Baixar](https://github.com/osirisnasbre/ps2-slim-90000-case/releases/latest)**: um ZIP pequeno para cada tamanho de mesa.

## 1. Segurança
- A fonte dentro do console tem tensão da tomada e pode guardar uma carga perigosa mesmo desligada. **Tire da tomada, espere pelo menos 10 minutos e, mesmo assim, não toque na placa da fonte nem no lado das soldas.**
- Nunca ligue o console com a carcaça aberta, nem em cima do gabarito de teste.
- Dois parafusos da carcaça passam pela placa da fonte. Use só o comprimento e a cabeça indicados, sem arruela, e ponha as tampinhas por cima.
- PETG, ASA e ABS comuns podem pegar fogo, e esta carcaça não tem certificação de segurança elétrica. Filamento V-0 (antichama) é mais seguro. Não deixe o console ligado sem ninguém por perto e mantenha todas as saídas de ar livres.

Se você não tem costume de abrir aparelhos que vão na tomada, peça ajuda a quem tem.

## 2. O seu console é o certo?
1. A etiqueta de baixo precisa dizer **SCPH-9000x**.
2. A placa precisa ser a **GH-072**. O código está impresso em laranja na borda esquerda dela, então é preciso abrir o console para ler (veja Segurança).

O 90000 também foi vendido com a placa **GH-070**, que não serve. A GH-071 não foi conferida.

## 3. Qual versão?
| Versão | Para quem |
|---|---|
| **Normal** (esta página) | Escolha esta se estiver em dúvida |
| [**Com slot de HD**](hdd_version/README.pt-BR.md) | Você sabe soldar e aceita que a ligação ainda não foi testada |

## 4. O que você precisa
- Uns 300 g de PETG ou ASA para a carcaça e o teste (estimativa) e poucos gramas de filamento escuro translúcido. **PLA não serve**: amolece com o calor da fonte.
- Parafusos, uma vareta de aço e uma mola de caneta: **[lista completa com imagens e tamanhos](PARTS.pt-BR.md)**.

## 5. Escolha os seus arquivos
O que vale é a área de impressão. Use **uma** pasta só.

| Sua mesa (mm) | Pasta em `3MF/` | Arquivos | A carcaça sai |
|---|---|---|---|
| 120 a 149 | `bed_120x120` | 26 | partes de baixo e de cima em 6 pedaços cada, tampa em 4 |
| 150 a 164 | `bed_150x150` | 18 | partes de baixo e de cima em 4 pedaços cada, tampa em 2 |
| 165 a 219 | `bed_165x165` | 10 | partes de baixo e de cima em 2 pedaços cada |
| 220 a 239 | `bed_220x220` | 8 | partes de baixo e de cima em 2 pedaços cada |
| 240 × 210 ou maior | `bed_240x210_or_larger` | 6 | inteira |
| Redonda, 200 / 220 a 289 / 290 ou mais | `150x150` / `165x165` / `240x210_or_larger` | | |

| Impressora | Pasta |
|---|---|
| Voron 0 | 120x120 |
| Sovol Zero | 150x150 |
| Bambu A1 mini, Prusa MINI, Kingroon KP3S, Ender-2 Pro, QIDI X-Smart 3 | 165x165 |
| Ender-3 V2 / V3 SE / V3 KE, K1, Kobra 2, Sovol SV06, Adventurer 5M / AD5X, Neptune 4 | 220x220 |
| Bambu A1 / P1 / P2S / X1 / H2, Prusa MK4 / CORE One / XL, K1 Max, K2, Kobra 3 / S1, Centauri Carbon, Artillery X4 Pro, QIDI Q1 Pro / Q2, Sovol SV08, Neptune 4 Max | 240x210_or_larger |

<sub>Áreas de impressão tiradas dos perfis de impressora do OrcaSlicer. Só os tamanhos foram comparados: nada foi impresso nessas máquinas.</sub>

Menos pedaços significa uma carcaça mais forte e com acabamento melhor.

## 6. Configuração do fatiador
Abra um arquivo de cada vez. Eles trazem **formas e posições, não configurações**. Se o fatiador disser que vai carregar só a geometria, aceite. Não gire as peças nem use a organização automática. Se a mesa não aparecer centralizada, selecione tudo e centralize em grupo.

| Configuração | Valor |
|---|---|
| Bico / camada | 0,4 mm / 0,2 mm |
| Paredes / topo e base | 4 / 5 camadas |
| Preenchimento | 25%, gyroid |
| Paredes finas | ligado (ou gerador de paredes Arachne) |
| Compensação de pé de elefante | 0,15 mm |
| Brim | 5 mm, menos onde a próxima tabela disser outra coisa |
| Skirt (saia) | desligado: o brim faz o papel dele, e em algumas mesas não cabe |
| Suportes, quando usar | normal (não árvore), a partir de 45°, distância em Z de 0,2 mm, 3 camadas de interface |
| ASA | impressora fechada, para não empenar |

**O nome do arquivo diz o que ele tem de especial:**

| Arquivo | Suportes | Observações |
|---|---|---|
| `test`, `test_coupon` (teste) | não | o gabarito grande não precisa de brim |
| `bottom…` (parte de baixo) | não | |
| `bottom…__SUPPORTS` | **só a partir da mesa** | opção "apenas na mesa": os furos laterais precisam ficar limpos |
| `upper…__SUPPORTS` (parte de cima) | em todo lugar | primeira camada devagar |
| `upper…__SUPPORTS_RAFT` | em todo lugar | **ligue o raft, sem brim**: este pedaço quase não encosta na mesa |
| `lid` (tampa do disco) | não | |
| `small_parts` (peças pequenas) | não | devagar (20 a 30 mm/s). Se puder, deixe o brim longe dos pinos finos das portas de Memory Card |
| `ir_window` (janela do controle remoto) | não | filamento escuro translúcido |

`images/plates_<tamanho>.png` mostra onde fica cada peça. Os nomes nos desenhos: *Bottom shell* = parte de baixo, *Upper shell* = parte de cima, *Disc lid* = tampa do disco, *Card door* = porta de Memory Card, *Eject button* = botão de abrir, *Power/reset* = botão de ligar, *Latch* = trava, *Latch bracket* = suporte da trava, *Window* = janela do controle remoto, *spare* = reserva, *left/right/middle/front/back* = esquerda/direita/meio/frente/trás. Números de 1 a 8 são as tampinhas; 0.6, 1.0 e 1.4 são os anéis.

Antes de imprimir, olhe a prévia das camadas: nada deve começar no ar.

## 7. Imprima o teste primeiro
Imprima só os arquivos com `test` no nome.

**Cupom de furos** (bloco pequeno com furos numerados)
- Teste um parafuso original da placa-mãe no **1.8** e um da carcaça no **2.5**. São os tamanhos usados na carcaça.
- Bom: entra girando com a chave na mão, segura firme e nada racha.
- Apertado: na montagem, abra os furos da carcaça com uma broca, girada com a mão, do tamanho que funcionou.
- Frouxo: a sua impressora está deixando os furos grandes. Confira o fluxo e imprima o cupom de novo.

**Teste da junta** (duas plaquinhas, só para mesas com menos de 240 mm): elas devem encaixar por cima com uma pressão leve. Se não encaixarem, aumente a compensação de pé de elefante.

**Gabarito** (se sair em pedaços, encaixe sem cola)
- Bom: a placa-mãe fica reta, os 7 furos dela ficam centralizados nos postes, a fonte assenta nos postes dela e o leitor nos quatro dele.
- Um pouco apertado: limpe o furo ou o pino com broca ou lixa.
- Fora do lugar por mais de 0,5 mm, mais ou menos: **pare**. Confira se a placa é a GH-072 e se uma peça de 100 mm sai da sua impressora com 100 mm. Se os dois estiverem certos, [abra uma issue](https://github.com/osirisnasbre/ps2-slim-90000-case/issues) com uma foto.

O gabarito não testa as entradas, os botões nem a tampa.

## 8. Imprima o resto
- **Parte de cima:** sai de cabeça para baixo. Mesa lisa deixa o painel esquerdo brilhante; mesa texturizada deixa fosco. O fundo do vão do disco fica apoiado em suportes e sai áspero: lixe (220, depois 400).
- **Peças pequenas:** as marcadas "spare" são cópias das que mais quebram. Os anéis (0,6, 1,0 e 1,4 mm) regulam a altura do disco.
- **Se a carcaça sair em pedaços:** encaixe tudo antes sem cola, de cabeça para baixo numa superfície plana. Cole com epóxi, primeiro frente com trás e depois os lados, e deixe secar com um peso leve. A emenda aparece como uma linha fina; lixe e pinte para esconder.

## 9. Montagem
Tire foto de cada cabo antes de soltar e separe os parafusos por lugar.

![Onde fica a eletrônica](images/electronics.png)

**Desmonte o original**
1. Tire o disco e os Memory Cards. Solte os 6 parafusos da carcaça (alguns ficam embaixo dos pés quadrados e do lacre) e abra os encaixes.
2. Solte o parafuso da fonte e tire a fonte, segurando pelas bordas, e o conector dela.
3. Desligue a placa do botão e a ventoinha. A ventoinha tem 3 parafusos pequenos.
4. Solte os dois cabos da frente do leitor, levante o leitor e solte o cabo do laser. Não toque na lente.
5. Solte os 7 parafusos da placa-mãe e levante pela borda de trás. **Deixe a chapa metálica nela.** Se separar as duas, você precisa de uma almofada térmica nova.

**Monte a nova**
1. Ponha um anel de 1,0 mm em cada um dos quatro postes do leitor, na parte de baixo.
2. Placa-mãe com a chapa, primeiro os conectores da frente. 7 parafusos, sem forçar: se um parafuso passar mais de 2,5 mm para baixo da placa, não use.
3. Leitor: segure inclinado, ligue o cabo do laser, assente as quatro borrachas e ligue os dois cabos da frente.
4. Ventoinha: 3 parafusos, depois o cabo.
5. Janela do controle remoto, depois a placa do botão e o cabo dela.
6. Fonte: primeiro o conector, depois encaixe, depois o parafuso.
7. Parte de cima, de cabeça para baixo sobre um pano:
   - portas de Memory Card: empurre os pinos nos encaixes, por dentro. Se não entrarem, abra um pouco o encaixe com uma lima;
   - botões, por dentro;
   - trava, com a mola já no suporte da trava e um pouco comprimida, e 2 parafusos M3 × 8. Aperte o botão de abrir: ele tem que voltar sozinho.
8. Prenda o botão de ligar com um pedaço de fita por fora. Vire a parte de cima e feche a carcaça sem prender nenhum cabo.
9. Parafusos da carcaça: comece os 6 sem apertar e só depois aperte.
10. Tampa: limpe os furos da dobradiça com uma broca de 2 mm. Alinhe a tampa, enfie a vareta pela direita e ponha um pingo de cola só na ponta direita.
11. Tampinhas quadradas, pelo número:

![Posição das tampinhas, vista por baixo](images/covers.png)

A 7 e a 8 não têm parafuso atrás: são só pés. As laranja são as usadas com o slot de HD e os pés dele; sem o slot, use as 8.

![Carcaça com a tampa aberta](images/lid_open.png)

## 10. Primeiro uso
1. **Sensor da tampa.** O parafuso M3 × 5 embaixo do canto direito da frente da tampa aperta o botãozinho que avisa ao console que a tampa fechou. Gire até ele fazer clique um pouco antes de a tampa fechar. **A posição desse botãozinho é a medida menos certa do projeto**: se o parafuso não encostar nele, o console vai agir como se a tampa estivesse aberta. Se acontecer, abra uma issue com uma foto.
2. **Altura do disco.** Com o console fora da tomada, ponha um disco e gire com a mão. Ele não pode encostar no vão nem na tampa fechada. Se encostar embaixo, use anéis mais grossos; em cima, mais finos. Os quatro precisam ser iguais.
3. Ligue. Na primeira hora, fique de olho em calor, cheiro ou plástico mole.
4. Para abrir a tampa, segure o botão de abrir e levante. Não há mola empurrando para cima.

## Diferenças para o original
- A tampa gira numa vareta, em vez de um braço com mola, e tem um gancho só (o segundo é apenas o recorte).
- As portas de Memory Card fecham pelo próprio peso e abrem um pouco mais.
- Os furos do lado esquerdo, junto da fonte, são só visuais.
- As letras são um pouco mais grossas, para o bico de 0,4 mm. RESET ainda pode sair fechado. O símbolo de abrir é cheio.
- O texto da etiqueta do laser não foi copiado.
- O fundo do vão do disco tem recortes para a ventoinha e o motor da lente.

## Precisão das medidas
| Parte | De onde veio | Erro esperado |
|---|---|---|
| Por fora | 4 fotos, na escala das medidas oficiais da Sony | 0,2 a 0,4 mm, até 1 mm em alguns pontos |
| Vão do disco | 1 foto pequena | cerca de 1 mm |
| Furos e contorno da GH-072 | 3 fotos, com pinos de chips e da USB como régua | 0,3 a 0,7 mm |
| Portas USB | medidas por dentro e por fora | as duas batem com diferença de 0,3 mm |
| Apoios do leitor | foto, com os furos da placa como régua | cerca de 0,5 mm |
| Ventoinha (NMB BM5913) | código do fabricante, comprimento conferido em foto | 0,5 mm no tamanho, 1 mm na altura |
| Fonte, vista de cima | duas fotos | até 0,8 mm |
| Alturas internas (leitor, fonte) | estimadas por fotos | 1 a 2 mm |
| Sensor da tampa | duas fotos que não batem | 2 a 4 mm |

## Pastas
| Pasta | O que tem |
|---|---|
| `3MF/` | mesas prontas para fatiar |
| `STL/` | peças soltas, já na posição de imprimir. `split/` tem as cortadas (`2x1` = 2 colunas × 1 fileira). Imprima 4 do anel que for usar |
| `STEP/` | para FreeCAD, Fusion 360, SolidWorks. As peças estão no lugar delas no console. `electronics_reference.step` tem a eletrônica simplificada |
| `hdd_version/` | a versão com slot de HD |
| `viewer.html` | modelo 3D interativo (em inglês): baixe e abra no navegador |
| `src/` | o código Python que gera tudo |

## Como modificar
O jeito mais simples é abrir os arquivos de `STEP/` no seu programa de CAD. Para mudar pelo código (Python 3.12 a 3.14; testado com 3.12 no Linux):

```bash
git clone https://github.com/osirisnasbre/ps2-slim-90000-case.git
cd ps2-slim-90000-case
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd src
python check.py            # encaixe entre peças e eletrônica
python check_assembly.py   # dá para montar?
python build.py            # gera STL, 3MF, STEP e desenhos das mesas
python check_split.py      # juntas das peças cortadas
python check_plates.py     # tudo cabe nas mesas?
python viewer.py           # gera o visualizador
python parts.py            # gera a lista de peças
python pack.py             # gera os ZIPs para download
```

- No Windows, ative com `.venv\Scripts\activate`. Os textos gravados usam a fonte Liberation Sans: sem ela, sai outra fonte.
- Rode um comando de cada vez; o primeiro é o mais demorado. O `build.py` apaga e recria `3MF/`, `STL/` e `STEP/`.
- As medidas ficam em `src/parameters.py` e as formas em `src/case.py`.
- `measure_*.py`, `overlay.py` e `render.py` serviram para medir por fotos, que não estão no repositório.

**Corrigir uma medida:** rode `python parameters.py` para ver cada nome com o valor em uso. Crie `src/measured.json` com os que você mediu, por exemplo `{"disc_center": [100.0, 9.6]}`, e rode os comandos de novo. A origem é o furo de parafuso mais à esquerda da frente da placa-mãe, e a altura 0 é o topo da placa. Os mais úteis: `psu_top_z`, `fan_z`, `damper_top_z`, `disc_center`. Para a altura do disco, basta trocar os anéis.

Imprimiu ou mediu o seu console? [Abra uma issue](https://github.com/osirisnasbre/ps2-slim-90000-case/issues) e conte o que encaixou e o que não encaixou.

## Créditos
Fotos externas (também na imagem de comparação): Evan-Amos, Wikimedia Commons, domínio público. Fotos internas e desmontagem: iFixit. Fotos da placa: [atherismods/PS2-Motherboard-Photos](https://github.com/atherismods/PS2-Motherboard-Photos). Medidas oficiais: manual Sony SCPH-90000CB.

## Licença
[MIT](LICENSE): use, modifique e distribua, mantendo o aviso de direitos autorais. Sem garantia.

Projeto de fã, sem ligação com a Sony. PlayStation e PS2 são marcas da Sony Interactive Entertainment.
