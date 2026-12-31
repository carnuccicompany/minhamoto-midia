# Fios de conversa abertos

Reuniões do Conselho até hoje: 20/11, 22/11, 23/11, 24/11 e 26/11 (5). Fio que não se mexeu em 3 reuniões é apontado no master.md (23/11: F-001, F-002, F-004 e F-005 chegaram a 3; 24/11: chegaram a 4 sem resposta).

## F-001 · Medição: SDK AppsFlyer e eventos rc_* na build de 23/11 (aberto, 20/11; atualizado 22/11)
- Turing: cobertura de atribuição é prioridade 1. Escobar: sem `rc_*` mapeados e sem teste de OneLink, verba zero. Stark escalou ao Davi (dados-2, P1 venceu 21/11 20h); Cardone, Bezos e Disney dependem da mesma resposta.
- 22/11 (Shelby): nenhuma resposta do Davi no repositório. Virou Decisão 1 da pauta de 22/11 (pacote único; dados-1 e produto-3 bloqueadas com a pergunta pronta). Plano B de medição pedido ao Turing (D-20261122-master-5, 24/11): se o SDK não entrar, a semana não fica sem número.
- 23/11 (Shelby): 3ª reunião sem resposta do Davi, PARADO. 07-canais registra RevenueCat, Meta, AppsFlyer e App Store Connect como ligados (robô, carnucci-dados), mas o SDK e os eventos dependem do Davi. Pacote de 10 sim/não pronto em entregas/D-20261123-master-pacote-davi.md; Decisão 1 de 23/11. Eu devia ter levado em 21/11 e 23/11: 2ª falha minha, vai pra Folha.

## F-002 · Plano de revisão do SEU modelo (aberto, 20/11; atualizado 22/11)
- Reduzido pelo Greco: só CG 160 (39% do top 5, Fenabrave via car.blog.br, fonte secundária), só como teste de loja/texto, sem nome de modelo em loja ou anúncio até o Davi confirmar cobertura (D-20261120-mercado-2) e o Turing dar a % por modelo (mercado-3). Dono Bezos.
- Critério de morte (Shelby): sem "sim" do Davi até 27/11 (folha de sexta), a iniciativa é encerrada e o modelo vira ideia pra depois.
- 23/11: 3 reuniões sem movimento (Greco confirma que mata em 27/11). A legenda de print "seu modelo" ficou cortada até o Davi confirmar cobertura (parecer lojas-3).

## F-003 · Duração do teste grátis (FECHADO em 22/11)
- Resolvido: o app NÃO tem teste grátis (Léo, 20/11, `diretoria/06-produto.md`). Stark, Turing e Greco corrigiram a posição em r1/r2 de 22/11. O Shelby corrigiu 00-SISTEMA-OPERACIONAL, 02-dados, 04-criativos, 06-produto, 09-comunidade, 10-juridico, 07-financeiro, ESTRUTURA-ENXUTA, atribuicao/comparativo-e-spec, PENDENCIAS, guia de avaliações e a memória do produto. Ninguém escreve "grátis" em loja, anúncio ou resposta.

## F-004 · Vídeos A/B (aberto, 20/11; atualizado 22/11)
- Disney parado. Fato novo: religar a produção diária também espera a direção (PENDENCIAS.md). Fila de carrossel: 89 pendentes, seca por volta de 14/12 a 4 por dia. Léo decide até 27/11 (Decisão 3). Há 2 reuniões parado.
- 23/11: 3 reuniões, PARADO. Disney muda o pedido: em vez de escolher A ou B por gosto, 1 sim/não sobre A1 e B1 como os 2 primeiros anúncios (Decisão 2 de 23/11). Escobar aceita como direção, sem veredito de ângulo (A1 e B1 diferem em mais de uma variável).

## F-005 · 1★ Android de sincronização (aberto, 20/11; atualizado 22/11)
- 1 de 3 no Play (33%, amostra de 3), 1 de 9 no total. Resposta (rascunho ec124592) sem OK há 3 dias; entrou na Pergunta 2. Correção do app só depois da build de 23/11 (decisão de 19/11). Ângulos "sem anúncio" e "dados salvos" fora enquanto o bug existir.
- 23/11: 3 reuniões sem OK, PARADO. Play: 2 avaliações (1 de 2 com 1★), amostra de n=2, pista e não padrão. Vira a Pergunta 3 de 23/11 (publicar a resposta e deixar o Ted responder 1-2★ de bug).

## F-006 · Tarefas agendadas dos executores paradas (aberto, 22/11)
- O log do coordenador não tem rodada depois de 21/11 08h40; não há coleta de avaliações depois de 20/11 21h; 3 de 7 slots de 21 e 22/11 sem post e os 4 postados saíram 50 a 102 min atrasados. Donos: Ness (D-20261122-dados-3, P1, 23/11 23h30) e Fogg (D-20261122-cria-1, P1, 23/11 20h).
- 23/11: andou. Coordenador voltou (rodada 19h12 ok), Fogg postou 12h, 15h e 18h no horário, dados-3 e cria-1 aceitas. Causa provada: limite de uso derrubou as tarefas (pacote ao Léo, itens 1 e 2). Fica aberto até 3 dias seguidos de 4 de 4 slots.

