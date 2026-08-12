---
name: escala-horizontal
description: Escala a operacao por largura — duplicacao de vencedores, novos publicos e novas contas — sem quebrar o que ja funciona. Use quando o usuario disser "quero escalar", "como aumento a verba", "duplicar campanha", "abrir conta nova", "meu CPA sobe quando aumento o orcamento", ou quando um criativo vencedor precisar de mais volume.
---

# Escala Horizontal

Escalar nao e "aumentar o orcamento". Aumentar orcamento e uma das duas alavancas, e a mais
arriscada.

Em low ticket, a alavanca principal costuma ser a **largura**: mais campanhas, mais combinacoes,
mais contas — cada uma com verba modesta e estavel, todas somando.

## As duas alavancas

| | Vertical (verba) | Horizontal (largura) |
|---|---|---|
| O que faz | Sobe orcamento do que existe | Cria novos objetos com o que funciona |
| Risco | Alto: reinicia aprendizado, quebra CPA | Baixo: original permanece intacta |
| Velocidade | Rapida quando funciona | Gradual |
| Teto | Baixo — o publico do conjunto satura | Alto — cada objeto tem seu proprio leilao |
| Uso em low ticket | Complementar | **Principal** |

Por que a largura domina em low ticket: o CPA-alvo e baixo, entao a margem de erro por conjunto e
minima. Um salto de verba que estraga o CPA em 30% ja tira a operacao do lucro. Varios objetos
pequenos e estaveis somam o mesmo volume sem colocar a operacao inteira em risco em uma decisao.

## Regra de ouro para subir verba

Vale quando voce escolher a alavanca vertical:

> Suba verba **apenas depois de 2-3 dias completos de lucro consistente**, e **no maximo +20% por
> vez**.

**Por que nao 1 dia:** um dia bom mente por tres motivos — pagamento pendente que ainda pode nao
confirmar (pix gerado, boleto, cartao em analise), venda atribuida com atraso inflando ou
esvaziando o dia, e oscilacao normal de leilao. Voce so sabe que foi lucro depois do dia fechar e
os pagamentos assentarem.

**Por que no maximo +20%:** aumento maior costuma jogar o conjunto de volta na fase de aprendizado.
O CPA sobe, voce se assusta, reduz, e o conjunto entra num ciclo de instabilidade do qual as vezes
nao volta. Aumentos de 20% com 2-3 dias de intervalo levam o mesmo lugar sem esse risco.

Depois de cada aumento: **espere maturar** antes do proximo. Nao mexa duas vezes seguidas.

Se a verba subiu e o CPA piorou, volte ao valor anterior imediatamente — nao espere "estabilizar".

## A regra da combinacao unica

> **Dentro da MESMA conta, nunca repita a combinacao publico + anuncio.**

Se a mesma criacao roda pro mesmo publico em dois conjuntos da mesma conta, os dois competem no
mesmo leilao pelas mesmas pessoas. O resultado e previsivel: frequencia sobe, saturacao chega
mais cedo, e o custo sobe nos dois. Voce paga mais caro pra alcancar a mesma gente.

**Como duplicar corretamente: mude UMA dimensao.**

| O que voce quer | O que muda | O que mantem |
|---|---|---|
| Mais volume do criativo vencedor | Publico (outro interesse, outro lookalike, outra faixa etaria) | O anuncio |
| Explorar o publico que funciona | Anuncio (outro angulo, outro formato) | O publico |
| Testar geografia | Regiao / pais | Publico e anuncio |
| Testar estrutura | CBO x ABO, numero de conjuntos | Publico e anuncio |

**Entre contas diferentes, pode repetir a combinacao.** Contas separadas participam do leilao de
forma independente — a mesma combinacao publico + anuncio em duas contas nao se canibaliza como
dentro da mesma conta. Por isso conta nova e uma alavanca real de escala, e nao so redundancia
operacional.

Ao abrir conta nova, considere: aquecimento (a conta nova nao tem historico de pixel), o custo de
comecar do zero no aprendizado, e a complexidade de operar duas contas na leitura diaria — o
relatorio precisa ser por conta, com numeracao propria (`relatorio-diario`).

## Ecossistema — por que nao matar tudo que nao vende direto

Varias campanhas rodando juntas, com criativos diferentes, funcionam como **pontos de contato**.
O lead raramente compra no primeiro anuncio que ve. Ele ve um criativo de dor, depois um de prova,
depois um de oferta, e compra no terceiro.

Consequencia pratica: **um anuncio que so gera etapa intermediaria barata** (clique barato, visita
de pagina barata, inicio de checkout barato) **pode estar sustentando a venda que outro anuncio
recebe o credito**.

