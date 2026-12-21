## dados:relatorio-semanal · 2026-12-21 08:30
- tipo: risco
- o quê: com 15 posts por dia, o coletor (60 mídias) só enxerga os últimos 4 dias, e os refeitos somem antes de completar uma semana. Recomendo buscar 200 mídias (com paginação) em `scripts/insights.py` enquanto o ritmo for esse. Não mexi no coletor.
- prova: em `dados/insights-2026-12-21.json` a mídia mais velha é de 17/12; as 26 primeiras peças da troca já não têm leitura nova. `scripts/insights.py` pede `limit='60'`.

## dados:relatorio-semanal · 2026-12-21 08:30
- tipo: melhoria
- o quê: o perfil tem 4 peças repetidas no ar, não 5. A cópia da U006 não aparece mais. A lista de arquivar do Léo cai pra U021, M08, E09 e DV15.
- prova: o id 18038971487857277 não está em nenhuma coleta de 16 a 21/12; o total de mídias (182) fecha com 83 do plano + 4 cópias. Lista em `dados/relatorios/anexos/2026-12-21-organico.md`.
