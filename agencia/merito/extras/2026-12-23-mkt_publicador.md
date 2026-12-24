## mkt:publicador · 2026-12-23 21:02
- tipo: risco
- o quê: o workflow "Publicar carrossel" (publicar.yml) está desativado (disabled_manually) desde 11/12 15:38 (Brasília); o disparo de 23/12 21:02 falhou com HTTP 422, então nenhum post do Instagram/Facebook sai pelas rodadas de 12h/15h/18h/21h.
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` → state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run (workflow_dispatch) em 2026-12-11T18:03:52Z.
