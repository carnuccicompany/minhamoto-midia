# Aula de 23/12/2026 · Anúncio que para sozinho e conta que roda sem dono na tela: saldo, limites, pagamento e regras automáticas

Professor-chefe, para o Pablo Escobar (Tráfego) e os subagentes `trafego:controle-de-verba` e `trafego:gestor-de-campanhas`. Leitura obrigatória antes de qualquer proposta de escala, freio ou "teto por dia" durante a viagem do Léo.

**Por que esta aula agora (Protocolo):** em 21/12 o gasto dos Corretores caiu ~83% contra 20/12 e o do MinhaMoto ~97%, com 0 compra nos Corretores, e **nenhum arquivo diz por quê** (CEREBRO, 22/12). O Léo viaja a partir de 23/12 e ninguém lê a UTMify desde 20/12. Anúncio parado é lucro zero no dia: não existe alavanca de verba, criativo ou página que compense um dia inteiro com a conta parada. Esta aula ensina a (1) achar a causa em minutos, (2) impedir que se repita sem ninguém na tela e (3) usar as regras automáticas da Meta como freio, não como piloto.

> Grau das fontes: a Central de Ajuda da Meta e a página oficial de regras da Marketing API **não abriram aqui** (proxy/permissão). Tudo de "como a Meta faz" abaixo vem de especialistas e ferramentas que citam a Meta (Jon Loomer, Social Media Examiner, Cropink, Madgicx, LeadEnforce, AGrowth, PhotonPay) e está marcado **[pista]** quando não há confirmação oficial. Nada aqui vira regra de campanha sem conferir no painel da conta da Ana Paula.

---

## 1. O que é: as 7 travas que param a entrega sem ninguém apertar "pausar"

Quando o gasto despenca de um dia pro outro, a causa quase nunca é o leilão. O leilão muda devagar (CPM sobe 10–30% em semana ruim); **queda de 80–100% num dia é trava**. As travas, da mais comum pra mais rara em conta pequena:

| # | Trava | Como aparece | Quem controla | Fonte |
|---|---|---|---|---|
| 1 | **Saldo pré-pago acabou** (conta paga por Pix/boleto "adicionar fundos") | Campanhas "Ativas", gasto para quando o saldo zera; aviso de "saldo disponível" no Faturamento | Quem recarrega | PhotonPay (04/12/2026): conta com "available funds" precisa de "top-up"; "Resolving the payment doesn't always restart ads immediately" [pista] |
| 2 | **Pagamento recusado** (cartão no limite, vencido, bloqueio internacional, alerta de fraude do banco) | "Ads stop instantly"; a Meta tenta de novo por 24–72 h; depois método em espera e conta com saldo devedor | Titular do cartão | AGrowth: causas e "usually 24 to 72 hours" [pista] |
| 3 | **Limite de gasto da conta** (teto total que o próprio anunciante pôs) atingido | Para a conta inteira; campanhas seguem "Ativas" com gasto zero | Admin da conta | LeadEnforce: "Once the account reaches that threshold, Meta pauses delivery account-wide"; volta ~15 min após mudar [pista] |
| 4 | **Limite diário da Meta** (teto que a Meta impõe a conta nova, página nova ou conta com problema de qualidade) | Gasto trava sempre no mesmo valor por dia | A Meta (sobe sozinho com histórico bom) | Jon Loomer (pubcast): "a maximum amount that your ad account can spend every day and it's controlled by Meta" [pista forte] |
| 5 | **Anúncio reprovado / conta restrita** | Status "Rejeitado" ou aviso em Qualidade da Conta | Meta + recurso | Padrões de Publicidade (FONTES) |
| 6 | **Pausa manual ou regra automática** que desligou | Histórico de atividade mostra quem/qual regra | Quem tem acesso | Social Media Examiner, Cropink [pista] |
| 7 | **Fim de agenda / data final / orçamento vitalício acabou** | Conjunto "Concluído" | Quem montou | Comportamento do produto |

