# Design MinhaMoto — a régua do Léo

> **Todo agente (pauteiro, roteirista, designer, revisor, publicador) lê este arquivo ANTES de trabalhar.** Aqui fica tudo que o Léo já aprovou ou reprovou em conteúdo audiovisual: vídeo, carrossel, story, legenda. Quem alimenta é o Claude, a cada feedback do Léo, sem ele precisar pedir. Em caso de conflito com o MANUAL, vale este arquivo (é mais recente e é o gosto do dono).
>
> **Regra de prioridade:** quando o Léo falou uma coisa num dia e depois outra sobre o mesmo assunto, vale SEMPRE a mais recente. As regras antigas que foram substituídas ficam marcadas com ~~riscado~~ e "→ substituída em DD/MM" só como histórico.
>
> Formato de cada regra: **REGRA** · ❌ errado (o que já aconteceu) · ✅ certo · data.

---


## ★ CONSTITUIÇÃO DO ESTÚDIO (questionário do Léo, 24/11) — vale acima de tudo abaixo, menos regra mais nova
**Bloco 1 · voz, público e gosto**
- **Público:** os 4 ao mesmo tempo: motoboy/entregador, quem vai trabalhar de moto, motociclista de hobby/fim de semana e iniciante. Cada peça escolhe UM deles e fala com ele (não misturar públicos na mesma peça). · 24/11
- **Tom:** todos valem e são bem-vindos pra criar e testar (mecânico parceiro, especialista, zoeira, premium). Variar entre peças; cada peça com um tom só. · 24/11
- **Gíria de motociclista:** à vontade. · 24/11
- **Humor:** sim. **Palavrão: nunca.** · 24/11
- **Ângulo de venda:** revezar tudo (medo de prejuízo, economia, controle, orgulho da moto). Um ângulo por peça. · 24/11
- **Texto por card:** pouco (nível 2 de 5): a frase de impacto + no máximo uma linha de apoio. · 24/11
- **Estética:** escuro premium (atual), claro limpo e foto real de moto em destaque. ❌ Não usar o "gritante estilo TikTok". · 24/11
- **Foto de moto:** pode gerar com IA desde que NÃO pareça IA (revisar mão, roda, raio, guidão, placa, reflexo; na dúvida, não usa). · 24/11
- **Pessoa em cena:** por enquanto ninguém; ator UGC só mais pra frente, com OK dele. · 24/11
- **Objetivo do orgânico:** alcance / viralizar. A peça é julgada por "isso para o dedo e faz compartilhar?". · 24/11
- **Preço: NUNCA dizer que é por mês.** Nada de "/mês", "mensal", "por mês". ✅ "por R$19,90". · ❌ CM01 r3 saiu com "R$19,90/mês" mesmo com a regra de 16/11 (erro repetido) · 24/11
- **O que mais irrita o Léo (prioridade da revisão):** visual sem graça, copy fraca, demora e REPETIR ERRO JÁ CORRIGIDO. Antes de entregar, o revisor roda `grep` deste arquivo contra a peça (preço, telas, termos proibidos). · 24/11
- **Dúvida entre dois caminhos:** perguntar pro Léo antes (múltipla escolha, rápido), sem parar o resto do trabalho. · 24/11
- **Telas do app = as do iPhone (iOS 1.0, build 33).** Usar só `agencia/designer/assets/telas-app/ios-1.0/` e o que já está guardado no repo. Não gerar tela, não recortar tela de vídeo. · 24/11

**Bloco 2 · carrossel e post**
- **Capa:** pergunta/teste, número/lista, opinião forte e custo/dinheiro. ("Erro comum" ele não marcou: usar pouco.) · 24/11
- **Tipos de carrossel:** testar todos (dica, mito x verdade, lista, caso real, meme/humor, comparação de custo, tutorial do app e o que mais funcionar). · 24/11
- **Quantidade de cards:** o que o assunto pedir (sem encher). · 24/11
- **Tela do app: só em 1 ou 2 cards, perto do fim.** O resto do carrossel é conteúdo (texto, foto, grafismo). · 24/11
- ~~**Como a tela entra:** misturar celular (mockup) e card solto flutuando.~~ → substituída em 26/11 (10h49): **o app só aparece como tela REAL inteira dentro do celular.** Nada de card solto/recorte flutuando, nada de notificação montada, nada de caixinha que imita o app ("esses cards que simulam o app, e não existem, me incomoda mt"). · 26/11
- **(26/11) Ícones fortes demais incomodam:** ícone é apoio, não protagonista. Nada de bloco de ícone grande e saturado, luz de painel gigante, ícone gritando no card; se entrar, pequeno, discreto, na cor do texto ou em linha fina. Quem carrega o card é a foto real e a frase. · 26/11
- **(26/11, 15h02) Visual novo do app (1.0.2) é o único que vale:** o app trocou a estética inteira (Saúde da moto com medidor de %, Manutenção com a cena da estrada "Revisão da vez", Combustível novo, Moto, folhas de vidro). Telas antigas (`ios-1.0/`, raiz de `telas-app/` de 17/11) viraram material proibido. Usar só telas capturadas do código da 1.0.2 em diante (`telas-app/v1.0.2/`). · 26/11
- **(08/12, Léo) Tela do app sempre a MAIS ATUAL.** Antes de usar qualquer tela, conferir no GitHub (`carnuccicompany/minhamotooficial`, branch `main`, e as branches recentes) o último commit que mexe em tela/visual e comparar com a data das telas guardadas (`telas-app/v1.0.2/`, capturadas em 26/11). Se o app mudou depois, recapturar do código atual (`telas-app/_gerador-real`) antes de produzir; na dúvida, perguntar ao Léo/Davi se tem versão nova ainda não enviada. Conferido em 08/12: nenhuma mudança de tela no `main` desde 26/11, então `v1.0.2/` está em dia. · 08/12
- **(26/11, 15h) Fábrica de carrosséis (questionário do Léo):** foco agora é produção em massa e automática. Volume: **4 carrosséis novos por dia** (igual ao que sai). Aprovação: **o Léo aprova numa página no celular no começo**; depois de algumas semanas acertando o gosto dele, o que passar no revisor entra direto. Temas: **dica prática de manutenção, humor/identificação, mito × verdade e mostrar o app** (todos). Público: **misturar motoboy/quem trabalha de moto e moto de rolê/hobby** (metade pra cada). Primeiro passo: lote de 10 com revisor crítico; com os 15 aprovados (5 do lote 1 + 10) a fábrica tem a base. Pode copiar/moldar a estética dos carrosséis antigos do acervo. · 26/11
- **(26/11, 15h16) Variar o visual, nada de "PowerPoint de fundo azul":** alternar fundo branco, preto e azul entre as peças (e dentro da peça quando fizer sentido). Paleta: verde-limão + os 2 tons de azul do app. Muitos ângulos e subângulos, e muitas formas de ligar com o app (telas reais). · 26/11
- **(26/11, 15h16) Erro de design é inadmissível:** texto saindo do card, coisa mal centralizada, tela do app fora do mockup do celular, card mal feito. A ideia pode não agradar; erro de execução não pode existir. O revisor aponta UMA vez e vira regra; o designer aprende e nunca repete (lista em `agencia/estudio/ERROS-QUE-NAO-SE-REPETEM.md`, lida antes de todo lote). O revisor não deixa passar: se viu, corrige ou devolve. · 26/11
- **(26/11, 15h02) Git é trabalho do Claude, sem perguntar:** todo carrossel/peça nova ou mudança de regra → `git pull --rebase` e push na hora, sozinho. Se o push falhar, tenta de novo; se continuar travado, avisa. Nunca force-push. · 26/11
- **(26/11, 14h26) Sem preço nos carrosséis:** nada de "por R$19,90" (nem selo de preço) em card nenhum; o CTA é só baixar o app. · 26/11
- **(26/11) "Pensa no público que está vendo!"** O carrossel é pra motoboy/motociclista comum rolando o feed no celular, não pra designer: cara do mundo dele (foto real de moto de trabalho, rua, oficina, garagem, painel de verdade), frase do jeito que ele fala, informação que ele usa no dia seguinte. Menos cara de "app de tecnologia", menos enfeite. Lote 1 r5: "legais, bem feitos, mas não gostei deles em si" → alterar tudo nessa direção sem refazer do zero. · 26/11
- **Último card:** alternar entre CTA do app e "salva e manda pro amigo". · 24/11
- **Título da capa:** grande (nível 4 de 5): quase ocupa a tela, sem virar o "gritante TikTok". · 24/11
- **Números de mercado (preço de peça, retífica etc.):** pode, só com fonte checada (guardar o link na folha de revisão). · 24/11
- **Legenda:** média. **Hashtags:** 3 a 5. · 24/11
- **Volume:** 2 ou mais posts por dia no feed. · 24/11
- **Aprovação:** em lote de 5 de uma vez; ele marca os que passam. · 24/11
- **Vermelho/laranja: pode, SÓ em alerta/perigo** (luz de aviso, risco, prejuízo). Fora disso, azul + limão. · 24/11

