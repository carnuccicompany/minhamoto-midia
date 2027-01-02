# Agenda de Alan Turing (dados)

## Metas pessoais
- Subir do 2º ao 1º lugar na empresa com número de negócio provado, não com opinião.
- Ter o primeiro funil com dado real (post -> instalação -> assinatura) até a build de 23/11 + 7 dias.
- Não perder a cadeira: sair do "precisa provar" (nota 2) na próxima Folha.

## Apostas
- Atribuição por post/UTM vale mais que qualquer dashboard bonito: sem ela, Tráfego e Criativos votam no escuro.
- Hipótese: o gargalo da meta é medição + etapa teste->pago, não volume de posts (4/dia, 24 dias de fila).

## Iniciativa em curso (atualizada 2026-11-22)
- "Linha de base do funil na semana da build" (23/11 a 30/11): cobertura de atribuicao (% de assinaturas novas com fonte; corte meu 80%) + conversoes instalacao->teste e teste->pago em % contra benchmark RevenueCat. Depende de D-20261122-dados-1 (SDK), D-20261120-dados-3 (UTM), RevenueCat lido, duracao do teste.

## Iniciativa anterior (2026-11-20)
- "Cobertura de atribuição": medir que % das assinaturas novas chega com fonte identificada. Pré-requisito: SDK AppsFlyer (D-20261120-dados-2), UTM padrão (D-20261120-dados-3), tabela de posts (D-20261120-dados-1).

## Pendências
- 22/11: slots de publicacao 50% em 21-22/11 e log do coordenador parado: D-20261122-dados-3 (Ness). Conferir 23/11 se insights.yml rodou (22/11 23h41 BRT).
- Devo ao Escobar: D-20261120-trafego-2 (23/11 20h), minuta com Hemingway em D-20261122-dados-2.
- Perguntas ao Leo: duracao do teste, alvo semanal e custo maximo por assinante, leitura RevenueCat/App Store Connect/Play Console.
- Coletor de insights só roda domingo 23h41 BRT (workflow insights.yml); ainda sem execução manual (precisa do Léo/Davi disparar workflow_dispatch).
- Sem acesso ao carnucci-dados nesta sessão.

## Atualização 2026-11-23
- Plano B de medição entregue (master-5). Se o SDK não entrar na build: leitura só de loja e RevenueCat, regra em % contra a oscilação da linha de base. Gatilho do Plano A: passos 3, 6 e 7 do D+0 passando em iOS e Android.
- Próximo: D-20261122-ted-1 (média do Play), D-20261122-trafego-3 (volume mínimo por variante, P3 29/11), D-20261120-dados-3 (padrão UTM confirmado no D+0).
- Esperando: Davi (F-001, SDK e eventos), Léo (D-20261123-dados-1 e sandbox RevenueCat), Davi (D-20261123-dados-2).
- Meta: 1ª leitura em % por etapa 7 dias após a versão com SDK publicada, iOS e Android separados.

## Atualização 2026-11-23 (noite)
- Entregues: trafego-3 (volume por variante), master-4 (régua 10,7% fora). Bloqueada pro Léo: ted-1 (nota oficial do Play). Criada: D-20261123-dados-3 (histórico de avaliações, lojas, P2 26/11).
- Próximo: cobrar Léo (Play e RevenueCat), Davi (F-001); conferir se Escobar aceitou D-20261120-dados-3; trocar a tabela de volume pela taxa própria quando sair.

## Atualização 2026-11-23 (rodada 1 do Conselho)
- Fato novo: insights por post voltaram (coleta de 23/11, sem erro). 26 posts de 16 a 23/11: mediana de alcance 0,7% dos seguidores, 0 salvamentos. Alcance da conta em 28 dias bem maior que a soma dos posts de feed; a doc da Meta diz que inclui anúncio, story e reel.
- Iniciativa nova: "De onde vem o alcance?" (breakdown por formato até 30/11). A linha de base do funil continua, depende do SDK (F-001).
- Criadas: D-20261123-dados-4 (Hemingway, placar refeito), -5 (Shelby, coleta diária), -6 (Escobar, proposta de teste pago mínimo).
- Esperando: Davi (F-001, dados-2), Léo (dados-1, ted-1). Devo: D-20261123-lojas-1 (30/11).

