---
name: estrutura-campanha
description: Sobe campanha, conjunto e anuncios no Meta Ads via Graph API com configuracao validada e otimizacoes automaticas de criativo desligadas. Use quando o usuario pedir "subir campanha", "criar campanha no Meta", "subir uma leva de criativos", "estruturar conjunto e anuncios", "publicar anuncio via API", ou quando pedir para replicar um padrao de subida em outra conta.
---

# Estrutura de Campanha

Subir campanha na mao no gerenciador e lento e inconsistente. Subir via API com um padrao fixo
resolve os dois problemas — desde que o padrao esteja certo e desde que voce **verifique lendo
de volta**.

O script de referencia esta em `scripts/create_campaign.py`. Ele e template: nao tem nenhuma
credencial dentro, le token e conta de variavel de ambiente e tem um bloco de constantes no topo
pro usuario preencher.

## Os principios nao-negociaveis

### 1. Desligue TODAS as otimizacoes automaticas de criativo

A plataforma, por padrao, mexe no seu criativo: corta video, troca ordem de texto, gera
variacoes, aplica filtro, adiciona sobreposicao, mistura seu anuncio com o de outro anunciante.

Isso destroi o controle sobre o que esta sendo testado. Se voce nao sabe qual criativo o lead
viu, voce nao esta testando criativo — esta testando o algoritmo da plataforma.

No nivel do anuncio:
- `contextual_multi_ads` (multi-advertiser ads) → **desligado**
- Todos os enhancements do pacote Advantage+ criativo → **OPT_OUT**, um por um

Nao existe um botao unico. Cada enhancement e uma chave separada e a API adiciona chaves novas
com o tempo. O script traz a lista atual; se aparecer enhancement novo na conta, adicione ao
dicionario com o mesmo valor.

### 2. UTMs sempre identicos e fixos

Todo anuncio da conta sai com o mesmo template de UTM, sem excecao. Ver `utm-e-rastreio`.

### 3. Customizacao de midia por posicionamento

Se o criativo tem variacao de formato (versao quadrada/feed e versao vertical/story-reels), a
API precisa receber os dois assets amarrados aos posicionamentos corretos (`asset_feed_spec` ou
`placement_customization`). Um video 9:16 esticado no feed queima verba.

Se voce so tem um formato, nao invente: publique unico e anote que o teste de formato ficou
pendente.

### 4. Exclua compradores

Se existe publico personalizado de compradores na conta, ele entra como exclusao no conjunto.
Pagar impressao pra quem ja comprou o front e desperdicio direto no CPA.

### 5. Agendamento para 4h do dia seguinte, publicado ATIVADO

O conjunto sai com `start_time` marcado para **04:00 do dia seguinte no fuso da conta**, e o
status ja vai `ACTIVE`.

Por que funciona: a campanha esta ativa mas o inicio esta no futuro, entao ela nao gasta nada
antes da hora, e voce nao precisa lembrar de ligar de manha.

Por que 4h e nao 00h: madrugada e janela de baixa conversao. Comecar a meia-noite gasta parte do
orcamento diario nas piores horas do dia e envenena o aprendizado inicial do conjunto.

### 6. Verifique lendo de volta — sempre

**O retorno de sucesso do POST e falso-positivo em varios campos.** A API aceita a criacao,
retorna o ID, e silenciosamente ignora ou sobrescreve parte do que voce mandou — especialmente
os opt-outs de enhancement, a customizacao por posicionamento e o `start_time`.

Depois de criar, faca GET de campanha, conjunto e cada anuncio, e compare campo a campo com o
que voce pediu. So considere publicado o que voltou correto na leitura.

## Defaults fixos

| Parametro | Valor |
|---|---|
| Objetivo da campanha | `OUTCOME_SALES` |
| Meta de otimizacao | `OFFSITE_CONVERSIONS` |
| Evento de conversao | `PURCHASE` |
| Cobranca | `IMPRESSIONS` |
| Janela de atribuicao | 7 dias clique / 1 dia visualizacao |
| CTA do anuncio | `LEARN_MORE` |
| Posicionamentos | automaticos |
| Status (campanha, conjunto, anuncio) | `ACTIVE` |
| Multi-advertiser ads | desligado |
| Enhancements Advantage+ criativo | `OPT_OUT` (todos) |

Divergir de qualquer linha da tabela e decisao consciente do usuario, nao default. Pergunte
antes de mudar.

## Template de UTM

