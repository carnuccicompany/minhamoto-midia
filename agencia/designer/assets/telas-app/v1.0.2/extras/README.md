# Telas extras (refação dos carrosséis, 10–11/12/2026)
Todas as telas extras dos carrosséis saem do MESMO gerador das oficiais (moto "Minha Titan", data fixa 26/11/2026). Elas não estão no repo (são ~380 PNGs, ~120 MB): para recriar, use `gerador/` (com a ilha de abas) e `gerador-sem-abas/` (rodar com `SEM_ABAS=1`), seguindo o README da pasta `_gerador` oficial. `folhas.json` tem todas as entradas (bk-, x7-, x8-, x9-, d1-, b-, j-, e-, r4-, t3-, k-…).
- `refacao-scripts/`: scripts que montam cada carrossel (DV/E/J/S/G/M) e as ferramentas de recorte (fimlimpo, histcrop, fundo_folha, folha_app, x7prep).
- `qa/checar2.py`: checagem por imagem (repetição dentro do carrossel e em vizinhos, preto vazio, indicador duplo, borrão no topo).
Regras de design aplicadas: `agencia/DESIGN-MINHAMOTO.md`.
