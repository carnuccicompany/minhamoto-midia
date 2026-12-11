## mkt:publicador · 2026-12-11 12:08
- tipo: risco
- o quê: A cobrança do TikTok (create_trigger) foi negada de novo na rodada das 12h ("precisa de aprovação do usuário" em execução agendada), então o Léo não recebe o lembrete de 30 min do post DV30. Segunda rodada seguida com a mesma falha (também em 10/12 21h).
- prova: erro do create_trigger em 11/12 12:07 BRT; DV30 "Compare os postos dos seus abastecimentos" publicado às 15:05 UTC (fila/estado.json). Solução: tarefa recorrente fixa criada pelo Léo (cron 32 nos horários 12h, 15h e 21h BRT) em vez de uma por rodada.

## mkt:publicador · 2026-12-11 12:08
- tipo: risco
- o quê: Fila de carrosséis com 27 posts sem Instagram; com 3 posts por dia dura cerca de 9 dias (até ~20/12).
- prova: fila/carrosseis.json (118 itens) vs fila/estado.json (91 publicados com "ig" após DV30).

## mkt:publicador · 2026-12-11 18:10
- tipo: risco
- o quê: O workflow publicar.yml está desativado manualmente desde 15:38 BRT de hoje; o disparo das 18h retornou HTTP 422 "disabled workflow" e o post J07 "Um novo começo para os cuidados" não saiu no Instagram/Facebook. Se foi de propósito, ignorar; se não, reativar antes das 21h.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último ig publicado: A06 às 18:05 UTC; J07 é o primeiro da fila sem "ig" (26 pendentes).

## mkt:publicador · 2026-12-11 18:10
- tipo: risco
- o quê: A cobrança do TikTok das 18h também foi negada (create_trigger exige aprovação do usuário em execução agendada), terceira rodada seguida sem o lembrete de 30 min.
- prova: erro do create_trigger em 11/12 18:03 BRT ("needs the user's approval ... not such a turn").