**Bloco 3 · vídeo, Reels, stories e motion**
- **Voz:** dois tipos valem: sem voz (texto + música) e narração ElevenLabs (fluxo de 15/11). Voz gravada por eles: não. · 24/11
- **(25/11, 19h02) Dois tipos de motion no MinhaMoto:** (1) **com narração** (voz humana ou IA/ElevenLabs): o Claude escreve o roteiro inteiro (fala palavra por palavra + o que aparece em cada fala) → o Léo gera o áudio → o Claude monta o motion no tempo de cada palavra; (2) **sem voz**: no modelo do K6 (só vídeo + trilha original + efeitos). Cada pauta diz qual dos dois é. · 25/11
- **Duração orgânica:** testar as três faixas (7–15 s, 15–30 s, 30–60 s). · 24/11
- **Ritmo de corte:** médio (3 de 5). Nem lento estilo Apple, nem frenético. · 24/11
- **Primeiro segundo:** revezar (texto gancho gigante, movimento de impacto, imagem forte de moto). · 24/11
- ~~Música: entregar sempre DUAS versões (com trilha e sem música)~~ → substituída em 24/11 (tarde). ~~Entregar só SEM música; o Léo põe a música na hora de postar/anunciar~~ → substituída em 25/11 (18h55): **motion sai COM trilha original do Claude (`trilha.py`), como no K6.** Variar a trilha de vídeo pra vídeo (andamento, clima, instrumentos), sempre a mais legal possível e combinando com o app e com o vídeo; cortes no compasso. Efeitos sonoros continuam. · 25/11
- **Efeitos sonoros (whoosh, clique, notificação):** sim. · 24/11
- **Texto animado:** branco com a palavra-chave em limão. (O amarelo palavra-por-palavra fica só nos Corretores.) · 24/11
- **Vídeo do carrossel aprovado:** o mesmo conteúdo animado card a card. · 24/11
- **Vídeo de moto (B-roll):** IA pode, se não parecer IA. · 24/11
- **TikTok = Instagram:** o mesmo vídeo nos dois. · 24/11
- **Stories:** enquete/quiz, repost do post do dia, dica rápida e meme; 5 a 8 por dia. · 24/11

