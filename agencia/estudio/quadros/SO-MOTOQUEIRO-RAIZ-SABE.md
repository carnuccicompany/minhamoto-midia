# Quadro "Só Motoqueiro Raiz Sabe" (briefing de produção)

Pedido do Léo em 15/12/2026. Reels/TikTok orgânico do MinhaMoto. Este arquivo é o briefing completo: leia inteiro antes de começar.

## 0. Antes de tudo
- Leia `agencia/DESIGN-MINHAMOTO.md` (regras do Léo; vale sempre a mais nova), `agencia/estudio/ESTUDIO.md`, `agencia/estudio/ERROS-QUE-NAO-SE-REPETEM.md` e `agencia/memoria/decisoes.md`.
- Estude o motor do Quiz (`agencia/estudio/motores/estilos_mm/estilo_5.py` e `voz.py`) e a peça aprovada `agencia/estudio/pecas/ESTILOS-MM-Leo/R1-5 - Quiz 01 - G1.mp4`. O Raiz reaproveita a ENGENHARIA do quiz (tempo, cronômetro, voz, placar, legenda palavra a palavra), mas tem **estética própria e nova**.
- Regra fixa do Léo: **uma peça por vez**. Mostre parte por parte (primeiro a estética em quadros parados, depois o roteiro, depois o vídeo), e só siga com o OK dele. A peça aprovada vira referência da próxima.
- Zero erro de edição. Revisão crítica antes de mostrar. Nunca cortar no meio da fala.

## 1. O conceito
O perfil do MinhaMoto é um **programa** com quadros fixos, cada um com vinheta e identidade própria:
- **Quiz do MinhaMoto**: conhecimento técnico (já existe, em produção).
- **Ronco do Motor**: adivinhar a moto pelo som (próximo).
- **Só Motoqueiro Raiz Sabe**: este. É o quadro de **cultura**. O quiz testa se o cara sabe de moto; o Raiz testa se ele é **da tribo**. O motoqueiro quer acertar pra se provar raiz e se exibir nos comentários.

Grade sugerida (cria hábito): segunda Quiz, quarta Ronco, sexta Raiz ("sexta tem Raiz").

## 2. Formato do episódio (~60 s, mais rápido que o quiz)
1. **0–1 s · vinheta:** "SÓ MOTOQUEIRO RAIZ SABE" + a edição do dia ("Edição Quebrada"). Impacto visual forte no primeiro segundo.
2. **5 perguntas, ~5 s de resposta cada:** 3 opções, cronômetro grande. Depois da pergunta, pausa real sem voz pro cara responder (mesma regra do quiz, ver DESIGN de 10/12).
3. **Revelação com tirada:** cada resposta certa vem com uma frase curta de humor de motoqueiro ("errou? volta pra garupa"). A tirada é o que faz o vídeo ser divertido, não só um teste.
4. **Pergunta 5 = "só os de verdade":** a mais difícil, anunciada como tal.
5. **Placar:**

   | Acertos | Nível |
   |---|---|
   | 0–1 | Garupa |
   | 2–3 | Motoqueiro de domingo |
   | 4 | Raiz |
   | 5 | **Nasceu de capacete** (Léo, 16/12; ~~a definir~~). Opções recusadas: "Lenda do corredor". |

6. **Fecho (CTA):** ~~"Comenta seu nível, marca o parceiro que se acha raiz e vai errar tudo, e segue o MinhaMoto que toda sexta tem Raiz."~~ Desatualizado: a grade do Léo de 15/12 manda cada quadro a cada 2 dias (não "toda sexta"), com isca de comentário e CTA curto das lojas no fim. O fecho novo é refeito pelo Disney antes do próximo episódio (Shelby, 17/12).
7. **Isca de comentário (APROVADA pelo Léo, vai em todo episódio):** "E na sua quebrada, como chama isso?" Gíria muda de cidade pra cidade (SP, RJ, Nordeste); a briga nos comentários dá alcance, e os comentários viram pergunta do próximo episódio.
8. Marca MinhaMoto clara (logo e nome), como no quiz. O app pode aparecer de leve no fim ("motoqueiro raiz cuida da moto: MinhaMoto"), sem virar anúncio.

## 3. As edições (tribos)
| Edição | Do que fala |
|---|---|
| **Quebrada** | gíria de favela e viela, grau, zerinho, corredor, os rolês |
| **Motoboy** | entrega, app de corrida, chuva, tempo, macete de bag |
| **Estrada** | BR, posto, caminhoneiro, viagem longa, pneu furado à noite |
| **Motoclube** | colete, brasão, hierarquia, encontro, regras de comboio, bar de motoclube |
| **Oficina** | macete de mecânico, barulho, gambiarra que funciona |
| **Rodada Geral** | mistura de tudo (a mais compartilhada) |

