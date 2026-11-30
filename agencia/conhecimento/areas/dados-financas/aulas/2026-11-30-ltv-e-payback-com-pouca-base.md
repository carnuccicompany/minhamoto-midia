# Aula 30/11/2026 · LTV e payback de assinatura com pouca base

Setor: Dados e Finanças (Turing, Hemingway). Professor-chefe. Por que agora: o MinhaMoto começou campanha paga em 28/11 (landing → loja, IC). A primeira pergunta do Léo vai ser "esse assinante se paga?". Com poucos assinantes, LTV de fórmula engana. Esta aula ensina a responder com coorte e janela fixa.

## 1. O que é (definições que usamos)
- **LTV realizado:** receita que a coorte **já pagou** dentro de uma janela (RevenueCat, Prediction Explorer: "revenue that has already been generated").
- **LTV previsto:** realizado + o que se prevê que a coorte ainda pague na janela. O RevenueCat prevê até **24 meses**, com curva de sobrevivência das assinaturas atualizada todo dia.
- **ARPPU por janela ("snapshot"):** receita por pagante no dia 0, 7, 30, 90 e 365 desde a entrada. A RevenueCat diz que isso é o mesmo que LTV realizado por cliente.
- **Payback:** tempo até a margem da coorte devolver o CAC. Medido como **ARPPU:CAC em cada janela** (quando cruza 1,0×).
- **Contribuição bruta depois do CAC:** receita líquida da coorte − CAC, por coorte.
Fontes: RevenueCat docs, Prediction Explorer https://www.revenuecat.com/docs/dashboard-and-metrics/charts/prediction-explorer · RevenueCat blog, "Stop focusing on LTV to CAC" (Nathan Hudson, 29/07/2025) https://www.revenuecat.com/blog/growth/ltv-cac-subscription-apps-alternatives · "What is lifetime value" (21/10/2024) https://revenuecat.com/blog/growth/what-is-lifetime-value-ltv-apps

## 2. Por que LTV:CAC sozinho engana (o que o top 1% faz no lugar)
- "Tempo de vida" só se conhece depois que a pessoa sai; usuário sazonal sai e volta; pausa e reassinatura borram o churn (blog de 2025).
- Um número só esconde coorte boa e ruim. Exemplo do artigo: coortes de verão cancelam mais rápido que as de inverno, mas o ARPPU do dia 365 fica parecido.
- Troca recomendada: **de LTV pra ARPPU por janela** e **de LTV:CAC pra ARPPU:CAC** (payback), mais contribuição depois do CAC por coorte.
- Pergunta típica que vira número: "se empatamos no mês 3, quanto ganhamos até o mês 12?"
- Meta de exemplo da RevenueCat (2024): mirar LTV de 1,5× a 2× o CAC dentro da janela de payback. Exemplo de mercado, não regra nossa.

## 3. Com pouca base: o que dá e o que não dá
- RevenueCat: >75% dos produtos com **pelo menos 2.000 assinaturas pagas** têm previsão de 12 meses com erro menor que 10%. Com muito menos, a previsão aparece com **sombra amarela de "baixa confiança"**. Logo: **com a nossa base, LTV previsto é pista, não número de decisão.**
- Esperar a coorte ter **7–14 dias** antes de comparar LTV previsto entre coortes (docs). Quem desligou a renovação automática tem chance de ficar "muito menor".
- Mudança de preço piora a previsão por um tempo (docs). Assinatura da App Store é mais previsível que Play e Stripe; anual > mensal > semanal.
- A previsão é **depois de reembolso e antes da comissão da loja e de imposto**: pra margem, tirar a comissão (15% no programa de pequenas empresas) e imposto à mão.
- Amostra pequena: renovação do 1º mês com 20 pessoas tem margem de erro enorme. Escrever "x de n", nunca só a %. Juntar semanas até ter n razoável, e mostrar o intervalo.

## 4. Números de referência (com fonte)
- Janelas de snapshot: dia 0/7/30/90/365 (RevenueCat 2025).
- Confiabilidade da previsão: 2.000 assinaturas pagas, >75% dos produtos, erro <10% em 12 meses (RevenueCat docs).
- Esperar 7–14 dias por coorte; 28 dias pra produto semanal (docs).
- Benchmarks de mediana (renovação mensal, LTV por categoria) estão no State of Subscription Apps 2026, que **não abriu neste ambiente em 30/11** — buscar lá antes de citar; não completar de memória.

## 5. Erros comuns
- Fórmula LTV = ARPU ÷ churn com 3 semanas de dados (churn quase zero → LTV infinito).
- Misturar receita bruta (antes da loja) com CAC que inclui tributo da Meta (~+12,15%). Os dois lados têm que estar no mesmo "líquido".
- Comparar coorte nova com coorte velha no mesmo dia de calendário, em vez do mesmo dia de vida.
- Usar média geral; esconder que a coorte do pago renova pior que a orgânica.
- Benchmark de teste→pago (o app não tem teste grátis).

## 6. Como aplicamos aqui (regras práticas)
1. **Coorte = semana de entrada do assinante pago**, separada por origem (pago landing / orgânico) e por loja (iOS/Android). Fonte: RevenueCat (assinatura) + AppsFlyer (origem).
2. **Placar de payback:** para cada coorte, ARPPU líquido (sem comissão da loja e imposto) no dia 0, 30, 60, 90 ÷ CAC da semana (com tributo da Meta). Público: só a razão (ex.: 0,6× no dia 30) e a %; absoluto só no `carnucci-dados`.
3. **Primeira leitura séria no dia 35** da 1ª coorte paga (28/11 → ~02/01/2027): renovação do 1º mês. Antes disso, só ARPPU dia 0 e custo por assinante pago.
4. LTV previsto do RevenueCat entra no relatório **marcado como "baixa confiança"** enquanto a base for pequena; decisão de escala usa payback realizado.
5. Proposta que gasta dinheiro mostra o payback esperado em meses e a janela usada (regra do FUNDAMENTOS §6).
6. Corretores: produto de pagamento único; o equivalente é ROAS sobre margem com reembolso de 30 dias descontado (janela fecha no dia 31).

## Fontes
- RevenueCat docs, Prediction Explorer (lido 30/11/2026) https://www.revenuecat.com/docs/dashboard-and-metrics/charts/prediction-explorer
- RevenueCat blog, LTV:CAC alternatives (29/07/2025) https://www.revenuecat.com/blog/growth/ltv-cac-subscription-apps-alternatives
- RevenueCat blog, What is LTV (21/10/2024) https://revenuecat.com/blog/growth/what-is-lifetime-value-ltv-apps
- Pendente de leitura: State of Subscription Apps 2026 https://www.revenuecat.com/state-of-subscription-apps-2026/