**Bloco 4 · criativo de venda e autonomia**
- **Criativo de venda MinhaMoto, formatos da 1ª rodada:** demonstração do app (motion das telas reais do iPhone), historinha da dor (quebrou na rua → o app teria avisado) e nativo TikTok/POV (parece post, não anúncio). · 24/11
- ~~**Teste grátis: o app NÃO tem; nunca citar.** · 24/11~~ → **30/11 (Léo): o app TEM teste de 7 dias com cartão. "Grátis", "teste" e "7 dias" em criativo só com OK do Léo (pergunta em D-20261130-trafego-2); até lá, não citar nem negar.** → **09/12 (Léo): LIBERADO "7 dias grátis" nos criativos de venda (anúncio), como nos vencedores do Davi ("7 dias grátis · Depois, apenas R$19,90 por mês pra deixar sua moto sempre em dia"). Carrossel orgânico continua sem preço.** → **17/12 (Davi, 1.0.9; registro do Shelby): quando a 1.0.9 chegar na loja o teste cai de 7 para 3 dias e "assinar" cobra na hora. A partir desse dia, "7 dias grátis" em qualquer criativo ou CTA é promessa falsa: sai do ar e volta com "3 dias grátis". ~~Até a 1.0.9 estar na loja, vale a liberação de 09/12 (7 dias).~~ **A 1.0.9 está na App Store desde 18/12 (Shelby, 21/12): a liberação de 7 dias acabou; nenhuma peça sobe com "7 dias grátis" e os 5 estilos aprovados só voltam a subir com o cartão refeito e o OK do Léo no texto (D-20261221-cria-2).** Toda peça nova com prazo longo de vida (Reels, vídeo de estilo) deve nascer com o CTA fácil de trocar (cartão da oferta separado do resto).** ⚠️ OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, quando a 1.0.9 chegou na App Store): "3 dias" só com o OK do Léo no texto (D-20261217-produto-3).
- 🚨 **31/12 (Shelby, parecer de promessa; fonte: `demandas/entregas/D-20261228-dados-3.md` l.22, `estudio/motores/estilos_mm/mm.py:392-397`):** F4-1 "Leve isso pra oficina" e F2-1 "Acendeu no painel" estão no ar desde 28/12 (sem registro de quem ligou e de qual cartão), e o cartão desses 5 estilos ainda desenha "7 dias grátis"; o cartão B ("Experimente o MinhaMoto Pro", sem prazo, sem preço, só F2-1 renderizado, guardado em `estudio/pecas/CARTAO-B-PREPARO/`) **ainda não tem o OK do Léo na peça**. Vale a regra acima: se o cartão no ar diz "7 dias", é promessa falsa desde 18/12 (CDC art. 37; regra da Meta) e sai do ar. Pausar e subir peça é do Léo; pergunta com relógio no recado de 01/01 (064, D1 do fechamento de 31/12). Nenhuma peça nova sobe com "7 dias" nem com "3 dias" sem o OK do Léo no texto.
- **(08/12, Léo) CTA do lote ESTILOS-MM-Leo:** segue o molde dos vencedores do Davi (logo → "Baixe agora" → cartão da oferta → selos das lojas mais embaixo), mas **sem "por mês"**. O cartão diz "7 dias grátis" + "Depois, apenas R$ 19,90" (a liberação de 09/12 acima cita o texto antigo do Davi com "por mês"; no criativo novo o "por mês" NÃO entra: decisão do Léo no chat do estúdio e regra da constituição). ❌ o CTA dos vídeos antigos dizia "R$ 19,90 por mês". Tudo dentro de y 300–1500 (nos antigos os selos ficavam no rodapé, cortado no feed). · 08/12 ⚠️ **OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, quando a 1.0.9 chegou na App Store, decisoes.md): prazo não vai pra peça nem resposta sem OK do Léo (D-20261217-produto-3).**
- **(08/12, Léo) Estilos novos são feitos do zero:** não reaproveitar cena nem visual dos vídeos 3D do Davi; eles servem de referência de estrutura (gancho em movimento, legenda palavra a palavra, app só depois de entregar valor, CTA), não de imagem. Narração: o Claude gera sozinho no ElevenLabs, com a voz que julgar melhor. · 08/12
- **(10/12, Léo) Gancho com pergunta "responde rápido" ganha pausa real:** depois da pergunta, 3 s sem voz com um cronômetro 3-2-1 grande na tela, para a pessoa tentar responder; só depois o vídeo segue. · 10/12
- **(10/12, Léo) Nada de elemento sem sentido óbvio na tela:** em antes x depois, não deixar uma metade com algo abstrato "esperando" (moto dormindo, celular com cadeado) que só depois vira o app; quem assiste não entende. Cada cena usa o quadro inteiro e a virada pro app é uma transição clara. · ❌ 10/12: R1-1 com a metade de baixo "dormindo" nas falas 1–2
- **(10/12, Léo) "Rodando no chute" não:** termo ruim, não usar. No lugar: "rodando na sorte". · 10/12
- **(10/12, Léo) Mostrar os dois lados do app:** o que PRECISA ser feito (o que trocar e quando, antes de dar problema) e o que JÁ foi feito (histórico com data, km e valor). Só histórico deixa o criativo fraco. "Vale mais" só junto do motivo: você prova tudo e vende mais rápido. · 10/12
- **(10/12, Léo) Telas do app sempre as oficiais mais novas:** antes de montar, conferir no repositório do app se houve mudança visual depois da última captura; o mockup do celular tem que ficar perfeito. · 10/12
- **(10/12, Léo) Criativo aprovado vira família:** nome F<família>-<variação> (o 1º aprovado é F1-1). As variações saem da família (F1-2, F1-3…). Índice em `estudio/pecas/ESTILOS-MM-Leo/FAMILIAS.md`. · 10/12
- **(10/12, Léo) Quiz do MinhaMoto é Reels/TikTok, não anúncio:** a peça 5 (quiz) vai pro orgânico e vira série (20 a 30 episódios), com a marca MinhaMoto clara no topo. Fatos de cada pergunta conferidos no plano de manutenção do app. · 10/12
- **(10/12, Léo) Estética fixa da série Quiz do MinhaMoto:** título "Quiz do MinhaMoto" elegante no topo, com a moto do logo ACIMA do texto (não ao lado); sem selo de número de episódio ("#1"); sem painel/pódio de A-B-C no palco (as opções vivem só no telão); embaixo do telão é palco de verdade, com o apresentador como protagonista; apresentador de capacete, bem acabado, com o logo MinhaMoto visível na camiseta. Todo episódio mantém essa mesma estética. · 10/12
- **(10/12, Léo) "Baixe" nunca solto:** a fala do CTA sempre diz o que baixar ("Baixe agora o MinhaMoto…"), e antes dela o vídeo já apresentou o MinhaMoto como app ("no app MinhaMoto" + tela real). O cartão do CTA entra junto com a palavra "Baixe", não depois. · 10/12
- **(11/12, Léo) Situação realista, não exagerada:** a dor tem que ser crível pro motoqueiro. Orçamento/nota com 3 a 4 itens a mais (ele foi trocar uma coisa e saiu com mais algumas sem saber se precisava), nunca uma lista de 10+. · 11/12
- **(11/12, Léo) Mostrar que é a moto DELE:** quando o app aparece, deixar claro que tudo é do modelo/ano cadastrado (garagem com a moto, nome do modelo na tela), não só "o app mostra o óleo". · 11/12
- **(11/12, Léo) Mini-apresentação do app:** nos criativos de solução, mostrar rápido o que o MinhaMoto faz (cadastra a moto; acompanha cada componente de troca/lubrificação/revisão e quando fazer; peças específicas da moto; histórico de tudo), com as telas reais, pra não ficar raso. Isso deixa o vídeo mais longo, e tudo bem (~35 s). · 11/12
- **(11/12, Léo) Explicar o porquê do app:** ao falar da manutenção, dizer que o app mostra o que fazer **com base na quilometragem da moto** (não só "mostra os componentes"). E mostrar a tela de **Saúde** (porcentagem de como a moto está) antes da Manutenção: é ela que dá a dimensão de "o app me mostra sempre o que preciso". · 11/12
- **(11/12, Léo) Fechamento de benefício, não de ação:** terminar a parte do app com o ganho concreto (chega sabendo o que trocar, não gasta à toa, evita prejuízo trocando na hora certa), não com uma ação genérica ("mostra a tela e paga"). · 11/12
- **(11/12, Léo) Gancho sem bordão vago:** nada de "dá uma olhada geral"; o gancho diz a dor direto (ex.: "Nunca mais chegue na oficina sem saber exatamente o que precisa fazer") e o começo precisa de impacto visual forte pra prender. · 11/12
- **(10/12, Léo) "MinhaMoto" na legenda sempre em azul** (azul claro oficial), nunca em limão. Limão segue para as outras palavras-chave. · 10/12
- **(10/12, Léo) Balão de fala sem bolinhas:** bolinhas só no balão de pensamento, saindo da cabeça. Caixa de texto/balão de fala limpo, com rabicho. · ❌ 10/12: R1-2 com bolinhas nos balões
- **(10/12, Léo) Todo criativo de dor mostra 3 coisas:** o problema, como o app resolve na hora e como o app ajuda a EVITAR que aconteça (trocas, lubrificação, revisão no tempo certo). Vídeo curto demais não convence. · 10/12
- **(10/12, Léo) Luz/ícone do painel tem que ser inconfundível e nomeado na fala** (ex.: "a luz da injeção"); gancho próximo da rotina de quem anda de moto (voltando do trampo, no corredor). · ❌ 10/12: R1-2 com luz que parecia de combustível
- **Duração do criativo de venda:** testar 15–30 s e 30–45 s. · 24/11
- **Economia em reais:** pode prometer, só com base checada (fonte guardada na folha). · 24/11
- **Comparação:** pode comparar com caderninho, planilha, "lembrar de cabeça"; **nunca citar outro app**. · 24/11
- **Rodada de teste:** 6 criativos por produto. · 24/11
- **Autonomia (sem perguntar):** escolher ângulo, copy e visual; fazer variações de peça aprovada; gerar foto/vídeo de moto com IA (se não parecer IA); escrever as legendas finais. Continua precisando de OK: publicar, agendar, subir anúncio, gastar, pessoa real, código do app. · 24/11
- ~~Entregar direto na pasta do PC sem perguntar~~ → substituída em 24/11 (14h11): **NADA vai pra pasta do PC do Léo sem ele aprovar a peça E dizer que pode salvar.** Peça pronta é mostrada no chat (arquivo + folha); só depois do "aprovado, pode salvar" vai pro PC. **Nunca salvar peça na pasta de documentos dele (6 FIGURES etc.): peça aprovada vai pra outro lugar** (onde: perguntar ao Léo na 1ª aprovação; até lá, entrega pelo chat). Exceção: cortes de trabalho podem ser criados SÓ em `Corretores\Criativos prontos\ESTUDIO 23-11\_trabalho\`. O que já estava salvo antes da regra (pilotos EST5-A/EST2-A/EST4-A e _trabalho) fica lá. · 24/11
- **Aviso no celular:** quando um lote fica pronto pra aprovar E quando precisa de decisão dele. Rotina não notifica. · 24/11

**★ REFERÊNCIA DE MOTION APROVADA (25/11, 18h48): "K6 - Corretores - Só motion"** — o Léo: "ficou muito top… aprovei muita coisa que tá nesse vídeo, é pra se basear nos outros do MinhaMoto e em outros vídeos no geral". Arquivo: PC `Corretores\Criativos prontos\TESTES 2\`; motor: `agencia/estudio/motores/corretores/motion_v1.py` + `trilha.py`. O que copiar (trocando as cores dos Corretores pelas do MinhaMoto: escuro premium/claro limpo, azul + limão, vermelho só em alerta):
- **Roteiro em 7 atos, ~29 s, sem voz:** gancho que chama o público e traz a dor (0–2,4 s) → a dor acontecendo (2,4–7,2) → virada curta em palavras grandes (7,2–9,6) → revelação do produto com impacto (9,6–12) → 4 provas reais, 2,4 s cada (12–21,6) → frase de fechamento sobre cena real (21,6–24) → CTA com botão tocado (24–28,8). · 25/11
- **Cortes no compasso da música** (100 BPM = um corte a cada 2,4 s); cada ato começa num tempo forte. · 25/11
- **Gancho em "pílulas de manchete":** 3 linhas curtas, cada uma numa pílula de cor diferente, entrando alternadas pela esquerda/direita; a última (a dor) na cor de alerta, com uma tremidinha. Embaixo da tela, sobre cena real de pessoa. · 25/11
- **A dor como notificação de celular:** cartões brancos "Cliente / agora" chegando de cima, um por tempo, o mais novo em cima, empilhando (4 no máx.). Pro MinhaMoto: alertas da moto ("Troca de óleo vencida", "Revisão em 200 km"…), sempre com tela/texto real do app. · 25/11
- **Virada palavra por batida:** fundo da cena desfocado e escuro, uma palavra gigante por tempo ("Nunca / mais / trave."), a última na cor de destaque com sublinhado que se desenha; subida de som antes do impacto. · 25/11
- **Revelação:** o produto entra girando de leve e assentando com mola, partículas, impacto grave na música; uma pílula curta embaixo. · 25/11
- **Provas reais em carrossel:** a peça real (página do material / tela real do app) entra deslizando da direita e sai pra esquerda, girando de leve; legenda em pílula branca no alto com ícone colorido + contador pequeno ("1 de +120"); marca-texto amarelo translúcido passando no título. · 25/11
- **CTA:** título em 2 linhas no alto, produto no meio, botão grande que recebe o toque (mão PNG, onda, partículas) e uma linha de instrução acima do botão (nunca embaixo, onde a mão cobre). · 25/11
- **Som:** efeitos (pop em cada entrada, whoosh em cada troca) + trilha original com batida desde o 1º segundo (gancho sem batida ficou fraco: corrigido). ✅ (18h55) Pro MinhaMoto também: COM trilha minha, diversificada por vídeo. · 25/11

**Criativo de venda: regras da revisão independente (24/11, VENDA-MM-R1)**
1. **Saída do destaque sem fantasma:** o card ampliado volta para a escala e posição da linha real antes de sumir (ou corte seco). Nunca esmaecer por cima da tela rolada. Trava no `render_check.py`. · ❌ VENDA-MM-R1: texto duplicado em V1, V2 (3×), V3, V4, V6.
2. **Lote de venda = 6 visuais diferentes:** no máximo 2 peças no mesmo template de fundo; nenhum recorte de tela repetido em mais de 2 peças; cada peça usa pelo menos uma tela que as outras não usam.
3. **Historinha da dor tem moto na tela:** cena de dor com foto ou vídeo real de moto (IA que não pareça IA). Proibido contar a dor só com ícone de linha em fundo liso.
4. **Ícone tem que ser o objeto certo** (guincho ≠ caminhão-baú; partida de moto ≠ botão power de eletrônico; gota de óleo não começa azul).
5. **Foto de fundo:** nítida, clara (luminância média da área da moto > 90/255), em 9:16 de verdade, sem desfoque que a deixe ilegível, e coerente com o texto (domingo de sol ≠ garagem subterrânea escura).
6. **A tela prova a frase:** se o texto diz "vence/avisa", a tela mostra o vencido ou o aviso, não "sem histórico". Peça de orgulho não destaca pendência ("itens em atenção", "item(ns) vencido(s)").
7. **Número em R$:** fonte de veículo sério ou cotação própria com print; o valor tem que ser do serviço que a frase cita (troca = óleo + filtro + mão de obra); rodapé descreve o número exatamente ("até", "faixa"; nunca "média" para um teto); nenhum número pode contradizer o que o próprio app mostra em outra peça (óleo R$ 60 × Histórico R$ 120).
8. **Telas do app com a barra de abas do iPhone**, também na rolagem (colar a barra flutuante do PNG estático da mesma rota).
9. **1º segundo de anúncio:** movimento + o elemento mais forte da peça. Proibido abrir com o celular já parado e pergunta genérica.
10. **Ganchos e CTAs proibidos (clichê):** "Ninguém te conta…", "vale mais que…", "como ela merece", "em boas mãos". Não misturar "te" com "você".
11. **Causa crível para motociclista:** a história técnica tem que fazer sentido para quem entende de moto (vela 300 km vencida não apaga moto).
12. **CTA de anúncio:** 3,5–4 s, sem trecho parado > 1,5 s; nenhum quadro vazio em transição (próximo elemento entra antes do anterior sumir).
13. ~~Duas versões de áudio sempre~~ → substituída em 24/11: só sem música (decisão do Léo). SFX: banco real em vez de sintetizado; ouvir com fone antes de entregar.
14. **Quebra de linha:** nunca terminar linha em preposição ("com /") nem partir nome de peça ("vela / de ignição").

- **Ângulo reprovado: "quanto custa a revisão" (CM03, R$166 → R$1.418).** O Léo não gostou do ângulo de valor de revisão; criativo cancelado. Não repetir esse ângulo. · 24/11
- **Número em R$ de consequência (ex.: peça que estraga):** usar o preço base da PEÇA NOVA de fonte séria (loja/fabricante/concessionária), não "retífica" de blog. · 24/11
- **Copy sugerida pelo revisor passa pela mesma régua** (grep de imperativo de tu, título até 6 palavras + 1 linha de apoio). ❌ "Adivinha em qual km…" sugerido pelo revisor. · 24/11

15. **A foto prova o texto, como a tela** (ex.: "corrente seca" sobre corrente limpa ❌; "riscou o disco" sobre disco intacto ❌). · 24/11
16. **A moto da foto é a do público da peça** (motoboy = moto de trabalho, não custom cromada) e é a mesma do começo ao fim quando o texto fala "dela". · 24/11
17. **Painel só em km/h.** · 24/11
18. **Nenhuma foto repetida entre peças do mesmo lote.** · 24/11
19. **Um tratamento de cor por peça.** · 24/11
20. **Rodapé de preço descreve só o que a fonte mostra** (nada de "original" se a página não diz). · 24/11

**Regras de equipe (texto do Léo, 24/11): valem pra todo agente de marketing**
- **UM DE CADA VEZ, PARTE POR PARTE (25/11, vale pra TUDO: carrossel, vídeo, criativo, story, MinhaMoto e Corretores).** Nada de lote. Faz-se UMA peça com o Léo, mostrando cada parte (roteiro → quadros-chave/primeiro frame → montagem → som → final) e só segue pra próxima parte com o OK dele. Só depois da peça aprovada inteira vem a próxima, usando a aprovada como referência. ~~Aprovação em lote de 5 / rodada de 6 sem ele ver antes~~ → substituída em 25/11. · 25/11
- **O Léo ODEIA repetir orientação que já deu.** Antes de criar, todo agente lê esta constituição + o arquivo de design do produto inteiro; antes de entregar, o revisor confere a peça linha a linha contra as regras (preço, telas, termos proibidos, placar de erros). Peça que repete erro já registrado não sai. · 24/11
- **O Léo ODEIA quando buga e o Claude repete o que ele já disse que está errado.** Se uma correção dele não "pegou", parar, achar a causa (código, asset, regra mal escrita) e consertar na origem antes de reentregar. Nunca reentregar a mesma coisa com outra cara. · 24/11
- **Toda alteração, a equipe inteira fica sabendo.** Toda correção vira regra aqui (ou no DESIGN-CORRETORES.md) na hora, com data; todo briefing de agente (estúdio, roteirista, designer, revisor, publicador, diretores) começa com "leia DESIGN-MINHAMOTO.md (constituição) e DESIGN-CORRETORES.md". Os agentes têm que estar a par de tudo e agir com inteligência, não no automático. · 24/11
- **Nível máximo antes de chegar no Léo (24/11):** ele quer ver o que o estúdio entrega SOZINHO, sem precisar dar palpite; ele só lapida. Toda entrega passa por revisão dupla: (1) o autor revisa quadro a quadro contra esta constituição; (2) um revisor independente, que não fez a peça, revisa de novo com olhar de "o Léo vai ficar puto com isso?". Peça fraca ou com erro volta e é refeita, não vai "pra ele ver". Entrega organizada: página de aprovação por lote + arquivos em qualidade cheia no chat + notificação no celular. · 24/11
- **Pesquisa de mercado constante:** antes de cada lote de pautas, rodar o radar (skill radar-30-dias: o que está viralizando no nicho moto e no geral, memes do momento, concorrentes, reclamações) e usar isso nas ideias. A pauta cita de onde veio a ideia. · 24/11

---

## 0. Antes de 17/11 (feedbacks de 15 e 16/11)
- **Referência de estética do acervo dele:** carrosséis clean, minimalistas, "aparência Apple muito foda", tipo institucional. O novo tem que estar nesse nível ou acima. · 15/11
- **Gosto geral:** fonte estilo Apple (→ hoje: Poppins, 18/11), tudo em azul (→ hoje: azuis oficiais + toque limão, 18/11), menos texto na tela, mais interativo, "as coisas popam". · 17/11 (pedido em outro projeto, mesmo gosto)
- **AG01 (1º carrossel da agência, template "produto"):** ❌ copy ruim (headline e textos dos cards) · ❌ fundo azul-claro pastel "xoxo", essa estética já existe demais no acervo, não quer todos os posts assim; quer "tchan" · ✅ **sombra do celular aprovada** · ✅ **prints reais do app aprovados** — esses dois ficam em todos os estilos. · 16/11
- **Variedade:** não quer todos os posts com a mesma cara; explorar dark premium, foto com tipografia gigante e fundos claros. · 16/11
- **Preço:** pode (às vezes é melhor) citar no final do vídeo, junto do CTA: "por R$19,90", sem "por mês". Não em todos. Nunca "vitalício" (oferta antiga). · 16/11
  - Reforçado pelo Léo em 24/11: em anúncio, post e vídeo PODE citar "R$19,90"; só NÃO pode dizer "por mês". Exceção que não é dele, é da Apple (diretriz 2.3.14, 16/10/2026): as imagens e vídeos promocionais DENTRO da App Store (topo da página e resultado de busca) não podem ter preço nenhum. · 24/11
- **Material proibido:** filmagens antigas na moto e vídeos/telas antigos do app (app e oferta antigos). · 16/11
- **Todo carrossel aprovado vira também vídeo.** · 16/11
- **Narração (quando o vídeo tiver voz):** fluxo aprovado em 15/11 → (1) roteirista escreve o texto da fala por cena, 20–30s, com pausas/ênfases marcadas, pronto pra colar no ElevenLabs; (2) Léo gera o áudio no ElevenLabs e manda o MP3 (ou, se ele passar a chave da API, gera automático); (3) tratar o áudio: volume padrão Reels/TikTok, compressão, EQ pra voz presente, tirar "s" estourado, redução de ruído se precisar; (4) motion sincronizado com a voz (texto entra quando a palavra é falada, transição na pausa); (5) legenda palavra por palavra no tempo da voz; (6) música por baixo, abaixando sozinha quando a voz entra. · 15/11
- **Música:** escolhida pelo clima do vídeo e do app, **sem direito autoral** (ex.: Pixabay Music); se for rodar muito tráfego pago, considerar biblioteca paga com licença. No TikTok o Léo posta com batida em alta sem letra. · 15–16/11
- ~~Fonte SF Pro / Inter / Geist pra estética Apple~~ → substituída: Poppins (18/11). · 15/11
- **TikTok:** carrossel/imagem tem que aparecer inteiro, sem corte pela legenda. · 17/11
- **Legendas:** sempre pensando em viralizar, CTA imperativo "📲 Baixe agora o MinhaMoto na App Store e no Google Play."; IG = FB, TikTok diferente (gancho sozinho na 1ª linha). · 15–17/11
- **Motion de carrossel (conversa "MOTION DE CARROSSEL", 15/11):** recriar cada slide em camadas e animar cada elemento (texto entrando com blur, transição suave, zoom leve, estética Apple); legenda palavra por palavra; música sem direito autoral que combine com o app. · 15/11

## 1. Marca e cor
- **Só os azuis oficiais do MinhaMoto** (tirados do tema do app: azul claro e azul escuro). Não inventar cor. · ❌ amarelo #FFD400 da direção A, "tom de amarelo não tá legal" · ✅ azul da marca · 18/11
- **(09/12) Verde-limão agora é a COR SECUNDÁRIA oficial: `#C9F03D`** (medido nas telas da Google Play). Azul de fundo das peças da loja: `#1F6FEA`. Referência visual = as 8 capturas da página da Google Play (play.google.com/store/apps/details?id=com.carnuccicompany.minhamoto): fundo azul, título branco com a parte-chave em limão, arco/traço limão atrás do celular, telas do app no modo escuro. · 09/12
- ~~**Verde-limão só em detalhe pequeno** (palavra-chave, selo, ícone, sublinhado) pra dar o toque de marca. Nunca fundo. · 18/11~~ (substituído em 09/12: limão virou cor secundária; continua sem ser fundo de peça inteira até o Léo dizer o contrário)
- **Logo com o guidão pra DIREITA.** Só `agencia/designer/assets/icon.png` / `simbolo-branco.svg`. · ❌ logo espelhada · 17/11

