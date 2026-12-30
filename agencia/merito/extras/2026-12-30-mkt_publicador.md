
## mkt:publicador · 2026-12-30 12:02
- tipo: melhoria
- o quê: o disparo das 12h02 foi recusado (HTTP 422, workflow desligado); publicar.yml segue em disabled_manually desde 11/12 (19 dias), então esta rotina de 4 disparos/dia não publica nada. Sugestão: pausar a rotina ou apontá-la pro workflow ativo, se o Léo quiser posts automáticos de volta.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml -> state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z.