## Atualização 2026-11-24
- Prazos: 26/11 conferir resposta do Davi sobre o patch do alcance por formato e, se sim, ler por_formato na coleta de 27/11 (23h41 BRT de 26/11); 26/11 21h35 UTC checar se ec124592 sai do Play; 27/11 trafego-1 (preencher com UTMify em % quando a ponte existir); 30/11 trafego-3, cria-2 (leitura só quando o n existir), dados-5 e 1ª linha de base do funil.
- Iniciativa que trago: "De onde vem o alcance?" continua; agora com 59 posts FEED = <=9,9% do alcance e hipótese AD primeiro.
- Aposta: provar a janela de 7 dias do Play com a previsão de 26/11 (conta como "Previu o gargalo" se confirmar).
- Cobrar: Davi (patch insights.py, disparo diário de avaliacoes.yml), Léo (ec124592), Disney (dados-1: V2 = V1 + faixa), Shelby (dados-2).

## Atualização 2026-11-24 (rodada 1 do Conselho, noite)
- Iniciativa: "De onde vem o alcance?" continua. Hipótese: >=90% do alcance 28d vem de AD, REELS ou STORY, não de feed (feed <=9,9%). Prazo 30/11; depende do patch do insights.py e de token.
- Criadas: D-20261124-dados-3 (Hemingway, minuta 30/11), -4 (Ness, linha de insights diário no status), -5 (Escobar, portão Meta-AppsFlyer). Prazo 27/11 19h.
- Conferir 25/11: insights-2026-11-25.json (cron) para aceitar dados-5. 26/11 21h35 UTC: ec124592 sai do Play? 27/11: dados-1 (Disney) e as três de hoje.
- Aposta nova: sem integração SKAN Meta-AppsFlyer, o anúncio aparece como orgânico; vira portão antes da verba.

## Atualização 2026-11-25
- Fato novo: alcance 28d por formato (coleta 25/11): AD 98,8%, feed ~2%. A iniciativa "De onde vem o alcance?" muda de pergunta: de que campanha vem o AD (D-20261125-dados-1, Escobar, 27/11 19h).
- Entreguei master-2 (formato do resumo-pct.json). Espero: QG (ponte), Léo (UTMify), Davi (SDK, evento de moto).
- Prazos: 26/11 21h35Z ec124592 no Play; 27/11 dados-1 (Disney) e dados-1/3/4/5 abertas; 30/11 trafego-3, 1ª linha de base, relatório (D-20261125-dados-2).

## Atualização 2026-11-26
- Fato: alcance por formato estável (AD 98,8% -> 98,9%; feed 2,1% -> 1,8%). relatorio-semanal-1 entregue. Iniciativa segue: de que campanha vem o AD (D-20261125-dados-1, Escobar, 27/11 19h).
- Bloqueado: trafego-1 (W e tipo de lance) até a ponte de % do QG.
- Prazos: 27/11 conferir ec124592 na coleta; 30/11 relatório, trafego-3, linha de base.

