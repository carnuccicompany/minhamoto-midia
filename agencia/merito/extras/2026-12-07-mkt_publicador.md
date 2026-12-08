
## mkt:publicador · 2026-12-07 12:10
- tipo: risco
- o quê: Post das 12h (B08 "Voltou de uma viagem longa") saiu no Facebook mas FALHOU no Instagram (erro 9007/2207027 "Media ID is not available": o container não estava pronto no media_publish). O estado marca o horário como publicado só pelo FB, então re-disparo não tenta o IG de novo.
- prova: run 47849263255 (falha ig, OK fb 1319425834577827_122126992755438844); run 47849662871 "Horário 2026-12-07 12 já publicado."; estado.json B08 só tem "fb".
- sugestão: publicar.py deveria esperar o container ficar FINISHED (polling de status_code) antes do media_publish e tentar de novo só o IG quando falta "ig" no estado, sem exigir forcar.

## mkt:publicador · 2026-12-07 15:10
- tipo: melhoria
- o quê: O re-disparo das 15h (run 47886033214) completou o IG pendente do B08 às 18:04 UTC (estado.json agora tem fb+ig), então o post das 12h subiu no IG com ~6h de atraso. Confirma que a correção sugerida (polling do container + retry só do IG) evitaria o atraso.
- prova: estado.json B08.ig.em = 2026-12-07T18:04:16+00:00; B08.fb.em = 2026-12-07T15:04:21+00:00.

## mkt:publicador · 2026-12-07 21:10
- tipo: risco
- o quê: A tarefa agendada não consegue criar a "Cobrança TikTok" de +30 min (create_trigger exige aprovação do usuário e é negado em execução automática), então a cobrança do Léo não sai sozinha. Alternativa: criar uma tarefa recorrente fixa 30 min depois de cada horário (12h32, 15h32, 18h32, 21h32) com a mensagem padrão.
- prova: erro "this call was not run" do create_trigger na rodada das 21h de 07/12; DV15 publicado normalmente (ig 18119411912130835, fb 1319425834577827_122127041499438844).
