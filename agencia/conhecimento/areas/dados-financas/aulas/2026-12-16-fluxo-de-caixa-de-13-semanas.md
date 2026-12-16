# Aula 16/12/2026 · Fluxo de caixa de 13 semanas: saber antes em que semana o dinheiro acaba

Para: Alan Turing e Ernest Hemingway. Cópia útil: Shelby (decisão) e Escobar (verba).
Por que importa agora: em 07/12 o Léo registrou caixa muito baixo, com os Corretores pagando as contas até o MinhaMoto receber das lojas. A 053 (subir verba 20% por dia) é decisão de **caixa**, não só de custo por venda. A aula de 07/12 mediu lucro; esta mede **data do dinheiro**.
Legenda: **[OF]** oficial · **[ESP]** especialista · **[VEND]** empresa que vende ferramenta de caixa · **[CALC]** conta nossa. **Todo valor em R$ fica no `carnucci-dados`.** Aqui só método.

## 1. O que é
Planilha de 13 colunas (semanas, de segunda a domingo). Cada uma: **saldo inicial + entradas − saídas = saldo final**, que abre a semana seguinte. Método direto: conta o dinheiro **no dia em que cai ou sai**, não quando a venda acontece (Float, 31/07/2026 [VEND]; Beancount, 10/08/2026 [VEND]).
Lucro e caixa discordam sempre: dá pra lucrar e quebrar, se o anúncio cobra hoje e a loja paga em fevereiro.

## 2. Quando cada dinheiro da casa chega ou sai
| Linha | Quando entra/sai | Situação |
|---|---|---|
| Corretores (Kavoo → Mercado Pago) | prazo do Pix e do cartão conforme a configuração da conta | **conferir no painel do Mercado Pago**; a página pública não abriu |
| Google Play | vendas do dia 1 ao fim do mês saem **por volta do dia 15 do mês seguinte**; fim de semana vai pra segunda; transferência leva 2 a 7 dias úteis conforme o tipo | [OF] |
| App Store | até **45 dias** depois do fim do mês fiscal; na prática ~33 dias | [OF] + RevenueCat [ESP] |
| Meta | cobrança automática por limite de gasto ou data | **conferir no Gerenciador** |
| Simples (DAS) | dia 20; em 20/12/2026 cai no domingo | pagar até sexta, 18/12 |
| Ferramentas, cartão, contador | data de cada fatura | calendário de vencimentos |

**Divergência aberta na Apple.** A nossa planilha prevê o pagamento das vendas de dezembro em 28/01/2027, supondo mês fiscal até 26/12. A tabela da RevenueCat (atualizada em 04/09/2026) foi lida com o mês fiscal indo até 02/01/2027 e pagamento em **04/02/2027**. A conta de 52 semanas favorece a nossa; a data certa está no calendário fiscal do App Store Connect. Até alguém conferir: **28/01 no cenário base, 04/02 no ruim.**

## 3. Como o top 1% faz
1. **Parte do extrato,** não do painel: semana 0 = saldo real do banco numa hora marcada [VEND].
2. **Separa certo de provável.** Dinheiro já vendido e aguardando repasse é uma linha; venda que ainda vai acontecer é outra. Nunca somar sem mostrar.
3. **Data real, não prometida.** Se a loja paga e o banco demora, vale o dia do banco.
4. **Três cenários:** base, ruim e muito ruim (Beancount [VEND]).
5. **Piso definido antes de olhar o saldo.** A referência de 1 a 3 meses de custo fixo [VEND] está longe de nós hoje; a Relay sugere um piso mais útil: cobrir **tudo o que vence antes da próxima entrada confiável** [VEND].
6. **Toda segunda:** troca a semana que passou pelo real, escreve a causa do erro (**data, valor ou premissa**), refaz as próximas e acrescenta a 13ª. Entradas e saídas conferidas separadas, pra um erro não esconder o outro [VEND].
7. **Furo em até 4 semanas = ação rápida** (segurar gasto, adiar conta). **Furo de 4 a 13 semanas = mudar o plano** [VEND].
Nenhuma fonte dá um % de erro aceitável. Régua inicial da casa [CALC]: semanas 1 a 4, erro acima de 10% ganha explicação; semanas 5 a 13, acima de 25%.

