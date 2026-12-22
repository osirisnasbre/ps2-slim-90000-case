# Carcaça do PS2 Slim SCPH-90000 para impressão 3D

Réplica da carcaça original (230 × 152 × 28 mm com os pés), sem logotipos. Usa a placa, a fonte, o leitor e a ventoinha originais.

[English version](README.md)

![Console original à esquerda, modelo à direita](images/original_vs_model.png)

**[Baixar tudo em ZIP](https://github.com/osirisnasbre/ps2-slim-90000-case/releases/latest)**

Também há uma **[versão com slot de HD](hdd_version/README.pt-BR.md)**.

**Ainda não foi impressa nem montada de verdade.** Encaixe e montagem foram testados só no computador. Imprima o teste antes.

## O que tem aqui
| Pasta | Conteúdo |
|---|---|
| `3MF/` | mesas prontas para imprimir, uma pasta por tamanho de impressora |
| `STL/` | peças avulsas; `STL/split/` são as cortadas para mesas pequenas |
| `STEP/` | para editar no FreeCAD, Fusion 360, SolidWorks etc. |
| `hdd_version/` | a versão com slot de HD, com arquivos e guia próprios |
| `images/` | desenho de cada mesa e comparações |
| `src/` | código em Python (CadQuery) que gera tudo |
| `viewer.html` | modelo 3D interativo: baixe e abra no navegador, funciona sem internet |

## Precisão das medidas
| Parte | De onde veio | Erro esperado |
|---|---|---|
| Lado de fora | 4 fotos, com a medida oficial da Sony | 0,2 a 0,4 mm em geral, até 1 mm em alguns pontos |
| Compartimento do disco | 1 foto pequena | cerca de 1 mm |
| Furos e contorno da placa GH-072 | 3 fotos, com os pinos dos chips e do USB como régua (medida de norma) | 0,3 a 0,7 mm |
| Entradas USB | medidas por dentro e por fora, em fotos diferentes | bateram com 0,3 mm de diferença |
| Suportes do leitor | foto, com os furos da placa como régua | cerca de 0,5 mm |
| Ventoinha (NMB BM5913) | código do fabricante: 59 × 13 mm; comprimento conferido em foto | tamanho cerca de 0,5 mm; altura em que ela fica, 1 mm |
| Fonte, visto de cima | duas fotos | até 0,8 mm |
| Alturas por dentro (leitor, fonte) | estimadas em fotos | 1 a 2 mm |

**Confira a sua placa antes de imprimir.** Esta carcaça é para a placa **GH-072** (o código vem escrito em laranja, na borda esquerda). A série 90000 também saiu com a **GH-070**, que tem outro recorte e outros furos de parafuso, e nela esta base não serve. A GH-071 não foi conferida.

Para zerar o erro é preciso medir um console de verdade com paquímetro (veja o fim).

## Impressão: uma mesa por arquivo
Abra os arquivos em ordem. Cada peça já está no lugar, virada para o lado certo: **não gire nem use "organizar automaticamente"**.
Veja o tamanho da mesa da sua impressora e use **uma só pasta** de `3MF/`:

| Sua mesa (largura × fundo, mm) | Pasta | Arquivos | Como sai a carcaça |
|---|---|---|---|
| 120 × 120 até 149 | bed_120x120 | 26 | baixo e cima em 6 pedaços, tampa em 4 |
| 150 × 150 até 179 | bed_150x150 | 17 | baixo e cima em 4 pedaços, tampa em 2 |
| 180 × 180 até 219 (também 200 × 200) | bed_180x180 | 10 | baixo e cima em 2 pedaços |
| 220 × 220 até 249 (também 235 × 235) | bed_220x220 | 8 | baixo e cima em 2 pedaços |
| 250 × 210 até 255 | bed_250x210 | 6 | inteira |
| 256 × 256 até 299 | bed_256x256 | 6 | inteira |
| 300 × 300 até 349 | bed_300x300 | 6 | inteira |
| 350 × 350 até 399 | bed_350x350 | 6 | inteira |
| 400 × 400 ou mais | bed_400x400 | 6 | inteira |

- Se a sua não está na lista, use a maior pasta que caiba nos **dois** lados. Conta a área útil de impressão, não o tamanho da chapa. Altura necessária: 30 mm.
- Os nomes dos arquivos e desenhos estão em inglês: bottom = baixo, upper = cima, lid = tampa, left/right = esquerda/direita, middle = meio, front/back = frente/trás, small parts = peças pequenas, IR window = janela do controle, supports = suporte, raft = jangada.
- O desenho de cada mesa, com o nome das peças e se leva suporte, está em `images/plates_<tamanho>.png`. Siga o que está escrito ali.
- "With supports and a raft": esse pedaço quase não toca a mesa. Ligue a jangada só nele, senão ele solta.
- Peças pequenas e janela: aba (brim) de 5 mm. A janela é em filamento translúcido escuro.
- Quanto menos pedaços, mais firme e mais bonito. Se puder imprimir inteira, prefira.

**Para colar os pedaços:** encaixe a seco primeiro, com a peça de cabeça para baixo numa superfície plana. Cole com epóxi (PETG) ou com epóxi ou cola de ASA (ASA) e deixe secar com peso leve. Junte primeiro frente com trás, depois os lados. No fundo do compartimento do disco a chapa é fina (0,7 a 1,1 mm): ali o dente só alinha, quem segura é a cola. A cola fica à vista por fora como uma linha fina, que some com lixa e tinta.

Imprima só o teste primeiro (os arquivos com `test` no nome). Se ele vier em pedaços, encaixe-os antes de usar. Apoie nele a placa, a fonte e o leitor, e só continue se os furos baterem.
As peças marcadas "spare" (reserva) são cópias das que mais podem quebrar. Os anéis (0,5, 1,0 e 1,5 mm) acertam a altura do disco: comece com os de 1,0.

## Configuração do fatiador
| Ajuste | Valor |
|---|---|
| Material | ASA ou PETG. **PLA não**: a fonte fica dentro e esquenta |
| Bico / camada | 0,4 mm / 0,2 mm |
| Paredes | 4 |
| Topo e fundo | 5 camadas |
| Preenchimento | 25%, giroide |
| Detectar parede fina, ou gerador de paredes "Arachne" | ligado |
| Compensação de pé de elefante | 0,15 mm |
| Suporte | tipo normal (não árvore), em toda parte, a partir de 45° |
| Folga vertical do suporte | 0,2 mm, com 3 camadas de interface |
| Aba (brim) nas peças grandes | 5 mm |
| ASA | impressora fechada, para não empenar |

- A parte de cima é impressa de cabeça para baixo. O painel esquerdo encosta na mesa: mesa lisa deixa brilhante, texturizada deixa fosco.
- O fundo do compartimento do disco fica apoiado no suporte e sai áspero. Lixe (220, depois 400). Ele só aparece com a tampa aberta.
- A tampa sai com o lado de fora na mesa. Mesa texturizada imita o original.
- Antes de imprimir, olhe a prévia das camadas: nenhum trecho pode começar no ar.

## Além das peças impressas
**[Lista completa com imagens, tamanhos e modelos](PARTS.pt-BR.md)**. Resumo:
- 6 parafusos do gabinete: os originais (13 mm), se o furo de 2,5 mm servir (teste no cupom), ou M3 × 12.
- Os parafusos originais da placa e da fonte.
- 2 pinos de aço de 2 mm: um com 18 mm e outro com 24 mm (dobradiça).
- 3 parafusos M3 × 8: 2 no suporte do eject e 1 na tampa.
- 1 mola de caneta cortada com uns 6 mm (eject).

## Montagem
1. Base: anéis de 1 mm nos quatro postes do leitor. Depois placa, fonte, ventoinha e leitor.
2. Janela do infravermelho e placa do power no canto direito.
3. Parte de cima, virada para baixo, nesta ordem:
   - portas de Memory Card: empurre os pinos nos encaixes, de dentro para a frente;
   - botões, também por dentro;
   - trava com a mola já dentro do suporte: encaixe os dois juntos e aperte os 2 parafusos.
4. Feche, aperte os 6 parafusos por baixo e ponha as tampinhas quadradas. Se alguma ficar frouxa, use fita dupla-face.
5. Tampa: alinhe e passe os pinos pela direita, primeiro o de 18 mm e depois o de 24 mm. Um pingo de cola na ponta segura o último.
6. O parafuso M3 embaixo da tampa, no canto direito da frente, aperta a chave que avisa "tampa fechada". Regule a altura até ela acionar só com a tampa fechada.

## Diferente do original
- Dobradiça de pino, em vez de arco com mola.
- Portas de Memory Card fecham pelo peso, sem mola.
- Os furos do lado esquerdo, junto da fonte, são só aparência. No original não deu para confirmar quais são abertos.
- Portas de Memory Card dobram um pouco mais alto, para o cartão passar.
- Um gancho só na tampa. O segundo é só o recorte.
- Letras e símbolos um pouco mais grossos, para o bico de 0,4 mm. O símbolo do eject é cheio.
- O texto da etiqueta do laser não foi copiado: ficou só o espaço dela.
- Canto do fundo do compartimento do disco com recortes para a ventoinha e o motor da lente.

## Segurança
A fonte interna tem tensão da tomada e guarda carga depois de desligada. Tire da tomada e espere alguns minutos antes de mexer. Nunca ligue com o gabinete aberto. Antes do primeiro disco, gire um disco com a mão e veja se não raspa.

## Modificar
O jeito mais simples é abrir os arquivos de `STEP/` no seu programa de CAD. Para mudar pelo código (testado com Python 3.12):

```bash
git clone https://github.com/osirisnasbre/ps2-slim-90000-case.git
cd ps2-slim-90000-case
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd src
python check.py            # encaixe entre as peças e a eletrônica
python check_assembly.py   # dá para montar?
python build.py            # gera STL, 3MF, STEP e desenhos das mesas
python check_split.py      # emendas das peças divididas
python check_plates.py     # tudo cabe nas mesas?
python viewer.py           # gera o visualizador
```

No Windows, ative com `.venv\Scripts\activate`. Rode um comando de cada vez: a primeira execução é a mais demorada. As medidas ficam em `src/parameters.py` e o desenho das peças em `src/case.py`. O `build.py` apaga e recria `3MF/` e `STL/split/`.

Os `measure_*.py`, o `overlay.py` e o `render.py` são os scripts usados para medir e comparar com fotos. As fotos não estão no repositório; as fontes estão nos créditos.

Imprimiu ou mediu o seu console? Abra uma *issue* contando o que serviu e o que não serviu.

## Corrigir medidas
Meça com paquímetro, nesta ordem de importância:
1. Altura do disco apoiado, acima da placa-mãe.
2. Altura do topo da placa da fonte e do topo da ventoinha.
3. Altura das borrachas do leitor.
4. Posição do centro do disco em relação ao parafuso da placa mais à esquerda e à frente.
5. Espessura do cartão de memória e altura da entrada dele.

Crie `src/measured.json`, por exemplo `{"disc_center": [101.5, 9.8]}`, com nomes de `src/parameters.py`. Depois rode `check.py`, `check_assembly.py`, `build.py` e `viewer.py`, um de cada vez. Altura do disco: troque os anéis (0,5 / 1,0 / 1,5 mm).

## Créditos
Fotos externas (também na imagem de comparação): Evan-Amos, Wikimedia Commons, domínio público. Fotos internas: iFixit. Fotos das placas: github.com/atherismods/PS2-Motherboard-Photos. Medida externa oficial: manual Sony SCPH-90000CB.

## Licença
[MIT](LICENSE): pode usar, modificar e distribuir, mantendo o aviso de autoria. Sem garantia.

Projeto de fã, sem vínculo com a Sony. PlayStation e PS2 são marcas da Sony Interactive Entertainment.
