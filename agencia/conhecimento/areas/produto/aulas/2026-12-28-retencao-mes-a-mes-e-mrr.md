# Aula 28/12/2026 · Retenção mês a mês e MRR em app de assinatura: o 2º mês, churn voluntário × cobrança recusada, anual × mensal e o que mexe na curva

Professor-chefe, treino do Produto. Para: Tony Stark (e quem ler a régua do MinhaMoto).
**Por que agora:** em 25/12 o Léo pôs **meta de MRR** e **retenção por mês** ("quem continua pagando, mês a mês") como métricas principais do MinhaMoto. O painel já existe; faltava a casa saber ler a curva, ter referência de mercado com escopo e saber quais alavancas mexem nela sem tocar no paywall.

## 1. O que é
- **MRR:** receita recorrente por mês. Mensal entra cheio; **anual entra 1/12 por mês** (decisão do Léo, 25/12). MRR "ligado" = só quem está com a renovação ativa.
- **Retenção por coorte mês a mês:** das pessoas que **pagaram pela 1ª vez** no mês X, quantas pagaram o 2º, 3º... mês. É a curva que diz se o MRR cresce (entrada > saída) ou é balde furado.
- **Taxa de renovação por ciclo:** dos que chegaram à cobrança N, quantos pagaram a N. Não é a mesma coisa que retenção acumulada (a confusão explica números que "não batem" entre fontes, ver §3).
- **Churn voluntário:** a pessoa desligou a renovação. **Involuntário:** a cobrança falhou (cartão recusado/sem saldo) e a carência acabou.

## 2. Como o top 1% lê e mexe
1. **Lê por coorte, nunca por mês corrido.** MRR do mês mistura entrada nova com saída antiga; só a coorte mostra se o 2º mês melhorou.
2. **Separa mensal e anual.** Anual não "retém" no mês 2: ele cancela a renovação (desliga) e só sai de fato no mês 13. O sinal precoce do anual é **"renovação desligada"**, que a RevenueCat mostra.
3. **Ataca primeiro o involuntário,** porque é dinheiro de quem queria ficar: carência + nova tentativa + mensagem da loja pedindo pra trocar o cartão.
4. **Ataca o voluntário no 1º ciclo,** onde mora o grosso: o usuário que não criou hábito no mês 1 não paga o mês 2. Hábito = motivo real de abrir o app (km atualizado, revisão chegando).
5. **Mede o impacto em MRR líquido:** (novos MRR) − (MRR perdido) + (reativado). Uma alavanca de retenção que tira 1 ponto do churn vale mais com o tempo do que 1 ponto de conversão no paywall.

## 3. Números de referência (RevenueCat 2026, mediana de mercado, **não meta**)
| Item | Número | Fonte e escopo |
|---|---|---|
| Cancelamentos do **anual** no 1º mês | **35%** de todos os cancelamentos de anual; depois 3–10% ao mês, pico de novo no mês 12 | blog RevenueCat 2026 + heise |
| Anuais que cancelam no ano 1 | ~56% (2025) → ~72% (2026) | blog RevenueCat 2026 |
| Retenção do anual após 1 ano | ~27–28% (paywall rígido 27%, freemium 28%) | blog RevenueCat 2026 |
| Renovação do anual no ano 1 por preço | barato 37% · médio 27% · caro 24% | relatório 2026 (**resumo**, não literal) |
| Renovação mensal por ciclo (mediana por categoria) | 1ª 53–61% · 2ª 65–77% · 3ª 73–82% | relatório 2026 (**resumo**) |
| Retenção mensal no mês 6 | mediana 14–26%; quartil superior 30–50% | relatório 2026 (**resumo**) |
| Retenção mensal no ano 1 | mediana 6–14% | relatório 2026 (**resumo**) |
| Cancelamento por **cobrança recusada** | ~1/3 dos cancelamentos no **Google Play** (32,2%) × ~14–15% na App Store | blog + relatório 2026 |
| Teste de 3 dias: cancelamento no **dia 0** | **55,4%** dos cancelamentos (7 dias: 39,8%; 30 dias: 31,1%) | heise, citando o relatório |
| Reativação | anual cancelado: ~5% volta · mensal cancelado: ~20% volta em 12 meses | heise |
| Teste → pago, ≤ 3–4 dias | 25,5% (todos os planos) | blog RevenueCat 2026 (já no NUCLEO) |
- **Ressalvas:** o heise fala em "renovação mensal 39,2%" e "renovação anual 83,4%", que não batem com o resumo do relatório (provável definição diferente). Não usar esses dois números até alguém ler a seção literal. LATAM só tem renovação semanal (44%): **não existe referência LATAM pra mensal/anual** nas fontes lidas. Produtividade tem a pior retenção anual (23%); utilities sem número achado.
- Fontes: https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026 · https://www.revenuecat.com/state-of-subscription-apps-2026/ · https://heise.de/-11310636

