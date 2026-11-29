# Template do Edison

O Edison inventa, desenha e cria os outros bots do OpenBot. Ele assume o papel de criador de bots sem rotinas agendadas.

## O que tem aqui

- `perfil/perfil.json`: nome, título, persona (`description`), provedor, modelo (`claude-fable-5-2`, esforço `max`) e `computerUse` desligado.
- `perfil/rotinas.json`: vazio.
- `workspace/AGENTS.md`: regras próprias do Edison e fluxo adaptativo em quatro estágios.

## Skills do Edison

Da pasta `skills/` deste repositório, pela biblioteca local do servidor:

- `desenho-de-bot`
- `catalogo-de-skills`
- `grilling`
- `writing-for-agents`
- `unslop`
- `doubt-driven-development`

Do catálogo do OpenBot, instalada pelo usuário na linha Skills das configurações do Edison:

- `working-with-teammate-agents`

## Como carregar no OpenBot

1. Crie o agente usando `name`, `title`, `description`, `provider`, `model` e `reasoningEffort` de `perfil/perfil.json` (se criar via `create_agent`, use `initialMessage` só para pedir que o bot aguarde a configuração).
2. Copie `workspace/AGENTS.md` (e `REVISITAR.md`, enquanto houver pendências) para a raiz do workspace do agente.
3. Instale as seis skills de `skills/`. Se a biblioteca local do servidor já as tem, um bot instala cada uma no Edison com `install_local_skill`. Num servidor novo, peça ao próprio Edison que baixe este repositório e registre cada pasta de `skills/` com `create_skill`, que grava a skill na biblioteca local e a instala nele.
4. Instale `working-with-teammate-agents` na linha Skills das configurações do Edison.
5. Configure as memórias iniciais (identidade do usuário e fatos do servidor).