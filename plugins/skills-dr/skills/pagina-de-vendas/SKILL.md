---
name: pagina-de-vendas
description: Escreve a copy e define a estrutura de blocos de uma landing page de venda direta, mobile-first. Use quando o usuario pedir "pagina de vendas", "landing page", "LP", "copy da pagina", "estrutura da pagina", "o que colocar na LP", "pagina que converte", ou quando a VSL estiver pronta e faltar a pagina que a hospeda.
---

# Pagina de Vendas

A pagina nao e onde a venda acontece — e onde a venda **nao pode ser perdida**. A conviccao vem
da VSL, do advertorial ou do quiz. O papel da pagina e nao introduzir atrito entre a conviccao e
o checkout.

Esta skill trata de **copy e estrutura**. Implementacao, codigo e deploy nao entram aqui.

Leia o `CLAUDE.md` antes. Precisa de oferta montada, preco, garantia e mecanismo. Se faltar,
rode `arquitetura-oferta`, `precificacao-lowticket` e `garantia-e-risco`.

## Principio 1 — Mobile-first, sem excecao

A maior parte do trafego de anuncio e mobile. Desenhe pra **360 a 430px de largura** e trate
desktop como adaptacao, nunca o contrario.

Consequencias na copy, nao so no layout:

| Regra | Por que |
|---|---|
| Headline de ate 12 palavras | Acima disso ocupa 4+ linhas no celular e some a dobra |
| Paragrafo de 2 a 4 linhas | Bloco de texto denso no mobile e rolado sem leitura |
| Uma ideia por bloco visual | O leitor mobile escaneia por blocos, nao por paragrafo |
| Bullets de 1 linha | Bullet que quebra em 3 linhas deixa de ser bullet |
| Botao ocupando largura quase total | Alvo de toque, nao de clique de mouse |
| Sem tabela larga | Tabela de comparacao vira lista empilhada no mobile |
| Texto minimo 16px | Abaixo disso o navegador mobile pode dar zoom sozinho |

Teste de validacao: leia a copy inteira num celular real, com uma mao, em pe. O que voce pular,
o lead tambem pula.

## Principio 2 — Performance e conversao

Pagina lenta perde venda antes de a copy comecar. Cada segundo de espera derruba conversao, e o
trafego pago paga por esse clique perdido de qualquer jeito.

Metas:

| Metrica | Alvo |
|---|---|
| PageSpeed mobile | 90+ |
| LCP (maior elemento visivel) | abaixo de 2,5s |
| CLS (layout shift) | proximo de zero |
| Peso total acima da dobra | o menor possivel |

Regras de copy que decorrem disso:
- **A dobra tem que pintar sem depender de imagem pesada.** Se a headline so faz sentido em cima
  de uma foto de 800KB, reescreva a headline.
- **Video nao carrega automaticamente antes do texto.** O poster do player conta como LCP —
  mantenha leve.
- **Nada de fonte custom so pra um bloco.** Texto que aparece depois da fonte carregar e texto que
  ninguem le.
- **Nenhum elemento pode "pular" a pagina depois de carregada.** Banner, cronometro ou popup que
  empurra o conteudo perde o leitor que ja estava lendo.
- **Sem popup de saida na primeira dobra.** Ele dispara antes de a pagina ter dito qualquer coisa.

## Estrutura de blocos — na ordem

