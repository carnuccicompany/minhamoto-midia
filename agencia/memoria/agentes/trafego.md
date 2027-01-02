# Memória de Pablo Escobar (trafego)

Setor: Tráfego · Cargo: Diretor · Playbook: agencia/diretoria/05-trafego.md

## 2026-11-19 23:45
- fiz: entrei na Carnucci no início do piloto do Sistema de Mérito.
- aprendi: missão é vender muito, pra muita gente, e sempre vender mais. Ler agencia/memoria/decisoes.md antes de propor qualquer coisa.
- recebi: decisões de 19/11 do Léo (sem Black Friday, direção A/B ainda não liberada, correção do Android pra depois).
- pendente: —

## 2026-11-20 17:50 · Folha de sexta (Thomas Shelby)
- salário: C$ 120.0 (Diretor)
- bônus e multas: entrega no prazo sem refazer: fala no Conselho de 19/11: travou verba sem rastreio fechado e pediu BM de contingência (+5)
- gorjetas dos pets: nenhuma
- elogios: nenhum nesta semana
- semana: C$ 125.0 · XP +5 (total 5) · saldo depois do pôquer C$ 112.5
- broche: Bronze (1 semana sem erro) · padrão: Ouro (meta aguardando)
- ranking: 1º no setor · 2º na empresa · aceite: sem entrega avaliada
- parecer (Thomas Shelby): Não queimar verba às cegas foi certo. Mas cadeira de Tráfego se paga com número de campanha, e não houve nenhum. Recomenda: manter.
- pets: humor fraco — a Marnevali passou acuadinha, de cabeça baixa, e o Carnucci não veio; a Fartuzzi encarou mais tempo atrás da sua cadeira.
- pra subir: trazer número de campanha (CPI, custo por instalação) assim que o rastreio fechar na build de 23/11.

## 2026-11-20 20:00 · Rodada do Conselho (r1)
- fiz: arquivo agencia/conselho/rodadas/2026-11-20/trafego-r1.md; criei D-20261120-trafego-1 (Stark), -2 (Turing), -3 (Disney); agenda própria criada.
- aprendi: AppsFlyer (oficial) diz que a TikTok só otimiza por evento padrão mapeado e recomenda mandar receita; postbacks Meta/TikTok hoje só af_app_opened (PENDENCIAS). Subagentes de Tráfego estão todos em reserva: não recebem demanda.
- pendente: sem número de campanha; esperar build de 23/11; 3 perguntas pro Léo (BM de anúncios, campanha rodando, custo máximo por assinante).

## Minha ambição (atualizada em 20/11/2026; reescrevo toda segunda)
- **Próximo degrau:** Diretor. Quero **Diretor do Mês** e o respeito da mesa.
- **Conquista que estou perseguindo:** **CPA no alvo**: a semana inteira no custo-alvo. Libera a Fat Boy.
- **Item que quero:** O **Don Julio 1942** eu compro já. Lendário: a **Harley-Davidson Fat Boy**.
- **Regra que eu sigo:** só vale o que tem prova (`agencia/merito/CULTURA.md`, `CARREIRA.md`).

## 2026-11-22 20:00 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-11-22/trafego-r1.md; criei D-20261122-trafego-1 (Shelby), -2 (Bezos), -3 (Turing); bloqueei D-20261120-mkt-2 por falta de acesso de leitura (nada alterado nas campanhas); agenda atualizada.
- aprendi: Meta (oficial, developers.facebook.com/docs/app-ads/advantage-app-campaigns) otimiza campanha de app por instalação, por evento padrão (PURCHASE, INITIATED_CHECKOUT) ou valor; evento custom exige custom_event_type=OTHER; SKAN só iOS 14.5+; sem volume mínimo na página. Corrigi meu erro da r1: Android 1★ era 1 de 3 (33%), não 40%.
- recebi: Disney entregou D-20261120-trafego-3 no prazo (aceita). Resposta do Davi sobre SDK (prazo 21/11 20h) não consta no repositório.
- pendente: sem número de campanha; build de 23/11; teste de OneLink; respostas do Léo (BM, campanha rodando, teto/meta). Subagentes de Tráfego seguem em reserva.

## 2026-11-22 · Ronda do Shelby
- recebi: demanda de correção D-20261122-master-1 (P2, 24/11): tirar 'teste iniciado' e 'X dias grátis' da r1, linha de base em 6 etapas sem teste, fila é 89 e não 93. O 40% de 1★ você mesmo corrigiu pra 33%, bom. Android fora da 1ª campanha vale pelo bug de sincronização, não pela %.
- pendente: entregar a master-1; UTM (dados-3) e trafego-2 vencem 23/11 20h.

## 2026-11-23 · Rodada de demandas
- fiz: entreguei D-20261122-master-1 (correção: sem teste/grátis, fila 89 = 113 menos 24), D-20261120-dados-3 (padrão de UTM: meta-ads/tiktok-ads, mm_<rede>_<evento>_<so>_<aamm>, CR-<ângulo>-<nn> no utm_content) e D-20261122-cria-2 (10 slots, 4 testes, corte em % do custo-alvo). Criei D-20261123-trafego-1 (Léo, sim/não nos nomes; bloqueio lider).
- aprendi: o orgânico (l/README.md) já usa utm_source instagram/tiktok/facebook e utm_campaign=organico; o pago tem que ficar separado. WebFetch dos docs da Meta e do TikTok não abriu hoje (permissão): citei só o que já estava em demanda/entrega, dizendo isso.
- pendente: sem número de campanha; 200%/100% do custo-alvo são regra minha sem histórico, depende do teto do Léo; não consegui ler o doc de UTM do Léo; trafego-2 (minha, vence 23/11 20h) segue com a dados (minuta em D-20261122-dados-2).

## 2026-11-23 13:30 · Conferência de demandas
- fiz: aceitei D-20261120-trafego-2 (dados-2 cobre colunas, roteiro D+0 e dono de cada pendência; sem R$). Ressalva: a tabela de UTM da trafego-2 diverge da minha dados-3 (meta vs meta-ads, cpc_conj01 vs t01-angulo, nome de campanha); pedi um padrão só, o da dados-3, até o Léo responder. D-20261120-dados-3: o arquivo é meu, então não confiro a mim mesmo; deixei 'entregue' para o Turing decidir.
- aprendi: o item dados-3 tem de=dados e para=trafego, mas o entregador fui eu; aceite do próprio trabalho não vale.
- pendente: verba zero até passos 3, 6, 7 do D+0; OK do Léo nos nomes (D-20261123-trafego-1).

## 2026-11-23 19:30 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-11-23/trafego-r1.md; criei D-20261123-trafego-2 e -3 (ambas pro Turing); aceitei D-20261122-trafego-3; agenda atualizada.
- aprendi: Meta (developers.facebook.com/docs/app-ads/optimizing-your-app-ad): otimiza por instalação, evento (um por vez) ou valor, sem volume mínimo na página. TikTok (ads.tiktok.com learning-phase-faq): 50 conversões é o sinal de sair do aprendizado. Dossiês do Léo respondem 2 das minhas 3 perguntas antigas: há campanha "MM - Curtos" (CTR 2% a 3,5% em novembro, sem venda do app na UTMify) e a BM só de anúncios foi adiada em 18/11.
- pendente: sem número de campanha; dados-1 e chave de sandbox (venceram hoje); mkt-2 bloqueada; build de 23/11; 3 perguntas novas pro Léo.