Duas pegadinhas de quem paga com cartão:
- **Limite de pagamento (threshold):** a Meta cobra cada vez que o gasto acumulado bate o limite ou na data mensal, o que vier primeiro (AGrowth cita a definição da Meta: "an amount that you can spend on ads before we charge you"). Limite baixo = várias cobranças por dia = várias chances de recusa do banco [pista].
- **Tributo na cobrança:** no Brasil a cobrança vem com PIS/Cofins + ISS (e, em 2027, a regra nova que a Meta ainda não publicou; ver NOVIDADES 18/12). Saldo ou limite do cartão calculado só pelo orçamento do Gerenciador **fica curto** — use o multiplicador da fatura (NUCLEO de dados: até conferir, 1,138).

**Sinal da casa (privado, só pista):** o vigia de cobranças (`carnucci-dados/desempenho/ALERTAS.md`, linha de 16/12) registrou recarga de anúncio da Meta por Pix em 15/12. Se a conta da Ana Paula é **pré-paga por Pix**, a trava nº 1 explica sozinha o 21/12: o saldo de uma recarga acaba num dia e ninguém recarrega. **Não está provado.** Quem prova é o Léo/Ana Paula olhando Faturamento → Atividade de pagamento.

## 2. Como o top 1% faz

### 2.1 Diagnóstico de entrega parada em 10 minutos (ordem fixa)
Quem é bom não abre o leilão primeiro. Abre o **dinheiro**, depois o **status**, depois o **histórico**:
1. **Faturamento e pagamentos** (Configurações de pagamento): saldo disponível (pré-pago), saldo devedor, aviso de pagamento recusado, limite de gasto da conta e quanto já foi usado.
2. **Qualidade da conta:** restrição, anúncio reprovado, limite diário imposto.
3. **Status no nível do anúncio, conjunto e campanha** (os três, um por um: "Ativa" na campanha não prova nada se o conjunto ou o anúncio parou).
4. **Histórico de atividades** da conta: quem pausou, mudou orçamento ou se uma regra automática agiu (as regras aparecem com nome).
5. Só então: leilão (CPM, frequência, aprendizado).
Uma linha no NOTAS privado, no mesmo dia: **"entrega parada em DD/MM: causa = X, provada por Y (print/linha), voltou às HH:MM"**. Sem causa provada, escreve "causa não achada; conferido 1–4".

### 2.2 Conta que não depende de um dono acordado
- **Pré-pago:** saldo mínimo = **3 dias de verba × multiplicador do tributo**, recarga num dia fixo da semana e **alerta de "saldo cobre menos de 2 dias"**. Recarga é dinheiro: só o Léo/Ana Paula fazem (nunca o Claude).
- **Cartão:** método reserva de **outro banco** cadastrado; limite de pagamento alto o bastante pra **1 cobrança por dia ou menos**; limite do cartão ≥ 1 semana de verba com tributo. AGrowth sugere folga de ~20% acima do gasto médio [pista].
- **Limite de gasto da conta** como **teto de segurança da viagem**: um valor que, se a escala ou um erro disparar, para a conta antes de virar prejuízo. Ele não pausa campanha por campanha: para tudo. Escolher o valor = decisão do Léo (dinheiro).
- **Dois admins de faturamento** ativos (LeadEnforce, checklist de auditoria: "payment methods are current") e alguém que recebe o e-mail de falha de pagamento **no celular**.

