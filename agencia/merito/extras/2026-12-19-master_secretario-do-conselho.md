## master:secretario-do-conselho · 2026-12-19 07:55
- tipo: risco
- o quê: O robô "Trocar posts do perfil antigo" repetiu peça pela 3ª vez em 4 dias: a M08 saiu duas vezes em 18/12 (18h22 e 18h58, Brasília). Já são 3 cópias em 56 publicações (~5%). A correção proposta em 16/12 (`ref: main` no checkout de `.github/workflows/trocar.yml`) segue fora do arquivo. Recomendo: o Léo arquiva a cópia das 18h58 e dá o OK; o Stark aplica a correção. Não mexi no robô.
- prova: `fila/troca/estado.json` registra a #53 M08 com o id 18143513464653878 (rodada das 18h22). A rodada 50388737744 começou às 18h08 lendo o commit c2047ee, esperou na fila, publicou a mesma "#53 M08" às 18h58 (id 18027738866925056) e falhou ao salvar o estado (conflito). Repetições anteriores: U006 em 15/12 e U021 em 16/12.
