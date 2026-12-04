# Aula de 04/12/2026 · Do teste de 7 dias ao pago: conversão, cobrança recusada e recuperação do involuntário

Para: Tony Stark (produto) e Steve Jobs (produto:analista-do-paywall). Professor-chefe, treino diário do setor.
**Por que agora (Protocolo Recuperação Financeira):** o MinhaMoto volta ao tráfego por volta de 05/12, julgado por custo por teste iniciado, e só fica ou escala se o **teste→pago por coorte de 7 dias** provar (régua de duas camadas, Conselho 03/12). Cada teste que chega ao dia 7 e não vira pago por **cartão recusado** é dinheiro de anúncio jogado fora sem ninguém ter dito "não". É a parte da recorrência (perna 2 do PLANO-1000) que dá pra recuperar sem mexer no paywall.
Código lido só pra conferir (nada mexido): `minhamotooficial`, branch `origin/fix/codigo-amigo`, commit `c83cdf1d` (04/12/2026), versão 1.0.4. Sem número absoluto: tudo em %.

---

## 1. O que é (as 4 saídas de um teste)
Todo teste de 7 dias termina em uma de quatro saídas. A régua tem que separar as quatro, senão "não converteu" esconde a causa:

| Saída | O que aconteceu | Quem resolve |
|---|---|---|
| **Pago** | A loja cobrou no dia 7 e deu certo | – |
| **Cancelou no teste** (voluntário) | A pessoa desligou a renovação antes do dia 7 | Produto: valor no dia 0 e 1, clareza |
| **Cobrança recusada, em recuperação** | A loja tentou cobrar e o cartão falhou; ela segue tentando | Configuração da loja + aviso no app |
| **Perdido por cobrança** (involuntário) | Acabou a janela de tentativas e a assinatura expirou | Mesmo acima; o que não voltou é perda |

Palavras que a aula usa:
- **Nova tentativa de cobrança (billing retry):** depois da falha a loja continua tentando sozinha. **Apple: até 60 dias.** **Google:** tenta de novo por até 48 h antes de suspender e depois segue dentro da janela de recuperação.
- **Carência (grace period):** parte da janela em que a pessoa **continua com acesso** enquanto a loja tenta cobrar. Se a cobrança volta dentro da carência, não há buraco de receita nem de dias pagos.
- **Suspensão de conta (account hold, só Google):** depois da carência, a pessoa **perde o acesso**, mas a assinatura ainda pode voltar se ela arrumar o pagamento.
- **Involuntário:** cancelamento que ninguém escolheu (cartão vencido, sem limite, recusado).

## 2. Como as lojas funcionam (fonte oficial)
### Apple (App Store)
- Falhou a renovação: a Apple tenta recuperar por **60 dias**. Fonte: https://developer.apple.com/app-store/subscriptions/
- **Carência de 3, 16 ou 28 dias**, ligada no App Store Connect (App > Assinaturas > Billing Grace Period > Set Up). Não vem pronta: alguém com papel de Account Holder, Admin ou App Manager configura. Semanal fica limitada a 6 dias; mensal e anual usam o que for escolhido. Leva até 24 h e vale pras próximas renovações.
- **Ponto que mais importa pra nós:** a carência tem duas opções de alcance. **"All Renewals"** inclui "ofertas introdutórias grátis passando para pagas", ou seja, **o fim do teste de 7 dias**. **"Only Paid to Paid Renewals"** deixa de fora quem está no período grátis. Se estiver nessa segunda, quem tem o cartão recusado no dia 7 perde o acesso na hora.
- A Apple recomenda ligar primeiro só no sandbox, testar, e depois em produção. Fonte das três linhas acima: https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions/
- **Aviso do sistema:** desde o iOS 16.4, quando a renovação falha, aparece **sozinha uma folha do sistema** ao abrir o app, pedindo pra atualizar o pagamento. O app pode atrasar ou **suprimir** essa folha. Detectar falha: notificação `DID_FAIL_TO_RENEW` ou estado de renovação. Fonte: https://developer.apple.com/app-store/subscriptions/
- Aviso antes da cobrança do fim do teste: **a página oficial de assinaturas não fala de aviso da Apple antes de o teste acabar** (só de aviso automático em aumento de preço). Não afirmar que "a Apple avisa"; quem quiser afirmar traz a fonte.

