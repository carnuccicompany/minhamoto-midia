# D-20261204-produto_analista-do-paywall-1: linhas de base da P-002 (Turing, 08/12/2026)

Resultado: **as 3 linhas de base estão "falta".** Nenhum número inventado.

| Linha de base | iOS | Android | Fonte necessária | Motivo de faltar |
|---|---|---|---|---|
| 1. Reembolso ou disputa na 1ª cobrança (%) | falta | falta | RevenueCat (eventos de reembolso por 1ª cobrança) + App Store Connect / Play Console | RevenueCat e lojas só existem no `carnucci-dados`; esta rodada não tem acesso (GitHub recusou, 08/12) |
| 2. Cancelamento por dia do teste: dia 0, 1, 2 a 4, 5 a 7 (%) | falta | falta | RevenueCat (cancelamento por dia do teste) | idem; sem veredito até haver 30 testes por plataforma |
| 3. % de testes com 1 manutenção registrada até o dia 2 | falta | falta | PostHog, evento `manutencao_registrada` cruzado com o início do teste (RevenueCat) | idem; PostHog sem acesso desde 04/12 |

**O que existe no repo público:** 6 avaliações de loja em `dados/avaliacoes/ultimas.json` (1 Play, 5 App Store). Nenhuma fala de cobrança, reembolso ou cancelamento; não serve de linha de base e 6 é amostra abaixo de 30 (sem veredito).

**Referência externa (não é linha de base nossa):** o 64% de cancelamento no dia 0 ou 1 do teste de 7 dias, citado na P-002, segue **não reaberto na fonte** (RevenueCat bloqueada pelo proxy em 23/11 e de novo em 04 e 05/12). Mantenha a marca "aguarda conferência" na página.

**Quem destrava:** a ponte em % (`dados/resumo-pct.json`) no repo público, gerada de dentro do `carnucci-dados`, ou a tarefa com o repo privado aberto (ver pergunta da D-20261207-master-2). Quando abrir, preencho as 3 linhas no mesmo dia.
