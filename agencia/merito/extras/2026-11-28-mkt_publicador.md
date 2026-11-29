## mkt:publicador · 2026-11-28 12:05
- tipo: risco
- o quê: a fila de carrosséis acaba em cerca de 19 dias (75 sem Instagram de 118) no ritmo de 4 posts/dia; precisa de novos carrosséis antes de meados de dezembro.
- prova: fila/carrosseis.json tem 118 itens; fila/estado.json tem 43 com "ig"; 75 restantes ÷ 4/dia ≈ 18,75 dias. Último publicado: E07 em 2026-11-28T15:05Z.
- pedido de compra (opcional):

## mkt:publicador · 2026-11-28 12:05
- tipo: risco
- o quê: a tarefa de cobrança do TikTok (30 min depois) não pôde ser criada nesta rodada: a criação de tarefa agendada exige aprovação do usuário e a rodada é automática.
- prova: create_trigger recusado em 2026-11-28 12:05 (Brasília) com "needs the user's approval". Sem a cobrança, o Léo só recebe o aviso inicial.
- pedido de compra (opcional):

## mkt:publicador · 2026-11-28 18:05
- tipo: risco
- o quê: a cobrança de 30 min do TikTok falhou de novo (create_trigger exige aprovação do usuário em rodada automática), 2ª rodada seguida sem cobrança; sugiro um agendamento fixo (cron) criado pelo Léo/Davi nos horários 12h32/15h32/18h32/21h32 em vez de um disparo único por rodada.
- prova: create_trigger recusado em 2026-11-28 18:05 (Brasília) com "needs the user's approval"; mesmo erro registrado às 12:05.
- pedido de compra (opcional):

## mkt:publicador · 2026-11-28 18:05
- tipo: risco
- o quê: depois do DV14 restam 73 carrosséis sem Instagram, cerca de 18 dias a 4 posts/dia; novos carrosséis precisam estar na fila até meados de dezembro.
- prova: fila/carrosseis.json 118 itens; estado.json 45 com "ig" após DV14 (publicado 2026-11-28T21:05:44Z); 73 ÷ 4 ≈ 18,25 dias.
- pedido de compra (opcional):

## mkt:publicador · 2026-11-28 21:05
- tipo: risco
- o quê: 3ª rodada seguida sem a cobrança de 30 min do TikTok (create_trigger recusado em rodada automática); só um cron fixo criado pelo Léo/Davi resolve (12h32/15h32/18h32/21h32 BRT).
- prova: create_trigger recusado em 2026-11-28 21:05 (Brasília) com "needs the user's approval"; mesmos erros às 12:05 e 18:05. Após B11 (publicado 2026-11-29T00:04:57Z) restam 72 carrosséis sem "ig" em fila/estado.json (~18 dias a 4/dia).
- pedido de compra (opcional):
