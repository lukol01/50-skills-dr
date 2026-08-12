---
name: iterar-vencedor
description: Pega um criativo que esta performando e gera 10 variacoes preservando o que funciona, usando lateralizacao horizontal e vertical com isolamento de variavel. Use quando o usuario disser "tenho um criativo vencedor", "quero escalar esse anuncio", "gerar variacoes", "o criativo saturou", "como replicar esse resultado", ou pedir "lateralizar" / "iterar criativo".
---

# Iterar Vencedor

Criar criativo do zero e caro e tem taxa de acerto baixa. Iterar vencedor e barato e tem taxa
de acerto alta. Uma operacao madura passa a maior parte do tempo aqui, nao no banco de angulos.

Mas iteracao tem um jeito de dar errado que quase ninguem percebe: **voce muda justamente a
parte que estava funcionando.** Por isso o primeiro passo nao e gerar variacao — e diagnosticar.

## Passo 1 — Descubra o que exatamente esta funcionando

Nunca itere antes de responder isso. Pergunte ao usuario e leia as metricas disponiveis.

| Metrica | O que ela isola | Se esta alta |
|---|---|---|
| **Hook rate** (3s / impressao) | Os 3 primeiros segundos e o formato | Gancho e abertura visual sao o ativo. **Nao toque neles** |
| **Retencao** (25%, 50%, 75%) | O corpo do video | O corpo e o ativo. Itere gancho a vontade |
| **CTR** (clique / impressao) | Copy + CTA + promessa | A promessa e o ativo |
| **Conversao na pagina** | Qualificacao do criativo | O criativo esta atraindo o publico certo |
| **Frequencia + queda de CTR ao longo do tempo** | Saturacao, nao qualidade | Nao e o criativo que esta ruim. E o publico que ja viu |

Diagnostico em duas perguntas:

1. **Onde a curva cai?** Se cai no 3s, o problema (ou o ativo) e o gancho. Se cai no 30%, e a
   transicao gancho→corpo. Se segura ate o fim e nao clica, e o CTA ou a promessa.
2. **O que e replicavel?** Um vencedor pode estar ganhando por: gancho, formato, apresentador,
   angulo, prova especifica, musica, ou pura sorte de janela. Nomeie a hipotese antes de iterar.

Escreva a hipotese em uma frase: *"Este criativo ganha porque o gancho de print de conversa
qualifica pessoas que ja tentaram e falharam."* Sem essa frase, as 10 variacoes sao chute.

## Passo 2 — Escolha o eixo de lateralizacao

Duas familias. A diferenca operacional e simples: **horizontal nao precisa gravar de novo,
vertical precisa.**

### Lateralizacao HORIZONTAL — muda so na edicao

Barata, rapida, alto volume. Use primeiro, sempre.

| Movimento | O que fazer |
|---|---|
| **Empilhar ganchos** | Cole um gancho novo de 3s na frente do video original, mantendo o corpo intacto. O movimento de maior retorno da lista |
| **Trocar musica / trilha** | Muda a sensacao sem tocar na fala. Testa energia diferente |
| **Mudar legenda** | Fonte, cor, posicao, estilo (palavra por palavra x frase). Afeta retencao mais do que parece |
| **Mudar cor / filtro** | Correcao mais quente, mais fria, mais saturada. Quebra a fadiga visual do publico |
| **Adicionar clickbait** | Elemento de curiosidade sobreposto: seta, circulo, contador, tarja, "espera o final" |
| **Reeditar ritmo** | Cortar mais seco, acelerar 1,05x, remover pausas. Ver `edicao-de-video` |
| **Trocar o texto na tela** | Mesma fala, texto diferente por cima. Muda o angulo lido sem regravar |
| **Trocar CTA final** | Ultimos 5s. Baratissimo e frequentemente muda o CPA |
| **Recortar** | Tirar 15s do meio de um video de 60s e subir como criativo proprio |
| **Trocar a capa / primeiro frame** | Especialmente em feed e em posicionamento que mostra thumbnail |

### Lateralizacao VERTICAL — muda na gravacao

Cara, lenta, alto risco e alto teto. Use quando o horizontal esgotou ou quando a hipotese exige.

| Movimento | O que fazer |
|---|---|
| **Trocar formato** | Mesmo roteiro em UGC, talking head, estatico, carrossel, gravacao de tela |
| **Trocar apresentador** | Mesmo roteiro, outra pessoa. Idade, genero, sotaque, perfil. Abre publico novo |
| **Refazer o corpo** | Mesmo gancho vencedor, corpo novo com outra prova ou outro mecanismo |
| **Trocar cenario** | Quarto, carro, rua, cozinha, escritorio. Muda quem se identifica |
| **Trocar o angulo mantendo formato** | O formato provou funcionar. Rode outro angulo dentro dele |
| **Mudar a duracao** | Versao de 15s do vencedor de 60s, e vice-versa |

Ordem recomendada: esgote horizontal (10 a 20 variacoes) antes de investir em vertical.

## Passo 3 — Isole a variavel

**Regra dura: uma variacao muda UMA coisa.**

