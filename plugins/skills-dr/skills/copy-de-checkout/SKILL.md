---
name: copy-de-checkout
description: Escreve a copy da pagina de pagamento — headline, descricao, bullets, banner de topo, garantia e depoimento no checkout. Use quando o usuario pedir "copy do checkout", "pagina de pagamento", "texto do checkout", "abandono de carrinho", "iniciou checkout e nao comprou", "o que escrever no checkout", ou quando a taxa entre checkout iniciado e compra aprovada estiver baixa.
---

# Copy de Checkout

O checkout e o ultimo metro da corrida e a etapa com **maior taxa de abandono do funil inteiro**.
O lead ja clicou, ja aceitou o preco, ja decidiu — e mesmo assim uma parte grande some entre o
formulario e o botao de pagar.

A maior parte das operacoes escreve 40 minutos de VSL e deixa o checkout com o titulo padrao da
plataforma. E o trecho de copy com maior retorno por palavra escrita de toda a operacao: o
trafego ja foi pago, a decisao ja foi tomada, e o custo de mexer e zero.

## O principio — o checkout nao vende de novo

> O checkout nao convence. Ele confirma a decisao que ja foi tomada e remove o atrito do
> caminho.

Consequencias praticas:

- **Nao repita argumento de venda.** Reabrir o argumento faz o lead reabrir a analise. Analise
  no checkout = abandono.
- **Nao introduza informacao nova** (exceto o order bump, que e oferta e nao argumento).
- **Nao amplie a promessa.** Promessa maior no checkout gera desconfianca de ultimo segundo.
- **Reforce a identidade da compra.** O lead precisa reconhecer que esta na pagina certa,
  comprando a coisa certa, pelo preco certo.

Duas funcoes, so essas: **reduzir atrito** e **reforcar a decisao**.

## Por que a pessoa abandona aqui

| Motivo do abandono | O que resolve |
|---|---|
| Nao reconhece o produto / acha que clicou errado | Headline e descricao nomeando o produto exato |
| Preco diferente do esperado | Preco visivel e igual ao anunciado, sem taxa surpresa |
| Duvida de seguranca do pagamento | Selo, microcopy de ambiente seguro, marca do gateway |
| Nao sabe quando recebe o acesso | Frase de entrega ("acesso em ate X minutos no e-mail") |
| Medo de errar a compra | Garantia visivel na propria tela |
| Formulario longo demais | Menos campos; pedir so o essencial |
| Objecao residual reacendeu | Bullet ou depoimento curto tratando a objecao |
| Distracao / celular | Banner de topo e reforco visual do que ele esta levando |

Antes de escrever, pergunte ao usuario **qual desses motivos aparece na operacao dele** — se
houver dado de abandono, ele orienta a prioridade. Se nao houver, cubra os quatro primeiros, que
sao universais.

## Elementos editaveis da maioria dos checkouts

A maioria das plataformas de checkout do mercado expoe estes campos. Confirme quais existem no
checkout do usuario antes de escrever — nao adianta entregar texto pra campo que nao existe.

| Elemento | Existe geralmente | Funcao |
|---|---|---|
| Headline / titulo da oferta | Sempre | Reconhecimento |
| Nome e descricao do produto | Sempre | Confirmacao do que esta levando |
| Bullets / lista de itens | Frequente | Reforco de valor |
| Banner de topo | Frequente | Reforco visual e de condicao |
| Order bump | Frequente | Aumento de ARPU |
| Bloco de garantia | Frequente | Reversao de risco final |
| Depoimento no checkout | As vezes | Prova social de ultimo segundo |
| Microcopy do botao | As vezes | Reducao de atrito |
| Contador / aviso de condicao | As vezes | Urgencia (so se real) |

## O que escrever em cada um

### Headline
Nomeia o produto e a condicao. Curta. Sem criatividade.

Ruim: "Finalize sua compra"
Bom: "[Nome do produto] — acesso vitalicio por R$ X"

Funcao unica: o lead bate o olho e confirma que esta no lugar certo, com o preco que ele viu.

### Descricao do produto
Uma a duas linhas. O que ele leva, em beneficio, nao em formato.

Ruim: "Curso online com 12 modulos em video"
Bom: "O passo a passo completo pra [resultado], com acesso imediato e suporte por [canal]"

### Bullets
Tres a cinco. Cada bullet cobre **uma coisa que reduz atrito**, nao um argumento de venda.

```
- Acesso liberado no seu e-mail em ate [tempo] apos o pagamento
- Garantia de [N] dias — se nao servir, devolvemos sem pergunta
- Assista no celular ou no computador, no seu ritmo
- Pagamento por [formas aceitas]
- [Bonus principal] ja incluso
```

Note: nenhum deles vende o resultado. Todos confirmam a operacao. Isso e proposital.

### Banner de topo
Faixa horizontal, texto minimo, alto contraste, legivel no celular. Reforca a condicao ou o
bonus principal. Nunca argumento longo.

Exemplos de texto: "Condicao valida ate [data]" | "Acesso imediato + [bonus] incluso" |
"[N] dias de garantia".

Uma frase, no maximo seis palavras. O banner e visto por 1 segundo.

