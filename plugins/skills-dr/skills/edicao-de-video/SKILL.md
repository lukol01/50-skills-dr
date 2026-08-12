---
name: edicao-de-video
description: Corta pausas, respiros, erros e repeticoes de uma gravacao usando transcricao com timestamp e ffmpeg, sem depender de software de edicao. Use quando o usuario disser "cortar as pausas do video", "remover silencio", "tirar os erros da gravacao", "limpar a gravacao", "deixar o video mais dinamico", "editar automaticamente", ou tiver gravacao bruta de talking head, UGC ou aula.
---

# Edicao de Video por Transcricao

Gravacao bruta de fala tem 20% a 40% de tempo morto: pausa, respiro, "eeeh", frase comecada e
abandonada, a mesma frase dita tres vezes ate sair certa. Cortar isso na mao e o trabalho mais
caro e mais chato da producao de criativo.

Esta skill descreve o **processo** e as ferramentas de linha de comando genericas para
executa-lo. Nao depende de nenhum software proprietario nem de assinatura.

## Ferramentas

| Ferramenta | Para que |
|---|---|
| **ffmpeg / ffprobe** | Extrair audio, detectar silencio, cortar, concatenar, inspecionar |
| **Modelo de transcricao com timestamp por palavra** | Whisper e variantes locais (implementacoes em C/C++, versoes aceleradas por GPU). O requisito e **timestamp por palavra**, nao so por frase |
| **Ambiente com shell** | Bash, jq ou Python para tratar a lista de cortes |

Confirme antes de comecar: `ffmpeg -version` e o modelo de transcricao instalado. Se o usuario
nao tiver, oriente a instalacao antes de prosseguir — nao gere comandos que vao falhar.

## O fluxo — 7 etapas

```
1. INSPECIONAR  →  2. EXTRAIR AUDIO  →  3. TRANSCREVER  →  4. DETECTAR
                                                              ├ silencios
                                                              └ repeticoes
                          ↓
5. MONTAR LISTA DE CORTES  →  6. APLICAR CORTE  →  7. VERIFICAR
```

### 1. Inspecionar o arquivo

Descubra fps, resolucao, codec e quantidade de trilhas de audio antes de qualquer coisa.

```bash
ffprobe -v error -show_entries stream=index,codec_type,codec_name,r_frame_rate,width,height \
  -of default=noprint_wrappers=1 entrada.mp4
```

Se houver **mais de uma trilha de audio** (comum em gravacao de tela: microfone + sistema),
anote — o corte precisa preservar todas.

### 2. Extrair o audio para transcricao

Transcrever direto do MP4 funciona, mas WAV mono 16kHz e o formato que os modelos esperam e
transcreve mais rapido.

```bash
ffmpeg -i entrada.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav
```

`-vn` descarta video, `-ac 1` faz mono, `-ar 16000` reamostra para 16kHz.

### 3. Transcrever com timestamp por palavra

Rode o modelo de transcricao pedindo saida em JSON com timestamp **por palavra**. A opcao exata
varia por implementacao (comumente algo como `--output_format json` mais uma flag de word
timestamps), entao verifique o `--help` da ferramenta instalada.

O que voce precisa ter no fim: uma lista de objetos com `palavra`, `inicio`, `fim`.

```json
[
  {"word": "eu",     "start": 1.240, "end": 1.380},
  {"word": "passei", "start": 1.380, "end": 1.760},
  {"word": "tres",   "start": 2.910, "end": 3.140}
]
```

O intervalo entre `end` de uma palavra e `start` da proxima e **onde os cortes moram**.

### 4a. Detectar silencios

Duas vias. Use as duas e cruze — elas erram em situacoes diferentes.

**Via ffmpeg (`silencedetect`)** — mede energia do audio, pega respiro e ruido de fundo:

```bash
ffmpeg -i audio.wav -af silencedetect=noise=-32dB:d=0.35 -f null - 2> silencios.txt
```

A saida traz linhas `silence_start`, `silence_end` e `silence_duration`.

**Via transcricao** — mede lacuna entre palavras, nao confunde respiro audivel com fala:

```
para cada par de palavras adjacentes:
  lacuna = proxima.start - atual.end
  se lacuna > limiar: candidato a corte
```

Parametros tipicos por tipo de gravacao — use como ponto de partida:

| Tipo | Limiar (`noise`) | Duracao min. (`d`) | Pausa residual | Observacao |
|---|---|---|---|---|
| **UGC no celular** | -28dB | 0,30s | 0,15s | Ruido ambiente alto, seja conservador |
| **Talking head com microfone** | -38dB | 0,35s | 0,18s | Audio limpo, pode ser agressivo |
| **Gravacao de tela / aula** | -35dB | 0,45s | 0,25s | Pausa faz parte do didatismo, corte menos |
| **Depoimento** | -30dB | 0,40s | 0,20s | Naturalidade importa mais que ritmo |

