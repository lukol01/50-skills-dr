---
name: diagnostico-dr
description: Diagnostica a operacao de resposta direta, identifica o gargalo real (nao o sintoma) e devolve um plano de acao encadeando as skills do pack na ordem certa. Use quando o usuario nao souber por onde comecar, disser "nao sei o que fazer", "minha oferta caiu", "vou lancar uma oferta nova", "o que eu faco essa semana", "onde esta o problema", ou quando pedir ajuda de forma ampla sem especificar a tarefa.
---

# Diagnostico de Operacao

Esta skill nao escreve copy, nao sobe campanha e nao gera criativo. Ela faz uma coisa:
**descobre onde esta o problema real** e diz em que ordem atacar.

Existe porque o gargalo quase nunca esta onde a pessoa acha que esta. Quem acha que o problema
e a copy costuma ter problema de oferta. Quem acha que e criativo costuma ter problema de
publico. E quem tem 50 skills disponiveis e nao sabe qual usar acaba usando tres.

## Regra de ouro

> Nao trate sintoma. Encontre o vazamento mais alto no funil e resolva ele primeiro.

Otimizar checkout quando o CTR esta em 0,4% e desperdicio. O topo contamina tudo abaixo dele.

## Passo 1 — Card de diagnostico

Sempre comece levantando o estado da operacao. Pergunte em bloco, nao uma pergunta por vez.
Se o `CLAUDE.md` do projeto existir, leia primeiro e preencha o que ja estiver la.

```
## Card de diagnostico

Estagio:        [oferta nova / validando / escalando / caindo / travada]
Produto:        [o que vende]
Ticket:         [preco de face]
ARPU liquido:   [receita media por comprador, liquida, com bump e upsell]
Funil:          [criativo -> ? -> ? -> checkout]

Numeros (ultimos 7 dias):
  Investimento:
  Faturamento:
  Vendas:
  CPA atual:
  CPA-alvo:            [= ARPU liquido / 1,3]
  ROAS:
  CTR:
  Custo por visualizacao de pagina:
  Custo por inicio de checkout:

O que ja tentou:
O que mudou recentemente:
```

Campos que o usuario nao souber: marque `PENDENTE`. Se faltarem numeros demais, o diagnostico
vira chute — nesse caso, diga isso claramente e priorize instrumentar antes de decidir.

## Passo 2 — Localizar o vazamento

Percorra o funil de cima pra baixo. Pare no **primeiro** ponto que estiver fora do padrao da
propria operacao.

| Etapa | Sinal de vazamento | Gargalo provavel |
|---|---|---|
| Impressao para clique | CTR baixo, CPM subindo | Criativo, angulo, publico |
| Clique para pagina | Custo por visualizacao alto | Velocidade da pagina, congruencia anuncio-pagina |
| Pagina para VSL/quiz | Sai nos primeiros segundos | Lead, promessa, nivel de consciencia errado |
| VSL para checkout | Assiste e nao clica | Oferta, prova, quebra de objecao |
| Checkout para compra | Inicia e nao paga | Preco, atrito, meio de pagamento, confianca |
| Compra para ARPU | ARPU baixo demais | Falta bump e upsell |

**A comparacao valida e contra o proprio historico da operacao**, nao contra numero de mercado.
Referencia de nicho varia demais por ticket, fonte de trafego e formato pra servir de regua.

Quando nao ha historico, use a regra da queda relativa: a etapa que mais perde em relacao a
anterior e a suspeita principal.

## Passo 3 — Distinguir sintoma de causa

Antes de recomendar, aplique estes filtros. Eles evitam o erro mais caro do diagnostico:

**Caiu de repente ou vinha caindo?**
Queda subita aponta para algo que mudou (criativo novo, alteracao de configuracao, mudanca na
pagina, problema de rastreio). Queda gradual aponta para saturacao ou mercado.

**Caiu so pra voce ou pro nicho todo?**
Se os concorrentes tambem sumiram ou trocaram de angulo, e mercado. Rode
`espionagem-biblioteca` pra checar antes de refazer sua oferta a toa.

**O rastreio esta certo?**
Antes de concluir que a oferta morreu, confirme que a venda esta sendo atribuida. Muita "queda"
e falha de UTM ou de pixel. Rode `utm-e-rastreio`.

**Ha volume suficiente pra concluir?**
Decisao com poucos dados nao e diagnostico, e superstição. Se o volume for baixo, a
recomendacao correta e coletar mais dados, nao mudar tudo.

## Passo 4 — Devolver o plano

Formato de saida obrigatorio: gargalo nomeado, evidencia, e sequencia numerada de skills com o
porque de cada uma.

