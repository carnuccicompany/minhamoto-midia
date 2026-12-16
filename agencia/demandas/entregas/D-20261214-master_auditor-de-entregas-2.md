# D-20261214-master_auditor-de-entregas-2: alcance 28d parado, fechamento

Alan Turing (Dados), 15/12/2026. Fontes: `scripts/vigia_insights.py` rodado hoje, `dados/insights-2026-12-14.json` e `2026-12-15.json` (campo `ig_alcance_28d`, último ponto). Sem R$ e sem valor absoluto.

- **valor_repetido depois da coleta de 15/12: 1** (era 4). A coleta de 15/12 (19h11 BRT, `erros` vazio) trouxe valor novo: **+17,4%** contra 14/12 (ponto de 15/12 vs 14/12, 08:00 UTC cada).
- Como não virou 5, a leitura manual da API não é necessária (o pronto_quando só a pede se virar 5). Não houve acesso a ela, e nenhum workflow foi alterado.
- **Fecha com: congelamento da Meta (atualização atrasada), não dado real nem coleta travada.** Prova: a coleta funcionou todos os dias (erros vazio, outros campos mexendo), o valor ficou 4 coletas igual (11 a 14/12) e soltou de uma vez com salto, igual ao precedente de 04 a 06/12 que soltou em 07/12 (+50,2%). Um alcance 28d real não anda +17% num dia depois de 3 dias de zero; é a Meta pondo em dia.
- Limite honesto: sem a leitura da API na hora, "congelamento da Meta" é a conclusão mais forte pelos arquivos, não a prova direta.
- Consequência: o alcance de 11 a 14/12 não serve como leitura de pago; usar 15/12 em diante. O Vigia segue com o alerta em 3 repetições.
