---
name: briefing-editor
description: Transforma roteiro ou gravacao bruta em briefing executavel para o editor de video, com timestamp, marcacao de corte, texto na tela com timing, especificacao por posicionamento e nomenclatura de arquivo. Use quando o usuario disser "briefing pro editor", "passar pro editor", "instrucao de edicao", "meu editor sempre erra", "formato de entrega", "proporcao do criativo", ou tiver roteiro pronto e precisar produzir.
---

# Briefing do Editor

O criativo morre entre o roteiro e a entrega. Nao por falta de talento do editor — por falta de
especificacao. Briefing vago gera 5 rodadas de ajuste, e 5 rodadas de ajuste custam mais que
qualquer criativo.

Regra que resolve 80% do problema:

> Toda decisao que voce nao tomar, o editor vai tomar por voce. Se a decisao importa pra
> conversao, tome voce.

## O que o editor precisa receber

Sete blocos. Faltando qualquer um, o editor improvisa ou pergunta — os dois custam tempo.

| # | Bloco | O que resolve |
|---|---|---|
| 1 | **Roteiro com timestamp** | O que entra em cada segundo |
| 2 | **Referencia visual** | O tom, a energia, o ritmo. Um exemplo vale 10 adjetivos |
| 3 | **Marcacao de corte** | Onde cortar, o que descartar, onde acelerar |
| 4 | **Texto na tela com timing** | Frase exata, entrada, saida, posicao, estilo |
| 5 | **Trilha** | Musica, volume relativo, onde entra e sai, efeitos |
| 6 | **Legenda** | Estilo, posicao, cor, se e por palavra ou por frase |
| 7 | **Formato de entrega** | Proporcoes, resolucao, codec, nomenclatura |

## Especificacao por posicionamento

Nunca peca "entrega em todos os formatos". Especifique.

| Posicionamento | Proporcao | Resolucao alvo | Area segura | Observacao |
|---|---|---|---|---|
| **Feed quadrado** | 1:1 | 1080x1080 | ~5% nas bordas | Formato de reserva, cabe em quase tudo |
| **Feed vertical** | 4:5 | 1080x1350 | ~8% topo e base | Maior area util no feed. Padrao para estatico e video de feed |
| **Stories / Reels / Shorts / TikTok** | 9:16 | 1080x1920 | ~14% topo, ~20% base | A interface cobre topo e base. Nada critico ali |
| **Feed horizontal / display** | 16:9 | 1920x1080 | ~5% | Pouco usado em DR mobile |

Especificacoes gerais de entrega:
- Container **MP4**, video **H.264**, audio **AAC**
- **30fps** (ou o fps da gravacao — nunca converter sem motivo)
- Audio normalizado, sem clipping, fala sempre acima da trilha
- Sem marca dagua de software de edicao
- Legenda **queimada** no video (nao arquivo separado), salvo instrucao contraria

Regra da area segura em 9:16: **nunca coloque headline, CTA ou dado critico nos 14% de cima ou
nos 20% de baixo.** Some atras da interface.

Regra da adaptacao: nao esquique o 4:5 para virar 9:16. Recomponha — ou grave ja em 9:16 e
recorte para os outros.

## Marcacao de corte

Use estes simbolos. Sao curtos, o editor decora em um projeto.

```
[CORTAR 00:12-00:19]        remover esse trecho inteiro
[MANTER 00:20-00:35]        trecho aprovado, nao mexer
[JUMP CUT]                  corte seco no mesmo enquadramento
[ACELERAR 1.15x 00:40-00:55] acelerar esse trecho
[ZOOM IN lento 00:03-00:08] movimento de camera na pos
[B-ROLL: descricao]         cobrir com imagem de apoio
[CONGELAR 0.5s]             freeze frame
[TAKE 2]                    usar o segundo take dessa fala
[SILENCIO 0.5s]             pausa proposital, nao cortar
```

Duas instrucoes que mudam o resultado e quase ninguem escreve:

- **"Corte todas as pausas acima de 0,4s"** — regra global, evita marcar pausa por pausa. Se a
  gravacao tem muito respiro e repeticao, rode `edicao-de-video` antes e entregue o video ja
  limpo.
- **"Primeiro corte tem que acontecer antes de 00:01,5"** — o corte precoce e um dos maiores
  fatores de hook rate. Sem essa instrucao o editor deixa o primeiro plano rodar 4 segundos.

## Texto na tela — o campo mais mal especificado

Texto na tela sem timing e a causa numero um de rodada de ajuste. Especifique sempre 5 coisas:

```
TEXTO 01
  Frase:    "3 anos achando errado"
  Entrada:  00:00,3
  Saida:    00:03,0
  Posicao:  centro superior, dentro da area segura
  Estilo:   bold, branco com contorno preto, ~7% da altura do quadro
```

Regras: no maximo 8 palavras por bloco de texto, no maximo 1 bloco por vez na tela, e o texto
tem que ser legivel sem pausar o video.

## Template de briefing

