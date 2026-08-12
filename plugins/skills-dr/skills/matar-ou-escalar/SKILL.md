---
name: matar-ou-escalar
description: Regra de decisao por criativo e conjunto — matar, reduzir, manter ou escalar — com volume minimo de dados antes de decidir. Use quando o usuario perguntar "mato ou deixo", "quando pausar criativo", "posso escalar isso", "esse anuncio ta ruim?", ou quando estiver prestes a pausar algo na conta.
---

# Matar ou Escalar

A maior parte do dinheiro perdido em conta de trafego nao vem de anuncio ruim. Vem de decisao
apressada sobre anuncio ruim — e de decisao apressada sobre anuncio bom.

Esta skill e a regra de decisao. Ela tem uma unica saida por objeto: matar, reduzir, manter ou
escalar.

## Principio 1 — Decide-se por metrica, nao por tempo

**Nao se mata por idade.** "Ja tem 15 dias" nao e criterio. "Ja gastou 3x o CPA-alvo sem vender"
e criterio.

Anuncio velho que continua vendendo dentro do alvo continua sendo escalado, nao aposentado. A
plataforma nao penaliza idade; ela penaliza performance. Anuncio antigo com volume alto costuma
ter vantagem: acumulou prova social (curtidas, comentarios, compartilhamentos) que o anuncio novo
nao tem.

Corolario: **nao recrie criativo bom "pra renovar".** Recriar zera o aprendizado e a prova social
juntos. Se quiser mais volume dele, duplique mantendo o original vivo.

## Principio 2 — Volume minimo antes de qualquer decisao

Nenhuma decisao acontece antes do objeto ter tido chance real de converter.

| Gasto acumulado do objeto | Estado | Decisao permitida |
|---|---|---|
| < 1x CPA-alvo | Sem dados | **Nenhuma.** Deixe rodar |
| 1x a 1,5x CPA-alvo | Dados fracos | So observar. Sem venda ainda nao prova nada |
| 1,5x a 3x CPA-alvo, zero venda | Sinal ruim | Reduzir verba ou pausar o **anuncio** (nunca a campanha) |
| >= 3x CPA-alvo, zero venda | Dreno confirmado | Matar o anuncio |
| >= 3x CPA-alvo com vendas | Dados uteis | Decidir por CPA/ROAS normalmente |

Zero venda com gasto abaixo do CPA-alvo **nao e informacao**. E ausencia de informacao. Matar ai
e jogar fora criativo que voce nunca testou.

Para conjunto, use o mesmo racional somando o gasto de todos os anuncios dentro dele.

## Principio 3 — Filtre pelo periodo MAXIMO antes de matar

Antes de pausar qualquer coisa, **puxe o acumulado desde o inicio**.

Um anuncio pode estar ruim nos ultimos 3 dias e ainda assim segurar o CPA no acumulado. Nesse
caso a decisao **nao e matar** — e **reduzir verba** e observar. Voce preserva um ativo que ja
provou funcionar, e para de alimentar a fase ruim dele.

Regra pratica:

| 3 dias | Maximo | Decisao |
|---|---|---|
| Ruim | Ruim | Matar |
| Ruim | Dentro do alvo | **Reduzir**, nao matar |
| Bom | Ruim | Manter e observar mais 2 dias |
| Bom | Bom | Escalar |

Quem so olha os ultimos 3 dias mata metade dos ativos bons da conta.

## Arvore de decisao

Rode em ordem. A primeira condicao que bater define a saida.

```
1. O objeto esta dando LUCRO (ROAS >= 1,3, cruzado com venda real)?
   → SIM: nunca matar. Va pra 6.
   → NAO: continua.

2. Gastou menos que 1x o CPA-alvo?
   → SIM: MANTER. Sem dados. Nao mexer.
   → NAO: continua.

3. Zero venda com gasto >= 3x o CPA-alvo?
   → SIM: MATAR (o anuncio, dentro da campanha).
   → NAO: continua.

4. Ruim nos ultimos 3 dias, mas dentro do alvo no periodo maximo?
   → SIM: REDUZIR verba. Reavaliar em 2-3 dias.
   → NAO: continua.

5. CPA acima do alvo em todos os periodos, com alguma venda?
   → SIM: REDUZIR. Se nao melhorar em 3 dias, MATAR.

6. ROAS >= 1,5, estavel nos ultimos 3 dias E no maximo?
   → SIM: ESCALAR (ver como abaixo).
   → NAO (ROAS entre 1,3 e 1,5, ou instavel): MANTER. Nao escalar.
```

