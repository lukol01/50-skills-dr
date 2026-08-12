---
name: nome-de-produto
description: Gera e filtra nomes de produto, metodo, mecanismo, bonus e garantia, com checagem de disponibilidade. Use quando o usuario pedir "nome pro produto", "como chamar meu metodo", "nomear o mecanismo", "naming", "nome do bonus", "esse nome e bom", "checar se o nome ja existe", ou quando a oferta estiver pronta mas sem nome proprio.
---

# Nome de Produto

Nome nao e decoracao. Nome e o que transforma conteudo em **ativo**: "Modulo 3" nao tem valor
percebido, "Protocolo dos 21 Dias" tem. E o mesmo conteudo.

Em direct response, quatro coisas precisam de nome: **produto, mecanismo, bonus e garantia**. Cada
uma segue uma logica diferente.

Leia o `CLAUDE.md` do projeto pra saber nicho, avatar, promessa e mecanismo antes de gerar. Nome
sem contexto de avatar e sorteio.

## O que nomear e com que logica

| Elemento | Funcao do nome | Estilo |
|---|---|---|
| **Produto** | Ser lembrado e buscado. E o guarda-chuva | Mais amplo, mais memoravel, pode ser abstrato |
| **Mecanismo / metodo** | Sustentar o COMO. Da corpo a explicacao | Mais tecnico ou mais visual. Precisa soar como "coisa que existe" |
| **Bonus** | Somar valor percebido no stack | Mais especifico e mais utilitario. Diz o que resolve |
| **Garantia** | Virar item de oferta, nao politica | Curto, com a palavra risco/protecao ou verbo condicional |

Regras de coerencia:
- O **mecanismo** nao pode ter o mesmo nome do **produto**. Se tiverem, voce perde a camada de
  explicacao — o produto vira o metodo e nao ha nada pra explicar antes da oferta
- Os **bonus** devem parecer da mesma familia entre si, mas nao competir com o produto em forca
- Um nome forte de bonus canibalizando o produto e sinal de que voce escolheu o produto errado

## Os 6 padroes de naming

**1. Composto descritivo** — duas ou tres palavras conhecidas que descrevem resultado ou formato.
`[metodo]+[tema]` "Protocolo Metabolico", `[formato]+[beneficio]` "Mapa da Recuperacao",
`[tema]+[tempo]` "Rotina de 15 Minutos".
*Pró:* entendimento imediato, zero curva. *Contra:* facil de copiar, dificil de proteger.
*Melhor pra:* publico frio, nicho pouco sofisticado, low ticket.

**2. Neologismo** — palavra inventada por fusao (`[raiz A]+[raiz B]` de duas palavras do tema) ou
sufixacao (`-ol, -ex, -ia, -max, -zen`).
*Pró:* unico, registravel, dominio livre. *Contra:* precisa ser explicado, nao carrega beneficio
sozinho. *Melhor pra:* mecanismo, nutra, produto que vira marca.

**3. Sigla / acronimo** — iniciais que formam palavra pronunciavel, cada letra uma etapa:
"M.A.P.A. — Mapear, Ajustar, Praticar, Avancar".
*Pró:* parece sistema, facilita ensinar as etapas. *Contra:* forcado se as palavras nao encaixarem
naturalmente — e da pra sentir. *Melhor pra:* metodo com etapas claras.

**4. Metafora** — imagem concreta do mecanismo: "Efeito Dominó", "Chave Mestra", "Ponto de
Virada", "Interruptor".
*Pró:* gruda, explica sozinho, ajuda a copy inteira. *Contra:* metafora batida no nicho vale nada.
*Melhor pra:* mecanismo e big idea. Ver `mecanismo-unico` e `big-idea`.

**5. Numero + substantivo** — "7 Gatilhos", "Os 4 Pilares", "Metodo 3x3", "Protocolo 21 Dias".
*Pró:* promessa de finitude ("e so isso"), reduz medo de complexidade. *Contra:* numero redondo
soa inventado; quebrado ou impar soa mais real. *Melhor pra:* low ticket, consumo rapido.