## 2. Tipografia
- **Poppins** (ou estilo fonte Apple / SF). Títulos 700/800. · ❌ Plus Jakarta Sans ("parece Arial, simplona") · ❌ Montserrat/Anton em caixa-alta ("horrível") · 17–18/11
- **Nunca tudo em maiúscula.** Frase normal. · 17/11
- **Quebra de linha bonita e equilibrada.** · ❌ "Sua moto tá em dia?" ⏎ "Prove." com P maiúsculo solto: "esteticamente não tá legal de ler, falta um tchan" · 18/11
- Sem grifo/marca-texto como muleta. · 17/11

## 3. Texto (copy)
- **Tom premium/aspiracional**, português impecável, sem gíria. Ex.: "Controle total da sua moto. Na palma da mão." · ❌ linguagem informal demais com palavras fracas · 18/11
- **Sempre "você", nunca "tu"** nem imperativo de tu (Salva, Manda, Desliza, Confere, Faz). ✅ Salve, Mande, Deslize, Confira, Faça. · 17/11
- **CTA forte e elegante.** · ❌ "Nunca mais 'sei lá'" ("horrível") · 18/11
- ✅ Aprovado: a copy do vídeo B2 ("Sua moto tá em dia? Veja em 30 segundos" → "Responda o que você lembra" → "E veja o plano da sua moto" → "No seu modelo. No seu km."). · 18/11
- Gancho é tudo: tem que segurar nos primeiros 1–2s. Ganchos válidos: dor de dinheiro, organização/controle, segurança, status/cuidado. O pauteiro varia ângulo e público. · 17–18/11
- Nada de dado inventado. Preço só "por R$19,90". · 17/11

