# Aula de 30/12/2026 · Fechamento do mês (e do ano) e DRE gerencial: o lucro de verdade de dezembro

Professor-chefe, para Alan Turing e Ernest Hemingway (e Michael Burry, lucro e alertas; Moneypenny, contas). Números só em % no público; R$ só no `carnucci-dados`.

**Por que agora:** amanhã fecha dezembro e o ano. O Protocolo mede **lucro diário**, mas lucro diário estimado (Meta × fator, UTMify parada) só vira número confiável quando o mês fecha com todas as fontes conciliadas. Três coisas tornam este fechamento diferente: (1) o **anual do MinhaMoto é pago à vista e conta 1/12 por mês** (decisão do Léo de 25/12), então "dinheiro que entrou" ≠ "receita do mês"; (2) a **CGSN 196** manda incluir as vendas a receber em 31/12 no DAS de dezembro (vence 20/01/2027) pra quem estava no regime de caixa [confirmar com o contador]; (3) a Kavoo-Base entra em suspensão em 31/12 17h41 se não renovar: o fechamento de dezembro tem de sair dos relatórios da Kavoo **antes** disso, ou fica sem fonte. Isso aproxima a gente do lucro diário? Sim: é o número que diz se o Protocolo está andando e quanto dá pra pôr de verba em janeiro sem furar o caixa (aula de 16/12).

---

## 1. O que é
- **Fechamento do mês:** congelar o mês (cut-off), conciliar cada fonte com o dinheiro que caiu e montar uma **DRE gerencial** (resultado por produto) com as mesmas regras todo mês. Não é a contabilidade oficial do contador; é o número que a gente usa pra decidir, e tem de bater com ela em ordem de grandeza.
- **Caixa × competência:** caixa = quando o dinheiro cai; competência = quando o serviço é prestado/a venda acontece. Já está na aula de 07/12; aqui entra o detalhe que muda dezembro.
- **Receita diferida (assinatura paga adiantada):** pagamento à vista de um serviço que ainda vai ser prestado é **passivo** até ser entregue; vira receita mês a mês. Ex. da PayPro Global: US$1.200 em 01/01 por um ano = US$100 por mês; no fim de janeiro, US$1.100 ainda diferidos. A Stripe faz igual: finalizou a fatura → receita diferida; todo mês, a parte do período vira receita, "amortized evenly over the line item's service period". No Brasil, a norma é o **CPC 47** (equivalente ao IFRS 15) [conhecimento geral; a contabilidade oficial é do contador].
- **Reembolso de assinatura anual:** a parte já reconhecida sai como "reembolso" (redutora de receita); o resto sai do saldo diferido (exemplo da Stripe: US$120 devolvidos no 2º mês = US$20 em reembolso + US$100 baixados do diferido).
- **Venda única sem período de serviço** (o PDF dos Corretores): receita na hora (Stripe: "recognized immediately"). O que fica pendente é o **risco de reembolso** (garantia de 30 dias, MED do Pix): provisão, não diferimento.
- **Bruto × líquido de loja:** quem vende o app é a gente (somos o "principal"), então a receita é o preço cheio e a comissão da loja é **custo da venda**, não desconto da receita (Beancount, ASC 606). Na DRE gerencial mostrar as duas linhas: receita bruta, comissão da loja, receita líquida. Taxas de referência da mesma fonte (Apple 15% no Small Business Program; Google 15% em assinatura) **[confirmar no oficial de cada loja]**.

## 2. Como o top 1% faz (fechamento em 5 dias úteis, sempre igual)
1. **Cut-off no último dia, 23h59, horário de Brasília**, igual pra todas as fontes. Cada fonte com sua hora de coleta anotada.
2. **Uma tabela de conciliação por fonte:** o que a fonte diz × o que caiu no banco × diferença explicada (taxa, reembolso, repasse ainda não caído, câmbio). Diferença sem explicação > 2% vira item aberto com dono.
3. **DRE gerencial por produto** (Corretores e MinhaMoto separados; empresa no total), na mesma ordem todo mês:
   - Receita bruta (Corretores: front + bumps pela Kavoo; MinhaMoto: mensal do mês + 1/12 de cada anual ativo, **não** o anual inteiro que entrou)
   - (−) reembolsos e estornos/MED do mês
   - (−) comissão da plataforma/loja e taxa de meio de pagamento
   - (−) tributo sobre a receita (DAS; a partir de 2027, IBS/CBS conforme o contador)
   - = **receita líquida**
   - (−) mídia (gasto da Meta × multiplicador do tributo da fatura)
   - = **margem de contribuição** (é ela que paga o Protocolo)
   - (−) ferramentas e custos fixos (Kavoo, UTMify, Dolphin, ElevenLabs, contas de loja, contador…)
   - = **resultado do mês**; ao lado: resultado ÷ dias do mês = **lucro médio por dia** contra a meta do PLANO-1000.
