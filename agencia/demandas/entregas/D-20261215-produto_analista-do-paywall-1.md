# D-20261215-produto_analista-do-paywall-1 · Linhas de base em % pras P-004 v2 e P-005 (Alan Turing, 18/12/2026; só %)

**Resultado: 1 das 3 linhas tem leitura parcial (total, sem plataforma); 2 estão "sem dado". Nada inventado.** O privado (`carnucci-dados`, RevenueCat) está fechado nesta rodada. Bloqueio abaixo.

| Linha de base | iOS | Android | Total | Fonte e leitura |
|---|---|---|---|---|
| (1) % de testes com renovação desligada no D0–D1 | sem dado | sem dado | sem dado | RevenueCat, cancelamento por dia do teste |
| (1) idem no D2–D7 | sem dado | sem dado | sem dado | idem |
| (1) pista agregada | — | — | **cerca de 1 em 3 já desligou a renovação** (coorte 06 a 13/12, sem corte por dia, sem plataforma) | CEREBRO (registro de 14/12); leitura do privado que eu não refiz |
| (2) reembolso/cancelamento nos 2 dias após a 1ª cobrança (coorte de 05/12 em diante) | sem dado | sem dado | sem dado | RevenueCat + App Store Connect + Play Console |
| (3) % pago no D+7, por dia de coorte | sem dado | sem dado | 06/12 **29,2%** · 07/12 **11,4%** · 08/12 **50,0%** · 09/12 **33,3%** · 10/12 **20,0%** (agregado 06 a 10/12: **24,1%** com pendentes; **32,2%** pagaram ÷ resolvidos; amostra "30 a 99") | `merito/resumo-pct.json`, leitura 17/12/2026 21h23, fonte `carnucci-dados/produto/MINHAMOTO-TRIALS.md` |

## Como ler a linha (3)
- **Sem veredito por dia:** cada dia tem menos de 30 testes; a faixa de amostra "30 a 99" vale só para as 5 coortes somadas. O 50,0% de 08/12 e o 11,4% de 07/12 são ruído de amostra pequena, não padrão.
- **Coorte ainda aberta:** há pendentes "vão converter"; o 11/12 cobra em 18/12 e a coorte 06 a 13/12 fecha em 20/12. A linha final sai depois.
- **Referência externa (pista, não linha de base nossa):** RevenueCat 2026, teste de 5 a 9 dias, 37,4% (decisoes.md 17/12). A coorte vem abaixo, mas com pendentes abertos.
- **Do 64% de cancelamento no D0/D1 da P-002:** continua "aguarda conferência"; não o uso.
- **Coorte de 3 dias (1.0.9) é outra:** a linha de base de P-004 v2 e P-005 vale para o teste de 7 dias; quando a 1.0.9 entrar, nova coorte, nova linha (decisoes.md 17/12).

## O que o Davi pode usar já (para o 50/50 das P-004 v2 e P-005)
- Só isto: "a conversão de teste para pago está em cerca de um quarto a um terço dos testes de 06 a 10/12, com pendentes abertos; a coorte final sai em 20/12". As duas outras linhas ficam "sem dado" nas páginas.

## Bloqueio e quem libera
O que falta é o **corte por dia do teste (D0–D1, D2–D7) e por plataforma**, que só o RevenueCat dá. A ponte `resumo-pct.json` hoje não traz esses cortes. Caminhos (recomendo o 1º): (a) o Léo cola o print do RevenueCat (Charts → Trials, cancelamento por dia do teste, por loja, coorte 06 a 13/12) ou (b) o Arquivista passa a gravar na ponte os campos `renovacao_desligada_d0_d1`, `renovacao_desligada_d2_d7`, `reembolso_2d` e `pago_d7` por plataforma, só em %. No dia em que um dos dois chegar, preencho a tabela no mesmo dia.
