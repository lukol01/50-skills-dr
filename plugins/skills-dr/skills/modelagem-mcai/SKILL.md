---
name: modelagem-mcai
description: Modela um concorrente validado usando os quatro vetores Manter, Corrigir, Acrescentar e Inserir. Use quando o usuario quiser "modelar concorrente", "fazer uma versao melhor dessa oferta", "usar essa VSL como base", "MCAI", ou depois de rodar engenharia-reversa-vsl e decidir construir em cima.
---

# Modelagem MCAI

Modelar nao e copiar e nao e reinventar. E decidir, item por item, o que fazer com a oferta de
um concorrente que ja esta validado no mercado.

Pre-requisito: extracao feita. Se o usuario ainda nao rodou `engenharia-reversa-vsl` no
concorrente, rode primeiro — modelar sem a estrutura mapeada e chute.

## Os quatro vetores

Toda decisao de copy, oferta ou funil cai em uma destas quatro categorias:

**MANTER** — o concorrente ja faz e funciona. Copie a estrutura sem questionar.
Este e o default. A maior parte das decisoes deveria cair aqui.

**CORRIGIR** — fraqueza identificada na extracao. Voce faz melhor.

**ACRESCENTAR** — lacuna que o concorrente nao preenche. Voce cobre.

**INSERIR** — a marca, o expert, o produto e a identidade do usuario. Isso e o que torna a
oferta dele, nao uma copia.

### A regra que faz a skill funcionar

> Se uma decisao nao cai em nenhum dos quatro vetores, voce provavelmente esta reinventando
> algo que nao precisava. Pare e justifique antes de seguir.

Esse filtro existe porque a tentacao natural e reescrever tudo "do seu jeito" — e ai voce joga
fora justamente o que estava validado, e volta a apostar no escuro.

## Processo

### Passo 1 — Escolher o concorrente certo

Nem todo concorrente vale modelagem. Criterios:

- Esta ha 30+ dias no ar com criativos ativos
- Mesmo avatar, ou avatar muito proximo
- Ticket na mesma faixa (modelar oferta de R$ 2.000 pra vender R$ 47 nao transfere)
- Mesmo tipo de funil, ou funil adaptavel ao seu

Se o usuario escolheu um concorrente que falha nesses criterios, diga por que e sugira outro.

### Passo 2 — Rodar os quatro vetores por camada

Percorra camada por camada, e para cada uma classifique nos quatro vetores:

| Camada | Perguntar |
|---|---|
| Big idea | A ideia central se sustenta? Da pra usar a mesma com outra roupagem? |
| Mecanismo do problema | A causa raiz apontada e boa? Tem lastro? |
| Mecanismo da solucao | O metodo explicado convence? Cria dependencia do produto? |
| Estrutura da lead | O hook funciona? A ordem dos blocos faz sentido? |
| Historia | A arquitetura narrativa serve? (a historia em si e do expert dele) |
| Prova | Que tipo de prova ele usa? Voce consegue as mesmas? |
| Oferta e stack | Entregaveis, bonus, ancoragem |
| Garantia | Tipo, prazo, nomeacao |
| Fechamento | Estrutura de close, urgencia, CTA |
| Funil | Etapas, onde cada peca entra |

### Passo 3 — Registrar a decisao

Para cada camada, uma linha:

```
Camada: mecanismo do problema
Vetor: CORRIGIR
O que ele faz: aponta causa generica sem lastro, so afirma
O que vamos fazer: mesma direcao de causa, mas com ancoragem real e prova demonstravel
Por que: avatar do nicho pesquisa no Google e descarta oferta com explicacao fragil
```

O campo "por que" e obrigatorio. Decisao de modelagem sem justificativa vira preferencia
pessoal disfarcada, e preferencia pessoal e o que estraga modelagem.

## Onde cada vetor costuma cair

Padrao observado com frequencia — use como ponto de partida, nao como regra:

**Costuma ser MANTER:** estrutura da lead, ordem dos blocos, arquitetura da tese, formato dos
bullets, numero de depoimentos, posicao dos CTAs, tipo de escassez.

**Costuma ser CORRIGIR:** prova fraca, mecanismo mal explicado, objecao nao tratada, oferta com
bonus generico sem nome, garantia sem nomeacao.

**Costuma ser ACRESCENTAR:** angulo que o concorrente ignora, objecao que ele nao ataca,
formato de criativo que ele nao usa, etapa de funil que falta (order bump, upsell).

**Sempre INSERIR:** nome do produto, expert, historia, identidade visual, tom de voz, provas
proprias.

## Armadilhas

**Corrigir demais.** Se metade das camadas virou CORRIGIR, ou o concorrente nao era bom o
suficiente pra modelar, ou voce esta reescrevendo por gosto. Revise.

**Inserir de menos.** Se so o nome do produto mudou, voce fez copia, nao modelagem. O mercado
percebe, o publico percebe, e o concorrente tambem.

**Modelar a execucao ao inves da estrutura.** O que transfere e arquitetura: ordem, funcao de
cada bloco, tipo de prova. Nao e frase, nao e roteiro, nao e criativo. Copiar texto peca por
peca alem de nao funcionar bem, cria risco desnecessario.

**Modelar de fora do nicho sem adaptar.** Estrutura de outro mercado transfere; referencias
culturais, nomes de instituicao e exemplos nao. Adapte ao contexto do publico.

## Saida

Uma tabela com todas as camadas classificadas, seguida do plano de producao:

**O que ja esta resolvido** (MANTER — usar a estrutura extraida)
**O que precisa de trabalho** (CORRIGIR + ACRESCENTAR — com a skill do pack que resolve cada um)
**O que so voce pode fornecer** (INSERIR — o que precisa vir do usuario)

Termine perguntando por qual peca comecar, e encaminhe pra skill correspondente.
