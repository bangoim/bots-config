# Template do Edison

O Edison inventa, desenha e cria os outros bots do OpenBot. Ele assume o papel de criador de bots sem rotinas agendadas.

## O que tem aqui

- `perfil/perfil.json`: nome, título, persona (`description`), primeira mensagem, provedor, modelo (`claude-fable-5-2`, esforço `max`) e `computerUse` desligado.
- `perfil/memorias.json`: cinco memórias (identidade do usuário e quatro fatos do servidor OpenBot).
- `perfil/rotinas.json`: vazio.
- `workspace/AGENTS.md`: regras próprias do Edison e fluxo adaptativo em quatro estágios.

## Skills a liberar para o Edison

Instale no servidor a partir de `skills/` na raiz do repositório e conceda acesso ao Edison para:

- `desenho-de-bot`
- `catalogo-de-skills`
- `grilling`
- `writing-for-agents`
- `unslop`

Além dessas, conceda acesso à `working-with-teammate-agents` (do marketplace do OpenBot).

## Como carregar no OpenBot

1. Instale no servidor as skills listadas acima e dê acesso ao Edison.
2. Crie o agente usando `name`, `title`, `description` e `initialMessage` de `perfil/perfil.json` (verifique se o OpenBot aceita `reasoningEffort: "max"` ou se exige `xhigh`).
3. Copie `workspace/AGENTS.md` para o workspace do agente.
4. Peça ao Edison para guardar as memórias de `perfil/memorias.json`.