## Atualização 2026-11-26 (rodada 1 do Conselho)
- Iniciativa nova: "Cobertura da landing até a compra" (decisão do Léo, 26/11: tráfego pra landing → loja, otimizando IC). Hipótese: >80% das instalações do anúncio com origem no Android (corte meu), menos no iOS; vazamento maior entre clique pra loja e compra. 1ª leitura 7 dias após o 1º clique pago. Precisa: data do pixel novo, UTMs conferidas, Meta-AppsFlyer com compra mapeada (portão 6), ponte de % do QG.
- Criadas: D-20261126-dados-1 (Escobar, P1 27/11 20h), -2 (Shelby: reatribuir master-1 da reserva e corrigir "teste iniciado" na PENDENCIAS l.105, P2 29/11), -3 (Ness: ids do Play por coleta, P1 27/11 20h).
- Prazos: 27/11 conferir ec124592 (previsão: sai após 26/11 21h35Z); 27/11 devolvida dados-3 do Hemingway; 30/11 relatório, trafego-3, linha de base; 01/12 produto-5.
- Aposta: IC não é assinante; custo por pagante só com RevenueCat ÷ gasto.

## Atualização 2026-11-26 (noite)
- Portão 6 corrigido: mapeado pelo QG; falta ver Compra no dataset (D-20261126-trafego-4 em_andamento, 'sem dado'). Regra por criativo escrita (cria-2): índice vs campanha, mínimo em pagantes, iOS piso/Android exato; limites a calibrar quando p0 existir.
- Prazos: 27/11 ec124592; 30/11 relatório, trafego-3, linha de base.

- 27/11 (Hemingway): relatório de 30/11 abre com o bloco de medição de D-20261124-dados-3; antes de afirmar variação, checar se o salto de 27/11 (+25,7%) se manteve em 28 e 29/11.

## Atualização 2026-11-27
- Entregue: mkt-2 (spec Corretores). Bloqueadas pro Léo: trafego-4 (print do pixel após 1º clique pago de 28/11) e produto-3 (1.0.2 ao vivo? que dia?). Sem demanda nova.
- Cobrar: QG (ponte resumo-pct.json, bloco corretores e funil_app), Léo (UTMify diária, Kavoo Pix/reembolso).
- Prazos: 29/11 14h produto-3 e 18h trafego-4 (dependem da resposta); 30/11 relatório, trafego-3, linha de base; 01/12 produto-5.

## Atualização 2026-11-30 (rodada 1 do Conselho)
- Iniciativa: "Onde o instalador do anúncio morre" (cadastro → pagamento, por plataforma). Hipótese: vazamento maior no Android (bug de login, lojas-1). 1ª leitura 03/12; régua de referência RevenueCat 2026: paywall duro, download→pago mediana 10,7%.
- Criadas: D-20261130-dados-1 (Escobar, nome por partes + código no link, 03/12), -2 (Moneypenny, notas fiscais rejeitadas, 01/12), -3 (Hemingway, relatório 07/12 com funil).
- Devo: D-20261126-trafego-1 (venceu hoje 18h), D-20261123-trafego-3 (hoje 20h), trafego-1 de 27/11 (01/12), master-2 (02/12), produto-2 (04/12), produto-5 (01/12), professor-2 (10/12). Sem carnucci-dados: entrego "sem dado + dono".
- Esperar: Léo (1.0.2, testes ativos no RevenueCat, print do pixel), lojas-1, ponte de % com funil_app.

## 2026-12-03
- master-2 (r2) entregue; Shelby confere em até 24 h (04/12).
- 03/12: teste de 26/11 completa 7 dias; 04/12 o de 27/11; 05/12 o de 28/11. Quando houver print do RevenueCat, preencher a coluna data de início.
- Seguem: ponte de % (resumo-pct.json) e acesso ao carnucci-dados; Spedy com o Léo (dados-2/029).

