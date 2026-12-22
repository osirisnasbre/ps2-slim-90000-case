# Versão com slot de HD

[English](README.md) · [Guia principal](../README.pt-BR.md)

A mesma carcaça, com um slot para HD ou SSD de 2,5" parafusado direto embaixo do lado esquerdo (o lado dos Memory Cards). Funciona em pé ou deitado. Deitado, dois pés pequenos e removíveis nivelam o lado direito.

![Versão com o slot de HD](images/hdd_version.png)

**Ainda não foi impressa, montada nem ligada de verdade.** O encaixe só foi conferido no computador.

## Antes de gastar dinheiro
**1. O HD funciona só pela USB, e a USB do PS2 é lenta.** A Sony tirou a ligação interna de HD a partir dos modelos 75000. A USB entrega cerca de 0,9 MB/s, e o leitor de disco precisa de uns 2,2. Por isso os vídeos podem travar e os carregamentos podem demorar. **Um SSD não resolve isso.** Teste antes os seus jogos com um pendrive na porta da frente. Se não ficar bom, a porta de rede é mais rápida (SMB no Open PS2 Loader, ou UDPBD com o Neutrino) e não precisa do slot.

**2. Você precisa de um jeito de abrir programas caseiros (homebrew).** O Free MCBoot não inicia sozinho em muitos 90000 (boot ROM 2.30, a partir do código de data 8C, mais ou menos). O FreeDVDBoot, um DVD-R gravado, com o console em inglês, está listado para todos os slims. Com ele dá para instalar o OpenTuna num Memory Card; faça cópia do cartão antes, porque o instalador apaga algumas pastas. Deixe isso funcionando antes de construir qualquer coisa.

**3. Energia.** A Sony não divulga o limite das portas USB: conte com 500 mA no total. Um HD de 2,5" precisa de cerca de 1 A para ligar, e muitos SSDs chegam a 0,7 a 1 A em picos. Prefira um adaptador com entrada própria de 5 V.

Fontes: [Neutrino](https://github.com/rickgaiser/neutrino), [Open PS2 Loader](https://github.com/ps2homebrew/Open-PS2-Loader), [perguntas do Free MCBoot](https://israpps.github.io/FreeMcBoot-Installer/test/6_FAQ.html), [FreeDVDBoot](https://github.com/CTurt/FreeDVDBoot), [OpenTuna](https://github.com/ps2homebrew/opentuna-installer).

**Não quer soldar?** Use a carcaça normal e ligue o HD numa porta da frente. O slot não tem abertura para um conector USB.

## O que comprar
Tudo, com imagens e tamanhos, está na **[lista de peças](../PARTS.pt-BR.md)** (coluna *Com HD*). Atenção a estes:
- **HD ou SSD:** até 9,5 mm de espessura, com 4 furos com rosca **embaixo**. Alguns SSDs finos não têm: prenda esses com fita dupla-face fina.
- **Adaptador:** até 66 × 36 × 9 mm, contando a curva do cabo. Meça antes.
- **Cabo:** até 3 mm de espessura, flexível, com a capa externa.
- **Parafusos do HD:** M3 × 4 de cabeça escareada, nunca mais longos.

## Impressão
Siga o [guia principal](../README.pt-BR.md), com as pastas de `hdd_version/3MF/`. Os arquivos novos são:

| Arquivo | Suportes | Observações |
|---|---|---|
| `hdd_body…__SUPPORTS` (corpo do slot) | em todo lugar | só a aba precisa deles |
| `hdd_drawer` (gaveta) | não | |

Arquivos por pasta: 30 (120), 21 (150), 12 (165), 10 (220), 8 (240 × 210 ou maior). O corpo do slot sai em 2 pedaços em mesas com menos de 165 mm, e a gaveta só em mesas com menos de 150 mm.

Se você já imprimiu a carcaça normal, só precisa da parte de baixo (`bottom`), do corpo do slot (`hdd_body`), da gaveta (`hdd_drawer`) e dos dois pés removíveis (`support_1`, `support_2`). Essa parte de baixo também funciona sem o slot.

## Montagem
1. Parafuse o HD na gaveta com 4 parafusos M3 × 4, com o conector para trás.
2. Desmonte o console como no guia principal. Antes de pôr a eletrônica, passe o cabo pelo furo no fundo da parte de baixo, atrás.
3. Por dentro, leve o cabo **para cima, atrás, e depois para a frente por cima da borda esquerda da placa-mãe**. Prenda ali com fita. Mantenha a capa externa em todo o trecho ao lado da fonte e garanta que o cabo não consiga encostar na placa da fonte.
4. Solde e isole os fios (veja abaixo) e monte o console normalmente. Embaixo, use os parafusos originais **só nos 2 furos do meio**.
5. Tampinhas: ponha só a **3, a 6 e a 7**. Guarde a 1, a 2 e a 8 para quando tirar o slot, e a 4 e a 5 para quando tirar os pés.
6. Ligue o cabo no adaptador. Deixe uns 110 mm de cabo solto dentro do slot, para a gaveta poder abrir, e **prenda o cabo com uma abraçadeira numa das barras de trás do slot**. Sem ela, abrir a gaveta puxa as soldas.
7. Encoste o slot na carcaça: os dois quadradinhos dele entram no lugar das tampinhas 1 e 2. Aperte os 2 parafusos M3 × 30 e os 2 M3 × 8 da aba.
8. Ligue o HD e feche a gaveta.
9. Para usar deitado, parafuse os 2 pés removíveis com os parafusos M3 × 16.

Os parafusos longos e os dos pés rompem uma película fina na primeira vez. É assim mesmo.

**Em pé:** apoie no lado esquerdo, com o slot embaixo. A estabilidade não foi testada.

**Para abrir o console:** feche a gaveta e tire os 2 parafusos longos, os 2 da aba, os pés e os 2 parafusos do meio. O cabo continua soldado na placa: não puxe.

**Para tirar o slot de vez:** ponha de volta 4 parafusos originais e as tampinhas, e feche o furo do cabo com fita.

## Ligação
- 4 fios: 5 V, D−, D+ e terra, nos pinos de **uma** das portas USB da placa. Não use essa porta por fora ao mesmo tempo.
- Se o adaptador tiver alimentação própria de 5 V, ligue ao PS2 só D+, D− e terra, **não** os 5 V. Nunca tire energia da fonte interna.
- Confira cada pino com um multímetro antes de soldar. Este projeto não tem um esquema de ligação testado.
- Leia [Segurança](../README.pt-BR.md#1-segurança) antes de abrir o console.

## Formatação do HD
exFAT, MBR, tamanho de alocação padrão, até 2 TB. Copie os jogos um por vez para o disco vazio. Use só cópias de jogos que são seus, onde a lei permitir.

## Bom saber
- O slot cobre a grade do fundo da carcaça. O ar entra por trás do slot: deixe livre. Um HD/SSD de 7 mm deixa mais espaço para o ar que um de 9,5 mm. A temperatura real não foi medida.
- O tamanho por fora, a abertura curva e a gravação PS2 são os do modelo original do slot: 105,9 × 145 × 18,2 mm. A gravação é marca da Sony; este é um projeto de fã.

## Gerar pelo código
Rode os comandos do guia principal com a variável `PS2_HDD` valendo `1`, e também o `check_hdd.py`. As peças estão em `src/hdd.py`.

```bash
export PS2_HDD=1
```

No PowerShell do Windows: `$env:PS2_HDD="1"`.

O modelo interativo desta versão é o [viewer.html](viewer.html) (em inglês): baixe e abra no navegador.
