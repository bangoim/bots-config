---
name: catalogo-de-skills
description: Tabela de skills de mattpocock/skills, pstack e addyosmani/agent-skills por tipo de bot. Use ao escolher skills para uma ficha ou quando o usuário perguntar que skill atribuir a um bot.
---

# Catálogo de skills

## Regras de escolha

- Instale no bot só as skills que os passos dele chamam, porque cada descrição ocupa contexto em todo turno.
- O `AGENTS.md` do bot é o único roteador dele e chama cada skill pelo nome no passo correspondente. `using-agent-skills`, `poteto-mode` e `ask-matt` ficam fora.
- Escolha uma skill por trabalho em cada bot. Duas skills com o mesmo nome não cabem na pasta `skills/` do repositório (como `tdd` do MP e `tdd` do PS).
- Importe só skills que funcionam sozinhas (folhas), sem depender do pacote inteiro.
- Leia a skill inteira no repositório de origem antes de recomendar.

Veja o que existe na biblioteca local com `list_local_skills` e confira skills de repositório com `read_agent` em um bot que as tenha. Skills que faltam entram no repositório de templates seguindo `docs/importar-skill.md`.

## Origens

- MP: https://github.com/mattpocock/skills
- PS: https://github.com/cursor/plugins (pasta `pstack`)
- AO: https://github.com/addyosmani/agent-skills

## Por tipo de bot

| Tipo de bot | Skills | Notas e dependências |
|---|---|---|
| Bot que entrevista antes de agir | MP `grilling` | Nenhuma |
| Bot que revisa ou produz texto | PS `unslop` | Nenhuma |
| Bot que escreve instruções para outros bots | MP `writing-for-agents` | Nenhuma |
| Revisão adversarial em contexto limpo | AO `doubt-driven-development` | Cortar `references/`, `agents/`, `/review` e skills ausentes; reescrever descrição sem colidir com `grilling` |
| Ideação de produto ou feature | AO `idea-refine` | Adapte para tirar referências a `interview-me` e `AskUserQuestion` |
| Desenho dedicado de workflows pessoais | MP `loop-me` (beta) | Puxa `grilling` e cria arquivos `workflows/*.md` e `NOTES.md`; evite acoplar em bots que só precisam de rotinas simples |
| Revisor de código | AO `code-review-and-quality`; alternativa: MP `code-review` (se o repo tem `CODING_STANDARDS.md` e tracker) | AO traz checklists de segurança e desempenho na pasta |
| Segurança | AO `security-and-hardening` | Descrição tem 600 caracteres (cortar para <= 500 na importação) |
| QA e testes | Escolha um TDD: MP `tdd` (curto), AO `test-driven-development` (completo) ou PS `tdd` (sob demanda) | MP cita `codebase-design`; AO tem descrição com 563 caracteres |
| Depurador | MP `diagnosing-bugs`; alternativa: AO `debugging-and-error-recovery` | MP traz script modelo; AO tem descrição com 599 caracteres |
| Desempenho | AO `performance-optimization`; para validar métricas: PS `benchmark-checklist` | PS usa ferramentas de sistema (`top`, `pidstat`) |
| Acessibilidade | AO `accessibility-engineering` | Cita `frontend-ui-engineering` e `accessibility-auditor` por caminho relativo |
| Líder e planejador | AO `spec-driven-development`; com tracker: MP `triage`, `to-spec`, `to-tickets` | AO chama `planning-and-task-breakdown` (descrição 578 chars); MP exige `setup-matt-pocock-skills` |
| Implementador | AO `incremental-implementation` + um TDD; alternativa: pacote `pstack` inteiro | AO cita `git-workflow-and-versioning` |
| Entrega, CI e release | AO `git-workflow-and-versioning`, `ci-cd-and-automation`, `shipping-and-launch`; MP `pr` | `git-workflow-and-versioning` tem descrição com 616 caracteres |
| Gerente de bots de código em cadeia | MP `software-factory` (beta) | Puxa `grilling` |
| Bot autônomo de rotina | PS `principle-make-operations-idempotent` | Nenhuma |
| Escritor e documentação | PS `technical-writing`; AO `documentation-and-adrs` | `technical-writing` cita `unslop` |
| Pesquisador | MP `research` | Usa agente em segundo plano |
| Tutor | MP `teach` | Usa pasta de trabalho com arquivos |
| Revisão do próprio ambiente | MP `retro`; PS `reflect` | `retro` chama `writing-for-agents`; `reflect` cita caminhos do Cursor |

## Moldes de persona

AO traz cinco definições de papel em `agents/`: `code-reviewer`, `security-auditor`, `test-engineer`, `web-performance-auditor` e `accessibility-auditor`. Use como referência de estrutura (papel, escopo, severidade, formato de saída e regras) ao desenhar bots desses perfis.