```
================================================================
BRIEFING DE EDICAO — [nome do criativo]
================================================================

1. IDENTIFICACAO
   Criativo:        [nome/codigo]
   Oferta:          
   Angulo:          
   Temperatura:     [fria / morna / remarketing]
   Duracao alvo:    [45s]
   Prazo:           

2. ARQUIVOS BRUTOS
   Local:           [pasta]
   Takes:           [quais usar, quais descartar]

3. REFERENCIA
   [link ou descricao de 1-2 videos]
   O que copiar da referencia: [ritmo / estilo de legenda / energia]
   O que NAO copiar: 

4. ROTEIRO COM TIMESTAMP E CORTES
   [00:00-00:03] GANCHO
     Fala: "..."
     Visual: [enquadramento]
     Corte: [JUMP CUT em 00:01,2]
     Texto na tela: TEXTO 01
   [00:03-00:15] IDENTIFICACAO
     ...
   [continuar por bloco]

5. TEXTO NA TELA
   [lista completa: frase, entrada, saida, posicao, estilo]

6. LEGENDA
   Estilo:          [palavra por palavra / frase inteira]
   Posicao:         [centro-baixo, dentro da area segura]
   Fonte e cor:     
   Destaque:        [palavra-chave em cor diferente? quais?]

7. TRILHA E AUDIO
   Musica:          [link ou "biblioteca livre, energia media, sem vocal"]
   Volume:          [trilha a -18dB abaixo da fala]
   Entra em:        | Sai em: 
   Efeitos:         [whoosh no corte de 00:12, sem mais nada]
   Fala:            normalizada, sempre acima da trilha

8. REGRAS GLOBAIS
   - Cortar toda pausa acima de 0,4s
   - Primeiro corte antes de 00:01,5
   - Nada critico nos 14% superiores nem nos 20% inferiores em 9:16
   - Sem marca dagua, sem transicao produzida, sem zoom automatico

9. ENTREGA
   Formatos:        9:16 (1080x1920) + 4:5 (1080x1350)
   Codec:           MP4 / H.264 / AAC / 30fps
   Legenda:         queimada
   Nomenclatura:    [ver secao abaixo]
   Entregar tambem: [projeto aberto? frames avulsos? versao sem legenda?]

10. O QUE NAO FAZER
   [lista curta e especifica]
================================================================
```

## Nomenclatura de arquivo

Sem convencao, em duas semanas ninguem sabe qual arquivo e o vencedor. Use um padrao fixo:

```
[oferta]_[angulo]_[formato]_[variavel]_[versao]_[proporcao]

nutra01_dorarticular_ugc_gancho-b_v03_9x16.mp4
renda01_momentoclt_estatico_headline-a_v01_4x5.jpg
```

Regras:
- Minusculas, sem acento, sem espaco. Separador `_` entre campos, `-` dentro do campo.
- O campo **variavel** e o que muda em relacao ao criativo base. E ele que faz a leitura de
  resultado funcionar em `iterar-vencedor`.
- Versao com dois digitos (`v01`), nao `final`, `final2`, `finalmesmo`.
- O nome do arquivo deve bater com o nome do anuncio na plataforma. Se divergir, o relatorio
  fica inutil.

## Como escrever briefing que nao gera 5 rodadas

| Pratica | Efeito |
|---|---|
| **Referencia visual sempre** | Elimina a rodada inteira de "nao era esse o tom" |
| **Decida o que voce se importa, libere o resto** | Liste o que e fixo e diga explicitamente onde o editor tem liberdade. Editor travado em tudo entrega devagar e pior |
| **Uma rodada de ajuste programada** | Diga "vou pedir 1 rodada de ajuste". Expectativa combinada evita atrito |
| **Peca o corte bruto do gancho primeiro** | Aprove os 3 primeiros segundos antes do video inteiro. Se o gancho esta errado, o resto foi retrabalho |
| **Escreva o que NAO fazer** | Mais eficiente que descrever o que fazer. "Sem transicao de zoom, sem efeito de glitch, sem musica com vocal" |
| **Numere tudo** | Feedback vira "TEXTO 03 entra tarde" em vez de "aquele texto do meio" |
| **Nao mande feedback por audio solto** | Escreva com timestamp: "00:14 — cortar 1s antes" |

Se o mesmo tipo de erro repete em varios projetos, o problema e o template, nao o editor.
Adicione a regra ao bloco 8 (regras globais) e ela nunca mais vira ajuste.

## Saida

Entregue o template preenchido, completo, em bloco de codigo copiavel. Sem seus comentarios
dentro dele — o documento vai inteiro para outra pessoa.

Depois do template, entregue separado:
- **Checklist de recebimento** — o que conferir quando o video chegar (duracao, proporcoes,
  legibilidade em miniatura, area segura, audio, nomenclatura)
- **Lista de arquivos esperados** — nome exato de cada entrega

## Proximo passo

O roteiro vem de `roteiro-ugc`; o texto do post de `copy-de-anuncio`. Se o material bruto tem
muita pausa e repeticao, limpe antes com `edicao-de-video`. Entregue o video para
`compliance-criativo` antes de subir. Quando o criativo performar, use a nomenclatura para
rastrear e gerar variacoes em `iterar-vencedor`.
