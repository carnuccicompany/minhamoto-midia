## mkt:publicador · 2026-12-25 12:02
- tipo: melhoria
- o quê: o disparo das 4 rodadas diárias do publicador devolve 422 porque o publicar.yml foi desligado de propósito em 11/12 (decisão do Léo); falta o publicador do perfil novo, e enquanto isso as rodadas não fazem nada. Sugiro tirar as rodadas das 12h/15h/18h/21h ou apontar pro workflow do perfil novo quando existir.
- prova: agencia/memoria/decisoes.md linha 190 (11/12: robô do perfil antigo desligado, perfil novo recebe a postagem automática); gh api .../workflows/publicar.yml → state disabled_manually, updated_at 2026-12-11T15:38:53-03:00.
## mkt:publicador · 2026-12-25 15:02
- tipo: risco
- o quê: o workflow publicar.yml está desativado manualmente desde 11/12 e o disparo das 15h02 falhou (HTTP 422); sem ele nenhum post sai no Instagram/Facebook.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run em 2026-12-11T18:03:52Z
## mkt:publicador · 2026-12-25 21:02
- tipo: risco
- o quê: o workflow publicar.yml está desativado manualmente desde 11/12 e nenhum post do Instagram/Facebook sai pelo publicador há ~14 dias; o disparo das 21h02 foi recusado (HTTP 422).
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` retorna state=disabled_manually, updated_at 2026-12-11T15:38:53-03:00; última execução registrada em 2026-12-11T18:03:52Z.