Regra pratica: **nao corte a pausa inteira.** Deixe a pausa residual da tabela. Se voce zera, a
fala fica sem respiro e o video soa artificial e cansativo.

Nunca corte pausa **intencional** (a pausa dramatica antes da virada). Marque essas por
timestamp no roteiro antes de rodar o processo.

### 4b. Detectar repeticoes e falsos comecos

Aqui esta o ganho real, e nenhum detector de silencio faz isso. O metodo: **comparar trechos
adjacentes na transcricao** e, quando dois trechos proximos dizem quase a mesma coisa, manter
o ultimo e descartar os anteriores.

```
para cada janela de 3 a 12 palavras na transcricao:
  compare com a janela seguinte (dentro de uma distancia de ~10s)
  normalize: minusculas, sem pontuacao, sem palavras de preenchimento
  calcule similaridade (razao de palavras em comum, ou distancia de edicao)
  se similaridade > 0.8:
      marque o trecho ANTERIOR para corte
      preserve o trecho POSTERIOR
```

Por que preservar o posterior: quem grava erra e refaz. A ultima tentativa e quase sempre a boa.

Sinais adicionais de falso comeco: **muleta isolada** ("eeeh", "hum", "tipo" cercados de pausa
dos dois lados); **frase abandonada** (palavras, pausa longa, recomeco com as mesmas 2-3
palavras iniciais); **repeticao imediata** ("o o teste"); **marcador falado** (o criador diz
"corta isso", "errei" — corte o trecho anterior tambem).

**Sempre apresente as repeticoes detectadas para aprovacao humana antes de cortar.** Silencio e
seguro de cortar automaticamente; repeticao nao — o algoritmo pode confundir enfase proposital
("nao, nao, nao e isso") com erro.

### 5. Montar a lista de cortes

Converta tudo em uma lista de **segmentos a MANTER** (nao a remover — e mais simples de
aplicar).

```
mantidos = []
cursor = 0
para cada corte ordenado por inicio:
    corte.inicio += padding      # afasta o corte do fim da palavra anterior
    corte.fim    -= padding      # afasta o corte do inicio da proxima palavra
    se corte.fim - corte.inicio < 0.12: descarte esse corte  # nao vale
    mantidos.append((cursor, corte.inicio))
    cursor = corte.fim
mantidos.append((cursor, duracao_total))
```

Depois, **funda segmentos mantidos com menos de 0,3s de duracao** com o vizinho. Segmento
minusculo gera corte picotado que soa metralhadora.

### Padding — como nao engolir o inicio da palavra

O erro mais comum do corte automatico: a consoante inicial some ("...essa" no lugar de "pressa").
Causa: o timestamp da transcricao marca o inicio do **som vocalico**, e o detector de silencio
nao ouve consoante surda (p, t, k, f, s).

Correcao: **padding de 0,08s a 0,15s em cada ponta** do trecho cortado. Se ainda engolir, suba
o padding do **fim** do corte (o lado que precede a proxima palavra) para 0,20s — esse e o lado
que causa o problema. Aplique fade de 5-10ms nas emendas para evitar estalo (`afade`, etapa 6).

### 6. Aplicar o corte

**Opcao A — cortar segmentos e concatenar** (mais confiavel, preserva sincronia):

```bash
# um comando por segmento mantido
ffmpeg -ss 0 -to 12.48 -i entrada.mp4 -c copy -avoid_negative_ts make_zero seg_000.mp4
ffmpeg -ss 13.02 -to 41.70 -i entrada.mp4 -c copy -avoid_negative_ts make_zero seg_001.mp4

# lista para concatenacao
printf "file 'seg_000.mp4'\nfile 'seg_001.mp4'\n" > lista.txt

ffmpeg -f concat -safe 0 -i lista.txt -c copy saida.mp4
```

`-c copy` nao reencoda: rapido e sem perda. Limitacao: o corte cai no **keyframe** mais proximo,
o que pode deslocar o ponto em ate 1-2 segundos. Se a precisao importar (e em corte de pausa
importa), troque `-c copy` por `-c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k`, ou
force keyframe denso na origem para poder usar `-c copy` com precisao:

```bash
ffmpeg -i entrada.mp4 -c:v libx264 -crf 18 -g 15 -keyint_min 15 -sc_threshold 0 \
  -c:a aac -b:a 192k origem_keyframes.mp4
```

**Opcao B — um comando so, com filtros** (evita arquivos intermediarios):

