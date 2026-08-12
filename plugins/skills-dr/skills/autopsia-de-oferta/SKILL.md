---
name: autopsia-de-oferta
description: Descobre por que uma oferta que vendia parou de vender — se foi criativo, pagina, oferta ou mercado — por eliminacao de cima para baixo do funil. Use quando o usuario disser "a oferta morreu", "parou de vender do nada", "caiu tudo", "sera que saturou", "vale a pena reanimar", ou quando o ROAS despencar sem alteracao aparente.
---

# Autopsia de Oferta

Oferta que morre tem sempre uma causa, e ela esta em um de quatro lugares: **criativo, pagina,
oferta ou mercado**. As quatro parecem iguais no numero final (vendas cairam) e exigem acoes
completamente diferentes.

A autopsia e o processo de eliminacao que separa uma da outra.

## Antes de comecar

Duas verificacoes que resolvem uma parte grande dos casos em cinco minutos:

**1. O que foi alterado?** Consulte o historico de alteracoes. Queda que comeca no dia seguinte a
uma mudanca provavelmente e a mudanca. Verba, publico, criativo pausado, preco, LP nova, checkout
novo, pixel mexido.

**2. Quebrou algo?** Antes de qualquer teoria de mercado, confira o obvio: a pagina carrega? o
checkout processa? o pixel dispara? o link do anuncio esta certo? o meio de pagamento esta ativo?
uma parte grande das "ofertas mortas" e um checkout fora do ar.

Se as duas passarem, comece a autopsia.

## Sequencia de eliminacao

Percorra **de cima pra baixo**. A primeira etapa que quebrou e a causa. Nao pule.

```
1. ENTREGA      CPM, impressoes, frequencia
     ↓ se estiver normal
2. ATENCAO      CTR, CPC
     ↓ se estiver normal
3. PAGINA       taxa pagina → inicio de checkout
     ↓ se estiver normal
4. CHECKOUT     taxa inicio de checkout → compra
     ↓ se estiver normal
5. MERCADO      concorrentes tambem cairam? sazonalidade?
```

Compare cada metrica contra o **proprio historico da operacao** — os 30 dias anteriores a queda,
nao numero de mercado. Ver `funil-por-etapa`.

## Tabela sintoma → causa → teste que confirma

| Sintoma | Causa provavel | Teste que confirma |
|---|---|---|
| CPM sobe, CTR cai, frequencia alta, mesmo publico | **Saturacao de criativo** | Suba criativo novo com o MESMO angulo, mesmo publico. Se o CTR volta, era criativo |
| CPM sobe em toda a conta, CTR estavel | Leilao mais caro (concorrencia, sazonalidade) | Confira se o CPM subiu tambem em outras ofertas/contas suas |
| CTR cai em todos os criativos ao mesmo tempo | **Saturacao de angulo**, nao de criativo | Suba criativo com angulo diferente. Se voltar, o angulo esgotou |
| CTR mantem, taxa de pagina cai | **Pagina ou oferta** | Volte a versao anterior da pagina. Se voltar, era a pagina |
| CTR mantem, pagina mantem, checkout cai | Friccao ou falha tecnica no checkout | Faca uma compra de teste ponta a ponta |
| Inicia checkout e nao paga, em volume | Preco, meio de pagamento, recusa de cartao | Cheque taxa de recusa e mix de pagamento. Ver `recuperacao-de-venda` |
| Tudo estavel, so o CPA subiu | Publico esgotou ou verba subiu rapido | Volte a verba anterior. Ver `escala-horizontal` |
| Vendas caem, plataforma reporta normal | Problema de **rastreio**, nao de venda | Reconcilie por ID. Ver `utm-e-rastreio` |
| Cai so em um dispositivo/posicionamento | Formato quebrado nesse lugar | Segmente o relatorio por posicionamento |
| Concorrentes tambem cairam | **Mercado** | Rode `mapa-concorrentes` e cheque a biblioteca de anuncios |

## Distinguir as tres mortes que mais confundem

### Saturacao de criativo

**Assinatura:** frequencia subindo, CPM subindo, CTR caindo, **mesmo publico**, e a queda e
gradual — ao longo de dias, nao de um dia pro outro. A taxa de conversao da pagina fica **estavel**
(quem clica ainda compra na mesma proporcao).

O criativo cansou. O publico ja viu.

**Recuperavel?** Sim, e barato. Criativo novo com o mesmo angulo. Nao mexa em pagina nem em oferta
— nao e ali. Ver `hooks` e `banco-de-angulos`.

### Morte da oferta

**Assinatura:** **CTR se mantem** (o anuncio ainda para o scroll, a promessa ainda interessa) mas
a **conversao da pagina cai**. Ou seja: a pessoa clica e nao compra.