4. **Ponte de caixa:** resultado do mês → caixa do mês (o anual entra inteiro no caixa e 1/12 na DRE; repasse da Apple de dezembro só cai em 28/01 ou 04/02; Google ~15/01). Sem essa ponte, o mês "bom de caixa" esconde receita já gasta.
5. **Provisões:** reembolso esperado (taxa dos últimos 3 meses × vendas dentro da garantia de 30 dias); cobrança recusada no Play/Apple em carência **não** é receita até pagar.
6. **Comparar com o mês anterior e com o plano**, em %, com causa pra cada linha que mexeu ≥ 10% (árvore da aula de 23/12).
7. **Checklist assinado e arquivado** com a data; mês fechado não se reabre sem nota ("reaberto em DD/MM porque…").

## 3. Números de referência
- Diferimento linear: 1/12 do anual por mês (Stripe, PayPro Global; decisão do Léo de 25/12 pro painel).
- Repasses: Google ~dia 15 do mês seguinte; Apple até 45 dias (dezembro: 28/01 ou 04/02/2027) — já no NOVIDADES.
- DAS de dezembro: 20/01/2027, com vendas a receber de 31/12 pra quem estava no caixa (CGSN 196, pela imprensa); 1º DAS com IBS/CBS: 20/02/2027; Defis 2026: 31/03/2027.
- CGSN 199 (DOU 22/12): a "apuração assistida" de IBS/CBS de 2027 tem de ser corrigida pela empresa quando faltar dado ou a nota estiver errada [imprensa; confirmar com o contador]: nota fiscal errada vira imposto errado.

## 4. Erros comuns
- Contar o anual inteiro como receita do mês em que entrou → dezembro parece ótimo e janeiro a novembro parecem ruins (e o MRR já faz certo: 1/12).
- Somar "receita" da RevenueCat com "receita" da Kavoo sem saber se cada uma é bruta ou líquida de taxa [o critério da RevenueCat não foi lido nesta rodada: conferir no painel/doc antes de usar].
- Fechar com fonte parada (UTMify sem leitura desde 28/12) e não dizer → o mês fecha "sem dado da UTMify", com a Kavoo e o banco como fonte.
- Usar o lucro estimado diário (Meta × fator) como lucro do mês. O estimado serve pra freio; o fechado substitui o estimado e o NOTAS registra a diferença.
- Esquecer custos fixos e ferramentas (vencimentos como a Kavoo-Base) → margem de contribuição positiva com resultado negativo.
- Reabrir o mês sem nota e o número mudar em outro arquivo (lição de 18–22/12).

## 5. Como aplicamos aqui (regras práticas)
1. **Antes de 31/12 17h41:** exportar da Kavoo as vendas, reembolsos e taxas de dezembro (e os relatórios de 01 a 30/12) pro privado. Se a conta for suspensa, o fechamento dos Corretores fica sem fonte. Quem libera: o Léo (painel da Kavoo). Sem export = "sem dado + quem libera" no fechamento, não estimativa.
2. **Fechamento de dezembro até 06/01/2027** (5 dias úteis), em `carnucci-dados` (DRE e conciliação em R$); no público só %: margem de contribuição ÷ receita, lucro médio por dia ÷ meta, variação ÷ novembro.
3. **MinhaMoto na DRE: mensal do mês + 1/12 dos anuais ativos**; o anual inteiro só na ponte de caixa. Pagante em carência fora da receita.
4. **Corretores: receita na venda, provisão de reembolso** pela taxa de 3 meses dentro dos 30 dias de garantia; MED e estorno na linha de reembolso.
5. **Conciliação obrigatória:** Kavoo × Mercado Pago (Corretores), RevenueCat × relatórios de repasse da Apple e do Google (MinhaMoto), fatura da Meta × gasto do Gerenciador (multiplicador do tributo). Diferença > 2% sem causa = item aberto com dono.
6. **Pergunta ao contador (via Léo, uma linha):** "as vendas a receber em 31/12 (Pix/cartão ainda não repassados pela Kavoo e repasses das lojas) entram no DAS de dezembro, como diz a CGSN 196?" Sem resposta, o fechamento mostra os dois cenários.
7. **Lucro do mês substitui o estimado:** no NOTAS, linha "estimado (Meta × fator) × fechado (Kavoo)" em %, pra calibrar o fator de janeiro.

## Fontes
- Stripe, metodologia de reconhecimento de receita: https://docs.stripe.com/revenue-recognition/methodology?locale=pt-BR
- PayPro Global, receita diferida de SaaS: https://payproglobal.com/pt_br/respostas/o-que-e-receita-diferida-de-saas/
- Beancount, receita de app (bruto × líquido, principal × agente), 18/07/2026: https://beancount.io/pt/blog/2026/07/18/indie-app-developer-asc-606-revenue-recognition-net-vs-gross-guide
- Ecosire, reconhecimento de receita de SaaS (reembolso pró-rata como contraprestação variável): https://ecosire.com/pt/blog/accounting-saas-revenue-recognition
- Jovem Pan (25/11/2026), CGSN 196 e DAS de dezembro: https://jovempan.com.br/economia/negocios/receita-federal-o-que-muda-na-nota-fiscal-e-no-das-do-simples-em-janeiro/
- Terra Brasil (23/12/2026), CGSN 199: https://terrabrasilnoticias.com/2026/12/simples-nacional-tera-ajustes-no-calculo-do-ibs-e-da-cbs-em-2027/
- Não lidos (pedir de novo): https://www.revenuecat.com/docs/dashboard-and-metrics/charts/revenue-chart
