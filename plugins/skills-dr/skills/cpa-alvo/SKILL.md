---
name: cpa-alvo
description: Define o CPA-alvo por oferta e por etapa a partir do ARPU liquido, e as faixas de ROAS que orientam manter, escalar ou cortar. Use quando o usuario perguntar "quanto posso pagar por venda", "qual meu CPA maximo", "qual ROAS eu preciso", "estou pagando caro demais?", ou antes de qualquer diagnostico ou decisao de escala.
---

# CPA-Alvo

Sem CPA-alvo, toda leitura de conta vira opiniao. "Esta caro" e "esta barato" so significam
alguma coisa contra um numero definido antes.

Este e o primeiro numero da operacao. Defina antes de subir campanha.

## A formula

```
CPA-alvo = ARPU liquido / 1,3
```

Onde **ARPU liquido** = receita media por comprador, **ja liquida de taxas** e **ja somando order
bump e upsell**.

O 1,3 e o ROAS minimo aceitavel. Ele nao e margem — e o colchao que paga o que a conta nao ve:
reembolso, chargeback, custo de ferramenta, custo de operacao, e o erro da propria atribuicao.

## ARPU liquido nao e o preco do produto

O erro que mais destroi conta: usar o preco de face na formula.

O preco de face nao e o que entra. E nem o que o comprador medio paga.

```
ARPU liquido = (receita bruta total - taxas - reembolsos) / numero de compradores
```

Onde a receita bruta total inclui:

| Componente | Entra? |
|---|---|
| Produto principal | Sim |
| Order bump | Sim (`order-bump`) |
| Upsell / downsell | Sim (`upsell-downsell`) |
| Frete cobrado | Sim, se for receita |
| Taxa de gateway/plataforma | Subtrai |
| Imposto sobre a venda | Subtrai |
| Reembolso e chargeback do periodo | Subtrai |
| Custo do produto fisico, se houver | Subtrai |
| Recorrencia futura / backend nao entregue ainda | **Nao.** Nao financie aquisicao com receita que ainda nao aconteceu |

Em low ticket o bump e o upsell costumam ser a diferenca entre operacao viavel e inviavel —
ignorar eles no ARPU faz voce definir um CPA-alvo baixo demais e matar campanha que era
lucrativa. Ver `precificacao-lowticket`.

### Exemplo de calculo

Oferta de entrada a R$ 27. Com bump e upsell, a receita media por comprador chega a R$ 29
liquidos de taxa. Nem todo mundo leva bump, por isso o ARPU fica acima do preco mas longe da soma
dos produtos.

Cenario ilustrativo, com ARPU liquido de R$ 25:

```
ARPU liquido      = R$ 25,00
CPA-alvo          = 25,00 / 1,3 = R$ 19,23  →  aproximadamente R$ 19
```

Leitura: pagar ate cerca de R$ 19 por venda mantem a operacao no minimo aceitavel. Acima disso a
operacao esta abaixo do piso.

## Por que 1,3 e nao 1,0

ROAS 1,0 significa empatar com o ARPU. Nao serve, por tres razoes:

1. O ARPU ja e um numero passado. Reembolso e chargeback ainda vao entrar e derrubar ele.
2. Custo de ferramenta, checkout, gestao e produto nao aparecem na conta de anuncios.
3. A atribuicao da plataforma superestima. Parte das vendas contadas nao veio do anuncio.

Empatar no papel e perder no caixa. 1,3 e o piso pra sobrar alguma coisa depois de tudo isso.

## Faixas de ROAS e o que fazer em cada uma

| ROAS | Estado | Acao |
|---|---|---|
| **>= 1,5** | Lucro folgado | Pode escalar e ser agressivo. Duplique o vencedor, suba verba |
| **1,3 – 1,5** | Saudavel | Manter. Nao mexer sem motivo. Otimizar por dentro |
| **~1,3** | No limite | Conservador. **Nao escalar.** Qualquer piora vira prejuizo |
| **< 1,3** | Abaixo do piso | Aparar o dreno por dentro; se nao resolver, pausar |

