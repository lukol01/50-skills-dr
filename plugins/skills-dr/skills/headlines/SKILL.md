---
name: headlines
description: Gera 30 ou mais headlines por angulo, testadas contra 10 formulas nomeadas, e filtra pras 5 melhores. Use quando o usuario pedir "headline", "headlines", "titulo", "manchete", "chamada", "hook de anuncio", "titulo da pagina", "variacoes de titulo", ou quando precisar de opcoes de abertura pra VSL, LP, advertorial ou criativo.
---

# Headlines

A headline nao vende o produto. Ela vende **a proxima frase**. Toda avaliacao de headline se
reduz a: isso faz o lead ler o que vem depois?

Volume e o metodo. Headline boa nao aparece na terceira tentativa — ela aparece na vigesima
sexta. **Gere 30, filtre pra 5.** Nunca entregue menos de 30.

Leia o `CLAUDE.md` antes. Precisa de: avatar, promessa central, mecanismo (nome incluido), nivel
de consciencia e a linguagem literal do mercado. Se faltar, rode `pesquisa-avatar`,
`linguagem-de-mercado`, `mecanismo-unico` e `nivel-consciencia`.

## A formula base

```
[quem / acao] + [consegue o que] + [em quanto tempo] + [sem o que]
```

Exemplos de montagem:
- "Mulheres acima de 40 estao reduzindo medidas em 21 dias sem cortar carboidrato"
- "Como voltar a dormir a noite inteira em 2 semanas sem remedio controlado"
- "O protocolo de 9 minutos que devolve mobilidade aos joelhos sem academia"

Os quatro slots nao sao todos obrigatorios, mas cada um removido enfraquece:

| Slot | Funcao | Quando pode faltar |
|---|---|---|
| Quem/acao | Qualifica e chama o avatar certo | Quando o veiculo ja segmenta (retargeting) |
| Consegue o que | A promessa. **Nunca falta** | Nunca |
| Em quanto tempo | Torna a promessa concreta e crivel | Quando o prazo real e longo e enfraquece |
| Sem o que | Remove a objecao antes de ela nascer | Quando nao ha sacrificio conhecido no nicho |

O slot "sem o que" e o mais subestimado. Ele carrega a objecao principal do avatar e resolve ela
na headline. Pegue direto das dores levantadas em `pesquisa-avatar`.

## As 10 formulas nomeadas

| # | Formula | Molde | Melhor pra |
|---|---|---|---|
| 1 | **Pergunta** | "Voce ainda [comportamento/dor]?" | Consciencia 1-2, identificacao rapida |
| 2 | **Contraintuitiva** | "Por que [o que todos fazem] esta [piorando o problema]" | Mercado saturado, sofisticacao alta |
| 3 | **Noticia** | "[Descoberta/mudanca] esta fazendo [publico] [resultado]" | Mecanismo novo, advertorial |
| 4 | **Como fazer** | "Como [resultado] em [tempo] sem [sacrificio]" | Consciencia 3, publico pratico |
| 5 | **Erro** | "O erro de [X] que [consequencia] em [publico]" | Publico que ja tentou e falhou |
| 6 | **Lista / numero** | "[N] [coisas] que [resultado]" | Escaneabilidade, conteudo, advertorial |
| 7 | **Comando** | "Pare de [comportamento]. Faca [alternativa]." | Publico ja consciente, retargeting |
| 8 | **Prova / testemunho** | "[Nome], [idade], [resultado] em [tempo]" | Nicho com prova visual forte |
| 9 | **Curiosidade com lacuna** | "O [coisa] que [autoridade] usa e ninguem comenta" | Trafego frio, topo de funil |
| 10 | **Se-entao** | "Se voce [condicao], entao [consequencia/promessa]" | Segmentacao dentro do anuncio |

Regra de geracao: **3 headlines por formula = 30**. Isso garante variedade estrutural, nao so
variacao de palavra. Trinta variacoes da mesma formula nao e um teste — e uma headline com 30
sinonimos.

## Headline e nivel de consciencia

A headline certa depende de onde o lead esta. Rode `nivel-consciencia` antes.

| Nivel | O que a headline precisa fazer | Formulas que funcionam |
|---|---|---|
| **1 — Inconsciente** | Nomear o problema que ele nao sabe que tem | 1 (pergunta), 3 (noticia), 9 (curiosidade) |
| **2 — Consciente do problema** | Prometer solucao pro problema que ele ja sente | 1, 4 (como fazer), 5 (erro) |
| **3 — Consciente da solucao** | Diferenciar SEU caminho dos outros | 2 (contraintuitiva), 4, 6 (lista) |
| **4 — Consciente do produto** | Provar que o seu e melhor e remover risco | 8 (prova), 10 (se-entao), 7 (comando) |
| **5 — Totalmente consciente** | Dar o motivo pra agir agora | 7 (comando), oferta direta |

Erro classico: usar headline de nivel 4 em trafego frio de nivel 1. O nome do produto na headline
com publico que nunca ouviu falar dele nao significa nada.

## A eficacia depende da disposicao em acreditar

> Uma headline nao e boa ou ruim isoladamente. Ela e boa **em relacao ao que o publico ja esta
> disposto a acreditar**.

