---
name: relatorio-diario
description: Protocolo fixo do relatorio diario da operacao, cruzando plataforma de anuncios e venda real por ID, em multiplos periodos, com recomendacoes numeradas e sem executar nada sem aprovacao. Use quando o usuario pedir "relatorio", "como foi o dia", "analisa as campanhas", "resumo da conta", "o que eu faco hoje", ou quiser montar a rotina diaria de leitura.
---

# Relatorio Diario

Relatorio nao e dump de metrica. E um documento que termina em **recomendacoes numeradas que o
usuario aprova ou nao**.

O protocolo abaixo e fixo. Ele nao muda por conta, por oferta nem por pressa. Pular passo produz
recomendacao errada — e recomendacao errada em conta de trafego custa dinheiro no mesmo dia.

## O protocolo — 8 passos

### 1. Duas fontes, match por ID

Sempre duas: **gasto** (plataforma de anuncios) e **receita** (checkout). O cruzamento e por
**ID** de campanha, conjunto e anuncio extraido da UTM — **nunca por nome**, porque a UTM congela
o nome da primeira publicacao e renomear no gerenciador nao atualiza a UTM ja gravada.

Nao aceite a receita reportada pela plataforma como verdade. Ela superestima por atribuicao,
janela e deduplicacao. Ver `utm-e-rastreio`.

Filtros na receita: so pagamento confirmado; reembolso e chargeback subtraindo; valor liquido de
taxa.

### 2. Nivel campanha E nivel anuncio

Os dois, sempre. Campanha boa no agregado esconde dreno dentro. Campanha ruim no agregado pode ter
um anuncio otimo que deve ser preservado.

Nao existe relatorio valido so no nivel campanha.

### 3. Multiplos periodos — sempre os cinco

| Periodo | Papel |
|---|---|
| Hoje | Parcial. Contexto, nao decisao |
| Ontem | Ultimo dia fechado |
| Ultimos 3 dias | **A tendencia.** O periodo que mais decide |
| Ultimos 7 dias | Suaviza dia da semana |
| Maximo | O acumulado. Diz se o objeto ja pagou o que custou |

Um periodo so esconde tendencia. Campanha lucrativa no acumulado pode estar caindo ha tres dias —
e quem le so o maximo escala uma campanha que esta morrendo.

### 4. Classificar com CPA-alvo e faixa de ROAS

Todo objeto recebe rotulo (**vende / dreno / pouco gasto**) e faixa de ROAS
(**>=1,5 escalar | 1,3-1,5 manter | ~1,3 conservador | <1,3 aparar ou pausar**).

Sem CPA-alvo definido, **pare o relatorio e rode `cpa-alvo` primeiro**. Ver `diagnostico-de-conta`
e `matar-ou-escalar`.

### 5. Comunicar na moeda do negocio

Se a conta gasta em outra moeda, converta na leitura e apresente tudo na moeda em que o usuario
recebe. Registre a taxa usada.

### 6. Consultar o historico de alteracoes ANTES de recomendar

Antes de escrever qualquer recomendacao, leia o log de alteracoes:

- Objeto alterado ha menos de **2-3 dias esta maturando**. **Nao recomende mexer nele de novo.**
- **Nunca mexa duas vezes seguidas** no mesmo objeto sem ler o resultado da primeira.
- Queda que comeca no dia seguinte a uma alteracao provavelmente e a alteracao.

Recomendacao sobre objeto que ainda esta maturando e ruido — e transforma a conta num pendulo.

### 7. Relatorio numerado por conta, com numeracao continua

Cada conta tem sua propria sequencia, que **nao reinicia**:

```
CONTA A — Relatorio #47 — 12/08
CONTA B — Relatorio #12 — 12/08
```

