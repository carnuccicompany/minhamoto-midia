## mkt:publicador · 2026-11-29 12:05
- tipo: risco
- o quê: 4ª rodada seguida sem a cobrança de 30 min do TikTok (create_trigger recusado em rodada automática); só um cron fixo criado pelo Léo/Davi (12h32/15h32/18h32/21h32 BRT) resolve.
- prova: create_trigger recusado em 2026-11-29 12:05 (Brasília) com "needs the user's approval"; mesmo erro em 28/11 às 12:05, 18:05 e 21:05.
- pedido de compra (opcional):

## mkt:publicador · 2026-11-29 12:05
- tipo: risco
- o quê: após CM04 (publicado 2026-11-29T15:04:58Z) restam 71 carrosséis sem Instagram, cerca de 17,75 dias a 4 posts/dia; novos carrosséis precisam entrar na fila até meados de dezembro.
- prova: fila/carrosseis.json 118 itens; fila/estado.json 47 com "ig"; 71 ÷ 4 ≈ 17,75 dias.
- pedido de compra (opcional):

## mkt:publicador · 2026-11-29 15:12
- tipo: risco
- o quê: desde 16/11 há 7 horários sem post no Insta/Face (4 posts/dia previstos); cada buraco é ~1 carrossel a menos de alcance, e a cobrança do TikTok de 30 min segue sem rodar (create_trigger recusado de novo às 15:10).
- prova: fila/estado.json "horarios_feitos" não tem 2026-11-21 15, 2026-11-22 12/15/21, 2026-11-24 18 e 2026-11-26 18; S02 saiu às 18:04Z de 29/11 e restam 70 sem "ig".
- pedido de compra (opcional):

## mkt:publicador · 2026-11-29 18:08
- tipo: melhoria
- o quê: A17 saiu às 21:04Z (18h BRT); a cobrança de 30 min do TikTok segue bloqueada (create_trigger recusado de novo às 18:06Z). Criar 4 tarefas recorrentes fixas (12h32/15h32/18h32/21h32 BRT) com a mensagem pronta tiraria o bloqueio de vez.
- prova: erro "needs the user's approval" em 2026-11-29 21:06Z; restam 69 carrosséis sem "ig" em fila/estado.json (~17 dias a 4/dia).
- pedido de compra (opcional):

## mkt:publicador · 2026-11-29 21:08
- tipo: risco
- o quê: CM05 saiu às 00:04Z (21h BRT) e a cobrança de 30 min do TikTok foi recusada de novo (5ª rodada seguida); sem tarefa fixa 12h32/15h32/18h32/21h32 BRT o Léo não recebe o lembrete.
- prova: create_trigger recusado em 2026-11-30T00:36Z com "needs the user's approval"; fila/estado.json: CM05 ig em 2026-11-30T00:04:47Z, restam 68 sem "ig".
- pedido de compra (opcional):