## 2026-12-03 (rodada 1 do Conselho)
- Iniciativa nova: "Régua do teste" (custo por teste ≤ taxa teste→pago × teto por pagante). RevenueCat 2026: mediana 25,5% (até 4 dias), 37,4% (5 a 9 dias), quartil de cima 52,8%. Regra conservadora proposta: 25,5% do teto. 1ª leitura real 09/12 na coorte de anúncio 28/11 a 01/12 ("x de n"). Precisa: dia do 1º clique pago da reativação, print do RevenueCat ou acesso ao privado.
- Criadas: D-20261203-dados-1 (Escobar, P1 04/12 20h), -2 (Moneypenny, vencimento de ferramentas, P1 04/12 20h), -3 (Ness, dia sem arquivo de insights, P2 06/12 20h). Aceitas hoje: D-20261124-dados-3, D-20261125-dados-2, D-20261126-dados-3.
- Devo: D-20261201-produto-1 (04/12 12h, aguardando 1.0.4/PostHog), D-20261203-produto-1 e -mkt-2 (06/12 12h, sem acesso entrego "sem dado + quem libera"), relatório de 07/12 (Hemingway, D-20261130-dados-3).
- Fato: não há insights com data UTC 02/12 (29 h sem coleta); arquivo de 01/12 com alcance da conta revisado e corte por formato antigo (quebra de série).
- Perguntas ao Léo: print RevenueCat 28/11 a 03/12; acesso de leitura ao carnucci-dados; regra de corte em 25,5% do teto.

## 2026-12-04
- Entregues hoje: D-20261130-cria-2 (r2, recorte por plataforma; aguardando conferência da Disney/Hemingway). Bloqueada (lider): D-20261203-produto-4 (PostHog; pergunta ao Léo).
- Devo: D-20261203-produto-1 e -mkt-2 (06/12 12h), relatório de 07/12, Régua do teste 09/12 (coorte 28/11 a 01/12). 05/12: 1ª janela de teste→pago.
- Esperar: Léo (print RevenueCat/AppsFlyer, acesso ao PostHog); Davi (1.0.4 ao vivo no Play).

## Atualização 2026-12-07 (Conselho)
- Iniciativa: "Régua do teste", 1ª leitura 09/12 (coorte 28/11 a 01/12), 2ª em 13/12. Trava: ponte de % ou print do RevenueCat.
- Criei D-20261207-dados-1 (Shelby, ponte de %), -2 (Hemingway, relatório 14/12), -3 (Escobar, 1º clique pago).
- Devo: master-2 (09/12), produto_analista-do-paywall-1 (vencida 07/12), professor-1 (08/12), dados-3 do Hemingway (devolver).

- 09/12: coorte 28/11 a 01/12 (master-2), só com acesso ao carnucci-dados ou print do RevenueCat do Léo.
- 13/12: 2ª leitura da coorte; preencher P-002 (3 linhas de base) no dia em que o acesso abrir.
- Gravar briefing/vencimentos.md quando o repo privado abrir (secretario-1).

## Atualização 2026-12-10 (rodada 1 do Conselho)
- Iniciativa nova: "Orgânico com código" (decisão do Léo, 08/12: Instagram tem que vender no orgânico). Hipótese: 1+ pagante com origem org-ig-* em 14 dias; Reels com mediana de alcance acima do feed. Se 0 em 14 dias, orgânico fica no mínimo. Precisa: links com código (Escobar), CTA único (Disney), Reels separado (Hemingway), privado aberto.
- Criadas: D-20261210-dados-1 (Escobar, P2 13/12 20h), -2 (Hemingway, P3 17/12), -3 (Disney, P3 17/12).
- Fato: alcance 28d -6,2% de 09 a 10/12; 99,9% anúncio; só FEED nas mídias (sem Reels no coletor).
- Devo: master-2 (bloqueada, Léo), trafego-1, professor-1 (bloqueadas), mercado-3 (14/12); ler D-20261210-cria-3 e -trafego-2 (recebidas hoje). Relatório 14/12 (Hemingway).
- Esperar: Léo (privado, OneLink da bio, MinhaMoto ligado ou não), Davi (1.0.6, run verde do produto-2).

## Atualização 2026-12-11
- Bloqueadas pro Léo (sim/não): D-20261210-trafego-2 (3 prints/pergunta à UTMify) e -trafego-3 (8 cliques e 4 prints). Quando chegarem: preencher a tabela de janelas e marcar chega/não chega.
- 13/12 dados-1 (Escobar) e 14/12 relatório (Hemingway) seguem.

