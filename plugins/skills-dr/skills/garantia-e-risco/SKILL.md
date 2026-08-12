---
name: garantia-e-risco
description: Define o tipo de garantia por nicho e ticket, escreve a redacao e monta a reversao de risco. Use quando o usuario pedir "garantia", "quantos dias de garantia", "garantia incondicional ou condicional", "reversao de risco", "meu reembolso ta alto", "como escrever a garantia", ou quando o checkout iniciar muitas compras e converter poucas.
---

# Garantia e Reversao de Risco

Garantia nao e formalidade juridica na base da pagina. E o elemento que transfere o risco da
compra de quem paga pra quem vende — e, em low ticket, e frequentemente o que decide o clique no
botao.

Leia o `CLAUDE.md` do projeto pra saber nicho, ticket, capacidade de atendimento e taxa de
reembolso atual antes de definir.

## Base legal — leia antes de definir prazo

No Brasil, compra feita fora do estabelecimento comercial (internet, telefone) da ao consumidor o
**direito de arrependimento em 7 dias** contados do recebimento ou da contratacao, previsto no
**Codigo de Defesa do Consumidor**. Isso vale mesmo que voce nao anuncie garantia nenhuma.

Consequencias praticas:
- Voce **nao pode** anunciar prazo menor que 7 dias, nem condicionar o arrependimento dentro
  desses 7 dias a qualquer exigencia
- Anunciar 7 dias "como se fosse um favor" e legitimo em copy, mas o direito existe de todo jeito
- Toda camada **acima** de 7 dias e escolha comercial sua, e pode ter condicoes

Esta skill orienta estrategia de oferta. Para redacao com validade juridica em caso especifico,
oriente o usuario a validar com advogado — nao afirme conformidade legal por conta propria.

## Os dois tipos

**Incondicional** — o comprador pede, voce devolve. Sem pergunta, sem exigencia, sem prova de
uso. Maior conversao, maior taxa de reembolso.

**Condicional** — a devolucao exige que o comprador tenha cumprido algo verificavel (aplicou o
metodo, enviou as tarefas, seguiu por X dias). Menor conversao no clique, taxa de reembolso muito
menor, e filtra curioso.

| | Incondicional | Condicional |
|---|---|---|
| Efeito na conversao | Alto | Medio |
| Taxa de reembolso | Maior | Menor |
| Atrito operacional | Baixo (so devolve) | Alto (precisa avaliar prova) |
| Percepcao de confianca | Muito alta | Media — pode soar como pegadinha |
| Melhor uso | Low ticket, publico frio | Ticket medio/alto, produto de execucao |

## A estrutura de duas camadas

O padrao que resolve o trade-off na maioria das ofertas de low ticket: **combinar os dois**, em
camadas.

```
CAMADA 1 — 7 dias, incondicional
  O direito de arrependimento previsto no CDC, anunciado explicitamente.
  Sem pergunta, sem exigencia. Remove o risco imediato da compra.

CAMADA 2 — 30 a 60 dias, condicional
  Camada estendida, com uma condicao simples e verificavel.
  Vende confianca no metodo sem abrir reembolso livre por dois meses.
```