O mercado ainda quer o que voce esta prometendo, mas nao aceita mais o que voce esta entregando
por esse preco — porque um concorrente melhorou a oferta, porque o preco ficou fora de lugar, ou
porque a promessa foi gasta a ponto de nao ser mais acreditavel.

**Recuperavel?** Parcialmente, e mais caro. Mexer em bump, upsell, garantia, bonus e preco pode
recuperar. Se a promessa central perdeu credibilidade, e oferta nova. Ver `arquitetura-oferta`,
`garantia-e-risco`, `precificacao-lowticket`.

### Queda de mercado

**Assinatura:** **os concorrentes tambem cairam.** CPM subiu em todo mundo, ou a demanda encolheu
por sazonalidade, evento externo, ou mudanca de politica da plataforma.

Sinais: outras ofertas suas, em nichos diferentes, cairam juntas no mesmo dia; anunciantes que
rodavam ha meses sumiram da biblioteca; o CPM subiu em contas nao relacionadas.

**Recuperavel?** Nao por acao sua. Se for sazonal, reduza verba e espere. Se for mudanca de
politica, adapte (ver `compliance-criativo`). Se o nicho esgotou de verdade, e oferta nova em
outro nicho.

### Tabela de separacao rapida

| | Criativo | Oferta | Mercado |
|---|---|---|---|
| CTR | **cai** | mantem | cai ou mantem |
| Frequencia | **sobe** | estavel | varia |
| Conversao de pagina | estavel | **cai** | estavel |
| CPM | sobe | estavel | **sobe em tudo** |
| Concorrentes | normais | melhoraram a oferta | **tambem cairam** |
| Velocidade da queda | gradual | media | pode ser abrupta |
| Custo pra corrigir | baixo | medio-alto | nao corrigivel |

## Recuperavel vs oferta nova

| Situacao | Veredito |
|---|---|
| Criativo saturado, angulo ainda funciona | **Recuperavel.** Criativos novos, mesmo angulo |
| Angulo saturado, promessa ainda vale | **Recuperavel.** Angulo novo, mesma oferta |
| Pagina piorou apos alteracao | **Recuperavel.** Volte a versao anterior |
| Falha tecnica | **Recuperavel.** Conserte |
| Preco fora de lugar frente ao concorrente | **Recuperavel.** Reprecifique, ajuste bump/upsell |
| Promessa central perdeu credibilidade no nicho | **Oferta nova** |
| Mecanismo virou lugar-comum (todo mundo usa) | **Mecanismo novo.** Ver `mecanismo-unico` |
| Todos os angulos testados esgotados | **Oferta nova** |
| Nicho em declinio estrutural | **Nicho novo** |

Sinal pratico de "hora de oferta nova": voce ja rodou tres angulos distintos com criativos novos e
nenhum saiu do CPA-alvo. O problema deixou de ser criativo.

## Processo

1. Historico de alteracoes e verificacao tecnica.
2. Puxe os cinco periodos (hoje, ontem, 3d, 7d, maximo) — `diagnostico-de-conta`.
3. Identifique a **data em que comecou a cair**. E o dado mais informativo da autopsia. Queda
   abrupta = evento. Queda gradual = desgaste.
4. Percorra a sequencia de eliminacao.
5. Cruze com a tabela de separacao rapida.
6. Formule **uma** hipotese principal e defina o teste que confirma.
7. Rode o teste isolando uma variavel (`plano-de-teste`).
8. Registre no arquivo de aprendizados da oferta.

Nao mude quatro coisas de uma vez pra "reanimar". Se voltar, voce nao sabe por que, e nao vai
saber reproduzir na proxima.

## Saida

```
OFERTA:               [nome generico]
Comecou a cair em:    [data]  | Perfil: abrupto / gradual
Alteracoes proximas:  [lista ou "nenhuma"]

METRICA          | antes (30d) | depois | direcao
CPM              |             |        |
CTR              |             |        |
Freq.            |             |        |
Pagina → checkout|             |        |
Checkout → compra|             |        |
CPA / ROAS real  |             |        |

DIAGNOSTICO:  criativo / angulo / pagina / oferta / mercado / tecnico
HIPOTESE:     [uma frase]
TESTE:        [o que confirma, quanto custa, quando le]
VEREDITO:     recuperavel / oferta nova
PLANO:        [3 acoes em ordem]
```

## Proximo passo

Criativo/angulo → `hooks`, `banco-de-angulos`, `plano-de-teste`.
Oferta → `arquitetura-oferta`, `order-bump`, `upsell-downsell`, `garantia-e-risco`.
Pagina/etapa → `funil-por-etapa`.
Mercado → `mapa-concorrentes`, `espionagem-biblioteca`.
Oferta nova → `big-idea`, `mecanismo-unico`, `contexto-da-oferta`.
