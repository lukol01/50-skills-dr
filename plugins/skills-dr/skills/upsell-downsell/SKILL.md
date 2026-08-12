---
name: upsell-downsell
description: Desenha a esteira imediata pos-compra (upsell, cross-sell, downsell) e escreve a copy das paginas. Use quando o usuario pedir "upsell", "downsell", "esteira pos-compra", "one click", "o que oferecer depois da compra", "obrigado que vende", "aumentar ticket medio depois da venda", ou quando o ARPU precisar subir sem aumentar custo de trafego.
---

# Upsell e Downsell

Depois do pagamento aprovado, existe uma janela curta em que o comprador esta no maior nivel de
confianca e menor nivel de atrito da jornada inteira: os dados ja foram digitados, a decisao ja
foi tomada, a expectativa esta alta. Essa janela e a esteira imediata.

E o segundo maior ganho de ARPU depois do order bump, e o mais subaproveitado.

Leia o `CLAUDE.md` do projeto pra saber principal, bump, ticket e publico. Se ainda nao existe
bump, rode `order-bump` antes — ele e mais barato de montar e da retorno mais rapido.

## Os tres movimentos

Nao sao sinonimos. Cada um tem uma logica diferente e um lugar diferente na esteira.

| Movimento | Definicao | Quando entra |
|---|---|---|
| **Upsell** | Mais do **mesmo resultado**: mais rapido, mais completo, mais assistido | Logo apos a compra, oferta 1 |
| **Cross-sell** | Um resultado **adjacente**, outro problema do mesmo avatar | Depois do upsell aceito, ou como oferta 2 |
| **Downsell** | Versao **reduzida** do que foi recusado: menos escopo, menos preco | So depois de uma recusa |

### Upsell — mais do mesmo resultado

O upsell nao muda o destino. Ele muda a **velocidade, a profundidade ou o esforco** pra chegar
la. O comprador acabou de escolher um resultado; o upsell diz "existe um jeito melhor de chegar
no mesmo lugar".

Eixos validos de upsell:
- **Velocidade** — versao acelerada, atalho, plano intensivo
- **Completude** — o metodo inteiro em vez do recorte
- **Assistencia** — suporte, revisao, acompanhamento, grupo
- **Feito pra voce** — a versao em que alguem faz ou entrega pronto
- **Acesso** — vitalicio, atualizacoes, biblioteca completa

Eixo invalido: oferecer o **mesmo produto com outro nome**. O comprador percebe e pede reembolso
dos dois.

### Cross-sell — resultado adjacente

Serve quando o avatar tem um segundo problema conhecido. Funciona pior que o upsell na posicao 1
porque exige uma nova decisao de categoria, nao so de intensidade. Guarde pra posicao 2 ou 3.

### Downsell — a versao reduzida

Nunca aparece pra quem aceitou. So existe depois da recusa, e responde a objecao implicita dela —
quase sempre **preco** ou **escopo**. Formas de reduzir, em ordem de preferencia:

1. **Escopo menor** — so o modulo mais importante, so a primeira fase
2. **Prazo menor** — 30 dias de acesso em vez de vitalicio
3. **Sem o servico** — o produto sem o acompanhamento
4. **Parcelamento** — mesmo produto, entrada menor

Evite reduzir **so o preco sem reduzir nada**: ensina o comprador que o primeiro preco era
inflado e derruba a percepcao do principal junto.

## A regra do upsell 1

> **O upsell 1 e o que mais contribui pro faturamento da esteira inteira.**

A atencao e a confianca do comprador sao maximas no primeiro clique depois da compra e caem a
cada tela seguinte. Consequencias praticas:

- Coloque a sua **melhor oferta de maior valor** no upsell 1, nao a mais barata
- Nao "aqueca" com uma oferta pequena antes — voce gasta a melhor janela com o pior item
- Se voce so tem energia pra montar **uma** pagina, monte o upsell 1
- Otimize o upsell 1 ate esgotar antes de criar upsell 2

