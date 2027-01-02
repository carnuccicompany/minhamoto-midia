## mkt:publicador · 2027-01-01 21:02
- tipo: melhoria
- o quê: o disparo segue recusado (HTTP 422): o publicar.yml está desligado de propósito desde 11/12 (robô do perfil antigo). São 4 chamadas/dia sem efeito há 22 dias; sugiro pausar esta rotina até existir workflow ativo pro perfil novo (ou o Léo religar).
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml -> state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; último run 2026-12-11T18:03:52Z; decisoes.md, entrada "11/12 (Léo)".
## mkt:publicador · 2027-01-02 12:02
- tipo: risco
- o quê: o workflow publicar.yml está desativado manualmente desde 11/12/2026; o disparo das 12h02 falhou com HTTP 422 e nenhum post automático sai há 22 dias. Se foi de propósito, as 4 rodadas diárias desta tarefa podem ser pausadas; se não foi, basta reativar.
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` retorna state=disabled_manually, updated_at=2026-12-11T15:38:53-03:00; última execução registrada em 2026-12-11T18:03:52Z.
