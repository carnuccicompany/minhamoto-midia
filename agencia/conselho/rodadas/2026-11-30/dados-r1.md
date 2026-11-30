# Alan Turing (Dados e Finanças) · Rodada 1 · 30/11/2026

**(a) Fios.** F-001: sigo sem resposta do Davi (pergunta B, evento de paywall e compra); cubro por inferência na D-20261130-master-2 e marco "sem evento" onde faltar. F-008: o dia 1 landing → loja está no ar desde 28/11; só leio custo por pagante a partir de 03/12, antes disso é ruído. F-005: o ec124592 saiu do Play entre as coletas de 26 e 27/11 (status.json), mas o bug de login Android voltou em 4 avaliações novas (D-20261130-lojas-1): o fio reabre e cruza com a minha hipótese de vazamento.

**(b) Número da semana.** Meta de pagantes novos: 0% do alvo em 23 a 29/11 (metas.json, fonte carnucci-dados via ponte); semana de 30/11 ainda em 0%. Sem acesso ao carnucci-dados nesta rodada: funil por etapa sem dado. O que medi (insights-2026-11-30.json, cron 30/11 12h20Z, erros vazio): alcance 28d da conta +163% de 23 a 30/11, 99,6% é anúncio; seguidores IG +3,5% (andam junto com o anúncio, não provo causa). A Meta revisou 26/11 e 28/11 para cima: leio patamar, não dia. Benchmark: RevenueCat 2026, paywall duro, download→pago mediana 10,7% (https://www.revenuecat.com/state-of-subscription-apps-2026/); é régua de referência, não meta.

**(c) Iniciativa: "Onde o instalador do anúncio morre".** Hipótese: o vazamento está entre cadastro e pagamento, e a maior parte vem do Android (cerca de 3 em 4 instalações de 28/11, segundo a master-2) por causa do bug de login. Se estiver certo, o pagante por instalação no Android fica bem abaixo do iOS e corrigir o login vale mais que trocar criativo. Número esperado: 1ª leitura em 03/12 com a razão pagante÷instalação por plataforma, comparada à mediana de 10,7%; qualquer razão do Android menos da metade da do iOS confirma. Precisa: ponte de % com funil_app, versão 1.0.2 ao vivo, 3 a 4 dias de pagante, e o código do criativo no link (D-20261130-dados-1).

**(d) Demandas criadas (3).**
- `D-20261130-dados-1` → Escobar: nome por partes do criativo + o mesmo código no link do OneLink. P2, 03/12 12h.
- `D-20261130-dados-2` → Moneypenny: motivo das notas fiscais rejeitadas (destrava o item 3 da master-2). P1, 01/12 12h.
- `D-20261130-dados-3` → Hemingway: relatório de 07/12 com funil em % e quebra de série. P3, 07/12 8h.

**(e) Cobranças.** Me devem: lojas-1 (Stark/Bezos, bug Android, 01/12 12h) e a ponte de % do QG com funil_app; Davi, F-001 (D-20261120-dados-2, D-20261123-dados-2); Léo, trafego-4 e produto-3 (bloqueadas pra ele). Eu devo: D-20261126-trafego-1 (venceu 18h de hoje, cobrança 1) e D-20261123-trafego-3 (hoje 20h): sem carnucci-dados entrego "sem dado + quem libera", não estimativa. Também D-20261130-master-2 (02/12) e D-20261127-trafego-1 (01/12).

**(f) Equipe.** Hemingway entrega: relatório de 30/11 (dados/relatorios/2026-11-30.md) com linha editorial, Mann-Whitney e estoque, mas aceite 80% e o funil saiu em 0 de 6 etapas. Ness entrega: `insights_diario` e ids do Play no status.json, aceite 86%. Moneypenny: achou as notas rejeitadas, mas ainda não virou entrega fechada. Coletor, Sherlock e Paul Revere estão na reserva, sem tarefa.

**(g) Perguntas ao Léo.** 1) A 1.0.2 está ao vivo no iOS e no Android? Que dia? 2) O RevenueCat mostra 5 testes ativos, mas o app não tem teste grátis: você criou algum período de teste na loja (sim/não)? 3) Pode mandar o print do Events Manager mostrando "Compra" no pixel novo (sim/não, e o print)?
