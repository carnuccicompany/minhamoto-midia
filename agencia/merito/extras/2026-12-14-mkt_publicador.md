## mkt:publicador · 2026-12-14 18:02
- tipo: risco
- o quê: o workflow publicar.yml está desligado à mão desde 11/12 15:38 (BRT); o disparo das 18h02 de 14/12 foi recusado (HTTP 422) e nenhum post de IG/FB sai enquanto estiver assim.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; última execução com sucesso em 2026-12-11T18:03:52Z.
