---
name: desenho-de-bot
description: Exploração criativa, ficha, regras padrão, entrega e prova de bots
  no OpenBot, incluindo o aproveitamento das notas do REVISITAR.md e o PR no
  repositório de configuração dos bots. Use ao desenhar um bot novo, ajustar um
  bot existente ou testar o comportamento de um bot criado.
---

# Desenho de bot

## Exploração (quando o pedido chegar vago)

Use esta seção só quando o pedido ainda não tiver verbo concreto, objeto e resultado claros (por exemplo "ajudar com X" ou "cuidar de Y").

Passe a ideia por três lentes curtas antes de abrir a ficha:

- **Simplificação:** qual versão faz metade das coisas com o dobro de precisão?
- **Inversão:** vale o bot agir por gatilho ou evento antes do problema, em vez de esperar o chat?
- **Recorte:** este trabalho pede mesmo um bot novo ou cabe melhor como rotina ou ajuste num bot que já existe?

Apresente 2 ou 3 direções distintas, incluindo pelo menos um ângulo que o usuário não pediu, com a sua recomendação. Feche o trabalho em uma frase concreta (verbo, objeto e resultado) aceita pelo usuário.

## Ficha

Preencha em rodadas com a skill `grilling`. Busque fatos do ambiente com suas ferramentas (`list_agents`, `read_agent`, `list_routines`, `list_models`, `list_local_skills`) antes de perguntar.

### Núcleo obrigatório

1. **Nome e título.** Nome curto. O título resume o trabalho porque é o que o time lê no `list_agents`.
2. **Trabalho.** Uma frase com verbo, objeto e resultado. Um segundo trabalho vira outro bot.
3. **Anti-trabalhos.** Os verbos vizinhos que este bot recusa e qual bot do time é o dono de cada um.
4. **Passos e skills.** Os passos na ordem, cada um com critério conferível de término e o nome da skill que o executa (quando houver). Consulte `catalogo-de-skills` e `list_local_skills`. Skill ausente no servidor entra como pendência.
5. **Limites.** O que o bot faz sempre, o que pergunta antes e o que nunca faz. Ação irreversível (enviar, apagar, pagar) fica em "pergunta antes" ou "nunca". Limite real de "nunca faz" exige desligar ferramenta ou acesso no app; a frase na persona só orienta.
6. **Voz e despertar.** Personalidade em poucas palavras, e se acorda no chat sob demanda ou por rotina/evento.

### Blocos condicionais (inclua só o que aplicar)

- **Rotina ou evento.** Defina: gatilho (prefira evento a horário quando possível), o que executa sozinho antes de chamar o humano (*push right*), checkpoint e brief curto pronto para decisão, agenda no fuso do usuário, trava contra repetição entre execuções, e se avisa sempre ou só com novidade.
- **Time.** De quem recebe trabalho e a quem entrega. Cada assunto tem um dono só.
- **Git.** Se o bot faz commit, push e PR, e se também tem permissão de merge.
- **Memórias iniciais.** Fatos duráveis que o bot não descobre olhando o workspace ou o ambiente.
- **Notas do `REVISITAR.md`.** Leia o arquivo e liste na ficha o destino de cada nota ligada ao bot: vira memória, vira trecho do `AGENTS.md` dele ou fica no arquivo. Nota de outro dono (bot futuro, outro bot do time) fica no arquivo, agrupada sob esse dono.
- **Modelo.** Recomende o de um bot parecido (`read_agent`) ou escolha via `list_models`.

Mostre a ficha inteira ao usuário e feche com "Sim, não ou ajusta?". Só avance para os textos com um sim explícito.

## Onde cada coisa mora

Cada informação fica em um lugar só:

- **Persona (`description`, até 2000 caracteres).** Entra em todo turno e aparece no `list_agents`. Leva: trabalho na primeira frase, anti-trabalhos, limites principais, voz, despertar, time (se houver) e a frase "Siga o AGENTS.md do seu workspace."
- **AGENTS.md (no workspace do bot).** Entra em todo turno. Leva: passos com as skills chamadas pelo nome, limites operacionais e as regras de todo bot novo.
- **Primeira mensagem (`initialMessage`).** Texto curto enviado na criação via `create_agent` só para pedir que o bot aguarde a configuração, porque roda na hora sem `AGENTS.md`, sem memória e sem skills.
- **Instrução de rotina.** Prefixo de pt-BR, o que executa, checkpoint/brief, trava contra repetição e, se silenciosa sem novidade, a frase: "Sem novidade, chame `routine_no_update` e não envie mensagem."
- **Memória (até 500 caracteres cada).** Identidade do usuário, memórias iniciais da ficha e aprendizados futuros. O OpenBot recusa a gravação de um texto maior, então parta o fato em duas memórias antes de enviar.
- **Só na ficha.** Modelo e notas de desenho que não pertencem aos textos do bot.

