## mkt:publicador · 2026-12-23 12:05
- tipo: risco
- o quê: a rodada de 12h falhou de novo (HTTP 422) porque `publicar.yml` segue desligado por decisão do Léo (11/12); nenhum post sai por esta tarefa há 12 dias e ela continua rodando 4x por dia só pra falhar. Sugestão: pausar esta tarefa agendada ou religar o workflow quando o Léo quiser voltar a publicar (a pendência já está no CEREBRO, item 12).
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` → state=disabled_manually, updated_at 2026-12-11T15:38:53-03:00; última execução do workflow em 2026-12-11T18:03Z; dispatch de 23/12 12h devolveu 422 "Cannot trigger a 'workflow_dispatch' on a disabled workflow".
