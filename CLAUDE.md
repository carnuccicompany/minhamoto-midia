# CLAUDE.md: instruções pra qualquer sessão do Claude (Claude Code ou chat) neste repositório

Repositório da agência Carnucci (Léo e Davi). Aqui ficam as regras, os playbooks e a memória dos agentes de marketing do **MinhaMoto** (app) e dos **Corretores** (infoproduto da Ana Paula). **Repositório público:** nada de credenciais, IDs sensíveis, dados de usuários, vídeos, PDFs ou números de venda da Ana Paula.

> **🚨 PROTOCOLO RECUPERAÇÃO FINANCEIRA (ativado pelo Léo em 02/12): prioridade nº 1 da empresa, acima de tudo.** Objetivo: voltar a fazer lucro de 4 dígitos por dia e manter (meta e plano no repo privado `carnucci-dados/metas/PLANO-1000.md`). Hoje quem paga isso são os **Corretores**. Todo diretor, agente, relatório e análise começa respondendo: "isso aproxima a gente da meta de lucro diário?". Se não aproxima, vai pro fim da fila.

## Ler primeiro, conforme o trabalho
- **Sempre, antes de tudo:** `agencia/CEREBRO.md` (o mapa da empresa e o estado atual de cada assunto).
- **Qualquer trabalho:** `agencia/memoria/decisoes.md` (decisões e correções do Léo; vale a mais nova) e `agencia/estudio/ERROS-QUE-NAO-SE-REPETEM.md`.
- **Criativo, vídeo, carrossel, story ou post:** `agencia/estudio/ESTUDIO.md`, depois o DESIGN do produto:
  - MinhaMoto: `agencia/DESIGN-MINHAMOTO.md`
  - Corretores: `agencia/DESIGN-CORRETORES.md` e `agencia/estudio/PLAYBOOK-CRIATIVO-SOBRE-PRONTO.md`
- **Aprendizado de vídeos que o Léo mandou:** `agencia/estudio/APRENDIZADO-VIDEOS.md`.
- **Contexto do negócio:** `agencia/conhecimento/` (empresa, produto, cliente, concorrentes, marca, regras, números).