Por que funciona: a **camada 1** resolve o medo real do comprador frio ("e se for golpe / e se nao
for o que eu penso") — medo que se resolve em dias, nao em meses. A **camada 2** comunica
confianca no resultado sem expor a operacao a reembolso livre num prazo longo, que e onde o
prejuizo mora. A condicao da camada 2 deve ser algo que **quem aplica faz sem esforco extra**:
ela filtra quem nao abriu o produto, nao quem tentou.

Boas condicoes: aplicou por X dias e pode mostrar; completou as tarefas da fase inicial; enviou o
registro simples que o proprio produto ja pede. Ruins: formulario longo, prova impossivel,
contato por canal que voce nao responde — vira reclamacao publica e chargeback, que custa mais
que o reembolso.

## Nomear a garantia como produto

> Garantia com nome converte mais que "garantia de 30 dias".

"Garantia de 30 dias" e uma politica. Um nome proprio transforma a mesma politica em **item do
stack de valor** — algo que voce oferece, nao um termo que voce cumpre. Nome tambem carrega
promessa: ele diz o que o comprador ganha, nao o que ele pode pedir de volta.

```
GENERICO:  "Garantia de 30 dias"
NOMEADO:   "Garantia Risco Zero de 30 Dias"
NOMEADO:   "Garantia Aplicou ou Devolvemos"
NOMEADO:   "Garantia dos 7 Primeiros Dias"
NOMEADO:   "Protecao Total do Primeiro Mes"
```

Padroes de nome que funcionam:
- **Risco + zero/nulo** — apela ao medo direto
- **Verbo condicional** — "Testou e nao gostou", "Aplicou ou devolvemos"
- **Periodo nomeado** — "Garantia da Primeira Semana", "Garantia do Primeiro Ciclo"
- **Metafora de protecao** — "Escudo", "Blindagem", "Protecao"

Regra: o nome nao pode prometer mais do que a politica entrega. "Garantia Incondicional
Vitalicia" com condicao escondida no rodape e propaganda enganosa, alem de gerar chargeback.

Se precisar de ajuda pra gerar e filtrar nomes, rode `nome-de-produto` — vale o mesmo processo.

## Garantia por nicho

| Nicho | Recomendacao | Por que |
|---|---|---|
| Emagrecimento / estetica | 7 incondicional + 30 condicional | Resultado demora; incondicional longo vira "usei e devolvi" |
| Saude 40+ / bem-estar | 7 incondicional + 30-60 condicional | Publico mais cauteloso; camada longa transmite seriedade |
| Renda extra / negocio | 7 incondicional + 30 condicional com prova de aplicacao | Nicho com alta expectativa e alta frustracao; condicao filtra |
| Relacionamento | 7 incondicional, camada 2 opcional | Prova de aplicacao e constrangedora; evite exigir |
| Educacional / hobby | 7 incondicional + 30 incondicional | Ticket baixo, reembolso baixo, conversao manda |
| Ferramenta / template | 7 incondicional apenas | Valor se percebe em minutos; prazo longo so cria risco |
| Servico / consultoria | Condicional atrelada a entrega | Custo variavel alto; incondicional inviabiliza |

## Garantia por ticket

| Ticket | Postura |
|---|---|
| Ate ~R$ 50 | Incondicional simples e curta. O comprador nem le os detalhes — o que importa e a sensacao de seguranca. Camada 2 e opcional |
| ~R$ 50 a ~R$ 150 | Duas camadas. Aqui a garantia comeca a pesar na decisao |
| Acima de ~R$ 150 | Duas camadas com camada 2 mais longa e mais explicada. A garantia vira secao propria da pagina |
| Recorrencia | Cancelamento facil vale mais que garantia longa. Comunique o cancelamento como reversao de risco |

Quanto mais alto o ticket, mais a garantia precisa ser **explicada** — nao so declarada.

## O trade-off prazo x reembolso

Prazo maior aumenta conversao **e** aumenta reembolso. O ponto otimo nao e o maior prazo, e o
maior lucro liquido.

```
Ganho de prazo maior  = conversao adicional x ARPU liquido
Custo de prazo maior  = reembolso adicional x ARPU liquido + custo de taxa nao estornada
```

**Prazo menor** quando: produto consumivel de uma vez (o comprador extrai tudo e pede devolucao);
nicho com alta incidencia de reembolso oportunista; operacao sem folga de caixa.

**Prazo maior** quando: produto de resultado lento, em que 7 dias nao provam nada; publico frio
com ticket na fronteira do low ticket; concorrentes do nicho oferecendo prazos longos.

Atencao ao caixa: reembolso chega semanas depois da venda, mas o CPA foi pago no dia. Uma
operacao com reembolso alto pode parecer lucrativa por 15 dias e nao ser. Isso entra na conta do
ARPU liquido em `precificacao-lowticket`.

**Aviso critico:** nao prometa o que a operacao nao consegue honrar. Garantia com processo de
devolucao lento, canal de contato que ninguem responde ou condicao que voce nao consegue avaliar
gera chargeback, reclamacao publica e risco de bloqueio de conta de anuncio. Antes de escrever,
verifique com o usuario: quem processa o reembolso, em quantos dias, por qual canal. Se nao
houver resposta clara pras tres, simplifique a garantia ate que haja.

## Redacao modelo

### Duas camadas

```
[NOME DA GARANTIA]

Voce tem 7 dias de garantia incondicional. Entrou, olhou e nao era o que voce
esperava? Manda uma mensagem pra [canal] e a gente devolve 100% do valor. Sem
pergunta, sem justificativa, sem burocracia. Esse e o seu direito e a gente
respeita ele por inteiro.

E tem mais: voce tem [30] dias pra aplicar o [nome do metodo]. Se voce fizer
[condicao simples e verificavel] e ainda assim nao [resultado], e so mostrar
pra gente que voce aplicou. Devolvemos o valor integral.

Ou seja: o risco nao e seu. Ou voce [resultado], ou voce nao paga nada por isso.
```

### Incondicional simples (low ticket)

```
[NOME DA GARANTIA]

Se em [7] dias voce achar que o [produto] nao e pra voce, por qualquer motivo,
manda uma mensagem pra [canal] e devolvemos 100%. Sem pergunta. Voce nao corre
risco nenhum ao testar hoje.
```

### Checklist da redacao

- [ ] Nome proprio da garantia, nao "garantia de X dias"
- [ ] Prazo explicito e igual ao que esta na plataforma e nos termos
- [ ] Canal de solicitacao nomeado e que existe de verdade
- [ ] Condicao (se houver) descrita em uma frase, verificavel, sem letra miuda
- [ ] Frase de reversao ("o risco e meu, nao seu") ao final
- [ ] Nenhuma promessa de resultado embutida que voce nao possa sustentar
- [ ] Nada contradiz os termos de uso nem a politica da plataforma de pagamento

## Onde entra na pagina

**Depois do preco** (onde o risco aparece na cabeca do lead), **repetida perto do CTA final** em
versao de uma frase, com **selo visual** que reforca mas nunca substitui o texto. Em low ticket,
garantia longa rouba espaco do fechamento: uma secao curta e uma repeticao bastam.

## Armadilhas

**Garantia enterrada no rodape** — se ela nao esta perto do preco, ela nao esta trabalhando.

**Prazo diferente do configurado na plataforma** — a copy diz 30, a plataforma libera 7. Gera
reclamacao imediata.

**Condicao impossivel de cumprir ou de avaliar** — vira chargeback, que custa mais que o
reembolso.

**Anunciar menos de 7 dias** — contraria o direito de arrependimento do CDC.

**Garantia como promessa de resultado** — "garantimos que voce vai emagrecer X kg" nao e garantia,
e afirmacao de resultado. Alem de risco juridico, reprova em revisao de plataforma. Rode
`compliance-criativo` antes de publicar em nicho sensivel.

**Nao contabilizar reembolso no ARPU** — ver `precificacao-lowticket`.

## Saida

```
GARANTIA DEFINIDA
  Nome: __
  Estrutura: camada 1 (prazo, incondicional) + camada 2 (prazo, condicao)
  Justificativa por nicho e por ticket

REDACAO
  Versao completa (para a secao de garantia)
  Versao curta (para repetir perto do CTA)

OPERACAO
  Canal de solicitacao: __
  Prazo de processamento: __
  Quem executa: __
  Impacto estimado no reembolso e no ARPU liquido

CHECKLIST DE COERENCIA
  Copy x plataforma x termos de uso — divergencias encontradas
```

## Proximo passo

Encaixe a garantia na secao 10 de `arquitetura-oferta` e no fechamento da pagina. Recalcule o
ARPU liquido em `precificacao-lowticket` com a estimativa de reembolso do prazo escolhido. Se a
garantia vai ter nome proprio forte, rode `nome-de-produto`. Se o problema que voce esta tentando
resolver com garantia e na verdade falta de prova, o caminho e `prova-e-credibilidade`, nao prazo
maior.
