## mkt:publicador · 2026-12-01 18:10
- tipo: risco
- o quê: A05 (Documentos à mão) saiu às 21:04Z (18h BRT); a cobrança de 30 min do TikTok não foi criada de novo (create_trigger exige aprovação do usuário em rodada agendada). Solução estável: tarefas fixas 12h32/15h32/18h32/21h32 BRT criadas pelo Léo.
- prova: erro "needs the user's approval" em 2026-12-01T21:07Z; fila/estado.json: A05 ig em 2026-12-01T21:04:46Z, restam 61 sem "ig" (~15 dias a 4/dia).
- pedido de compra (opcional):

## mkt:publicador · 2026-12-01 21:08
- tipo: risco
- o quê: DV07 (Mais de uma moto) saiu às 00:04Z (21h BRT) e a cobrança de 30 min do TikTok de novo não pôde ser criada (2ª rodada seguida); sem tarefa fixa criada pelo Léo, ele só recebe o aviso das :02 e nenhuma cobrança.
- prova: create_trigger recusado em 2026-12-02T00:05Z ("needs the user's approval"); fila/estado.json: DV07 ig em 2026-12-02T00:04:19Z, 58 publicados de 118 (60 na fila, ~15 dias a 4/dia).