## Regras fixas do Léo (valem pra todas as sessões)
- **Uma peça por vez.** Mostrar parte por parte e só seguir com o OK dele; a aprovada vira referência da próxima.
- **Zero erro de edição.** Revisão crítica antes de entregar. Nunca cortar no meio da fala.
- **Nome de criativo aprovado feito pelo Claude:** `K<n> - <produto> - <nome>`, numeração corrida.
- **Toda correção do Léo vira regra escrita** no arquivo certo (DESIGN do produto ou `decisoes.md`). A regra antiga fica riscada.
- **Anúncios:** campanhas sobem só pela conta da Ana Paula (Dolphin), nunca pelo perfil do Léo. Nunca mover dinheiro, pôr saldo ou digitar senha/código.
- **Jeito de trabalhar (30/11):** em tudo (conversa, brainstorm, trabalho, ação), trabalhar como a Anthropic e o criador do Claude Code usam o Claude: tarefa grande começa com plano (explorar → planejar → executar); antes de fazer, definir o que é "pronto e certo" e conferir o próprio trabalho antes de entregar; tocar o que der em paralelo/segundo plano; um assunto por conversa; todo erro corrigido vira regra escrita. Guia completo: `minhamoto-midia/agencia/conhecimento/COMO-USAR-O-CLAUDE.md`.
- **Ao escrever prompt pra agente ou tarefa:** seguir `agencia/conhecimento/COMO-USAR-O-CLAUDE.md` (explícito, com o porquê, exemplo e jeito de conferir o trabalho).
- **Mentalidade (30/11):** toda batalha é ganha antes de ser lutada (Sun Tzu). Contingência sempre pronta, pesquisa constante de concorrente, agressividade calculada e velocidade. Ver `agencia/conhecimento/SUN-TZU.md`.
- **Venda, produto e oferta (30/11):** pensar sempre também pelo método do Alex Hormozi (equação de valor, Grand Slam Offer, Core Four, Money Models), junto com as decisões e opiniões do Léo e do Davi. Quando os dois baterem de frente, vale a decisão deles; aponte a diferença. Playbook: `agencia/conhecimento/HORMOZI.md` (em construção, demanda D-20261130-leo-1).
- **Números e criativos que vendem:** ficam no repositório privado `carnuccicompany/carnucci-dados`, pasta `desempenho/` (`CRIATIVOS.md` = ranking com veredito, `semanal.md`, `diario/`, `NOTAS.md` = o porquê). Antes de criar criativo ou mexer em campanha, leia lá. Se o repositório não estiver aberto nesta sessão, peça pra adicioná-lo ou leia com `gh api repos/carnuccicompany/carnucci-dados/contents/desempenho/CRIATIVOS.md`.
- **Mapa de conteúdo (Léo, 15/12):** todo criativo, carrossel, Reels, quadro ou família criado, aprovado, mudado ou travado entra na hora no quadro branco "Mapa de conteúdo MinhaMoto" (https://claude.ai/artifact/2LpM7QrxfpvXv431mWpHE3). Sem ferramenta de artifact na sessão, anota em `agencia/PENDENCIAS.md`.
- **Números "de hoje":** só o dia de hoje, filtrado em "Hoje" em todas as ferramentas.
- **Pasta de documentos do PC do Léo:** só leitura. Peça aprovada só vai pro PC com o OK dele.

## Sessão na nuvem (sem o notebook do Léo; Léo viaja a partir de 23/12)
- Se você roda na nuvem (claude.ai/code), leia `agencia/estudio/nuvem/COMO-TRABALHAR-PELO-CELULAR.md`. Pastas do notebook (`_tmp`, Documentos) e a memória local não existem aí; tudo que vale está neste repositório.
- Léo acompanha pelo celular: português informal, recados curtos, vídeo entregue por commit num ramo com o link do GitHub.
- Mascote: voz oficial "Mascote MinhaMoto" no ElevenLabs (chave entra sozinha pelo segredo de rede; nunca peça a chave no chat). Vídeo-modelo aprovado: Papo de Garagem 01 v4; ~~episódios novos usam o motor `barato/`~~ (reprovado em 18/12: fala nova precisa de vídeo de IA com a voz como referência, a partir de `agencia/estudio/quadros/mascote/referencia-ia-limpa.png`).


## Trabalho remoto, sem notebook (Léo, 18/12, viagem a partir de 23/12)
- O Léo vai trabalhar só pelo celular. Produção (vídeo, criativo, roteiro) roda em **sessão do Claude Code na nuvem** (claude.ai/code ou aba Code do app), ambiente **Default**. Nada pode depender do notebook ligado.
- **Voz (ElevenLabs) é pela API, não pelo Chrome:** a chave fica guardada como segredo de rede do ambiente Default (host `api.elevenlabs.io`, cabeçalho `xi-api-key`); o proxy põe a chave sozinho. Chame a API sem chave nenhuma no código (se a biblioteca exigir, passe um texto qualquer). **Nunca** peça, grave ou imprima a chave.
- Pela API dá pra listar vozes da conta e da biblioteca, adicionar voz, testar várias vozes no mesmo trecho, criar voz por descrição, ajustar estabilidade/estilo/velocidade, alinhamento pra legenda e efeitos sonoros. Teste de voz vai pro Léo numa página com um player por voz.
- Entrega no celular: segue a regra da seção acima (commit num ramo com o link do GitHub); quando a sessão tiver ferramenta de artifact, também numa página com botão de salvar na galeria. Nada fica só no PC.

## Manter este repositório como memória compartilhada (regra de 29/11)
Tudo o que o Léo ou o Davi disserem em qualquer chat e for útil pro Claude Code (MinhaMoto, Corretores ou só do Claude Code), e tudo o que o Claude achar bom pro próprio aprendizado, vai pra cá e recebe push, sem precisar pedir. Assim todas as conversas e o Claude Code trabalham com a mesma informação.
- Decisão ou correção: `agencia/memoria/decisoes.md`.
- Regra de conteúdo: DESIGN do produto.
- Método aprendido: playbook em `agencia/estudio/`.
- Git: `git pull --rebase` antes de commitar; nunca force-push nem stash.
