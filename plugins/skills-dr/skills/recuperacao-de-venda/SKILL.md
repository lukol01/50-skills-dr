---
name: recuperacao-de-venda
description: Monta as sequencias de recuperacao de carrinho abandonado, pix gerado nao pago e cartao recusado, com regua de tempo, mensagem por cenario e deduplicacao correta. Use quando o usuario disser "recuperar carrinho", "pix nao pago", "cartao recusado", "recuperacao de venda", "sequencia de abandono", ou quiser aumentar a conversao do checkout sem mexer no trafego.
---

# Recuperacao de Venda

Recuperacao e a alavanca mais barata da operacao: o trafego ja foi pago, o lead ja demonstrou
intencao. Cada venda recuperada entra no ARPU sem custo de aquisicao adicional — e sobe direto o
CPA-alvo que voce pode pagar (`cpa-alvo`).

O erro que anula tudo isso: **tratar os tres cenarios com a mesma mensagem.**

## Os tres cenarios

Eles se parecem no relatorio (venda que nao aconteceu) e sao psicologicamente opostos.

| | Carrinho abandonado | Pix gerado nao pago | Cartao recusado |
|---|---|---|---|
| Estado mental | **Ainda decidindo** | **Ja decidiu, faltou executar** | **Quis pagar, nao conseguiu** |
| O que falta | Convencimento | Lembrete e facilidade | Alternativa de pagamento |
| Objecao | Preco, duvida, confianca | Distracao, esqueceu, saiu do app | Limite, dado errado, antifraude |
| Tom certo | Vendedor, com beneficio e prova | Amigavel e utilitario | **Prestativo. Nunca vendedor** |
| Desconto ajuda? | As vezes | Raramente — ele ja aceitou o preco | Nao. Nao e questao de preco |
| Taxa de recuperacao | Menor | Media-alta | **A maior** |
| Nivel de atencao que recebe | Alto | Medio | **Quase sempre nenhum** |

### Cartao recusado — o mais mal tratado

E o cenario com **maior taxa de recuperacao e menor cuidado operacional**. A maioria das operacoes
simplesmente nao trata.

A pessoa preencheu tudo, clicou em pagar e recebeu erro. Ela **quer** comprar. Nao ha objecao a
vencer, ha um obstaculo tecnico a remover: limite insuficiente, dado digitado errado, bandeira nao
aceita, bloqueio antifraude.

O que ela precisa e de **um link direto pra tentar de novo com outro meio de pagamento** —
idealmente pix, que nao depende de limite. Nao precisa de copy de vendas, nao precisa de desconto,
nao precisa de urgencia.

Mandar desconto aqui e ativamente ruim: sugere que o preço era negociavel e reabre uma decisao
que ja estava fechada.

## Regua de tempo

Ajuste ao seu ticket e ao seu ciclo. A logica: quanto mais decidida a pessoa, mais rapido e mais
curto.

### Carrinho abandonado — o mais longo (ainda esta decidindo)

| Momento | Canal | Objetivo |
|---|---|---|
| 15-30 min | E-mail | Lembrete simples. Link direto de volta ao carrinho |
| 4-6 h | WhatsApp ou e-mail | Reforcar o beneficio principal + uma prova |
| 24 h | E-mail | Tratar a objecao mais comum (garantia, seguranca, tempo) |
| 48 h | E-mail | Ultima chamada. Aqui cabe incentivo, se a margem permite |
| 72 h | — | Encerrar. Devolver pro fluxo normal de nutricao |

### Pix gerado nao pago — curto (ja decidiu)

| Momento | Canal | Objetivo |
|---|---|---|
| 20-30 min | WhatsApp ou SMS | "Seu pix esta gerado" + codigo copia e cola |
| 2 h | E-mail | Reenviar o codigo. Lembrar do prazo de expiracao |
| Antes de expirar | WhatsApp | Aviso de expiracao + link pra gerar novo |
| Apos expirar | E-mail | Link pra novo pedido |

Detalhe que mais recupera: **reenviar o codigo copia e cola dentro da mensagem**. A pessoa nao
pagou porque saiu do app, perdeu a tela e nao tem o codigo. Mandar de volta pra pagina do pedido e
friccao desnecessaria.

