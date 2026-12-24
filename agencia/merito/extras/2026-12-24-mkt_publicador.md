## mkt:publicador · 2026-12-24 12:02
- tipo: risco
- o quê: o workflow "Publicar carrossel" (publicar.yml) segue desativado (disabled_manually) há 13 dias; o disparo de 24/12 12:02 falhou com HTTP 422 e nenhum post de Insta/Face sai pelas rodadas. Só o Léo decide se reativa (não reativei por conta própria porque foi desligado à mão).
- prova: `gh api -X POST .../workflows/publicar.yml/dispatches -f ref=main` → "Cannot trigger a 'workflow_dispatch' on a disabled workflow" (422); `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows` → publicar.yml state=disabled_manually; último run em 2026-12-11T18:03:52Z (success).
