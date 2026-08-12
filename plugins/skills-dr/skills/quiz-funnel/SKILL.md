---
name: quiz-funnel
description: Monta funil de quiz que vende — perguntas, ramificacao, quebra de objecoes entre etapas e pagina de resultado que transiciona pro pitch. Use quando o usuario pedir "quiz", "funil de quiz", "quiz funnel", "perguntas do quiz", "pagina de resultado", "questionario que vende", ou quando quiser aquecer trafego frio antes da oferta.
---

# Quiz Funnel

O quiz nao existe pra coletar dados. Ele existe pra fazer o lead **se diagnosticar em voz alta**
e chegar na oferta ja tendo concordado com tudo que a copy precisava afirmar.

Toda resposta que o lead clica e um microcompromisso. Ao fim de 8 cliques, ele nao esta lendo um
pitch — esta lendo a conclusao de um raciocinio que ele mesmo construiu.

Leia o `CLAUDE.md` antes. Voce precisa de avatar, dores literais e mecanismo. Se faltar, rode
`pesquisa-avatar`, `linguagem-de-mercado` e `mecanismo-unico`.

## As 5 etapas do quiz vendedor

| Etapa | Nome | Funcao | Fixa? |
|---|---|---|---|
| 01 | Abertura | Vender o clique de entrada | **Fixa** — sempre primeira |
| 02 | Identificacao | Lead reconhece a dor | Movel |
| 03 | Qualificacao | Perguntas simples, conexao por empatia | Movel |
| 04 | Quebra de objecoes | Blocos de texto entre perguntas | Movel |
| 05 | Resultado + transicao | Entrega o diagnostico e passa o bastao pro pitch | **Fixa** — sempre ultima |

**01 e 05 sao fixas. 02, 03 e 04 podem se misturar e se alternar** ao longo do quiz. Na pratica
o quiz bom intercala: identificacao → objecao → qualificacao → identificacao → objecao →
qualificacao. Bloco de texto entre perguntas nao e interrupcao, e a copy.

Comprimento alvo: **6 a 12 perguntas.** Menos de 6 nao gera compromisso suficiente. Mais de 12
derruba conclusao sem ganho de conversao.

### 01 — Abertura

Uma tela. Headline + subheadline + botao unico. Nunca comece com pergunta.

A abertura vende o clique, nao o produto. Elementos:

- **Headline com promessa de descoberta**, nao de venda: "Descubra qual dos 4 perfis de [X] esta
  travando o seu [Y]"
- **Tempo declarado**: "leva 60 segundos" ou "7 perguntas rapidas"
- **Beneficio do resultado**: o que ele ganha ao terminar
- **Botao com texto de compromisso**: "Quero descobrir meu perfil", nunca "Comecar"

Evite: pedir email na abertura. Email antes do compromisso derruba entrada. Peca depois da
pergunta 4 ou so no resultado.

### 02 — Identificacao

Perguntas que fazem o lead **admitir a dor**. Nao sao perguntas de coleta — sao espelhos.

Padrao de construcao:
```
Pergunta: [situacao que o avatar vive, na linguagem literal dele]
Alternativas: [3 a 4 graus de intensidade da MESMA dor]
```

Exemplo (nicho de metabolismo):
```
Ha quanto tempo voce sente que come pouco e mesmo assim nao emagrece?
( ) Ha alguns meses
( ) Ha mais de um ano
( ) Ha varios anos, ja perdi a conta
( ) Sempre foi assim comigo
```

Repare: **nao existe "isso nunca aconteceu comigo"**. Todas as alternativas confirmam a dor,
variando so a intensidade.

### 03 — Qualificacao

Perguntas simples, quase administrativas — idade, ha quanto tempo tenta, o que ja tentou, qual
o objetivo. Elas cumprem tres funcoes:

1. **Baixam a guarda** — perguntas faceis criam ritmo e reduzem a sensacao de venda
2. **Alimentam a ramificacao** — definem qual perfil o lead recebe no resultado
3. **Criam conexao por empatia** — depois da resposta, um bloco curto que valida o lead

Depois de uma pergunta de qualificacao, insira o bloco de empatia:
> "Voce nao esta sozinha. 7 de cada 10 pessoas que respondem esse quiz marcam a mesma coisa —
> e isso nao e falta de forca de vontade."

Empatia aqui nao e enfeite: e o que faz o lead confiar antes de ser confrontado na etapa 04.

