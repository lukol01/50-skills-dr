---
name: utm-e-rastreio
description: Padroniza a UTM com ID alem do nome e monta a reconciliacao entre o gasto da plataforma e a venda real do checkout, cruzando sempre por ID. Use quando o usuario disser "os numeros nao batem", "a plataforma diz X e o checkout diz Y", "como rastrear a venda", "montar UTM", "de onde veio essa venda", ou quando renomear campanhas.
---

# UTM e Rastreio

O numero de vendas da plataforma de anuncios e o numero de vendas do checkout **nunca vao bater**.
O objetivo desta skill nao e faze-los baterem — e ter uma fonte confiavel de verdade (o checkout)
e conseguir atribuir cada venda dela ao anuncio certo.

Sem isso, toda decisao de `matar-ou-escalar` e tomada em cima de numero inflado.

## O template

```
utm_source=FB
&utm_campaign={{campaign.name}}|{{campaign.id}}
&utm_medium={{adset.name}}|{{adset.id}}
&utm_content={{ad.name}}|{{ad.id}}
&utm_term={{placement}}
```

Vai numa linha unica no campo de parametros de URL do anuncio, identico em **todos** os anuncios
da conta. Sem excecao, sem variacao por campanha.

| Parametro | Conteudo | Para que serve |
|---|---|---|
| `utm_source` | fonte fixa | Separar a plataforma de anuncios de outras origens |
| `utm_campaign` | nome + ID da campanha | Agregar por oferta/fase |
| `utm_medium` | nome + ID do conjunto | Ler publico/segmentacao |
| `utm_content` | nome + ID do anuncio | **A unidade de decisao.** E aqui que se decide |
| `utm_term` | posicionamento | Diagnostico de formato (feed x story x reels) |

O separador `|` entre nome e ID e uma escolha: e legivel na URL, sobrevive ao encoding e da pra
partir com um split simples na hora de processar. Qualquer separador serve, desde que seja o
mesmo em toda a conta.

## A regra critica: cruze por ID, nunca por nome

> **A UTM congela o nome da primeira publicacao.**

Quando o anuncio e publicado, o valor de `{{ad.name}}` e resolvido e gravado. Se voce renomear o
anuncio no gerenciador depois, **as vendas ja registradas continuam com o nome antigo** — e
dependendo de como a plataforma resolve as macros, vendas novas podem continuar chegando com o
nome antigo tambem.

Consequencia direta: **cruzar por nome quebra silenciosamente.** Voce renomeia tres campanhas pra
arrumar a nomenclatura, e no dia seguinte 40% da receita aparece como "nao atribuida", ou pior,
atribuida ao objeto errado. E ninguem percebe, porque o relatorio continua gerando.

**O ID nunca muda.** Ele e imutavel pela vida inteira do objeto. Por isso ele entra junto do nome,
e por isso todo `JOIN` da reconciliacao usa ele.

Regras derivadas:
- Todo cruzamento entre gasto e venda usa **ID**.
- O **nome** serve so pra legibilidade humana no relatorio.
- Renomear e cosmetico e **seguro** — desde que voce cruze por ID.
- Nunca recrie campanha lucrativa pra "arrumar o nome". Ver `matar-ou-escalar`.
- Se o relatorio depende do nome, ele esta errado. Conserte o relatorio, nao os nomes.

## Por que nao confiar so na conversao da plataforma

A plataforma superestima. Tres causas estruturais, nao bug:

**Atribuicao.** Ela atribui a venda a si mesma sempre que houve um contato dentro da janela,
mesmo que a compra tenha vindo de outro caminho. Se o lead viu o anuncio e comprou depois de
buscar a marca no Google, a plataforma conta como venda dela.

**Janela.** Com 7 dias de clique e 1 dia de visualizacao, uma venda de hoje pode ser creditada a
um anuncio de seis dias atras. Isso desloca a receita no tempo e faz o dia de hoje parecer pior
(ou melhor) do que foi.

**Deduplicacao.** Pixel de navegador e API de conversao podem contar o mesmo evento duas vezes
quando a deduplicacao nao esta correta. Duplicidade infla a receita e infla o ROAS reportado.

Alem disso, a plataforma nao sabe o que aconteceu depois: reembolso, chargeback, pix gerado e nao
pago, cartao recusado. Ela conta a conversao no momento do evento; o checkout conta o dinheiro que
entrou.

**Regra: o checkout e a fonte de verdade da receita. A plataforma e a fonte de verdade do gasto.**
A reconciliacao cruza as duas.