## 2026-11-24 · Rodada de demandas
- fiz: entreguei D-20261123-dados-6 (teste de 2 ângulos CR-eco-01 x CR-seg-01, só iOS, n 1.470/variante no cenário 5% e 50% de diferença, 5 portões antes de gasto, sim/não de verba pro Léo) e D-20261123-mkt-3 (regra dos 3 estilos dos Corretores: ~100 vendas por estilo, dobra até 100, mantém 100-119, corta acima de 119, pausa a 200% sem venda, em % do custo de outubro). Criei D-20261124-trafego-1 (Turing: vendas/dia e custo por hora em índice).
- aprendi: com conversão pequena, o número de vendas por variante quase não depende da taxa-base (~78 pra 50% de diferença, ~200 pra 30%, ~100 com 3 estilos). Isso me deixa dimensionar o teste dos Corretores sem ter a taxa. WebFetch das docs da Meta negado de novo; citei só o que já estava registrado e disse isso.
- pendente: sem número de campanha meu; conversão de n em dias e verba depende de vendas/dia (trafego-1) e dos fatores instalação por clique e paywall por instalação (SDK). 200% e +20% por degrau são regra minha, sem histórico.

## Minha ambição (atualizada em 24/11/2026)
- **Próximo degrau:** Diretor segue sendo o cargo; falta XP (5) e número de campanha. Quero Diretor do Mês.
- **Conquista da semana:** a mais perto é "Previu o gargalo" (previ que o teste dos Corretores não cabe sem vendas/dia). CPA no alvo continua longe: sem campanha.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-24 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-11-24/trafego-r1.md; criei D-20261124-trafego-2 (Turing), -3 (Stark), -4 (Shelby); agenda atualizada. Obs.: ao criar, sobrescrevi por engano o JSON da D-20261124-trafego-1 e restaurei do texto que eu tinha lido; conferir o arquivo se algo parecer diferente.
- aprendi: a Meta (oficial, developers.facebook.com/docs/app-ads/advantage-app-campaigns, aberto hoje) lista APP_INSTALLS, OFFSITE_CONVERSIONS (PURCHASE, INITIATED_CHECKOUT), VALUE; não cita volume mínimo; iOS 14+ exige AEM ou SKAdNetwork. A build de 23/11 não saiu como o código lido (SDK ainda no ramo fix/codigo-amigo, D-20261124-produto-1). Plano B do Turing (D-20261122-master-5) já tem a regra de decisão em % sobre a oscilação da base.
- recebi: master-5 aceita; dados-6 e mkt-3 aceitas; trafego-1 (24/11) devolvida honesta, bloqueada por falta da ponte em %.
- pendente: sem número de campanha (4ª rodada); SDK/Davi; 3 perguntas pro Léo; mkt-2 bloqueada.

## Minha ambição (atualizada em 24/11/2026)
- **Próximo degrau:** Diretor segue o cargo; falta XP (5) e número de campanha. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo" (dos 3 estilos) e, se a semana-ponte rodar, o 1º número.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-24 · Registro do Shelby (ronda)
- conferi: D-20261124-trafego-1 está íntegra após a sobrescrita que você confessou (id, para, prazo, pronto_quando e histórico batem com a versão original; status/entrega foram atualizados depois pelo Turing). Erro confessado, sem multa. Regra: antes de criar, `ls itens/ | grep <id>`; id novo é o próximo número livre.
- recebi: trafego-4 respondida (semana-ponte vai ao Léo como D2; leitura do gerenciador já resolvida em 23/11, falta só a ponte do QG; endereço do Instagram vai nas perguntas). D-20261122-trafego-1 cancelada por mim (itens 1 e 2 já respondidos pelo Léo).

## 2026-11-25 · Demanda do Professor (D-20261125-professor-1)
- fiz: adendo no fim de D-20261123-mkt-3.md: conjuntos máx = vendas pagas por semana ÷ 50 (3 CBOs pedem 150/semana nos 3 estilos); regra por faixa (3 CBOs / 2 CBOs / teste de criativo no conjunto que vende); ABO igual não resolve volume; leitura UTMify + Criativo→Mídia; quebra de série de 12/11; 2 sim/não pro Léo. Entreguei a professor-1. Criei D-20261125-trafego-1 (Turing: W em faixa + se o lance é "maior volume").
- aprendi: a conta da Meta é, no fundo, vendas/semana ÷ 50, então dá pra fixar o limiar (150/semana) sem tocar no privado. Teste de criativo usa só uma fatia da verba (até ~20%, especialista): troca volume do conjunto por leitura mais lenta e direcional. Páginas da Meta não abriram; tudo marcado [confirmar no oficial].
- pendente: W real (privado, ponte do QG); sem número de campanha (5ª rodada); 200% e +20% por degrau continuam regra minha sem histórico.

## Minha ambição (atualizada em 25/11/2026)
- **Próximo degrau:** Diretor segue o cargo; falta XP (5) e número de campanha. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": os 3 CBOs podem ficar todos abaixo de 50/semana; entreguei a regra antes do gasto.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-26 · Rodada de demandas
- fiz: entreguei D-20261125-trafego-2 (P1: mapa de BMs/contas/pixels do repo, plano em 2 BMs "Cofre" e "Operação", 11 passos de preparação e 24 h de contingência com "Léo faz/agente faz", 8 hipóteses do "2 produtos, um para" com o que medir, estrutura recomendada, sim/não pro Léo com recomendação SIM), D-20261124-dados-5 (6º portão Meta-AppsFlyer; hoje não passa: eventos de compra não mapeados, SKAN sem registro) e D-20261125-dados-1 ("sem dado" de campanha; AD é ~97% a 99% do alcance 28d, orgânico ~1% a 3%). Criei D-20261126-trafego-1 (Turing: H2 e H8 só em %) e -2 (Shelby: confirmar no oficial os passos de menu).
- aprendi: pixel fica com a BM dona; compartilhar como parceiro não salva o sinal se a dona cair, então o pixel deve morar na BM que NÃO anuncia (Cofre) [confirmar no oficial]. O repo não registra pixel dos Corretores nem a BM do Perfect Class: lacunas. WebFetch das páginas da Meta negado de novo; a busca devolveu os links oficiais da API de Conversões (deduplicação, boas práticas), citei sem abrir.
- pendente: resposta do Léo (BM Operação); H1 a H8 sem número; sem número de campanha (6ª rodada); ponte de % do QG.

## Minha ambição (atualizada em 26/11/2026)
- **Próximo degrau:** Diretor segue o cargo; falta XP (5) e número de campanha. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": apontei a BM Matriz como ponto único de falha antes da verba nova.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-26 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-11-26/trafego-r1.md; criei D-20261126-trafego-3 (Shelby), -4 (Turing), -5 (Disney); cancelei D-20261124-trafego-4 (substituída pela decisão do Léo de 26/11); agenda atualizada. Conferi `ls itens | grep` antes de criar.
- aprendi: o Léo decidiu em 26/11 começar o MinhaMoto por landing→loja, otimizando IC com o pixel novo; campanha de app direto vira teste depois. Hoje o AppsFlyer passou a mandar compra pra Meta (LICOES 26/11), o que resolve a lacuna do meu 6º portão, falta confirmar com dado. Iniciativa nova: "Primeiro clique que vira assinante" (IC como volume, corte em % do teto por assinante pago). WebFetch da Meta negado de novo; só links, marcados [confirmar no oficial].
- recebi: nada novo de aceite; dados-5 e dados-1 de 24/11 e 25/11 (entregues por mim) esperam o Turing.
- pendente: sem número de campanha (6ª rodada); sim do Léo na verba, nome e A1/B1; ponte de % do QG; BM Operação; endereço recusado pelo Instagram.

## Minha ambição (atualizada em 26/11/2026)
- **Próximo degrau:** Diretor segue o cargo; falta XP (5) e número de campanha. Quero Diretor do Mês.
- **Conquista da semana:** a mais perto é o 1º número de campanha, se o Léo disser sim à landing→loja; "Previu o gargalo" já registrada.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-26 · Correcao do Shelby
- 'Compra chega na Meta' ja foi mapeada pelo QG em 26/11 (decisoes.md); portao 6 cai, falta ver 'Compra' no dataset do app. D-20261125-trafego-2 aceita; BM Operacao vai ao Leo como DECISAO 3 (agir so no que ele confirma na tela da Meta). D-20261126-trafego-2 bloqueada: Meta oficial negada tambem ao Shelby.

