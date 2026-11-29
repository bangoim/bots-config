# Template do Clover

O Clover faz revisão adversarial em contexto limpo para segunda opinião em outro modelo. Ele atende sob demanda o usuário no chat e os bots da sua seção, sem rotinas agendadas.

## O que tem aqui

- `perfil/perfil.json`: nome, título, persona (`description`), provedor `antigravity`, modelo `gemini-4-neon` com esforço `high`, permissão Ask first e `computerUse` desligado.
- `perfil/rotinas.json`: vazio.
- `workspace/AGENTS.md`: regras de validação de origem por seção, isolamento de contrato, exame adversarial e formato dos achados.

## Skills a instalar no Clover

Nenhuma skill da pasta `skills/` deste repositório. Instale apenas `working-with-teammate-agents` (do catálogo do OpenBot) na linha Skills das configurações do Clover.

## Como carregar no OpenBot

1. Peça ao Edison para criar o Clover usando este template. Ele consulta `list_models` para preencher `provider`, `model` (Gemini 4 Neon) e `reasoningEffort` (`high`) no `create_agent`, e usa `initialMessage` só para pedir que o bot aguarde a configuração.
2. Como `create_agent` herda a seção da barra lateral do Edison, o Clover já nasce na seção correta.
3. Grave `workspace/AGENTS.md` na raiz do workspace do Clover.
4. No app, antes da Prova: instale `working-with-teammate-agents`, escolha Ask first em Permissions > Access, confirme `computerUse` desligado, tire o Clover dos servidores MCP que você adicionou em Marketplace > Apps e desligue ferramentas de escrita e execução. O servidor `github` é embutido no OpenBot e não sai de um bot só.
5. Envie apenas a memória de identidade do usuário (sem lista de nomes de bots).
