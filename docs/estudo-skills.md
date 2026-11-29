# Estudo dos três repositórios de skills

Feito em 29/11/2026, para escolher as skills do Edison, o bot que cria os outros bots do OpenBot. Este arquivo guarda os motivos. A tabela operacional de skills por tipo de bot é a skill `catalogo-de-skills`, em `skills/`.

## O que foi lido

| Repositório | Versão | Commit | Skills |
|---|---|---|---|
| mattpocock/skills | plugin 1.3.2 | bbadaa631c37af594e5a05c9cefacd9956136b18 | 39 |
| cursor/plugins, pasta `pstack` | 0.15.49 | 4d5593ed7f5d978ab643800443aad3d8c131d289 | 59 |
| addyosmani/agent-skills | 0.6.18 | e997ac5b9a74eab332d5e9793bb38a38c8cfdd74 | 26 |

Quatro subagentes catalogaram as 124 skills a partir das cópias instaladas no Claude Code. A sessão principal leu inteiras, no HEAD, as finalistas e as que só existem no HEAD.

Os plugins instalados estavam atrás do HEAD em dois casos: Matt Pocock na 1.3.1 e pstack na 0.15.48. A `software-factory` do Matt Pocock só existe no HEAD. Por isso toda skill adaptada foi copiada do HEAD.

## Veredito por pack

### Matt Pocock

O problema que o pack declara é desalinhamento, e a cura é a entrevista (`README.md:119-121`).

- O motor é a `grilling`, de 30 linhas, que o modelo já aciona. A `grill-me` é um atalho de 7 linhas que só o usuário aciona.
- O pack tem duas camadas. Das 27 skills do plugin, 11 são acionadas pelo modelo e 16 só pelo usuário. As do usuário encadeiam as do modelo.
- A doutrina do autor é liberar para o modelo só o que o agente precisa alcançar sozinho, porque cada descrição custa contexto em todo turno (`skills/productivity/writing-for-agents/SKILL-MECHANICS.md`).
- A `writing-for-agents` é a skill mais útil do estudo para quem escreve persona e AGENTS.md.
- As skills beta em `skills/in-progress/` ficam fora do plugin. Duas tratam de gatilhos: `loop-me` e `software-factory`.

### pstack

A régua do pack é provar no artefato real. A ideia de que ele é só "pós-código" não se sustenta.

- Há skills de antes do código: `architect`, `arena`, `sharpen`, `reframe`.
- O autor recusa planejamento, e o pré-código continua lá: "i don't believe in planning. the best spec is code" (`README.md:271`) e "pstack has no planning skill, on purpose" (`docs/guide/04-design.md:97`).
- É um monolito. Das 59 skills, 58 têm `disable-model-invocation: true`, e quem as chama é a skill-roteador `poteto-mode`, que escolhe um de 22 playbooks.
- O multi-modelo funciona no Cursor. No Claude Code o assento do Gemini cai no modelo da sessão (`docs/harness/claude-code.md:36`).
- Poucas skills rodam sozinhas: `unslop`, `sharpen`, `reframe`, `in-your-own-words`, `bro` e os princípios.

### Addy Osmani

As seis fases (Define, Plan, Build, Verify, Review, Ship) e o foco em time se confirmam. A previsibilidade, não.

- Os portões são instruções em prosa dentro de cada skill.
- O próprio pack mede que o acionamento é estocástico. A skill de TDD disparou 6 de 6 numa versão do Claude Code e 1 de 6 na seguinte (`evals/README.md:122`).
- As 26 skills já são acionadas pelo modelo. Seis têm descrição acima dos 500 caracteres que o OpenBot aceita: `constraint-driven-development` (880), `git-workflow-and-versioning` (616), `security-and-hardening` (600), `debugging-and-error-recovery` (599), `spec-driven-development` (578) e `test-driven-development` (563).
- São cinco personas em `agents/`, com o papel, o escopo, a severidade e o formato de saída de cada uma. Elas servem de molde de persona.
- A regra de composição do pack é "Personas do not call other personas" (`docs/agents.md:23`).

### Síntese

O Addy dá a ordem das fases e o molde de persona. O Matt Pocock dá as perguntas e a doutrina de escrita. O pstack dá o corte final do texto.

## Regras de convivência

1. **Um roteador só.** O Addy avisa: "What does not work is running two of them as your active router at the same time" (`docs/comparison.md:119`). Ficam fora `using-agent-skills`, `poteto-mode` e `ask-matt`. O roteador de um bot é o AGENTS.md dele, que nomeia a skill de cada passo.
2. **Uma skill por trabalho.** Onde dois packs fazem o mesmo, um vence.
3. **Só folhas.** Entra a skill que roda sem o resto do pacote. A `arena` puxa três princípios, o `poteto-mode` e um arquivo de modelos. A `interrogate` puxa a `arena`.
4. **A descrição é o gatilho.** Tirar a flag não basta, como mostra a seção sobre liberar skills.
5. **Uma doutrina de escrita.** A `writing-for-agents` manda em texto para agente, e a `unslop` é o último passe.

