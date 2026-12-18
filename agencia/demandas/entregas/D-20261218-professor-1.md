# D-20261218-professor-1: iscas sem "marque o amigo" + pergunta do rótulo de IA do mascote · Walt Disney (cria), 18/12/2026

Só texto. Nada foi ao ar, nada foi renderizado. Trocas feitas só em arquivos de texto de roteiro/legenda. Fonte da regra: aula `conhecimento/areas/criativos/aulas/2026-12-18-serie-organica-de-video-curto.md` (§2 item 7, §4 itens 2 e 3, §5 itens 9 e 11) e Meta Transparência, engajamento-isca: https://transparency.meta.com/en-gb/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/ (a página fala de Facebook; no Instagram a conta @Creators disse que pergunta aberta é boa e o limite é "hackear" alcance, via Social Media Today, 05/06/2024, [OF*]: tratei como o mesmo desenho, por cautela).

## (1) Trocas (arquivo:linha, antes → depois)

| # | Arquivo:linha | Antes | Depois |
|---|---|---|---|
| 1 | `estudio/quadros/mascote/piloto/legendas.md:8` | "Comente aqui: quando foi a sua última troca? Vale "não lembro"." | "Quando foi a sua última troca? Vale "não lembro"." (pergunta do próprio episódio, sem pedir "comente") |
| 2 | `estudio/quadros/mascote/piloto/legendas.md:9` | "Marque aquele amigo que troca o óleo só quando o motor reclama." | "E qual foi o maior tempo que você já rodou sem trocar? Sem julgamento." (pergunta aberta cuja resposta diz algo da pessoa) |
| 3 | `estudio/quadros/mascote/piloto/legendas.md:16` (TikTok) | "Comente a data da sua última troca e marque o amigo que nunca lembra." | "Qual foi a data da sua última troca? Vale "não lembro"." |
| 4 | `estudio/quadros/raiz/ROTEIROS-JANEIRO.md:11` (item 6, fecho) | "Comenta seu nível, marca o parceiro que se acha raiz e vai errar tudo, e segue o MinhaMoto." | "Qual foi o seu nível hoje? E segue o MinhaMoto." A isca fixa do ep. continua a pergunta aberta do item 7 ("E na sua quebrada, como chama isso?"), que o ep. 15 transforma em pauta. |
| 5 | `estudio/quadros/quiz/ROTEIROS-JANEIRO.md:11` | "…qual é o seu nível?" + níveis + comentário | mesma pergunta, mas sem o pedido de "comentário": a pergunta é o convite (nota na linha: sem "comenta", "curte" ou "marca") |

Conferido por busca (`marque|marca o|curte se|compartilha|comenta EU`) em `quadros/mascote/piloto` e nos 3 `ROTEIROS-JANEIRO.md` (raiz, quiz, ronco): **0 ocorrências** depois das trocas. Ronco (`ronco/ROTEIROS-JANEIRO.md:11`) já era pergunta aberta ("qual é o ronco que você mais gosta?"): sem troca. O mascote não tem `ROTEIROS-JANEIRO.md`; `mascote/ROTEIROS.md`, `EP01-roteiro.md` e `EP02-roteiro.md` não têm pedido de marcação nem de curtida (CTA só de loja): sem troca.
`quadros/SO-MOTOQUEIRO-RAIZ-SABE.md:33` já tinha o fecho antigo riscado.

## O que NÃO troquei, e por quê (precisa do Léo ou de re-render)
O pedido (1) era texto de legenda e roteiro. Existem 3 lugares onde a mesma isca está **gravada em voz ou desenhada em vídeo**; mexer ali é re-render e voz nova, ação do Léo (render e subida):
- `estudio/motores/estilos_mm/voz.py:55`, `:88`, `:104` e os JSON de voz `estudio/pecas/ESTILOS-MM-Leo/voz/R1-5-G1.json:1639`, `R1-9-G1.json:1044`, `R1-10-G1.json:1140`: falas "…e marca aquele amigo…" dos 3 vídeos-piloto R1-5 (quiz), R1-9 (ronco) e R1-10 (raiz). Os 3 já foram pro Léo como piloto; não estão publicados (sem registro de subida). Recomendo regravar só o fecho (3 linhas curtas) antes do ep. 1 de cada quadro.
- `estudio/motores/estilos_mm/estilo_5.py:87` e `estilo_9.py:608`: texto na tela "Marque o amigo" dentro desses mesmos vídeos.
- Peças antigas de anúncio/orgânico em `estudio/pecas/LOTE2/legendas.json:9-10` ("marque o amigo", "Mande pro amigo" em `motores/lote2.py:269,279`) e "Salve e mande pra quem…" em `pecas/CM01`, `LOTE1`, `roteiros-video/VP01-VP04`: lote antigo; se for republicar, trocar antes. Não mexi (arquivos de peça já fechada).
Pergunta pro Léo sobre isso não vai agora: a decisão cabe na rodada em que ele aprovar o ep. 1 de cada quadro; deixei registrado aqui.

## (2) Pergunta sim/não ao Léo (bloqueia só esta parte)

**Ligamos o rótulo de conteúdo de IA do Instagram e do TikTok em todo episódio do mascote (Papo de Garagem)?**
**Recomendação: sim.**
- **Prós:** o rótulo não muda a distribuição; sem ele, um episódio que o Instagram ache realista sai das recomendações e, em reincidência, o perfil inteiro sai, levando junto Quiz, Ronco e Raiz (Instagram, 02/12/2026 [OF*]: https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/ · oficial: https://creators.instagram.com/blog/evolving-our-approach-to-labeling-ai-generated-content). O TikTok exige informar cena sintética realista e proíbe voz/imagem de pessoa real em endosso [OF] (https://www.tiktok.com/community-guidelines/en/integrity-authenticity/). Custa um toque por post e protege o perfil que vende.
- **Contras:** o rótulo "Feito com IA" pode tirar um pouco de encanto do mascote pra parte do público; o mascote é cartoon estilizado, que a regra do Instagram dispensa, então em tese o rótulo seria desnecessário (mas o arquivo sai do gerador com sinal de IA e a plataforma pode ler como IA realista). Sem número meu: não há medição de efeito do rótulo no nosso perfil.
- Enquanto o Léo não responde, nenhum episódio do mascote vai ao ar (aula 18/12 §5 item 11). Conta nova do Léo/Davi liga o rótulo; o Claude não entra em conta.