Antes de matar um anuncio com zero venda direta, pergunte:

- Ele gera etapa intermediaria a custo muito abaixo do alvo de etapa? (ver `cpa-alvo`)
- O CPA geral da conta piorou nos dias em que ele ficou parado?
- Ele e o unico criativo de um angulo ou formato distinto no ar?

Se sim pra alguma, ele nao e dreno puro — ele e sustentacao. Reduza verba antes de matar, e
observe o CPA **da conta**, nao o dele.

A contrapartida: isso nao e desculpa pra manter dreno. Anuncio que gasta 3x o CPA-alvo, nao vende
e **nao gera etapa intermediaria barata** e dreno, e sai. A regra do ecossistema so vale pra quem
entrega alguma coisa barata no meio do funil.

## Nomenclatura padronizada

Nome de campanha precisa dizer o estado atual, porque e o que voce le no relatorio diario.

Padrao sugerido:

```
[OFERTA] | [FASE] | [ANGULO/PUBLICO] | [SEQ]

Exemplos:
OFERTA-A | TESTE   | DOR-COSTAS      | 03
OFERTA-A | ESCALA  | LAL-COMPRADORES | 01
OFERTA-A | ESCALA  | ABERTO          | 02
```

Regras:
- **Fase** so pode ser TESTE ou ESCALA. Campanha muda de fase quando prova que vende.
- **Sequencial** garante nome unico e ordena a leitura.
- Sem data no nome — data vira ruido em campanha que roda meses.

**Aviso importante:** renomear campanha depois de publicada **nao muda a UTM ja gravada** nas
vendas antigas. A UTM congela o nome da primeira publicacao. Por isso o cruzamento e sempre por
ID, e por isso renomear e cosmetico, nunca corretivo. Nunca recrie campanha lucrativa so pra
arrumar o nome. Ver `utm-e-rastreio` e `matar-ou-escalar`.

## Sequencia de escala

1. **Confirmar o vencedor** — ROAS >= 1,5 estavel nos ultimos 3 dias E no periodo maximo
   (`matar-ou-escalar`).
2. **Aparar** — desativar os drenos dentro da campanha vencedora. Sempre antes de escalar, pra
   nao escalar desperdicio junto.
3. **Duplicar horizontalmente** — campanha nova, mudando UMA dimensao. Original **intacta e
   rodando**.
4. **Subir verba na original** — +20%, so se ela tem 2-3 dias completos de lucro.
5. **Esperar 2-3 dias.** Ler.
6. **Repetir** enquanto o CPA agregado da conta se mantiver dentro do alvo.
7. **Quando a conta saturar** (CPA sobe em todo objeto, frequencia alta em todos os publicos) →
   conta nova, ou oferta/angulo novo. Ver `plano-de-teste`.

## Sinais de que voce escalou rapido demais

- CPA subiu em objetos que nao foram alterados
- Frequencia crescendo em todos os conjuntos ao mesmo tempo
- CPM subindo sem mudanca de criativo
- Vendas totais estagnadas apesar do gasto crescer

Reacao: **volte um passo.** Reduza a ultima verba adicionada ao valor anterior, pause a duplicacao
mais recente (a mais nova, nunca a original), e espere 2-3 dias. Nao empilhe correcao em cima de
correcao.

## Armadilhas

- **Subir verba com 1 dia bom.** Ver acima.
- **Salto de verba grande.** Reinicia aprendizado.
- **Duplicar identico na mesma conta.** Canibaliza o leilao.
- **Pausar a original pra "migrar" pra copia.** Ver `matar-ou-escalar` — regra maxima.
- **Escalar sem aparar antes.** Multiplica o dreno junto.
- **Matar todo anuncio sem venda direta.** Pode derrubar a sustentacao do ecossistema.
- **Mexer em dois objetos no mesmo dia.** Voce perde a leitura de causa.

## Saida

**Vencedores confirmados** — objeto, ROAS 3d, ROAS maximo, dias de lucro consistente.

**Plano de duplicacao** — tabela: nova campanha | dimensao alterada | o que mantem | verba inicial.

**Ajustes de verba** — objeto, valor atual, valor novo (+20% max), data da proxima reavaliacao.

**Intocaveis** — o que continua rodando sem alteracao.

**Nomes propostos** no padrao, com sequencial.

## Proximo passo

Para subir as duplicatas: `estrutura-campanha`. Para o rastreio nao quebrar: `utm-e-rastreio`.
Para acompanhar o efeito: `relatorio-diario` e `diagnostico-de-conta`. Quando a conta saturar e a
largura nao resolver mais, o gargalo virou oferta: `arquitetura-oferta` e `plano-de-teste`.
