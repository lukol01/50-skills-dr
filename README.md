# 50 Skills de DR

Skills de Direct Response para Claude Code. Pesquisa de mercado, oferta, copy, criativo,
tráfego pago e diagnóstico de operação — com método dentro, não prompt genérico.

## Instalação

Dentro do Claude Code, rode os dois comandos:

```
/plugin marketplace add lukol01/50-skills-dr
/plugin install skills-dr@lucas-dr
```

Se aparecer `Run /reload-plugins to activate`, rode `/reload-plugins`.

Pronto. As skills ficam disponíveis em qualquer projeto seu.

## Comece por aqui

Rode primeiro a `contexto-da-oferta`. É ela que faz as outras 50 pararem de entregar genérico:

```
/skills-dr:contexto-da-oferta
```

Ela cria um `CLAUDE.md` no seu projeto com avatar, oferta, métricas e tom de voz. Todas as
outras skills leem daí.

Não sabe qual usar? Rode a orquestradora — ela diagnostica a operação e devolve o plano:

```
/skills-dr:diagnostico-dr
```

## As 51 skills

Você pode chamar qualquer uma pelo nome (`/skills-dr:vsl-longa`) ou só descrever o que precisa
— o Claude escolhe sozinho.

### Comece por aqui
`contexto-da-oferta` · `diagnostico-dr`

### Pesquisa e inteligência de mercado
`pesquisa-avatar` · `espionagem-biblioteca` · `engenharia-reversa-vsl` · `modelagem-mcai` ·
`linguagem-de-mercado` · `nivel-consciencia` · `banco-de-angulos` · `mapa-concorrentes`

### Oferta e monetização
`big-idea` · `mecanismo-unico` · `arquitetura-oferta` · `precificacao-lowticket` ·
`order-bump` · `upsell-downsell` · `garantia-e-risco` · `nome-de-produto` · `backend-ltv`

### Copy
`vsl-longa` · `mini-vsl` · `quiz-funnel` · `advertorial` · `pagina-de-vendas` · `headlines` ·
`leads-de-copy` · `prova-e-credibilidade` · `quebra-de-objecao` · `fechamento-e-cta` ·
`copy-de-checkout` · `revisao-de-copy`

### Criativo e anúncio
`hooks` · `copy-de-anuncio` · `roteiro-ugc` · `criativo-estatico` · `iterar-vencedor` ·
`angulo-por-temperatura` · `compliance-criativo` · `briefing-editor` · `edicao-de-video`

### Tráfego e escala
`estrutura-campanha` · `diagnostico-de-conta` · `cpa-alvo` · `matar-ou-escalar` ·
`plano-de-teste` · `escala-horizontal` · `utm-e-rastreio`

### Diagnóstico e operação
`autopsia-de-oferta` · `funil-por-etapa` · `relatorio-diario` · `recuperacao-de-venda`

## Atualizações

Skills novas e correções chegam automaticamente. Para forçar:

```
/plugin update skills-dr@lucas-dr
```

## Observações

A skill `estrutura-campanha` inclui um script Python que sobe campanha via Graph API do Meta.
Ele lê suas credenciais de variável de ambiente (`META_ACCESS_TOKEN`, `META_AD_ACCOUNT_ID`) e
tem um bloco de configuração no topo para você preencher. Nenhuma credencial vem embutida.

A skill `edicao-de-video` depende de `ffmpeg` e de um modelo de transcrição local instalados na
sua máquina.

As skills que tocam saúde, estética, renda e publicidade trazem avisos de conformidade. Elas
não substituem orientação jurídica — publicidade enganosa continua sendo ilegal mesmo quando a
plataforma aprova o anúncio.

## Suporte

Dúvidas de instalação: veja o Módulo 0 da área de membros.
