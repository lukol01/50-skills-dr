---
name: funil-por-etapa
description: Localiza onde o funil vaza — criativo, pagina, VSL, checkout — calculando a taxa de passagem entre etapas e o vazamento relativo ao proprio historico. Use quando o usuario perguntar "onde estou perdendo gente", "qual etapa esta ruim", "minha pagina converte pouco?", "a VSL segura?", ou quando o CPA subir e nao souber em qual etapa mexer.
---

# Funil por Etapa

O CPA e a soma de todas as etapas. Ele nao diz onde o problema esta — so que existe.

Esta skill quebra o funil em etapas medidas, calcula a passagem entre elas, e aponta **a etapa com
maior vazamento relativo** — que quase nunca e a de pior numero absoluto.

## Aviso sobre numeros de referencia

**Nao existe benchmark confiavel de conversao.** Qualquer numero "de mercado" varia enormemente
por nicho, ticket, temperatura do trafego, formato do criativo, dispositivo e fonte.

Uma taxa de pagina de 3% pode ser excelente num funil e pessima em outro. Um CTR de 1% pode ser
otimo com criativo que filtra bem e horrivel com criativo generico.

> **A unica comparacao valida e contra o proprio historico da operacao.**

Use os 30 dias anteriores ao problema como linha de base. Se a operacao e nova e nao tem
historico, a primeira semana **e** a linha de base — e voce nao diagnostica nada nela, so coleta.

Quando esta skill fala em "esperado", ela sempre significa **o seu proprio numero anterior**.

## As etapas

| # | Etapa | Metrica | Pergunta de diagnostico |
|---|---|---|---|
| 1 | Entrega | CPM, impressoes, frequencia | Estou conseguindo comprar atencao ao preco de sempre? |
| 2 | Impressao → clique | CTR (link) | O criativo para o scroll e a promessa interessa? |
| 3 | Clique → pagina | visualizacoes de pagina / cliques no link | O clique vira visita, ou some no caminho? |
| 4 | Pagina → engajamento | tempo na pagina, retencao da VSL, scroll | A pagina segura a atencao que chegou? |
| 5 | Engajamento → CTA | cliques no botao de compra / visitas | A oferta convence quem consumiu? |
| 6 | CTA → inicio de checkout | inicios de checkout / cliques no botao | O checkout abre e carrega? |
| 7 | Inicio → compra | compras / inicios de checkout | O pagamento passa? |
| 8 | Compra → receita | ARPU, taxa de bump, taxa de upsell | Cada comprador vale o que precisa valer? |

Nem todo funil tem as oito. Funil de pagina curta funde 4 e 5. Funil com quiz insere etapas
extras. Mapeie as que existem **no seu** funil e ignore o resto — etapa que voce nao mede nao entra
na tabela como zero, entra como "nao medido".

## Calculando a taxa de passagem

```
Taxa de passagem = eventos da etapa N / eventos da etapa N-1
```

Monte a cascata inteira com o mesmo periodo e a mesma fonte:

```
Impressoes            100.000
Cliques no link         1.200    → CTR 1,20%
Visitas de pagina       1.020    → 85,0% (perda de 15% clique→pagina)
Engajamento (50% VSL)     306    → 30,0%
Cliques no botao          122    → 39,9%
Inicios de checkout       110    → 90,2%
Compras                    28    → 25,5%
```

Numeros ilustrativos. O que importa e a estrutura.

**Regras de calculo:**
- Mesmo periodo em todas as linhas. Misturar janelas invalida a cascata.
- Mesma fonte por etapa, sempre a mesma nas comparacoes futuras.
- A ultima etapa (compra) vem do **checkout**, nao da plataforma de anuncios (`utm-e-rastreio`).
- Perda de 10-20% entre clique e pagina e estrutural (desistencia no carregamento, bloqueadores).
  Perda muito maior que isso e problema tecnico: pagina lenta, redirecionamento, link errado.

## Vazamento relativo — como achar a etapa certa

O erro classico: olhar a cascata, ver que "so 25% de quem inicia checkout compra" e ir mexer no
checkout — quando 25% e exatamente o numero de sempre.

O que importa nao e o numero absoluto. E **quanto a etapa caiu em relacao ao que ela costumava
entregar**, ponderado pelo volume que passa por ela.

```
Vazamento relativo = (taxa esperada - taxa atual) / taxa esperada
Impacto            = vazamento relativo x volume que chega na etapa
```

