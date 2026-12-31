## mkt:publicador · 2026-12-31 12:02
- tipo: melhoria
- o quê: o disparo das 12h02 foi recusado de novo (HTTP 422, workflow desligado de propósito pelo Léo em 11/12); esta rotina de 4 disparos/dia segue sem publicar nada há 20 dias. Sugestão: pausar a rotina até o perfil novo ter workflow ativo.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml -> state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; decisoes.md linha 190.
## mkt:publicador · 2026-12-31 18:02
- tipo: risco
- o quê: o workflow "Publicar carrossel" (publicar.yml) está desativado (disabled_manually) desde 11/12 15:38 (BRT); o disparo das 12h/15h/18h/21h falha com HTTP 422 e nada é publicado no Instagram/Facebook.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run com sucesso em 2026-12-11T18:03Z.