## 4. Mockup do celular
- **Um mockup só, idêntico em todas as cenas e em todas as peças.** · ❌ B2: algumas cenas com Dynamic Island e outras sem ("uma loucura, um absurdo") · 18/11
- **Status bar perfeita**: sinal, Wi‑Fi e bateria nítidos e proporcionais, estilo iOS real. · ❌ ícones bugados/deformados ("nunca mais você vai me entregar um bagulho assim bugado") · 18/11
- **Nada colidindo com o topo**: alça de pop-up/sheet nunca colada na status bar; sheet abre como no iOS (fundo escurecido, abaixo da barra). · ❌ B2 "Alta prioridade" com barra em cima · 18/11
- ✅ **Entrada aprovada (usar em todo vídeo)**: celular entra suave meio de lado, assenta centralizado e dá um zoomzinho. · 18/11
- ✅ **Rolagem suave da tela pra baixo** mostrando o app em uso — usar muito. Pode simular toques (dedo/ripple). · 18/11
- Mockup nítido, bem enquadrado, com sombra/profundidade; app nunca borrado nem cortado. · 17/11

## 5. Telas do app
- **Telas cheias e bonitas.** · ❌ telas simples, barra de 0% e 6%, "moto de demonstração", quase tudo "sem histórico" · 18/11
- ✅ Uma moto simulada real (ex.: Honda CG 160 Titan 2022), com as 5 situações aparecendo — em dia, vencido, atenção, acompanhamento e sem histórico — mas a maioria em dia; mostrar o máximo do app (saúde, plano, histórico, notificações, marcos). · 18/11
- Nunca "Moto de demonstração". · 18/11
- Só telas do código mais novo do app (nunca gravação/print antigo). · 17/11
- **(09/12) Posts antigos com tela velha vão ser refeitos:** o Léo vai listar quais posts publicados (perfil antigo e repostes no @minhamoto_app) têm telas antigas; eles serão arquivados/apagados e repostados com as telas novas (as da Google Play) e o limão `#C9F03D`. Telas antigas e novas misturadas no feed = incoerência. · 09/12
- Encaixe perfeito na tela do mockup, sem cortar nada. · 18/11

## 6. Layout
- **Botões App Store / Google Play mais pra baixo**, separados do bloco do CTA. · ❌ grudados no selo de preço · 18/11
- Nunca vazio: sempre imagem, movimento ou elemento visual. · 17/11
- ~~Zona segura 9:16 (TikTok/Reels/Shorts/Stories): texto entre x 140–940 e y 150–1500.~~ → substituída em 08/12 (abaixo). · 17/11
- **(08/12, Léo) Criativo de vídeo nasce 9:16 com o conteúdo no tamanho do feed (mesma regra dos Corretores).** O mesmo arquivo vai pra Reels, feed e Stories e não pode ter nada importante cortado em nenhum deles. Tela 1080×1920; o feed corta pro miolo 4:5 (1080×1350, y 285–1635) e o Reels/Stories cobrem o alto e o rodapé. Então **tudo o que importa (texto, celular/tela do app, botão de CTA, selos das lojas, logo) fica entre y 300 e 1500 e x 90–990 (texto x 140–940)**. Fora disso só fundo, B-roll, partículas e cor sangrando até a borda. Antes de entregar: folha com os 3 recortes (9:16 com a máscara do Reels/Stories, 4:5 do feed e 1:1) provando que nada some. · 08/12

## 7. Estilos ativos (os dois seguem)
- **A · Nativo/Rua** ✅: foto real com blur no fundo, palavras popando na tela (aprovado). · 18/11
- **B · Premium produto** ✅: fundo navy com luzes azuis (aprovado), celular girando suave. · 18/11
- Os dois coexistem e se alternam na fila. Cada **linha** de conteúdo tem esqueleto e estética próprios (MANUAL §3 "Produção em LINHAS"). · 18/11
- ✅ Stories das duas direções aprovados (só ajustar cor/fonte). · 18/11

## 8. Formatos
- TikTok, Reels, Shorts e stories: sempre 9:16. Carrossel 4:5 só no feed IG/FB; a versão TikTok é 9:16 com rodapé livre pra legenda e celular maior. · 17/11
- YouTube = canal só de Shorts. · 17/11

## 9. Revisão (o revisor responde por isto)
- Erro que chega no Léo = falha do revisor. Toda falha vira regra aqui e, se der, check no script `agencia/designer/revisar_video.py`.
- Revisor revisa em 3 etapas: pauta → roteiro → peça pronta. Só entrega o que tiver nota 9+ em todos os critérios e passar na pergunta "o Léo aprovaria sem comentar nada?".

### Placar de erros que escaparam do revisor
| Data | Peça | Erro que o Léo pegou | Regra/trava criada |
|---|---|---|---|
| 17/11 | Lote piloto | tudo reprovado (hook, fonte, mockup, vazio) | seções 2, 3, 4, 6 |
| 17/11 | ST04 | grifo e fonte ruins, aprovado pelo revisor | sem grifo; régua = gosto do Léo |
| 18/11 | Direção v2 A1/A2 | status bar bugada, amarelo, CTA fraco, telas 0%/6% | seções 1, 3, 4, 5 |
| 18/11 | Direção v2 B2 | mockup com/sem Dynamic Island + barra no topo; "moto de demonstração" | seção 4 + check automático do topo do celular |

## 23/11/2026: lapidação do carrossel orgânico (CM01 "luzes do painel", rodada 1)
- ✅ **Aprovado:** cores (navy + luz azul), verde-limão na quantidade certa (traço e "Deslize →"), selos das lojas embaixo do CTA. Fonte Poppins "um pouco melhor", mas **dá pra ficar mais foda**: buscar hierarquia mais forte (tamanho, peso, alinhamento), não só centralizar tudo. · 23/11
- **Copy é o ponto mais fraco.** ❌ CM01: "texto muito ruim, tem que melhorar muito". Título tem que ter gancho e ritmo de anúncio caro; nada de frase óbvia/genérica ("Não dá pra esperar.", "Espere antes de mexer."). · 23/11
- **Não encher o carrossel de recorte de card do app** (o quadrado com "O que significa / O que fazer"). ❌ CM01: 4 cards seguidos iguais, com card do app grandão. ✅ Usar mais **o celular no mockup**, e **variar**: às vezes o card do app grande, às vezes o mockup, em posições diferentes. · 23/11
- **Celular não precisa aparecer inteiro e centralizado.** ✅ Pode ficar maior, mais pra esquerda (ou direita), saindo do quadro, com o texto do outro lado. Variar a posição do mockup e do texto de card pra card. (Isto atualiza o "celular reto e centralizado" de 17/11 e o "celular inteiro" do estaticos.py.) · 23/11
- **Card do app tem que dar vontade de ler.** ❌ CM01: rótulo e texto no mesmo tom, nada salta. ✅ Mostrar só o trecho que importa, maior, com destaque claro do que é o principal (ex.: puxar o trecho pra fora do celular, ampliado). · 23/11
- **Tela do app no mockup: perfeita, sempre.** "Não quero ter que reclamar e pedir pra refazer." Nítida, encaixada, sem corte errado, sem nada colidindo. · 23/11
- **Ícone do app no card final:** ❌ CM01 card 07: brilho formando um quadrado de luz em volta da logo. ✅ Brilho redondo e suave atrás (ou nenhum), nunca halo quadrado. · 23/11
- "Faça um bagulho foda": o padrão é peça de marca premium que para o dedo, não template. · 23/11

