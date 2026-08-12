---
name: angulo-por-temperatura
description: Adapta o mesmo produto em criativos diferentes para publico frio, morno e remarketing, definindo contexto, prova, CTA e estrutura de cada um. Use quando o usuario disser "publico frio", "remarketing", "criativo pra quem ja visitou", "topo e fundo de funil", "meu remarketing nao converte", "temperatura de publico", ou estiver rodando o mesmo anuncio em todas as campanhas.
---

# Angulo por Temperatura

Mesmo produto, mesma oferta, mesmo mecanismo. Criativos diferentes.

## O erro que essa skill corrige

Rodar o mesmo criativo em frio, morno e remarketing. Acontece por economia de producao e custa
caro nos dois sentidos:

- **No frio**, o criativo de fundo assume contexto que a pessoa nao tem. Ela ve "ultimas vagas"
  sem saber do que se trata. CTR baixo, CPM alto.
- **No remarketing**, o criativo de topo repete uma explicacao que a pessoa ja viu. Ela ja sabe
  o que e — o que falta e motivo para agir agora. Frequencia sobe, conversao nao.

O criativo unico parece eficiente e e a forma mais comum de desperdicar verba em operacao que
ja tem trafego.

Temperatura e a versao operacional de nivel de consciencia. Se o usuario ainda nao mapeou onde o
publico esta, rode `nivel-consciencia` antes — ele define o **conteudo**; esta skill define a
**execucao por campanha**.

## Tabela mestre — o que dizer em cada temperatura

| | **FRIO** | **MORNO** | **REMARKETING** |
|---|---|---|---|
| **Quem e** | Nunca ouviu falar de voce. Pode nem saber que tem o problema | Ja interagiu, viu conteudo, seguiu, assistiu parte do video | Visitou pagina, iniciou checkout, abandonou, viu VSL ate o fim |
| **Consciencia** | Inconsciente ou consciente do problema | Consciente da solucao | Consciente do produto |
| **O que ele precisa** | Reconhecer o problema | Acreditar que existe caminho | Um motivo para decidir agora |
| **O que dizer** | Nomeie a dor. Conte a historia. Mostre que ele nao esta sozinho | Explique o mecanismo. Mostre por que e diferente do que ele ja tentou | Trate a objecao. Reforce garantia, prazo e o que ele perde ao adiar |
| **O que NAO dizer** | Preco, nome do produto, "vagas", "garantia de 7 dias" | Explicacao basica do problema (ele ja sabe) | Historia longa de descoberta (ele ja ouviu) |
| **Contexto necessario** | Alto — construa do zero | Medio — retome sem repetir | Baixo — entre direto |
| **Densidade de prova** | Baixa. Uma prova, tipo social ("muita gente esta passando por isso") | Alta. Mecanismo, dado, demonstracao, caso | Media, mas especifica: prova que mata a objecao dele |
| **Agressividade do CTA** | Baixa. Indireto: "entenda", "veja o video" | Media. Valor + prova: "assista os 12 min" | Alta. Direto + escassez real: "termine seu pedido" |
| **Tempo ate a oferta** | Nunca no criativo. A oferta e na pagina | Mencao no final, sem detalhe | Imediato. A oferta e o assunto |
| **Duracao ideal** | 30-60s (video) / precisa de espaco pra construir | 20-45s | 8-20s |
| **Angulo** | Dor, momento de vida, vilao, historia | Crenca limitante, mecanismo, contraintuitivo | Objecao, urgencia, prova, identidade |

## Estrutura de criativo por temperatura

### FRIO

```
[0-3s]   GANCHO — dor ou noticia. Zero mencao a produto
[3-15s]  IDENTIFICACAO — cena concreta. "Isso sou eu"
[15-35s] AMPLIACAO — por que isso acontece, por que nao e culpa dele
[35-50s] ABERTURA DE CAMINHO — existe uma explicacao/metodo. Sem detalhar
[50-60s] CTA INDIRETO — "ve o video completo" / "entenda como funciona"
```

Regra do frio: **o criativo nao vende, qualifica.** Se ele saiu parecendo anuncio de produto,
esta errado. O sucesso e a pessoa clicar querendo entender, nao querendo comprar.

Angulos que funcionam: dor especifica, momento de vida, vilao (categoria, nunca nome),
contraintuitivo forte.

### MORNO

```
[0-3s]   GANCHO — pode assumir que ele conhece o problema. Va pro contraintuitivo
[3-12s]  RETOMADA CURTA — uma linha reconectando ao problema, sem reexplicar
[12-30s] MECANISMO — o que e diferente. Aqui mora a decisao
[30-40s] PROVA — demonstracao, dado, caso, tempo de mercado
[40-45s] CTA COM VALOR OU PROVA
```

Regra do morno: **e aqui que o mecanismo unico trabalha.** Se a oferta nao tem mecanismo claro,
o morno vira frio requentado. Rode `mecanismo-unico`.

