## mkt:publicador · 2026-12-02 21:05
- tipo: risco
- o quê: a cobrança de TikTok falhou pela 3ª rodada seguida (12h, 18h e 21h de 02/12): create_trigger é recusado em rodada automática. Sem tarefa recorrente fixa (12h32, 15h32, 18h32, 21h32 Brasília), o Léo só recebe o lembrete inicial, sem a cobrança de 30 min que ele pediu em 24/11.
- prova: 3 recusas "precisa de aprovação do usuário" em 02/12; posts B14 (21:04 UTC) e S05 (00:04 UTC) saíram sem cobrança.
- pedido de compra (opcional): nenhum

## mkt:publicador · 2026-12-03 15:06
- tipo: risco
- o quê: a cobrança de TikTok das 30 min segue sem sair (rodada das 15h de 03/12 também recusada: create_trigger exige aprovação do usuário em rodada automática). Sugestão: criar 4 tarefas recorrentes fixas (12h32, 15h32, 18h32, 21h32 Brasília) que só mandam a mensagem de cobrança.
- prova: recusa "precisa de aprovação do usuário" em 03/12 15h; B13 publicado 18:04 UTC sem cobrança agendada.

## mkt:publicador · 2026-12-03 18:08
- tipo: risco
- o quê: cobrança de TikTok das 18h de 03/12 também recusada (create_trigger exige aprovação em rodada automática); 3ª recusa seguida só hoje e 5ª desde 02/12. Fila de carrosséis: 55 sem Instagram, ~14 dias no ritmo de 4 por dia.
- prova: E02 publicado 21:03 UTC (fila/estado.json); recusa "precisa de aprovação do usuário" na rodada das 18h.

## mkt:publicador · 2026-12-04 00:10
- tipo: risco
- o quê: cobrança de TikTok das 21h (DV25) também recusada: create_trigger exige aprovação do usuário em rodada automática. 4ª recusa seguida só hoje. Cobrança só funciona se virar 4 tarefas recorrentes fixas (12h32, 15h32, 18h32, 21h32 Brasília) criadas pelo Léo, ou se o aviso passar a ser enviado pelo workflow publicar.yml.
- prova: recusa "precisa de aprovação do usuário" na rodada das 21h; DV25 publicado 00:04 UTC (fila/estado.json); 53 carrosséis restantes na fila.