A numeracao continua permite referencia cruzada ("como recomendado no #44") e revela buraco na
rotina (pulou do #44 pro #47 = tres dias sem leitura).

### 8. NAO EXECUTAR NADA sem aprovacao explicita

> **Nenhuma alteracao e executada sem OK do usuario. Nem as obvias.**

Nem pausar dreno de gasto alto sem venda. Nem subir 20% em campanha lucrativa. Nem aparar
criativo morto. **Nada.**

O relatorio **propoe**. O usuario **aprova**. So depois se executa, e so o que foi aprovado — nao
o que "faria sentido junto".

Motivos: o usuario tem contexto que o relatorio nao tem (campanha segurando uma parceria, teste em
andamento, estoque, sazonalidade que ele conhece); e conta com varias maos mexendo sem
coordenacao vira o pendulo do passo 6.

Se o usuario disser "faz o que achar melhor", ainda assim **liste antes** o que sera feito e
espere confirmacao.

## Formato do relatorio

```
═══════════════════════════════════════════════
[CONTA] — Relatorio #[N] — [data]
Oferta: [nome]  |  CPA-alvo: [valor]  |  Moeda: [moeda do negocio]
═══════════════════════════════════════════════

1. RESUMO
Gasto (ontem): ...   Receita real (ontem): ...   ROAS: ...
Gasto (7d): ...      Receita real (7d): ...      ROAS: ...
Gasto (max): ...     Receita real (max): ...     ROAS: ...
Tendencia 3d: subindo / estavel / caindo

2. CAMPANHAS
| Campanha | ID | Gasto 3d | Rec. 3d | CPA 3d | ROAS 3d | ROAS max | Rotulo | Tend. |
|---|---|---|---|---|---|---|---|---|

3. ANUNCIOS
| Anuncio | ID | Campanha | Gasto max | Vendas | CPA | ROAS 3d | ROAS max | Rotulo |
|---|---|---|---|---|---|---|---|---|

4. ALTERACOES RECENTES (ultimos 3 dias)
| Data | Objeto | O que mudou | Resultado ate agora | Maturando? |
|---|---|---|---|---|

5. LEITURA
[3-6 linhas. O que mudou desde o ultimo relatorio, qual etapa esta travando,
 qual a hipotese principal.]

6. RECOMENDACOES  (aguardando aprovacao — nada executado)
| # | Objeto | Acao | Justificativa (numeros) | Impacto esperado | Risco |
|---|---|---|---|---|---|
| 1 | ... | MATAR/REDUZIR/MANTER/ESCALAR | ... | ... | ... |

7. INTOCAVEIS
[O que esta dando lucro e nao sera mexido, com o numero que sustenta isso.]

8. PONTOS CEGOS
[Dados faltando, receita nao atribuida, objetos em "pouco gasto" que precisam maturar.]
```

Toda recomendacao cita **numero**. "Anuncio fraco" nao e justificativa; "gastou 4,2x o CPA-alvo
sem venda em 5 dias" e.

## Os dois arquivos por oferta

Mantenha, junto do `CLAUDE.md` do projeto:

**`log-alteracoes.md`** — toda alteracao executada, datada:

```
## 2026-08-12
- [#47 item 2] Pausado anuncio CRIATIVO-07 (ID 1202...). Gasto 4,2x CPA-alvo, 0 venda.
- [#47 item 3] Verba da campanha ESCALA-01 (ID 2394...): R$ 120 → R$ 144 (+20%).
  Reavaliar em 15/08.
```

Serve pro passo 6, pra atribuir causa a mudanca de resultado, e pra impedir que se mexa duas vezes
no mesmo objeto.

**`aprendizados.md`** — o que a operacao aprendeu, sem data de validade:

```
- Criativo com prova em video sustenta CPA por mais tempo que talking head neste nicho.
- Verba acima de X/dia neste conjunto quebra o CPA — teto ja testado duas vezes.
- Angulo [tema] nao converte neste publico. Testado 3x, sempre abaixo do alvo.
```

Serve pra nao repetir teste ja feito e pra reaproveitar em oferta nova. Ver `plano-de-teste`.

## Processo de execucao

1. Leia `CLAUDE.md`, `log-alteracoes.md` e o ultimo relatorio.
2. Puxe gasto (plataforma) e receita (checkout), cinco periodos, dois niveis.
3. Reconcilie por ID.
4. Converta pra moeda do negocio.
5. Classifique com CPA-alvo e faixa de ROAS.
6. Cruze com o historico de alteracoes; marque o que esta maturando.
7. Monte o relatorio no formato acima, numerado.
8. **Entregue e pare.** Espere aprovacao item por item.
9. Execute so o aprovado. Registre em `log-alteracoes.md` referenciando o numero do relatorio.

## Armadilhas

- **Executar sem OK.** A violacao mais grave do protocolo.
- **Cruzar por nome.** Quebra silenciosamente quando alguem renomeia.
- **Usar a receita da plataforma.** Infla ROAS e faz escalar prejuizo.
- **Um periodo so.** Esconde tendencia.
- **So nivel campanha.** Esconde dreno.
- **Recomendar sobre objeto alterado ontem.** Ele ainda esta maturando.
- **Recomendacao sem numero.** Vira opiniao.
- **Nao registrar o que foi executado.** No dia seguinte ninguem sabe o que mudou.
- **Numeracao reiniciando.** Perde a rastreabilidade.

## Proximo passo

Se o relatorio apontar vazamento de etapa: `funil-por-etapa`. Se a oferta inteira caiu:
`autopsia-de-oferta`. Para decidir objeto por objeto: `matar-ou-escalar`. Para executar escala:
`escala-horizontal`. Para repor o que foi cortado: `plano-de-teste`.