### Google Play
- **Carência ligada por padrão** em todo plano base com renovação automática; o tamanho se muda no Play Console por plano base. Mesmo com 0 dia, o Play espera **no mínimo 1 dia** ("carência silenciosa", a assinatura aparece ativa). Durante a carência o app **deve manter o acesso**.
- **Suspensão de conta (account hold) ligada por padrão**, com tamanho **60 dias menos a carência**. Na suspensão o app **deve bloquear o acesso**. Antes de suspender, o Play tenta cobrar por até 48 h. Não recuperou: cancelada e expirada.
- Recuperou na carência: a data de renovação **não muda**. Recuperou na suspensão: a data **passa a ser a da recuperação**.
- **Mensagem no app (In-App Messaging API):** ao abrir o app, aparece uma barra do próprio Play dizendo que o pagamento foi recusado, com link pra arrumar. O Google recomenda na carência e na suspensão.
- Fonte das quatro linhas (página revisada em 20/11/2026): https://developer.android.com/google/play/billing/lifecycle/subscriptions
- Carência + suspensão têm que somar **pelo menos 30 dias** (exemplo da ajuda usa 7 dias de carência). Fonte: https://support.google.com/googleplay/android-developer/answer/12154973

### RevenueCat
- Na carência, o cliente **mantém o acesso**, mas a RevenueCat manda o evento de cancelamento na hora. Manda **um** `BILLING_ISSUE` por sequência de falhas. Na lista de clientes existem os estados **"Billing Issue Trial"** (cobrança recusada no fim do teste) e **"Billing Issue"**. Fonte: https://www.revenuecat.com/docs/subscription-guidance/how-grace-periods-work
- O SDK mostra **automaticamente** as mensagens da loja (folha da Apple e barra do Google) a não ser que o app desligue com `shouldShowInAppMessagesAutomatically: false`. Desligou, o app tem que mostrar por conta própria. Fonte: https://revenuecat.github.io/react-native-purchases-docs/7.1.0/interfaces/PurchasesConfiguration.html (SDK híbrido; o do Capacitor usa a mesma opção)

## 3. Números de referência (mercado, nunca meta nossa)
| Número | O que mede | Fonte |
|---|---|---|
| **37,4%** (quartil de cima acima de **52,8%**) | Mediana teste→pago, testes de 5 a 9 dias, todos os planos | State of Subscription Apps 2026: https://www.revenuecat.com/state-of-subscription-apps |
| **45,9%** mensal · **24,3%** semanal · **~33%** anual (gráfico, arredondado) | Mediana teste→pago, testes de 5 a 9 dias, **por plano** | RevenueCat, 28/09/2026: https://www.revenuecat.com/blog/growth/free-trial-length |
| **64%** | Dos cancelamentos de teste de 7 dias, quantos acontecem no dia 0 ou 1 (no de 3 dias: 84%) | RevenueCat, 19/03/2026: https://www.revenuecat.com/blog/growth/7-day-trial-subscription-app |
| **31%** Play · **14%** App Store | Parte dos cancelamentos que é cobrança recusada (involuntário) | RevenueCat, 19/03/2026: https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026 |
| **32,3%** Play · **15,2%** App Store | O mesmo, em outro corte do mesmo ano | RevenueCat, 02/04/2026: https://www.revenuecat.com/blog/growth/google-play-billing-error-churn-how-to-fix |
| **+57%** | Recuperação de cobrança recusada com carência ligada (dado do Google) | idem 02/04/2026 |
| **+35%** de recuperação e **−8%** de involuntário | Somar suspensão de conta à carência (dado do Google); em coortes iniciais, recuperação de ~10% para ~33% | idem |
| **~10 a 15%** → **~30 a 35%** | Recuperação só com o padrão das lojas → com carência, suspensão e mensagem no app ajustadas | idem |
| **2x** | Recuperação de usuários com a mensagem no app do Play (dado do Google) | idem |
| **28 dias** | Carência recomendada no iOS pelo artigo | idem |

Como ler: o MinhaMoto é **mensal com teste de 7 dias**, então a linha mais próxima é a de 45,9%; a de 37,4% mistura planos. Sempre dizer qual corte usou (lição de 04/12 em LICOES.md). Nenhum desses números tem corte por categoria parecida com a nossa.