Angulos que funcionam: "voce ja tentou X e nao funcionou porque...", comparacao com a
alternativa comum, quebra de crenca.

### REMARKETING

```
[0-2s]   GANCHO DE RECONHECIMENTO — assume que ele lembra. "Voce viu isso e nao terminou"
[2-8s]   OBJECAO NOMEADA — a duvida especifica que travou
[8-15s]  RESOLUCAO — garantia, prazo, prova, facilidade, o que ele perde ao adiar
[15-20s] CTA DIRETO + ESCASSEZ REAL
```

Regra do remarketing: **um criativo por objecao.** Preco, tempo, ceticismo, "vou ver depois",
"nao e pra mim". Cinco criativos curtos batendo objecoes distintas ganham de um criativo longo
tentando resolver todas.

Escassez precisa ser verdadeira. Contador falso e publicidade enganosa — ver
`compliance-criativo`.

## Como estruturar a campanha

| | Frio | Morno | Remarketing |
|---|---|---|---|
| **Publico** | Amplo, interesse, lookalike | Engajamento, video view parcial, seguidores, lista fria | Visitantes de pagina, video 75%+, checkout iniciado, carrinho |
| **Distribuicao de verba** | Maior parte. E onde o volume novo entra | Fatia media | Menor fatia — publico e pequeno por definicao |
| **Volume de criativos** | Alto. E onde a saturacao acontece mais rapido | Medio | Baixo, mas um por objecao |
| **Frequencia alvo** | Baixa. Frequencia alta no frio e desperdicio | Media | Alta e aceitavel — a repeticao ajuda |
| **Janela** | Continua | 7 a 30 dias | 1 a 14 dias, decrescente em agressividade |
| **Metrica de leitura** | CPM, hook rate, CTR, custo por clique qualificado | Retencao, CTR, custo por visita a pagina | CPA, ROAS, taxa de recuperacao |

Erro estrutural comum: **remarketing com verba grande demais.** O publico e finito. Verba alta
em publico pequeno inflaciona frequencia, queima a lista e o ROAS aparente engana — muita
daquela venda ia acontecer de qualquer jeito. Leia remarketing como recuperacao, nao como
aquisicao.

## Adaptando um criativo existente

Quando o usuario ja tem um criativo bom e quer as 3 versoes:

1. **Identifique a temperatura nativa dele.** Quase sempre e morno, porque foi escrito pensando
   em explicar.
2. **Para frio:** remova toda mencao a produto, preco e oferta. Alongue a identificacao. Troque
   o CTA por indireto. Troque o gancho por dor ou noticia.
3. **Para remarketing:** corte o comeco inteiro. Comece na virada. Adicione objecao nomeada.
   Troque o CTA por direto. Corte a duracao pela metade ou mais.
4. **Isole a variavel.** Cada versao muda o que a temperatura exige e nada mais — assim voce
   sabe se a queda foi da temperatura ou de outra coisa. Ver `iterar-vencedor`.

Atalho de alto retorno: o **recorte de remarketing** e quase gratuito. Pegue os 15s mais fortes
do criativo de morno, adicione 3s de gancho de reconhecimento e um CTA direto. Pronto.

## Armadilhas

- **Achar que remarketing e so "lembrete".** Remarketing sem objecao tratada e frequencia paga.
- **Usar prova pesada no frio.** Dado tecnico em publico inconsciente nao convence, cansa.
- **Falar de preco no frio.** Ancora antes de haver desejo destroi a conversao.
- **Mesmo gancho nas 3.** O gancho e a peca que mais precisa mudar por temperatura.
- **Criativo de morno sem mecanismo.** Vira frio mais longo.
- **Ignorar que o frio alimenta os outros dois.** Se o frio para, o morno e o remarketing secam
  em dias. Nao corte o topo para "otimizar CPA".

## Saida

```
## Criativos por temperatura — [oferta]

### Diagnostico atual
Criativos rodando: [n] | Temperaturas cobertas: [quais] | Lacuna: [qual]

### FRIO
Angulo: | Gancho: | Duracao: | CTA: | Publico: 
[estrutura completa com timestamps]
O que NAO aparece neste criativo: 

### MORNO
[idem, com mecanismo explicitado]

### REMARKETING
Objecao tratada: [uma por criativo]
[idem, versao curta]
[repetir por objecao — minimo 3]

### Estrutura de campanha sugerida
[tabela: publico, verba relativa, criativos, metrica de leitura]

### O que reaproveitar
[quais recortes do criativo existente viram qual temperatura]
```

## Proximo passo

Angulos por temperatura saem de `banco-de-angulos`; ganchos de `hooks`; o texto de cada versao
de `copy-de-anuncio`. Se o morno esta fraco, o problema costuma ser mecanismo — rode
`mecanismo-unico`. Para produzir as 3 versoes a partir de um vencedor, use `iterar-vencedor`.
Antes de subir, `compliance-criativo`.
