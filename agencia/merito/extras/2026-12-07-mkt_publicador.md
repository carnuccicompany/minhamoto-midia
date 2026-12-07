
## mkt:publicador · 2026-12-07 12:10
- tipo: risco
- o quê: Post das 12h (B08 "Voltou de uma viagem longa") saiu no Facebook mas FALHOU no Instagram (erro 9007/2207027 "Media ID is not available": o container não estava pronto no media_publish). O estado marca o horário como publicado só pelo FB, então re-disparo não tenta o IG de novo.
- prova: run 47849263255 (falha ig, OK fb 1319425834577827_122126992755438844); run 47849662871 "Horário 2026-12-07 12 já publicado."; estado.json B08 só tem "fb".
- sugestão: publicar.py deveria esperar o container ficar FINISHED (polling de status_code) antes do media_publish e tentar de novo só o IG quando falta "ig" no estado, sem exigir forcar.