### Cartao recusado — o mais rapido e mais curto

| Momento | Canal | Objetivo |
|---|---|---|
| 5-15 min | WhatsApp ou SMS | "Nao conseguimos processar" + link direto pra tentar de novo |
| 1-2 h | E-mail | Repetir com sugestao explicita: outro cartao ou **pix** |
| 24 h | E-mail | Ultimo lembrete, tom neutro |

Tres mensagens. Nada de sequencia de sete dias — o obstaculo e imediato e a janela de intencao
fecha rapido.

## O que escrever em cada mensagem

Estrutura comum: **contexto** (por que voce esta falando agora) → **facilitacao** (link/codigo no
primeiro terco) → **razao** (beneficio, prazo ou alternativa) → **saida** (como nao receber mais).

**Carrinho** — vendedor. Retome o beneficio principal, use uma prova (depoimento ou numero), trate
uma objecao por mensagem. Linguagem do proprio mercado (`linguagem-de-mercado`). Desconto so na
ultima, e so se a margem aguenta (`precificacao-lowticket`).

**Pix** — utilitario. Curto, o codigo em destaque, o prazo claro. Zero venda: ela ja comprou na
cabeca dela. Mensagem longa aqui atrapalha.

**Recusado** — prestativo. "Nao conseguimos processar seu pagamento", link pra tentar de novo,
sugestao de pix. Nao culpe o cliente, nao explique o motivo tecnico (voce nao sabe qual e), nao
venda de novo, nao ofereca desconto.

Regras que valem pros tres:
- Um objetivo por mensagem
- Link ou codigo **acima da dobra**
- Sem urgencia falsa — prazo inventado destroi a confianca de quem ja estava perto de comprar
- Identificacao clara de quem esta falando

## Canais

| Canal | Forca | Fraqueza | Melhor para |
|---|---|---|---|
| **E-mail** | Barato, sem limite de tamanho, permite formatacao | Abertura baixa, risco de spam | Sequencia de carrinho, mensagens com argumento |
| **WhatsApp** | Alta leitura, permite codigo copiavel | Exige consentimento e template aprovado; custo por conversa | Pix e recusado, onde velocidade importa |
| **SMS** | Chega mesmo sem internet estavel, leitura quase imediata | Caro, curto, sem formatacao | Cartao recusado e aviso de expiracao de pix |

O que muda na pratica: no e-mail voce pode argumentar; no WhatsApp voce precisa ser curto e o
template costuma ser pre-aprovado (planeje as variaveis antes); no SMS voce tem uma frase e um
link. Nao dispare os tres canais ao mesmo tempo pro mesmo evento — escolha um por passo da regua.

## REGRA CRITICA — deduplicacao

> **Deduplique por identificador estavel do cliente + produto (e-mail + produto).
> NUNCA pelo identificador do carrinho.**

A maioria dos checkouts **gera um carrinho/pedido novo a cada tentativa**. Uma pessoa que tenta
pagar tres vezes e finalmente compra na quarta gera quatro registros com IDs diferentes.

Se a regua deduplica por ID de carrinho, cada tentativa vira um fluxo independente — e os tres
carrinhos "abandonados" continuam disparando **depois que ela ja comprou**. O resultado e o pior
erro possivel: **cliente recebendo oferta de desconto para um produto que ele acabou de pagar pelo
preco cheio.** Isso gera pedido de reembolso, reclamacao e desconfianca.

Implementacao correta:

```
chave_dedup = normalizar(email) + "|" + id_do_produto
```

E antes de **cada** disparo, verificar:

1. Existe compra confirmada para essa chave? → **cancelar toda a sequencia**
2. Ja foi enviada mensagem dessa etapa para essa chave? → nao reenviar
3. Ha um fluxo ativo para essa chave? → nao abrir um segundo em paralelo
4. Um evento mais avancado chegou depois? (recusado depois de carrinho) → **cancelar o fluxo
   anterior**, seguir com o mais avancado