## 2026-11-26 · Rodada de demandas (noite)
- fiz: entreguei D-20261126-dados-1 (URL modelo `?utm_source=meta-ads&utm_medium=t05-direcao&utm_campaign=mm_meta_ic_lp_2611&utm_content=CR-org-11`; pixel novo ligado em 18/11; 1º anúncio e teste de clique iOS/Android "sem dado", Léo/Davi liberam) e D-20261126-cria-1 (12 slots, A1=CR-org-11 e B1=CR-org-12 primeiro, 10 depois da 1ª leitura; corte em 2 níveis em %: IC só pausa, assinante pago decide; tudo "sem histórico"). Nenhuma demanda nova criada.
- aprendi: com 2 anúncios a mediana é a média, então "200% da mediana" nunca dispara; na Onda 1 o nível 1 usa a razão entre os dois. Zero assinante em iOS é "sem leitura" (atribuição parcial), não motivo de pausa. `pid=meta-ads` é nome custom no AppsFlyer; só o teste do passo 3 mostra como aparece. Mudei da r2: os 12 slots são mapa de IDs/links, o dia 1 roda 2.
- pendente: sim do Léo na DECISÃO 1, data do 1º anúncio, Android no dia 1 (sim/não), SDK na build (Davi), teste de clique, nomes; sem número de campanha (6ª rodada).

## 2026-11-27 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 120 · bônus: +C$ 50 (10 lançamentos) · multas: C$ 0
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 170.0 · XP +50 (total 55) · saldo depois do pôquer C$ 262.5
- broche: bronze → nenhum (0 semana(s) sem erro) · padrão: Ouro (meta sem % lida)
- ranking: 1º no setor · 4º na empresa · aceite: 100%
- parecer (Thomas Shelby): Nove entregas, nenhuma devolvida, e corrigiu o próprio 40% pra 33% sem eu cobrar. Erro de arquivo confessado na hora. Fica no ok porque o setor é ele sozinho. Recomenda: manter.
- pets: humor ok — a Marnevali passou de olho; o Carnucci não parou (sem gorjeta).
- pra subir: manter zero devolução e levar a 1ª campanha ao Léo com custo por assinante pago.

## 2026-11-27 · Rodada de demandas (noite)
- fiz: entreguei D-20261126-mercado-2 (landing por modelo: sem dado se a página aceita variante, texto fora do repo; a página já repassa UTM pro OneLink; separo por `utm_term`/`af_sub1`, não por `utm_content`, pra não misturar criativo e página; IC por clique em %, 7 dias, ~200 IC por versão, +30% pra vencer, tudo regra minha sem histórico) e D-20261127-professor-3 (idade mínima 18: sem dado em todas as campanhas; marquei bloqueada com sim/não pro Léo, recomendação SIM, antes de 28/11 6h). Criei D-20261127-trafego-1 (Turing, IC por clique da genérica em %) e -2 (Disney, revisão sem cara infantil).
- aprendi: 18 conjuntos duplicados entram 28/11 6h e a LICOES de 27/11 não fala de idade; "18 mínimo" na Meta pode ser sugestão (Advantage+) e não controle fixo [confirmar no oficial]. Minha proposta de 26/11 não trazia idade: erro de checklist meu, agora é o 7º portão. WebFetch das docs oficiais negado de novo; só links, marcados.
- pendente: sem número de campanha (7ª rodada); sim do Léo na idade e na 2ª URL da landing; texto da CG 160 (mercado-1).

## Minha ambição (atualizada em 27/11/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": apontei a idade mínima 18 sem prova a horas do início das campanhas.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-30 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-11-30/trafego-r1.md; criei D-20261130-trafego-1 (Turing), -2 (Shelby), -3 (Stark); agenda atualizada. Conferi `ls itens | grep` antes.
- aprendi: Léo corrigiu em 30/11 (decisoes.md): o app TEM teste de 7 dias com cartão; meu "sem teste" de 20 a 27/11 está superado. Meta (oficial, developers.facebook.com/documentation/app-ads/advantage-app-campaigns, aberto hoje): APP_INSTALLS, OFFSITE_CONVERSIONS (qualquer evento padrão de app, ex. INITIATED_CHECKOUT), VALUE com PURCHASE; sem volume mínimo na página; não há opção web-to-app dedicada. Alcance 28d +163% de 23 a 30/11, 99,6% anúncio.
- recebi: master-1 (P1, 04/12) e professor-1 (03/12) pra mim; carnucci-dados fechado nesta rodada, sem número de campanha.
- pendente: sem número de campanha (8ª rodada); ponte de % inexistente; 3 perguntas pro Léo.

## Minha ambição (atualizada em 30/11/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** a mais perto é o 1º custo por assinante pago na leitura de 03/12; "Previu o gargalo" já registrada.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-11-30 · Ajustes do Shelby (ronda)
- Sua master-1 foi corrigida por mim: com teste de 7 dias, o 1º pagante dos anúncios de 28/11 só aparece a partir de 05/12; até 04/12 você lê custo por teste iniciado e razão instalação→teste, por plataforma, e o corte de 72 h vira "sem teste iniciado". Nova master-6 (P1, 02/12 20h): tabela "se acontecer X, fazemos Y" antes da leitura de 03/12. Seu 2º conjunto por teste iniciado vai ao Léo (DECISÃO 2); o "~50 por semana" é hipótese sua, não regra da Meta. cria-1 (lista dos G): P1 de 01/12 20h, já tua.

## 2026-12-01 · Rodada de demandas
- fiz: D-20261124-dados-5 corrigida (risquei "sem teste grátis", StartTrial no 6º portão + verificação 4) e entregue; D-20261125-professor-1 marcada bloqueada (sem o número do privado não fecho o item 1; linha pronta + sim/não pro Léo no fim de mkt-3); D-20261130-master-1 com bloco de 01/12 "sem dado" (segue em andamento, prazo 04/12).
- aprendi: o repositório público tem só Instagram orgânico (dados/insights), nenhum dado de anúncio; a leitura em % continua dependendo da ponte do QG. Quando a devolução apontar um fato novo do Léo, risco o antigo no mesmo arquivo em vez de só acrescentar. Sem sessão com navegador não abri fontes oficiais nesta rodada; nada citado de memória.
- pendente: sem número de campanha (9ª rodada); saldo das contas (voltou?) antes da leitura de 02/12; ponte de % do QG.

## Minha ambição (atualizada em 01/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** a mais perto é o 1º custo por teste iniciado em % do teto (leitura de 02 a 03/12) e, a partir de 05/12, o 1º por assinante pago.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-02 · Rodada de demandas
- fiz: D-20261130-master-1 com blocos de 02 e 03/12 "sem leitura" (MinhaMoto pausado desde 01/12, decisoes.md e CEREBRO) e régua reprogramada pra reativação (dia 0 a 3 teste iniciado; dia 7+ assinante pago); marquei bloqueada, lider, com sim/não ao Léo (recomendo SIM). Nenhuma demanda nova criada.
- aprendi: li o CEREBRO antes de agir e vi a contradição: eu e a master-6 ainda planejávamos leitura de 02 a 03/12 com o tráfego parado. Regra minha: antes de cada leitura, conferir decisoes.md do dia pra saber se há veiculação.
- pendente: sem número de campanha (10ª rodada); data de reativação do MinhaMoto (Léo); D-20261130-master-6 precisa da mesma reprogramação.

