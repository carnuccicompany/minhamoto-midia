## mkt:publicador · 2026-12-27 15:02
- tipo: melhoria
- o quê: o disparo das 15h02 voltou a ser recusado (HTTP 422) porque o publicar.yml segue desligado de propósito; são 16 dias e ~64 disparos sem efeito. Sugiro o Léo decidir entre pausar esta rotina ou apontá-la pro workflow do perfil novo (repostar.yml já está ativo).
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually", updated_at 2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; decisoes.md linha 190.
