---
name: backend-ltv
description: Mapeia o que vender depois do front, em que sequencia e com que timing, e calcula LTV com seguranca. Use quando o usuario pedir "backend", "LTV", "o que vender depois", "esteira de produtos", "produto de ticket alto", "recorrencia", "aproveitar a base de compradores", ou quando ja houver base de clientes do front sem oferta seguinte.
---

# Backend e LTV

> **O front paga a aquisicao. O backend faz a margem.**

Em low ticket, o produto de entrada raramente e um negocio sozinho. Ele e um **mecanismo de
aquisicao de clientes com custo controlado**. O lucro real da operacao mora no que voce vende
pra quem ja comprou — porque ali o custo de aquisicao ja foi pago.

Leia o `CLAUDE.md` do projeto pra saber front atual, esteira imediata, base de compradores e
capacidade de entrega antes de desenhar.

## O aviso que vem antes de tudo

> **Nunca use LTV projetado pra justificar prejuizo no front.**

Esta e a armadilha que quebra mais operacao de low ticket do que qualquer erro de copy. O
raciocinio parece racional: "meu front da ROAS 1,0, mas o cliente vale R$ 300 no ano, entao posso
pagar caro pela venda".

Por que isso quebra:

- **Caixa.** O CPA sai hoje; o backend entra em 60, 90, 180 dias. Voce financia meses de
  aquisicao com dinheiro que ainda nao existe. Operacao morre por caixa, nao por margem teorica.
- **O LTV projetado quase nunca se realiza.** Ele e estimado com a base pequena, no periodo bom,
  com a taxa de conversao do primeiro lote de compradores — que sao os mais quentes que voce vai
  ter.
- **Escala derruba a qualidade do comprador.** O comprador do dia 200, vindo de publico frio e
  campanha escalada, converte menos no backend que o do dia 10. O LTV cai justamente quando o
  volume sobe.
- **Reembolso e chargeback batem primeiro.** Eles chegam antes do backend.
- **Voce fica refem.** Se o backend atrasar, falhar ou tiver menos aceite que o previsto, a
  operacao inteira ja esta comprometida.

**Regra dura: o front (principal + bump + esteira imediata) tem que se pagar sozinho.** ROAS
minimo de 1,3 sobre o ARPU liquido do front, calculado em `precificacao-lowticket`. Backend e a
**segunda etapa** — nao e muleta pra front que nao fecha conta.

Quando o backend pode entrar na conta de aquisicao: so depois de voce ter **dado historico real**
de coorte (nao projecao), com pelo menos alguns meses de maturacao, e ainda assim como folga
adicional — nunca como o que fecha a conta.

## Mapear pelo proximo problema

O erro classico de backend e vender "o mesmo assunto, mais caro". O backend certo se descobre
perguntando:

> **Quando o front resolver o primeiro problema, qual e o proximo problema que aparece?**

Todo resultado cria um proximo obstaculo. Esse obstaculo e o seu backend.

### O mapa dos 4 saltos

Escreva a jornada em quatro estagios e liste o problema de cada um:

```
ESTAGIO 0 — Antes do front
  Problema: [o que trouxe a pessoa]           -> resolvido pelo FRONT

ESTAGIO 1 — Aplicou o front, funcionou parcialmente
  Problema: [o que trava agora]               -> BACKEND 1
  Tipico: "entendi mas nao consigo executar", "funcionou e parei"

ESTAGIO 2 — Executou e teve resultado inicial
  Problema: [o que impede o proximo nivel]    -> BACKEND 2
  Tipico: "quero mais volume/velocidade", "quero fazer certo"

ESTAGIO 3 — Resultado consolidado
  Problema: [o que mantem o resultado]        -> BACKEND 3
  Tipico: "quero manter", "quero pertencer", "quero evoluir"
```

Se voce nao consegue nomear o problema do estagio 1, voce ainda nao conhece o seu comprador o
suficiente pra montar backend — rode `pesquisa-avatar` primeiro, com foco em quem **ja comprou**,
nao em lead.

Fonte primaria: converse com compradores do front. As perguntas que eles mandam no suporte sao o
briefing do backend, de graca.

## Tipos de backend

