---
name: mini-vsl
description: Escreve VSL curta de 60 a 90 segundos para low ticket, trafego direto e etapas intermediarias de funil. Use quando o usuario pedir "mini VSL", "VSL curta", "video curto de vendas", "VSL de 60 segundos", "video dentro do quiz", "pre-VSL", ou quando o ticket for baixo e a VSL longa nao se pagar.
---

# Mini-VSL

Video de 60 a 90 segundos que faz o trabalho de conviccao minimo necessario pra provocar UMA
acao. Nao e VSL longa resumida — e uma peca com funcao propria.

A diferenca conceitual: a VSL longa constroi conviccao ate o lead comprar. A mini-VSL constroi
**curiosidade suficiente pra ele dar o proximo passo**. Confundir as duas e o erro mais caro
desse formato.

Leia o `CLAUDE.md` do projeto antes. Se ainda nao existe mecanismo e oferta, rode
`mecanismo-unico` e `arquitetura-oferta` primeiro.

## Onde encaixa no funil

| Posicao | Funcao | O que ela vende |
|---|---|---|
| **Dentro do quiz** | Aparece entre perguntas ou na pagina de resultado | Vende continuar / vende o clique pro pitch |
| **Pre-VSL longa** | Video de entrada que qualifica antes da VSL cheia | Vende assistir a VSL longa |
| **VSL unica de low ticket** | E a copy inteira, direto pro checkout | Vende o produto |
| **Retargeting** | Reimpacto de quem viu e nao comprou | Vende a objecao especifica que travou |

As tres primeiras sao os usos principais. Identifique qual e a sua **antes de escrever a
primeira linha** — o CTA muda completamente.

### A regra do clique

> Quando a mini-VSL e intermediaria, ela NAO faz a venda final. Ela vende o clique.

Se a mini-VSL vive dentro de um quiz ou antes de uma VSL longa, ela nao pode apresentar preco,
nem garantia, nem empilhamento de bonus. O objetivo unico e transferir o lead pra proxima etapa
com curiosidade aberta. Preco em mini-VSL intermediaria mata a conversao da etapa seguinte,
porque o lead decide "nao" antes de ter argumento pra decidir "sim".

Mini-VSL intermediaria termina em **loop aberto**, nunca em fechamento.

## Estrutura mini-LHTO

O LHTO da `vsl-longa` comprimido. Cada bloco vira uma ou duas frases:

```
[L] 0-10s   — Hook + promessa. Uma frase de gancho, uma de promessa.
[H] 10-25s  — Historia em 2 frases: quem sou + o que descobri. Sem arco completo.
[T] 25-55s  — Tese: causa raiz em uma frase + mecanismo em uma frase + UMA prova.
[O] 55-90s  — Oferta ou clique: o que fazer agora e por que agora.
```

Proporcao alvo: **L 12% / H 18% / T 40% / O 30%**. A tese leva a maior fatia porque e o unico
lugar onde a conviccao nasce nesse formato.

### O que muda em cada bloco

**Lead.** Igual a VSL longa em funcao, mais agressiva em ritmo. O hook precisa acontecer nos
primeiros 3 segundos, nao nos primeiros 10. Sem preambulo, sem "oi, tudo bem".

**Historia.** Vira credencial, nao narrativa. Voce nao tem tempo pro arco de 8 passos. Escolha
**dois** dos 10 elementos de super-credibilidade (ver `vsl-longa`) — normalmente o numero
especifico e as tentativas fracassadas — e descarte o resto.

**Tese.** Aqui esta o coracao. Mecanismo do problema comprimido em uma frase de causa
("o motivo nao e X, e Y") e mecanismo da solucao em uma ("e por isso que Z funciona"). Uma prova
so, e ela precisa ser demonstrativa: algo que se ve.

**Oferta.** Se e VSL unica de low ticket: preco, uma linha de garantia, CTA. Se e intermediaria:
so o CTA com loop aberto ("clique e eu te mostro os 3 passos").

## Quantos elementos cabem

Dos 12 elementos da estrutura RMBC detalhada, a mini-VSL comporta 5 a 7:

| Elemento | Cabe? |
|---|---|
| Headline / hook | Sim — obrigatorio |
| Lead | Sim — comprimida |
| Historia | Parcial — vira credencial de 2 frases |
| Mecanismo do problema | Sim — 1 frase |
| Mecanismo da solucao | Sim — 1 frase |
| Prova | Sim — uma so, demonstrativa |
| Quebra de objecoes | Uma so, a mais forte |
| Mini-aula | Nao |
| Apresentacao da oferta | So se for VSL unica |
| Garantia | Uma linha, so se for VSL unica |
| CTA | Sim — um, no maximo dois |
| PS | Nao |