## Registro do Conselho 22/11 (1 linha por fala)
- Turing: funil em 6 etapas sem trial; 1ª leitura até 7 dias após build com SDK; UTM até 23/11 20h. Stark: fonte do "sem teste grátis" é o Léo, 20/11. Greco: iniciativa só CG 160, morre sem "sim" do Davi até 27/11; Sun Tzu prioriza mercado-1/2.
- Mesa 22/11: F-006 com causa parcial: publicar.yml sem execução no horário nos 4 slots perdidos; limite de uso das tarefas provado só de 22/11 14h; Léo libera o histórico.
- Próximo passo: Davi responde SDK/eventos antes da build de 23/11 (F-001); Léo decide vídeo A/B até 27/11 (F-004).

## F-007 · De onde vem o alcance (aberto, 23/11)
- Insights por post voltaram (coleta de 23/11 17h32): nos 26 posts de 16 a 23/11, mediana de 10 pessoas por post (~0,7% dos seguidores), 0 salvamentos, 1 compartilhamento. O alcance da conta em 28 dias é ordem de grandeza maior; a Meta diz que inclui anúncio, story e reel. Turing: dados-4 (placar com alcance por formato, P1 24/11 21h) e coleta diária aprovada hoje (dados-5). Disney, Escobar e Turing concordam: o feed orgânico de carrossel não carrega a meta; o pago é a única bancada com volume controlável.
- Fato novo: o Instagram do MinhaMoto está com link bloqueado (bio e stories), registro do Léo em 07-canais (23/11). Demanda D-20261123-master-1 (Escobar) confere o destino do anúncio.

## Registro do Conselho 23/11 (1 linha por fala)
- Turing: F-001 parado; hipótese "o alcance vem de outro formato". Disney: A1/B1 como anúncios; carrossel por volume não é alavanca. Greco: janela do IPVA 2027 só SP, 4 pautas. Cardone: garantia de 30 dias no CTA; vendas/dia -43% em novembro. Escobar: verba zero até o passo 7 do D+0; escada de evento. Stark: plano da moto mais cedo, só proposta. Bezos: legendas de benefício nos 3 primeiros prints; mata em 30/11 sem base.

## Mesa 23/11 (noite)
- Aceitas: cria-4, dados-4, master-1, master-dossie-1, mercado-1, produto-2. Devolvida: mercado-3 (Stark: mandar a tela com o selo e a versão). Turing sem leitura de UTMify/Meta/ASC: mkt-1, lojas-2, trafego-2 bloqueadas pro Léo.

## Registro do Conselho 24/11 (1 linha por fala)
- Turing: alcance 28d -0,4% de 23 pra 24/11; no máximo 9,9% vem de post de feed (59 posts, todos FEED); iniciativa "De onde vem o alcance" (patch do insights.py aplicado pelo Shelby, 1ª leitura na coleta de 25/11). Disney: ângulo catálogo "mais de 370 modelos, escolha na lista" só depois do Shelby revisar. Stark: 4 líderes no catálogo (mercado-1), F-002 não depende mais do "sim" do Davi pra esses 4 modelos. Greco: MotorManage 42.000 ou 45.000 (mercado-2). Cardone: parecer de garantia dado pelo Shelby (mkt-1). Escobar: semana-ponte iOS (só proposta). Bezos: legendas de benefício nos 3 primeiros prints; 1★ ec124592 sai da janela do Play ~26/11.
- Mudanças de posição: Disney (r2) adotou a mediana do Turing (0,57%) e aceitou o ângulo catálogo; Stark passou a dar "sim" de cobertura aos 4 líderes; Turing não usa o 0,9%/2,6% da RevenueCat sem leitura própria.
- Correção do Shelby: "Honda sem app nas populares" (radar de 24/11 e r1 do Greco) generaliza além da fonte; pauta bloqueada, D-20261124-master-1 e cria-4.

## Estado dos fios em 24/11 (4 reuniões)
- **F-001** medição (SDK): 4 reuniões sem o Davi. Pacote agora com 16 itens; o item 16 (build saiu?) vai primeiro. Vira D1. Plano B (master-5) pronto.
- **F-002** SEU modelo: andou. Stark provou os 4 líderes no catálogo (código 1.0.1, 17/11). O que falta ao Davi é só confirmar que a build de 23/11 não mudou o catálogo. Não morre em 27/11 pelo critério original: a base do fio foi atendida. Greco/Bezos seguem sem nome de modelo em loja até o item 6 do pacote.
- **F-004** vídeos A/B: 4 reuniões, Léo sem resposta; vira D2 (A1/B1 como anúncios), prazo 26/11 20h.
- **F-005** 1★ de sync: 4 reuniões; relógio real em 26/11 (sai da coleta do Play). Pergunta com relógio ao Léo hoje.
- **F-006** executores: 4 de 4 em 23/11 e 12h/15h de 24/11; fecha se 25/11 também fechar.
- **F-007** alcance: andou (por formato na coleta de 25/11).

## Registro do Conselho 26/11 (1 linha por fala)
- Turing: alcance 28d +0,05% de 25 pra 26/11, 98,9% é anúncio; IC mede clique pra loja, não assinante; `dados/resumo-pct.json` ainda não existe. Disney: A1/B1 viram o material do dia 1; mudou de 12 slots pra 2 no dia 1; régua é assinante pago. Escobar: cancelou a semana-ponte iOS (trafego-4), corte em % do teto em dois níveis, pixel novo é pré-condição. Stark: SDK entrou no código em 24/11, 1.0.2, só 1 evento de funil; iniciativa "Funil visível" (3 eventos). Greco: corrigiu a leitura de 24/11 (queda de novembro é sazonal, CG 160 caiu 13,5% de out pra nov de 2025); iniciativa landing da CG 160 como 2º teste. Bezos: loja alinhada ao anúncio; mata em 07/12 sem base. Cardone: garantia à vista de pé; iniciativa Mapa Visual EUA/Portugal (pesquisa).
- Mudanças de posição: Disney (12 slots → 2 no dia 1), Escobar (pixel novo passa a pré-condição), Greco (mercado não esfriou; variante CG 160 só depois da 1ª leitura).