## Skills no servidor

O modelo de distribuição no OpenBot está documentado em `AGENTS.md` na raiz do repositório. Consequências práticas para a curadoria das skills:

- **Descrição única.** A descrição vale para todos os bots com acesso; o `AGENTS.md` de cada bot diz em que passo chamá-la.
- **Acesso mínimo.** Cada bot recebe acesso só às skills que seus passos chamam.
- **Um nome por skill.** Duas skills com o mesmo nome não cabem no servidor (`tdd` e `teach` colidem entre packs).

## O que entrou em `skills/`

Três skills de terceiros entraram em `skills/` para o Edison, junto com as duas próprias (`desenho-de-bot` e `catalogo-de-skills`):

| Estágio | Skill | Origem | Motivo |
|---|---|---|---|
| Ficha | `grilling` | Matt Pocock | Entrevista em rodadas, cada pergunta com resposta recomendada. Cópia fiel do upstream. |
| Textos | `writing-for-agents` | Matt Pocock | Ponteiros, hierarquia de informação, critério de conclusão, palavras-âncora e poda de duplicações. |
| Textos | `unslop` | pstack | Regras numeradas contra texto com cara de IA, com apêndice pt-BR. Aplicada com rigor em regras e rotinas, e só contra clichês/gordura em personas para preservar a voz. |

## O que ficou de fora (e por quê)

- **`idea-refine` (Addy).** Voltada a ideação de produto/MVP (188 linhas, 3 fases rígidas, `docs/ideas/*.md`), duplicando perguntas da ficha do Edison. Os 3 recortes úteis (simplificação, inversão, recorte) entraram direto na seção "Exploração" de `desenho-de-bot`. Fica no catálogo para futuros bots de produto.
- **`sharpen` (pstack).** Meta-prompt voltado a aprofundar tarefas técnicas com prototipagem de experimentos; brigava com o objetivo de resumir o trabalho de um bot em uma frase.
- **`loop-me` (Matt Pocock, beta).** Reinvoca `grilling` e cria arquivos `workflows/*.md` e `NOTES.md`. Os três conceitos úteis (gatilho, *push right* de checkpoint e brief) entraram em poucas linhas no bloco condicional de rotina da `desenho-de-bot`.
- **`doubt-driven-development` (Addy).** Exige subagente com contexto limpo, ainda não validado no OpenBot. Ficou registrada em `REVISITAR.md` para importar sob demanda só se o teste passar.
- **`interview-me` (Addy).** Faz o papel da `grilling` com estratégia oposta (uma pergunta por vez contra rodada inteira) e disputa o gatilho "grill me".
- **`grill-me` (Matt Pocock).** Atalho manual para `grilling`.
- **`arena` e `interrogate` (pstack).** Dependem do pacote `pstack` inteiro.
- **`context-engineering` (Addy).** Higiene de sessão de código que incentiva repetir stack e comandos no arquivo de regras.
- **`technical-writing` (pstack).** Escrita para humanos; disputaria gatilho com `writing-for-agents`.
- **`in-your-own-words`, `prove-it-works`, `exhaust-the-design-space` (pstack).** Muito curtas; conceitos incorporados na `desenho-de-bot`.
- **`spec-driven-development` (Addy), `to-spec` e `wayfinder` (Matt Pocock).** Voltadas a especificação de código ou dependentes de tracker.
- **`software-factory` (Matt Pocock, beta).** Fica no catálogo para um futuro bot gerente de código.
- **`reframe` (pstack).** Fica de reserva para domínios novos para o usuário.

## Skills por tipo de bot: os motivos