Se voce esta tentando encaixar mais de 7, o formato esta errado. Va pra `vsl-longa`.

## Ritmo e densidade vs VSL longa

| Dimensao | VSL longa | Mini-VSL |
|---|---|---|
| Tempo ate o hook | 10s | 3s |
| Ideias por minuto | 4 a 6 | 12 a 18 |
| Palavras por frase | 8 a 14 | 5 a 9 |
| Provas | 3 tipos, multiplas cada | 1, demonstrativa |
| Loops abertos | 2 a 4, fechados ao longo | 1, fechado so no clique |
| Objecoes atacadas | 4 a 6 | 1 |
| Pausas dramaticas | Sim, sao ferramenta | Quase nenhuma |
| CTAs | 3 a 6 | 1 a 2 |

Densidade e o unico recurso que voce tem. Toda palavra que nao avanca a conviccao sai. Escreva,
depois corte 20% — sempre da.

Regra pratica de contagem: **150 a 170 palavras faladas por minuto**. Uma mini-VSL de 90
segundos tem entre 220 e 260 palavras. Escreva contando.

## Quando mini-VSL NAO serve

- **Ticket alto.** Acima da faixa de low ticket, 90 segundos nao constroem conviccao suficiente.
  O lead precisa de tempo pra fechar a venda da esperanca.
- **Mercado em sofisticacao alta.** Se o publico ja ouviu todas as promessas do nicho, mecanismo
  em uma frase soa como mais uma. Precisa de espaco pra provar.
- **Publico frio em nivel de consciencia 1 ou 2.** Lead inconsciente do problema precisa ser
  educado antes de ser convencido. Rode `nivel-consciencia` — se der 1 ou 2, mini-VSL como peca
  unica nao serve (como pre-VSL ela ainda funciona).
- **Produto complexo ou com muitas partes.** Se voce precisa explicar o que o produto e, ja
  perdeu o tempo que tinha.
- **Oferta que depende de empilhamento.** Se o valor vem de bonus somados, nao ha onde empilhar.
- **Quando a objecao principal e desconfianca.** Desconfianca se quebra com prova acumulada, e
  prova acumulada leva tempo.

Nesses casos, use a mini-VSL como entrada e mande pra `vsl-longa`.

## Processo

1. **Defina a posicao no funil** (tabela acima). Isso define o CTA.
2. **Escolha o angulo unico.** Mini-VSL comporta um angulo, nao tres. Puxe do `banco-de-angulos`.
3. **Escreva a tese primeiro** — mesma regra de tras pra frente da `vsl-longa`. Duas frases:
   causa raiz e mecanismo.
4. **Escreva o CTA.** Ele determina o que a copy precisa preparar.
5. **Escreva a credencial** (2 frases).
6. **Escreva o hook por ultimo.** Gere 10 opcoes com `headlines` e escolha a que mais bate na
   mesma corda que a tese.
7. **Cronometre lendo em voz alta.** Passou de 95s, corte. Nao acelere a locucao.

## Criterios de qualidade

- O hook acontece antes de 3 segundos?
- Da pra entender a promessa sem audio (legenda/texto na tela)?
- Existe UMA prova visivel, nao so afirmada?
- O CTA corresponde a posicao no funil (clique vs compra)?
- Cabe em 260 palavras?
- Se a mini-VSL for intermediaria: ela termina com curiosidade aberta e sem preco?
- Voce consegue apontar qual das 3 vendas psicologicas (conteudo, esperanca, valor) essa peca
  fecha? Mini-VSL fecha no maximo duas.

## Saida

1. **Posicao no funil declarada** — uma linha
2. **Roteiro cronometrado** — com marcas de tempo por bloco `[0-3s]`, `[3-12s]`...
3. **Contagem de palavras** — total e por bloco
4. **Indicacao visual** — o que precisa aparecer na tela em cada trecho (a mini-VSL depende de
   reforco visual pra caber tanto em tao pouco tempo)
5. **Variacoes de hook** — 3 alternativas dos primeiros 3 segundos pra teste

## Proximo passo

- Se a mini-VSL vai dentro de quiz, rode `quiz-funnel` pra montar a jornada em volta dela.
- Se ela e pre-VSL, escreva a longa com `vsl-longa` e garanta que a promessa nao muda entre as duas.
- Pra pagina que recebe o clique, rode `pagina-de-vendas`.
- Rode `compliance-criativo` antes de publicar — video curto com promessa forte e o que mais
  reprova em revisao de plataforma.