Se voce troca musica, legenda e gancho na mesma variacao e ela ganha, voce nao aprendeu nada —
tem 3 candidatos e nenhuma resposta. E na proxima leva voce repete o erro.

| Errado | Certo |
|---|---|
| V1: gancho novo + musica nova + legenda amarela | V1: gancho novo (resto identico) |
| | V2: musica nova (resto identico) |
| | V3: legenda amarela (resto identico) |

Excecao unica: variacao **vertical** de formato inevitavelmente muda varias coisas. Nesse caso,
trate como criativo novo, nao como teste de variavel.

Consequencia pratica: **nomeie o arquivo com a variavel isolada.** Sem isso, em duas semanas
ninguem sabe o que foi testado. Convencao em `briefing-editor`.

## Pescar em outro lago

Tecnica de alto retorno e pouco usada: pegue um criativo **validado em outro nicho** e aplique
o gancho ou o formato dele no seu — desde que a **emocao dominante seja a mesma**.

O que transfere entre nichos nao e o assunto. E a emocao.

| Emocao dominante | Nichos que compartilham |
|---|---|
| Vergonha de ter deixado chegar nesse ponto | Peso, financas, dentes, organizacao da casa, ingles travado |
| Medo de estar tarde demais | Saude 40+, carreira, aposentadoria, aprender algo novo |
| Raiva de ter sido enganado | Investimento, suplemento, curso, servico mal prestado |
| Alivio de descobrir que a culpa nao era sua | Emagrecimento hormonal, dor cronica, dificuldade de aprendizado |
| Desejo de ser visto de outro jeito | Estetica, renda, relacionamento, status profissional |

Como executar:

1. Nomeie a **emocao dominante** da sua oferta (uma so).
2. Ache nichos nao concorrentes com a mesma emocao dominante.
3. Rode `espionagem-biblioteca` nesses nichos, filtrando por tempo no ar.
4. Extraia **estrutura de gancho e formato** — nunca o texto literal.
5. Reescreva com o seu avatar, seu vocabulario, seu mecanismo.

Por que funciona: dentro do nicho todo mundo modela todo mundo, e os formatos ja estao gastos
para aquele publico. Trazer estrutura de fora entrega ineditismo sem risco de angulo novo.

Cuidado: se a emocao dominante nao bate, a transferencia falha. Um gancho de raiva num publico
que sente vergonha repele.

## Gerando as 10 variacoes

Distribuicao recomendada quando o usuario pede "10 variacoes":

| Quantidade | Tipo |
|---|---|
| 4 | Horizontal — empilhamento de gancho (4 ganchos novos, corpo intacto) |
| 2 | Horizontal — edicao (musica, legenda, cor, ritmo, clickbait) |
| 1 | Horizontal — CTA trocado |
| 1 | Horizontal — recorte curto |
| 1 | Vertical — troca de formato ou apresentador |
| 1 | Pescar em outro lago — gancho importado |

Ajuste se o diagnostico do passo 1 apontar o ativo em outro lugar. Se o **corpo** e o ativo,
suba para 6 ganchos novos. Se o **gancho** e o ativo, nao gere nenhum gancho novo — varie tudo
em volta dele.

## Armadilhas

- **Iterar antes de diagnosticar.** Voce troca o gancho vencedor e perde o criativo.
- **Iterar criativo com pouco dado.** Espere volume estatistico minimo antes de chamar de
  vencedor. Um criativo com 30 impressoes nao venceu nada.
- **Confundir saturacao com queda de qualidade.** Frequencia alta + CTR caindo = publico
  esgotado. A solucao e publico novo ou angulo novo, nao mais 10 variacoes do mesmo.
- **Variacoes cosmeticas demais.** 10 variacoes que so mudam cor da legenda esgotam em 2 dias.
- **Todas as variacoes no mesmo conjunto competindo entre si.** Isso divide entrega e nenhuma
  aprende. Estruture o teste com criterio.
- **Perder o original.** Guarde o vencedor intocado. Ele continua rodando enquanto voce testa.

## Saida

```
## Iteracao — [nome do criativo vencedor]

### Diagnostico
Metricas disponiveis: [hook rate / retencao / CTR / conversao]
Onde a curva cai: 
**Hipotese do ativo (uma frase):** 
**O que NAO pode ser tocado:** 

### Variacoes

| # | Eixo | Variavel isolada | O que muda exatamente | Custo | Nome do arquivo |
|---|------|------------------|----------------------|-------|-----------------|
| 01 | horizontal | gancho | novo gancho de 3s: "..." | edicao | [convencao] |

### Ganchos novos escritos (para empilhamento)
[texto literal de cada um, com abertura visual]

### Lago externo
Emocao dominante: 
Nichos a espionar: 
Estrutura importada: 

### Ordem de teste
[o que subir primeiro e por que]
```

## Proximo passo

Ganchos novos saem de `hooks`. Se a iteracao virou criativo novo de formato diferente, use
`roteiro-ugc` ou `criativo-estatico`. As variacoes viram instrucao de producao em
`briefing-editor` e cortes em `edicao-de-video`. Antes de subir, `compliance-criativo`. Se a
saturacao for por publico e nao por criativo, rode `angulo-por-temperatura` e
`banco-de-angulos`.