## Estado dos fios em 26/11 (5 reuniões)
- **F-001** medição: andou por fora do Davi. Código de 25/11 (Stark): SDK no app (24/11), `appsflyerID` vai pro RevenueCat, versionName 1.0.2; o QG mapeou compra e cadastro pra Meta em 26/11 (portão 6 cai). Falta só: a 1.0.2 está nas lojas e que dia (pergunta A do pacote v3, o Léo responde olhando as lojas), eventos de funil (pergunta B) e a ponte de % do QG (arquivo ainda não existe). Parado há 5 reuniões na parte do Davi.
- **F-002** SEU modelo: sem mudança; 4 líderes no catálogo (código 1.0.1); falta confirmar a 1.0.2 (pergunta E). D-20261120-mercado-2 cancelada por superada.
- **F-004** vídeos A/B: 5 reuniões; virou a DECISÃO 1 (A1/B1 + dia 1 da landing → loja). Parado no Léo.
- **F-005** 1★ de sync (Play 1.0.1, 19/11): 5 reuniões; a janela de 7 dias da API fecha por volta de 18h35 BRT de 26/11 (hipótese do Turing, prova na coleta de 27/11). Se sair, morre por relógio: Ted/Bezos guardam o texto, o Léo responde no Console se quiser, sem pergunta. Fecha o fio em 27/11.
- **F-006** executores: 25/11 4 de 4; 18h de 24/11 e 18h de 26/11 sem post provado (cria-3 nova, Fogg, P1 27/11 19h). Segue aberto.
- **F-007** alcance: fechado (98,9% do alcance de 28d é anúncio; feed não vende). 
- **F-008** (novo, 26/11) dia 1 landing → loja: dono Escobar, régua assinante pago, depende da DECISÃO 1.

## Conselho 26/11/2026 (secretário)
- F-001 medição: Turing/Escobar/Stark: SDK 1.0.2 no código, só `af_complete_registration`; IC mede clique, régua é assinante pago em % do teto; ponte de % do QG ainda não existe. Próximo: master-1 (6º portão), trafego-4.
- F-004 A1/B1: Disney (r2) reduz o dia 1 a A1+B1; vira DECISÃO 1 do Shelby.
- F-005 1★ do Play: Bezos/Turing; prova na coleta de 27/11 (lojas-1, dados-3 em andamento).
- F-006 publicação 18h: Fogg provou 24/11 (limite de uso); 26/11 não provado.
- F-002 modelo: Greco mantém 4 líderes; variante CG 160 fica pro 2º teste (Escobar, Disney, Shelby concordam).

## Estado em 30/11 (plano da semana)
- **F-008** dia 1 landing → loja: no ar desde 28/11 (Escobar). Primeira leitura útil de custo por assinante pago em 03/12; demanda D-20261130-master-1.
- **F-001** medição: o funil sem evento de paywall e de compra por etapa segue sem resposta do Davi (pergunta B); Turing cobre por inferência na D-20261130-master-2.
- **F-005** 1★ de sync: Android é ~3 em 4 instalações dos anúncios; decisão 2026-11-019 (manter até 03/12).

## Estado em 30/11 à noite (6 reuniões; ronda do Shelby)
- **F-001** medição: a parte do Davi (pergunta B: `paywall_view` e eventos de funil) está parada há 6 reuniões. Entra na DECISÃO 1 de 30/11 junto com o login do Android. Plano B do Turing (inferência) segue na D-20261130-master-2.
- **F-004** vídeos A/B: **FECHADO por superação** (Shelby, 30/11). O Léo refez as campanhas em 27/11 (G01–G10 e cópias, no ar desde 28/11); A1/B1 só voltam se a lista da D-20261130-cria-1 (Escobar, 01/12 20h) mostrar que estão no ar. A D-20261126-trafego-5 caduca com essa lista.
- **F-005** 1★ Android: **mudou de natureza** (era "sync da 1.0.1", agora é entrada/login: 4 de 5 1★ do Play, a maior parte das instalações dos anúncios é Android). Dono: Stark (lojas-1, produto-1, trafego-3). Vira a DECISÃO 1.
- **F-006** executores: **FECHADO** (Shelby, 30/11). 27, 28 e 29/11 fecharam 4 de 4 e 30/11 foi cumprido; falhas de 18h só em 24 e 26/11 (Fogg, cria-3 aceita). Reabre se falhar de novo.
- **F-002** modelo: estável (4 líderes; variante CG 160 depois da leitura de 03/12). Greco: o app só tem PT-BR e compra em BRL (Stark, código), o que muda o mapa da gringa.
- **F-008** dia 1 landing → loja: no ar. **Correção do Shelby:** com teste de 7 dias com cartão, a 1ª leitura de 03/12 vê cadastro e teste iniciado; custo por assinante PAGO só a partir de 05/12 (D-20261130-master-1 e master-6).

