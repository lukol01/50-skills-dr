---
name: diagnostico-de-conta
description: Le a conta de anuncios e aponta onde a operacao esta travando, por etapa do funil e por nivel (campanha e anuncio). Use quando o usuario disser "a conta caiu", "nao estou vendendo", "onde esta o problema", "analisa minha conta", "o CPA subiu", ou pedir diagnostico antes de decidir o que pausar ou escalar.
---

# Diagnostico de Conta

Diagnostico nao e olhar o ROAS geral e dizer "esta ruim". E localizar **em qual etapa o dinheiro
para de andar** e em **qual objeto** dentro da conta isso acontece.

Duas perguntas, nessa ordem: **onde vaza** (etapa) e **quem vaza** (campanha/anuncio).

## Arvore de diagnostico por etapa

Percorra de cima pra baixo. A primeira etapa que quebra e a que voce trata — nao adianta
otimizar checkout se ninguem chega na pagina.

| # | Etapa | Metrica que denuncia | Sintoma de vazamento | Leitura |
|---|---|---|---|---|
| 1 | Entrega / impressao | CPM, impressoes, frequencia | CPM muito acima do proprio historico, ou entrega travada | Leilao caro, publico estreito, criativo penalizado, orcamento baixo demais |
| 2 | Impressao → clique | CTR (link), CPC | CTR abaixo do historico | Criativo nao para o scroll ou promessa nao interessa. Problema de HOOK |
| 3 | Clique → pagina | Cliques no link vs visualizacoes de pagina | Perda grande entre os dois | Pagina lenta, link errado, pixel nao dispara, trafego de baixa qualidade |
| 4 | Pagina → inicio de checkout | Taxa pagina → checkout | Chega gente e ninguem clica em comprar | Copy da pagina, oferta, preco, ausencia de prova. Problema de OFERTA |
| 5 | Checkout → compra | Taxa checkout → compra | Inicia checkout e nao finaliza | Friccao no checkout, meio de pagamento, frete/taxa surpresa, recusa de cartao |
| 6 | Compra → lucro | CPA vs CPA-alvo, ROAS | Vende mas nao fecha a conta | Preco/ARPU baixo demais pro custo de aquisicao |

Regra: **so trate uma etapa por vez, comecando pela mais alta que estiver quebrada.** Etapa baixa
costuma "consertar sozinha" quando a de cima e resolvida, porque o trafego que chega muda de
qualidade.

Para aprofundar cada etapa, use `funil-por-etapa`.

## A regra dos dois niveis

**Olhe nivel campanha E nivel anuncio. Sempre.**

Campanha boa no agregado pode ter dreno dentro. Uma campanha com ROAS 1,6 pode ser a media de um
anuncio com ROAS 3,0 carregando tres anuncios com ROAS 0. Se voce so olha o agregado, voce nao ve
o dinheiro sendo queimado — e pior, voce escala a campanha inteira e escala o dreno junto.

Ordem de leitura:
1. **Conta** — quanto entrou, quanto saiu, ROAS geral. So pra saber o tamanho do problema.
2. **Campanha** — separa o que vende do que nao vende.
3. **Conjunto** — so quando ha mais de um conjunto por campanha com segmentacoes diferentes.
4. **Anuncio** — onde as decisoes reais acontecem. Todo diagnostico termina aqui.

Nunca recomende acao com base so no nivel campanha.

## Classificacao de cada objeto

Todo anuncio e toda campanha recebe exatamente um rotulo:

| Rotulo | Criterio | Acao natural |
|---|---|---|
| **VENDE** | Gerou venda e o CPA esta dentro ou proximo do alvo | Manter. Candidato a escala |
| **DRENO** | Gasto relevante (>= 1x o CPA-alvo, na pratica >= 1,5x) e **zero** venda | Candidato a corte |
| **POUCO GASTO** | Gastou menos que o CPA-alvo. Ainda nao teve chance de vender | **Nao decidir.** Precisa maturar |

O rotulo "pouco gasto" existe pra impedir o erro mais comum da operacao: matar criativo que
gastou menos que um CPA e ainda nao teve nenhuma chance estatistica de converter. Zero venda com
gasto abaixo do CPA-alvo nao e informacao — e ausencia de informacao.