Erro comum: montar uma escadinha crescente (R$ 27 -> R$ 37 -> R$ 97). O certo e o contrario: o
upsell 1 e o salto de valor, e o que vem depois complementa ou reduz.

## Estrutura da pagina de upsell

Pagina de upsell nao e pagina de vendas curta. E uma estrutura propria, com 6 blocos em ordem
fixa.

### 1. Reconhecimento da compra

Confirme antes de vender. Sem isso o comprador acha que o pagamento falhou e sai pra checar o
e-mail — e nao volta.

```
Pronto, [nome]! Sua compra do [produto] foi aprovada.
Seu acesso ja esta a caminho do seu e-mail.

ESPERE — antes de sair desta pagina, tem uma coisa que so aparece aqui.
```

### 2. Ponte logica

O bloco mais importante. Conecta o que a pessoa **acabou de comprar** com o que voce vai
oferecer. Sem ponte, o upsell parece uma segunda venda aleatoria.

```
[Voce acabou de garantir X]
[X resolve o problema A]
[Mas quem faz X normalmente esbarra em B]  <- a proxima objecao/etapa
[E foi exatamente pra isso que existe o Y]
```

A ponte pode ser escrita como texto ou gravada em video curto (30 a 90 segundos). Video costuma
performar melhor porque reforca a presenca do expert logo apos a compra.

### 3. Oferta unica

Apresente **um** produto. Sem escolha entre planos, sem comparativo de tabela, sem duas opcoes de
pacote. Escolha na pagina de upsell mata a conversao — a pessoa adia e adiar aqui significa
perder.

Inclua: o que e, o que resolve, quanto custa (com ancora De/Por), e o que ela recebe agora.

### 4. Escassez real da pagina

A escassez do upsell e **verdadeira e estrutural**: aquele preco existe naquela pagina e nao
existe depois. Diga isso literalmente, sem inventar cronometro.

```
BOM:  "Este valor so existe nesta pagina. Se voce sair, o [produto] volta ao preco normal
       de R$ __ na area de membros."
RUIM: "Restam 3 vagas!" (falso)
RUIM: cronometro de 10 minutos que reinicia ao dar F5
```

Escassez falsa numa pagina pos-compra e especialmente cara: a pessoa ja e cliente e vai
descobrir.

### 5. Botao de aceite

Um botao, dominante, em primeira pessoa, dizendo o que acontece.

```
"SIM, quero adicionar o [produto] por R$ __"
"Adicionar ao meu pedido em 1 clique"
```

Se a plataforma suporta compra com um clique (dados ja salvos), diga isso — "sem digitar o cartao
de novo" remove o maior atrito residual.

### 6. Botao de recusa visivel

Obrigatorio. Recusa escondida gera reembolso, chargeback e reclamacao — custo maior que o upsell
ganho. Sempre visivel sem rolar; fonte menor que o aceite, mas legivel (nao cinza-claro em fundo
branco); sem culpa exagerada ("Nao, prefiro continuar travado") — soa manipulador e queima
confianca no pos-venda. Leva ao downsell, se houver, ou direto pra pagina de acesso.

```
"Nao, obrigado. Quero seguir apenas com o [principal]."
```

## Quantas etapas antes de cansar

| Etapas | Efeito |
|---|---|
| 1 upsell | Sempre vale. Maior ganho por esforco |
| 1 upsell + 1 downsell | Recomendado. O downsell recupera parte das recusas |
| 2 upsells + downsell | Teto pratico para low ticket. Ja aparece atrito |
| 3+ etapas | Fadiga, reclamacao de "so quer vender", aumento de reembolso |

Regras: em low ticket, **3 telas depois do pagamento e o limite pratico** (upsell 1,
downsell/upsell 2, acesso). Toda etapa adicional precisa se pagar **e** nao aumentar reembolso —
se o reembolso do principal sobe depois de adicionar uma etapa, remova a etapa. E o acesso ao
principal nunca pode depender de passar pela esteira: entrega travada por funil gera reclamacao.

