
## mkt:publicador · 2026-12-12 12:02
- tipo: melhoria
- o quê: a rotina das 12h02/15h02/18h02/21h02 ainda dispara o publicar.yml, que está desligado desde 11/12 (decisão do Léo); todo disparo dá HTTP 422. Sugestão: pausar a rotina ou apontá-la ao perfil novo quando a postagem automática dele existir.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml → state "disabled_manually" (11/12 15:38); agencia/memoria/decisoes.md linha 190.