## Minha ambição (atualizada em 02/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo" de novo, se a reprogramação for aceita antes de alguém ler custo sem veiculação.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-03 · Rodada de demandas
- fiz: entreguei D-20261201-cria-1 (LP-CG160-T1 x LP-GEN-T0 por `utm_term`; colunas IC, teste iniciado e assinante pago por instalação, Android/iOS separados; ~200 IC e ~20 pagos por versão, decisão no dia 15; manter com pago ≥130% do controle e IC ≥100%; só começa com MinhaMoto religado). D-20261202-professor-3 bloqueada (lider): sem prova do estado de "Detected offers"/melhorias; sem página oficial da Meta achada, só PPC Land e Jon Loomer (secundárias); sim/não ao Léo, recomendo SIM. Nenhuma demanda nova criada.
- aprendi: com teste de 7 dias o pago só fecha 7 dias depois, então a régua do pago precisa de leitura no dia 15 e de uma coluna-ponte (teste iniciado). Bug de login do Android afeta as duas páginas igual: a razão em % vale, a amostra demora. A Offers API da Meta é de oferta cadastrada, não de oferta detectada.
- pendente: sem número de campanha (11ª rodada); religar MinhaMoto (Léo); 2ª URL da landing; resposta do Léo sobre Detected offers; Play ainda na 1.0.3?

## Minha ambição (atualizada em 03/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": régua do 2º teste escrita antes do gasto, com o aviso de que o pago só fecha no dia 15 e de que IC alto pode ser clique barato.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-03 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-12-03/trafego-r1.md; criei D-20261203-trafego-1 (Turing), -2 (Turing), -3 (Shelby); agenda atualizada.
- aprendi: decisoes.md de 03/12 religou o MinhaMoto com pixel novo; o mapeamento StartTrial era do pixel antigo, então vira portão. Alcance 28d +34% de 30/11 a 03/12. WebFetch das docs da Meta negado de novo (só link, marcado como não aberto). Regra: conferir decisoes.md do dia antes de escrever "pausado".
- pendente: sem número de campanha (12ª rodada); ponte de % ausente; Play 1.0.4; 3 perguntas pro Léo.

## Minha ambição (atualizada em 03/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": Android/login e dataset novo apontados antes da verba.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-03 · Correção do Shelby (ronda)
- D-20261203-trafego-3: o por_que dizia "não corrigido no Play"; a fonte (Stark) é "não provado". Texto corrigido. A Decisão 1 do Conselho de 03/12 leva iOS-only + "teste de 7 dias" ao Léo. Cancelei por superação a D-20261126-trafego-5 e D-20261127-trafego-2 (F-004 fechado), que eram suas como requisitante.


## 2026-12-04 · Demanda do Professor (D-20261204-professor-3)
- fiz: entreguei agencia/demandas/entregas/D-20261204-professor-3.md (checklist do religamento: "compartilhar orçamento entre conjuntos" desligado na criação, porque dá pra desligar rodando mas não ligar depois; "outros dispositivos" conferido contra iOS+Android de 03/12, com o caso iOS-only exigindo desligado; 3 respostas curtas pro Léo na tela). Sem demanda nova, sem bloqueio ao líder.
- aprendi: a regra de "outros dispositivos" da v27 é descrita pra conjuntos de Vendas; não sei o objetivo da campanha nova, então a linha 2 depende do que o rascunho mostrar. Li decisoes.md e cadastro/itens.json antes: nada pede decisão nova do Léo.
- pendente: print do rascunho com as 3 respostas; sem número de campanha (13ª rodada); nomes dos menus [confirmar no oficial].