### Order bump
Item marcavel antes do pagamento. E o unico lugar do checkout onde se **oferece** algo novo.
Regras de escolha do produto, redacao da microcopy e escolha de tag estao em `order-bump` —
rode essa skill em vez de improvisar aqui.

Regra que vale sempre: o bump precisa ser complemento do que ele acabou de decidir comprar,
nunca um produto que compete com ele.

### Garantia
Versao curta da garantia da pagina, com o mesmo prazo e as mesmas condicoes. **Nao invente
condicao nova no checkout** — divergencia entre pagina e checkout e motivo de abandono e de
reclamacao. Rode `garantia-e-risco` se a garantia ainda nao estiver definida.

Formato: "Garantia de [N] dias. Se voce entrar, aplicar e nao [resultado minimo], e so responder
o e-mail de acesso que devolvemos o valor integral."

### Depoimento no checkout
Um so. Curto. E preferencialmente o que trata a objecao de ultimo segundo — nao o mais
impressionante.

Depoimento que funciona no checkout: "Eu fiquei em duvida na hora de pagar porque ja tinha
comprado coisa que nao usei. Mas o acesso chegou na hora e no primeiro dia ja deu pra aplicar."

Ele nao vende resultado; ele valida a **transacao**. Se voce nao tem depoimento, rode
`prova-e-credibilidade` — prova de transparencia e de terceiros funcionam aqui.

### Microcopy do botao
"Finalizar compra" e neutro e serve. Melhor: nomear o que se recebe — "Quero meu acesso agora".

Sob o botao, sempre: forma de pagamento, ambiente seguro, tempo de liberacao do acesso.

## Tratamento de objecao de ultimo segundo

As objecoes que aparecem **so no checkout** sao diferentes das da copy. Nao sao sobre o produto —
sao sobre a **transacao**.

| Objecao de ultimo segundo | Onde tratar | Texto |
|---|---|---|
| "Sera que e seguro?" | Microcopy do botao | Ambiente seguro, gateway nomeado |
| "E se nao chegar?" | Bullet | "Acesso no e-mail em ate [tempo]" |
| "E se eu nao gostar?" | Bloco de garantia | Prazo e condicao, iguais aos da pagina |
| "Vai cobrar de novo depois?" | Bullet ou descricao | "Pagamento unico. Nao ha renovacao" |
| "Vou usar mesmo?" | Depoimento | Depoimento de uso, nao de resultado |
| "Da pra parcelar?" | Perto do preco | Condicoes de parcelamento visiveis |
| "Preciso de conhecimento previo?" | Bullet | "Do zero, mesmo que voce nunca tenha [X]" |

Regra: **cada uma dessas se resolve em uma linha.** Se voce esta escrevendo paragrafo no
checkout, voce voltou a vender — e vender aqui derruba conversao.

## Checklist de conferencia

Rode com a pagina de vendas aberta ao lado.

- [ ] O nome do produto no checkout e **identico** ao da pagina de vendas
- [ ] O preco no checkout e **identico** ao anunciado, sem taxa surpresa
- [ ] A garantia (prazo e condicao) e **identica** a da pagina
- [ ] O bonus prometido na pagina aparece listado no checkout
- [ ] Existe frase dizendo quando e como o acesso chega
- [ ] Existe sinal de seguranca visivel
- [ ] Existe garantia visivel sem precisar rolar
- [ ] O formulario pede apenas os campos essenciais
- [ ] Tudo legivel no celular sem zoom — teste na largura de celular, nao no desktop
- [ ] O order bump complementa e nao compete com o produto principal
- [ ] Nenhum argumento novo de venda foi introduzido
- [ ] Nenhuma promessa foi ampliada em relacao a pagina
- [ ] Nenhum contador falso ou escassez inventada
- [ ] Formas de pagamento e parcelamento visiveis antes do botao

**A divergencia entre pagina e checkout e a causa numero 1 de abandono nessa etapa.** Preco,
nome, bonus e garantia precisam bater exatamente. Se bateu tudo, metade do trabalho ja esta
feito.

## Saida

```
## Copy de checkout — [oferta]

Plataforma: [nome] | Campos disponiveis: [lista]

Headline: [texto]
Descricao: [texto]
Bullets:
- [...]
Banner de topo: [texto curto]
Garantia: [texto]
Depoimento: [texto + origem]
Botao: [texto] | Microcopy sob o botao: [texto]
Order bump: [ver saida de `order-bump`]

## Conferencia de consistencia com a pagina
| Item | Pagina | Checkout | Bate? |
|---|---|---|---|
| Nome | | | |
| Preco | | | |
| Garantia | | | |
| Bonus | | | |
```

## Proximo passo

Depois do pagamento aprovado, a proxima tela e a de upsell — rode `upsell-downsell`. Pra escolha
e redacao do bump, `order-bump`. Se o abandono continuar alto depois de arrumar a copy, o
problema pode estar antes: revise o CTA que traz o lead pra ca em `fechamento-e-cta`, porque
clique desqualificado infla abandono. Grave a copy final no `CLAUDE.md` do projeto pra manter a
consistencia sempre que a oferta ou o preco mudarem.
