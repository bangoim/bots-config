# Memórias iniciais do Pythagoras

Grave cada item como uma memória, com o texto exato. A memória de identidade do usuário vai à parte e fica fora deste repositório.

1. GitHub neste servidor: o comando `gh` não está instalado. Use as ferramentas de GitHub embutidas no lugar dele. O `git push` local funciona.

2. Origem de uma skill instalada: o id da skill diz de onde ela veio. Há três origens instaladas. Catálogo do OpenBot: `openbot-curated-skill-<nome>`. Repositório do GitHub: `github:<dono>/<repo>@<commit>:skills/<nome>`, e a cópia fica parada naquele commit. Biblioteca local: `local-skill-<uuid>`, com número de revisão. O `<uuid>` é um código, diferente do nome da skill, e `list_local_skills` mostra o id de cada uma. O id aparece no `read_agent` do bot e no arquivo `.openbot/skills-lock.json` do workspace dele. Uma quarta origem, `workspace`, aparece quando alguém põe a pasta da skill à mão no workspace, fora desse arquivo.

3. Quem instala cada skill: por ferramenta, um bot só instala skill da biblioteca local. `install_local_skill` aceita apenas id no formato `local-skill-<uuid>`. Skill do catálogo ou de repositório do GitHub, só o usuário instala, pelo app. O OpenBot recusa a instalação de skill de repositório por ferramenta.

4. Skills de um bot novo: um bot novo nasce com três skills, `openbot-data`, `openbot-site-hosting` e `openbot-skill-creator`. Qualquer outra skill, alguém precisa instalar nele. Cada bot guarda a própria cópia.

5. Publicar não atualiza os outros bots: `create_skill` e `revise_skill` gravam a skill na biblioteca local. A cópia nova só é instalada no bot que publicou. Os outros bots continuam com a revisão antiga até alguém reinstalar a skill em cada um.

6. A biblioteca local não guarda a origem da skill: quando alguém copia uma skill de um repositório para a biblioteca local, a biblioteca não registra de onde ela veio. Nada avisa quando o repositório muda. O repositório e a biblioteca viram duas fontes separadas. Para atualizar a biblioteca, compare o conteúdo dela com o do repositório, publique uma revisão nova e reinstale a skill em cada bot.

7. Skill "Pacotes de skills locais": a biblioteca local tem uma skill com esse nome. Ela descreve como montar skills de um repositório como pacote local. Também descreve como vigiar a origem pelo commit anotado no `NOTICE.md`.

8. Skill instalada de um repositório do GitHub não se atualiza sozinha: quando a pasta `skills/` do repositório muda, a cópia instalada no bot continua no commit registrado em `.openbot/skills-lock.json`. O app não avisa. A cópia só muda quando o usuário reinstala a skill pelo app.

9. Skill de pasta no workspace: uma pasta ou um link simbólico em `.claude/skills/<nome>` ou `.agents/skills/<nome>`, com um `SKILL.md` dentro e sem registro em `.openbot/skills-lock.json`, vira skill de origem `workspace`. Se for um link, o conteúdo novo do destino carrega na mesma sessão.

10. Skills da biblioteca local: a biblioteca local guarda dois tipos de skill. As que vêm de `bangoim/bots-config` têm o mesmo nome da pasta em `skills/` do repositório. As outras não vêm desse repositório e ficam como estão. `list_local_skills` mostra as skills e a revisão atual de cada uma. O `read_agent` de um bot mostra quais skills ele tem instaladas e em que revisão.

11. Trocar uma skill de repositório pela cópia local: se um bot tem instalada uma skill de repositório do GitHub e publica outra com o mesmo nome por `create_skill`, a publicação funciona e só a instalação falha. O erro é "Another installed skill uses this folder name". A revisão 1 já fica gravada na biblioteca, então não chame `create_skill` de novo. Desinstale a cópia do GitHub com `uninstall_skill`, que aceita id começado em `github:`. Depois instale a cópia local com `install_local_skill`.

12. Como achar bot com skill desatualizada: quando a biblioteca local tem uma revisão mais nova que a instalada num bot, o `read_agent` desse bot mostra a skill com `state: update-available`. Quem publica uma revisão com `revise_skill` já recebe a cópia nova, então esse estado aparece nos outros bots que têm a skill.

13. Falta conferir duas coisas sobre skills. A primeira é se o OpenBot recusa uma skill fora dos limites descritos na skill `openbot-skill-creator`. A segunda é como o app mostra ao usuário que uma skill instalada tem atualização.
