---
name: order-bump
description: Escolhe o produto do order bump, escreve a microcopy e define tag e banner do checkout. Use quando o usuario pedir "order bump", "bump do checkout", "o que oferecer no checkout", "aumentar ticket medio", "meu bump nao vende", "que tag colocar no bump", ou quando precisar subir o ARPU sem gastar mais trafego.
---

# Order Bump

O order bump e o item que aparece **dentro do checkout**, marcavel com um clique, antes de
finalizar a compra. E o ganho de ARPU mais barato que existe: o trafego ja foi pago, a decisao de
compra ja foi tomada, e o cartao ja esta na mao.

Nao confunda com upsell. Bump acontece **antes** do pagamento, na mesma tela, com um checkbox.
Upsell acontece **depois** do pagamento, em pagina propria. Ver `upsell-downsell`.

Leia o `CLAUDE.md` do projeto pra saber o produto principal, o ticket e o publico antes de
escolher o bump.

## Passo 1 — Escolher o produto do bump

Um bump ruim nao e neutro: ele adiciona uma decisao no momento mais fragil da compra e pode
derrubar a conversao do principal. Escolha por criterio, nao por "o que eu tenho sobrando".

### Os 5 criterios

**1. Complementar, nunca concorrente**
O bump completa o principal. Se o lead precisar escolher entre um e outro, voce criou uma
bifurcacao no meio do checkout. Se o bump faz o lead pensar "entao o principal nao resolve
sozinho?", ele destroi valor em vez de somar.