Isso nao significa desligar a conversao da plataforma — ela precisa continuar recebendo o evento
pra otimizar a entrega. Significa nao **decidir** por ela.

## Montando a reconciliacao

Duas fontes, um cruzamento.

**Fonte A — gasto (plataforma de anuncios)**
Por dia, por anuncio: `data`, `campaign_id`, `adset_id`, `ad_id`, nomes, `gasto`, `impressoes`,
`cliques`, e a conversao reportada (so pra comparar).

**Fonte B — receita (checkout)**
Por venda: `data`, `valor liquido`, `status do pagamento`, e a UTM gravada no pedido.

**Processamento da fonte B:** quebre cada campo de UTM no separador e extraia o ID.

```
utm_content = "CRIATIVO-01|120210000000000000"
                    ↓ split no "|"
ad_name_utm = "CRIATIVO-01"       (so pra exibir)
ad_id       = "120210000000000000" (a chave do JOIN)
```

**Cruzamento:** `A.ad_id = B.ad_id`, agrupando por dia.

**Resultado:** gasto real (plataforma) x receita real (checkout), por anuncio, por dia.

Filtros obrigatorios na fonte B antes de somar:
- So pagamento **confirmado**. Pix gerado nao e receita (e caso de `recuperacao-de-venda`).
- Reembolso e chargeback **subtraem**, na data original da venda.
- Use valor **liquido** de taxa — e o que alimenta o ARPU em `cpa-alvo`.

## O que fazer quando os numeros divergem

Divergencia e normal. O tamanho e a direcao dela e que diagnosticam.

| Sintoma | Causa provavel | O que fazer |
|---|---|---|
| Plataforma reporta mais vendas que o checkout | Atribuicao larga, janela de visualizacao, evento duplicado | Normal ate certo ponto. Confira deduplicacao. Decida pelo checkout |
| Venda no checkout **sem nenhuma UTM** | Trafego direto, organico, indicacao, ou link compartilhado sem parametros | Se for pouco, aceite como "nao atribuido". Se for muito, o link do anuncio esta perdendo os parametros |
| Venda com UTM de campanha que nao existe mais | Comportamento normal do congelamento de nome | Cruze por ID. O ID ainda resolve |
| UTM chega truncada ou com nome errado | Redirecionamento na LP descartando query string | Corrija o redirecionamento pra preservar os parametros |
| Perda que **comeca numa data especifica** | Alguem alterou o link, o template de UTM ou trocou de pagina | Olhe o historico de alteracoes daquela data |
| Volume de "nao atribuido" crescendo devagar | Bloqueadores, navegador restringindo, app in-app abrindo sem parametros | Estruturalmente irreduzivel. Estime a proporcao e aplique consistente |

**Regra de ouro da divergencia:** decida com a fonte mais conservadora (o checkout). Se a
plataforma diz ROAS 2,1 e o checkout diz 1,2, voce esta abaixo do piso — e escalar ali queima
dinheiro.

**Nunca "corrija" a receita real pra cima** pra justificar uma campanha. Se a atribuicao esta
perdendo venda de verdade, conserte o rastreio; nao invente multiplicador.

## Checklist de implantacao

- [ ] Template de UTM identico em todos os anuncios da conta
- [ ] ID presente em campanha, conjunto e anuncio
- [ ] Anuncio publicado, link clicado, parametros chegando intactos na URL final
- [ ] Redirecionamentos da LP preservam a query string
- [ ] Checkout **grava e persiste** a UTM no pedido (nao so na sessao)
- [ ] Pedido guarda a UTM mesmo quando o cliente volta depois pra pagar
- [ ] Reconciliacao roda por ID, nao por nome
- [ ] Reembolso e chargeback abatidos
- [ ] Proporcao de "nao atribuido" monitorada como metrica de saude

Item mais esquecido: **persistir a UTM no pedido**. Se o checkout so guarda em sessao, todo pix
pago no dia seguinte perde a atribuicao — e pix e uma fatia grande do volume em low ticket.

## Saida

**Tabela reconciliada** — anuncio | ID | gasto | receita real | CPA real | ROAS real | conversao
reportada pela plataforma | divergencia %

**Nao atribuido** — valor e percentual da receita sem UTM valida.

**Alertas** — quedas de atribuicao com data de inicio, campos truncados, IDs orfaos.

## Proximo passo

Com a reconciliacao pronta: `cpa-alvo` (o ARPU sai daqui), `diagnostico-de-conta`,
`matar-ou-escalar` e `relatorio-diario`, que consome esta tabela todo dia. Para configurar a UTM
na subida: `estrutura-campanha`.
