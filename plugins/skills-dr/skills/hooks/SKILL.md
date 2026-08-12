---
name: hooks
description: Gera 30 hooks por angulo focados nos 3 primeiros segundos do criativo, usando a formula Angulo + Beneficio (ou Dor) e os 6 tipos de gancho. Use quando o usuario pedir "hooks", "ganchos", "primeiros 3 segundos", "abertura de criativo", "as pessoas nao param no meu anuncio", "hook rate baixo", ou precisar de aberturas novas para um angulo ja definido.
---

# Hooks

Hook e o que acontece nos **3 primeiros segundos**. Nao e a copy inteira, nao e o angulo, nao e o
criativo. E a decisao binaria que o usuario toma sem pensar: continuar ou rolar.

O principio que muda tudo:

> Nao foque em chamar atencao. Foque em se tornar **impossivel de ignorar**.

Chamar atencao e barulho — qualquer flash, grito ou corte rapido faz isso, e o usuario ja
aprendeu a filtrar. Impossivel de ignorar e relevancia: a pessoa reconhece que aquilo e sobre
ela antes de decidir se quer ver. Barulho gera view de 1 segundo. Relevancia gera retencao.

## Pre-requisito

Hook vem **depois** do angulo. Se o usuario ainda nao tem angulos definidos, rode
`banco-de-angulos` antes — sem isso os 30 hooks saem sendo 30 formas de dizer a mesma coisa.

Leia o `CLAUDE.md` do projeto para avatar, dor central, linguagem de mercado e oferta.

## A formula central

```
HOOK = ANGULO + BENEFICIO
   ou
HOOK = ANGULO + DOR
```

O angulo entrega a lente. O beneficio ou a dor entrega o motivo de continuar assistindo.

| Angulo | + Beneficio | + Dor |
|---|---|---|
| "Voce acha que ja e tarde" | "Comecar depois dos 40 tem uma vantagem que ninguem conta" | "Todo ano que voce adia custa mais caro que o anterior" |
| "A industria esconde" | "Existe uma versao disso que custa 10x menos" | "Voce esta pagando por algo que nao precisava" |
| "Momento: foto que assustou" | "A foto do ano que vem pode ser a que voce mostra pros outros" | "Voce apagou a foto e nao resolveu o que apareceu nela" |

Regra: **beneficio para publico morno/quente, dor para publico frio.** Frio ainda nao esta
procurando solucao — precisa reconhecer o problema primeiro. Se estiver em duvida sobre a
temperatura, rode `nivel-consciencia`.

## Os 6 tipos de gancho

Gere hooks percorrendo os 6 tipos. Cada tipo tem uma mecanica psicologica diferente — e por isso
que 30 hooks de 6 tipos e variedade real, e 30 hooks do mesmo tipo e repeticao.

### 1. Noticia / fofoca
Soa como informacao que acabou de circular, nao como anuncio. Ativa a escuta social.

"Descobriram que..." / "Comecou a circular que..." / "Ninguem esta falando sobre o que mudou em..."

### 2. Pergunta paradoxal
Pergunta cuja resposta obvia esta errada. A pessoa fica para descobrir por que.

"Por que quem treina mais as vezes evolui menos?" / "Como alguem ganha mais trabalhando menos horas?"

### 3. Historia
Abre no meio da cena, nunca no comeco. Comecar por "eu sempre fui..." mata o hook.

"No dia que eu recebi aquele exame, eu ainda achava que era normal." / "Ela mandou a mensagem
as 2 da manha e eu li tres vezes."

### 4. Contraintuitivo
Inverte uma crenca que o publico tem como certa.

"Comer mais a noite me fez..." / "Parei de estudar todo dia e melhorei." / "Diminuir o preco
derrubou o lucro."

### 5. Polemica
Toma um lado que gera discordancia. Comentario de raiva tambem e sinal para o algoritmo — mas
polemica desalinhada com a oferta traz o publico errado e queima o criativo.

"A maioria dos [profissionais do nicho] esta ensinando errado." / "Isso que voce chama de
disciplina e so medo."

### 6. Quebra de padrao visual
O gancho nao esta na fala, esta na imagem. Objeto inesperado, enquadramento estranho, movimento
que nao pertence ao feed, cena que exige interpretacao.

## Gancho visual x gancho verbal