| Tipo de bot | Escolha | Motivo |
|---|---|---|
| Revisor de código | Addy `code-review-and-quality` | Cinco eixos e severidades num arquivo, com os checklists dentro da pasta. A `code-review` do Matt Pocock pede `CODING_STANDARDS.md` e tracker. |
| Segurança | Addy `security-and-hardening` | Modelo de ameaça antes dos controles, três níveis de limite e uma seção de IA e LLM. |
| QA e testes | um TDD só | Há três filosofias: a do Addy aplica TDD a toda mudança, a do Matt Pocock testa só em pontos combinados e deixa a refatoração fora do ciclo, e a do pstack só entra quando o teste é pedido ou barato. |
| Depurador | Matt Pocock `diagnosing-bugs` | Começa por um sinal de passa ou falha que fica vermelho no bug, antes de qualquer hipótese, e roda sozinha. |
| Desempenho | Addy `performance-optimization` | Medir antes de otimizar. A `benchmark-checklist` do pstack serve a quem relata número. |
| Acessibilidade | Addy `accessibility-engineering` | Auditoria WCAG 2.2 AA com axe-core e pa11y. |
| Líder e planejador | Addy `spec-driven-development` | As skills de triagem e de tickets do Matt Pocock dependem do tracker que o setup dele configura. |
| Implementador | Addy `incremental-implementation` com um TDD | A alternativa é o pacote `pstack` inteiro, com o `poteto-mode` de roteador. |
| Gerente de bots de código | Matt Pocock `software-factory` | Vocabulário de tarefa, gatilho e execução, cinco perguntas por tarefa e a regra de ligar um gatilho por vez. |
| Bot de rotina | pstack `principle-make-operations-idempotent` | Cada execução converge para o mesmo estado, mesmo depois de uma falha no meio. |
| Pesquisador | Matt Pocock `research` | Fontes primárias, com um agente em segundo plano. |

## Como liberar uma skill para o modelo

São três trincos:

1. **`disable-model-invocation: true` no `SKILL.md`.** É o trinco do Claude Code.
2. **`policy.allow_implicit_invocation: false` no `agents/openai.yaml`.** É o trinco do Codex, e só o Matt Pocock usa esse arquivo.
3. **A descrição.** Skill de uso manual tem descrição escrita para humano, como "Use for /sharpen".

Evidência de que a descrição decide:

- No Addy, uma oração a mais na descrição levou a skill de revisão de 7 para 21 disparos em 27 tentativas (`evals/README.md:116`). A oração dizia que a skill vale mesmo quando o pedido parece fácil de fazer sem ela.
- No export do Vegapunk, o pacote `pstack` do OpenBot já vinha sem a flag, e 17 das 58 descrições ainda diziam "Use for $pstack-...". Por isso o usuário precisava digitar o cifrão.
- Também no Vegapunk, a `grill-me` ficou meio aberta: sem a flag do Claude Code e com o trinco do Codex.

O reforço é o `AGENTS.md` do bot chamar a skill pelo nome em cada passo. O procedimento de importação está em `docs/importar-skill.md`, e `scripts/conferir-skill.py` valida os dois primeiros trincos e os limites do OpenBot.

## Conflitos de doutrina entre os packs

- **Palavra-âncora contra metáfora.** A `writing-for-agents` manda ancorar o comportamento numa palavra forte, muitas vezes uma metáfora. A `unslop` corta metáforas (regras 26 e 32). No Edison, a palavra escolhida na Escrita fica, e a `unslop` corta o resto.
- **Arquivo de regras cheio contra arquivo enxuto.** O Addy põe stack e comandos no arquivo de regras. O Matt Pocock trata isso como cópia do que o ambiente já diz.
- **Uma pergunta por vez contra a rodada inteira.** A `interview-me` proíbe três perguntas na mesma mensagem. A `grilling` pergunta toda a fronteira de uma vez.
- **Explicar contra só mandar.** As skills do Addy trazem tabelas de racionalizações e sinais de alerta. O pstack manda dizer o que fazer e pular o motivo.

## Revisões pelo Gemini

A persona, o AGENTS.md e a `desenho-de-bot` do Edison passaram por três rodadas de revisão adversarial.

| Rodada | Modelo | Resultado |
|---|---|---|
| 1 | gemini-4-neon-high | 25 achados, 22 aplicados |
| 2 | gemini-4-neon-xhigh | estourou o limite de 9 minutos do CLI; 9 achados recuperados e aplicados, e os itens 6 a 15 se perderam |
| 3 | gemini-4-neon-high | 20 achados, 19 aplicados |

Os achados que mais se repetiram:

- uma mensagem de teste que mandaria o bot agir de verdade, como um merge;
- um campo colhido na entrevista que nenhum passo entregava, como as memórias iniciais;
- texto mudado depois de aprovado, sem novo sim do usuário;
- a prova rodando antes de o usuário instalar as skills no app;
- uma fase decidida antes de existir a informação que ela pede, como a triagem antes do conceito.

Os achados que ficaram de fora batiam em textos do usuário: o prefixo das rotinas, a lista de palavras de Portugal na regra de idioma e as quatro regras de Git em bloco.

## Em aberto

As validações pendentes do primeiro teste real no OpenBot (ferramentas disponíveis, esforço `max`, `doubt-driven-development` e caminho de instalação de `skills/` no servidor) estão centralizadas em `REVISITAR.md`.