Detalhes:
- Normalize o e-mail: minusculas, sem espaco nas bordas.
- Se houver telefone, normalize tambem e use como chave secundaria — a mesma pessoa pode digitar
  e-mails diferentes entre tentativas.
- A verificacao roda **no momento do disparo**, nao no momento de agendar. Entre o agendamento e o
  envio, a pessoa pode ter comprado.

## Arquitetura generica

Independe de plataforma. Quatro pecas:

```
1. WEBHOOK DO CHECKOUT
   Recebe os eventos: carrinho abandonado, pix gerado, pix pago,
   pagamento recusado, compra aprovada, reembolso.

2. BASE DE EVENTOS
   Grava cada evento com: chave_dedup (email+produto), tipo, timestamp,
   valor, link de retomada, codigo do pix, e a UTM do pedido
   (pra atribuir a venda recuperada — ver `utm-e-rastreio`).

3. REGUA DE DISPARO
   Agendador que, a cada passo da regua, consulta a base ANTES de enviar
   e aplica as 4 verificacoes de deduplicacao.

4. CANAIS
   Envio por e-mail / WhatsApp / SMS, com registro do que foi enviado
   de volta na base de eventos.
```

Ponto que costuma quebrar: **o evento de compra aprovada precisa chegar na base antes do proximo
disparo.** Se o webhook de compra atrasa ou falha, a regua dispara pra quem ja comprou. Trate a
falha desse webhook como incidente, nao como detalhe.

## Consentimento e LGPD

Contato por WhatsApp e SMS exige base legal. Antes de montar a regua:

- **Colete consentimento explicito** no checkout, com finalidade clara — inclusive contato sobre o
  pedido em andamento. Um checkbox com texto compreensivel, nao marcado por padrao.
- **Registre a prova do consentimento**: quando, por qual formulario, qual texto estava na tela.
- **Ofereca opt-out em toda mensagem**, e respeite imediatamente, em todos os canais.
- **Guarde o minimo necessario** e defina prazo de retencao dos dados de quem nao comprou.
- WhatsApp exige, alem da LGPD, conformidade com as regras da propria plataforma: templates
  aprovados e janela de atendimento.
- Mensagem transacional sobre um pedido que a propria pessoa iniciou tem base legal mais solida do
  que mensagem promocional. **Nao use o gancho transacional pra empurrar outra oferta** — isso
  descaracteriza a finalidade e transforma a mensagem em marketing sem consentimento.

Na duvida sobre base legal, oriente o usuario a validar com quem responde juridicamente pela
operacao. Nao afirme conformidade.

## Metricas

| Metrica | O que responde |
|---|---|
| Taxa de recuperacao por cenario | Qual dos tres esta subaproveitado (quase sempre: recusado) |
| Receita recuperada / receita total | O tamanho real da alavanca |
| Recuperacao por passo da regua | Quais mensagens podem sair |
| Opt-out por canal | Se a frequencia esta alta demais |
| **Disparos para quem ja comprou** | **Deve ser zero.** Diferente de zero = deduplicacao quebrada |

A ultima e a metrica de saude do sistema: monitore como alerta, nao como relatorio. E a receita
recuperada entra no ARPU e muda o CPA-alvo — recalcule depois de implantar (`cpa-alvo`).

## Saida

**Diagnostico** — volume e valor parado em cada um dos tres cenarios.
**Regua por cenario** — tabela momento | canal | objetivo | mensagem.
**Textos** — as mensagens escritas, por cenario e por passo.
**Regras de deduplicacao** — a chave e as 4 verificacoes.
**Checklist de consentimento** — o que precisa existir antes de ligar WhatsApp e SMS.
**Metricas** — o que medir e qual e o alerta.

## Proximo passo

A receita recuperada muda o ARPU: recalcule em `cpa-alvo`. Se a taxa de recusa de cartao for alta,
o problema pode ser de checkout ou preco — veja `funil-por-etapa` e `precificacao-lowticket`. Para
aumentar o valor do que e recuperado: `order-bump` e `upsell-downsell`. Para a linguagem das
mensagens: `linguagem-de-mercado`.
