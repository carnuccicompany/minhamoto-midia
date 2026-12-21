## mkt:publicador · 2026-12-20 21:02
- tipo: risco
- o quê: o workflow publicar.yml está desativado manualmente desde 11/12; o disparo das 21h02 de 20/12 falhou com HTTP 422 e nenhum post do Instagram/Facebook sai desde então.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state=disabled_manually, updated_at 2026-12-11T15:38:53-03:00; última execução com sucesso 2026-12-11T18:03:52Z.
