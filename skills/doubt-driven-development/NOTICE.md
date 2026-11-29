# Aviso

Skill `doubt-driven-development`, de Addy Osmani, licença MIT (veja `LICENSE`).

- Repositório: https://github.com/addyosmani/agent-skills
- Commit: e997ac5b9a74eab332d5e9793bb38a38c8cfdd74
- Pasta de origem: `skills/doubt-driven-development`

Adaptações (o resto é cópia sem alteração):

- A pasta `references/` foi removida (não há `references/shared/orchestration-patterns.md` neste ambiente).
- A `description` foi reescrita em até 500 caracteres para cobrir qualquer artefato ou decisão não trivial sem disputar o gatilho "stress-testing a plan" com `grilling`.
- Saíram as remissões a `agents/`, ao comando `/review`, a `references/shared/orchestration-patterns.md` e às quatro skills ausentes (`code-review-and-quality`, `source-driven-development`, `test-driven-development` e `debugging-and-error-recovery`).
- No Step 3 (DOUBT), o revisor passou a ser um subagente genérico de contexto limpo só de leitura, e `Cross-model escalation` trocou a oferta obrigatória de CLIs externos (Gemini/Codex) em todo ciclo por uma oferta opcional em artefatos de alto risco, via outro bot em modelo diferente (`send_message`) ou revisão manual. As seções `Common Rationalizations`, `Red Flags` e `Verification` foram ajustadas para acompanhar essas mudanças.
