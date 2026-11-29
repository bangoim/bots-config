# Template do Pythagoras

O Pythagoras cria e mantém as skills do OpenBot. Ele pesquisa três repositórios de referência e entrega cada skill por PR neste repositório. Depois do merge, o Shaka publica a skill na biblioteca local, e o Pythagoras instala a skill nova nos bots que o usuário escolher. Atende sob demanda, sem rotinas agendadas.

## O que tem aqui

- `perfil/perfil.json`: nome, título, persona (`description`), provedor `claude`, modelo `claude-opus-5-5` com esforço `high`, acesso total e `computerUse` desligado.
- `perfil/rotinas.json`: vazio.
- `workspace/AGENTS.md`: fontes de pesquisa, distribuição das skills, os seis passos para criar uma skill, a skill de terceiros que pede adaptação nova e regras de Git.

## Skills do Pythagoras

Da pasta `skills/` deste repositório, pela biblioteca local do servidor:

- `grilling`
- `catalogo-de-skills`
- `writing-for-agents`
- `unslop`

Do catálogo do OpenBot, instalada pelo usuário na linha Skills das configurações do Pythagoras:

- `working-with-teammate-agents`

## Como carregar no OpenBot

1. Peça ao Edison para criar o Pythagoras usando este template. Ele passa `provider`, `model` e `reasoningEffort` de `perfil/perfil.json` no `create_agent` e usa `initialMessage` só para pedir que o bot aguarde a configuração.
2. Como `create_agent` herda a seção da barra lateral do Edison, o Pythagoras já nasce na seção correta.
3. Grave `workspace/AGENTS.md` na raiz do workspace do Pythagoras.
4. O Edison instala as quatro skills de `skills/` com `install_local_skill`.
5. No app, antes da Prova, instale `working-with-teammate-agents`.
6. Envie a memória de identidade do usuário e os fatos do servidor sobre skills de que o bot precisar. Confira a gravação com `search_memories` num turno novo.
