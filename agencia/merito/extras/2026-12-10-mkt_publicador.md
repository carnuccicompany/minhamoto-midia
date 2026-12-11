## mkt:publicador · 2026-12-10 15:08
- tipo: risco
- o quê: A fila de carrosséis tem 30 posts sem Instagram publicado; com 4 posts por dia dura cerca de 7 dias (até ~17/12), então precisa de reposição de carrosséis antes disso.
- prova: fila/carrosseis.json tem 118 itens; fila/estado.json tem 88 com "ig" após publicar A13 hoje às 15:05 UTC.

## mkt:publicador · 2026-12-10 18:08
- tipo: melhoria
- o quê: A tarefa do publicador ainda dispara às 18h02, mas o publicador só tem horários 12h, 15h e 21h (18h ficou pro Reels desde 09/12). Às 18h não publica nada e a cobrança de TikTok seria de um post que não saiu. Sugestão: tirar o 18h02 do agendamento (ou o prompt tratar 18h como "Sem novidade"). Também: com 3 posts por dia, a fila (29 sem IG) dura cerca de 10 dias, não 7.
- prova: scripts/publicar.py linha 26 (HORARIOS = [12, 15, 21]); run 48647289271 de 10/12 às 21:05 UTC terminou com "Fora de um horário de postagem. Nada a fazer."


## mkt:publicador · 2026-12-10 21:10
- tipo: risco
- o quê: A criação da tarefa de cobrança do TikTok (create_trigger) foi negada nesta rodada das 21h ("precisa de aprovação do usuário" em execução agendada); sem ela o Léo não recebe o lembrete 30 min depois do post B19.
- prova: erro do create_trigger em 10/12 21:10 BRT; post B19 "Quando a peça não serviu" publicado às 00:05 UTC de 11/12 (fila/estado.json). Sugestão: criar a cobrança por tarefa recorrente fixa (cron 32 em 12, 15 e 21h) em vez de uma tarefa por rodada.