### 04 — Quebra de objecoes

Blocos de texto **entre** as perguntas. Nao sao perguntas.

> **Nao rebata a objecao diretamente. Faca o lead perceber sozinho.**

Rebater ("voce deve estar achando que e caro, mas...") ativa defesa. O bloco bom apresenta um
fato ou uma pergunta retorica e deixa a conclusao com o lead.

| Objecao | Rebatimento direto (ruim) | Bloco que faz perceber (bom) |
|---|---|---|
| "Ja tentei de tudo" | "Isso e diferente de tudo que voce tentou" | "Todas as coisas que voce tentou tinham uma coisa em comum: nenhuma tratava [causa raiz]. Repare." |
| "Nao tenho tempo" | "So precisa de 10 minutos por dia" | "Quanto tempo voce ja gastou tentando resolver isso do jeito que nao funciona?" |
| "Nao sou disciplinada" | "Nao precisa de disciplina" | "Se disciplina resolvesse, quem trabalha 10h por dia ja teria resolvido. Nao e disciplina que falta." |
| "Sera que funciona pra mim?" | "Funciona pra qualquer pessoa" | "[Nome], [idade], marcou as mesmas respostas que voce. Veja o que aconteceu com ela em 30 dias." |

Posicione 2 a 4 blocos de objecao ao longo do quiz, sempre logo apos a pergunta que expoe
aquela objecao.

### 05 — Resultado + transicao pro pitch

A tela mais importante do funil. Sequencia obrigatoria:

```
1. PAGINA DE CARREGAMENTO
   Barra de progresso com etapas nomeadas ("Analisando suas respostas...",
   "Cruzando com 12.000 perfis...", "Montando seu plano..."). 3 a 6 segundos.
   Funcao: fazer o resultado parecer calculado, nao pre-escrito.

2. HEADLINE DE EXCLUSIVIDADE
   "Seu resultado esta pronto" nao basta. Precisa soar raro:
   "Seu perfil aparece em menos de 18% das respostas."

3. PERFIL NOMEADO
   O diagnostico com nome proprio. "Voce e o perfil [NOME]."
   Nome que descreve, nao que julga. Descreva o perfil em 3 a 5 linhas usando
   as respostas que ele deu — o lead precisa se reconhecer palavra por palavra.

4. REFORCO DA PROMESSA
   Ligar o perfil a solucao: "Perfis [NOME] respondem melhor a [mecanismo] do que
   a qualquer outra abordagem — e e exatamente isso que voce vai ver agora."

5. CTA
   Um botao. Texto de continuidade, nao de compra: "Ver meu plano",
   "Assistir a explicacao do meu perfil".
```

O CTA da etapa 05 leva pra VSL ou pagina de vendas. **Nao coloque preco no resultado do quiz.**
O resultado vende o clique, a proxima pagina vende o produto.

## REGRA CRITICA — nenhuma resposta pode deixar o lead fugir da dor

> **Toda alternativa de resposta precisa criar microcompromisso. Se existe uma opcao que permite
> o lead negar o problema, ele vai marcar ela — e o quiz morre ali.**

O lead nao esta mentindo quando escolhe a saida: ele esta se protegendo. Seu trabalho e nao
oferecer a saida. Alternativas variam em **grau**, nunca em **existencia**.

### Tabela de antipadrao

| Pergunta | ❌ Resposta com fuga | ✅ Resposta com microcompromisso |
|---|---|---|
| Voce sente cansaco durante o dia? | Sim / Nao | Todo dia / Quase todo dia / Algumas vezes na semana / So quando durmo mal |
| Ja tentou resolver isso antes? | Sim / Nunca tentei | Tentei varias coisas / Tentei uma ou duas / Comecei mas parei / Sempre adiei |
| Isso atrapalha sua rotina? | Atrapalha / Nao atrapalha | Atrapalha muito / Atrapalha mais do que eu admito / Atrapalha as vezes / Aprendi a conviver |
| Quanto isso te incomoda? | Muito / Pouco / Nada | E o que mais me incomoda hoje / Incomoda bastante / Incomoda, mas dou conta |
| Qual seu maior obstaculo? | Nenhum, esta tudo bem | Falta de tempo / Nao sei por onde comecar / Ja tentei e nao deu certo / Falta constancia |