## Impacto no ARPU

Cada etapa entra como uma linha na conta do ARPU liquido.

```
Contribuicao da etapa = preco liquido da etapa x taxa de aceite

Exemplo ilustrativo:
  Principal R$ 27
  Upsell 1 R$ 67, aceite 10%   -> +R$ 6,70 por comprador
  Downsell R$ 27, aceite 8% dos que recusaram (90%) -> +R$ 1,94 por comprador
  Contribuicao da esteira: +R$ 8,64 por comprador (bruto)
```

Depois das taxas e do reembolso, esse valor entra no **ARPU liquido**, e o ARPU liquido redefine
o CPA-alvo:

```
CPA-alvo = ARPU liquido / 1,3
```

Ou seja: **cada ponto de aceite no upsell 1 aumenta diretamente quanto voce pode pagar por
venda** — e portanto quanto voce consegue escalar no leilao. Essa e a ligacao direta com
`precificacao-lowticket`, e o motivo pelo qual montar a esteira e uma acao de trafego, nao so de
produto.

Regra: sempre que uma etapa entrar, sair ou mudar de preco, **recalcule o ARPU e o CPA-alvo**.

### Cuidado com a taxa de reembolso da esteira

Upsell costuma ter reembolso maior que o principal, porque a decisao foi mais rapida. Calcule o
reembolso da esteira separadamente do reembolso do principal — misturar esconde o problema.

## Armadilhas

**Upsell que muda de assunto** — se nao ha ponte logica, o aceite despenca e a sensacao de "so
quer vender" sobe.

**Upsell mais barato que o principal na posicao 1** — desperdicia a melhor janela da esteira.

**Escolha de planos na pagina** — toda escolha adiciona atrito. Uma oferta so.

**Recusa escondida** — o ganho de curto prazo vira reembolso e chargeback.

**Downsell que so corta o preco** — ensina que o preco original era inflado.

**Esteira longa em low ticket** — quem pagou R$ 27 nao tolera 4 telas de venda.

**Prometer entrega que a operacao nao honra** — upsell de acompanhamento ou suporte so entra se
existir gente pra entregar. Ver `garantia-e-risco`.

**Contar receita da esteira antes de ela estar no ar** — o ARPU e o de hoje, nao o projetado.

## Saida

```
ESTEIRA DESENHADA
  Upsell 1: produto, eixo (velocidade/completude/assistencia/DFY/acesso), preco, ancora
  Downsell: forma de reducao e preco
  Upsell 2 / cross-sell (se aplicavel): produto e justificativa

PAGINA DE UPSELL 1 — COPY COMPLETA
  1. Reconhecimento da compra
  2. Ponte logica (texto ou roteiro de video de 30-90s)
  3. Oferta unica (o que e / resolve / De-Por / recebe agora)
  4. Escassez real da pagina
  5. Botao de aceite
  6. Botao de recusa

PAGINA DE DOWNSELL — COPY COMPLETA
  Mesma estrutura, com reconhecimento da recusa

IMPACTO NO ARPU
  Contribuicao estimada por etapa
  Novo ARPU liquido
  Novo CPA-alvo (ARPU / 1,3)

MEDICAO
  Aceite esperado por etapa
  O que testar primeiro
```

## Proximo passo

Com a esteira desenhada, rode `precificacao-lowticket` pra recalcular ARPU liquido e CPA-alvo —
esse e o numero que libera (ou nao) mais verba de trafego. Se o upsell 1 exige promessa mais
forte, passe por `arquitetura-oferta` pra montar o stack de valor dele e por `garantia-e-risco`
pra definir a reversao de risco da etapa. Produtos de esteira precisam de nome proprio: rode
`nome-de-produto`. Depois que o front inteiro (principal + bump + esteira) ja se pagar sozinho,
ai sim va pra `backend-ltv`.
