## mkt:publicador · 2027-01-01 18:02
- tipo: melhoria
- o quê: o disparo das 12h02/15h02/18h02/21h02 segue recusado (HTTP 422, workflow desligado de propósito pelo Léo em 11/12); são 4 chamadas/dia sem efeito há 21 dias. Sugestão: pausar esta rotina até existir workflow ativo pro perfil novo.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml -> state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; decisoes.md linha 190.
