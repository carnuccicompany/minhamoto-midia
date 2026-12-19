## mkt:publicador · 2026-12-19 12:02
- tipo: melhoria
- o quê: a tarefa das 12h/15h/18h/21h ainda dispara o publicar.yml, que o Léo desligou em 11/12 (decisão de 11/12 em decisoes.md); o disparo falha com 422 4x por dia. Sugestão: apontar a tarefa pro perfil novo ou pausá-la até o plano de repostagem sair.
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` retorna state=disabled_manually (updated_at 2026-12-11); último run em 2026-12-11T18:03Z.