**6. Nome-promessa** — o nome e o resultado: "Sono Restaurado", "Barriga Zero", "Primeira Venda".
*Pró:* conversao imediata, dispensa explicacao. *Contra:* risco de compliance em saude e renda —
o nome vira afirmacao de resultado. Nesses nichos, valide com `compliance-criativo` antes.

## Os 6 criterios de filtro

Todo nome candidato passa por estes seis. Falhou em um, cai.

1. **Pronunciavel** — o avatar fala em voz alta na primeira tentativa? Se hesita, o nome nao se
   espalha por indicacao.
2. **Memorizavel** — teste das 24h: escreva, feche, tente lembrar depois. Ate 3 palavras, 2-3
   silabas cada, sobrevive melhor.
3. **Sem colisao no nicho** — se um concorrente ja usa algo parecido, voce paga pra construir a
   memoria dele.
4. **Dominio disponivel** — pelo menos `.com.br` ou `.com`. Nao precisa ser exato, mas precisa
   existir variacao limpa.
5. **Sem conotacao negativa** — cheque girias, duplo sentido regional e significado em outro
   idioma se o publico for misto.
6. **Escrevivel de ouvido** — ouviu no video, consegue digitar certo? Grafia ambigua perde busca
   organica e trafego de marca.

Extra pra low ticket: **cabe no titulo do checkout e no anuncio.** Nome longo quebra layout,
trunca em plataforma e some no criativo.

## Processo — gerar 20 e filtrar

Nao gere 3 nomes. Gere 20, porque os 3 primeiros sao sempre os obvios do nicho.

### Etapa 1 — Insumos (antes de gerar)

Reuna e escreva:
- Resultado prometido, em uma frase
- Mecanismo (o COMO), em uma frase
- Palavras que o avatar realmente usa — puxe de `linguagem-de-mercado`
- Tempo/quantidade envolvidos (dias, passos, pilares)
- Nomes que os concorrentes ja usam — puxe de `mapa-concorrentes` e `espionagem-biblioteca`

### Etapa 2 — Gerar 20, distribuidos

Gere **3 a 4 por padrao**, cobrindo os 6 padroes. Nao gere 20 do mesmo tipo — a diversidade e o
que faz aparecer o nome bom.

```
Composto descritivo:  4
Neologismo:           3
Sigla/acronimo:       3
Metafora:             4
Numero + substantivo: 3
Nome-promessa:        3
```

### Etapa 3 — Corte rapido (20 -> 8)

Elimine sem dó:
- Qualquer um que exija explicacao pra fazer sentido
- Qualquer um com mais de 4 palavras
- Qualquer um que ja soe como concorrente conhecido
- Qualquer um que voce nao conseguiria falar em video sem gaguejar

### Etapa 4 — Filtro dos 6 criterios (8 -> 3)

Monte a tabela e pontue:

```
| Nome | Pronunciavel | Memoravel | Sem colisao | Dominio | Sem conotacao | Escrevivel | Total |
```

### Etapa 5 — Checagem de disponibilidade (nos 3 finalistas)

So agora, porque a checagem custa tempo.

### Etapa 6 — Teste de uso real

Escreva os 3 finalistas dentro de contexto real antes de decidir:
- Uma headline de anuncio
- A frase "voce esta prestes a conhecer o [nome]"
- O botao do checkout
- Dito em voz alta, como no video

O nome vencedor e o que sobrevive aos quatro. Muitos nomes bonitos no papel morrem quando ditos
em voz alta.

## Checagem pratica de disponibilidade

Rode nesta ordem, e registre o resultado de cada uma:

**1. Google — busca exata.** Pesquise `"nome exato"` entre aspas e depois `"nome exato" +
[nicho]`. Procure produto igual, marca conhecida, significado indesejado. Se a primeira pagina
inteira for de outra coisa forte, voce vai brigar por atencao pra sempre.