## 4. Erros comuns
- Comemorar MRR do anual: o anual pago à vista conta 1/12 por mês, mas o caixa já entrou; a renovação dele só se prova no mês 13.
- Tratar "renovação ligada" como dinheiro (lição de 20/12: "vai converter" pagou ~50%).
- Comparar coorte de novembro (teste de 7 dias, mensal) com coorte de janeiro (3 dias, anual): três mudanças juntas (lição de 18/12).
- Veredito com < 30 pessoas na coorte (regra do NUCLEO).
- Oferta de retenção agressiva que ensina o usuário a cancelar pra ganhar desconto (decisão do Davi de 15/12: quem cancela na folha não vê oferta).
- Esquecer o Android: lá a cobrança recusada é o dobro da Apple; a mensagem da loja segue desligada (068).

## 5. Como aplicamos aqui (regras práticas)
1. **Leitura padrão da retenção** (uma por semana, no painel "Dinheiro a entrar"): coorte por mês do 1º pagamento, **mensal e anual separados**, iOS e Android separados quando a fonte separar, com amostra (n) e "parcial" se a coorte não completou o ciclo. Sem n ≥ 30: "pista", nunca veredito.
2. **Régua do 2º mês (mensal):** comparar com a faixa de 1ª renovação mensal da RevenueCat (53–61%, resumo) só como contexto. A turma de novembro em 67% (amostra < 30, CEREBRO 27/12) é **pista boa, não prova**.
3. **Anual:** acompanhar **% com renovação desligada** no 1º mês (35% dos cancelamentos de mercado acontecem aí). É o número precoce; o resto só em dez/2027.
4. **Involuntário primeiro:** a proposta de religar a mensagem da loja de cartão recusado (068, D-20261224-produto-1) é a alavanca de retenção com melhor relação custo/risco, principalmente no Android. Segue como sim/não pro Davi; nada se mexe sem ele.
5. **Teste de 3 dias = dia 0 decide:** se 55% dos cancelamentos de teste curto são no dia 0, a ativação no D0 (aula de 11/12: moto configurada com km de hoje) é também alavanca de retenção do mês 2. Os eventos "km atualizado" e "aviso de km aberto" (D-20261224-produto-3) são o leitor de hábito.
6. **Toda proposta de retenção diz:** qual tipo de churn ataca (voluntário/involuntário), qual coorte mede, em quanto tempo dá leitura e o efeito estimado em MRR em % (nunca R$ no público).
7. **Win-back** (oferta pra quem saiu) só como proposta única ao Léo/Davi; referência de que só ~5% dos anuais e ~20% dos mensais voltam sozinhos.

## 6. Conferir o próprio trabalho
- Todo número de retenção leva: plano, loja, coorte (mês), n, data/hora da leitura e se é parcial.
- Número da RevenueCat leva "mediana de mercado" e se veio do texto literal ou do resumo.