## 4. Como o top 1% faz
1. **Liga tudo o que a loja dá de graça antes de gastar com anúncio:** carência no máximo razoável (iOS 16 ou 28 dias em "All Renewals"; Play com carência + suspensão somando a janela cheia), mensagem da loja ligada no app. Custa zero de verba e não mexe no paywall.
2. **Separa voluntário de involuntário na régua.** Teste→pago sozinho mistura "não quis" com "não conseguiu pagar". Quem não separa corta criativo bom porque o cartão do público falhou.
3. **Lê a coorte duas vezes:** no D+7 (pago, cancelou, em recuperação) e de novo no fim da janela de recuperação (quanto da recuperação voltou). Decidir só no D+7 subestima o pago.
4. **Garante o valor no dia 0 e 1,** porque é lá que a maior parte dos cancelamentos de teste acontece (64% no teste de 7 dias). Aviso do dia 5 vem depois.
5. **Clareza da data da cobrança** (no app, não só na loja): reduz reembolso e avaliação de "cobrança surpresa". Testa o lembrete antes da cobrança como experimento 50/50, porque ele pode aumentar o cancelamento no teste; mede em receita depois de reembolso.
6. **Acesso certo em cada estado:** mantém na carência, bloqueia na suspensão, devolve na recuperação, sem o app "achar" pela data local.

## 5. Erros comuns
- Carência da Apple em "Only Paid to Paid": quem tem cartão recusado no **fim do teste**, que é exatamente o nosso caso, fica de fora.
- Desligar as mensagens automáticas do SDK (para controlar a tela) e **nunca chamar a exibição manual**: a pessoa nunca fica sabendo que o cartão falhou.
- Contar "Billing Issue Trial" como cancelado no D+7 e não reler depois.
- Bloquear o acesso na carência, ou liberar na suspensão do Google.
- Usar benchmark sem dizer o corte (todos os planos x mensal) e comparar com a nossa % de outro corte.
- Afirmar que "a loja avisa antes de cobrar" sem fonte.
- Mandar lembrete do fim do teste com "grátis" ou preço em texto público sem OK do Léo.
- Medir teste→pago misturando iOS e Android: o involuntário é mais que o dobro no Play (31% x 14%).

## 6. Como aplicamos aqui
### 6.1 O que o app já faz (lido no código, `c83cdf1d`, 1.0.4)
| Fato | Onde |
|---|---|
| O SDK é configurado com **`shouldShowInAppMessagesAutomatically: false`** (desde `f82a041d`, 16/11) e **não há chamada de exibição manual** em `src`: a folha da Apple (iOS 16.4+) e a barra do Google de pagamento recusado **não aparecem** no MinhaMoto | `src/lib/revenuecat-compras-nativo.ts:221` |
| O servidor entende carência em **produção**: estado `in_grace_period` mantém o Pro até o fim da carência informado pela RevenueCat. Em **sandbox** a carência vira erro (`graca_nao_suportada`): quem for testar carência no sandbox da Apple, como a Apple recomenda, vai bater nisso | `src/lib/revenuecat-assinaturas.server.ts:237-255` e `:427` |
| O webhook aceita `BILLING_ISSUE`, `CANCELLATION` e `EXPIRATION`, mas só pra acordar a releitura do acesso, sem registrar evento de funil | `src/lib/pro-producao-eventos.server.ts:11-27` |
| **Teste iniciado** já aparece no PostHog: `compra_concluida` com `com_teste_gratis` e `teste_gratis_dias` | `src/lib/funil-assinatura.ts:74` |
| Funil PostHog: `paywall_visto`, `plano_selecionado`, `compra_iniciada`, `compra_resultado`, `compra_concluida`, `app_aberto`, `manutencao_registrada` e outros; **não existe** `teste_cancelado` nem `cobranca_recusada` | `src/lib/funil.ts:21-48` |
| Dias 1 a 7: nenhuma mensagem ligada ao teste; Perfil só diz "Continue na loja para alterar ou cancelar a renovação." | `src/components/assinatura-perfil.tsx:21`; jornada completa em `agencia/demandas/entregas/D-20261130-master-7.md` |
| Paywall testado pra não escrever "trial/free" em inglês | `src/components/paywall-minhamoto.test.tsx:235` |

