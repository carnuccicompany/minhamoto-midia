## mkt:publicador · 2027-01-01 21:02
- tipo: melhoria
- o quê: o disparo segue recusado (HTTP 422): o publicar.yml está desligado de propósito desde 11/12 (robô do perfil antigo). São 4 chamadas/dia sem efeito há 22 dias; sugiro pausar esta rotina até existir workflow ativo pro perfil novo (ou o Léo religar).
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml -> state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; decisoes.md, entrada "11/12 (Léo)".