## Estado em 03/12 (7 reuniões; ronda do Shelby)
- **F-001** medição: andou por fora do Davi (1.0.4 com funil PostHog; Stark mudou de posição). Falta dia 1 a 7 do teste (só RevenueCat) e a ponte de % (12 dias, minha). `D-20261120-dados-2` e `D-20261123-dados-2` canceladas por superação.
- **F-002** modelo: estável; variante CG 160 espera volume do MinhaMoto.
- **F-005** login Android: 7 reuniões; 5★ de 30/11 cita 1.0.4 (pista, não prova); falta o Léo/Davi confirmar a 1.0.4 em produção no Play (Pergunta 1 de 03/12).
- **F-008** landing → loja: MinhaMoto religado em 03/12 (decisoes.md), BM/conta/pixel novos, ABO 1-1-1. Régua em duas camadas: teste só pausa (10.000 impressões); escalar exige teste→pago por coorte de 7 dias, 1ª leitura 09/12. ~~Decisão 1 (iOS-only + "teste de 7 dias") pendente.~~ Resolvida pelo Léo em 03/12 à noite: iOS e Android juntos, "teste de 7 dias" em UM criativo com ele revisando a peça (decisoes.md).
- **Ambiente:** agendador sem acesso de leitura ao `carnucci-dados` (4ª noite). Não é decisão do Léo; falha de configuração da tarefa.

## Estado em 07/12 (8 reuniões; ronda do Shelby)
- **F-001** medição: o gargalo deixou de ser evento e virou acesso ao dado. A 1.0.6 (branch, 05/12) tem `paywall_visto`, `compra_concluida` e `conexao_falhou`; falta dia 1 a 7 do teste (só RevenueCat) e a ponte de % (13 dias, minha, bloqueada na resolução 2026-12-040: acesso do agendador ao privado). Turing passou a entregar o que o repositório público prova e a marcar o resto "sem dado + quem libera".
- **F-005** login Android: 8 reuniões. Nota do Play 3,93 no Console (dado até 04/12), sem bug novo na semana; é pista, não prova. Fecha quando o Léo/Davi disserem a versão em produção (1.0.4 ou 1.0.5) e a 1.0.6 estiver ou não em revisão. `D-20261130-produto-2` (1.0.3) cancelada por superação; a pergunta agora é sobre 1.0.5/1.0.6.
- **F-008** landing → loja: **iOS e Android juntos** (Léo, 03/12). A régua de duas camadas segue; 1ª leitura teste → pago por coorte (28/11 a 01/12) em 09/12 (Turing, `D-20261207-master-2`). Nenhum criativo "vencedor" até lá (Disney, Escobar, Turing concordam).
- **F-002** modelo: estável; variante CG 160 espera a leitura de 09/12.
- **Novo F-009** (07/12) Corretores: refresh de vencedor sem perder o histórico (AP-1 antigo x cópia, publicação existente) + página sem mentira (clique → checkout). Donos: Disney (cria-1/professor-3), Cardone (master-3, mkt-1). Trava: UTMify parada desde 29/11 (resolução 2026-12-038).
- **Registro do Conselho 07/12 (1 linha por fala):** Turing: Régua do teste, leitura 09/12, sem veredito com menos de 30 testes; r2 mudou: entrega placar diário 08 a 13/12 com o que o público prova. Escobar: leitura diária com corte escrito antes; 13ª rodada sem número; pede ao Shelby que resolva o acesso. Disney: refresh sem perder histórico; a leitura de 09/12 libera "vencedor". Cardone: página sem mentira, 13% → 20% de checkout/clique. Stark: "Dia 0 que não trava"; 1.0.6 não religa a mensagem de cobrança recusada (coorte de 05/12 cobra a partir de 12/12). Greco: cadastro rápido; Detran-PR 2027 só ago-nov, não vale pra moto sem confirmar. Bezos: "Loja de pé" (IARC 11/12, pagamento do Google 24/12). Mudança de posição: Turing (de esperar a ponte para entregar o que o público prova).
- **Ambiente:** o agendador segue sem ler o `carnucci-dados` (5ª noite). Virou a resolução 2026-12-040: não é mais "falha de configuração a esperar"; custou 13 rodadas do Escobar sem número.

## Estado em 10/12 (9 reuniões; ronda do Shelby)
- **F-001** medição: 9 reuniões, 6ª noite do agendador sem o privado (resolução 2026-12-040). Nova saída mais leve, sem abrir o privado ao Conselho: o Arquivista (que já lê o `carnucci-dados`) grava `merito/resumo-pct.json` só com % e faixa de amostra (D-20261210-master-2, bloqueada pro Léo, sim/não). Ordem do Turing: UTMify legível, janela única de atribuição, depois coorte.
- **F-005** (login Android, agora também "carregando sem parar" no iOS): 9 reuniões. Sem 1★ novo de login desde 29/11; o 1★ do Play de 08/12 é de assinatura e o 3★ do iOS de 08/12 repete o "carregando" de 28/11 (n=2, sem versão). Redefinido: o fio agora é "objeção de início de teste e travamento na entrada", dono Stark (D-20261210-lojas-1). Fecha com a versão em produção confirmada ou com a prova do código.
- **F-008** (landing → loja, MinhaMoto): a leitura de 09/12 não saiu (sem acesso ao dado). Teste de estilos (Disney) e régua de duas camadas dependem do teto 043: nada de vencedor, nada de escala. Janela única de leitura (Escobar, D-20261210-trafego-2) é pré-condição.
- **F-009** (Corretores): ABO 1-2-1 no ar desde 08/12 (Léo, 07/12 23h); 3 dias sem mexer fecham em 10/12; vencedor só com 5 vendas em 7 dias fechados pela UTMify (D-20261209-professor-1, resolução 046). Página sem mentira: pacote único na resolução 032 (D-20261210-mkt-1).
- **F-002** modelo: estável, sem passo novo.
- **Registro do Conselho 10/12 (1 linha por fala):** Disney: teste de estilos sem verba nova, Reels com código como único orgânico planejado. Turing: orgânico com código; régua de 30 testes; ordem UTMify, janela, coorte. Bezos: promessa pública "corrigido nas versões mais novas" do 3★ iOS de 28/11 sem lastro (lojas-1); registro Android e IARC (vence 11/12). Greco: ficha de oferta dos concorrentes dos Corretores (Biblioteca da Meta fechada). Cardone: pacote único de página, vencedor só com a regra do Escobar. Stark: aviso do teste que nada agenda (P-004). Escobar: janela única de atribuição. Mudanças de posição: Disney (orgânico só com código), Turing (ordem UTMify → janela → coorte).