### 2.3 Regras automáticas: freio sim, piloto não
O que existe (Jon Loomer, SME, Cropink, Madgicx; [pista], conferir no painel):
- **Níveis:** campanha, conjunto ou anúncio; uma regra age num nível só.
- **Ações:** ligar/desligar, **só notificar**, ajustar orçamento (% ou valor) com **teto máximo**, ajustar lance (conjunto).
- **Condições:** todas precisam ser verdadeiras ao mesmo tempo; **uma condição de cada tipo por regra** (dois limites da mesma métrica = duas regras) (Cropink).
- **Janela de dados ≠ frequência de execução:** "custo por compra < X nos últimos 3 dias, verificar 1x por dia". "Continuamente" checa a cada ~30–60 min; diário roda perto da meia-noite no fuso da conta (Cropink).
- **Limites:** até 250 regras por conta; não age em anúncio de tema social/político (Cropink, Madgicx citando a Meta).
- **Toda mudança de orçamento é edição** e pode mexer no aprendizado; aumento grande demora mais pra assentar (Madgicx, SME).

Como o top 1% usa:
1. **Começa só notificando.** Uma semana de regra "notificar" antes de deixar a regra agir (Madgicx).
2. **Regra de corte com mínimo de dado.** Ex. de mercado: desligar se gasto > 2× o CPA alvo e < 1 compra em 3 dias (SME); parar se custo por resultado > teto com mínimo de 3 conversões em 3–7 dias (Cropink). "Um dia raramente basta" (Cropink).
3. **Escala com degrau pequeno, 1x por dia e teto.** SME: +10% a cada 24 h se ROAS de 7 dias > alvo, com teto de 2× o orçamento atual; Cropink: +15–20% com ≥ 5 compras em 7 dias.
4. **Nunca duas regras que brigam** no mesmo conjunto (uma sobe, outra corta) (Madgicx); limiar revisto quando a margem muda ("stale thresholds").
5. **Regra de horário sempre em par** (desliga 0h → outra religa 6h) (Cropink).

## 3. Números de referência (com fonte)
| Número | O que é | Fonte (grau) |
|---|---|---|
| 24–72 h | Janela em que a Meta tenta cobrar de novo antes de pôr o método em espera | AGrowth [pista] |
| ~15 min | Tempo pra entrega voltar depois de subir o limite de gasto da conta | LeadEnforce, atribuído à Meta [pista] |
| ~30–60 min | Intervalo do "continuamente" nas regras | Cropink [pista] |
| 250 | Regras por conta (ativas + inativas) | Cropink e Madgicx citando a Meta [pista forte] |
| +10%/24 h, teto 2× | Escala por regra (exemplo) | Social Media Examiner (2019; interface mudou) [pista] |
| gasto > 2× CPA e < 1 compra em 3 dias | Corte por regra (exemplo) | Social Media Examiner [pista] |
| ~10 contas | Contas que compartilham o mesmo cartão (limite aproximado) | PhotonPay [pista] |

## 4. Erros comuns (e o que custam)
1. **Ler queda de 80% como "leilão ruim"** e mexer em criativo/orçamento → reset de aprendizado em conta que só estava sem saldo.
2. **Achar que "Ativa" = entregando.** Limite de conta e saldo zerado deixam tudo "Ativo" com gasto zero.
3. **Saldo/limite calculado sem o tributo** → acaba antes do previsto.
4. **Pagar a conta e esperar volta imediata.** A volta pode demorar; conferir os 3 níveis e o limite de gasto (PhotonPay).
5. **Pagar duas vezes** quando o banco debitou e a Meta mostra falha: primeiro conferir o registro na Meta e o status no banco (PhotonPay).
6. **Regra automática de escala sem teto** ou com janela de 1 dia → sobe verba no ruído (com < 5 vendas o CPA mente: aula 09/12).
7. **Regra que age sem notificar** → ninguém sabe por que o conjunto parou (vira o 21/12 de novo).
8. **Deixar o cartão de uma pessoa só** como único método, com o dono viajando.