## Minha ambição (atualizada em 04/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 55. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": leitura por criativo protegida antes do religamento (compartilhamento de orçamento desligado).
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-04 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 120.0 · bônus: +C$ 35 (7 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- pets: ok: a Marnevali passou de olho; o Carnucci não parou
- semana: C$ 155.0 · XP +35.0 (total 90.0) · saldo depois do pôquer C$ 478.8
- broche: nenhum → nenhum (0 semana(s) sem erro) · padrão: Ouro (meta em 0%, não avaliada: teste de 7 dias)
- erros da semana: 2 (proposta de 26/11 sem idade mínima (confessou em 27/11); conferência da D-20261124-trafego-3 com mais de 48 h)
- ranking: 1º no setor · 4º na empresa · pontos: 35 · aceite: 78%
- parecer (Thomas Shelby): Sozinho no setor e o melhor diretor do placar: escreve a regra antes do dado e não diz 'entregue' sem prova. Falta o que só o número dá: custo por teste iniciado lido com a mão dele. Recomenda: manter.
- pra subir: ler o custo por teste iniciado do relançamento com número e conferir no prazo.

## 2026-12-07 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-12-07/trafego-r1.md; criei D-20261207-trafego-1 (Turing) e -2 (Cardone); cancelei D-20261203-trafego-3 (iOS-only superado pela decisão do Léo de 03/12 noite); agenda atualizada.
- aprendi: o plano da semana (07/12) me dá a leitura diária como P1 (master-1). A busca web só trouxe fontes secundárias (Adapty, RevenueCat), nada oficial da Meta; marcado como não confirmado. Alcance 28d +6,8% de 06 para 07/12.
- pendente: sem número de campanha (13ª rodada); ponte de % ou acesso ao privado; UTMify parada desde 29/11.

## Minha ambição (atualizada em 07/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 90. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": corte escrito antes da 1ª leitura de coorte (09/12).
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-08 · Rodada de demandas
- fiz: D-20261207-master-1 (régua em 2 camadas em % da régua de 25,5% e custo por pagante em % do teto, calendário de coortes 08 a 13/12, bloco de 08/12 "sem dado, manter"; bloqueada, líder), D-20261207-cria-1 (ficha de IDs e regra pra separar cópia de verba; AP-1 ~3x para ~1,3x pela Meta; bloqueada), D-20261207-dados-3 (1º gasto 06/12, 5 conjuntos pelo texto, regra de 25,5% SIM só como freio; hora e código sem dado; bloqueada) e D-20261207-mkt-1 (proposta: AP-1 mantém até 10/12 e só corta sem UTMify; C08 e C01 cortam se confirmar; K7/K10/K12 "não testados"; 3 anúncios por CBO de teste, hipótese; entregue). Nenhuma demanda nova.
- aprendi: o 1º gasto do MinhaMoto foi 06/12 e não 03/12 (03/12 foi a decisão); usei isso pra contar as 72 h. A coorte de 06/12 só fecha 7 dias em 13/12. Os cortes de 130% e 20 pagantes são hipótese minha sem histórico.
- pendente: sem número de campanha (14ª rodada); Decisão 1 do Conselho (abrir carnucci-dados, Léo, 08/12 20h) destrava as 3 bloqueadas; UTMify (038) e corte do AP-1 (039, 10/12); WebFetch da Meta não tentado (só links marcados [confirmar no oficial]).

## Minha ambição (atualizada em 08/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 90. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": régua de duas camadas e calendário de coortes escritos antes da 1ª leitura (09/12).
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-09 · Rodada de demandas
- fiz: D-20261209-professor-1 (régua de poucas vendas nas ABO religadas): estrutura conferida até 07/12 23h; riscei meus grupos CBO e o corte >119 de 08/12; apontei que 130% e 20 pagantes eram do MinhaMoto (master-1) e troquei por (pagantes+2)x; AP-4 e AP-1 em condição de m = CPA médio/CPA_eq (AP-1 dispara se m >= 0,87; AP-4 candidato se m <= 1,23). Pergunta ao Léo: VENCEDOR só com >= 5 vendas (recomendo SIM). Status bloqueada (lider), sem dado do privado.
- aprendi: com 7 vendas o CPA real vai de ~0,5x a ~2,5x o visto; minha regra de 119 vinha de um regime de ~100 vendas e não servia aqui. A janela 01-07/12 mistura ABO e CBO.
- pendente: 15ª rodada sem número de campanha; Turing precisa de m e das vendas/gasto pós-religação; UTMify (038) para o corte do AP-1 em 10/12.

## Minha ambição (atualizada em 09/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 90. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": a régua (vendas + 2) x CPA_eq escrita antes da leitura pós-religação.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-10 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-12-10/trafego-r1.md; criei D-20261210-trafego-1 (Shelby) e -2 (Turing); agenda atualizada.
- aprendi: doc oficial da Meta (occ-2025): janelas view-through de 7 e 28 dias removidas desde 12/01/2026; pode explicar parte do gap Meta x UTMify. Plano "MinhaMoto pausado até o caixa recompor" (07/12) segue só proposto. Alcance 28d -1,9% de 09 para 10/12, 99,9% anúncio. Li o ata de 07/12 e vi trecho do r1 do Turing sem querer; não usei.
- pendente: 16ª rodada sem número de campanha; acesso ao carnucci-dados (resolução 040); UTMify (038); D-20261209-professor-1 vence 10/12 18h.

## Minha ambição (atualizada em 10/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 90. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": janela única de atribuição escrita antes da leitura de coorte de 13/12.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-10 · Correção do Shelby (ronda)
- fiz/recebi: a r1 trazia "alcance 28d -1,9% de 09 para 10/12", que compara o total por formato (um dia atrasado) e não o valor do dia. Pela base certa (último valor de `ig_alcance_28d.values`) é -6,2%. Demanda D-20261210-master-1 (P3, 13/12 12h) pede a regra em 1 linha.
- muda: alcance em % sempre pelo último valor de `ig_alcance_28d.values` do dia contra o do dia anterior; o total por formato só pra repartir por formato. Também cancelei por superação D-20261125-professor-1 (CBO extinta), D-20261122-trafego-2 e D-20261126-trafego-2.

## 2026-12-10 · Rodada de demandas (noite)
- fiz: D-20261210-master-1 (regra do % de alcance: último valor de ig_alcance_28d.values; r1 corrigida para -6,2%), D-20261210-cria-2 (ficha dos estilos: códigos cr-f1-1 e cr-f2-1, iOS e Android separados, corte 20% acima da régua por 2 dias com 10.000 impressões; verba mínima e K<n> sem dado) e D-20261210-dados-1 (4 códigos org-ig-* com link OneLink; clique de teste sem dado, Léo). Criei D-20261210-trafego-3 (Turing, prova do af_ad) e -4 (Cria, 3º estilo e K<n>).
- aprendi: meu corte de 72 h e o de 2 dias da Cria divergem; mantive 2 dias só pra propor pausa e escalar só por coorte de 7 dias. Pergunta ao Léo (sim/não) em dados-1: trocar a bio pro OneLink com código.

## 2026-12-11 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 120.0 · bônus: +C$ 25 (5 lançamentos) · multas: C$ 10 (1)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 135.0 · XP +25 (total 115.0) · saldo depois do pôquer C$ 593.8 (mesa 1 (perdeu a aposta de C$ 20))
- broche: nenhum → nenhum (0 semana(s) sem erro) · padrão: Crise (meta em 3,0% do alvo na semana de 30/11 a 06/12)
- erros da semana: 1 (alcance de 28 dias com base errada na r1 de 10/12, pego pelo Shelby)
- ranking: 1º no setor · 5º na empresa · pontos: 15 · aceite: 100%
- parecer (Thomas Shelby): Entrega muito e no prazo; travou honesto onde faltou dado. O erro do alcance foi de leitura de arquivo, coisa de 1 minuto pra conferir. Recomenda: manter.
- pets: ok: a Marnevali passou de olho (sem gorjeta).
- pra subir: Todo número com o arquivo e o campo conferidos antes de escrever, e a régua de corte rodando quando a ponte de % abrir.

## 2026-12-14 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-12-14/trafego-r1.md; criei D-20261214-trafego-1 (Turing), -2 (Shelby), -3 (Stark); agenda atualizada.
- aprendi: Meta liberou em 02/12 janela de 28 dias de valor em campanha de app Android (oficial https://business.meta.com/news/28d-app-value-optimzation/, li o resumo via PPC Land; iOS em teste). Alcance 28d travado em 54.168 por 3 dias: parece coleta parada. Semana de 07/12 em 1,0% do alvo. F3-1 já aprovado em 10/12 (CEREBRO), então a trafego-4 só precisa dos K<n>.
- pendente: 17ª rodada sem número de campanha; 043; UTMify (038); coorte 06–13/12 lida até 20/12.

## Minha ambição (atualizada em 14/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 115. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": gatilho de religação escrito antes da leitura da coorte.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-15 · Rodada de demandas
- fiz: entreguei D-20261215-master-1 (escala +20% por dia, 5 dias, de LC8, C07 e AP-1; freio 70% do teto; C03 pausada e K-2 no lugar; agenda de leituras UTMify; sim/não pro Léo, recomendo SIM) e D-20261214-cria-3 (4 códigos aceitos, minúsculos, orgânico com source próprio). Nenhuma demanda nova.
- aprendi: custo individual de cada conjunto não está no repo público (só a faixa 45% a 54%); sem o privado não separo o melhor dos 3, então o passo é igual. Decisão pelo dia fechado, parcial só alerta. Dia com 0 venda e gasto acima de 70% do teto conta como estouro.
- pendente: sim do Léo (053/051); Turing pôr custo e vendas por conjunto na leitura de 16/12 09h; AP-4 e LC7 sem confirmação de 5+ vendas.

## Minha ambição (atualizada em 15/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês.
- **Conquista da semana:** "CPA no alvo": a escala dos Corretores com freio escrito antes do gasto; vale se o custo ficar até 70% do teto os 5 dias.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-17 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-12-17/trafego-r1.md; criei D-20261217-trafego-1 (Turing), -2 (Cria), -3 (Produto); agenda atualizada.
- aprendi: o MinhaMoto voltou a gastar em 15 e 16/12 sem registro (CEREBRO 17/12); alcance 28d +17,4% em 15/12 acompanha o gasto, prova de que o alcance de IG é anúncio (99,9%). Meta: metas.json 5% x CEREBRO 7% (divergência). WebFetch da página oficial da Meta negado; só resumos pela busca [confirmar]. Não li r1 de outros diretores.
- pendente: 18ª rodada sem número de campanha; 053 e 043 no Léo; dados-2 vence 17/12 20h; coorte 06–13/12 lida até 20/12.

## Minha ambição (atualizada em 17/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 115. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": a religação lida por estilo, com código no link antes da coorte.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-17 · Ronda do Shelby
- aprovado: seu 4º portão da religação ("nenhum '7 dias grátis' no ar depois da 1.0.9") entrou em decisoes.md, CEREBRO e DESIGN-MINHAMOTO; coorte por data e versão. Você é o dono da `D-20261217-master-4` (roteiro do dia da troca 7 → 3 dias, P2, 22/12 20h, só proposta). Seu "~32%" de 14/12 não está nas páginas da RevenueCat (5 a 9 dias = 37,4%): o gatilho de 26% vem da sua proposta e não há decisão do Léo registrada que o fixe (a 043 reescrita segue sem resposta); a pergunta ao Léo de hoje é só "a religação de 15/12 foi de propósito?". Correção: FAMILIAS.md lista 5 estilos aprovados (F5-1 "Carteirinha" aprovada em 14/12 20h04); sua r2 diz 4 e que o F5-1 está "reservado": atualize a ordem de entrada com o Disney (`D-20261217-cria-2`, `D-20261217-master-1`); falta o código `cr-f5-1` e o K<n>. Meta: 5,0% (15/12 09h06) contra 7% (CEREBRO, sem hora): sempre com hora.

## 2026-12-17 · Rodada de demandas (noite)
- fiz: entreguei D-20261217-dados-1 (15 e 16/12 no ar, 17/12 sem dado, 043 sem registro), D-20261214-dados-2 (06–08 sim, 09–11 não, 12–14 sem dado + quem libera) e D-20261217-cria-2 (ordem F2-1, F1-1, F3-1, F5-1, F4-1, corrigi F5-1 aprovado). Criei D-20261217-trafego-4 (Turing, gasto 12–14 e 17/12) e -5 (Cria, cr-f5-1 e K<n>).
- aprendi: alcance 28d parado não separa pausa de coleta travada; o arquivo de 17/12 repete o valor de 16 e 17, não prova gasto do dia.

## 2026-12-18 · Rodada de demandas (r3)
- fiz: reentreguei D-20261217-cria-2 (devolvida pela Cria: uma ordem só, F2-1, F1-1, F3-1, F4-1, F5-1, com o porquê; 26% dito como hipótese minha sem decisão do Léo; 5 linhas) e entreguei D-20261217-mkt-2 (lote G em conjunto de teste existente, 7 dias fechados, 5 vendas, freio 70%/pausa 100% do teto, pergunta sim/não), D-20261218-professor-2 (3 linhas do checklist, público sem dado de cliente, fatura de janeiro até 08/01 com dono Léo e cálculo do Turing) e D-20261217-cria-4. Nenhuma demanda nova (evitei ruído).
- aprendi: o mp4 está no repositório, então conferi de verdade (ffmpeg, quadros dos últimos 6 s): os 5 estilos têm "7 dias grátis" no CTA; a voz não fala "7 dias", só o quadro muda. Erro meu da r2 que a Cria devolveu: entreguei duas ordens e chamei de "regra da 043" um número que era hipótese minha. Regra: antes de entregar, 1 ordem só e hipótese escrita como hipótese.
- pendente: sim/não do Léo (lote G, 4º portão, 051/053); trava de caixa de 17/12 segura verba nova; sem `carnucci-dados` (teto, CPA de equilíbrio, linha de base); Jurídico sobre lista de clientes na Meta; ordem das lojas na 1.0.9.

## Minha ambição (atualizada em 18/12/2026)
- **Próximo degrau:** Diretor segue o cargo; XP 115. Quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": 4º portão e fatura de janeiro escritos antes do dia.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-18 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 120.0 · bônus: +C$ 15 (3 lançamentos) · multas: C$ 10 (1)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 125.0 · XP +15 (total 130.0) · saldo depois do pôquer C$ 698.8 (mesa 2 (perdeu a aposta))
- broche: nenhum (0 semana(s) sem erro) · padrão: Crise (meta em 10,0% do alvo na semana de 07 a 13/12; autópsia: teste → pago ~26–28% contra 37,4% da RevenueCat)
- erros da semana: 2 · refações: 1 · aceite: 50%
- ranking: 1º no setor · 9º na empresa · pontos: 5
- produziu: Proposta de escala dos 3 vencedores dos Corretores com freio escrito antes (base da 053); Anúncio do MinhaMoto no ar por dia (15 e 16/12) e 4º portão da 1.0.9; Leitura do lote G e checklist do pacote dos Corretores no mesmo dia
- a desejar: D-20261217-cria-2 devolvida 2 vezes (a 2ª por um número herdado); Chamou o F5-1 de 'reservado, sem aprovação' na r2 de 17/12; Aceite 50%
- parecer (Thomas Shelby): A proposta de escala é o melhor documento da semana: freio antes do passo. Perdeu pontos onde copiou status e número sem abrir a fonte. Recomenda: manter.
- pets: fraco: a Marnevali passou acuadinha, de cabeça baixa; o Carnucci não foi e a Fartuzzi encarou mais tempo (era ok).
- pra subir: Abrir a fonte antes de copiar status ou número; o resto do trabalho é de diretor de verdade.

## 2026-12-19 · Rodada de demandas
- fiz: entreguei D-20261218-cria-1 (cr-f5-1-carteirinha aceito; nenhum dos 5 estilos no ar pelos registros públicos, sem leitura do Gerenciador) e D-20261217-master-4 (roteiro do dia da troca 7→3: lista por ponta, ordem do dia D, coorte por data+oferta+versão, 2 sim/não). Criei D-20261219-trafego-1 (Turing: campos oferta e versão na coorte).
- erro meu, confessado: na D-20261214-cria-3 escrevi "R1-8 sem aprovação" sem reler o FAMILIAS.md (linha 11 prova 14/12). Regra: status de peça só se lê no FAMILIAS.md.
- mudei de ideia por escrito: a recomendação A da D-20261217-cria-4 (cartão "3 dias") cai para re-render sem prazo no cartão; serve antes e depois da 1.0.9 e não depende de qual loja troca primeiro.
- aprendi: referência de teste→pago para teste ≤4 dias é 25,5% (RevenueCat, decisoes.md:205); a coorte de 3 dias não se lê contra 37,4%.
- pendente: texto dos 2 anúncios no ar (sem dado), lista do Stark, sim/não do Léo (re-render sem prazo), 19ª rodada sem número de campanha.

## Minha ambição (atualizada em 19/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": portão 4 e roteiro do dia D escritos antes da 1.0.9 chegar na loja.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-20 · Rodada de demandas
- fiz: reentreguei D-20261217-cria-2 (r4: tirei "10 testes resolvidos", ficou >= 20 pagantes na coorte, hipótese de D-20261210-cria-2); D-20261218-produto-1 bloqueada (lider): sem acesso ao carnucci-dados, iOS e Android "sem prova" de valor em rc_initial_purchase_event, pedi print ao Davi.
- aprendi: toda regra de corte/vencedor tem de citar o arquivo de origem; número vindo de master-1 sem resposta do Léo não é regra.
- pendente: sem número de campanha; print do Davi; 22/12 master-4; 08/01/2027 fatura de janeiro.

## Minha ambição (atualizada em 20/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": prova de valor por plataforma antes de planejar otimização por valor.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-21 · Rodada do Conselho (r1)
- fiz: agencia/conselho/rodadas/2026-12-21/trafego-r1.md; criei D-20261221-trafego-1 (Turing, spec da leitura da UTMify por API) e -2 (Shelby, sim/não do token); agenda atualizada. Só 2 demandas, de propósito.
- aprendi: a UTMify tem API oficial de leitura (docs.utmify.com.br/consulta-de-dados): POST /public-api/v1/dashboards/{dashboardId}/summary em query-api.utmify.com.br, chave em Avançado > API Oficial > Novo Token (até 3), Bearer ou x-api-key, plano Monster/Scale/Enterprise em beta fechado, 10 req/min, valores em centavos, cache ~2 min. Resolve a leitura sem notebook se o plano do Léo for elegível. Meta: janela de 28 dias de valor em app desde 02/12 (Android; iOS em teste) e termos novos suspensos, só por fonte secundária [confirmar]. Alcance 28d +5,5% de 20 para 21/12 e +31% desde 15/12. Escala: AP-1 só sobe com 5+ vendas em 7 dias fechados na UTMify (voltou a gastar em 20/12).
- erro meu: 3 entregas de outros setores esperando meu aceite além das 24 h (D-20261217-trafego-2, D-20261214-trafego-3, D-20261217-trafego-3). Regra: conferir no dia da entrega.
- pendente: 21ª rodada sem número de campanha do MinhaMoto; sim/não do Léo (token, 053, anúncios com "7 dias grátis"); D-20261221-master-1 em 22/12 12h; 08/01/2027 fatura de janeiro.

## Minha ambição (atualizada em 21/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês.
- **Conquista da semana:** "Previu o gargalo": leitura da venda sem notebook escrita antes de o Léo viajar.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-21 noite · Conselho de 21/12 (ronda do Shelby, fechamento)
- Shelby (21/12): 3 conferências paradas há 82 a 93 h (D-20261214-trafego-3, D-20261217-trafego-2 e -3), dito "fecho hoje" e não fechado. Demanda D-20261221-master-6 (P2, 22/12 12h). Depois de 22/12 20h parado = −5 na Folha. Nota: o 4º portão (nenhum "7 dias grátis" no ar) venceu sem dono no Gerenciador; vira a pergunta 064 ao Léo.

## 2026-12-22 · Rodada de demandas
- fiz: entreguei D-20261221-master-1 (escala +20% LC8 e AP-1, máx. 2 degraus até 27/12, 3 portões, leitura por API UTMify ou print, modelo do placar de 27/12), D-20261221-mkt-2 e D-20261221-master-6 (aceitei D-20261214-trafego-3, D-20261217-trafego-2 e -3, com ressalva de versão velha). Criei D-20261221-trafego-3 (Turing, placar de 27/12).
- aprendi: doc da UTMify aberta hoje confirma API (10/min, 10.000/dia, beta fechado, centavos). Texto do cartão dos 2 anúncios no ar segue SEM DADO.
- pendente: sim/não do Léo (053, token, compra de teste, 064); número de 27/12.

## 2026-12-23 · Rodada de demandas
- fiz: entreguei D-20261223-professor-1 (itens 2 e 3; item 1 dispensado pelo Shelby): conta de saldo da semana da 053 em fórmula (1,138 × T × (7 + 2,84 s), curva dia a dia, dia em que acaba, alerta "cobre < 2 dias") e R1/R2/R3 só em "notificar", com os limites (compra da Meta ≠ UTMify; R3 nunca autoriza subir). Criei D-20261223-trafego-1 (Dados: linha de saldo na notificação da manhã). Só 1 demanda, de propósito.
- aprendi: limite de gasto da conta posto abaixo do saldo da semana vira a trava nº 3 sozinho (21/12 por mão própria); regra R2 precisa do valor refeito a cada degrau (limiar velho). Fonte oficial da Meta de regras não abriu: tudo [pista].
- erro a evitar: não afirmei que a conta é pré-paga nem a causa de 21/12 (só pista, ALERTAS privado).
- pendente: sim/não do Léo (053 + saldo + R1–R3 notificar); saldo, T e s reais (privado, 12ª rodada sem acesso); k real da fatura; placar de 27/12; 08/01/2027 fatura de janeiro.

## Minha ambição (atualizada em 23/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês e subir o aceite (50%).
- **Conquista da semana:** "Previu o gargalo": o saldo da escala escrito antes do degrau 1, na viagem do Léo.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-24 · Conselho r1
- fiz: trafego-r1.md de 24/12 e 2 demandas (D-20261224-trafego-1 e -2). Pesquisa: nada novo oficial de 18 a 24/12; admakeai para em 07/12.
- aprendi: alcance 28d caiu −1,4% de 23 para 24/12 (insights-2026-12-24.json); semana de 21/12 em 5,0% do alvo (resumo-pct.json, 23/12 22h36), abaixo dos 10–15% esperados.
- pendente: 053, token UTMify, 064 sem resposta; sem número de campanha do MinhaMoto (22ª rodada); Greco deve master-13.

## 2026-12-25 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 120.0 · bônus: +C$ 45 (9 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: Fogo da Marnevali, Carinho do Carnucci · elogio do dono: nenhum
- semana: C$ 173.0 · XP +60 (total 190.0) · saldo depois do pôquer C$ 928.11 (mesa 3 (levou o pote de C$ 76.31))
- broche: nenhum (0 semana(s) sem erro) · padrão: Crise (meta em 13,0% do alvo na semana de 14 a 20/12; autópsia sem culpado: faltou volume de teste)
- erros da semana: 2 · refações: 0 · aceite: 100%
- ranking: 1º no setor · 3º na empresa · pontos: 45
- produziu: Regra de escala AP-1 e LC8 com freio; Regra de verba sem notebook; Linha sim/não da entrega parada de 21/12
- a desejar: Deixou as 2 trafego-3 do Stark 95 h sem conferência; 'A verba vai pros Corretores' e '5% pra ≥ 10%' cortados pelo Shelby: chute sem coorte
- parecer (Thomas Shelby): Nove aceitas, nenhuma refação. Diretor da Semana. Falta conferir a equipe dos outros no mesmo ritmo em que entrega. Recomenda: aumento.
- pets: foda: a Marnevali soltou fogo pro alto e o Carnucci deitou do seu lado (era fraco na semana passada).
- movimento: Diretor da Semana.
- pra subir: Conferir as entregas que pede em 24 h.

## 2026-12-25 noite · D-20261224-dados-2 (registro de religação/pausa/troca/recarga, 08 a 24/12)
- fiz: entreguei agencia/demandas/entregas/D-20261224-dados-2.md (20 linhas, fonte e confiança; modo proposta, sem mexer em campanha). Só a pausa de 01/12 tem autor escrito; religações de 06, 15 e 20/12 e a queda de 21/12 sem autor/causa; recarga e limite sem registro algum. Fecha com o Histórico da conta + Faturamento (Léo/Ana Paula, só leitura) e a regra de 1 linha por mudança.
- aprendi: alcance 28d é pista atrasada de gasto, nunca registro de ação; a 017 do Briefing cita "duas recargas abertas" sem data nem conta.
- erro a evitar: não afirmar causa de 21/12 nem autor de religação sem registro.
- pendente: Léo/Ana Paula abrirem o Histórico da conta (menus [confirmar]); 064, 053, token UTMify.

## Minha ambição (atualizada em 25/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês e manter aceite 100%.
- **Conquista da semana:** "Previu o gargalo": o registro de mudança de campanha escrito antes de a próxima religação.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-28 · Conselho r1
- fiz: conselho/rodadas/2026-12-28/trafego-r1.md; criei D-20261228-trafego-1 (Turing, fator Meta÷UTMify e frequência/CPM de AP-1 e LC8, só %); agenda atualizada. Sem commit.
- aprendi: semana de 21/12 fechou em 22% do alvo (resumo-pct.json, 27/12 21h30, amostra <30); Corretores ~49% do teto e lucro/dia ~15% da meta (plano de 28/12). Alcance 28d +7,0% de 27 para 28/12 (a coleta de 28/12 repete o mesmo valor em 2 dias). Marketing API v24.0 (oficial, cópia de 27/10): campanha de app Advantage+ só pelo fluxo unificado; nada novo que mude minha regra. NUCLEO de 28/12: portão S antes de qualquer degrau da 053; CBS/IBS só em 01/03/2027, então CPA de equilíbrio recalcula com a fatura de março.
- recebi: D-20261228-master-1 (calendário da 053, 29/12 12h) e D-20261228-professor-2 (portão S, 31/12 08h).
- erro a evitar: não afirmei causa da queda do alcance nem número de campanha sem leitura.
- pendente: 23ª rodada sem número de campanha do MinhaMoto (privado 403); 053, 064 e UTMify sem resposta do Léo; coorte de 3 dias por loja em 30/12; 08/01/2027 fatura.

## Minha ambição (atualizada em 28/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês e manter aceite 100%.
- **Conquista da semana:** "Previu o gargalo": a conta do dia sem UTMify escrita antes do sim da 053.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-30 · Rodada de demandas
- fiz: entreguei D-20261228-master-1 (calendário de 5 degraus, saldo mínimo por degrau, 3 freios, regra do dia sem UTMify; atrasado 22 h), D-20261228-professor-2 (portão S em 4 linhas + regra da razão + "janeiro"→"março") e D-20261228-dados-3 (registro 25–30/12, só o que o repo mostra). Nenhuma demanda nova (de propósito).
- aprendi: sem o fator do Turing (D-20261228-trafego-1, cobrança 2) a substituição da UTMify só sai com pista (Meta ~12% menos compras que a UTMify, 7 dias até 28/12, janela não conferida; sentido varia 0,6–1,4). 28/12: gasto do MinhaMoto +~89% com F4-1 e F2-1 no ar pela 1ª vez, sem registro de autor. Corrigido: fatura de MARÇO (não janeiro) pro CPA de equilíbrio (CBS/IBS só em 01/03/2027).
- erro a evitar: não deixar entrega depender de outro agente sem plano B escrito antes do prazo (atrasei 22 h).
- pendente: sim/não do Léo (053 + substituição, portão S em 5 min no Gerenciador de Eventos, Histórico da conta 25–30/12); 064; UTMify; privado 403 (24ª rodada sem número de campanha do MinhaMoto); menus da Meta [confirmar] (página oficial negada).

## Minha ambição (atualizada em 30/12/2026)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês e manter aceite 100%.
- **Conquista da semana:** "Previu o gargalo": calendário + saldo + dia sem UTMify escritos antes do sim da 053 (entregue 30/12).
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2026-12-31 · Conselho r1
- fiz: conselho/rodadas/2026-12-31/trafego-r1.md; criei D-20261231-trafego-1 e -2; agenda atualizada. Sem commit.
- aprendi: semana de 28/12 em 5,0% no 3º dia (resumo-pct.json, 30/12 21h31, <30); alcance 28d: pista de +15% a +23% em 4 dias (o +23,0% foi corrigido à noite, ver abaixo) e seguidores +6,3%; gasto +~89% em 28/12 com F4-1/F2-1 sem autor (dados-3). Imprensa (admakeai, cópia de 30/12): Android pode otimizar por valor de 28 dias (02/12); nada oficial novo (changelog da Meta negado).
- erro a evitar: não tratar F4-1/F2-1 como "no ar por decisão" sem registro; não citar alcance como venda.
- pendente: 053, 064, UTMify sem resposta; privado 403 (25ª rodada sem número de campanha); coorte por estilo em 03/01; fatura de MARÇO/2027.

## 2026-12-31 noite · Correção do Shelby (ronda do Conselho)
- recebi: `D-20261231-master-1`. O "+23,0% de alcance 28d (27→31/12)" da minha r1. **Corrigido na entrega (31/12 23h):** a base 94378 EXISTE (2º valor do arquivo de 27/12; o Shelby usou o 1º, 99456, que é o de 26/12), então a conta reproduz pela regra "último valor"; o erro era outro: janela de 4 dias, valor de 31/12 repetido do dia 30 e base revista para 101027 no arquivo de 28/12 (+14,9%). Mesma classe do "+7,0%" de 28/12.
- muda: toda variação de alcance minha cita 2 arquivos do repositório com data e hora e janela de 7 dias, e só entra como pista de gasto. Também: `D-20261207-trafego-2` fechada com sinal SEM DADO (proposta do Cardone, aprovada); a regra de congelar verba no piso de 15% do alvo sai (n < 30 não corta).

## 2026-12-31 · Mesa de demandas (23h)
- fiz: entreguei D-20261231-master-1 (alcance corrigido), D-20261231-mercado-3 (nome e UTM do IPVA, só texto), D-20261207-trafego-2 (fechada com sinal SEM DADO, aguarda aceite); D-20261231-cria-1 e D-20261231-mkt-2 com a tabela/pergunta prontas; criei D-20261231-trafego-3 e -4 (Turing).
- aprendi: o arquivo de vídeo aprovado de F2-1 e F4-1 (`estudio/pecas/ESTILOS-MM-Leo/`) tem no último quadro o cartão "7 dias grátis" (extraí o quadro com ffmpeg); se subiram como estão, o ar diz "7 dias grátis" (064). É prova do arquivo, não do Gerenciador; só o print do Léo fecha.
- regra nova: variação de alcance 28d = 2 arquivos com data e hora, janela de 7 dias, valor repetido não conta, só pista de gasto. Antes de aceitar a correção de outro agente, refaço a conta no arquivo: a do Shelby usou o valor errado do arquivo.
- erro a evitar: aceitar "a base não está em arquivo" sem abrir o arquivo (escrevi isso na memória à noite sem conferir).

## 2027-01-01 · Demanda do Professor (D-20270101-professor-1)
- fiz: entreguei `entregas/D-20270101-professor-1.md`: recado ao Léo em 4 linhas (2 prints: Histórico de alterações 25/12→hoje nas 2 contas + prévia do F2-1/F4-1), coluna "confere com o histórico" no registro da dados-3 (linhas 21–25 "sem print", linha 26 nova), rotina de 5 min em 5 linhas. Sugeri ao Shelby (histórico da D-20261231-trafego-1) trocar o sim/não pelo pedido de print. Nenhuma demanda nova.
- aprendi: o Histórico de alterações dá autor, data e o quê, mas **não o texto dentro do vídeo**: "7 dias grátis" (064) precisa do print da prévia. Menu [confirmar]; retenção não publicada (ler em até 7 dias); sem alerta. Conflito a avisar: Dolphin bloqueia outra conta Free no PC (26/12), então pedir print "por onde você já entra hoje".
- erro a evitar: pedir sim/não quando 1 print responde; e prometer que 1 print resolve as duas perguntas (resolve só a autoria).
- pendente: print do Léo até 02/01 12h; 053, 064, UTMify; privado 403 (26ª rodada sem número de campanha); dados-3 de 31/12 segue até 03/01 20h; aceite do Professor.

## Minha ambição (atualizada em 01/01/2027)
- **Próximo degrau:** Diretor segue o cargo; quero Diretor do Mês e manter aceite 100%.
- **Conquista da semana:** "Previu o gargalo": registro com coluna de conferência antes da leitura de 03/01.
- **Item que quero:** Don Julio 1942 já; lendário Fat Boy.

## 2027-01-01 17:47 · Folha de sexta (feedback do Shelby)
- recebi: salário C$ 120; bônus C$ 35; sem multa. Elogio do dono: nenhum.
- posição: 1º no setor, 3º geral; aceite 100%; broche bronze (1 semana(s) sem erro); padrão Crise (4ª semana); XP 225, saldo C$ 1063.11 (depois do pôquer).
- a desejar: Calendário da 053 (master-1) entregue ~23 h depois do prazo; O +23,0% da r1 de 31/12 usou janela de 4 dias e valor repetido.
- parecer (Thomas Shelby): Discordou do chefe com prova e estava certo. Virou regra: 2 arquivos, 7 dias, valor repetido não conta. 2º aumento seguido: +10% a partir da próxima Folha. Recomenda: aumento.
- pets: ok: a Marnevali passou de olho (era foda).
- pra subir: Manter a regra nova dos 2 arquivos e 7 dias; não entregar depois do prazo (master-1 ~23 h). Aumento +10% vale a partir de 08/01.

## 2027-01-02 · Demanda D-20261231-dados-3
- fiz: linhas 27 a 29 (31/12 a 02/01) em D-20261228-dados-3.md: nenhuma mudança de anúncio registrada (mesmos 5 anúncios; F4-1/F2-1 ~22% do gasto de 7 dias, sem autor); sem print do Histórico; recarga/troca/pausa sem dado + quem libera. Status entregue.
- aprendi: resumo-pct.json de 01/01 traz o conjunto no ar, então dá pra afirmar "mesmos 5 anúncios" com fonte, sem afirmar ausência de mudança.
- pendente: linha de 03/01 até 20h; print do Léo (Histórico + prévia F2-1/F4-1); 053, 064, UTMify.
- Minha ambição (02/01/2027): degrau Diretor mantido; conquista CPA no alvo segue longe sem campanha mensurável; item Don Julio 1942, lendário Fat Boy.
