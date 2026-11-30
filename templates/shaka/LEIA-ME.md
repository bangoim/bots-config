# Template do Shaka

O Shaka mantém o Punk Records em sincronia e avisa quando algo sai dela. São quatro frentes: a config do Claude Code igual no Mac e na VPS, as skills e os templates deste repositório iguais ao servidor, as skills de terceiros em dia com a origem e a memória compartilhada igual em todos os bots.

## O que tem aqui

- `perfil/perfil.json`: nome, título, persona (`description`), provedor `claude`, modelo `claude-sonnet-5-5` com esforço `high` e acesso total.
- `perfil/rotinas.json`: duas rotinas de webhook, `sync-claude-config` e `publicar-skills`, e a rotina semanal `ronda-punk-records`. A URL de cada webhook fica fora do arquivo.
- `workspace/AGENTS.md`: a tabela de fonte e cópia de cada frente, a trava contra aviso repetido, os passos de cada frente e as regras de Git.

## Skills do Shaka

Da biblioteca local do servidor, fora deste repositório:

- `importar-perfil-e-memo-rias`

Do catálogo do OpenBot, instalada pelo usuário na linha Skills das configurações do Shaka:

- `working-with-teammate-agents`

## O que o Shaka precisa fora do perfil

- **Clone do `bangoim/claude-config`** em `/var/lib/openbot/OpenBot/Shared/claude-config`, com o `~/.claude` do servidor ligado a ele pelo `sync.sh`.
- **Chaves de deploy** em `~/.ssh/`, uma por repositório e com escrita só nele: `claude_config_deploy` para o `bangoim/claude-config` e `bots_config_deploy` para o `bangoim/bots-config`. O usuário cadastra cada chave em Settings > Deploy keys do repositório.
- **Identidade do git.** A identidade global do servidor é a do usuário, e nenhum clone guarda identidade própria.
- **Lista canônica de memórias** em `/var/lib/openbot/OpenBot/Shared/punk-records/memorias-compartilhadas.md`.
- **Arquivos de estado** em `estado/`, no workspace dele:
  - `publicado.json`: o id, na biblioteca local, de cada pasta de `skills/` já publicada.
  - `lista.aprovada.md`: cópia da lista canônica depois da última mudança aprovada.
  - `relatado.json`: começa com `{}`.
  - `fatos-pendentes.md`: começa vazio.
- **Webhooks.** O workflow `.github/workflows/openbot-webhook.yml` de cada repositório avisa o OpenBot a cada push na `main`. Ele lê dois segredos do repositório: `OPENBOT_WEBHOOK_URL`, com a URL da rotina, e `OPENBOT_WEBHOOK_SECRET`, com o segredo de assinatura que o usuário gera nas configurações da rotina.

## Como carregar no OpenBot

1. Peça ao Edison para criar o Shaka usando este template. Ele passa `provider`, `model` e `reasoningEffort` de `perfil/perfil.json` no `create_agent` e usa `initialMessage` só para pedir que o bot aguarde a configuração.
2. Grave `workspace/AGENTS.md` na raiz do workspace do Shaka.
3. O Edison cria as três rotinas de `perfil/rotinas.json`, pausadas, e os arquivos de estado.
4. O Edison instala `importar-perfil-e-memo-rias`. No app, antes da prova, instale `working-with-teammate-agents`.
5. Gere o segredo de cada rotina de webhook no app e grave os dois segredos em cada repositório do GitHub.
6. Envie a memória de identidade do usuário, com o texto da lista canônica, e confira a gravação num turno novo.
