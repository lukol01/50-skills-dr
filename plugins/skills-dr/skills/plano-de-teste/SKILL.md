---
name: plano-de-teste
description: Monta a matriz do que testar na semana, ordenada por prioridade de impacto, com uma variavel isolada por teste e volume minimo por celula. Use quando o usuario perguntar "o que eu testo agora", "como testar criativo", "plano de teste da semana", "quantos testes rodar juntos", ou quando a conta estagnou e ele nao sabe onde mexer.
---

# Plano de Teste

Operacao que testa tudo ao mesmo tempo nao aprende nada. Operacao que testa a coisa errada
aprende algo que nao muda o resultado.

Um plano de teste resolve as duas coisas: define **o que** testar (por impacto) e **como** testar
(sem poluir a leitura).

## A hierarquia de impacto

Teste sempre de cima pra baixo. Cada nivel tem teto de ganho muito maior que o de baixo.

| # | Nivel | Ganho tipico se acertar | Custo de testar |
|---|---|---|---|
| 1 | **Oferta** — o que e vendido, por quanto, com que bump/upsell/garantia | Multiplica o resultado | Alto (produzir e refazer pagina) |
| 2 | **Angulo / criativo** — dor atacada, big idea, hook, formato | Muda a curva | Medio |
| 3 | **Publico** — segmentacao, exclusoes, lookalike, aberto | Ajusta a curva | Baixo |
| 4 | **Lance / estrutura** — CBO x ABO, teto de lance, numero de conjuntos | Melhora eficiencia | Baixo |
| 5 | **Detalhe de configuracao** — posicionamento, CTA, horario, texto do botao | Marginal | Baixo |

**Por que testar detalhe antes de oferta e desperdicio:** trocar CTA num funil cuja oferta nao
converte melhora um numero que nao importa. Voce gasta a semana de teste, o volume de trafego e a
paciencia pra mover 2% de uma etapa que nao e o gargalo. Enquanto isso, a oferta errada continua
sendo o teto real de tudo.

Regra: **so desca de nivel quando o de cima estiver funcionando.** Se a oferta nao vende com
nenhum angulo, nao teste publico. Se nenhum criativo passa do CPA-alvo, nao teste lance.

Cruze com `diagnostico-de-conta`: a etapa do funil que esta vazando aponta o nivel a testar.
Vazamento em CTR → nivel 2. Vazamento em pagina → nivel 1. CPA ok mas caro → niveis 3 e 4.

## Isolar uma variavel por teste

Cada teste muda **uma coisa**. O resto fica identico.

Se voce sobe um criativo novo com copy nova, publico novo e lance novo, e ele vende, voce nao
aprendeu nada — nao sabe qual das quatro mudancas causou. E nao consegue repetir.

O que "identico" significa na pratica:
- Mesmo conjunto ou conjuntos gemeos (mesma segmentacao, mesmo lance, mesmo orcamento)
- Mesma URL de destino e mesma pagina
- Mesmo periodo (comecar em dias diferentes contamina a comparacao)
- Mesmo formato, quando a variavel nao e o formato

Excecao unica: teste de **conceito** no comeco de uma oferta, quando voce ainda esta procurando
qualquer coisa que funcione. Ai vale variar bloco inteiro (angulo + criativo + copy) pra achar
direcao. Mas assuma que o resultado nao e conclusivo e refaca isolando depois.

## Quantos testes em paralelo

Depende do orcamento, nao da vontade.

```
Celulas simultaneas maximas = orcamento diario total / (CPA-alvo x 3)
```

Cada celula precisa de gasto suficiente pra gerar decisao (ver volume minimo abaixo). Rodar mais
celulas que o orcamento aguenta produz um monte de objeto em "pouco gasto", nenhum conclusivo, e
uma semana perdida.

Exemplo ilustrativo: orcamento diario de R$ 300, CPA-alvo de R$ 20. Cada celula precisa de
aproximadamente R$ 60 acumulados pra decidir. Em 2 dias, R$ 600 rodam 10 celulas ate o ponto de
decisao. Rodar 25 criativos nesse orcamento e desperdicio garantido.