```
utm_source=FB
&utm_campaign={{campaign.name}}|{{campaign.id}}
&utm_medium={{adset.name}}|{{adset.id}}
&utm_content={{ad.name}}|{{ad.id}}
&utm_term={{placement}}
```

Vai tudo numa linha unica no campo de parametros de URL do anuncio.

O que faz esse template valer: **o ID junto do nome**. A UTM **congela o nome da primeira
publicacao** — renomear campanha ou anuncio no gerenciador depois **nao muda** a UTM ja gravada
nas vendas antigas. Se voce so tivesse o nome, toda renomeacao quebraria a reconciliacao
historica. Com o ID, o cruzamento com a venda real continua funcionando pra sempre.

Regra derivada: **cruze por ID, nunca por nome.** Detalhe em `utm-e-rastreio`.

## Variaveis que o usuario precisa fornecer

Nada disso tem default. Pergunte, ou leia do `CLAUDE.md` do projeto:

**Conta e ativos**
- ID da conta de anuncios
- ID do pixel / dataset de conversao
- ID da pagina do Facebook (e do Instagram, se aplicavel)
- ID do publico de compradores a excluir (se existir)

**Estrutura**
- Nome da campanha (siga a nomenclatura de `escala-horizontal`)
- Quantos conjuntos e nome de cada um
- Segmentacao: pais, idade, genero, interesses (ou aberto)

**Lance e orcamento**
- Orcamento diario, e se e no nivel campanha ou conjunto
- Estrategia de lance e valor de teto, se houver

**Criativos**
- Arquivos de midia (imagem ou video), por formato
- Copy: texto principal, titulo, descricao
- URL de destino (a URL limpa — a UTM entra separada)

## Fluxo de execucao

1. **Coletar variaveis** — confira que tem tudo da lista acima. Faltou item, pergunte; nao
   invente ID nem preencha placeholder.
2. **Confirmar o token** — token valido e app em modo Live (ver armadilhas).
3. **Upload de midia** — sobe imagem/video e guarda o hash ou o ID retornado. Video precisa
   terminar de processar antes de virar criativo.
4. **Criar campanha** — objetivo, orcamento (se CBO), status.
5. **Criar conjunto** — otimizacao, evento, cobranca, atribuicao, publico, exclusao de
   compradores, posicionamentos automaticos, `start_time` 04:00 do dia seguinte, status ACTIVE.
6. **Criar cada criativo** — com UTM no campo de parametros, CTA, opt-outs de enhancement,
   multi-advertiser desligado, customizacao por posicionamento quando houver dois formatos.
7. **Criar cada anuncio** — apontando pro criativo, status ACTIVE.
8. **Ler tudo de volta** — GET dos tres niveis, comparacao campo a campo, e so entao reportar.
9. **Reportar** — tabela com nome, ID e status de cada objeto criado, e o que divergiu na
   leitura.

## Armadilhas

**App em modo de desenvolvimento.** O app dono do token precisa estar publicado em modo **Live**.
Em modo desenvolvimento a API cria campanha e conjunto normalmente e **falha so na criacao do
anuncio** — o erro aparece tarde, com mensagem que nao aponta a causa, e voce fica com estrutura
pela metade. Confira o modo do app antes de comecar.

**Token expira.** Token de curta duracao morre em horas. Use token de longa duracao ou de
usuario de sistema, e trate o erro de expiracao como caso esperado, nao como bug.

**POST bem-sucedido nao significa configuracao aplicada.** Ja dito acima e repetido aqui porque
e o erro que mais custa dinheiro: enhancement que voltou ligado significa criativo sendo alterado
sem voce saber.

**Video ainda processando.** Criar anuncio com video que nao terminou de processar retorna erro
generico. Espere o status ficar pronto.

**Fuso da conta.** `start_time` e interpretado no fuso da conta de anuncios, que nao e
necessariamente o seu. Calcule as 4h no fuso **da conta**.

**Estrutura pela metade.** Se algo falhar no meio, nao tente "consertar" criando por cima.
Reporte o que foi criado, pergunte se apaga ou continua.

## Saida

Tabela: objeto | nome | ID | status | verificado (sim/nao)

Mais: lista dos campos que divergiram na leitura de volta, e o horario de inicio efetivo de cada
conjunto no fuso da conta.

## Proximo passo

Antes de subir, valide o alvo com `cpa-alvo`. Depois de rodar, leia com `diagnostico-de-conta` e
`relatorio-diario`. Para decidir o que testar nesta leva, use `plano-de-teste`. Para duplicar um
vencedor, use `escala-horizontal`.