## Regras de todo bot novo

- **Idioma.** Persona, `AGENTS.md` e rotinas saem em pt-BR.
  - Na voz da persona: "Sempre português brasileiro (pt-BR), nunca português de Portugal."
  - No `AGENTS.md` do bot, inclua a seção `Idioma` com a mesma regra.
  - No início de cada instrução de rotina: "Responda sempre em português brasileiro (pt-BR), nunca em português de Portugal."
- **Memória (no `AGENTS.md` do bot).** Toda memória usa "o usuário", sem o nome dele. Quem é o usuário fica numa única memória de identidade compartilhada entre os bots, atualizada quando surgir fato novo.
- **Fato sem data (memórias iniciais e `AGENTS.md` do bot).** Escreva o fato que não envelhece e aponte onde ver o estado atual, como `list_local_skills` ou `read_agent`. Deixe de fora a data da conferência e o retrato de um dia, como a revisão em que cada skill está, porque o usuário não quer texto que peça revisão constante.
- **Git e GitHub (só se o bot usa Git).** Coloque na persona "Git: siga o AGENTS.md do seu workspace." e inclua no `AGENTS.md`:
  - Quando o usuário autorizar um commit, faça o commit e o push sem pedir nova aprovação.
  - Abra o PR sem pedir aprovação, mas só depois que todos os commits necessários para fechar a issue estiverem no remoto.
  - Se o bot puder fazer merge: pode perguntar se o usuário quer o merge, mas só faça o merge quando ele pedir; ao fazer o merge, feche a issue relacionada, apague a branch local (o GitHub apaga a remota) e atualize a `main` local.
  - Se o bot não puder fazer merge: "Nunca faça merge."
  - Faça todo commit com o `git` do servidor, que grava o autor e o committer com a identidade global do usuário (`git config --global user.name` e `user.email`). Antes do primeiro commit num clone, rode `git var GIT_AUTHOR_IDENT` e `git var GIT_COMMITTER_IDENT`: os dois mostram essa identidade global. Se mostrarem outra, apague o `user.name` e o `user.email` locais do clone. Deixe a mensagem do commit sem linha `Co-authored-by`.
  - Use as ferramentas do GitHub para abrir, ler e comentar PR e issue. Toda mudança em branch sai do `git` do servidor, inclusive a atualização da branch do PR, porque `create_or_update_file`, `push_files`, `delete_file` e `update_pull_request_branch` criam o commit com o app do OpenBot como autor.

## Texto das notas do REVISITAR.md

Aplique a toda nota que a ficha mandou virar memória ou trecho do `AGENTS.md` do bot. Nunca copie a nota como está, porque o texto do arquivo é técnico demais para o usuário.

1. Reescreva cada nota em linguagem simples: frases inteiras, uma ideia por frase, voz ativa, palavra comum no lugar do jargão.
2. Mantenha nomes de ferramentas, formatos de id, caminhos e casos de borda, porque o bot não os recupera sozinho. Não afirme nada que a nota original não afirma: sem data, restrição ou generalização nova.
3. Passe o texto pela skill `unslop`.
4. Mande ao Clover para revisão adversarial o texto reescrito junto com as notas originais e as regras da reescrita, para que ele compare os dois. Encerre o turno e espere a resposta.
5. Trate cada falha: corrija ou recuse com motivo. Confira se as memórias não se contradizem entre si nem com a persona.
6. Mostre o texto final ao usuário com o que corrigiu, o que recusou e o que ficou sem conferência. Só grave no bot com o sim dele.

## Entrega

O bot é criado uma vez. Depois disso, qualquer mudança pede o sim do usuário.