A mesma promessa — "perder 6kg em 21 dias" — funciona num publico que ja viu 3 conhecidos
conseguirem e falha num publico que nunca viu ninguem conseguir. A headline nao cria crenca; ela
**canaliza crenca existente**.

Consequencias praticas:

- **Sem crenca preliminar, aumente a promessa e voce piora o resultado.** O lead nao acredita e
  sai. A saida e diminuir a promessa ou construir a crenca antes (advertorial, quiz, conteudo).
- **Ancorar num mecanismo aumenta a crenca.** "Em 21 dias" e inacreditavel sozinho; "em 21 dias
  porque [mecanismo]" e crivel. Sempre que a promessa for forte, cole o mecanismo nela.
- **Prova especifica compra crenca.** Numero nao arredondado, nome, idade e cidade elevam a
  disposicao em acreditar mais que qualquer adjetivo.
- **Em nicho queimado, comece pela credibilidade, nao pela promessa.** Formula 2
  (contraintuitiva) e 5 (erro) funcionam porque nao pedem crenca — pedem atencao.

Antes de aprovar a headline, responda: **o que o meu avatar precisaria ja acreditar pra que essa
frase o faca continuar?** Se a resposta for algo que ele nao acredita, a headline nao serve —
mesmo sendo bem escrita.

## Criterios de avaliacao

Pontue cada headline de 0 a 2 em cada criterio. Maximo 14.

| # | Criterio | Pergunta |
|---|---|---|
| 1 | **Especificidade** | Tem numero, prazo ou detalhe concreto? |
| 2 | **Crivel** | O avatar acredita nisso sem esforco? |
| 3 | **Relevancia** | Fala do que ele ja se importa hoje? |
| 4 | **Diferenciacao** | O concorrente poderia usar a mesma frase? Se sim, perde ponto |
| 5 | **Curiosidade** | Abre uma lacuna que so a proxima frase fecha? |
| 6 | **Clareza** | Entende de primeira leitura, sem reler? |
| 7 | **Compliance** | Passa em revisao de plataforma sem afirmacao proibida? |

Corte automatico, independente da nota:
- Nota 0 em **clareza** ou em **compliance** → descartada
- Nota 0 em **diferenciacao** → descartada (headline generica nao testa nada)

Entregue as 5 de maior pontuacao, garantindo que venham de **pelo menos 3 formulas diferentes**.
Cinco variacoes da mesma formula nao geram aprendizado no teste.

## Palavras saturadas — evite

Palavras que o nicho gastou perdem forca por excesso de exposicao. Sao ruido, nao promessa.

**Genericas de mercado:** segredo, revolucionario, incrivel, transformador, definitivo,
comprovado (sem prova junto), unico no mercado, exclusivo, imperdivel, chocante, milagroso.

**Por nicho — sinal de que voce esta repetindo o concorrente:**
- Emagrecimento: "seque a barriga", "acelere o metabolismo", "chá que emagrece"
- Renda extra: "trabalhe de casa", "renda passiva", "ganhe dinheiro na internet"
- Relacionamento: "reconquiste", "gatilhos mentais no amor"
- Saude 40+: "energia dos 20 anos", "juventude de volta"

Como testar saturacao: rode `espionagem-biblioteca` e conte quantos concorrentes usam a palavra.
**Se mais de 3 usam, ela nao diferencia.** Substitua pela linguagem literal do avatar levantada
em `linguagem-de-mercado` — a palavra que o cliente usa quase sempre e mais especifica e menos
gasta que a palavra que o mercado usa.

## Processo — gerar 30 e filtrar 5

1. **Fixe o angulo.** Uma rodada de 30 = um angulo. Pra outro angulo, nova rodada. Puxe do
   `banco-de-angulos`.
2. **Preencha a formula base** com os 4 slots pro angulo escolhido. Esse e o material bruto.
3. **Gere 3 por formula**, percorrendo as 10 na ordem. Nao pule formula porque "nao combina" —
   a incombinacao as vezes produz o melhor resultado.
4. **Injete linguagem literal.** Reescreva pelo menos 10 das 30 usando expressoes exatas do
   avatar, nao suas.
5. **Filtre saturacao.** Marque e reescreva toda headline com palavra da lista acima.
6. **Pontue as 30** na tabela de 7 criterios.
7. **Aplique os cortes automaticos.**
8. **Selecione as 5** garantindo diversidade de formula.
9. **Declare a crenca necessaria** de cada uma das 5: o que o lead precisa ja acreditar.

## Saida

1. **Angulo declarado** — uma linha
2. **Tabela das 30** — colunas: #, formula, headline, nota total
3. **As 5 finalistas** — headline, formula, nota, nivel de consciencia alvo, e a crenca
   preliminar que ela exige
4. **Variacoes de teste** — pra cada finalista, uma versao curta (ate 8 palavras, pra criativo)
   e uma longa (pra pagina ou VSL)
5. **Palavras descartadas** — quais termos saturados foram evitados e o que entrou no lugar

## Proximo passo

- Headline pra dobra de pagina: `pagina-de-vendas`.
- Headline pra abertura de VSL (lembre: a lead se escreve por ultimo): `vsl-longa`.
- Headline editorial: `advertorial` — formulas 3, 5 e 6 sao as que mantem o tom.
- Novo angulo pra outra rodada de 30: `banco-de-angulos`.
- Antes de subir criativo: `compliance-criativo`.
