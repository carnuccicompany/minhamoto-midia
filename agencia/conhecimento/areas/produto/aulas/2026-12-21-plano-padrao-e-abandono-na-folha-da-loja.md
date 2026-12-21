# Aula · Plano que abre marcado (anual × mensal) e abandono na folha da loja

21/12/2026 · professor-chefe · Para: Tony Stark (Produto).
**Por que mexe em venda:** a 1.0.9 trocou, na mesma versão, o plano que abre (mensal → anual), o tamanho do teste (7 → 3 dias) e o botão principal (cobra na hora). A folha da loja é onde mais gente some. Esta aula ensina a ler isso sem errar a conta.

## 1. O que é
- **Plano padrão:** o que já vem marcado. A maioria não troca.
- **Folha da loja:** a tela da Apple ou do Google que mostra preço e pede a confirmação. Tudo antes dela é promessa; ali a pessoa vê o valor cheio.
- **Abandono na folha:** abriu a compra e não confirmou. É diferente de quem saiu do paywall sem tocar em nada. A RevenueCat separa: saída sem tocar aponta valor, preço ou clareza; cancelamento na folha aponta o fluxo de compra ou atrito de pagamento (https://www.revenuecat.com/docs/dashboard-and-metrics/charts/paywall-abandonment-chart.md). Não achamos taxa de referência publicada pra folha: comparar só com nós mesmos.

## 2. Números de mercado (quase tudo é observação, não teste controlado)
| Dado | Fonte |
|---|---|
| 67% de 100 paywalls iOS do topo abrem no anual; quando abre no anual, **46%** dos compradores ficam nele (no semanal, 90%) | Adapty, 01/11/2026: https://adapty.io/blog/paywall-optimization-tests/ |
| Teste → pago, até 4 dias: mensal **39,6%** · anual **24%**. De 5 a 9 dias: mensal **45,9%** · anual ~33% | RevenueCat, 28/09/2026: https://www.revenuecat.com/blog/growth/free-trial-length |
| 1ª renovação do mensal: **54,2%** (teste até 4 dias) · 62,8% (5 a 9 dias) | mesma página |
| Ainda ativos no dia 380, com teste: anual 19,9% · mensal 14,2% | Adapty, 26/03/2026: https://adapty.io/blog/weekly-monthly-annual-subscription-plan/ |
| Mais de 55% dos testes de 3 dias cancelam no dia 0; nos de 7 dias, 31% [citação de segunda mão] | Airbridge, 30/06/2026: https://www.airbridge.io/en/blog/paywall-conversion-structural-decisions |
| Baixou → pagou em 35 dias: Android 0,9% · iOS 2,6%. Teste → pago quase igual (32,5% × 32,6%): **a perda do Android é antes do teste** | RevenueCat, 25/03/2026: https://www.revenuecat.com/blog/engineering/android-paywall-gap.md |
| O Google Play não manda lembrete de fim de teste; a Apple manda | mesma página |

Nenhuma fonte lida traz número do Brasil, nem efeito medido de mostrar "por mês" no anual.

## 3. O nosso número (PostHog, Android, só %, conta refeita em 21/12)
Pessoas que confirmaram ÷ pessoas que iniciaram a compra (`compra_iniciada` e `compra_resultado`, pessoas distintas):

| Versão e plano | Confirmou | Amostra |
|---|---|---|
| Antes da 1.0.9, mensal, teste de 7 dias (06 a 17/12) | **~31%** | acima de 100 |
| 1.0.9, anual, teste de 3 dias (18/12 até 21/12 de manhã) | **~17%** | 30 a 99 |

- A diferença passa do ruído, mas **não tem uma causa só**: mudaram plano, preço na folha e dias de teste juntos.
- O "~9%" de 20/12 era parcial. Com mais um dia, a mesma conta dá ~17%. Continua ruim; não é o mesmo tamanho de problema.
- iPhone na 1.0.9 e "Assinar" (cobra na hora) têm menos de 30 pessoas: **sem veredito**.
- Na linha de base, metade de quem cancelou na folha do Android fechou em até ~3 segundos. É a reação ao que a folha mostra, não leitura demorada.
- Teste interno não está separado (limite já dito na D-20261219-produto-1).

## 4. A conta que decide: não é a taxa da folha
Preço público: R$ 19,90 no mês e R$ 119,90 no ano. A cada 100 pessoas que abrem a compra, usando nossa folha e a conversão da RevenueCat pra teste curto:

| | Mensal | Anual |
|---|---|---|
| Confirmam a folha | 31 | 17 |
| Pagam a 1ª cobrança | ~12 | ~4 |
| Entrada bruta na 1ª cobrança | ~R$ 244 | ~R$ 489 |
| Quando empata | na 4ª cobrança do mensal | |

- **Mensal traz ~3× mais pagantes** (é a meta semanal da casa). **Anual traz ~2× mais dinheiro na primeira cobrança** (é o caixa).
- Premissas: a folha do mensal foi medida com teste de 7 dias; 1ª renovação de 54,2%; as seguintes a 75% (hipótese minha). É conta de papel com número de mercado, **não previsão**. Comissão da loja atinge os dois.
- Então "o anual está derrubando a folha" é verdade e mesmo assim não basta pra trocar. Quem escolhe entre pagante e caixa são Léo e Davi.

## 5. Como o top 1% faz
1. Muda **uma coisa por vez** e julga por **receita e pagantes por 100 que viram o paywall**, não pela etapa.
2. Mostra o preço cheio antes da folha. A folha nunca deve ser a primeira vez que a pessoa lê o valor que sai do cartão.
3. Trata quem fechou a folha como alguém que quis comprar: abre no próprio app o plano de menor compromisso (Superwall chama de paywall de transação abandonada: https://superwall.com/docs/dashboard/guides/tips-abandoned-transaction-paywall.md).
4. No Android confere a oferta: sem a oferta certa, o SDK cai no plano sem teste e ninguém avisa. No fórum da RevenueCat, um app Android teve só 1 compra em mais de 500 pessoas no México; as causas citadas foram conta sem forma de pagamento e autenticação de compra (https://community.revenuecat.com/sdks-51/google-play-mexico-buyers-dismiss-the-purchase-sheet-in-2-6-s-user-canceled-empty-debugmessage-over-and-over-almost-zero-purchases-7867?postid=26636).
5. Manda o próprio lembrete de fim do teste no Android.

## 6. Erros comuns
- Comparar 3 dias com 7 dias, ou anual com mensal, e dar o crédito a uma mudança só.
- Dar veredito com menos de 30 pessoas ou no segundo dia.
- Misturar bases: `compra_iniciada` e `compra_resultado` têm denominadores diferentes.
- Mostrar "R$ 9,99/mês" maior que os R$ 119,90 cobrados: Apple e Google rejeitam.
- Dar desconto pra quem fechou a folha: ensina a fechar.

## 7. Como aplicamos aqui
1. **Não voltar ao mensal por impulso.** As primeiras cobranças do teste de 3 dias começam em 21/12. Ler a 1ª cobrança do anual antes de recomendar.
2. **Página sim/não pro Davi (uma):** teste 50/50 no Android, abre no anual × abre no mensal, tudo o mais igual (3 dias, mesmo botão). Métrica principal: pagantes por 100 que viram o paywall; ao lado, entrada da 1ª cobrança. Pra ver 31% contra 17% na folha são **~140 pessoas por lado** (80% de poder, 95% de confiança).
3. **Se não der pra sortear,** trocar o padrão numa build e comparar semana com semana é pista, não prova.
4. **Ideia que pode somar os dois:** quem fecha a folha do **anual** vê o mensal marcado, preço normal, sem desconto. Hoje o código não mostra nada nesse momento por decisão do Davi (15/12, `oferta-desistencia.tsx`: a pessoa "pode só estar trocando de plano"). Levar como opção, dizendo que muda essa decisão.
5. **Placar da 1.0.9:** viu → iniciou → confirmou → pagou, por plataforma, plano e `modo_pedido`, sempre com a faixa de amostra.
6. Preço, plano e oferta: só Léo e Davi. Código: só leitura.