## Registro do Conselho 10/12 (1 linha por fala; 9 reuniões)
- Turing: ordem nova UTMify → janela única → coorte; orgânico só com código; mantém 25,5% só como freio de pausa.
- Greco: sem Biblioteca da Meta o mapa dos Corretores é de página; ficha de oferta, zero verba.
- Disney: um estilo por anúncio; Reels com código é o único orgânico planejado.
- Escobar: uma só janela de leitura; 16ª rodada sem número; corrigido o alcance 28d (-6,2%).
- Stark: aviso do fim do teste não existe no código (entregue com prova, produto-1 aceita); coorte de 05/12 cobra a partir de 12/12.
- Bezos: 3★ iOS repete "carrega sem parar"; resposta pública de 28/11 sem lastro; IARC vence 11/12.
- Cardone: pacote único da página (Decisão 032).
- Shelby: decisões 043, 032 e 047 (Davi: Play/IARC); Friedman à reserva se mercado-3/-5 não vierem até 11/12 12h.

## Estado em 14/12 (10 reuniões; ronda do Shelby)
- **F-001** medição: 10 reuniões, 8ª noite do agendador sem o privado (resolução 040). Saída leve é a 048 (Arquivista grava só % e faixa); Turing, Escobar, Greco e Cardone pedem a mesma coisa. Cancelei como "fundida" `D-20261207-dados-1`, `D-20261123-dados-1`, `D-20261123-lojas-2`, `D-20261123-mkt-1` e `D-20261207-master-1`. Segue a pergunta 2 da ata de 14/12 (048 + Chrome da UTMify, 038).
- **F-005** carregando/login: sem 1★ novo de login; o 3★ do iOS de 28/11 está respondido no ar com "foi corrigido nas versões mais novas", frase sem lastro (Bezos achou, Stark confirmou: o 48a3ca3a/1.0.8 só encurta a espera da sessão, não o travamento ao editar manutenção). Pergunta 3 da ata de 14/12. Fecha com a versão em produção confirmada.
- **F-006** executores: **reaberto como suspeita**: o Vigia não tem registro desde 12/12 08h41 (5 rodadas); `D-20261214-master-2` (Ness, 15/12 12h). Fecha de novo com a prova.
- **F-008** landing → loja: **o bloqueio do "3º estilo" não existe**: F3-1 (10/12 23h37) e F4-1 (14/12 17h04) estão aprovados (4 estilos); o Disney concordou na r2. Sem gasto desde 09/12 e sem K<n> (`D-20261214-cria-1`), não há leitura. A 043 virou "pausado até 20/12 + gatilho em %" (`D-20261214-trafego-2`). Parado no Léo há 5 dias.
- **F-009** Corretores: a 032 (página) está sem resposta há 9 dias; 4 demandas soltas fundidas na `D-20261210-mkt-1` e a pergunta é a Decisão 2 de 14/12. Greco achou páginas públicas da Hotmart (a Biblioteca da Meta segue fechada): mapa de ângulos por página (`D-20261214-mercado-1/-2`).
- **F-002** modelo: estável, sem passo novo.
- **Registro do Conselho 14/12 (1 linha por fala):** Disney: mudou de posição (F3-1 já aprovado), recusou inventar K<n>; faltou F4-1. Turing: alcance 28d igual há 4 coletas (54.168 em 11 a 14/12), pede o Arquivista (048); refez a ordem UTMify → janela → coorte. Escobar: sem gasto desde 09/12, gatilho de religação em % com 3 portões. Stark: 1.0.8 (48a3ca3a) lê a sessão guardada em 2,5 s; aviso do teste (P-004) ainda sem leitor no código. Bezos: "corrigido" no ar sem lastro; guia e rascunho do Play trocados, aguardam OK. Greco: mapa de ângulos dos Corretores por páginas da Hotmart. Cardone: "um print por dia" + pacote de página. Mudanças de posição: Disney (3º estilo), Turing (a 048 é a única pergunta que destrava), Stark (o "carregando" do 3★ de 28/11 é outro sintoma).

## F-006 · fechado de novo (Ness, 16/12)
- O Vigia voltou: rodadas de 14/12 21h45 (linha no log, commit 5b7e105 junto do Quiz 01), 15/12 08h45 (d250fa5), 15/12 21h45 (e3a834d) e 16/12 08h50 (b4c9924). Causa do buraco de 12 a 14/12: pane da plataforma (Léo, 15/12 16h40). Prova em `demandas/entregas/D-20261214-master_auditor-de-entregas-1.md`. Reabre se o log passar de 1 dia sem rodada.

