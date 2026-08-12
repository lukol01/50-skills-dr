---
name: contexto-da-oferta
description: Cria o CLAUDE.md do projeto com avatar, oferta, mecanismo, metricas e tom de voz. Use quando o usuario for comecar a trabalhar numa oferta nova, quando a IA estiver entregando copy generica por falta de contexto, ou quando pedir para "configurar o projeto", "montar o contexto da oferta", "criar o CLAUDE.md". Primeira skill do pack — todas as outras leem daqui.
---

# Contexto da Oferta

Objetivo: produzir um `CLAUDE.md` na raiz do projeto do usuario. Esse arquivo e lido
automaticamente em toda sessao e e o que faz as outras 50 skills pararem de entregar generico.

## Processo

1. Se ja existe `CLAUDE.md` no projeto, leia antes. Nao sobrescreva — atualize.
2. Levante o contexto com o usuario. Pergunte em blocos, nao um a um.
3. Escreva o arquivo.

## Blocos a levantar

**Produto e oferta**
- O que vende, formato de entrega, ticket
- Modelo: low ticket, esteira, recorrencia
- Mecanismo unico (do problema e da solucao) — se nao tiver, marque como pendente

**Avatar**
- Quem e, faixa etaria, nivel de renda
- Dor central em linguagem nativa (frase que ela mesma usaria)
- Nivel de consciencia (Schwartz) e sofisticacao do mercado

**Metricas da operacao**
- ARPU, CPA atual, CPA-alvo (= ARPU / 1,3)
- Ticket medio, taxa de conversao por etapa
- Volume atual de investimento

**Restricoes**
- Nicho white ou black; o que nao pode ser dito
- Plataformas onde roda (Meta, Google, nativas)
- Tom de voz: exemplos de frase que soa como a marca, e frase que nao soa

## Formato de saida

Escreva `CLAUDE.md` na raiz do projeto com estes titulos, nesta ordem:
`## Produto`, `## Avatar`, `## Metricas`, `## Restricoes`, `## Tom de voz`.

Regras do arquivo:
- Fatos, nao adjetivos. "CPA-alvo R$ 38" e util; "avatar exigente" nao e.
- Campos que o usuario nao souber: escreva `PENDENTE` em vez de inventar.
- Maximo ~120 linhas. Passou disso, o contexto vira ruido.

Ao terminar, liste os campos `PENDENTE` e diga qual skill do pack resolve cada um.