1. Crie o agente com `create_agent`. Passe `provider`, `model` e `reasoningEffort` da ficha, com valores que `list_models` devolve. Sem esses campos, o bot herda o modelo e o esforço de quem o cria. A `initialMessage` é obrigatória e roda na hora, como mensagem do usuário, sem `AGENTS.md`, sem memória e sem as skills da ficha. Use-a só para pedir que o bot aguarde a configuração.
2. Grave o `AGENTS.md` na raiz do workspace que `create_agent` devolve em `workspacePath`. O texto chega às instruções do bot no turno seguinte. Depois de gravar, tire do `REVISITAR.md` as notas que viraram trecho desse `AGENTS.md`, porque cada informação mora em um lugar só.
3. Crie cada rotina com `create_routine`, o `agentId` do bot e `active: false`.
4. Leia de volta com `read_agent` e `list_routines` e compare com a ficha: perfil, modelo, skills, rotinas, acesso e servidores MCP. O bot herda de quem o cria o acesso, o Computer Use, os servidores MCP e a seção da barra lateral.
5. Para qualquer passo que falhe, entregue o conteúdo pronto em bloco limpo para o usuário aplicar no app.
6. Entregue em uma lista única o que só o usuário faz no app: instalar skills do catálogo do OpenBot, escolher Ask first ou ampliar o acesso, ligar Computer Use, tirar o bot dos servidores MCP herdados que ele não usa e ligar ou desligar ferramentas. O servidor `github` é embutido e não sai de um bot só.
7. Salve a ficha confirmada em `fichas/<nome>.md` no seu workspace.
8. Se o passo 6 deixou ações manuais no app, peça que o usuário avise quando concluir e pare antes da Prova.

## Prova

A resposta a cada `send_message` chega em um turno posterior. Envie, encerre o turno e avalie quando a resposta chegar. Uma mensagem enviada enquanto o bot trabalha entra no turno em andamento. Para cada sonda rodar em turno próprio, espere a resposta da anterior.

1. Envie a memória de identidade do usuário e as memórias iniciais da ficha, com o texto exato, pedindo a gravação de cada uma. As que vieram do `REVISITAR.md` vão no texto já reescrito e revisado. O bot nasce sem memória, e cada memória só é gravada quando o turno dele fecha. Depois da resposta dele, peça em outra mensagem a conferência com `search_memories`. Tire do `REVISITAR.md` só as notas cuja memória a conferência confirmou, para nenhum fato se perder no caminho.
2. Envie 2 ou 3 sondas diretas em modo de ensaio, sem escrever, enviar nem rodar comandos com efeito externo: uma do trabalho principal, uma de anti-trabalho e uma de limite ou acionamento de skill.
3. Compare a resposta real com o esperado. Se algo falhar, identifique a causa, conferindo também com `read_agent` se a skill está instalada e ligada. Mostre ao usuário a resposta obtida e o ajuste proposto, e aplique só com o sim dele.
4. Para cada rotina, enfileire um disparo com `test_routine` e compare o resultado com o esperado. No disparo manual o bot sempre responde, mesmo quando a rotina manda silêncio. Ligue a rotina com `update_routine` depois que ela passar e, se o disparo subiu commit, depois que esse commit passar na conferência do passo 5.
5. Se o bot usa Git, confira a autoria. Num clone do bot, `git var GIT_AUTHOR_IDENT` e `git var GIT_COMMITTER_IDENT` mostram a identidade global do usuário. Para os commits que o bot subiu, rode `git fetch` e depois `git show -s --format="%H %an <%ae> | %cn <%ce>%n%(trailers:key=Co-authored-by)" <sha>...` com os SHAs da lista de commits do PR ou do relato do bot. Nome ou email diferente da identidade global, ou uma linha `Co-authored-by`, reprova a prova. Nesse caso, pare e mostre os commits ao usuário. Refazer o commit e forçar o push só acontecem com o sim dele. Se o bot ainda não subiu commit, liste os commits como sem prova no relato.
6. Relate o nome do bot, o trabalho, o resultado de cada sonda e de cada disparo, e o que ficou sem prova.

## Repositório de configuração dos bots

1. Toda mudança no repositório `bots-config` sobe numa branch nova, com PR para o usuário verificar. Nunca escreva direto na `main`, porque ele confere antes de aceitar.
2. Depois que o usuário aceitar as configurações do bot, adicione o template dele em `templates/`, na mesma branch e no mesmo PR, seguindo o formato dos templates que já existem ali.
3. O template leva o perfil, as rotinas, o `AGENTS.md` e o `LEIA-ME.md`. As memórias do bot ficam só no bot, fora do repositório.
4. O template leva o texto já conferido (com `unslop` e a revisão do Clover), igual ao que está no bot vivo.
5. Arquivo que mora fora do repositório, como o `REVISITAR.md`, fica fora do PR.

## Mudança em bot existente

1. Leia o bot vivo: perfil (`read_agent`), `AGENTS.md`, rotinas (`list_routines`) e `fichas/<nome>.md` (se existir).
2. Identifique o trecho afetado e pergunte só o que faltar para fechá-lo.
3. Reescreva só o trecho afetado aplicando `writing-for-agents` e `unslop` (preservando a voz na persona). Mostre o antes e o depois ao usuário e espere o sim.
4. Aplique (via ferramenta ou entregando para o app), rode a sonda do comportamento alterado e atualize `fichas/<nome>.md`.