## F-010 · Assinar na hora x teste de 3 dias (1.0.9) (aberto, 17/12; dono Stark)
- **Origem:** decisão do Davi de 17/12 (`docs/PLANO_1.0.9_ASSINAR_NA_HORA.md`, branch `fix/codigo-amigo`; registro em `decisoes.md`): "Assinar o MinhaMoto Pro" cobra na hora (abre no anual) e só "3 dias grátis" abre o teste, que cai de 7 para 3 dias; o aviso do fim do teste passa a ser enviado. Nenhuma loja tem a 1.0.9; a prova de que o iPhone cobra na hora é do TestFlight, e se não cobrar a build não vai pra loja.
- **O que já está acertado (Conselho 17/12):** (a) coorte nova é outro funil: coorte por data de entrada e versão, a de 06–13/12 (7 dias) não se compara com a de 3 dias (Turing, Stark, Escobar concordam); (b) régua = pagantes por 100 instalações, iOS e Android separados, e só depois o % do teste→pago; coorte com menos de 30 = "sem veredito"; gatilho de matar do Stark: total de pagantes por instalação cai contra 06–13/12; (c) 4º portão de religação (Escobar): nenhum "7 dias grátis" no ar depois da 1.0.9; (d) benchmark certo: ≤4 dias 25,5% e 5–9 dias 37,4% (State of Subscription Apps 2026, mediana de todos os planos; Turing, 17/12); os 24,3%/22,3% que o Stark citou são do plano semanal.
- **Donos e demandas:** Stark (mapa de eventos por modo, `D-20261217-produto-1`; base de 7 e de 3 dias, `produto-2`; caça de "7 dias", `produto-3`); roteiro do dia da troca, `D-20261217-master-4` (Escobar, 22/12). Fecha quando a 1.0.9 estiver na loja e a coorte de 3 dias tiver 7 dias fechados e 30 testes; mata se o pago direto vier ~0% ou se os pagantes por instalação caírem.

## Estado em 17/12 (11 reuniões; ronda do Shelby)
- **F-001** medição: 11 reuniões, 9ª noite sem o privado; o teste de 17/12 falhou nas 4 vias (add_repo, `gh repo clone`, `gh api`, `git clone`). **Pela decisão do Léo de 15/12 a ponte 048 está liberada** (não é mais pergunta); falta o QG editar a tarefa do Arquivista (`D-20261210-master-2`, P1 18/12 12h). Quem pedia a 048 ao Léo (Turing, Escobar, Greco, Cardone) para de pedir.
- **F-005** carregando/login: 11 reuniões. Fato bom: o 1★ do Play 7b68d472 virou 5★ (1.0.6) depois de e-mail e resposta pública. Risco: o texto público dessa resposta ("Achamos precipitado", "lista de vitalícios") não segue o guia nem o NUCLEO; pergunta ao Léo de hoje. O 3★ iOS de 08/12 segue sem resposta há 9 dias; o "corrigido" de 28/11 segue no ar. Fecha com a versão em produção confirmada (iOS 1.0.7 no CEREBRO; Android sem registro).
- **F-008** landing → loja (MinhaMoto): **o MinhaMoto voltou a gastar em 15 e 16/12 sem registro de quem religou nem dos 3 portões da 043** (Escobar, Turing: o alcance 28d +17,4% em 15/12 bate). Pergunta ao Léo de hoje (foi de propósito?). Coorte 06–13/12 ~26 a 28% (parcial), pista e não prova; fecha em 20/12. 5 estilos aprovados em FAMILIAS.md (Disney e Escobar ainda falam em 4: `D-20261217-master-1`); falta K<n> (D-20261214-cria-1, Turing, bloqueada no privado).
- **F-009** Corretores: a 032 (página) segue sem resposta há 12 dias (3 reuniões+); entram a 053 (escala com freio) e a 058 (religar AP-4/AP-1), esperando a trava de caixa (059). Cardone repôs 3 ganchos "perder comissão" (mkt-3, aceita) e abre o lote G (D-20261217-mkt-1/-2).
- **F-002** modelo: estável, sem passo. **F-006** executores: fechado desde 16/12 (Vigia de 17/12 08h45 ok).
- **Registro do Conselho 17/12 (1 linha por fala):** Disney: F4-2 só muda o fecho, parecer pedido; alcance 28d +22,4% de 14 a 17/12, 99,9% anúncio. Turing: corrigiu o próprio freio (25,5% é ≤4 dias; 5–9 dias é 37,4%) e propôs a régua em pagantes por instalação; "Sinal de anúncio" (dias de gasto pelo alcance). Bezos: 1★→5★ de entrada; risco de tom no texto público. Greco: 6 de 6 páginas com garantia dão 7 dias, a nossa é 30; iniciativa "30 dias contra 7". Cardone: lote G "perder comissão". Stark: 1.0.9 do Davi (F-010). Escobar: religação sem registro; coorte por versão; 4º portão.
- **Mudanças de posição:** Turing (freio de 25,5% → 37,4% pro teste de 7 dias), Stark (régua de % pago direto → pagantes por 100 instalações; reconheceu a mistura de fontes), Escobar (retira o "28% passa por pouco"; 7% do CEREBRO vira "sem hora"; coorte por data e versão).