## Atualização 2026-12-14 (rodada 1 do Conselho)
- Iniciativa nova: "Alcance parado" (alcance 28d igual em 4 coletas, 11 a 14/12). Causa até 17/12: coleta travada ou dado real. Precisa: auditor (dados-1) e Escobar (dados-2).
- Criadas: D-20261214-dados-1 (auditor, P2 17/12 20h), -2 (Escobar, P2 17/12 20h).
- Devo hoje na Mesa: D-20261210-cria-4 e D-20261207-mercado-3 (vencidas, entregar "sem dado + quem libera"). Cobrar: Hemingway relatório 14/12 (D-20261207-dados-2, cobrança 1).
- 17/12: dados-2 e -3 de 10/12 (Reels, CTA); 18/12 ted-1 (ler).
- Esperar: Léo (048 Arquivista, MinhaMoto pausado ou não, bio com código).

## Atualização 2026-12-15
- Entregue: auditor-de-entregas-2 (congelamento da Meta). Bloqueadas (sistema): cria-1, trafego-1 (privado fechado).
- Devo: D-20261215-master-2 parcial até 17/12 12h, final 20/12 20h; abrir como bloqueada com pergunta ao Léo se o privado seguir fechado no Conselho de 17/12.
- Esperar: carnucci-dados aberto (ou ponte 048), Cria com 3 linhas do catálogo, Tráfego com vendas/gasto em múltiplo.

## Atualização 2026-12-16
- Entregues como bloqueadas (lider): professor-2 (P1, caixa), cria-4, mercado-3, master-2. Esperar o Léo: 4 números de caixa no privado, print PostHog, print RevenueCat, transcrição das falas.
- Devo ainda: D-20261215-mkt-1 (P2, 16/12 12h, linha de base Corretores, sem privado = sem dado), D-20261214-mercado-2 (P2, 17/12), D-20261215-produto_analista-do-paywall-1 (18/12), D-20261211-ted-1 (18/12), D-20261210-cria-3 (17/12, em andamento); 17/12 dados-1 e -2 de 10/12.
- Dia em que o privado abrir: preencher o CSV de caixa, as 4 tabelas "sem dado" e a coorte por plataforma.

## Atualização 2026-12-17 (rodada 1 do Conselho)
- Iniciativa nova: "Sinal de anúncio" (alcance 28d é 99,9% anúncio; subiu +22,4% de 14 a 17/12). Hipótese: anúncio voltou e a semana de 21/12 não cai a 0–5%. Precisa: Escobar (dias no ar), Hemingway (série no relatório de 22/12).
- Criadas: D-20261217-dados-1 (Escobar, P1 18/12 12h), D-20261217-dados-2 (Hemingway, P3 22/12 08h).
- Corrigi meu freio de 25,5%: é a faixa de teste de 4 dias ou menos; para teste de 7 dias a referência é 37,4% (RevenueCat 2026).
- Devo hoje na Mesa (como "sem dado + quem libera"): D-20261215-mkt-1 (venceu 16/12), D-20261210-cria-3 (12h), D-20261214-mercado-2 (18h). 18/12: produto_analista-do-paywall-1 e ted-1.
- 20/12: coorte 06 a 13/12 fecha; 22/12 relatório do Hemingway.
- Esperar: Léo (print RevenueCat, 048, anúncio religado ou não), Escobar (dados-2 de 14/12, vence hoje 20h).

## Atualização 2026-12-18
- Entregues: master-2 (regras do Arquivista). Bloqueadas (lider): cria-3, paywall-1, trafego-4. Criada D-20261218-dados-1 (Shelby).
- 20/12: coorte 06 a 13/12 fecha: preencher paywall-1 e master-2 de 15/12 no dia em que o print/privado chegar. 22/12: relatório do Hemingway.
- Esperar: Léo (print RevenueCat; gasto por dia 12–14 e 17/12; religação 043 e códigos cr-f*-1 nos links).

