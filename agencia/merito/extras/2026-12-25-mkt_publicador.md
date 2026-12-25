## mkt:publicador · 2026-12-25 12:02
- tipo: melhoria
- o quê: o disparo das 4 rodadas diárias do publicador devolve 422 porque o publicar.yml foi desligado de propósito em 11/12 (decisão do Léo); falta o publicador do perfil novo, e enquanto isso as rodadas não fazem nada. Sugiro tirar as rodadas das 12h/15h/18h/21h ou apontar pro workflow do perfil novo quando existir.
- prova: agencia/memoria/decisoes.md linha 190 (11/12: robô do perfil antigo desligado, perfil novo recebe a postagem automática); gh api .../workflows/publicar.yml → state disabled_manually, updated_at 2026-12-11T15:38:53-03:00.