## Estado em 21/12 (12 reuniões; ronda do Shelby)
- **F-001** medição: 10ª noite sem o privado (4 vias recusadas). A ponte 048 está liberada pelo Léo (15/12); falta o QG editar a tarefa do Arquivista (`D-20261210-master-2`, cobrança 3). Turing já entrega com hora em toda % e propõe a saída que não depende do privado: RevenueCat → PostHog (decisão 3 do Davi).
- **F-005** carregando/login: **FECHADO por fato (Shelby, 21/12).** A condição era "versão em produção confirmada": iOS 1.0.9 (relatório da Apple) e Android 1.0.9 (5★ de 18/12 com versão e PostHog; o Davi confirma só o dia). O que sobra (3★ do iOS de 08/12 sem resposta, "corrigido" sem lastro, 3★ novo do Play de preço) segue na 050 e no F-010.
- **F-008** landing → loja: 2 anúncios legados gastando desde 15/12 sem teto escrito (043), sem K<n>; os 5 estilos ainda desenham "7 dias" (nenhum no ar). Pergunta 064 (os anúncios dizem "7 dias grátis"?) vai ao Léo hoje.
- **F-009** Corretores: 032 passa de 15 dias sem resposta; 053 e 058 também; compradores sem acesso (026). Decisões 1 e 2 de 21/12.
- **F-010** 1.0.9: a 1.0.9 está na loja desde 18/12 (textos de produto/regras/DESIGN corrigidos hoje). No PostHog, "Assinar" direto vende Android 0% e iOS <5%; a folha da loja confirma ~17% no Android (parcial) contra ~31% do mensal de 7 dias; a coorte de 3 dias ainda sem teste → pago. Dono Stark.
- **F-002** modelo: sem passo desde 07/12, dormente; fecho se ninguém falar até 28/12. F-006 e F-007 fechados.
- **Registro do Conselho 21/12 (1 linha por fala):** Disney: cartão que bate com a folha da loja (re-render só interno). Turing: "Assinar" direto 0% no Android; RevenueCat → PostHog. Bezos: 3★ do Play de preço (nota 4,05), 3 rascunhos sem OK. Greco: "janeiro prepara, março assina" (gancho de Corretores). Cardone: entrega antes da escala, 032 em 10 min. Stark: P-006 B (plano que abre), mudou a métrica pra teste → pago por plano e loja. Escobar: UTMify por API, regra de escala com 3 freios (o 3º é do Cardone).
- **Mudanças de posição:** Stark (métrica da P-006 B), Escobar (adotou o portão da compra de teste do Cardone), Turing (a diferença 12% × 13% é a hora, não erro).

## Estado em 24/12 (13 reuniões; ronda do Shelby)
- **F-001** medição: 11ª noite sem o privado (4 vias recusadas). **Ponte de % rodando:** `resumo-pct.json` gravado em 21, 22 e 23/12 (D-20261210-master-2 fechada). O que falta é a integração RevenueCat → PostHog (zero evento `rc_*` em 30 dias): vai ao Davi na 067 (pacote de 25/12). Sem ela o teste → pago por loja é "sem dado".
- **F-008** landing → loja (MinhaMoto): 064 sem resposta (4 diretores perguntam a mesma coisa: os 2 legados dizem "7 dias grátis"?); sem teto escrito (043, 6ª semana); cartão B re-render é a dívida do Disney; cartão A espera a P-006 B. Parado no Léo.
- **F-009** Corretores: 032 (página) com 21 dias sem resposta; 053 com 9 dias; UTMify deslogada desde 20/12 (a verba não sobe sem a leitura do dia); 2 compradores sem acesso (026). Vão no pacote de 25/12 (D1 e D2).
- **F-010** 1.0.9 (3 dias): anda. Coorte de 3 dias fecha em 26/12, leitura única do Turing em 27/12 08h (4 demandas dependem dela). Android: confirmou ÷ iniciou compra 26,5% (100+), iOS 39,4% (30 a 99), ensaio dos legados de 18 a 24/12; não comparar com o ~17% de 21/12 (a master-4 pede a Greco refazer a conta). P-006 B e as mensagens de cartão recusado (068) esperam o Davi.
- **F-002** modelo: dormente; fecho em 28/12 se ninguém falar.
- **Registro do Conselho 24/12 (1 linha por fala):** Disney: cartão B no ar-zero (re-render, F2-1 primeiro), nada sobe. Turing: integração RevenueCat → PostHog ou a hipótese morre; leitura única de 27/12 com corte 26/12 23h59. Escobar: portão de 26/12 (verba nova só com coorte de 3 dias ≥ 25,5% por loja, n ≥ 30). Stark: cartão recusado sem aviso no app (mensagens da loja desligadas desde 16/11). Bezos: 1–3★ com OK em 72 h; 3★ do Play sai da janela em ~27/12. Greco: "quem abre no mensal vende" (conta a refazer, ver F-010). Cardone: lote J (janeiro prepara, março assina).
- **Mudanças de posição:** Turing (corte e hora da leitura única fixados; deixou de esperar 26/12 sem data), Escobar (comparar só com 25,5%, nunca 37,4%), Bezos (matou a aposta "Loja sem promessa quebrada").

## Estado em 28/12 (plano da semana; ronda do Shelby)
- **F-002** modelo: **FECHADO em 28/12.** Sem passo desde 07/12 e ninguém falou até hoje, como avisado nas atas de 21/12 e 24/12. Reabre só com pedido novo (SEU modelo vira ideia de depois).
- **F-009** Corretores: 053 sem resposta há 13 dias; 032 há mais de 3 semanas; UTMify sem dado desde 26/12 ~20h35. Meta, 21 a 27/12: custo por compra ~49% do teto, lucro por dia ~15% da meta (plano esperava 13%: bateu). Plano de 28/12: D-20261228-master-1 (Escobar) e -3 (Cardone).
- **F-010** 1.0.9 (3 dias): semana de 21/12 fechou em 22% do alvo (esperado 10% a 15%). A coorte de 3 dias fecha em **29 e 30/12** (Arquivista, leitura 27/12 21h29), não em 26/12 como a ata de 24/12 dizia. Portão de verba do app em 30/12. Plano de 28/12: D-20261228-master-2 (Stark).
- **Registro do plano de 28/12:** pacote de 25/12 segue sem resposta (3 dias); o recado de hoje leva só a 053.

