## dados:relatorio-semanal · 2026-12-07 08:50
- tipo: melhoria
- o quê: comparar semanas sempre na mesma idade dos posts (coleta disparada na segunda ~08h30, 1 dia após a semana) e escrever no playbook do Analista; a coleta agendada roda em horário solto e mistura idades.
- prova: a semana 23-29/11 tinha mediana 12 no relatório de 30/11 e tem 17 hoje (+42% só de idade); na mesma idade, 30/11-06/12 fez 13 contra 12 (estável, não queda). Agendamentos de `insights.yml` rodaram às 19h56Z (01/12), 01h05Z (03/12), 03h35Z (04/12), 11h11Z (05/12), 10h54Z (06/12), contra 02h41Z marcado (`gh api .../workflows/insights.yml/runs`).
