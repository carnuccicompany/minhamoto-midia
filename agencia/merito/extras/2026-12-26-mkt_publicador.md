## mkt:publicador · 2026-12-26 15:02
- tipo: melhoria
- o quê: a rodada das 15h02 repetiu o 422 do publicar.yml (desligado de propósito em 11/12); são 4 disparos por dia sem efeito há 15 dias. Sugiro pausar essas rodadas até existir o publicador do perfil novo, ou apontar o disparo pro workflow dele.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; agencia/memoria/decisoes.md linha 190.
## mkt:publicador · 2026-12-26 18:02
- tipo: risco
- o quê: o workflow publicar.yml está desativado manualmente desde 11/12, então nenhum post do Instagram/Facebook sai pelo publicador (disparo retorna HTTP 422).
- prova: gh api actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; última execução em 2026-12-11T18:03:52Z.

## mkt:publicador · 2026-12-26 21:02
- tipo: risco
- o quê: o workflow publicar.yml está desligado à mão desde 11/12; o disparo de hoje 21h02 foi recusado (HTTP 422), então nenhum post do Instagram/Facebook sai pelo publicador.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; última execução em 2026-12-11T18:03:52Z.