## Estado em 28/12 (14 reuniões; r1/r2 e ronda do Shelby)
- **F-001** medição: 15ª noite sem o privado (acesso bloqueado pra tarefa agendada; o Léo precisa abrir tarefa nova em chat novo com os 2 repositórios). Ponte de % rodando. **067 (RevenueCat → PostHog) há 6 dias sem resposta**; zero evento `rc_*` em 30 dias. Sem ela, "teste → pago por loja" de 30/12 é "sem veredito".
- **F-008** landing → loja (MinhaMoto): **064 há 7 dias sem resposta, 5 diretores perguntam a mesma coisa**; 043 sem teto; cartão B (render) vira dívida na Mesa (D-20261228-master-5). Parado no Léo.
- **F-009** Corretores: 053 há 13 dias, 032 há 25, 026 (2 compradores sem acesso), UTMify sem dado desde 26/12. Meta, 21 a 27/12: lucro/dia ~15% da meta, custo por compra ~49% do teto. A Meta **não** é teto nem piso da UTMify (sentido varia: +40% em 02/12, −40% em 19/12, bate em 25/12). Parado no Léo e na Ana Paula.
- **F-010** 1.0.9 (3 dias): anda. Coorte fecha em 29 e 30/12 (data do robô, não a minha de 26/12). Portão de 30/12 (25,5%, n ≥ 30 por loja, carência fora). P-006 B só segue ao Davi se o Android ler < 25,5%. **F-002** fechado em 28/12.
- **Registro do Conselho 28/12 (1 linha por fala):** Disney: cartão B pronto antes do portão (preparo; nada sobe). Turing: teste → pago por loja sem o privado; fator Meta÷UTMify só com 7 dias. Bezos: OK de classe pro Ted (vai em 01/01). Greco: IPVA SP só com documento em dia, só pesquisa; "quem abre no mensal vende" caiu. Cardone: J2 (texto sim, no ar não). Stark: P-006 B com número de 30/12. Escobar: dia sem UTMify com fator de 7 dias.
- **Mudanças de posição:** Greco (retirou "o mercado abre no mensal"), Stark (cartão novo só com OK do Léo; decisão de 23/12 prova a oferta, não o texto da loja), Escobar (retirou o +7,0% do alcance), Turing (origem só se a ponte cortar; erro dele nas conferências), Disney (cartão B pronto só guardado).

## Estado em 31/12 (15 reuniões; r1/r2 e ronda do Shelby)
- **F-001** medição: 16ª noite sem o privado (403 pra tarefa agendada; só o QG ou o Léo, com tarefa nova em chat novo e os 2 repositórios). Ponte de % rodando (leitura 30/12 21h31). **067 (RevenueCat → PostHog) há 9 dias sem resposta**; zero evento `rc_*` em 30 dias (Turing, 31/12, 3ª vez). Novo: o robô conta testes por loja mas **não separa pagamento por loja**; o Shelby decidiu SIM em 31/12 (`D-20261231-dados-1`) e o QG executa (`D-20261231-master-3`, 04/01).
- **F-008** landing → loja (MinhaMoto): **064 há 10 dias sem resposta, 6 diretores perguntam o mesmo** (Disney, Turing, Escobar, Stark, Bezos, Cardone indireto). **Piorou:** F4-1 e F2-1 foram ao ar em 28/12 (~34% do gasto do dia) sem registro de quem ligou nem de qual cartão, e o cartão desses estilos ainda desenha "7 dias grátis" (mm.py:392-397); o cartão B só existe renderizado no F2-1, guardado. Vira D1 do fechamento de 31/12. 043 sem teto escrito.
- **F-009** Corretores: 053 há 16 dias, 032 há 28, 026 (2 compradores sem acesso), UTMify sem dado desde 26/12; **Kavoo-Base suspendia em 31/12 17h41 (069) e ninguém no repositório sabe se renovou** (Moneypenny confere pelo Gmail em 01/01 09h, `D-20261231-mkt-1`). Meta, 23 a 29/12: custo por compra ~54% do teto (era ~49%), lucro/dia ~10% da meta (era ~13%): anda pra trás. Cardone e Escobar convergiram: degrau 1 da 053 só depois da compra de teste dos 8 checks.
- **F-010** 1.0.9 (3 dias): portão de 30/12 saiu **sem veredito por loja** (sem pagamento por loja no robô, privado 403). Semana de 21/12 fechou em 22%; a de 28/12 está em 5,0% no 3º dia (<30; cobranças concentradas em 31/12 e 01/01, hipótese). P-006 B não vai ao Davi: fica como está até haver n ≥ 30 por loja contra 25,5%.
- **Registro do Conselho 31/12 (1 linha por fala):** Turing: pagamento por loja no robô ou tudo "sem veredito"; discordo do piso de 15%. Disney: "OK vira 1 clique" (pacote de texto dos 5 estilos guardado); 064 pesa mais porque F4-1/F2-1 estão no ar. Bezos: OK de classe pro Ted; Apple 12/01 em 12 dias. Greco: IPVA de janeiro por estado com a condição na peça (SP 11 a 22/01, PR 12 a 18/01). Cardone: checkout provado antes de verba. Stark: cartão recusado não morre calado (068). Escobar: "quem ligou, o que ligou" antes do dinheiro.
- **Mudanças de posição:** Cardone (aceita fechar a trafego-2 com sinal SEM DADO), Escobar (degrau 1 só depois da compra de teste), Turing (sem leitura por loja, escreve "sem dado + quem libera" em vez de esperar).
