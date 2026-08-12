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

## Como usar

Comece sempre pela `contexto-da-oferta`. É ela que faz as outras pararem de entregar genérico:

```
/skills-dr:contexto-da-oferta
```

Ela cria um `CLAUDE.md` no seu projeto com avatar, oferta, métricas e tom de voz.
Todas as outras skills leem daí.

Depois disso, você pode chamar as skills pelo nome:

```
/skills-dr:vsl-longa
/skills-dr:banco-de-angulos
```

Ou só descrever o que precisa — o Claude escolhe a skill certa sozinho.

## Atualizações

Skills novas e correções chegam automaticamente. Para forçar:

```
/plugin update skills-dr@lucas-dr
```

## Suporte

Dúvidas de instalação: veja o Módulo 0 da área de membros.