**2. Biblioteca de anuncios.** E onde voce descobre se um concorrente ja roda verba naquele nome
— a colisao mais cara de todas, porque acontece no mesmo leilao. Ver `espionagem-biblioteca`.

**3. Dominio.** Cheque `.com.br` e `.com`. Ambos tomados por projeto ativo do mesmo tema:
descarte. Tomados por parking: considere variacoes (`metodo[nome].com.br`,
`[nome]oficial.com.br`) — mas sufixo perde forca em busca de marca.

**4. Redes sociais.** Cheque o @handle nas plataformas do nicho. Handle ocupado por conta ativa
do mesmo tema e colisao; conta morta e contornavel com variacao.

**5. INPI — marca registrada no Brasil.** Busque na base de marcas do INPI, na classe do seu
segmento. Importa por dois motivos: usar marca registrada de terceiro pode gerar notificacao e
derrubar a operacao inteira; e se estiver livre, voce pode registrar e proteger.

Nao afirme ao usuario que o nome "esta livre juridicamente" — a busca no INPI e indicio, nao
parecer. Reporte o que encontrou e oriente consulta a advogado ou agente de propriedade
industrial antes de investir pesado em marca.

**6. Extra** — busque em foruns e girias, pra pegar conotacao negativa que os canais anteriores
nao mostram.

### Como reportar a checagem

```
NOME: __
  Google exato:        limpo / colisao fraca / colisao forte — [o que apareceu]
  Biblioteca de anuncios: nenhum / [n] anunciantes no nicho
  Dominio .com.br:     livre / tomado (ativo|parking)
  Dominio .com:        livre / tomado
  @handle:             livre / tomado (ativo|inativo)
  INPI:                nenhum registro na classe / registro encontrado: [detalhe]
  Conotacao:           ok / atencao: [detalhe]
  VEREDITO:            seguir / seguir com variacao / descartar
```

## Armadilhas

**Nome que descreve o formato e nao o resultado** — "Curso Completo de X" nao e nome, e categoria.

**Nome bonito que o avatar nao entende** — palavra em ingles ou termo tecnico em publico que nao
usa aquele vocabulario.

**Nome do produto igual ao do mecanismo** — colapsa a camada explicativa da copy.

**Nome longo demais** — quebra no checkout, trunca no anuncio, some no criativo.

**Nome-promessa em nicho regulado** — risco de reprovacao de anuncio e de problema legal.

**Escolher sem checar biblioteca de anuncios** — voce descobre a colisao pagando por ela.

**Registrar dominio antes de validar pronuncia em voz alta** — o teste de audio derruba mais nome
do que qualquer outro.

## Saida

```
INSUMOS
  Resultado / mecanismo / palavras do avatar / nomes ja usados no nicho

20 CANDIDATOS
  Agrupados pelos 6 padroes

TABELA DE FILTRO (8 finalistas)
  Pontuacao nos 6 criterios

3 FINALISTAS — CHECAGEM
  Relatorio de disponibilidade de cada um (formato acima)

RECOMENDACAO
  Nome do produto: __
  Nome do mecanismo: __
  Nomes dos bonus: __
  Nome da garantia: __
  Por que este conjunto e coerente entre si
  Variacao de dominio sugerida
  Ressalva legal: busca no INPI e indicio, nao parecer juridico
```

## Proximo passo

Com os nomes definidos, aplique em `arquitetura-oferta` (entregaveis e bonus com nome proprio no
stack), em `mecanismo-unico` (o mecanismo so gruda com nome) e em `garantia-e-risco` (garantia
nomeada converte mais que politica de X dias). Se o nome for virar o eixo da comunicacao inteira,
valide contra `big-idea`. Em nicho de saude ou renda, passe o nome-promessa por
`compliance-criativo` antes de subir anuncio.
