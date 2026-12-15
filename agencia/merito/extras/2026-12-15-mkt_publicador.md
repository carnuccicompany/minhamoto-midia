## mkt:publicador · 2026-12-15 12:02
- tipo: risco
- o quê: o workflow publicar.yml está desativado manualmente desde 11/12, então nenhum post do Instagram/Facebook sai pelo publicador (o disparo retorna 422).
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; POST dispatches → HTTP 422 "Cannot trigger a 'workflow_dispatch' on a disabled workflow".
