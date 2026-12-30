
## mkt:publicador · 2026-12-29 12:05
- tipo: melhoria
- o quê: o disparo das 12h02 foi recusado de novo (HTTP 422, "disabled workflow"): publicar.yml segue desligado de propósito desde 11/12 (18 dias). Rotina de 4 disparos/dia sem efeito; pedir ao Léo pra pausá-la ou apontá-la pro repostar.yml (ativo).
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00.
## mkt:publicador · 2026-12-29 21:02
- tipo: risco
- o quê: o workflow publicar.yml está desligado manualmente; o disparo das 21h02 retornou HTTP 422 e não saiu post no Instagram/Facebook.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml -> state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run em 2026-12-11T18:03:52Z (workflow_dispatch, success).
