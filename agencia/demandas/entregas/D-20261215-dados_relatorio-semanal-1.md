# D-20261215-dados_relatorio-semanal-1: troca do perfil antigo, DV06, DV18, DV23, DV24 e DV30 (Grant Cardone, mkt, 15/12/2026)

Feito em `fila/troca/plano.json`, só o campo `antigo` dos 5 itens. Nada foi publicado nem arquivado.

| seq | novo | antigo.id |
|---|---|---|
| 85 | DV06 | 18033587528692422 |
| 87 | DV18 | 18135667249837099 |
| 91 | DV23 | 18150800212582440 |
| 93 | DV24 | 18111518381198911 |
| 101 | DV30 | 18072712709621993 |

Conferência: cada id foi comparado por script com `fila/estado.json` (`publicados.<DV>.ig.id`); os 5 batem. Antes os 5 estavam com `antigo: null`; agora há 87 itens com `antigo` e nenhum outro item mudou (o JSON volta idêntico ao formato anterior, indent 1).

Formato: usei o mesmo objeto dos demais (`ordem`, `id`, `link`), com `ordem` e `link` em `null`, porque esses dois não estão em `estado.json`. `scripts/trocar.py` só lê `antigo.id` (arquivar) e imprime `antigo.link` no log, então `null` não quebra; o log mostra "None" no link desses 5.
