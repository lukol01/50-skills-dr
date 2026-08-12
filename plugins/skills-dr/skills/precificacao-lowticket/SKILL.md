---
name: precificacao-lowticket
description: Define preco de low ticket, ARPU liquido, CPA-alvo, margem e ponto de equilibrio. Use quando o usuario perguntar "quanto cobrar", "qual preco colocar", "qual meu CPA maximo", "estou pagando caro pela venda", "esse ROAS ta bom", "quanto posso gastar por venda", ou quando precisar decidir escalar, manter ou pausar uma campanha pelo numero.
---

# Precificacao de Low Ticket

Preco em low ticket nao e uma escolha de posicionamento. E uma **restricao matematica**: o preco
define quanto voce pode pagar por venda, e quanto voce pode pagar por venda define se a operacao
escala ou morre.

Antes de qualquer coisa, leia o `CLAUDE.md` do projeto pra saber ticket atual, taxas da
plataforma e se ja existe bump/upsell. Se nao existir, rode `contexto-da-oferta` antes.

## O erro que quebra operacao

Quase todo mundo calcula CPA-alvo contra o **preco de face** do produto. Isso e errado por dois
lados ao mesmo tempo:

- O preco de face **superestima** a receita: taxa de plataforma, gateway, antecipacao e reembolso
  comem uma fatia antes de o dinheiro chegar.
- O preco de face **subestima** a receita: quem compra bump e upsell paga mais que o preco de
  face, e isso entra na media.

O numero certo nao e o preco. E o **ARPU liquido**.

## Passo 1 — Calcular o ARPU liquido

> **ARPU liquido = receita liquida total / numero de compradores**

E a receita media que cada comprador deixa no caixa, ja descontadas as taxas e ja somando bump e
upsell. Nao e o preco do produto.

### Calculo passo a passo

```
1. Receita bruta do principal   = preco de face x compradores
2. Receita bruta do bump        = preco do bump x compradores x taxa de aceite do bump
3. Receita bruta do upsell 1    = preco do upsell x compradores x taxa de aceite
4. Receita bruta do upsell 2/downsell  (mesma logica)
5. RECEITA BRUTA TOTAL          = 1+2+3+4
6. (-) taxa de plataforma/gateway sobre o total
7. (-) custo de antecipacao, se voce antecipa recebiveis
8. (-) reembolso e chargeback estimados (% da receita)
9. (-) custo variavel de entrega, se houver (frete, brinde, licenca por usuario)
10. RECEITA LIQUIDA TOTAL       = 5 - 6 - 7 - 8 - 9

ARPU liquido = RECEITA LIQUIDA TOTAL / compradores
```

Exemplo ilustrativo (numeros de exemplo, nao benchmark):

```
100 compradores
Principal R$ 27                        -> R$ 2.700
Bump R$ 12, aceite 30%                 -> R$   360
Upsell R$ 47, aceite 12%               -> R$   564
Bruto                                     R$ 3.624
(-) taxas 9%                           -> R$  -326
(-) reembolso 5% da receita            -> R$  -181
Liquido                                   R$ 3.117

ARPU liquido = 3.117 / 100 = R$ 31,17
```

Repare: o preco de face era R$ 27, o ARPU liquido ficou R$ 31,17. Sem bump e upsell, o mesmo
produto teria ARPU liquido de ~R$ 23. **Bump e upsell nao sao extra — eles sao o que define o
seu teto de CPA.**

### Quando ainda nao ha dados

Sem historico, estime com premissas conservadoras (piso da faixa de aceite, nunca reembolso zero)
e marque como estimativa. Depois de ~100 compradores, recalcule com dado real. Nunca escale com
CPA-alvo baseado em estimativa otimista.

## Passo 2 — CPA-alvo

> **CPA-alvo = ARPU liquido / 1,3**

O 1,3 e o ROAS minimo aceitavel. Empatar no ARPU (pagar de CPA exatamente o que o comprador
deixa) e ROAS 1,0 — isso **nao serve**. ROAS 1,0 significa trabalhar de graca e ainda absorver
reembolso tardio, variacao de aceite, sazonalidade e erro de medicao. A margem entre 1,0 e 1,3 e
o que paga a operacao e o que absorve o erro.

