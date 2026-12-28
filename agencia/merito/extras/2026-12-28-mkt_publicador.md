
## mkt:publicador · 2026-12-28 15:07
- tipo: melhoria
- o quê: o disparo das 15h02 foi recusado de novo (HTTP 422): publicar.yml segue desligado de propósito desde 11/12. Rotina roda 4x/dia sem efeito; sugiro o Léo pausar esta rotina ou apontá-la pro repostar.yml (ativo).
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z.