### 6.2 O que ligar (configuração; quem tem acesso é o Léo ou o Davi)
1. **App Store Connect:** conferir se a carência está ligada; se não, **ligar em "All Renewals"** (cobre o fim do teste), 16 ou 28 dias, primeiro no sandbox e depois em produção. Antes do sandbox, o Davi precisa saber do ponto `graca_nao_suportada` do servidor (6.1).
2. **Play Console:** abrir o plano base mensal e anotar carência e suspensão de conta (vêm ligadas por padrão; conferir se ninguém zerou). Recomendação: janela cheia (carência + suspensão = 60 dias).
3. **App (código, decisão do Davi):** ligar as mensagens da loja, de volta no automático ou chamando a exibição manual em um momento escolhido (ex.: na abertura, fora do paywall). Uma variável, sem texto nosso, sem preço, sem "grátis".
4. **RevenueCat:** acompanhar os estados "Billing Issue Trial" e "Billing Issue" na lista de clientes; nada a ligar.

### 6.3 Régua teste→pago por coorte de 7 dias (o que medir)
- **Coorte** = dia em que o teste começou. Fecha no **D+7** (coorte de 05/12 fecha em 12/12). **Releitura** no fim da carência escolhida (D+7+16 ou D+7+28) e, no Android, no fim da suspensão.
- **Por coorte, iOS e Android separados e por criativo (AppsFlyer → RevenueCat):**
  - % que cancelou no dia 0 e 1 · % que cancelou do dia 2 ao 7 (voluntário)
  - % pago no D+7
  - % em cobrança recusada no D+7 ("Billing Issue Trial")
  - % dessa cobrança recusada que voltou até o fim da janela (recuperação)
  - % perdido por cobrança (expirou por erro de cobrança)
  - % de reembolso na 1ª cobrança
- **Fonte de cada número:** teste iniciado = `compra_concluida` com `com_teste_gratis` (PostHog) e início de teste no RevenueCat (conferir que batem); todo o resto **só existe no RevenueCat** hoje (cancelamento, cobrança, expiração, reembolso). Se o Davi quiser os eventos no PostHog também, os candidatos são `teste_cancelado` e `cobranca_recusada` vindos do webhook (proposta, não pedido).
- **Amostra:** quantidade só em faixa (menos de 30, 30 ou mais). Menos de 30 testes na coorte = sem veredito (regra do Turing, D-20261203-produto-1).
- **Decisão de criativo:** pagou ou está em recuperação conta como "não desistiu". Cortar criativo por teste→pago só olhando o voluntário + pago; o involuntário é problema da configuração, não do criativo.

### 6.4 Lembrete antes da cobrança
- Hoje não existe (D-20261130-master-7). Está na página de decisão como **P1 (aviso do dia 5)**, em teste 50/50, depois de P3 (data da cobrança no Perfil) e P2 (primeira vitória), na ordem do Stark (D-20261203-produto-2).
- Regra: texto sem "grátis" e sem preço até o Léo liberar; medir em % de cancelamento do dia 4 ao 7 **e** reembolso, iOS e Android separados.

### 6.5 O que é decisão de quem
| Decisão | Quem |
|---|---|
| Ligar ou mudar carência na App Store Connect e no Play Console | Léo ou Davi (acesso às lojas) |
| Religar as mensagens da loja no app (build) | Davi |
| Lembrete do dia 5, data da cobrança no Perfil, primeira vitória | Davi (sim/não), texto público com OK do Léo |
| Oferta de retenção no cancelamento (Apple 04/11, Play 19/11) | Léo/Davi (mexe em preço) |
| Credencial de leitura do RevenueCat pro robô de dados | Léo (chave nunca em repositório) |

## 7. Checklist do Stark antes de propor algo deste tema
- [ ] `git fetch origin` e `git log --all` no app; citar commit e versão.
- [ ] Separar as 4 saídas do teste; dizer qual a proposta mexe.
- [ ] Benchmark com o corte (plano, duração, fonte com link e data).
- [ ] iOS e Android separados; só %; amostra em faixa.
- [ ] Nada de "grátis", "teste" ou preço em texto público sem OK do Léo.
