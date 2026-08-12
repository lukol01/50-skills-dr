---
name: criativo-estatico
description: Cria conceitos de anuncio estatico e carrossel com headline na imagem, legenda e prompt de geracao de imagem pronto para usar. Use quando o usuario pedir "criativo estatico", "anuncio de imagem", "ideia de imagem pro anuncio", "prompt de imagem", "carrossel", "print de conversa", "antes e depois", ou nao tiver como gravar video.
---

# Criativo Estatico

Estatico e o formato mais subestimado do trafego direto. Produz rapido, testa barato, escala
sem criador, e em varios nichos ganha do video em CPA. E o formato de escolha quando voce
precisa validar **angulo** sem pagar producao.

Regra que organiza tudo: **no estatico, o texto na imagem e o criativo.** A imagem existe para
sustentar a frase, nao o contrario. Estatico bonito com headline fraca perde para estatico feio
com headline certa.

## Anatomia do estatico

| Elemento | Peso | Regra |
|---|---|---|
| **Headline na imagem** | ~70% | O elemento mais importante. Sozinha, precisa fazer parar |
| **Frase de apoio** | ~15% | Uma linha. Qualifica ou aprofunda. Opcional |
| **Elemento visual** | ~10% | Sustenta a frase. Nunca compete com ela |
| **Legenda (primary text)** | ~5% | Quase ninguem le antes de olhar a imagem. Vem de `copy-de-anuncio` |

Se a pessoa entende a imagem com o som desligado, sem ler a legenda, e sem clicar — o estatico
esta certo.

## Formula de headline para estatico

```
HEADLINE = [SUJEITO ESPECIFICO] + [TENSAO OU VIRADA] + [SEM PROMESSA ABSOLUTA]
```

Aplicada:

| Fraca | Forte |
|---|---|
| "Emagreca de forma saudavel" | "Nao era o carboidrato" |
| "Aprenda a investir" | "R$ 200 por mes. Foi assim que comecou." |
| "Curso de ingles online" | "Voce entende. Voce so trava na hora de falar." |
| "Melhore sua saude aos 50" | "O exame veio normal. E ela continuou cansada." |

Restricoes duras:
- **Maximo 8 palavras** na headline principal
- Zero jargao. Zero adjetivo vazio ("incrivel", "revolucionario")
- Frase completa e legivel em **1 segundo**
- Nao pode caber no anuncio de um concorrente sem alteracao

## 8+ conceitos visuais nomeados

Cada conceito e um formato. Teste conceito antes de testar headline — formato pesa mais.

| # | Conceito | Como e | Melhor para |
|---|---|---|---|
| 1 | **Comparacao lado a lado** | Tela dividida, esquerda x direita, rotulos curtos | Contraintuitivo, "o jeito errado x o certo" |
| 2 | **Print de conversa** | Balao de mensagem estilo app de chat, 2 a 4 mensagens | Objecao, fofoca, prova social, historia |
| 3 | **Captura de tela de app ou notas** | Print de bloco de notas, calendario, planilha, extrato borrado | Renda, organizacao, metodo, lista pessoal |
| 4 | **Manchete** | Layout de portal de noticia, tarja, fonte serifada | Noticia, autoridade, publico frio |
| 5 | **Antes e depois** | Dois estados do mesmo objeto ou situacao | Transformacao — CUIDADO em saude/estetica, ver abaixo |
| 6 | **Lista / checklist** | 3 a 5 itens curtos, marcadores, fundo liso | Diagnostico, "quantos desses voce tem" |
| 7 | **Objeto em destaque** | Um objeto isolado, fundo limpo, escala inesperada | Produto fisico, mecanismo, curiosidade |
| 8 | **Texto puro de alto contraste** | So tipografia, fundo solido, zero imagem | Polemica, pergunta, teste barato de angulo |
| 9 | **Anotacao sobre foto** | Foto real com circulo, seta e texto manuscrito por cima | Demonstracao, "olha isso aqui" |
| 10 | **Meme / formato nativo** | Estrutura reconhecivel da plataforma | Publico jovem, nicho com cultura propria |

Conceito 8 (texto puro) e o mais barato de produzir e o melhor para **validar angulo**. Rode ele
primeiro quando houver duvida sobre qual angulo vence.

Conceito 5 (antes e depois) em saude, estetica, peso ou renda e a categoria que mais reprova e
mais gera problema legal. So use com material real, com consentimento, e passe obrigatoriamente
por `compliance-criativo`.

## Prompt de geracao de imagem

O prompt precisa descrever a **cena**, nao o anuncio. Nunca peca ao gerador que escreva a
headline — modelos de imagem erram texto. Gere a imagem limpa e componha o texto por cima.

Estrutura do prompt:

```
[TIPO DE IMAGEM] de [SUJEITO CONCRETO], [ACAO OU ESTADO],
[AMBIENTE COM 2-3 DETALHES REAIS],
[LUZ], [ANGULO DE CAMERA], [ESTILO],
[ESPACO NEGATIVO PARA O TEXTO],
proporcao [4:5 / 1:1 / 9:16].
Sem texto na imagem. Sem marca dagua. Sem logotipo.
```

Exemplo aplicado (nicho generico de saude 40+):

```
Foto realista de uma mulher de cerca de 50 anos sentada na beira da cama de manha,
maos apoiadas nos joelhos, expressao de cansaco. Quarto comum de casa brasileira,
luz natural entrando pela janela, cobertor amassado. Luz suave e difusa,
camera na altura dos olhos, estilo documental, sem pose.
Metade superior do quadro com area limpa para texto.
Proporcao 4:5. Sem texto na imagem, sem marca dagua, sem logotipo.
```