## Atualização 2026-12-19
- Entregue: ted-1. Bloqueadas (lider): mercado-4 (print Meta por dia 08–14/12), produto-2 (print RevenueCat coorte 06–13/12).
- Dia em que o print chegar: fechar mercado-4 (mín/máx diário), produto-2 e paywall-1/master-2 de uma vez. 20/12: leitura do teste "30 dias contra 7" só com n por braço ≥300. 22/12 relatório do Hemingway.
- Esperar: Léo (prints), Davi (OK pro banco-frases).

## Atualização 2026-12-20
- Entregues: produto-1, trafego-1. Bloqueada (lider): lojas-2 (webhook RevenueCat→PostHog, Davi). Criada D-20261220-dados-1 (produto, P3 27/12).
- Dia D da 1.0.9: pedir o código do build liberado e o horário por loja; rodar as consultas de D-20261219-produto-1 (corte trocado, dia D fora). 22/12 relatório do Hemingway.
- Esperar: Davi (webhook), Léo (print RevenueCat), coorte 06–13/12 fechada.

## Atualização 2026-12-21
- Reentregue: produto-1 (esperar aceite do Stark). Dia D: rodar a consulta uma vez por loja, INICIO no dia seguinte à liberação, linhas 1, 2, 3 e 3b.

## Atualização 2026-12-21 (rodada 1 do Conselho)
- Iniciativa nova: "Teste → pago por loja sem o privado" (integração nativa RevenueCat → PostHog; leitura em 27/12, só %). Se `store` não vier no evento, a hipótese cai.
- Criadas: D-20261221-dados-1 (Stark, P1 22/12 12h: sim/não ao Davi, passo a passo, conferir ID), D-20261221-dados-2 (Stark, P2 24/12 12h: dia, hora e build da 1.0.9 por loja).
- Devo: D-20261211-ted-1 (devolvida 21/12, 6 pontos; refazer até 22/12 12h); master-2 de 21/12 item 3 (rótulo corrigido em D-20261219-trafego-1, esperar aceite) e item 2 (coorte de 3 dias, 27/12). Mkt-1 segue 'sem dado + quem libera'.
- 22/12: rodar a consulta do PostHog de novo (ensaio de pago direto) e ler dados-1/-2 do Stark. 27/12: leitura da integração.

## Atualização 2026-12-24 (rodada 1 do Conselho)
- Iniciativa: "Teste → pago por loja sem o privado" segue; PostHog sem nenhum `rc_*` em 30 dias (integração desligada). Leitura 27/12 só se o Davi/Léo responder o sim/não (D-20261224-dados-1, Shelby leva 25/12 12h).
- Criadas: D-20261224-dados-1 (Shelby, P1 25/12 12h), -2 (Escobar, P2 27/12 12h, registro com hora de religação/pausa/recarga), -3 (Hemingway, P3 28/12 08h).
- Devo: produto-1 (venceu 24/12 18h; 4 linhas 7×3 dias até 25/12 12h), cria-3 (venceu 12h; 1º passo feito: `origem_campanha` guarda nome|id do anúncio; ensaio Android 26,5%, iOS 39,4%), professor-2 e trafego-1 (26/12), produto-1 de 23/12 e trafego-3 (27/12), 26/12 coorte de 3 dias fecha.
- Esperar: Davi (integração, dados-2 builds), Léo (UTMify logada, 064), alguém com escrita em scripts/ pro diff do banco de frases (dados-3, SIM do Shelby em 22/12).

## 2026-12-27
- [ ] 28/12: conferir se o banco-frases.json passou de 23 registros (acréscimo real).
- [ ] Cobrar print UTMify 7 dias (20 a 26/12) e alcance 30 dias da Meta com o Léo; preencher trafego-3 e professor-5 quando chegar.
- [ ] Pedir ao Davi o mapa build→versão (mx9s6v0g etc.) pra fechar a conta do ~31%.