### Rodada 2 (23/11, 14h54)
- **TELAS DO APP SÓ REAIS.** ❌ CM01 r2: telas tiradas da rota de prévia (`/preview-visual`, dados fictícios do código) "não existem", "você tá gerando imagem". ✅ Abrir o app de verdade, logado, depois do cadastro, mexer nele e capturar as telas reais. ~~Telas geradas pela prévia visual com dados fictícios (telas-app/ de 18/11 e 23/11)~~ → substituída em 23/11. Até ter as capturas reais, as telas de `telas-app/` não entram em peça nova. · 23/11
- **Quem pega as telas é o Estúdio, pelo código.** O Léo não manda print nem gravação: renderizar as rotas reais do app (logado, `_authenticated.*`) a partir do código do GitHub, com dados fictícios, e capturar. · 23/11
- **Tela = a versão que está no celular do usuário (loja), não o `main` do GitHub.** ❌ CM01 r3 (23/11, 17h49): telas renderizadas do `main` (17/11) — o Léo afirma que não existem no app instalado. O `main` tem coisa ainda não lançada; o app das lojas é compilado de um commit específico (doc do app: iOS 33 / Android 21 = `7e17ed5`, 04/11). ✅ Antes de capturar, confirmar a versão publicada (número da versão + commit) e capturar desse commit; conferir contra uma gravação real do app. Nunca anunciar função que não está na versão das lojas. · 23/11
- **A tela tem que ser sobre o que o card/vídeo está falando.** Falou de óleo → tela/trecho do óleo; falou de histórico → tela do histórico. Nunca tela genérica ou de outro assunto. · 23/11
- **Celular torto só se for "torto legal".** ❌ CM01 r2 capa: celular girado pra esquerda ficou esquisito (dá pra ver que tá virado, mas parece errado). ✅ Reto, ou um ângulo 3D de verdade, bonito e natural; nunca meio girado sem intenção. · 23/11
- **Não apagar parte do print do app.** ❌ CM01 r2 card 3: escurecer em cima e embaixo pra acender só o meio ficou ruim. ✅ Achar outro jeito de destacar (ex.: recortar só o trecho, ampliar, puxar pra fora). · 23/11
- ❌ CM01 r2 card 2: tela escolhida fraca e título/texto ruins ("Luz do óleo acendeu? Encoste agora."). Card 4 também com tela ruim. · 23/11
- ✅ Capa "4 luzes no painel. Duas mandam parar na hora. Você sabe quais?": **ok pra post** (pra vídeo de venda não serviria). · 23/11
- ✅ **CTA final do CM01 r2 aprovado** ("Seu painel avisa. O MinhaMoto explica.", ícone com brilho redondo, preço, selos embaixo). · 23/11

### Placar (continuação)
| Data | Peça | Erro que o Léo pegou | Regra/trava criada |
|---|---|---|---|
| 23/11 | CM01 (rodada 1) | copy fraca; 4 cards iguais com recorte do app; card sem destaque; halo quadrado na logo | regras acima + trava de layout (`agencia/estudio/motores/render_check.py`) |
| 23/11 | CM01 (rodada 2) | telas da prévia (não reais); celular girado esquisito; print com partes apagadas; card 2 com tela e copy fracas | regras da rodada 2; telas só por captura do app logado |

## 24/11/2026: LOTE 1 de carrosséis (decisões do Léo)
- ❌ **CM03 "Revisão da CG: de R$ 166 a R$ 1.418" cancelado:** o Léo não gostou do ângulo de valor/preço de revisão. ✅ Não fazer peça orgânica com preço de revisão de concessionária como gancho. · 24/11
- ✅ **Foto real de moto liberada no lote** (3ª estética): só do banco Pexels de `designer/assets/fotos/`, nítida, coerente com o texto, sem marca de fabricante legível (recortar ou borrar numa cópia; nunca editar o asset). · 24/11
- **Ordem de publicação do LOTE 1:** CM01 → CM02 → CM04 → CM06 → CM05 (não postar em sequência duas capas com o mesmo truque). · 24/11

### Placar (revisor, 24/11)
| Data | Peça | Erro | Regra/trava |
|---|---|---|---|
| 24/11 | LOTE 1 R1→R2 | Revisor sugeriu "Adivinha" (imperativo de tu) e copy longa demais pra título (CM02 virou parede de texto) | Copy sugerida pelo revisor passa no grep de imperativo de tu e já vem como título (até 6 palavras) + 1 linha de apoio |
| 24/11 | LOTE 1 R1 | Recorte do app com sobra de outro item, card montado com pedaços, X/alça de sheet, quebra "km" ampliada | Card solto = recorte contínuo de UM item real, sem pedaço de outro, sem ícone de editar/excluir, sem X/alça, sem barra de abas por cima |

## 20/11/2026: anúncios (decisões do Léo ao lapidar a Disney)
- Criativo de anúncio se baseia sempre no que está vendendo de verdade (assinante/venda), no nosso app e no nosso infoproduto.
- Formatos dos anúncios: vídeo nativo de TikTok, tela do app em ação e historinha com a dor do motoqueiro. Duração: testar menos de 15 s, 15 a 25 s e 30 a 60 s.
- ~~Sem UGC/criadores por enquanto.~~ → substituída em 23/11: UGC e estilo UGC liberados quando o Léo pedir (roteiro e direção pra ele, o Davi ou criador gravar, ou edição de material deles); nunca inventar depoimento nem usar pessoa real sem autorização.
- **23/11: o Estúdio Audiovisual (`agencia/estudio/ESTUDIO.md`) produz todos os tipos de peça:** post único, carrossel, stories, Reels/TikTok/Shorts, motion, e criativo de venda com hook, body e CTA (motion, nativo TikTok, historinha da dor, UGC, estático, variações).
- Toda correção do Léo vira regra aqui e é relida antes de cada lote, pra não repetir erro.

## 11. Refação dos carrosséis com telas novas (Léo, 09/12) — vale acima das regras antigas de cor por família
- **Objetivo:** o feed inteiro tem que "se conversar": famílias diferentes, mesma estética (azul do app + branco + verde-limão `#C9F03D`). Hoje está bonito post a post mas solto. · 09/12
- **Trocar TODAS as telas antigas pelas telas reais atuais do app** (as da Google Play). Nunca inventar tela. Antes de produzir, conferir lado a lado com as capturas da Play Store. · 09/12
- **Mudanças por família:** manter texto e estrutura; acrescentar um toque ("splash") de verde-limão; aproximar os tons de azul entre as famílias; melhorar o que der pra melhorar. Vale pra Marcas, Tutorial do app, Educacional, Junto com a chave, Curtos AIDA e Temas gerais. **Estúdio lote 1 fica como está.** · 09/12
- **Tutorial do app:** acabar com fundos roxo/laranja/amarelo/verde-água/rosa. Alternar só azul, branco e limão: fundo limão com título azul, fundo azul com título limão, fundo branco com azul + limão. · 09/12
- **Dicas com foto ("5 coisas pra…") deixa de ser carrossel:** todas viram vídeo (Reels + TikTok). Não refazer como carrossel. · 09/12
- **Processo:** 1 piloto por família → OK do Léo → replicar nos outros da família. · 09/12
- **(10/12) AZUL É A COR PRIMÁRIA e tem que predominar. Limão é secundária, só um toque (traço, ícone, anel, detalhe, palavra pequena). Nunca deixar o limão predominar** (nem título inteiro em limão em toda peça, nem vários fundos limão seguidos). No Tutorial do app, fundo limão no máximo 1 card por carrossel. · 10/12
- **(10/12 03h) Correção do Léo:** o verde tem que APARECER (só um tracinho é pouco). Azul predomina, mas o limão precisa ficar claro no post: palavra/linha de destaque em limão nos fundos escuros, ~~marca-texto limão nos fundos claros~~ (ver regra 10/12 03h36), ícones/detalhes em limão. Marcas: segunda linha do título em limão (versão aprovada). Temas gerais: puxar o azul do fundo pro azul do app. **Tutorial do app: fundos CLARINHOS** (azul bem claro, limão bem claro, branco), como os tons pastel de antes; nunca chapar azul ou limão forte no fundo inteiro.
- **Antes de mandar peça pro Léo, passar por um revisor (agente separado) que confere tela nova, cores e texto.** · 10/12
- **(10/12 03h30) Paleta da refação: 2 tons de azul como primária** (o azul do app `#1F6FEA` e o MESMO tom mais escuro, ex. `#1653C4` → `#0A2B70`; nada de azul-marinho acinzentado ou esverdeado) **+ limão `#C9F03D` como secundária.** Brincar com os dois azuis e o limão. Fotos e fundos escuros são puxados pro matiz do app (218°). · 10/12
- **(10/12 03h36) NADA de grifo/marca-texto limão em cima do texto azul** (Léo: "achei feio", Educacional e Tutorial do app). · ❌ faixa limão atrás das palavras · ✅ nos fundos claros: traço curvo limão desenhado à mão **embaixo** da palavra-chave (tipo pincelada, não faixa), barra limão sob o título, detalhe limão no topo dos cards brancos; nos fundos escuros: linha do título em limão. · 10/12

