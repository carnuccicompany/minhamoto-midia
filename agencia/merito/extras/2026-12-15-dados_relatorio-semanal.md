## dados:relatorio-semanal · 2026-12-15 16:55
- tipo: risco
- o quê: 5 carrosséis do plano da troca (DV06, DV18, DV23, DV24, DV30) estão como inéditos, mas já foram postados; sem o campo `antigo`, a versão velha não é arquivada e o perfil fica com repetidos.
- prova: `fila/troca/plano.json` (seq 85, 87, 91, 93, 101, sem `antigo`) x `fila/estado.json` (publicados de 08 a 11/12) x `dados/insights-2026-12-14.json` (os 5 ids no ar). Demanda D-20261215-dados_relatorio-semanal-1, com os ids prontos.

## dados:relatorio-semanal · 2026-12-15 16:55
- tipo: melhoria
- o quê: subir o limite de mídias do coletor de 60 para 120 enquanto a troca rodar a 15 por dia; com 60, cada post só fica 4 dias na janela e some antes de amadurecer.
- prova: `scripts/insights.py` linha 47 (`limit='60'`); 60 ÷ 15 = 4 dias. O teste de estética pede leitura com 3 dias ou mais, e um único dia de coleta perdido (como 02/12) já fura.