Exemplo ilustrativo:

| Etapa | Esperado | Atual | Vazamento rel. | Volume que chega | Impacto |
|---|---|---|---|---|---|
| CTR | 1,50% | 1,20% | 20% | 100.000 | **alto** |
| Pagina → CTA | 12,0% | 11,8% | 2% | 1.020 | baixo |
| Checkout → compra | 33,0% | 25,5% | 23% | 110 | medio |

Leitura: o checkout tem o pior vazamento relativo (23%), mas passa pouco volume por ele. O CTR
vazou 20% em cima de 100 mil impressoes — e onde esta o dinheiro.

**Ordem de ataque: maior impacto primeiro.** E dentro do mesmo impacto, a etapa **mais alta** do
funil primeiro, porque consertar etapa alta muda a qualidade do trafego que chega nas de baixo, e
as de baixo as vezes se corrigem sozinhas.

## Encaminhamento por etapa

| Etapa vazando | Causa provavel | Onde resolver |
|---|---|---|
| 1. Entrega (CPM alto) | Publico estreito, saturacao, leilao caro | `escala-horizontal`, `autopsia-de-oferta` |
| 2. CTR | Hook fraco, angulo esgotado, criativo saturado | `hooks`, `banco-de-angulos`, `plano-de-teste` |
| 3. Clique → pagina | Pagina lenta, link/redirect quebrado, pixel | Tecnico. Cheque LP e rastreio (`utm-e-rastreio`) |
| 4. Retencao / VSL | Lead fraco, primeiros segundos, ritmo | `vsl-longa`, `leads-de-copy`, `engenharia-reversa-vsl` |
| 5. Engajamento → CTA | Oferta pouco clara, prova fraca, preco | `arquitetura-oferta`, `garantia-e-risco` |
| 6. CTA → checkout | Friccao tecnica, checkout lento, campos demais | Tecnico no checkout |
| 7. Checkout → compra | Recusa de cartao, meio de pagamento, taxa surpresa | `recuperacao-de-venda`, `precificacao-lowticket` |
| 8. ARPU baixo | Sem bump, sem upsell, preco errado | `order-bump`, `upsell-downsell`, `cpa-alvo` |

## Segmentar quando o agregado nao explica

Se a cascata agregada parece normal mas o CPA subiu, quebre por dimensao. O vazamento costuma
estar concentrado:

- **Dispositivo** — pagina que quebra no mobile derruba tudo, e mobile e a maioria do trafego
- **Posicionamento** — story/reels x feed tem comportamento muito diferente
- **Criativo** — um criativo com CTR alto e conversao zero envenena a media do funil
- **Origem de trafego** — se ha mais de uma fonte
- **Hora do dia** — madrugada converte pior (razao de subir campanha as 4h, ver
  `estrutura-campanha`)

## Processo

1. Mapeie as etapas que existem no funil e a fonte de dados de cada uma.
2. Puxe a linha de base: os 30 dias anteriores ao problema.
3. Monte a cascata do periodo atual, mesmas fontes.
4. Calcule taxa de passagem, vazamento relativo e impacto.
5. Ordene por impacto e ataque a mais alta.
6. Se o agregado nao explicar, segmente.
7. **Uma acao por vez.** Meca de novo antes da proxima.

## Saida

```
FUNIL: [oferta]  |  Periodo: [datas]  |  Base: [datas da linha de base]

| Etapa | Volume | Taxa atual | Taxa base | Vazamento rel. | Impacto |
|-------|--------|------------|-----------|----------------|---------|

GARGALO PRINCIPAL: etapa [n] — [nome]
Por que: [vazamento relativo x volume]
Causa provavel: [hipotese]
Acao: [uma acao] → skill: [nome]
Como medir: [metrica e prazo]

Etapas dentro do normal: [lista — nao mexer]
Etapas nao medidas: [lista — instrumentar]
```

A ultima linha importa: etapa nao medida e ponto cego. Se o funil tem uma etapa sem
instrumentacao, a primeira acao pode ser instrumentar, nao otimizar.

## Proximo passo

Com o gargalo identificado, va pra skill da tabela de encaminhamento. Se **varias** etapas cairam
juntas, o problema nao e de etapa — e da oferta ou do mercado: `autopsia-de-oferta`. Para
acompanhar a cascata todo dia: `relatorio-diario`.