**2. Resolve a proxima objecao ou a proxima etapa**
Duas rotas validas, e so duas:
- **Proxima objecao** — o que ainda faz o lead duvidar depois de comprar ("e se eu nao tiver
  tempo", "e se eu nao souber por onde comecar")
- **Proxima etapa** — o que ele vai precisar logo depois que o principal funcionar

**3. Consumo rapido**
O bump precisa ser algo que se entende em 5 segundos e se consome rapido: checklist, template,
planilha, guia curto, plano de X dias, acesso a uma ferramenta, kit de arquivos. Bump que parece
"mais um curso pra assistir" nao converte — cansa antes de comprar.

**4. Preco entre 30% e 60% do principal**
Abaixo de 30% o valor percebido some e o bump vira ruido. Acima de 60% ele compete com o
principal e vira uma segunda decisao de compra, nao um complemento.

```
Principal R$ 27  -> bump entre R$ 8 e R$ 16
Principal R$ 47  -> bump entre R$ 14 e R$ 28
Principal R$ 97  -> bump entre R$ 29 e R$ 58
```

**5. Entrega imediata e sem custo variavel relevante**
Bump que exige atendimento humano, envio fisico ou licenca cara por usuario derruba a margem que
ele deveria criar.

### Tabela de escolha por tipo de principal

| Principal | Bump que costuma funcionar | Logica |
|---|---|---|
| Metodo / curso | Plano de execucao dos primeiros 7 dias | Resolve "por onde comeco" |
| Metodo / curso | Versao em audio ou resumo em PDF | Resolve "nao tenho tempo de assistir" |
| Plano alimentar / treino | Lista de substituicoes / variacoes | Resolve "e se eu nao gostar / nao puder" |
| Template / ferramenta | Pack extra de modelos | Proxima etapa: mais aplicacao |
| Template / ferramenta | Aula de implementacao | Resolve "nao vou saber usar" |
| Guia / ebook | Checklist imprimivel + planilha | Proxima etapa: aplicacao |
| Produto de renda | Scripts prontos / abordagens | Proxima etapa: executar |
| Qualquer um | Acesso vitalicio ou atualizacoes | Resolve medo de perder acesso |

### Quantos bumps

**Um.** Dois bumps competem entre si e aumentam a carga cognitiva no checkout. Se voce tem duas
boas ideias, teste uma contra a outra em periodos separados — nao empilhe.

## Passo 2 — Microcopy do bump

O espaco e minusculo. Cada elemento tem funcao unica.

### Estrutura dos 5 elementos

```
[ ] TAG          -> "MAIS VENDIDO"
    TITULO       -> promessa curta, com beneficio, ate ~50 caracteres
    DESCRICAO    -> 1 a 2 linhas, o que e + o resultado
    PRECO        -> De R$ __ Por apenas R$ __
    CHECKBOX     -> frase em primeira pessoa, afirmativa
```

### Titulo

Beneficio, nao categoria. Responde "o que isso faz por mim", nao "o que isso e". Ate ~50
caracteres, sem jargao, sem nome de modulo, sem "bonus exclusivo".

```
RUIM: "Planilha de controle"    BOM: "Saiba o que fazer nos primeiros 7 dias"
RUIM: "Ebook complementar"      BOM: "As 12 substituicoes pra quando bater vontade de desistir"
RUIM: "Aula bonus"              BOM: "Monte o seu em 20 minutos, passo a passo"
```

### Descricao

Uma a duas linhas. Formato: **o que e + pra quem/quando + o resultado.** Nao repita o titulo com
outras palavras, nao liste 6 itens — nao ha espaco e ninguem le.

```
[O que e] um plano dia a dia + [quando] nas 2 primeiras semanas
+ [resultado] pra voce nao travar na primeira duvida
```

### Preco De/Por

Sempre ancore — o bump precisa parecer oportunidade daquele momento, nao item de catalogo. A
ancora precisa ser plausivel: ancora inflada (De R$ 297 por R$ 12) queima credibilidade no exato
momento em que a pessoa esta digitando o cartao.

```
De R$ 37 por apenas R$ 12        |  Adicione por R$ 12 (so nesta pagina)
```

### Texto do checkbox

Primeira pessoa, afirmativa, decisao ja tomada. E onde a pessoa se convence: a frase deve soar
como a voz dela, nao como a sua. Nunca escreva pela negativa ("Nao quero...") — negativa reabre a
decisao do principal.

```
BOM:  "SIM! Quero adicionar o [nome] por apenas R$ 12"
BOM:  "SIM, quero comecar sem travar na primeira semana"
RUIM: "Marque aqui para adicionar o produto adicional"
```

## Passo 3 — Escolher a tag

A tag e o selo curto acima do titulo. Ela nao e enfeite: e o gatilho social que faz o olho parar.

| Tag | Quando usar | Gatilho |
|---|---|---|
| MAIS VENDIDO | Quando o bump realmente tem alto aceite | Prova social |
| RECOMENDADO | Bump que resolve a objecao mais comum | Autoridade |
| LEVE JUNTO | Bump que e a etapa seguinte natural | Conveniencia |
| OFERTA UNICA | Quando o preco so existe ali | Escassez |
| COMPLETE SEU PEDIDO | Bump de kit/pack | Fechamento de conjunto |

Regras:
- **Uma tag so.** Duas viram poluicao.
- **Nao minta.** "Mais vendido" num bump recem-criado e falso e detectavel. Se nao tem dado, use
  "RECOMENDADO" ou "LEVE JUNTO".
- Caixa alta, curta (1 a 3 palavras), cor de contraste alto contra o fundo do checkout.
- Teste a tag isoladamente. Trocar so a tag ja move o aceite de forma perceptivel.

## Passo 4 — Briefing do banner

O banner do bump e horizontal e achatado, porque o espaco do checkout e uma faixa. Ele e visto no
celular, em rolagem rapida, com o dedo ja indo pro botao.

### Especificacao

```
Proporcao:    ~2,4:1 horizontal achatado (ex.: 1200 x 500 px)
Texto:        ate 6 palavras. Idealmente 3
Contraste:    alto — texto claro em fundo escuro ou o inverso
Legibilidade: teste em ~360px de largura. Se nao le no celular, refaca
Paleta:       a do projeto. Bump com cara de anuncio de terceiro derruba confianca
Elemento:     mockup do entregavel OU um simbolo, nunca os dois
Sem:          paragrafo, lista, letra miuda, marca d'agua, foto generica de banco
```

### Briefing modelo pra gerador de imagem

```
Banner horizontal achatado, proporcao 2,4:1, 1200x500px.
Fundo: [cor escura da paleta do projeto] com leve gradiente.
Elemento principal a esquerda: mockup de [entregavel] em [formato].
Texto a direita, no maximo 3 palavras: "[texto curto]".
Tipografia sans-serif pesada, alto contraste, legivel em tela de celular.
Sem texto adicional, sem paragrafos, sem elementos decorativos poluidos.
Espaco negativo generoso. Estetica limpa, de checkout confiavel.
```

O banner **reforca**, nao substitui a microcopy. Se o banner tem o texto inteiro da oferta, ele
vira um bloco de texto em imagem — ilegivel no celular e invisivel pra quem rola rapido.

## Diagnostico — taxa de aceite

A taxa de aceite (quantos compradores marcam o bump) e a metrica unica do bump.

| Faixa de aceite | Leitura |
|---|---|
| Acima de ~35% | Bump muito bem casado com o principal. Considere testar preco um pouco maior |
| ~20% a ~35% | Faixa saudavel. Otimize microcopy e tag, nao troque o produto |
| ~10% a ~20% | Funciona mas esta subaproveitado. Problema geralmente e copy ou preco |
| Abaixo de ~10% | Bump errado. Troque o produto, nao a copy |

Faixas sao referencia de diagnostico, nao meta. Elas variam muito por nicho, ticket e temperatura
do trafego.

### O que fazer quando o aceite esta baixo

Diagnostique nesta ordem — de fora pra dentro. Pare no primeiro que falhar:

1. **O bump e complementar mesmo?** Se concorre com o principal ou parece "mais do mesmo",
   nenhuma copy salva. Troque o produto.
2. **O preco esta entre 30-60%?** Fora da faixa, corrija o preco antes de tudo.
3. **O titulo entrega beneficio ou categoria?** Titulo-categoria e a causa mais comum de aceite
   medio-baixo. Reescreva.
4. **Tem ancora De/Por?** Sem ancora, o bump vira "mais um custo".
5. **A tag esta ausente ou generica?** Adicione ou troque — o teste mais barato de todos.
6. **O banner esta legivel no celular?** Abra em 360px. Se o texto some, o bump esta invisivel.
7. **Ele aparece antes ou depois do botao de pagar?** Abaixo do botao quase ninguem ve. Suba.

Teste **uma variavel por vez**, com o mesmo criterio de volume de `precificacao-lowticket`.

## Armadilhas

**Bump que reabre a decisao do principal** — qualquer coisa que sugira que o principal esta
incompleto sem o bump reduz a conversao total, mesmo com aceite alto.

**Dois ou tres bumps empilhados** — mata a conversao do checkout inteiro.

**Bump com escassez falsa forte** — cronometro e "ultimas unidades" dentro do checkout geram
desconfianca no momento errado.

**Bump caro demais** — quando o bump passa de 60% do principal, ele deixa de ser adicao e vira
comparacao.

**Nao recalcular o ARPU depois de subir o bump** — todo aceite de bump muda o ARPU liquido e,
portanto, o CPA-alvo. Rode `precificacao-lowticket` de novo.

## Saida

```
BUMP ESCOLHIDO
  Produto: __
  Rota: proxima objecao | proxima etapa
  Preco: R$ __ (__% do principal)
  Por que este: __

MICROCOPY
  Tag: __
  Titulo: __
  Descricao: __
  Preco: De R$ __ por R$ __
  Checkbox: __

BANNER
  Briefing pronto pra gerador de imagem (2,4:1)

MEDICAO
  Aceite esperado inicial e impacto estimado no ARPU
  O que testar primeiro (uma variavel)
```

## Proximo passo

Com o bump no ar, rode `precificacao-lowticket` pra recalcular ARPU liquido e CPA-alvo — o bump
muda os dois. Depois monte a esteira pos-compra em `upsell-downsell`, que e o segundo maior ganho
de ARPU. Se o problema real for valor percebido do principal e nao do bump, volte pra
`arquitetura-oferta`.