```
1.  BARRA SUPERIOR (opcional)     — aviso curto de oferta/prazo. Fixa, fina, sem cronometro gigante
2.  DOBRA                         — headline, subheadline, video ou imagem, CTA #1
3.  IDENTIFICACAO DA DOR          — 3 a 5 bullets que descrevem o lead melhor que ele mesmo
4.  MECANISMO DO PROBLEMA         — a causa raiz, curta. 2 a 4 paragrafos
5.  MECANISMO DA SOLUCAO          — o que resolve, e o nome do mecanismo
6.  APRESENTACAO DO PRODUTO       — o que e, em uma frase + imagem do produto (mockup)
7.  ENTREGAVEIS                   — bullets de beneficio, nao de feature
8.  CTA #2
9.  PROVA                         — depoimentos, prints, antes e depois, midiatica
10. BONUS                         — cada um com nome, promessa e ancora individual
11. EMPILHAMENTO DE VALOR         — soma dos itens, valor total, preco real
12. CTA #3 + CAIXA DE PRECO       — o bloco visualmente mais destacado da pagina
13. GARANTIA                      — nomeada, com selo, com prazo explicito
14. QUEBRA DE OBJECOES / FAQ      — 5 a 8 perguntas
15. CTA #4
16. QUEM E O EXPERT               — credencial curta. Vem tarde de proposito
17. ESCASSEZ / POR QUE AGORA      — razao real, nao inventada
18. CTA FINAL + PS                — recapitulacao em 4 linhas
19. RODAPE LEGAL                  — CNPJ, contato, termos, disclaimers do nicho
```

Blocos 3 a 5 encolhem drasticamente quando a pagina hospeda VSL (o video ja fez esse trabalho).
Blocos 3 a 5 crescem quando a pagina e de texto puro.

## O que vai acima da dobra

Quatro coisas, nada alem:

1. **Headline** — a promessa. Ate 12 palavras. Rode `headlines`.
2. **Subheadline** — como/por que a promessa e possivel. Uma frase, mecanismo ou prazo.
3. **Video ou imagem principal** — o objeto que segura o olhar.
4. **CTA #1** — visivel sem rolar, se a estrutura permitir.

O que **nao** vai acima da dobra: menu de navegacao (qualquer link que saia da pagina e uma
fuga), preco, logo gigante, carrossel, cronometro dominante, formulario longo.

Ancoragem: se o lead so ler a dobra e mais nada, ele precisa conseguir dizer **o que e, pra quem
e, e o que ganha**. Se nao consegue, a dobra falhou.

## Video ou texto

| Use VIDEO quando | Use TEXTO quando |
|---|---|
| A conviccao depende de historia e emocao | O lead ja e consciente da solucao e quer detalhe |
| Ticket medio ou alto | Low ticket com decisao rapida |
| O mecanismo precisa ser demonstrado visualmente | O publico e cetico e quer escanear/reler |
| Publico mais frio | Trafego de retargeting ou lista |
| Existe expert com presenca de camera | Nao existe expert disponivel pra gravar |

**Hibrido e o padrao mais seguro:** video na dobra + pagina de texto completa abaixo. Assim voce
atende quem assiste e quem rola direto. Se usar video, **sempre** ofereca o conteudo essencial em
texto abaixo — parte do trafego mobile assiste sem som ou nao assiste.

Se a pagina hospeda VSL longa, decida se o botao de compra aparece so depois de X minutos
(delay) ou desde o inicio. Delay aumenta ticket medio percebido; botao sempre visivel aumenta
conversao de quem ja estava decidido. Em low ticket, prefira botao sempre visivel.

## Densidade de CTA

> Regra: **um CTA a cada 2 a 3 blocos, e sempre logo depois de um bloco que gera desejo ou
> quebra objecao.**

Onde os CTAs vao, e por que:

| CTA | Posicao | Estado mental do lead |
|---|---|---|
| #1 | Dobra | Ja estava convencido pelo criativo/VSL |
| #2 | Depois dos entregaveis | Entendeu o que recebe |
| #3 | Depois do empilhamento + preco | Viu que o valor supera o preco |
| #4 | Depois do FAQ | Teve a ultima duvida resolvida |
| Final | Depois do PS | Rolou tudo e ainda esta lendo |

Regras:
- **Texto do botao sempre em primeira pessoa e com o beneficio**: "Quero meu acesso agora",
  nunca "Comprar" ou "Enviar".
- **Todos os botoes levam ao mesmo lugar.** Destino diferente por botao confunde e quebra
  atribuicao.
- **Cor unica de CTA.** Se outros elementos usam a mesma cor, o botao deixa de saltar.
- **Microcopy abaixo do botao**: garantia, forma de pagamento ou seguranca. Reduz hesitacao no
  instante do clique.