Do exemplo acima:

```
ARPU liquido R$ 31,17
CPA-alvo = 31,17 / 1,3 = R$ 23,98
```

Ou seja: pagar mais de ~R$ 24 por venda naquela oferta e prejuizo estrutural, mesmo com "venda
acontecendo".

## Passo 3 — Faixas de ROAS e o que fazer em cada uma

O ROAS observado nao e nota. E **instrucao de acao**:

| ROAS observado | Leitura | Acao |
|---|---|---|
| >= 1,5 | Folga real de margem | Pode ser agressivo: subir orcamento, abrir novos publicos, testar criativo novo com verba maior |
| 1,3 a 1,5 | Saudavel | Manter. Ajuste fino, sem movimento brusco |
| Perto de 1,3 (por cima) | No limite | Postura conservadora: nao sobe verba, corta o que puxa a media pra baixo |
| < 1,3 | Abaixo do minimo | Aparar (cortar anuncio/conjunto/publico pior) ou pausar |

Regra de decisao: **nao mexa em campanha lucrativa por impulso**. Acima de 1,5 o movimento e
escalar, nao "otimizar". Abaixo de 1,3, apare o pior antes de matar tudo — muitas vezes um unico
anuncio ou publico esta puxando a media.

Avalie em mais de uma janela (dia, 7 dias, desde o inicio). Um dia ruim nao decide nada; 7 dias
abaixo de 1,3 decide.

## Passo 4 — Ponto de equilibrio

```
Ponto de equilibrio (vendas/dia) = custo fixo diario / (ARPU liquido - CPA medio)
```

Custo fixo diario = ferramentas, plataforma, editor, trafego gestao, tudo dividido por 30. Se o
denominador for zero ou negativo, nao existe ponto de equilibrio: a oferta perde dinheiro em
qualquer volume, e escalar so acelera o prejuizo.

## Faixa de ticket — tabela de decisao

| Faixa | Perfil de oferta | Efeito no funil |
|---|---|---|
| R$ 9 a R$ 19 | Isca dura, entrega unica, promessa estreita | Volume alto, ARPU muito dependente de bump/upsell, CPA-alvo apertadissimo. So funciona com esteira montada |
| R$ 20 a R$ 39 | Produto de solucao unica bem delimitada | Faixa mais comum de low ticket. Equilibra volume e margem |
| R$ 40 a R$ 69 | Produto com stack de bonus e mais entregaveis | Menos volume, CPA-alvo mais folgado, exige mais copy e mais prova |
| R$ 70 a R$ 100 | Mini-curso ou kit robusto | Fronteira do low ticket. Ja exige pagina longa/VSL e quebra de objecao mais pesada |

Subir de faixa aumenta o CPA-alvo mas derruba conversao de pagina. O ganho so e real se a
conversao cair menos, proporcionalmente, do que o ticket sobe.

## Impacto de taxa e parcelamento na margem

Dois vazamentos silenciosos:

**Taxa de plataforma/gateway** — em low ticket ela pesa mais do que parece, porque muitas
plataformas cobram percentual **mais** valor fixo por transacao. Um fixo de R$ 1,50 num produto
de R$ 19 e quase 8% sozinho. Sempre calcule a taxa efetiva:

```
taxa efetiva % = (percentual x preco + valor fixo) / preco
```

**Parcelamento** — parcelar aumenta conversao e reduz caixa imediato. Se voce antecipa
recebiveis, a antecipacao tem custo e ele entra na conta do ARPU liquido. Se nao antecipa, o
dinheiro demora a voltar pro trafego e voce escala mais devagar mesmo com ROAS bom. Em low
ticket, o parcelamento em muitas vezes raramente compensa: o valor da parcela vira irrisorio e o
custo de antecipacao come a margem.

**Pix vs cartao** — mix de pagamento muda o ARPU liquido porque as taxas diferem. Se o mix muda
(campanha nova traz mais pix), o ARPU liquido muda junto. Recalcule.

## Como testar faixas de preco

