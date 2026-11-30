# bots-config

Templates de bots do OpenBot e as skills instaladas no servidor.

Daqui não há acesso ao OpenBot. Tudo o que depende do ambiente vivo precisa de validação no primeiro teste real.

## Mapa do repositório

- `skills/`: apenas skills destinadas ao servidor OpenBot. Nenhum pacote entra inteiro.
- `skills/desenho-de-bot/SKILL.md`: fluxo de exploração, ficha, regras de todo bot novo, entrega e prova.
- `skills/catalogo-de-skills/SKILL.md`: tabela de skills por tipo de bot.
- `templates/edison/`: template do bot Edison (perfil, rotinas e `workspace/AGENTS.md`).
- `templates/clover/`: template do bot Clover (revisor adversarial em modelo Gemini).
- `templates/pythagoras/`: template do bot Pythagoras (cria e mantém as skills).
- `templates/shaka/`: template do bot Shaka (mantém em sincronia a config do Claude Code, as skills, os templates e a memória compartilhada).
- `.github/workflows/openbot-webhook.yml`: avisa o OpenBot a cada push na `main`, para o Shaka publicar as skills.
- `scripts/conferir-skill.py`: valida limites do OpenBot e trincos de invocação em `skills/`.
- `scripts/conferir-origem.py`: verifica se o upstream das skills de terceiros mudou desde o commit no `NOTICE.md`.
- `docs/importar-skill.md`: procedimento para importar, adaptar e atualizar skills de terceiros.
- `docs/estudo-skills.md`: pesquisa nos repositórios `mattpocock/skills`, `cursor/plugins` (`pstack`) e `addyosmani/agent-skills`.

## Modelo de skills no OpenBot

O repositório é a fonte das skills. O servidor as distribui pela biblioteca local do OpenBot, que guarda cada pasta `skills/<nome>/` como uma skill local de mesmo nome, em revisões numeradas e com conteúdo idêntico ao do repositório. Cada bot recebe uma cópia da revisão instalada em `.agents/skills/<nome>/` e `.claude/skills/<nome>/`, registrada em `.openbot/skills-lock.json` com o id `local-skill-<uuid>`. Um bot novo começa sem nenhuma skill deste repositório.

Uma mudança em `skills/` só chega aos bots pela publicação, que o Shaka faz no servidor quando um push chega à `main`:

1. Baixa o repositório no commit novo.
2. Compara cada pasta de `skills/` com a revisão atual da skill de mesmo nome na biblioteca local.
3. Publica uma revisão nova de cada skill que mudou e cria a skill local de cada pasta nova.
4. Reinstala a revisão nova em cada bot que tem a skill.

A biblioteca local não guarda o commit de origem de cada revisão. A comparação do passo 2 é a única ligação entre as duas cópias, então o conteúdo publicado nunca recebe adaptação no servidor.

Ao terminar uma mudança em `skills/`, diga ao usuário quais pastas mudaram. Depois do merge, o Shaka publica sem novo pedido.

Regras derivadas:

- `skills/` leva só skills que algum bot realmente usa. Tooling local deste repositório mora em `scripts/` e `docs/`.
- Toda skill mantém o nome curto original, sem prefixo. Duas skills com o mesmo nome não cabem em `skills/`.
- O nome da pasta é o nome da skill na biblioteca local. Renomear ou apagar uma pasta de `skills/` não mexe no servidor: a skill antiga continua instalada nos bots até o usuário pedir a remoção.
- Toda skill de terceiros fica em inglês e carrega o `LICENSE` da origem mais um `NOTICE.md` com repositório, commit de 40 caracteres, pasta de origem e lista de adaptações.
- Persona, `AGENTS.md` de bots e skills próprias são escritos em português brasileiro (pt-BR), nunca português de Portugal.
- A persona (`description`) tem limite de 2000 caracteres. O `AGENTS.md` do bot cresce o quanto precisar, seguindo `writing-for-agents`.
- Mostre ao usuário o texto de qualquer regra nova antes de fixá-la.

## Fluxo para criar ou editar um template de bot

1. **Entrevista.** Use a skill `grilling` em rodadas (cada pergunta com recomendação) sobre a ficha em `skills/desenho-de-bot/SKILL.md`. Feche com o sim explícito do usuário.
2. **Skills.** Escolha pelo `catalogo-de-skills` entre as que existem em `skills/`. Para trazer skill nova de terceiros, siga `docs/importar-skill.md`.
3. **Escrita.** Use `writing-for-agents` para escrever persona, `AGENTS.md` e rotinas, respeitando a seção "Onde cada coisa mora" de `desenho-de-bot`.
4. **Corte.** Use `unslop` (com o apêndice pt-BR de `skills/unslop/SKILL.md`) em regras, rotinas e skills. Na persona, aplique `unslop` só para cortar clichês de IA e gordura, preservando a voz escolhida.
5. **Conferência.** Rode os comandos abaixo (saída 0 no primeiro e até 2000 no segundo).
6. **Aprovação.** Mostre os textos prontos ao usuário e espere o sim dele.

```bash
python3 -I scripts/conferir-skill.py skills/*/
python3 -I -c "import json,sys;print(len(json.load(open(sys.argv[1],encoding='utf-8'))['description']))" templates/<bot>/perfil/perfil.json
```

## Atualizar skills de terceiros

O Shaka roda o comando abaixo toda semana no servidor e avisa o usuário de cada origem que mudou. A atualização segue a seção "Atualização" de `docs/importar-skill.md` e acontece só com o sim do usuário para cada skill.

```bash
python3 -I scripts/conferir-origem.py skills
```