- Pagina curta de low ticket: 3 CTAs bastam. Pagina longa de ticket medio: 5 a 7.

## Copy dos blocos criticos

**Bullets de entregavel.** Formato: `[o que ele recebe] — [o que isso resolve pra ele]`.
Ruim: "Modulo 3: Alimentacao". Bom: "Modulo 3 — o cardapio de 7 dias que voce monta uma vez e
repete sem pensar".

**Empilhamento.** Cada item com ancora individual, depois a soma, depois o preco. A soma precisa
ser plausivel — ancora inflada demais destroi credibilidade em vez de construir valor.

**Garantia.** Nomeada, com prazo, com a frase do que exatamente acontece se ele pedir reembolso.
Ambiguidade em garantia gera objecao no lugar de remover.

**FAQ.** Nao e suporte. Cada pergunta e uma objecao disfarcada. Escreva as perguntas do jeito que
o lead pensa, e responda com beneficio, nao com politica.

**Escassez.** Se nao existe razao real, nao invente. Escassez falsa detectada custa mais que a
urgencia ganha. Alternativas reais: preco de lancamento, lote, bonus com prazo, turma com data.

## Checklist pre-publicacao

**Copy**
- [ ] Headline com ate 12 palavras e promessa clara
- [ ] Dobra responde: o que e, pra quem, o que ganha
- [ ] Bullets sao beneficio, nao feature
- [ ] Garantia nomeada, com prazo e condicao explicita
- [ ] Preco aparece so depois do empilhamento
- [ ] FAQ cobre as 5 objecoes mais fortes do avatar
- [ ] Sem promessa que `compliance-criativo` reprovaria
- [ ] Nenhuma escassez inventada

**Estrutura**
- [ ] CTA a cada 2-3 blocos, todos com o mesmo destino
- [ ] Botao com texto em primeira pessoa + microcopy abaixo
- [ ] Sem menu ou link que saia da pagina
- [ ] Ordem de blocos respeitada (prova antes de preco, garantia depois de preco)

**Mobile e performance**
- [ ] Lida inteira num celular real, com uma mao
- [ ] Nenhum paragrafo com mais de 4 linhas no mobile
- [ ] Texto 16px ou maior
- [ ] Botao com largura quase total e altura de toque confortavel
- [ ] Dobra pinta rapido sem depender de imagem pesada
- [ ] Nada pula depois de carregar (sem layout shift)
- [ ] PageSpeed mobile testado

**Operacional**
- [ ] Link do checkout testado no celular, do clique ao pagamento
- [ ] Rastreamento validado com um evento real, nao so no debug
- [ ] Rodape legal com CNPJ, contato e disclaimers do nicho
- [ ] Pagina de obrigado e entrega funcionando

## Armadilhas

- **Pagina bonita, pesada e lenta.** Toda decoracao que atrasa a dobra custa venda.
- **Menu no topo.** Todo link e uma saida.
- **Preco cedo demais.** Preco antes do valor vira objecao.
- **Prova depois do preco.** Inverte a ordem da conviccao.
- **CTA unico no fim.** Quem decidiu no meio nao tem onde clicar.
- **Copiar layout de desktop pro mobile.** Colunas viram empilhamento sem sentido.
- **Expert no topo.** Ninguem quer saber quem voce e antes de saber o que ganha.

## Saida

1. **Mapa de blocos** — tabela com bloco, objetivo e posicao do CTA
2. **Copy final bloco a bloco** — pronta pra montar, com marcacao `[BLOCO 4 — MECANISMO]`
3. **Versao da dobra** — 3 variacoes de headline + subheadline pra teste
4. **Decisao video vs texto** — declarada com justificativa
5. **Checklist preenchido**

## Proximo passo

- Video da pagina: `vsl-longa` ou `mini-vsl`.
- Pagina de aquecimento antes desta: `advertorial` ou `quiz-funnel`.
- Headlines da dobra: `headlines`.
- Depois do checkout: `order-bump`, `upsell-downsell`, `backend-ltv`.
- Antes de publicar: `compliance-criativo`.