Um objeto que vende **com lucro** nunca entra na lista de corte, seja qual for o restante do
diagnostico. Ver `matar-ou-escalar`.

## Leitura de multiplos periodos — obrigatoria

**Nunca diagnostique com um periodo so.** Puxe sempre os cinco:

| Periodo | Para que serve |
|---|---|
| Hoje | Estado atual. Parcial, nao decide nada sozinho |
| Ontem | Ultimo dia fechado. Base da leitura de curto prazo |
| Ultimos 3 dias | **A tendencia.** E o periodo que mais decide |
| Ultimos 7 dias | Suaviza oscilacao de dia da semana |
| Todo o periodo (maximo) | O acumulado real. Diz se o objeto ja pagou o que custou |

O cruzamento entre eles e onde esta o diagnostico:

- **Lucrativa no maximo, caindo nos ultimos 3 dias** → esta morrendo. Nao escale. Investigue
  saturacao antes que vire prejuizo. Ver `autopsia-de-oferta`.
- **Ruim no maximo, boa nos ultimos 3 dias** → virou. Pode ser recuperacao real ou ruido. Confirme
  com mais um dia antes de agir.
- **Boa no maximo e boa nos 3 dias** → estavel. Candidata a escala.
- **Ruim nos dois** → decisao facil, e a unica situacao em que ela e facil.

Numero de um dia so engana por tres motivos: pagamento pendente que ainda vai confirmar, venda
atribuida com atraso, e oscilacao natural de leilao. Por isso 1 dia bom **nao** autoriza escala.

## Historico de alteracoes

Antes de concluir qualquer coisa, consulte o que foi mexido recentemente na conta. Queda que
comeca no dia seguinte a uma alteracao provavelmente e a alteracao, nao o mercado.

Regras:
- Alteracao com menos de 2-3 dias **ainda esta maturando**. Nao mexa de novo.
- Nunca mexa duas vezes seguidas no mesmo objeto sem esperar o resultado da primeira.
- Se o usuario nao tem historico registrado, recomende comecar a manter (ver `relatorio-diario`).

## Processo

1. Pergunte (ou leia do `CLAUDE.md`): qual conta, quais ofertas, moeda da conta e moeda do
   negocio, e o CPA-alvo de cada oferta.
2. Se nao houver CPA-alvo definido, **pare e rode `cpa-alvo` primeiro**. Sem alvo nao existe
   diagnostico, so opiniao.
3. Puxe os cinco periodos, nivel campanha e nivel anuncio.
4. Cruze com a venda real por ID de UTM (`utm-e-rastreio`). Nao confie so no numero da plataforma.
5. Classifique cada objeto: vende / dreno / pouco gasto.
6. Identifique a etapa do funil que quebrou.
7. Consulte o historico de alteracoes.
8. Entregue o diagnostico e as recomendacoes — **sem executar nada**.

## Saida

**Estado geral** — gasto, receita real, ROAS, por periodo.

**Tabela por objeto**: nome | ID | gasto | vendas | CPA | ROAS | rotulo | tendencia 3d

**Etapa que esta travando** — qual, com a metrica que sustenta a conclusao.

**Hipotese principal** — a causa mais provavel, e o que confirmaria ela.

**Recomendacoes ranqueadas** — por impacto, com o que cada uma deve mexer no numero.

**Nao mexer** — lista explicita do que esta dando lucro e deve ficar intacto.

## Armadilhas

- **Diagnosticar sem CPA-alvo.** Vira achismo.
- **Olhar so o agregado.** Esconde dreno.
- **Um periodo so.** Esconde tendencia.
- **Confiar so na conversao da plataforma.** Atribuicao infla. Cruze com venda real.
- **Matar por idade.** Anuncio velho que vende com lucro continua vendendo com lucro.
- **Diagnosticar sem olhar o que foi alterado.** Voce vai culpar o mercado pela sua propria mao.

## Proximo passo

Com o diagnostico pronto: `matar-ou-escalar` pra decidir objeto por objeto, `funil-por-etapa` se
o vazamento for de pagina/checkout, `autopsia-de-oferta` se a oferta inteira caiu, e
`relatorio-diario` pra transformar isso em rotina.