## 5. Como aplicamos aqui (regras práticas da Carnucci)
1. **Queda de gasto ≥ 50% contra a média de 7 dias (por produto) = "entrega parada", não "leilão".** Antes de qualquer proposta: os 4 passos do §2.1 viram 4 perguntas sim/não pro Léo/Ana Paula (o Escobar não vê o painel): (a) saldo pré-pago zerou ou pagamento recusou? (b) limite de gasto da conta atingido? (c) algum anúncio reprovado/restrição? (d) alguém pausou? Causa provada vai pro NOTAS privado no dia.
2. **Pré-pago (se confirmado):** o pacote de verba da semana diz **quanto de saldo a semana pede com tributo** e **em que dia o saldo acaba** no ritmo atual; o aviso "saldo cobre < 2 dias" entra na notificação da manhã. A recarga é do Léo/Ana Paula. Proposta de escala (053) sem conta de saldo **não sai**.
3. **Viagem do Léo:** propor (não fazer) um **limite de gasto da conta** como teto da viagem e um **2º admin de faturamento** com o método reserva; quem decide e configura é o Léo/Davi.
4. **Regras automáticas na conta da Ana Paula: só "notificar" até o OK do Léo.** Três regras modelo pra ele aprovar (pacote do Escobar; valores no privado):
   - **R1 · Corte:** conjunto dos Corretores, gasto em 3 dias ≥ (0 + 2) × CPA de equilíbrio e 0 compra → notificar (depois de aprovado: desligar). Bate com a régua (vendas + 2) da aula 09/12.
   - **R2 · Entrega parada:** gasto de hoje até 14h < 25% do orçamento diário do conjunto → notificar (pega saldo, cartão e limite cedo, no mesmo dia).
   - **R3 · Escala:** só depois da UTMify de volta: ≥ 5 compras em 7 dias e custo ≤ 75% do equilíbrio → +20% 1x por dia, teto = 2 degraus aprovados da 053. Nunca junto com uma regra de corte de orçamento no mesmo conjunto.
   A compra que a regra vê é a **da Meta** (que já contou ~40% a mais e, em 19/12, a menos que a UTMify): regra da Meta serve pra **freio e aviso**; decisão de escala segue pela UTMify (correção do Léo de 02/12).
5. **Toda mudança de verba ou regra entra no dia** em NOTAS (quem, o quê, por quê): a lição de 15–17/12 (religou sem registro) e a de 21/12 (parou sem registro) são a mesma falha.
6. **Nada disso é feito pelo Claude:** pagar, recarregar, mudar limite, criar regra ou mexer em campanha é do Léo/Ana Paula. O Tráfego entrega o pacote e as perguntas sim/não.

## Fontes
- Jon Loomer, regras automáticas (texto antigo da interface; conferir): https://www.jonloomer.com/?p=44555 · limite diário da Meta: https://pubcast.jonloomer.com/videos/a-daily-spending-limit-may-stop-your-ads-from-delivering/
- Social Media Examiner (28/01/2019): https://www.socialmediaexaminer.com/how-to-use-facebook-automated-rules-manage-facebook-ads/
- Cropink (02/06/2026): https://cropink.com/meta-automated-rules · Madgicx (05/11/2026): https://madgicx.com/answers/meta-ads-automated-rules
- LeadEnforce, limite de gasto da conta: https://leadenforce.com/blog/meta-ad-account-spending-limits-explained
- AGrowth, falha de pagamento e limite de pagamento: https://agrowth.io/blogs/facebook-ads/facebook-ads-payment-failure · https://agrowth.io/blogs/facebook-ads/facebook-ads-payment-threshold
- PhotonPay (04/12/2026; vende cartão virtual, conflito de interesse): https://www.photonpay.com/blog/facebook-ads-payment-failed
- Oficiais a abrir no navegador (não abriram aqui): regras da Marketing API https://developers.facebook.com/docs/marketing-api/ad-rules · Central de Ajuda (limites de regras) https://www.facebook.com/business/help/222640851458826 · (ações) https://www.facebook.com/business/help/192277077825914 · (aprendizado) https://www.facebook.com/business/help/112167992830700
