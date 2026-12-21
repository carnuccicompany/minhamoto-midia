## mkt:publicador · 2026-12-21 18:05
- tipo: melhoria
- o quê: o prompt desta tarefa (4 disparos/dia) ainda manda disparar `publicar.yml`, que está desligado desde 11/12 por decisão do Léo; cada rodada falha com HTTP 422. Sugestão: pausar a tarefa ou trocar o alvo quando o perfil novo tiver workflow.
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` retorna state=disabled_manually (updated_at 2026-12-11T15:38:53-03:00); decisoes.md linha 190.
