---
name: unslop
description: "Cut AI tells from any writing. Use as the last pass on prose that will be kept or sent (a persona, instructions, a report, a message to someone else), even when the draft already reads fine, or when the user says 'unslop'."
---

# Unslop

Edit text to remove AI patterns. Scan for the patterns below, then rewrite. Preserve meaning and match the intended tone.

Rule numbers are stable ids that other skills cite. A removed rule leaves a gap.

3. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
5. No vague attributions ("experts believe"). Name the source or delete.
7. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Say "is" or "has", not "serves as", "stands as", "boasts", "features".
9. No "not just X, but Y". State the point.
10. Don't force ideas into threes.
11. One name per thing. Repeat it.
12. No "from X to Y" unless X and Y sit on a real scale.
13. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their place. Use a period or a comma.
14. A colon goes before a list or an example, never mid-sentence as a connector.
15. Don't bold every proper noun or acronym.
16. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
17. Sentence case headings.
18. No decorative emojis.
19. Straight quotes.
20. No chatbot phrases ("I hope this helps!", "Let me know if...").
22. No praise or agreement openers. Respond directly.
23. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
24. One hedge at most: "may".
25. No generic conclusions. State specific plans or facts.
26. No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word.
27. Say what it does, not how it feels. Name the mechanism or the number. Cut a sentence that could appear unchanged in another project's docs.
28. One idea per sentence. Split a sentence the reader has to reread.
29. Active voice. Name the actor unless it is unknown or doesn't matter.
30. Cut adverbs or use a stronger verb. Give the number.
31. Use the plain word: "use", not "utilize" or "leverage".
32. No metaphor, aphorism, personified code, or figurative verb where a literal phrase exists.
33. Write whole sentences with their articles and verbs. Spell out arrows and abbreviations.

## Portuguese (pt-BR)

Every rule above applies to Portuguese text. These are the Portuguese forms of the rules that name English words. Each id is the rule it localizes.

3-pt. No trailing gerund clause that adds no fact ("destacando...", "garantindo...", "refletindo...", "contribuindo para...").
5-pt. No "especialistas argumentam", "observadores apontam", "relatórios da indústria". Name the source or delete.
7-pt. No AI vocabulary: adicionalmente, alavancar, aprimorar, crucial, ecossistema, fomentar, jornada, mergulhar, navegar, paisagem, pivotal, robusto, sinergia, sublinhar, tapeçaria, testemunho, vibrante.
8-pt. Say "é" or "tem", not "serve como", "atua como", "configura-se como", "constitui", "representa", "ostenta", "possui".
9-pt. No "não apenas X, mas também Y", "não é X, é Y", "mais do que X, é Y", "não se trata de X, e sim de Y". When a negation exists only to set up the next claim, delete the negated side and start with the claim. A negation that states a fact stays.
12-pt. No "de X a Y" unless X and Y sit on a real scale.
20-pt. No chatbot phrases ("Espero que ajude!", "Me avise se...", "Aqui está...", "Quer que eu...").
22-pt. No "Ótima pergunta!", "Você está absolutamente certo!".
23-pt. Cut filler. "A fim de" becomes "para". "Devido ao fato de que" becomes "porque". Delete "é importante notar que" and "vale ressaltar".
24-pt. One hedge at most: "pode".
25-pt. No "em suma", "em conclusão", "o futuro é promissor".
31-pt. Use the plain word: "usar", not "utilizar" or "alavancar".