- **(10/12 12h40) Telas dos posts = as oficiais do GitHub** (`agencia/designer/assets/telas-app/v1.0.2/`, moto "Minha Titan"; telas extras só do mesmo gerador, mesma moto e mesma data). Texto do card sempre batendo com a tela. **Zero bug de mockup:** tela 100% dentro do celular, nada vazando, torto, esticado, preto vazio ou barra cortada. **Evitar tela repetida:** nunca a mesma tela duas vezes no carrossel; no feed, cada tela no máximo 2x (variar rolagem, item aberto, outra tela do assunto). Exceção: posts de marca mostram a moto da própria marca. · 10/12

- **(10/12) Checklist de mockup aprendido na revisão:** recorte nunca termina em linha cortada com o indicador de início por cima (cortar em espaço vazio); nada de texto fantasma atrás do cabeçalho em recorte composto; telas do mesmo tipo (dois históricos, dois "Registrar abastecimento", dois Por tempo abertos) no mesmo carrossel contam como repetição, e carrosséis vizinhos não repetem recorte; formulário vazio (0 km, 0,00) só se o texto falar em preencher; card que manda "abrir/ver" algo mostra essa tela; lista de versões destaca a moto dos posts. · 10/12

- **(10/12 noite, Léo) Repetição de tela no feed:** pode repetir espaçado. Nunca a mesma tela (nem do mesmo tipo) dentro do carrossel, nem em carrosséis vizinhos; no resto do feed pode repetir, espalhado ao longo das semanas (o app tem pouca tela diferente pra tantos carrosséis). · 10/12

## 10. Ordem do feed (Léo, 08/12)
- **Nunca dois posts do mesmo estilo visual seguidos.** · ❌ 05/12: A14 → B12 → A18 saíram em sequência (Dicas e hacks 1 e 2 são o mesmo estilo: foto + texto branco + "5 coisas") e ninguém avisou · ✅ o publicador alterna estilos sozinho (`scripts/publicar.py`, ESTILOS) e prioriza o estilo com mais posts sobrando · 08/12
- **A fila não pode acabar.** Com menos de 12 posts (3 dias) na fila, avisar o Léo na hora e produzir mais dos estilos que estão acabando. · 08/12

### Formato do post no feed (Léo, 14/12/2026)
- O grid do perfil do Instagram mostra **3:4**. Post em 4:5 (1080×1350) ou quadrado aparece cortado no grid, e o Léo teve que ajustar a prévia na mão.
- Regra: **todo post (imagem única e todos os cards do carrossel) sai em 3:4, 1080×1440.** A API não tem "ajustar prévia", então o formato já tem que sair certo.
- Arte feita em 4:5: estender 90 px de fundo no lado que for liso (topo ou base), nunca esticar nem cortar.

### Quadro do mascote apresentador (Léo, 15/12/2026)
- O 4º quadro dos Reels/TikTok tem o mascote do app (o das telas do onboarding/quiz, repo do app, branch `fix/codigo-amigo`) como apresentador: problemas e soluções de moto com o MinhaMoto, curiosidades do app e o que ele resolve. Briefing e prompt: `agencia/estudio/quadros/MASCOTE-APRESENTADOR.md`. · 15/12
- **Voz do mascote = voz de personagem (boneco), com timbre marcante e fictício.** ❌ voz de narrador/pessoa real (Rafael carioca, reprovada pelo Léo). ❌ monstro de garganta e malandro velho rouco (reprovados). ✅ alvo: **garotão adolescente de desenho animado**, bem personagem. · 16/12
- **Voz oficial do mascote (Léo, 16/12): "Mascote MinhaMoto"** no ElevenLabs, adolescente skatista folgado de desenho animado. Usar sempre essa, em todo vídeo do mascote.
- **Mascote = personagem de animação de verdade (Léo, 16/12):** movimento suave, mão proporcional ao braço, ao corpo e à cabeça, carismático e articulado; boca mexendo visível em cada sílaba; acabamento e cores no nível da arte oficial, nunca cara de boneco 3D genérico nem de recorte mal feito. Tela do app dentro do celular sempre excelente. Se o método não chegar nesse nível, fale antes de entregar.
- Personalidade do mascote: malandro, debochado, entende de mecânica, um brother, um parceiro. Nunca institucional, nunca vendedor. Com voz (ElevenLabs). · 15/12
- Visual do quadro: "Balcão da oficina", ele atrás da bancada, placa com o nome na parede. ~~Direto na câmera, gráfico~~ (Léo escolheu a A) · 16/12
- Movimento do mascote: suave e bem trabalhado, com gesto ligado à fala, conversando com a câmera. · 16/12
- O mascote é sempre o oficial do GitHub: nunca redesenhar nem inventar outro. · 15/12
- Bordão do mascote: "Quem cuida, roda. Quem enrola, empurra." · 16/12
- Personalidade do mascote (Léo, 16/12 17h43): brincalhão, zoa e "tira" o público, leva na esportiva ("não fica bravo, não"), hiper carismático, postura pra frente. Em vários episódios ele zoa como é burrice não ter o app comparando com gastos do dia a dia (Uber, iFood, Spotify, todos acima de 20 conto; exemplos do Léo: na fala e na tela do vídeo vale a regra do guia `COMO-ESCREVER-O-PAPO.md`, sem citar marca de terceiro), como um dos pontos do vídeo, nunca o principal. Uso de "por mês" nessa comparação: em aberto com o Léo (regra atual: nunca "por mês"). · 16/12
- ~~Raio-X da Moto como 4º quadro~~ (Léo vetou em 15/12).
- **Papo de Garagem 01 v4 APROVADO pelo Léo em 17/12: é o modelo da série.** Episódio novo sai dele (montagem, legenda Placa, celular, câmera, trilha e cartão final iguais); muda o tema, o roteiro, as cenas e as telas. Código: `estudio/motores/mascote/ia/`.
- **Papo de Garagem: vídeo-modelo (Léo, 16/12):** ~50–57 s, mascote animado por IA (Seedance) com a voz oficial; roteiro: tema do dia a dia → o app resolve (mínimo 3 funções, telas reais) → zoeira/preço → CTA falado. Guia completo em `estudio/quadros/mascote/COMO-ESCREVER-O-PAPO.md`.
- **Falar pra todo mundo (Léo, 16/12):** nada de termo ou piada que só mecânico entende; assunto complicado fica simples. A graça é conectar com o máximo de gente.
- **Celular no Papo (Léo, 16/12):** mascote à esquerda, celular flutuando à direita sem cobrir ele, grande e legível (~450 px de largura), tela real navegando (rolagem e troca de tela deslizando); só sombra suave, ~~brilho azul atrás~~ (virava retângulo em volta da tela). ~~celular pequeno parado~~
- **Câmera (Léo, 16/12):** variar zoom: empurrão lento na fala, punch-in nas piadas e nos cortes, plano aberto quando o celular aparece.
- **Legenda do Papo = "Placa" (Léo, 16/12):** letra com relevo igual à placa da parede (Poppins 700, 70 px, mesmo tamanho em todas as frases), centro em y ~1390. Uma palavra-chave por frase fica inteira verde-limão quando é falada e continua até a frase sair; o resto é branco e "MinhaMoto" é sempre azul claro, sem porca. O último "o" da palavra-chave vira a porca da placa, que entra girando. ~~Chavinha apertando a porca~~ (Léo vetou em 16/12: nenhuma ferramenta em cima da legenda). Sem caixa. Código: `estudio/motores/mascote/ia/legenda_placa.py`.
- ~~**Legenda do Papo (Léo, 16/12):** Poppins 800 branca com sombra macia, palavra entra quicando quando é falada, a palavra que ele está falando fica verde-limão e um pouco maior, sem caixa; "MinhaMoto" sempre em azul claro; centro em y ~1390, nunca palavra sozinha. pílula limão em volta da palavra~~
- **Cartão final do Papo (Léo, 16/12):** fundo escurece de baixo pra cima, ícone do app quica com brilho azul, "Baixe agora" / "o MinhaMoto" (MinhaMoto grande, azul claro, brilho passando; ~~traço limão embaixo~~ sem linha, Léo 16/12), selos App Store e Google Play aparecendo cada um quando ele fala a loja, pé em y 1488. ~~CTA só em texto~~
- **CTA falado (Léo, 16/12):** jeito de brother: "Não fica de fora, hein! Baixa o MinhaMoto e acompanha tudo da sua moto, na App Store ou na Play Store!"
- **Trilha do Papo (Léo, 16/12):** música com personalidade (funk instrumental chiclete, ElevenLabs Music, sem voz), abaixando sozinha quando ele fala. ~~lo-fi sintetizado~~
- ~~**Logo no capacete (Léo, 16/12):** logo MM branco pequeno na lateral do capacete na referência de IA.~~
- **Capacete sem logo e bochecha lisa (Léo, 18/12):** tirar o MM da lateral do capacete e a covinha (buraco) da bochecha do mascote. O MM do peito do macacão continua. Referência limpa nova: `agencia/estudio/quadros/mascote/referencia-ia-limpa.png`.