```bash
ffmpeg -i entrada.mp4 -filter_complex "
[0:v]trim=0:12.48,setpts=PTS-STARTPTS[v0];
[0:a]atrim=0:12.48,asetpts=PTS-STARTPTS,afade=t=out:st=12.43:d=0.01[a0];
[0:v]trim=13.02:41.70,setpts=PTS-STARTPTS[v1];
[0:a]atrim=13.02:41.70,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.01[a1];
[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k saida.mp4
```

Pontos que garantem sincronia:
- `setpts=PTS-STARTPTS` e `asetpts=PTS-STARTPTS` em **todo** segmento. Sem isso o audio
  descola do video.
- `concat=n=N:v=1:a=1` com `n` igual ao numero de segmentos.
- Os `afade` de 10ms nas emendas eliminam o estalo.
- Para **multiplas trilhas de audio**, replique a cadeia `atrim` por trilha (`[0:a:0]`,
  `[0:a:1]`) e mapeie cada saida separadamente.

Com muitos segmentos (comum: 80 a 200 cortes), gere o `filter_complex` por script e passe via
`-filter_complex_script arquivo.txt` — a linha de comando estoura.

**Extra: ajuste fino de ritmo.** Depois de limpo, acelerar levemente costuma melhorar retencao:

```bash
ffmpeg -i saida.mp4 -filter_complex "[0:v]setpts=PTS/1.08[v];[0:a]atempo=1.08[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac saida_108.mp4
```

Acima de 1,15x a fala comeca a soar acelerada. Use com criterio.

### 7. Verificar antes de publicar

Nao pule. Corte automatico erra e o erro e sempre no lugar mais visivel.

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 entrada.mp4 saida.mp4
```

Checklist obrigatorio:

- [ ] **Duracao final faz sentido** — reducao tipica de 15% a 35%. Reducao de 60% quase sempre
      significa limiar errado
- [ ] **Assista os 5 primeiros segundos** inteiros. O gancho e a parte que nao pode ter emenda
- [ ] **Escute com fone** procurando estalo nas emendas
- [ ] **Confira 3 pontos aleatorios** procurando palavra engolida
- [ ] **Sincronia labial** no final do video (o lugar onde o descasamento acumula aparece)
- [ ] **Todas as trilhas de audio presentes** se a origem tinha mais de uma
- [ ] **Sentido preservado** — o corte de repeticao nao pode ter removido uma negacao
- [ ] **Pausas intencionais preservadas**
- [ ] Compare com o original se algum trecho ficou confuso

O item mais critico: **corte de repeticao pode inverter o sentido de uma frase.** Se o criador
disse "isso nao funciona... isso nao funciona pra todo mundo" e o algoritmo cortou o trecho
errado, voce publicou uma afirmacao que ele nao fez. Sempre revise as repeticoes cortadas.

## Armadilhas

- **Limiar agressivo demais.** Fala picotada, sem respiro, cansativa. Sintoma: reducao acima de
  45%.
- **Cortar sem padding.** Palavras engolidas. Sempre 0,08s minimo.
- **`-c copy` esperando precisao de frame.** O corte pula pro keyframe. Reencode ou force
  keyframes densos.
- **Esquecer `setpts`/`asetpts`.** Audio dessincroniza progressivamente.
- **Perder a segunda trilha de audio.** Comum em gravacao de tela. Confira no ffprobe antes.
- **Cortar repeticao sem revisao humana.** Risco de inverter sentido.
- **Cortar a pausa dramatica.** Marque as intencionais antes de rodar.
- **Nao guardar o original.** Trabalhe sempre em copia.

## Saida

```
## Edicao — [arquivo]

### Diagnostico
Duracao original: | fps: | resolucao: | trilhas de audio: 
Silencios detectados: [n] | tempo total: [s]
Repeticoes / falsos comecos detectados: [n]

### Repeticoes para aprovacao
| # | Timestamp | Trecho a cortar | Trecho preservado | Confianca |
|---|-----------|-----------------|-------------------|-----------|

### Parametros usados
limiar: | duracao minima: | padding: | pausa residual: 

### Comandos
[bloco executavel completo, na ordem]

### Resultado
Duracao final: [s] | Reducao: [%] 
Checklist de verificacao: item a item
```

Sempre apresente a lista de repeticoes **antes** de executar o corte. Silencio corta direto;
repeticao pede confirmacao.

## Proximo passo

Video limpo vai para `briefing-editor` receber legenda, texto na tela, trilha e proporcoes de
entrega. O roteiro de origem vem de `roteiro-ugc`. Depois de montado, passe por
`compliance-criativo` antes de subir. Se o video performar, gere variacoes de gancho em
`iterar-vencedor` — reeditar ritmo e uma lateralizacao horizontal barata.
