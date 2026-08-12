---
name: engenharia-reversa-vsl
description: Transforma uma VSL, pagina ou copy de concorrente em estrutura bloco a bloco, com o porque de cada escolha. Use quando o usuario mandar link ou transcricao de VSL, pedir para "fazer engenharia reversa", "quebrar essa VSL", "extrair a estrutura", "analisar essa copy", "modelar essa oferta", ou quiser montar swipe file.
---

# Engenharia Reversa de Copy

Dois propositos, e voce precisa saber qual antes de comecar:

1. **Swipe file** — catalogar copy validada como referencia futura
2. **Base de modelagem** — extrair estrutura pra construir oferta nova em cima (rode
   `modelagem-mcai` na sequencia)

Pergunte qual dos dois no inicio. Muda a profundidade e o que enfatizar.

## Principios

**Preencha todos os slots.** Se algo nao e identificavel no material, marque
`[nao identificavel]`. Nunca invente pra completar.

**Copie trechos literais** nos slots que pedem (hook, super-credibilidade, tese). A citacao
literal e a prova de que a extracao foi precisa. Parafrase perde o que importa.

**Comente o porque.** Nao basta dizer "usou hook de noticia". Explique por que aquele hook
funciona naquele nicho, com aquele avatar, naquele nivel de consciencia.

**Separe o transferivel do especifico.** Sempre pergunte: isso serve em qualquer copy, so nesse
nicho, ou so pra esse expert?

## Processo

### Passo 1 — Coletar

Peca ao usuario o que houver: link ou transcricao da VSL, anuncios que levam a ela, pagina de
oferta, contexto do nicho. Trabalhe com o que vier — material parcial rende extracao parcial,
o que ja e util.

### Passo 2 — Mapear o esqueleto antes do detalhe

Antes de preencher slot, localize:

- Onde termina a lead (normalmente onde comeca a historia do expert)
- Onde esta o mecanismo do problema e o da solucao
- Onde esta o pico emocional
- Em que minuto a oferta e revelada
- Quantos depoimentos e em que momentos
- Quantos CTAs e onde

Esse mapa de alto nivel evita se perder no detalhe e perder a arquitetura.

### Passo 3 — Preencher os slots

## Slots da extracao

### 1. Contexto
Nicho. Ticket estimado. Avatar inferido. Angulo central. Nivel de consciencia trabalhado.

### 2. Anuncios de entrada
Hooks usados. Construcoes logicas. Quais ideias do anuncio reaparecem na VSL.

### 3. Hook da lead
Trecho **literal**. Tipo (noticia, contraintuitivo, pergunta, historia, quebra de padrao).
Por que funciona.

### 4. Headline da pagina
Trecho literal. Subheadline. Promessa principal extraida.

### 5. Estrutura da lead em blocos
Decomponha em blocos sequenciais nomeados. Exemplo de decomposicao:

```
1. Hook de noticia
2. Constroi superestrutura citando marcas grandes
3. Atrela beneficio e contorna objecao
4. Vende facilidade com analogia
5. Picture de tarefas
6. Volta ao gancho de noticia
7. Cita dores
8. Picture de desejo
9. Depoimentos
10. Constroi desejo com perguntas
11. Vende visualizacao com misterio
```

### 6. Bloco de super-credibilidade
Copia literal da abertura. Depois, checklist estrutural:

- Anti-ostentacao proposital?
- Numero especifico de resultado (nao arredondado)?
- Tempo de operacao declarado?
- Protagonista emocional alem do dinheiro (filho, pais, parceiro)?
- Historia de queda e fundo do poco?
- Tentativas fracassadas anteriores?
- Momento de descoberta?
- Transformacao concreta com numeros?

### 7. Dores e desejos catalogados
Lista exaustiva de cada dor citada e cada desejo construido. Marque quais sao reutilizaveis em
outras copies do mesmo nicho.

### 8. Objecoes quebradas
Toda objecao atacada explicitamente. Depois agrupe: as objecoes formam cluster tematico
(inadequacao pessoal, medo de nao funcionar, falta de tempo, preco, desconfianca)?

### 9. Tese
Copia literal. Estrutura logica em passos numerados. Identifique dentro dela o mecanismo do
problema e o da solucao. Qual crenca pre-existente esta sendo canalizada. Que provas sustentam
(midiaticas, analogicas, demonstrativas).

### 10. Construcao do produto
Como o produto nasce na narrativa. Por que esta sendo vendido agora. Por que a esse preco. Por
que a esse publico. Se nao houver esse bloco, registre — e uma lacuna explorabile.

### 11. Oferta
Nome. Promessa central. Escassez declarada. Todos os bullets de entregavel, com o padrao de
formatacao que seguem.

### 12. Garantia
Tipo (incondicional, condicional, dupla). Prazo. Se e nomeada como produto. Estrutura usada.

### 13. Bonus
Lista completa. Quantidade e tipos (escassez, tangivel nomeado, secreto). Preco-ancora
individual. Total empilhado.

### 14. Ancoragens emocionais
Todas as perguntas de ancoragem. Quais vetores emocionais cobrem (seguranca, aspiracao,
gratidao, amor parental, status, liberdade). A cobertura e ampla ou repete o mesmo gatilho?

### 15. CTA
Trechos literais. Quantas vezes aparece. Estilos usados (indireto, com valor, com escassez,
com prova, direto, empilhado).

### 16. Padroes transferiveis — sintese
Tres listas separadas: estrutura universal, padrao do nicho, especifico do expert (nao modelar).

### 17. Lacunas e fraquezas
O que essa copy faz mal. O que falta. O que daria pra melhorar.

Esta secao alimenta diretamente o "corrigir" da modelagem. Nao pule — e onde esta sua vantagem
sobre o concorrente.

## Padroes tipicos por nicho

Use como lente de leitura, nao como gabarito:

**Renda extra:** hook de noticia com numero-ancora. Super-credibilidade com familia como
protagonista. Tese economica (premissa obvia, calculo, conclusao). Garantia nomeada.

**Saude e longevidade:** hook de narrativa cotidiana. Prova com depoimentos narrados (nome,
idade, numero). Promessa multidimensional. Tela visual de "voce nao vai precisar fazer X".
Ancoragem contra custo recorrente do nicho.

**Emagrecimento:** mecanismo do problema com base biologica. Storytelling de vergonha.
Antes e depois visual. Ritual ou receita nomeada.

**Relacionamento:** storytelling de rejeicao. Mecanismo comportamental simples. Demonstracao
com pessoa real. CTA emocional.

## Saida

Markdown estruturado, um heading por slot, na ordem acima. Formato pensado pra colar direto no
swipe file do usuario.

Ao final, pergunte: vai pro arquivo ou vai modelar? Se for modelar, ofereca rodar
`modelagem-mcai`.