### Quadro "Só Motoqueiro Raiz Sabe" (Léo, 15/12/2026)
- O perfil é um programa com quadros fixos: Quiz, Ronco do Motor e Só Motoqueiro Raiz Sabe (cultura de motoqueiro de todas as tribos: quebrada, motoboy, estrada, motoclube, oficina).
- (Léo, 17/12) Roteiro com gíria e conversa de parceiro com quem assiste, pra prender do início ao fim: o objetivo de todos os quadros é viralizar. Antes do fecho, uma ponte curta que joga o problema na cara e mostra que o MinhaMoto é barato perto do que a pessoa já gasta (lanche, corrida de app). ~~App só de leve no fim~~
- Aprovado (Léo): isca de comentário "E na sua quebrada, como chama isso?" no fim de todo episódio; gíria regional gera briga nos comentários e os comentários viram pergunta do próximo episódio.
- Níveis do final: ~~"Lenda do corredor" pro 5/5~~ (Léo: "tá uma merda"). **Nome do nível máximo (5/5): "Nasceu de capacete"** (Léo, 16/12).

### Diferença entre o Quiz e o quadro de cultura (ex-"Só Motoqueiro Raiz Sabe") (Léo, 18/12/2026)
- **Quiz = aprender.** A pessoa joga achando que vai errar, mas aprende algo e acerta umas. Assunto: o que é **certo** (técnica, lei, manutenção, segurança, curiosidade), com fonte. Formato: estúdio de TV, apresentador, plateia, 5 perguntas A/B/C, contagem de 5 s, "qual é o seu nível?".
- **Quadro de cultura = pertencer.** A pessoa se sente parte da tribo que manja de moto. Assunto: como a **rua fala e vive** (gíria, costume, apelido de moto, situação, região). Formato próprio, diferente do quiz já no 1º segundo: ritmo rápido, a gíria gigante na tela ("Traduz aí!"), cenário de rua, narrador parceiro de quebrada; episódios de "X ou Y?" (situação que o público julga nos comentários). Fecho com a isca "E na sua quebrada, como chama isso?".
- Nunca repetir assunto entre os dois: técnica, lei e manutenção só no Quiz; gíria e costume só no quadro de cultura.
- ~~"Raiz ou Nutella"~~ (Léo: termo "Nutella" não é da hora). **Nome novo do quadro: "Piloto ou Garupa?"** (Léo, 18/12). Piloto = da tribo, manja; garupa = vai atrás, sabe pouco. ~~"Só Motoqueiro Raiz Sabe"~~ como nome do quadro.

### Quadro "Quiz do MinhaMoto" (Léo, 15/12/2026)
- 5 perguntas por nível: 2 fáceis, 1 média, 1 difícil, 1 muito difícil. Nunca sobre uma marca específica.
- (Léo, 17/12) Perguntas **variadas**, coisas que o motoqueiro sabe e curte (pilotagem, lei, equipamento, tipos de moto, corrida, curiosidade), não só manutenção. Nada de marca: quem não tem a marca não sabe e larga o vídeo.
- (Léo, 18/12) Temas e perguntas dos 15 roteiros de janeiro aprovados. Regra: tudo certo e coerente, nada de pergunta mirabolante ou impossível; a "muito difícil" é o que motoqueiro experiente sabe. Roteiro do apresentador bem trabalhado: fala antes de cada pergunta, revelação com emoção e fecho/CTA caprichado (modelo: Quiz 01).
- Apresentador (boneco de capacete com olhos de LED) aprovado: "tá muito foda". Braços e mãos sempre do mesmo tamanho; não mexer no desenho.
- No quiz, o app só aparece na chamada final (siga, baixe, selos). ~~App no meio do quiz~~ · ~~Bloco explicando o que o app mostra, antes do fecho~~ (Léo: "melhor não trazer nada")
- Depois da última resposta: "Agora conta pra gente: qual é o seu nível?", lista dos níveis e pedido de comentário. ~~"Agora, o seu título"~~
- A plateia é o que faz parecer programa de TV. ~~Plateia de show em volta do palco~~ · ~~silhuetas escuras de costas no rodapé~~ (Léo: "muito pouco notória"). Tem que ser grande, iluminada, reagir ao jogo e ficar acima de y 1500, fora da faixa que a interface do Reels cobre.
- Toda a plateia fica entre a câmera e o palco, abaixo da borda da frente, em fileiras em arco, com cada capacete virado para o apresentador. ~~Gente ao lado do tablado olhando para o fundo~~ (Léo: "não tá olhando pro palco")
- Plateia cheia e discreta: casa lotada com 24 pessoas (Léo, 15/12; ~~17~~), tom escuro azul-marinho, o olho vai primeiro à pergunta. ~~Só 8 pessoas~~ (Léo: "tem muito pouca gente") ~~14 capacetes coloridos e iluminados~~ (Léo: "tá chamando muita atenção")
- Um só ponto de vista: a câmera está no meio do público, olhando para o palco. Plateia só de costas, no primeiro plano, de capacete. ~~Plateia atrás ou dos lados do palco, de frente para a câmera~~ (Léo: "não tá fazendo o menor sentido")
- Contagem de 5 segundos (~~3 segundos~~, Léo 15/12), centralizada e integrada ao cenário, sem nenhuma linha cruzando o texto. Forma final em escolha. ~~Círculo com o número solto no canto direito~~ (Léo: "mó aleatório") · ~~Número gigante com contorno de neon por cima da pergunta~~ (Léo: "não gostei")

### Quadro "Desafio do ronco" / Ronco do Motor (Léo, 15/12/2026)
- Ronco sempre do modelo certo, de gravação com o modelo identificado pelo autor e uso liberado; guardar o link da fonte.
- Durante o ronco, nada de voz nem música por cima.
- Na abertura, "Aumenta o volume!". ~~"Coloca o fone!"~~
- Narração de parceiro de moto, com brincadeira e emoção. ~~Locução só informativa~~
- Tempo para pensar: contagem de 5 segundos, com as opções já na tela. ~~3 segundos~~ (Léo: "não dá tempo da pessoa nem pensar"). Vale também no Raiz.
- Toques de verde-limão em detalhes, um forte por vez, com o azul dominando.
- O app entra como continuação do assunto do vídeo (o ronco mudou → vela, óleo, filtro na tela Motor). ~~App citado no fim sem ligação com o tema~~
- Fecho: "Qual ronco você quer no próximo?" ~~"O próximo vai ser pior"~~

### Selos das lojas no fim de todo vídeo (Léo, 15/12/2026)
- Todo vídeo, orgânico ou anúncio, termina com os selos da App Store e do Google Play, para a pessoa saber onde baixar o MinhaMoto.
- Os dois lado a lado, pequenos e centralizados na parte de baixo do quadro, com o pé em até y 1490 (abaixo disso a interface do Reels cobre). Mesmo tamanho nos dois, imagem oficial `agencia/designer/assets/selos-lojas.png`, sem redesenhar nem mudar a cor.
- Selos soltos, sobre área escura e limpa da cena, com espaço próprio. ~~Dentro de uma placa branca por cima do cenário~~ (Léo: "não ficou maneiro")
- Ficam na tela por pelo menos 2,5 s, até o último quadro, sem nada por cima.
- Na tela, só "Baixe agora o MinhaMoto" e os selos. ~~Legenda "na App Store ou na Play Store!" em cima dos selos~~ (Léo, 15/12: "tá feio, nem precisa"; a voz continua dizendo)
- Fecho do Desafio do ronco: "Segue o MinhaMoto e fala aí: qual é o ronco que você mais gosta?" ~~"qual ronco você quer no próximo?"~~ (Léo, 15/12)
- Última fala de todo vídeo, depois de pedir para seguir: "E baixa agora o MinhaMoto, na App Store ou na Play Store!", com os selos entrando junto. ~~Quiz sem "Baixe"~~ (Léo mudou em 15/12; preço continua fora)

### Quadro "Só Motoqueiro Raiz Sabe" (Léo, 15/12/2026)
- Estilo de rua suave: muro quase liso em azul-marinho, luz de poste e farol, títulos em Poppins Black Italic e textos em Poppins reta (opção B, escolhida pelo Léo), um só toque de limão por cena. ~~Letra de estêncil~~ (Léo: "muito rua") · ~~Fonte condensada tipo placa~~ (Léo: "feia demais") · ~~Raízes desenhadas embaixo de "Raiz"~~ (Léo: "não gostei"). ~~Muro descascado com tijolo, manchas azul-elétrico, escorridos, cartazes rasgados e respingos~~ (Léo: "too much, tem que tirar um pouco")
- Contagem de 5 segundos, com as opções já na tela.