| Tipo | O que e | Resolve | Ticket tipico | Custo de entrega |
|---|---|---|---|---|
| **Aprofundamento** | O metodo completo, o nivel avancado, o caso especifico | "Quero mais / quero o completo" | Medio | Baixo |
| **Ferramenta** | Software, planilha avancada, template system, IA | "Quero fazer mais rapido" | Baixo a medio, cabe recorrencia | Medio (manutencao) |
| **Acompanhamento** | Mentoria, consultoria, revisao, grupo com contato direto | "Nao consigo executar sozinho" | Alto | Alto (seu tempo) |
| **Comunidade** | Grupo, area de membros ativa, encontros | "Quero pertencer / nao quero parar" | Baixo recorrente | Medio (moderacao) |
| **Recorrencia** | Assinatura de conteudo/atualizacao/servico continuo | "Quero manter e evoluir" | Baixo mensal, LTV alto | Medio (entrega continua) |

### Como escolher o primeiro backend

Ordene por **(demanda evidente) / (custo de entrega)**:

1. Escolha o problema do **estagio 1**, nao o do estagio 3. E o que mais gente tem.
2. Prefira o tipo com **menor custo de entrega** que resolva aquele problema. Backend de
   acompanhamento vende bem e quebra a operacao se voce vender demais.
3. Nao lance recorrencia como primeiro backend. Recorrencia exige entrega continua e retencao —
   e uma operacao inteira nova. Ver `churn-prevention` se ja existir.
4. Valide antes de produzir: ofereca pra base e veja se compra **antes** de gravar tudo.

## Timing por tipo

O timing errado mata backend bom. A regra geral: **quanto maior o ticket, mais tempo de relacao
o backend exige antes de ser oferecido.**

| Tipo de backend | Timing | Por que |
|---|---|---|
| Aprofundamento | 7 a 21 dias apos a compra do front | Tempo de o comprador consumir e sentir a limitacao |
| Ferramenta | 3 a 14 dias | Se aplica cedo; quanto antes, mais uso |
| Comunidade | 14 a 30 dias | Precisa ja ter identidade com o metodo |
| Acompanhamento | 30 a 60 dias, ou por convite | Ticket alto exige confianca construida |
| Recorrencia | Apos primeiro resultado, ou como continuidade natural do fim do front | Vende manutencao, nao inicio |

Excecao: o que e oferecido **na esteira imediata** (mesma sessao da compra) nao e backend, e
esteira — regras diferentes, ver `upsell-downsell`. Backend e o que acontece **depois que a
pessoa sai** e volta.

Nao ofereca backend antes de o comprador ter tido a primeira experiencia de valor com o front. Se
ele ainda nao abriu o produto, a oferta seguinte soa como cobranca.

## Sinais de que o cliente esta pronto

Nao ofereca por calendario apenas. Combine tempo com **sinal de comportamento**:

**Sinais fortes (ofereca):**
- Consumiu a maior parte do front (progresso na area de membros)
- Respondeu e-mail, mandou mensagem, perguntou "e depois disso?"
- Relatou resultado inicial, mesmo pequeno
- Comprou o bump ou o upsell — comprador que compra de novo compra de novo
- Perguntou algo que o front nao cobre (a pergunta E o backend)
- Passou do prazo de garantia sem pedir reembolso

**Sinais de que NAO esta pronto (nao ofereca ainda):**
- Nao abriu o produto
- Pediu suporte por problema de acesso ainda nao resolvido
- Esta dentro da janela de garantia e reclamou de algo
- Ja recusou duas ofertas seguidas — pare a sequencia e volte a entregar valor

**Segmentacao minima:** separe a base em (a) consumiu, (b) comprou mas nao consumiu, (c) pediu
reembolso. Nunca mande a mesma oferta pros tres. Quem nao consumiu recebe conteudo de ativacao,
nao oferta.

## Calculo de LTV com seguranca

Use **coorte**, nunca media geral. Media geral mistura compradores antigos maduros com recentes e
infla o numero.

```
LTV por coorte (mes de aquisicao M, ate hoje) =
  (receita liquida total gerada pelos compradores de M) / (numero de compradores de M)

Inclua: front, bump, esteira, todos os backends, recorrencia acumulada
Descontando: taxas, reembolsos, chargebacks, custo variavel de entrega
```