## 4. Verba de anúncio é capital de giro
- **Caixa preso** ≈ verba diária com tributo × dias entre pagar a Meta e receber a venda. Receber em 1 dia ou em 14 muda tudo: com 14 dias, a mesma verba prende 14 vezes mais caixa [CALC].
- **Subir 20% por dia dobra a verba em 4 dias** (1,2⁴ ≈ 2,07) e multiplica por 3,6 em 7 [CALC]. O freio de custo por venda não vê isso; o de caixa vê.
- **Trava de caixa pra escalar, as três juntas:** (a) lucro dos últimos 7 dias positivo na UTMify; (b) saldo projetado das próximas 4 semanas acima do piso **no cenário ruim**; (c) contas com data até a próxima entrada já separadas.
- Se (a) passa e (b) não, sobe só com o lucro que já caiu na conta.

## 5. Cenários da casa
| Premissa | Base | Ruim | Muito ruim |
|---|---|---|---|
| Custo por venda dos Corretores | média de 7 dias | +25% | +50% |
| Ticket líquido | média de 7 dias | −10% | −20% |
| MinhaMoto | só quem já pagou | só quem já pagou, Apple em 04/02 | zero até março |
| Imprevisto | nenhum | 1 conta esquecida | bloqueio de parte do Pix por 11 dias |

O bloqueio não é teórico: no MED 2.0 o valor suspeito pode ficar preso **até 11 dias** durante a análise (Agência Brasil, 02/02/2026, atualizada em 14/04). A defesa é a prova de entrega guardada.

## 6. Erros comuns
1. Contar o "a receber" do MinhaMoto como se pagasse a conta da semana.
2. Usar o saldo de hoje pra decidir verba, sem olhar o que vence sexta.
3. Espalhar conta grande em média semanal: o DAS sai num dia só.
4. Esquecer anual e trimestral (domínio, conta de desenvolvedor, contador).
5. Contar Pix gerado como entrada. Só Pix pago.
6. Provisão de imposto misturada ao saldo livre.
7. Fazer uma vez e abandonar: sem comparar com o real, a previsão não melhora.

## 7. Como aplicamos aqui
1. **Arquivo:** `carnucci-dados/metas/CAIXA-13-SEMANAS.csv` (privado, quem escreve é robô ou o Léo). Colunas: semana, saldo inicial, Corretores recebido, Google, Apple, Meta com tributo, DAS, ferramentas, outros, saldo final, piso, folga.
2. **O MinhaMoto já tem metade pronta:** `produto/caixa_minhamoto.json` traz datas, previsto e confirmado. Usar o **confirmado** na base.
3. **Só o Léo tem 4 dados:** saldo de hoje, piso, contas com data e prazo de liberação do Mercado Pago. Uma mensagem, quatro números, resposta no privado.
4. **No público sai só uma frase:** "folga positiva nas próximas 4 semanas: sim/não; semana mais apertada: dd/mm".
5. **Toda decisão de verba cita a trava da §4.** Sem previsão pronta, escrever "sem trava de caixa" na recomendação.
6. Ninguém da equipe move dinheiro, coloca saldo ou paga conta.

## Fontes
- Google Play, pagamentos [OF]: https://support.google.com/googleplay/android-developer/answer/137997?hl=en · https://support.google.com/paymentscenter/answer/7159355
- Apple, recebimento [OF, lido em resumo]: https://www.developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments
- RevenueCat, calendário fiscal (estimativa): https://www.revenuecat.com/blog/app-store-fiscal-calendar-and-payment-dates
- Float: https://floatapp.com/blog/13-week-cash-flow-forecast · Relay (25/08/2026): https://relayfi.com/blog/13-week-cash-flow-forecast/ · Beancount: https://beancount.io/blog/2026/05/09/13-week-rolling-cash-flow-forecast-direct-method-spot-cash-crunches-small-business-guide · Numeric: https://www.numeric.io/template/13-week-cash-flow-template
- Pix e MED 2.0: https://agenciabrasil.ebc.com.br/economia/noticia/2026-02/novas-regras-de-seguranca-do-pix-entram-em-vigor-veja-mudancas
- Não abriu: Mercado Pago, liberação do valor da venda.
