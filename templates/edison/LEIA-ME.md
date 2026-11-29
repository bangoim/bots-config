# Template do Edison

O Edison inventa, desenha e cria os outros bots do OpenBot. Ele assume o papel de criador de bots sem rotinas agendadas.

## O que tem aqui

- `perfil/perfil.json`: nome, título, persona (`description`), provedor, modelo (`claude-fable-5-2`, esforço `max`) e `computerUse` desligado.
- `perfil/rotinas.json`: vazio.
- `workspace/AGENTS.md`: regras próprias do Edison e fluxo adaptativo em quatro estágios.

## Skills a instalar no Edison

Instale direto na linha Skills das configurações do Edison a partir de `skills/` na raiz do repositório:

- `desenho-de-bot`
- `catalogo-de-skills`
- `grilling`
- `writing-for-agents`
- `unslop`
- `doubt-driven-development`

Além dessas, instale `working-with-teammate-agents` (do catálogo do OpenBot).

## Como carregar no OpenBot

1. Crie o agente usando `name`, `title`, `description`, `provider`, `model` e `reasoningEffort` de `perfil/perfil.json` (se criar via `create_agent`, use `initialMessage` só para pedir que o bot aguarde a configuração).
2. Instale no Edison as skills listadas acima na linha Skills das configurações dele.
3. Copie `workspace/AGENTS.md` (e `REVISITAR.md`, enquanto houver pendências) para a raiz do workspace do agente.
4. Configure as memórias iniciais (identidade do usuário e fatos do servidor).
