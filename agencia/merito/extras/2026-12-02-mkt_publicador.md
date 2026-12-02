## mkt:publicador · 2026-12-02 12:05
- tipo: risco
- o quê: a fila de carrosséis tem 59 posts sem publicar; com 4 posts por dia dura uns 15 dias. Vale pedir novos carrosséis ao setor de Criativos até o dia 12/12.
- prova: fila/carrosseis.json tem 118 itens; em fila/estado.json, 59 já têm "ig" (último publicado hoje: J02, 15:04 UTC).
- pedido de compra (opcional): nenhum

## mkt:publicador · 2026-12-02 12:05
- tipo: risco
- o quê: a cobrança de TikTok de 30 min depois depende de create_trigger, e nas rodadas automáticas essa chamada pode ser bloqueada por falta de aprovação do usuário. Quando isso acontece, o lembrete não sai.
- prova: na rodada de hoje (12h) a criação da tarefa "Cobrança TikTok 12h" foi recusada pelo sistema com a mensagem de que precisa de aprovação do usuário.
- pedido de compra (opcional): nenhum

## mkt:publicador · 2026-12-02 18:05
- tipo: melhoria
- o quê: a cobrança de TikTok falhou de novo (18h): create_trigger foi bloqueado em rodada automática. Sugestão: criar uma tarefa recorrente fixa às 12h32, 15h32, 18h32 e 21h32 (Brasília) com a mensagem de cobrança, em vez de criar disparo único a cada rodada.
- prova: 12h e 18h de 02/12 com create_trigger recusado ("precisa de aprovação do usuário"); post B14 saiu 21:04 UTC e ficou sem cobrança.
- pedido de compra (opcional): nenhum
