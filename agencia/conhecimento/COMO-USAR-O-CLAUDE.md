# Como usar o Claude do jeito certo (o que a Anthropic e o criador do Claude Code ensinam)

> Pesquisa de 30/11/2026, pedida pelo Léo. Fontes: guia oficial de prompts da Anthropic (platform.claude.com, claude.com), boas práticas oficiais do Claude Code (code.claude.com, anthropic.com/engineering), o estudo da Anthropic com ~400 mil sessões do Claude Code, e as dicas públicas do Boris Cherny, criador do Claude Code. Reescrito com palavras nossas. Vale pra todo agente que escreve prompt pra outro agente ou tarefa agendada.

## 1. Como pedir (prompt)
1. **Seja explícito.** O Claude atual segue a instrução ao pé da letra. Se quer algo completo, caprichado, "além do básico", **peça isso com todas as letras**; ele não adivinha.
2. **Diga o porquê.** Explicar o motivo da regra ("não use reticências porque vai virar áudio") faz ele acertar até nos casos que você não previu.
3. **Contexto antes da pergunta.** Material primeiro, pedido no fim. Em texto longo, isso melhora muito a resposta.
4. **Dê exemplos.** 2 a 3 exemplos do que você quer (e do que não quer) é o jeito mais confiável de acertar formato, tom e estrutura. Cuidado: ele copia o exemplo, então o exemplo tem que ser bom.
5. **Organize com etiquetas** quando o pedido mistura instrução, contexto e material: `<instrucoes>`, `<contexto>`, `<material>`.
6. **Dê um papel** em uma frase ("você é o diretor de tráfego da Carnucci").
7. **Peça pra pensar** nas tarefas difíceis ("pense passo a passo antes de responder") e **libere ele pra dizer "não sei"**: reduz invenção.
8. **Divida tarefa grande em etapas** (uma resposta alimenta a próxima) em vez de um pedido gigante.
9. **Dê tarefa difícil.** O criador do Claude Code diz que hoje a habilidade é menos "escrever o prompt perfeito" e mais dar uma tarefa que parece um pouco difícil demais e criar um jeito do Claude conferir o próprio trabalho.

## 2. A regra número 1 do criador do Claude Code
**Dê ao Claude um jeito de verificar o próprio trabalho.** Com um ciclo de conferência (rodar o teste, abrir a página no navegador, ver o vídeo renderizado, comparar com o número da fonte), a qualidade final sobe 2 a 3 vezes. Antes de qualquer tarefa grande, responda: **como é "pronto e certo"?** e diga como ele confere.

## 3. Planejar antes de fazer
- Fluxo oficial: **explorar → planejar → executar → entregar**. No Claude Code, o modo de planejamento (Shift+Tab) lê e planeja sem mexer em nada.
- Ir e voltar no plano até ficar bom; depois ele costuma fazer de primeira.
- No estudo das 400 mil sessões: as pessoas tomam a maior parte das decisões de **o que** fazer, e o Claude a maior parte de **como** fazer. Quem conhece bem o assunto tira muito mais resultado; quem sabe do negócio, decide o plano.

## 4. Memória e contexto
- **CLAUDE.md** é a memória do projeto: tudo que o Claude errou e não pode repetir vai pra lá. O time do Claude Code atualiza o deles toda vez que o Claude erra.
- Manter o CLAUDE.md **curto e afiado** (o do time tem ~2,5 mil tokens); regra crítica pode ganhar "IMPORTANTE".
- O contexto enche rápido e o desempenho cai quando enche: **uma conversa por assunto**, e trabalho pesado vai pra subagente (que trabalha num contexto separado e devolve só o resultado).

## 5. Produtividade
- **Várias sessões em paralelo:** o criador roda 5 no terminal e mais 5 a 10 no claude.ai ao mesmo tempo, cada uma num assunto.
- **Modelo mais forte com raciocínio** pra trabalho importante: é mais lento, mas erra menos e sai mais rápido no total.
- **Falar em vez de digitar** (ditado por voz): três vezes mais rápido.
- **Comandos e subagentes pra tarefa repetida** (ex.: um revisor que confere tudo antes da entrega).

## 6. Como aplicamos na Carnucci
- Todo pedido de criativo, campanha ou análise diz: **objetivo com número, contexto, exemplo do que é bom, e como conferir que ficou pronto**.
- Toda tarefa agendada termina com uma conferência (abrir o arquivo, ver a página, bater o número com a fonte).
- Todo erro corrigido pelo Léo vira linha no CLAUDE.md ou no `decisoes.md` na hora.
- Uma conversa por assunto; o que passa de uma pra outra fica no `CEREBRO.md` e no `carnucci-dados/desempenho/`.