## 2026-12-28 (rodada 1 do Conselho)
- Criadas: D-20261228-dados-1 (Stark, P1 29/12 20h), -2 (Hemingway, P3 04/01), -3 (Escobar, P2 30/12 12h). Aceitas: D-20261224-dados-2 e -3.
- [ ] Hoje 20h: entregar D-20261221-dados-4 (sem fonte: "sem dado + quem libera").
- [ ] 30/12: ler coorte de 3 dias por loja (ponte) e entregar a linha da master-2 até 31/12 12h; senão "sem dado".
- [ ] 30 e 31/12: cria-1 e produto-3; 01/01: lojas_respostas-1 (diff avaliacoes.py).
- Esperar: Davi (067, mapa de builds), Léo (print UTMify, 064).

## 2026-12-30
- [ ] 31/12 cedo: Léo responder export da Kavoo (professor-2) e print RevenueCat por loja (produto-1); se vier, refazer a linha da P-006 B antes do portão de 12h.
- [ ] 31/12: conferir aceite de trafego-1, produto-3, cria-1, professor-2 em até 24 h e registrar no histórico.
- [ ] 01/01: congelar MinhaMoto (RevenueCat) para a DRE de dezembro; Arquivista coleta Meta 31/12.
- [ ] Quando a UTMify voltar: 7 dias com as duas leituras e calcular o fator (total, AP-1, LC8); pedir frequência/CPM do Gerenciador.
- [ ] Rodar de novo a consulta de `compra_resultado` por build quando a coorte de 28 a 30/12 fechar.

## 2026-12-31 (rodada 1 do Conselho)
- Criadas: D-20261231-dados-1 (Shelby, P1 01/01 20h: sim/não robô por loja), -2 (Hemingway, P3 04/01 08h: MRR e retenção 2º mês), -3 (Escobar, P2 03/01 20h: registro de campanha 31/12 a 03/01). Reentregue D-20261228-produto-3 (aguarda aceite do Stark).
- [ ] 01/01 12h: entregar como "sem dado + quem libera" cria-2, mkt-1, produto-1 (21/12) e produto-3 (24/12, definir 2 eventos 1.0.10) se a ponte não trouxer corte por loja.
- [ ] Hoje à noite: conferir D-20261228-dados-3 (Escobar) no arquivo, registrar no histórico na hora.
- [ ] 01/01: lojas_respostas-1 (diff avaliacoes.py); congelar MinhaMoto para a DRE de dezembro.
- [ ] 04/01: ler dados-2 (coorte por loja) e dados-2 de 31/12 no relatório do Hemingway.
- Esperar: Léo (sim/não robô por loja, print UTMify, 064), Davi (067, hora por loja).

## Atualização 2027-01-01
- Entregues: cria-1 (v2), lojas_respostas-1, auditor-de-entregas-1, trafego-3. Bloqueada pro Léo: mkt-3 (T0 e acesso). Criada: D-20270101-dados-1 (Escobar, valor revisto de alcance).
- Próximo: cobrar o sim do Léo (org-ig-reels) e T0 dos Corretores; pedir ao Shelby OK pra aplicar os diffs de avaliacoes e quadro_demandas; leitura de 03/01 só quando houver T0.

## 2027-01-02
- Entregue: D-20261231-trafego-2 ('sem dado + quem libera', 6 células).
- [ ] 04/01 12h: conferir D-20261231-master-3 e resumo-pct.json; se vier pagamento por loja e o print da 064, refazer a leitura por estilo com faixa de n.
- [ ] 04/01 08h: relatório dados-2 (coorte por loja) com a mesma regra.
- [ ] Conferir em até 24 h o aceite desta entrega e registrar no histórico.