Regras de prompt que mudam o resultado:

- **Concreto vence adjetivo.** "Cobertor amassado" faz mais que "ambiente autentico".
- **Peca espaco negativo** onde a headline vai entrar. Sem isso a composicao briga com o texto.
- **"Estilo documental", "sem pose", "luz natural"** afastam a estetica de banco de imagem, que
  o feed le como anuncio.
- **Especifique a proporcao** no prompt e no export.
- **Nao gere rosto de pessoa real, celebridade ou figura publica.** Alem de reprovar, e
  violacao de direito de imagem.
- **Nao gere imagem que simule resultado clinico ou corporal.** Antes e depois gerado por IA em
  saude e estetica e afirmacao falsa.

Entregue sempre **2 variacoes de prompt** por conceito: uma mais realista, outra mais grafica.

## Legibilidade em mobile

O criativo vai ser visto em uma tela de celular, com o polegar em movimento, muitas vezes no
sol. Regras nao negociaveis:

| Regra | Especificacao |
|---|---|
| **Contraste** | Texto e fundo com contraste alto. Se em escala de cinza a frase some, refaca |
| **Tamanho de fonte** | Headline ocupa no minimo 1/8 da altura do criativo. Teste: legivel numa miniatura de 200px |
| **Area segura** | Deixe ~14% livres no topo e ~20% na base para 9:16 (interface cobre). Em 4:5, ~8% em cada borda |
| **Peso** | Bold ou extrabold na headline. Fonte fina some no feed |
| **Fundo atras do texto** | Se a imagem for movimentada, use tarja solida ou escurecimento por tras da frase |
| **Quantidade de texto** | Headline + apoio. Se tem 3 blocos de texto, virou panfleto |
| **Uma cor de destaque** | No maximo uma. Duas competem |

Teste final obrigatorio: reduza o criativo a 25% do tamanho e olhe. Se a headline nao e legivel,
nao sobe.

## Carrossel de 5 slides

Carrossel converte por um motivo mecanico: cada swipe e um microcompromisso. A tecnica que
sustenta o swipe e **terminar cada slide com frase inconclusiva** — o slide fecha no meio da
ideia e a resolucao esta no proximo.

| Slide | Funcao | Termina com |
|---|---|---|
| **1. Gancho visual** | Para o dedo. Headline forte, visual limpo. Sinalize que ha mais (seta, "1/5") | Frase que abre pergunta: "E nao era o que eu achava." |
| **2. Identificacao** | A cena do problema. O leitor se reconhece | "So que tem uma parte que ninguem conta:" |
| **3. Dor** | O custo de continuar assim. Concreto, nao dramatico | "Ate eu descobrir uma coisa simples." |
| **4. Virada** | O insight, o mecanismo, o que muda | "Funciona assim:" |
| **5. Chamada** | O que fazer agora. CTA claro, destino nomeado | CTA fecha — este e o unico slide que conclui |

Regras do carrossel:
- Mesma familia visual nos 5 slides (mesma fonte, paleta e grid). Coerencia sinaliza serie.
- **Menos texto a cada slide**, nao mais. O leitor esta acelerando.
- Slide 1 precisa funcionar como estatico sozinho — muita gente nao desliza.
- Numere (1/5, 2/5). Numeracao aumenta a taxa de conclusao.
- Nao repita a headline do slide 1 no slide 5.

## Armadilhas

- **Imagem bonita, headline generica.** O erro mais caro. Gaste o esforco na frase.
- **Texto do gerador de imagem.** Sempre componha o texto por cima, nunca peca ao modelo.
- **Estatico com cara de post de marca.** Logo grande, paleta corporativa, tipografia de marca —
  o feed identifica como anuncio antes do gancho.
- **Testar 5 headlines no mesmo conceito.** Formato pesa mais: teste 5 conceitos com a mesma
  headline primeiro.
- **Esquecer a area segura em 9:16.** A headline some atras da interface de stories.

## Saida

```
## Criativos estaticos — [oferta]

### Conceito [n]: [nome do conceito]
**Angulo:** [do banco-de-angulos]  **Temperatura:** [fria/morna/remarketing]

**Headline na imagem:** "..."          (n palavras)
**Frase de apoio:** "..."              (opcional)
**Descricao da composicao:** [onde entra cada elemento, onde fica o espaco negativo]

**Prompt de imagem — variacao realista:**
```
[prompt completo]
```
**Prompt de imagem — variacao grafica:**
```
[prompt completo]
```

**Legenda (primary text):** [ou remissao a copy-de-anuncio]
**Proporcoes a exportar:** 4:5 (feed), 1:1 (feed quadrado), 9:16 (stories/reels)
**Checagem de legibilidade:** contraste / fonte / area segura — item a item

---

### Carrossel: [tema]
| Slide | Headline | Visual | Frase inconclusiva final |
|---|---|---|---|
```

Entregue no minimo **3 conceitos distintos** por rodada, sempre de formatos diferentes.

## Proximo passo

Headline sai melhor se `hooks` rodou antes. Legenda em `copy-de-anuncio`. Antes de subir,
`compliance-criativo` — obrigatorio se usou antes e depois ou afirmacao de resultado. Estatico
que performa gera variacoes em `iterar-vencedor`. Para adaptar por publico, veja
`angulo-por-temperatura`.