```
GARGALO: [nome do gargalo]
EVIDENCIA: [o numero que sustenta o diagnostico]
NAO E: [o que a pessoa achava que era, e por que nao e]

Plano:
1. `skill` — [o que resolve e por que vem primeiro]
2. `skill` — [depende do passo 1 porque...]
3. `skill` — [so faz sentido depois que 2 estiver validado]

Comeco pelo passo 1?
```

Sempre termine oferecendo executar o primeiro passo. O plano so vale se virar acao.

## Roteiros por situacao

### "Vou lancar uma oferta nova"
```
1. contexto-da-oferta      cria o CLAUDE.md; sem isso tudo sai generico
2. pesquisa-avatar         dores em linguagem nativa
3. mapa-concorrentes       onde tem espaco
4. mecanismo-unico         o "como" diferenciado
5. big-idea                a ideia que amarra tudo
6. arquitetura-oferta      stack, bonus, garantia
7. precificacao-lowticket  ticket e CPA-alvo antes de gastar
8. vsl-longa ou mini-vsl   a copy
9. estrutura-campanha      sobe o trafego
```

### "Minha oferta caiu de ROAS"
```
1. utm-e-rastreio          confirma que a queda e real, nao de medicao
2. autopsia-de-oferta      isola: criativo, pagina, oferta ou mercado
3. [a skill que a autopsia apontar]
```
Nao pule o passo 1. Uma parte relevante das "quedas" e falha de atribuicao.

### "CTR caindo, CPM subindo"
```
1. banco-de-angulos        provavel que seus criativos ocupem 2 angulos
2. hooks                   30 hooks nos angulos novos
3. iterar-vencedor         quando algum bater, extrai variacoes
```

### "Tenho trafego, ninguem compra"
```
1. funil-por-etapa         localiza a etapa exata do vazamento
2. nivel-consciencia       checa se a copy fala com quem chega
3. [pagina-de-vendas / arquitetura-oferta / quebra-de-objecao conforme a etapa]
```

### "Tenho VSL pronta, nao sei se presta"
```
1. revisao-de-copy         diagnostico estrutural antes de frase
2. quebra-de-objecao       o que ficou sem tratamento
3. prova-e-credibilidade   quase sempre e o que falta
```

### "Vendo bem, quero escalar"
```
1. cpa-alvo                confirma a regua antes de aumentar gasto
2. matar-ou-escalar        o que segura escala e o que nao
3. escala-horizontal       largura, sem quebrar o que funciona
4. upsell-downsell         sobe o ARPU e afrouxa o CPA-alvo
```

### "Nao sei o que fazer essa semana"
```
1. diagnostico-de-conta    le a operacao
2. plano-de-teste          matriz por prioridade de impacto
```

### "ARPU baixo, CPA aperta"
```
1. order-bump              alavanca mais rapida de ARPU
2. upsell-downsell         a segunda
3. cpa-alvo                recalcula a regua com o ARPU novo
```

## Indice das skills do pack

**Entrada:** contexto-da-oferta, diagnostico-dr

**Pesquisa:** pesquisa-avatar, espionagem-biblioteca, engenharia-reversa-vsl, modelagem-mcai,
linguagem-de-mercado, nivel-consciencia, banco-de-angulos, mapa-concorrentes

**Oferta:** big-idea, mecanismo-unico, arquitetura-oferta, precificacao-lowticket, order-bump,
upsell-downsell, garantia-e-risco, nome-de-produto, backend-ltv

**Copy:** vsl-longa, mini-vsl, quiz-funnel, advertorial, pagina-de-vendas, headlines,
leads-de-copy, prova-e-credibilidade, quebra-de-objecao, fechamento-e-cta, copy-de-checkout,
revisao-de-copy

**Criativo:** hooks, copy-de-anuncio, roteiro-ugc, criativo-estatico, iterar-vencedor,
angulo-por-temperatura, compliance-criativo, briefing-editor, edicao-de-video

**Trafego:** estrutura-campanha, diagnostico-de-conta, cpa-alvo, matar-ou-escalar,
plano-de-teste, escala-horizontal, utm-e-rastreio

**Operacao:** autopsia-de-oferta, funil-por-etapa, relatorio-diario, recuperacao-de-venda

## Armadilhas do diagnostico

**Recomendar tudo.** Plano de 9 passos nao e executado. Entregue 3, no maximo 4. O resto vem
depois que os primeiros rodarem.

**Aceitar o autodiagnostico do usuario.** Quando alguem chega dizendo "preciso melhorar minha
copy", verifique antes de concordar. Metade das vezes a copy esta boa e a oferta e que nao se
sustenta.

**Diagnosticar sem numero.** Sem dado, o honesto e dizer que falta instrumentacao e ajudar a
montar isso — nao produzir um plano bonito baseado em nada.

**Ignorar o que mudou recentemente.** A causa de uma queda subita quase sempre e a ultima
alteracao feita. Pergunte sempre.