Os dois operam **ao mesmo tempo** nos 3 segundos. Um criativo com fala boa e imagem parada perde
para um criativo com fala media e imagem que trava o dedo.

| | Gancho visual | Gancho verbal |
|---|---|---|
| **Opera em** | 0 a 1s | 0 a 3s |
| **Funcao** | Fazer o dedo parar | Fazer a pessoa entender que e sobre ela |
| **Falha tipica** | Abertura em plano estatico, rosto neutro, fundo generico | Frase longa, contexto antes do gancho, "oi gente" |
| **Alavancas** | Movimento, objeto inesperado, texto grande na tela, corte no 1o segundo, enquadramento fechado | Primeira palavra concreta, numero, nome da dor, pergunta |

Regra pratica: escreva o hook verbal **e** descreva o hook visual. Hook entregue sem indicacao
visual e meia entrega — o editor vai improvisar e voce perde os 3 segundos.

Se o hook depende de texto na tela, ele precisa caber em **no maximo 8 palavras** e ser legivel
sem pausar.

## Processo de geracao

1. **Colete os angulos.** Pegue os 5 a 8 angulos top do `banco-de-angulos`.
2. **Escolha o par emocional.** Para cada angulo, decida se ele puxa por beneficio ou por dor —
   ou gere as duas versoes.
3. **Rode os 6 tipos.** Para cada angulo, gere hooks nos 6 tipos de gancho. Nao pule tipo por
   achar que "nao combina" — o hook que nao combina e frequentemente o que abre lago novo.
4. **Use a linguagem literal do avatar.** Se `linguagem-de-mercado` rodou, os hooks saem com as
   frases que o publico usa. Diferenca grande na taxa de identificacao.
5. **Corte para caber.** Reescreva cada hook ate caber em 3 segundos falados — aproximadamente
   **10 a 14 palavras**. Se nao cabe, nao e hook.
6. **Anexe o visual.** Uma linha por hook descrevendo a abertura visual.

## Filtro — os 5 cortes

Depois de gerar 30, aplique nesta ordem. O que sobrar entra em producao.

| Corte | Elimine se |
|---|---|
| **Tempo** | Nao cabe em 3s falados |
| **Especificidade** | Funcionaria para qualquer produto do nicho. Hook generico e hook morto |
| **Comeco frio** | Comeca com saudacao, contexto, "deixa eu te contar", "voce sabia que" |
| **Promessa nua** | Promete o resultado sem gancho ("emagreca 10kg") — vira anuncio, nao hook |
| **Compliance** | Faz afirmacao absoluta de resultado, saude ou renda. Passe por `compliance-criativo` |

Alvo realista: de 30 gerados, 8 a 12 sobrevivem. Isso e sucesso, nao falha.

## Armadilhas

- **Hook bonito, angulo repetido.** 30 hooks lindos do mesmo angulo = 1 teste, nao 30.
- **Contexto antes do gancho.** Toda palavra antes da tensao e desperdicio de segundo.
- **Hook que nao conecta com o corpo.** Se o hook promete uma coisa e o video entrega outra, o
  hook rate sobe e a retencao e a conversao despencam. Isso e pior que hook fraco.
- **Copiar hook de concorrente literal.** Modele a estrutura, escreva a sua frase.

## Saida

```
## Hooks — [oferta]

### Angulo 1: [nome do angulo] | eixo: [dor/desejo/crenca/vilao/momento/identidade]

| # | Hook (verbal) | Tipo | Abertura visual | Temp. |
|---|---------------|------|-----------------|-------|
| 1 | "..."         | contraintuitivo | plano fechado no rosto, corte seco em 0,5s | frio |

[repetir por angulo ate 30 hooks]

### Aprovados apos filtro (8-12)
[lista, com o motivo de cada um ter passado]

### Descartados e por que
[agrupado por corte — util pro usuario calibrar o proximo lote]
```

## Proximo passo

Hook aprovado vira anuncio completo em `copy-de-anuncio` (o hook e a etapa 2 do funil de 4).
Para video de depoimento, leve o hook para `roteiro-ugc`. Para estatico e carrossel, leve para
`criativo-estatico`. Antes de subir, passe por `compliance-criativo`. Se um hook virar vencedor,
gere variacoes em `iterar-vencedor` sem tocar no hook.
