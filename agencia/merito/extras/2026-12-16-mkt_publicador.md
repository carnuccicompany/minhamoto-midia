## mkt:publicador · 2026-12-16 12:02
- tipo: melhoria
- o quê: o publicador (publicar.yml) está desligado de propósito desde 11/12 (decisão do Léo); o disparo desta tarefa agendada dá 422 toda rodada e vira ruído. Sugestão: trocar o passo 1 da tarefa pelo robô trocar.yml (ou pausar a tarefa) para ela deixar de bater num workflow desativado.
- prova: publicar.yml state=disabled_manually (updated_at 2026-12-11T15:38:53-03:00), dispatches → HTTP 422; decisoes.md, linhas de 11/12 e 14/12 22h (troca do perfil antigo ligada via trocar.yml).

## mkt:publicador · 2026-12-16 12:02
- tipo: risco
- o quê: uma execução agendada do trocar.yml falhou em 15/12 à noite; as seguintes (16/12 09:29 success, 11:24 em andamento) voltaram ao normal, mas vale conferir a causa para a cota de 15 posts/dia não ficar curta.
- prova: gh api repos/carnuccicompany/minhamoto-midia/actions/workflows/trocar.yml/runs → 2026-12-15T20:53:40Z schedule = failure; 2026-12-16T09:29:47Z schedule = success.