Regras derivadas:
- **Nunca ofereca "Nao" puro.** Transforme em "Ainda nao" ou "Nao percebi ate agora".
- **Nunca ofereca "Nenhuma das anteriores".**
- **Nunca ofereca "Esta tudo bem comigo".** Quem esta bem nao clicou no anuncio.
- A alternativa mais "leve" ainda deve admitir o problema em grau minimo ("Aprendi a conviver").
- Alternativa de fuga aceitavel: nenhuma. Se voce precisa de uma pra o quiz fazer sentido
  logico, reescreva a pergunta.

## Gatilhos ativados ao longo do quiz

| Gatilho | Onde ativa |
|---|---|
| **Compromisso e coerencia** | Cada resposta clicada. E o motor do quiz inteiro |
| **Personalizacao** | Perfil nomeado no resultado; perguntas que citam a resposta anterior |
| **Prova social** | Blocos de empatia ("7 de cada 10 marcam isso") |
| **Reciprocidade** | O diagnostico entregue de graca antes de qualquer pedido |
| **Escassez / exclusividade** | Headline do resultado ("menos de 18% dos perfis") |
| **Efeito de progresso** | Barra de progresso — quem chega na metade quase sempre termina |
| **Autoridade** | Pagina de carregamento citando base de dados / analise |
| **Custo afundado** | 8 perguntas respondidas tornam o abandono psicologicamente caro |

## Como construir do zero — passos

1. **Defina o destino.** O quiz leva pra VSL, mini-VSL ou pagina de vendas? Rode `vsl-longa` ou
   `mini-vsl` antes se ainda nao existir a peca de destino. O quiz e construido de tras pra frente.
2. **Liste os perfis de resultado.** 3 a 5 perfis nomeados. Todos precisam desembocar no mesmo
   produto — o que muda e o enquadramento, nao a oferta.
3. **Mapeie a ramificacao.** Quais respostas levam a qual perfil. Mantenha simples: 2 a 3
   perguntas decisivas, o resto e compromisso.
4. **Escreva as perguntas de identificacao** usando as dores literais do `linguagem-de-mercado`.
5. **Escreva as perguntas de qualificacao** e o bloco de empatia de cada uma.
6. **Liste as 4 objecoes mais fortes** do avatar e escreva um bloco de percepcao pra cada
   (nunca rebatimento direto).
7. **Intercale.** Monte a sequencia final alternando 02, 03 e 04.
8. **Escreva a abertura** — por ultimo, como headline (rode `headlines`).
9. **Escreva a pagina de resultado completa** seguindo as 5 partes da etapa 05.
10. **Passe o filtro de fuga.** Releia TODAS as alternativas de TODAS as perguntas procurando
    qualquer saida. Reescreva as que encontrar.

## Armadilhas

- **Pedir email cedo demais.** Derruba entrada em duas vezes ou mais.
- **Perguntas longas.** Quiz e ritmo. Pergunta com mais de 15 palavras quebra o ritmo.
- **Mais de 4 alternativas.** Paralisa a decisao e derruba conclusao.
- **Resultado generico.** Se o perfil nao usa as respostas do lead, o quiz vira formalidade.
- **Carregamento instantaneo.** Sem os segundos de "analise", o resultado parece pre-escrito.
- **Preco no resultado.** O resultado vende o clique. Preco e da proxima pagina.
- **Ramificacao complexa demais.** 12 perfis diferentes multiplicam producao sem multiplicar
  conversao. 3 a 5 resolvem.

## Saida

1. **Mapa do quiz** — tabela com numero da tela, etapa (01-05), tipo e objetivo
2. **Todas as perguntas com todas as alternativas** — texto final, pronto pra montar
3. **Blocos de texto** — empatia e quebra de objecao, na posicao exata
4. **Regra de ramificacao** — qual combinacao de respostas leva a qual perfil
5. **Pagina de resultado** — uma versao completa por perfil, com as 5 partes
6. **Auditoria de fuga** — declare explicitamente que todas as alternativas foram revisadas e
   nenhuma permite negar o problema

## Proximo passo

- Peca de destino do quiz: `mini-vsl` (dentro do quiz) ou `vsl-longa` (VSL de destino).
- Pra pagina que recebe o CTA do resultado, rode `pagina-de-vendas`.
- Pros criativos que levam ao quiz, rode `banco-de-angulos` e depois `headlines`.
- Antes de publicar, rode `compliance-criativo` — quiz que promete diagnostico em nicho de saude
  tem restricao especifica.