1. **Fixe tudo o resto.** Mesma pagina, copy, criativo e estrutura de campanha.
2. **Uma faixa por vez**, em janelas comparaveis (mesmos dias da semana, mesma duracao).
3. **Compare por ARPU liquido, nao por conversao.** Preco menor quase sempre converte mais e
   gera ARPU menor. A pergunta e qual combinacao gera mais lucro por real gasto.
4. **Volume minimo:** ~100 compradores por faixa. Abaixo disso e ruido.
5. **Recalcule o CPA-alvo de cada faixa** e veja se o leilao entrega aquele CPA. Preco com
   CPA-alvo lindo e inatingivel nao serve.
6. **Teste a estrutura tambem:** preco unico vs De/Por, valor quebrado (R$ 27 vs R$ 29), a vista
   vs parcelado em destaque.

## Metricas secundarias — diagnostico, nunca decisao

Estas metricas dizem **onde** esta o problema. Elas nunca decidem sozinhas se a campanha fica ou
sai. Quem decide e o ROAS contra o CPA-alvo.

| Metrica | O que indica quando esta ruim |
|---|---|
| CTR baixo | Criativo/hook fraco. Problema esta antes da pagina — rode `banco-de-angulos` |
| Custo por visualizacao de pagina alto | Trafego caro ou publico errado, mesmo com CTR ok |
| Custo por inicio de checkout alto como % do ticket | Pagina nao esta vendendo. Copy, oferta ou prova fracas |
| Muito checkout iniciado, pouca compra | Atrito no checkout: preco, forma de pagamento, confianca. Ver `garantia-e-risco` |

Use "% do ticket" e nao valor absoluto, senao a leitura nao se compara entre faixas de preco.

## Armadilhas

**Usar preco de face como base do CPA-alvo** — o erro mais comum e o mais caro.

**Contar bump/upsell que ainda nao existe** — se a esteira nao esta no ar, o ARPU e o do
principal. Nao antecipe receita futura.

**Ignorar reembolso** — reembolso chega atrasado. Uma campanha "lucrativa" no dia 3 pode virar
prejuizo no dia 20. Sempre subtraia a estimativa de reembolso do ARPU.

**Justificar ROAS baixo com LTV projetado** — armadilha grave. Ver `backend-ltv`: o front precisa
se pagar sozinho.

**Comparar ROAS entre ofertas com estruturas diferentes** — oferta com esteira e oferta sem
esteira nao tem o mesmo ROAS minimo viavel.

**Mudar preco e criativo na mesma semana** — voce perde a leitura das duas coisas.

## Saida

Entregue sempre nesta forma:

```
ARPU LIQUIDO
  Composicao: principal / bump / upsell / downsell
  Deducoes: taxa efetiva, antecipacao, reembolso, custo variavel
  ARPU liquido: R$ __
  Base: dado real (n=__) ou estimativa

CPA-ALVO
  CPA-alvo = ARPU liquido / 1,3 = R$ __
  Teto absoluto (ROAS 1,0, so referencia): R$ __

FAIXAS DE ACAO
  Escalar acima de ROAS 1,5  -> CPA abaixo de R$ __
  Manter 1,3 a 1,5           -> CPA entre R$ __ e R$ __
  Aparar/pausar abaixo de 1,3-> CPA acima de R$ __

PONTO DE EQUILIBRIO
  __ vendas/dia

RECOMENDACAO
  Faixa de ticket sugerida e por que
  O que testar primeiro
  O que falta pra melhorar o ARPU (bump? upsell? taxa?)
```

## Proximo passo

Se o ARPU liquido esta baixo demais pro CPA que o leilao entrega, o caminho **nao** e baixar o
preco — e aumentar o ARPU. Nessa ordem:

1. `order-bump` — o ganho mais rapido de ARPU, sem custo de trafego
2. `upsell-downsell` — o segundo maior ganho, principalmente o upsell 1
3. `arquitetura-oferta` — se o problema e valor percebido, nao preco
4. `garantia-e-risco` — se a perda esta no checkout iniciado que nao converte
5. `backend-ltv` — depois que o front ja se paga, nunca antes
