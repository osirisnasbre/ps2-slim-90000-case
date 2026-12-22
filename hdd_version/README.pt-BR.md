# Versão com slot de HD

[English](README.md) · [Voltar ao projeto principal](../README.pt-BR.md)

A mesma case, com um slot para disco de 2,5" parafusado direto embaixo do lado esquerdo (o dos Memory Cards). Funciona com o console em pé ou deitado. Deitado, dois suportes removíveis de 18 mm nivelam o lado direito.

![Versão com slot de HD](images/hdd_version.png)

**Ainda não foi impressa nem montada de verdade.** Os encaixes só foram testados no computador.

## Leia antes: o 90000 não tem ligação interna para HD
A Sony retirou a interface IDE dos modelos a partir do 75000. No 90000 o disco funciona **pela USB**, com um adaptador USB–SATA e o Open PS2 Loader (OPL). A USB do PS2 é lenta (USB 1.1), então alguns vídeos dentro dos jogos podem travar. O programa para abrir o OPL depende da versão do seu console: confira antes de comprar o disco.

## O que comprar ou aproveitar
**[Lista completa com imagens](../PARTS.pt-BR.md)**.

Nada desta lista sai da impressora.

### Vem do seu PS2
| Peça | Qtd. |
|---|---|
| Placa-mãe **GH-072**, fonte, leitor de disco, ventoinha, placa do botão/controle remoto, cabos flat e chapas metálicas | 1 de cada |
| Parafusos originais da placa-mãe | 7 |
| Parafuso original da fonte | 1 |

Dos 6 parafusos originais da case (13 mm), esta versão usa só 2, no meio. Guarde os outros 4 para quando tirar o slot ou os suportes.

### Comprar para a case
| Peça | Qtd. | Para quê |
|---|---|---|
| Parafuso M3 × 8, cabeça panela | 3 | 2 no suporte da trava, 1 na tampa |
| Pino de aço de 2 mm, com 18 mm | 1 | dobradiça |
| Pino de aço de 2 mm, com 24 mm | 1 | dobradiça |
| Mola de caneta, cortada em 6 mm | 1 | botão de abrir |

### Comprar para o HD e os suportes
| Peça | Qtd. | Para quê |
|---|---|---|
| Parafuso M3 × 35, cabeça panela (até 6 mm) | 2 | atravessam o slot e prendem slot e case juntos |
| Parafuso M3 × 16, cabeça panela (até 6 mm) | 2 | suportes |
| Parafuso M3 × 8, cabeça panela | 2 | aba do slot |
| Parafuso M3 × 4, cabeça **escareada** (cônica) | 4 | prende o disco na gaveta. **Não use mais longo**: pode danificar o disco |
| Disco SATA de 2,5", até 9,5 mm de espessura | 1 | SSD é a melhor escolha: gasta menos e não vibra |
| Adaptador USB–SATA pequeno | 1 | precisa caber em 38 × 70 × 12 mm, atrás do disco |
| Cabo USB fino, 4 fios, até 4 mm, cerca de 40 cm | 1 | do adaptador à placa |
| Fita isolante ou termorretrátil | – | proteger as emendas |

Opcional: pés de borracha **da mesma espessura**, um em cada suporte e quatro no slot.

### Também não imprime
- **Janela do controle remoto:** precisa de filamento translúcido escuro. Com filamento comum, o controle não funciona.
- **PLA não serve:** a fonte esquenta dentro da case. Use PETG ou ASA.

## Imprimir
Escolha **uma** pasta em `3MF/`, do tamanho da sua mesa, e abra os arquivos na ordem. Não gire as peças. As configurações são as do [guia principal](../README.pt-BR.md). Cada mesa está desenhada em `images/plates_<tamanho>.png`.

- O corpo do slot usa suporte de impressão só embaixo da aba. A gaveta e os suportes não usam.
- Se você já imprimiu a case normal, só mudam a parte de baixo (`base`), o slot e os suportes. O resto é igual.

## Montar
1. Prenda o disco na gaveta com os 4 parafusos M3 × 4, com o conector para trás.
2. Antes de colocar a fonte e a placa, passe o cabo pelo furo no fundo da base (4,6 × 13 mm, atrás). Dentro do console, leve os fios pelo vão entre a fonte e a placa, até a frente.
3. Monte o console normalmente. Embaixo, use os parafusos originais só nos 2 furos do meio.
4. Ligue o cabo ao adaptador e encoste o slot na case. Os dois quadradinhos dele entram no lugar das tampinhas dos parafusos.
5. Aperte os 2 parafusos M3 × 35 por dentro dos furos do slot e os 2 M3 × 8 na aba. O parafuso longo rompe uma película fina na primeira vez: é assim mesmo.
6. Encaixe o disco no adaptador e feche a gaveta. Deixe folga no cabo para ela abrir.
7. Para usar deitado, parafuse os 2 suportes com os M3 × 16.

**Para usar em pé:** apoie no lado esquerdo, com o slot embaixo. Se tirar os suportes, ponha 2 parafusos originais e as tampinhas 4 e 5 no lugar.

**Para abrir o console:** tire o slot primeiro. São os 4 parafusos dele.

## Ligação elétrica
- São 4 fios: 5 V, D−, D+ e terra, nos terminais de **uma** das portas USB da placa. Não use essa porta por fora ao mesmo tempo.
- Confira cada terminal com um multímetro antes de soldar. Não há esquema testado neste projeto.
- Uma porta USB fornece em geral até 500 mA. HD mecânico pode pedir perto de 1 A ao ligar: nesse caso use uma fonte de 5 V separada, com o terra em comum, ou prefira um SSD de baixo consumo.
- A fonte interna tem tensão da tomada e guarda carga. Desligue da tomada e espere alguns minutos antes de abrir.

## O que mudou em relação ao modelo original do slot
- As medidas externas são as mesmas: 105,9 × 145 × 18,2 mm. A abertura curva e a gravação também.
- O corpo ganhou duas colunas para os parafusos longos, dois furos na aba e aberturas de ar atrás.
- A gaveta agora é uma peça só. As três partes soltas tinham 0,3 mm de folga entre elas e paredes de 0,9 mm.
- A gaveta ganhou furos para o disco, abertura para puxar com o dedo e duas travas de clique.
- O slot cobre a grade do fundo da case. O ar passa a entrar por trás do slot. A grade direita não muda.