Antes de aplicar: confira o historico de alteracoes. Objeto alterado ha menos de 2-3 dias esta
maturando — **nao decida sobre ele.**

## A REGRA MAXIMA

> **Nunca desligue o que esta dando lucro.**

Campanha que vende com lucro **fica ligada**. Sem excecao, sem "so pra testar", sem "so pra
isolar", sem "vou reorganizar a conta".

O maximo de limpeza permitido dentro de uma campanha lucrativa e **desativar os criativos ruins
dentro dela** — aparar. A campanha continua rodando o tempo inteiro.

**Jamais pause ou recrie campanha lucrativa** pra isolar variavel, reorganizar nomenclatura,
migrar estrutura ou "comecar limpo". Isso zera duas coisas que estao dando dinheiro agora:

1. **O aprendizado** — a plataforma sabe pra quem entregar esse conjunto. Estrutura nova comeca do
   zero, com CPA alto na fase de aprendizado, e pode nunca voltar ao patamar anterior.
2. **A prova social** — curtidas, comentarios e compartilhamentos acumulados no post. Anuncio novo
   nasce com zero, e a taxa de conversao cai por isso, mesmo com criativo identico.

Reorganizacao cosmetica nao vale o risco de nao conseguir reproduzir o resultado. Se o nome esta
errado, viva com o nome errado — a UTM ja congelou ele de qualquer forma (`utm-e-rastreio`).

Se o usuario pedir pra pausar algo lucrativo, **avise explicitamente do custo** antes de executar,
e so execute com confirmacao.

## Como escalar

Duas alavancas, com regras diferentes:

**Escala por verba (vertical)** — subir orcamento do que ja funciona.
- So depois de **2-3 dias completos** de lucro consistente. Um dia bom nao conta.
- **No maximo +20% por vez**, e espere maturar antes do proximo aumento.
- Salto grande joga o conjunto de volta pro aprendizado e costuma quebrar o CPA.

**Escala por volume (horizontal)** — **duplicar o vencedor em campanha nova**, mantendo a original
intacta e rodando.
- A original nunca e tocada. Ela continua produzindo enquanto a copia sobe.
- A copia entra com verba propria e vira um objeto independente na leitura.
- Em low ticket, essa costuma ser a alavanca principal.

Detalhes de duplicacao, combinacao unica e novas contas em `escala-horizontal`.

## Aparar — a operacao mais subestimada

Aparar e desativar os anuncios drenos **dentro** de uma campanha que vende, sem tocar na campanha.

E a acao de maior retorno da operacao diaria e a de menor risco: voce corta gasto morto e mantem
tudo que esta funcionando. Faca antes de considerar qualquer medida mais agressiva.

## Saida

Uma linha por objeto:

| Objeto | ID | Gasto (max) | Vendas | CPA | ROAS 3d | ROAS max | Decisao | Justificativa |
|---|---|---|---|---|---|---|---|---|

Decisao so pode ser: MATAR / REDUZIR / MANTER / ESCALAR.

Toda decisao MATAR precisa citar o gasto acumulado e confirmar que ele passa de 3x o CPA-alvo.
Toda decisao ESCALAR precisa citar quantos dias completos de lucro sustentam ela.

Ao final, liste separadamente: **intocaveis** — o que esta dando lucro e nao sera mexido.

## Armadilhas

- **Matar por idade.** Nao existe criterio de idade.
- **Matar antes do volume minimo.** Voce esta jogando fora teste nao concluido.
- **Olhar so os ultimos dias.** Sem o maximo, voce mata ativo bom em fase ruim.
- **Escalar com 1 dia bom.** Pagamento pendente e oscilacao de leilao enganam.
- **Subir verba mais que 20%.** Reinicia aprendizado.
- **Pausar campanha lucrativa pra "reorganizar".** O erro mais caro da lista.
- **Decidir sobre objeto alterado ontem.** Deixe maturar.

## Proximo passo

Antes: `cpa-alvo` (sem alvo nao ha decisao) e `diagnostico-de-conta` (pra ter os numeros).
Depois: `escala-horizontal` pra executar a escala, `plano-de-teste` pra repor o que foi cortado,
e `autopsia-de-oferta` se a conta inteira caiu e nao so um criativo.
