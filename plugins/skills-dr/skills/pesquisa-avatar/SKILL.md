---
name: pesquisa-avatar
description: Pesquisa de avatar em 4 pilares (persona, mercado, oferta, autoridade) com dores em linguagem nativa. Use quando o usuario for comecar uma oferta nova, precisar entender o publico antes de escrever copy, pedir "pesquisa de avatar", "quem e meu publico", "pesquisa de mercado", ou quando a copy estiver saindo generica por falta de repertorio.
---

# Pesquisa de Avatar — 4 pilares

> Bloqueio criativo e falta de repertorio, nao falta de talento. Copy generica quase sempre
> e sintoma de pesquisa rasa.

Antes de comecar: leia o `CLAUDE.md` do projeto se existir. Se nao existir, sugira rodar
`contexto-da-oferta` primeiro — esta skill preenche o pilar Persona daquele arquivo.

## Escopo — decida a profundidade antes

Pergunte ao usuario o que ele precisa, e ajuste:

| Situacao | Pilares a cobrir |
|---|---|
| Oferta nova do zero | Os 4, completos |
| Ja tem produto, vai escrever copy | Persona + Mercado |
| Vai modelar concorrente | Mercado + Oferta |
| Tem expert real e vai escrever historia | Autoridade + Persona |

Nao rode os 4 pilares completos por default. Pesquisa inflada atrasa producao.

## Pilar 1 — PERSONA

Levante, em ordem de impacto na copy:

**Demografia basica:** idade, genero, escolaridade, profissao, faixa de renda.

**Dor:**
- O que tira o sono dela
- Como ela descreve o problema em voz alta (frase literal, nao parafraseada)
- Ha quanto tempo convive com isso
- O que ja tentou e falhou — e de quem ela culpa esse fracasso

**Desejo:**
- O que ela quer alcancar
- Como imagina a vida com o problema resolvido (cena concreta, nao abstracao)
- Qual a definicao de sucesso dela

**Crencas:**
- O que ela acredita sobre o mercado, sobre a solucao, sobre si mesma
- A crenca profunda que impede a compra
- Por que ela duvida que va funcionar pra ela especificamente

**Contexto:**
- Rotina convivendo com o problema
- Onde ela esta quando consome conteudo do nicho (cama, onibus, almoco)
- Que produtos do nicho ja comprou
- Que vilao ela detesta (pessoa, industria, ideia)

### Regra de linguagem nativa

Cada dor e desejo deve ser registrado **na frase que ela mesma usaria**, nao na sua traducao.

- Errado: "insatisfacao com a imagem corporal"
- Certo: "eu abro o armario, vejo a calca que amo e nem tento mais vestir"

Se voce nao tem a frase literal, marque `[FALTA — minerar]` e rode `linguagem-de-mercado`.

## Pilar 2 — MERCADO

**Estado atual:** como o mercado esta hoje, o que cansou o publico, quais deficiencias ninguem
resolveu, que tendencia os concorrentes ainda nao viram.

**Concorrentes:** liste por relevancia. Para cada um — modelo de negocio (perpetuo, lancamento,
recorrencia, mentoria, fisico), canais onde anuncia, precificacao da esteira, pontos fortes e
fracos.

**O que esta funcionando no nicho agora:** angulos dos anuncios, big ideas, mecanismos, tipos de
headline, formatos de pagina, garantias oferecidas, bonus empilhados, argumentos de ancoragem.

Para preencher este pilar sem ferramenta paga, rode `espionagem-biblioteca` e `mapa-concorrentes`.

## Pilar 3 — OFERTA

Nome e big idea. Promessa principal. Se atende necessidade ou desejo. Problemas que resolve.
Caracteristicas vs beneficios. Transformacao em uma frase. Diferencial real vs concorrencia.
Mecanismo unico do produto. Tempo ate o primeiro resultado. Estrutura de entrega. Quantas
pessoas ja aplicaram e tiveram resultado. Objecoes principais. Argumentos de ancoragem de valor.

Se o mecanismo estiver vago, pare e rode `mecanismo-unico` antes de seguir.

## Pilar 4 — AUTORIDADE / EXPERT

Levante so quando houver expert real aparecendo na copy.

Por que faz o que faz. Como comecou. Vida antes do resultado. Como se sentia. Maior desafio no
inicio. Pior momento (o de maior peso emocional). Momento da virada. Diferenciais reais. Por que
outros nao chegaram la. Provas concretas da promessa. Episodios marcantes. Como explicaria o
metodo para uma crianca de 8 anos.

> A pesquisa do expert e insumo, nao pauta. Quem ele e factualmente e quem ele sera na copy
> podem divergir — mas a divergencia precisa ser consciente e registrada, nunca acidental.

## Onde achar a voz real do publico

Em ordem de qualidade do sinal:

1. **Comentarios do YouTube** em videos que tratam da dor — costuma render mais que pesquisa interna
2. **Comentarios Instagram / TikTok** em conteudo do nicho
3. **Reddit, foruns, grupos de Facebook e Telegram** — infiltracao, leitura passiva
4. **Avaliacoes de livros na Amazon** sobre o tema — texto longo e articulado
5. **Reclame Aqui** — frustracao real com concorrentes, objecoes prontas
6. **Autocomplete do Google** — expressao generica do nicho + cada letra de A a Z
7. **Google Trends** — volume e sazonalidade

> O melhor copywriter do seu produto e o proprio publico. Ao inves de inventar historias,
> encontre historias reais nesses canais e use como storytelling.

## Perfil avatarizado (tecnica de medio prazo)

Crie um perfil novo em rede social simulando o comportamento do avatar: mesmas buscas, mesmo
conteudo consumido, mesmas contas seguidas. Em 1-2 semanas o algoritmo passa a entregar o que
o avatar consome — voce enxerga o nicho de dentro, incluindo os anuncios que ele recebe.

Vale montar no inicio de qualquer operacao nova. O custo e zero e o retorno e continuo.

## Saida

Entregue em markdown com um heading por pilar rodado. Ao final, sempre:

**Dores em linguagem nativa** — lista das frases literais coletadas, com a fonte de cada uma.

**Desejos em linguagem nativa** — mesma coisa.

**Lacunas** — o que ficou `[FALTA]` e qual skill do pack resolve.

Ofereca gravar o resultado no `CLAUDE.md` do projeto.

## Criterio de qualidade

A pesquisa esta pronta quando voce consegue escrever uma frase que faca o avatar pensar
*"parece que isso foi escrito pra mim"* — usando so palavras que ele mesmo usou.

Se todas as dores coletadas estao em linguagem de marketing e nenhuma em linguagem de gente,
a pesquisa nao esta pronta. Volte pras fontes.