**Começar pela Edição Quebrada / Motoboy** (maior público e quem mais usa a moto todo dia).

## 4. Tipos de pergunta (exemplos de rascunho; toda gíria precisa ser conferida)
- **Gíria:** "Dar um grau é…" (empinar a moto).
- **Código da rua:** "Motoqueiro piscou o farol pra você na pista contrária. O que ele tá avisando?" (blitz/polícia à frente). "No corredor, o motoboy levantou o pé pra você. É o quê?" (agradecimento).
- **Macete:** "Choveu forte na estrada e você tá sem capa. O raiz faz o quê?"
- **Situação:** "Pneu furou na BR às 23h, longe de tudo. Primeira coisa?"
- **Cultura de motoclube:** "No encontro, o colete com brasão significa o quê?"

## 5. Banco de perguntas
- Monte `agencia/estudio/quadros/raiz/banco.json`: 15 a 20 perguntas por edição, cada uma com `edicao`, `tipo`, `pergunta`, `opcoes` (3), `certa`, `tirada`, `fonte_ou_conferencia` e `status` (`rascunho` | `conferida`).
- **Só entra em vídeo pergunta com status `conferida`.** Gíria errada mata o quadro ("isso é coisa de playboy"). Quem confere: o Léo, o Davi ou um motoboy de confiança. Mande o banco da edição pro Léo conferir antes do episódio 1.
- Pesquise gírias e costumes em fontes reais (vídeos e comunidades de motoboys/motoclubes, matérias), mas a palavra final é da conferência humana.

## 6. Limites (proteger alcance e marca)
- **Grau, zerinho e racha aparecem só como gíria, nunca em vídeo, imagem ou instrução.** "Raiz sabe o que é" sim; "raiz sabe fazer" a gente não ensina. Empinar na rua é infração (CTB) e a Meta derruba o alcance de conteúdo com manobra perigosa.
- **Bebida só como cultura** (bar, encontro de motoclube), **nunca junto de pilotar**.
- **Nada de facção, crime, tráfico, nem o brasão "1%"** das gangues de moto.
- Sem marca de terceiros desenhada como logo (Honda, Yamaha etc. só no nome, se precisar).

## 7. Estética nova (o Léo pediu: "uma estética nova foda pra esse quadro")
O Raiz NÃO pode parecer o Quiz com outra cor. É outro programa dentro do mesmo canal. Direção:
- **Clima de rua, noite, asfalto:** cenário de esquina/quebrada à noite, luz de poste, reflexo no asfalto molhado, moto parada com farol aceso. Atitude, não estúdio de TV.
- **Tipografia com personalidade de rua** (grossa, condensada, com textura de carimbo/estêncil ou placa de trânsito), legível no celular. Nada de fonte genérica.
- **Paleta do MinhaMoto continua sendo a base** (os 2 azuis do app + limão #C9F03D, azul predominante, ver DESIGN), aplicada num mundo noturno: limão como luz de neon/farol nas palavras-chave, azul como a noite.
- **Vinheta própria** curta e marcante (1 s), que vira a assinatura do quadro: o seguidor reconhece "é o Raiz" no primeiro frame.
- **Elementos de tribo** mudam por edição (Quebrada: viela, laje, fio de poste; Estrada: BR, placa, posto; Motoclube: bar, colete pendurado; Motoboy: bag, chuva, semáforo), com o mesmo esqueleto visual.
- Placar e níveis com cara de **"carteirinha/brasão de raiz"** que a pessoa quer printar.
- Mesmas regras do canal: legenda palavra a palavra, "MinhaMoto" na legenda sempre em azul claro, tudo dentro da área segura do Reels, 9:16.

**Primeira entrega pro Léo:** 2 ou 3 direções de estética em quadros parados (vinheta, tela de pergunta, revelação com tirada, placar). Ele escolhe uma; só depois disso vem o roteiro do episódio 1 e o vídeo.

## 8. Ordem de trabalho
1. Estética: 2–3 direções em quadros parados → OK do Léo.
2. Banco da Edição Quebrada/Motoboy (rascunho) → conferência do Léo/Davi.
3. Nome do nível máximo → Léo escolhe.
4. Roteiro do episódio 1 (5 perguntas, tiradas, placar, fecho, isca) → OK.
5. Vídeo do episódio 1 → revisão crítica → Léo.
6. Aprovado vira molde; os próximos episódios saem em série, um por vez até o Léo liberar lote.
