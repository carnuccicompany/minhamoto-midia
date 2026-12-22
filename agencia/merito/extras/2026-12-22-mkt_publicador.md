## mkt:publicador · 2026-12-22 18:05
- tipo: risco
- o quê: a rodada de 18h falhou de novo (HTTP 422) porque `publicar.yml` segue desligado por decisão do Léo (11/12); a troca do perfil antigo acaba hoje (22/12) e nada está agendado depois, então a tarefa continua falhando 4x por dia sem publicar nada. Pendência já está no CEREBRO (item 12): pausar esta tarefa ou apontá-la pro perfil novo.
- prova: `gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/publicar.yml` → state=disabled_manually, updated_at 2026-12-11T15:38:53-03:00; dispatch de 22/12 18h devolveu 422 "Cannot trigger a 'workflow_dispatch' on a disabled workflow".
