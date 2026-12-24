## mkt:publicador · 2026-12-24 12:02
- tipo: risco
- o quê: o workflow "Publicar carrossel" (publicar.yml) segue desativado (disabled_manually) há 13 dias; o disparo de 24/12 12:02 falhou com HTTP 422 e nenhum post de Insta/Face sai pelas rodadas. Só o Léo decide se reativa (não reativei por conta própria porque foi desligado à mão).
- prova: `gh api -X POST .../workflows/publicar.yml/dispatches -f ref=main` → "Cannot trigger a 'workflow_dispatch' on a disabled workflow" (422); `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows` → publicar.yml state=disabled_manually; último run em 2026-12-11T18:03:52Z (success).
## mkt:publicador · 2026-12-24 15:02
- tipo: risco
- o quê: o workflow "Publicar carrossel" (publicar.yml) está desativado manualmente desde 11/12 15:38; o disparo das rodadas devolve HTTP 422, então nenhum post sai por ele.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run com sucesso em 2026-12-11T18:03:52Z.
## mkt:publicador · 2026-12-24 18:02
- tipo: risco
- o quê: pela 3ª rodada do dia o disparo do publicador falha com HTTP 422 (workflow desativado à mão em 11/12); véspera de Natal sem nenhum post de Insta/Face saindo. Se o desligamento foi de propósito, vale tirar o publicador das 4 rodadas diárias.
- prova: gh api -X POST .../workflows/publicar.yml/dispatches → 422 "disabled workflow"; state=disabled_manually, updated_at 2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z.