Reporte sempre com a janela explicita: "LTV 30d", "LTV 90d", "LTV 180d". LTV sem janela nao
significa nada.

**Uso correto do LTV:**
- Decidir **qual backend** produzir a seguir (qual gerou mais receita por comprador)
- Decidir **quanto investir em produto e entrega**
- Comparar qualidade de coortes por canal/campanha (o canal que traz melhor LTV merece mais
  atencao)
- Dar folga de decisao quando o front ja fecha conta

**Uso incorreto:**
- Substituir o CPA-alvo do front
- Justificar ROAS abaixo de 1,3 no front
- Projetar LTV futuro com base em coorte de 30 dias

## Sequencia de oferta — modelo

```
D0        Entrega do front + esteira imediata (upsell/downsell)
D1-D7     Ativacao: conteudo de uso, quick win, suporte proativo
          NENHUMA oferta. Aqui voce constroi o direito de ofertar
D7-D14    Primeira oferta de backend 1 (aprofundamento ou ferramenta)
          Ancorada no problema do estagio 1
D14-D21   Reforco com prova (caso de quem usou o backend 1) + segunda chamada
D21-D30   Se recusou: conteudo de valor, sem oferta. Reengajamento
D30+      Backend 2 ou convite pra acompanhamento/comunidade, por sinal
```

Regras da sequencia:
- Uma oferta ativa por vez. Duas ofertas simultaneas dividem a base e nao convertem nenhuma
- Depois de duas recusas, volte pra entrega de valor por pelo menos 2 semanas
- Sempre segmente por consumo antes de disparar

## Armadilhas

**Justificar prejuizo no front com LTV** — a armadilha central. Ver o topo desta skill.

**Backend que e o mesmo produto mais caro** — o comprador percebe e a confianca cai.

**Vender backend antes de entregar valor no front** — sensacao de "so quer vender", reembolso do
front sobe.

**Lancar acompanhamento sem capacidade de entrega** — vende bem, quebra a operacao e vira
reembolso em massa. Verifique quantos clientes voce consegue atender por semana antes de abrir.

**LTV de media geral** — sempre coorte, sempre com janela.

**Produzir o backend inteiro antes de validar** — ofereca pra base primeiro; produza depois de
ter comprador.

**Backend que exige um front diferente** — se o backend so serve pra 10% dos compradores do
front, o problema esta no mapa da jornada, nao na copy da oferta.

**Ignorar quem nao consumiu o front** — e a maior fatia da base e a que mais precisa de ativacao,
nao de oferta.

## Saida

```
MAPA DA JORNADA
  Estagio 0 (front) -> problema resolvido
  Estagio 1 -> problema -> backend 1 proposto
  Estagio 2 -> problema -> backend 2 proposto
  Estagio 3 -> problema -> backend 3 proposto
  Fonte dos problemas: suporte / pesquisa / suposicao (marque qual)

BACKEND 1 — RECOMENDADO
  Tipo: __
  Promessa: __
  Ticket sugerido: __
  Custo de entrega e capacidade maxima: __
  Timing de oferta: __
  Sinais de prontidao a monitorar: __
  Como validar antes de produzir: __

SEQUENCIA DE OFERTA
  Cronograma D0 a D30+, com segmentacao por consumo

MEDICAO
  LTV por coorte, janelas 30/90/180d
  Contribuicao esperada de cada backend

CHECAGEM OBRIGATORIA
  O front se paga sozinho hoje? (ROAS >= 1,3 sobre ARPU liquido)
  [ ] Sim -> backend e expansao de margem
  [ ] Nao -> PARE. Volte pra precificacao-lowticket, order-bump e upsell-downsell.
              Backend nao conserta front que nao fecha conta
```

## Proximo passo

Antes de qualquer coisa, valide em `precificacao-lowticket` que o front ja fecha conta sozinho. Se
nao fechar, o caminho e `order-bump` e `upsell-downsell`, nao backend. Para descobrir os problemas
do estagio 1 com precisao, rode `pesquisa-avatar` sobre a base de compradores. Cada backend novo
precisa de oferta propria (`arquitetura-oferta`), mecanismo proprio se for produto de metodo
(`mecanismo-unico`), nome proprio (`nome-de-produto`) e garantia coerente com o ticket mais alto
(`garantia-e-risco`).
