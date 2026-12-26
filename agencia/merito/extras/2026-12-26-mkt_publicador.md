## mkt:publicador · 2026-12-26 15:02
- tipo: melhoria
- o quê: a rodada das 15h02 repetiu o 422 do publicar.yml (desligado de propósito em 11/12); são 4 disparos por dia sem efeito há 15 dias. Sugiro pausar essas rodadas até existir o publicador do perfil novo, ou apontar o disparo pro workflow dele.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; agencia/memoria/decisoes.md linha 190.