Regra que atravessa a tabela inteira: mesmo abaixo de 1,3, a primeira acao e **aparar** — cortar
os anuncios drenos dentro da campanha — e nao pausar a campanha. Pausar campanha que vende zera
aprendizado e prova social. Ver `matar-ou-escalar`.

## CPA-alvo por etapa

Quando o funil tem etapa intermediaria (lead, quiz, inicio de checkout), derive o alvo de cada
etapa a partir das taxas de passagem reais da propria operacao:

```
CPA-alvo da etapa = CPA-alvo da venda x taxa de passagem daquela etapa ate a venda
```

Exemplo ilustrativo: CPA-alvo de venda R$ 19, e historicamente 25% de quem inicia checkout
compra. Alvo de custo por inicio de checkout = 19 x 0,25 = aproximadamente R$ 4,75.

Use **a taxa da sua operacao**, nunca benchmark de mercado. Ver `funil-por-etapa`.

Alvo de etapa serve pra diagnostico rapido e pra ler conjunto que ainda nao acumulou venda. A
decisao final continua sendo pela venda.

## Moeda

**Comunique sempre na moeda do negocio**, mesmo quando a conta de anuncios esta configurada em
outra moeda.

Se a conta gasta em dolar e a venda entra em real, converta o gasto na leitura, com a taxa do
periodo, e mostre tudo em real. Relatorio com duas moedas misturadas produz decisao errada — e o
usuario decide na moeda em que ele paga as contas.

Registre no `CLAUDE.md` do projeto: moeda da conta, moeda do negocio e a taxa usada.

## Metricas secundarias — diagnostico, nunca decisao

CPM, CTR, CPC, custo por inicio de checkout, taxa de pagina, frequencia: servem pra **explicar**
por que o CPA esta onde esta. Nao servem pra decidir sozinhas.

O erro classico: matar criativo com CTR baixo que estava vendendo dentro do alvo. CTR baixo com
CPA bom significa que o criativo filtra bem — traz menos gente e converte mais. Matar isso e
pagar pra piorar.

A hierarquia de decisao e sempre: **CPA/ROAS decide. Metrica secundaria explica.**

## Processo

1. Levante a receita bruta total e o numero de compradores do periodo mais longo confiavel
   (30 dias, se houver).
2. Subtraia taxas, reembolsos e custos diretos. Calcule o ARPU liquido.
3. Divida por 1,3. Esse e o CPA-alvo.
4. Derive alvos de etapa, se o funil tiver etapas.
5. Registre no `CLAUDE.md`: ARPU liquido, CPA-alvo, data do calculo, periodo de base.
6. Recalcule quando mudar preco, bump, upsell, taxa de reembolso ou mix de trafego.

## Armadilhas

- **Usar preco de face no lugar do ARPU.** Subestima o alvo e mata campanha boa.
- **Esquecer o bump e o upsell.** Mesmo efeito, pior em low ticket.
- **Incluir receita de backend futuro.** Voce financia aquisicao com dinheiro que talvez nao venha.
- **Nao descontar reembolso.** O ARPU aparente fica alto e o CPA-alvo vira armadilha.
- **Congelar o alvo.** ARPU muda. Alvo de tres meses atras nao vale.
- **Decidir por metrica secundaria.** Ver secao acima.

## Saida

```
Oferta:              [nome generico da oferta]
Periodo de base:     [datas]
Compradores:         [n]
Receita bruta:       [valor]
(-) taxas/reembolso: [valor]
ARPU liquido:        [valor]
CPA-alvo (÷1,3):     [valor]
Alvos de etapa:      [lista, se aplicavel]
Moeda de leitura:    [moeda do negocio]
Recalcular quando:   [gatilhos]
```

## Proximo passo

Com o alvo definido: `diagnostico-de-conta` pra classificar os objetos contra ele,
`matar-ou-escalar` pra decidir, e `relatorio-diario` pra acompanhar. Se o ARPU estiver baixo
demais pra sustentar qualquer CPA viavel, o problema e de oferta — va pra
`precificacao-lowticket`, `order-bump` e `upsell-downsell`.