Regras adicionais:
- **Um teste de nivel alto por vez.** Nao teste oferta nova e estrutura nova na mesma semana.
- Testes de niveis diferentes podem coexistir se estiverem em campanhas separadas.
- Mantenha a campanha vencedora rodando **fora** do teste, intocada (`matar-ou-escalar`).

## Volume minimo por celula

Nenhuma celula produz decisao antes de:

| Criterio | Minimo |
|---|---|
| Gasto acumulado | 3x o CPA-alvo (para concluir "nao funciona") |
| Vendas | 3+ vendas (para concluir "funciona") |
| Dias corridos | 2 dias completos, pra cobrir variacao de dia da semana |

Uma venda nao valida criativo. Duas tambem nao. Trate resultado abaixo do minimo como
inconclusivo e diga isso na saida — nao arredonde pra conclusao.

## Montando a matriz semanal

Processo:

1. **Ler o estado** — rode `diagnostico-de-conta`. Qual etapa vaza? Qual nivel da hierarquia isso
   aponta?
2. **Consultar o registro** — o que ja foi testado? Nao repita teste concluido (ver abaixo).
3. **Escolher o nivel** — o mais alto que ainda tem hipotese nao testada.
4. **Formular hipoteses** — cada uma como frase falsificavel: "se eu [mudanca], entao [metrica]
   melhora, porque [razao]". Hipotese sem "porque" e chute.
5. **Calcular quantas celulas cabem** no orcamento.
6. **Montar a matriz** e definir o dia de leitura.

Formato da matriz:

```
SEMANA DE [data]  |  Oferta: [nome generico]  |  CPA-alvo: [valor]
Orcamento de teste/dia: [valor]  |  Celulas: [n]

| # | Nivel | Hipotese | Variavel isolada | Constantes | Celulas | Verba/dia | Metrica de decisao | Ler em |
|---|-------|----------|------------------|------------|---------|-----------|--------------------|--------|
| 1 |   2   | ...      | angulo do hook   | publico, LP, lance | 3 | R$ X | CPA vs alvo | dia 3 |
```

Coluna "metrica de decisao" e obrigatoria e definida **antes** de rodar. Definir depois e escolher
a metrica que confirma o que voce queria acreditar.

## Registro de resultados

Manter, por oferta, um arquivo de testes com uma linha por teste concluido:

```
| Data | Nivel | Hipotese | Variavel | Resultado | Numeros | Conclusao | Reaproveitar? |
```

Serve pra tres coisas:
1. **Nao repetir teste ja feito.** Operacao sem registro retesta o mesmo angulo a cada trimestre.
2. **Reaproveitar em oferta nova.** Angulo que funcionou num nicho costuma funcionar em oferta
   parecida — e o registro e o unico lugar onde isso fica.
3. **Reconhecer o que envelheceu.** Angulo que funcionou ha 6 meses e falhou agora pode ser
   saturacao, nao invalidacao. Registre a data.

Conclusoes validas: **funciona** (repetir e escalar), **nao funciona** (nao repetir),
**inconclusivo** (nao atingiu volume — pode ser retestado). Nao force conclusao em teste
inconclusivo.

## Armadilhas

- **Testar detalhe com oferta quebrada.** Otimiza o irrelevante.
- **Mudar duas variaveis.** Resultado nao ensina nada.
- **Celulas demais pro orcamento.** Nenhuma conclui.
- **Concluir com 1-2 vendas.** Ruido virando estrategia.
- **Testar em cima da campanha vencedora.** Contamina o que esta dando dinheiro. Teste em
  campanha separada.
- **Nao registrar.** Voce vai refazer o mesmo teste.
- **Escolher a metrica depois do resultado.** Vies de confirmacao.

## Saida

**Matriz da semana** no formato acima.

**Hipoteses** escritas por extenso, cada uma com o "porque".

**Criterio de decisao por celula** — o numero que decide, definido antes.

**Data de leitura** de cada teste.

**O que NAO vai ser testado nesta semana** e por que — evita o usuario adicionando celula no meio
do caminho.

## Proximo passo

Para produzir os criativos do teste: `banco-de-angulos`, `hooks`, `mecanismo-unico`. Para subir:
`estrutura-campanha`. Para ler o resultado: `diagnostico-de-conta` e `matar-ou-escalar`. Para o
que vencer: `escala-horizontal`.
