# Aula de 07/12/2026 · Lucro diário e ROAS de equilíbrio com atribuição imperfeita

Para: Alan Turing (Dados e Finanças) e Ernest Hemingway (relatório). Professor-chefe, treino diário. Tema escolhido pelo Protocolo Recuperação Financeira (02/12): a meta é lucro diário de 4 dígitos, e hoje **o lucro dos Corretores está sem leitura desde 29/11** porque a UTMify parou (CEREBRO, resolução 038). Há 8 dias a verba é decidida só pela Meta, que conta venda a mais. Esta aula ensina a montar o placar de lucro do dia, a régua de equilíbrio e a régua de contingência quando a ferramenta de atribuição cai.

Aprofunda o FUNDAMENTOS §2 (economia de infoproduto), §3 (tributos), §5 (medição) e §6 (caixa). A aula de 30/11 (payback de assinatura) cobre o MinhaMoto; esta cobre o produto de pagamento único.

Legenda das fontes: **[OF]** oficial lido nesta rodada · **[OF*]** oficial citado por fonte séria, não aberto aqui (confirmar no navegador) · **[ESP]** especialista, agência ou imprensa (pista, não regra) · **[CASA]** decisão ou dado da Carnucci.

> Todos os números em R$ desta aula são **exemplo**, redondos e inventados. Os reais ficam no `carnucci-dados`.

---

## 0. Em 6 linhas
1. **Margem de contribuição por venda aprovada** = front + (bump × aceite) − taxa do checkout − tributo sobre a receita − reembolso esperado. Pix não pago **não entra como custo**: entra como **fator na contagem** (só venda paga gera margem).
2. **CPA de equilíbrio no Gerenciador** = margem ÷ (1 + tributo da Meta). **ROAS de equilíbrio** = receita por venda ÷ CPA de equilíbrio. O tributo da Meta vai **por cima** do gasto que o Gerenciador mostra.
3. **MER** = receita aprovada total do checkout (Kavoo) ÷ gasto total na Meta com tributo. MER de equilíbrio = 1 ÷ margem %. É a régua que **não depende de atribuição**, por isso é a contingência quando a UTMify cai.
4. **Kavoo, UTMify e Meta nunca batem** (janela, fuso, data da impressão x data do pagamento, Pix pendente, reembolso). Concilia-se todo dia e se explica a diferença; não se força.
5. **Lucro em caixa ≠ lucro por competência:** a Meta cobra já, Pix cai em dias, cartão em semanas, reembolso volta até o dia 30. O dia só "fecha" no dia 31.
6. **Decide-se pela média móvel de 7 dias e "x de 7 dias acima do equilíbrio"**, num painel de 6–7 números com alertas escritos antes.

---

## 1. Margem de contribuição por venda (a conta que manda em tudo)
**Definição:** contribuição é o que sobra da venda depois dos custos que só existem porque a venda existiu; não é lucro, é o que paga a mídia, os custos fixos e sobra como lucro. A Common Thread Collective (CTC) chama de "o número mais importante do e-commerce" e põe ele como 1ª linha do painel diário [ESP] (CTC, 28/03/2026, https://commonthreadco.com/blogs/coachs-corner/the-complete-guide-to-ecommerce-contribution-margin).

**Fórmula da casa (Corretores, por venda aprovada):**
```
Receita por venda (R)  = front + (valor do bump × taxa de aceite) [+ outros bumps]
Taxa do checkout (T)    = % da plataforma × R + taxa fixa por transação
Tributo sobre receita (I) = alíquota efetiva do regime × R   (o contador dá o %)
Reembolso esperado (D)  = taxa de reembolso × R   (a taxa do checkout em geral não volta: conferir na Kavoo)
Margem de contribuição (M) = R − T − I − D
Margem % (m)            = M ÷ R
```
**Exemplo (números inventados):** front 30; bump de 20 com 40% de aceite → R = 30 + 8 = **38**. Checkout 8% + 1 fixo = 4,04. Tributo 6% = 2,28. Reembolso 5% = 1,90. **M = 38 − 4,04 − 2,28 − 1,90 ≈ 29,8 → m ≈ 78%.**

**Pix não pago, do jeito certo:** se você conta só venda **aprovada** (Kavoo, UTMify "aprovadas"), o Pix não pago já está fora da conta e não se desconta de novo. Ele morde em outro lugar: a mídia pagou por quem gerou o Pix e sumiu, então o **CPA por venda aprovada** fica maior. Se a contagem que você tem é de **pedido gerado** (a Meta conta assim com frequência), multiplique pela aprovação: vendas reais ≈ pedidos × aprovação do Pix. Exemplo: 50 pedidos com 78% de aprovação = 39 vendas.

**Por que o bump decide:** com front baixo, a taxa fixa por transação pesa muito. O bump não paga taxa fixa de novo (vai no mesmo pedido), então quase todo ele vira margem. No exemplo, subir o aceite de 40% pra 50% soma 2 de receita e ~1,6 de margem por venda (+5%), sem gastar 1 real a mais de mídia.

## 2. CPA e ROAS de equilíbrio e alvo (com o tributo da Meta por cima)
**A pegadinha do tributo da Meta.** Desde 01/01/2026 a Meta repassa PIS/Cofins (9,25%) e ISS (2,9%), somando 12,15% [OF*] (comunicado de 2025, ver FONTES; resumo em https://sea-ads.com.br/blog/impostos-anuncios-meta-google/). A especialista que fez a calculadora mostra que **R$1.000 de anúncio viram R$1.138,30 na cobrança** [ESP], ou seja, os 12,15% incidem sobre o total cobrado e o multiplicador real sobre o gasto do Gerenciador é **~1,138, não 1,1215**. A diferença (~1,7 ponto) parece pequena, mas é margem pura. **Confirmar o multiplicador na fatura da conta da Ana Paula** (gasto no Gerenciador do mês ÷ total cobrado).

**Fórmulas (gasto G = o que o Gerenciador mostra; k = multiplicador do tributo):**
```
CPA de equilíbrio (no Gerenciador) = M ÷ k
ROAS de equilíbrio (no Gerenciador) = R ÷ (M ÷ k) = k ÷ m
CPA alvo = (M − lucro desejado por venda) ÷ k
ROAS alvo = R ÷ CPA alvo
Lucro do dia = vendas aprovadas × M − G × k − custos fixos do dia
Vendas por dia pra meta L = (L + fixos do dia) ÷ (M − CPA × k)
```
**Exemplo (inventado, k = 1,138):** M = 29,8 → **CPA de equilíbrio = 26,2**; ROAS de equilíbrio = 38 ÷ 26,2 = **1,45**. Querendo 10 de lucro por venda: CPA alvo = 19,8 ÷ 1,138 = **17,4**; ROAS alvo = **2,19**. Com CPA de 15, cada venda deixa 29,8 − 17,1 = 12,7; pra um lucro de 500/dia sem fixos, são **~40 vendas/dia**.

**Por que o ROAS do Gerenciador engana duas vezes:** (1) a receita que ele mostra é a do pixel, que conta a mais (§4); (2) o gasto que ele mostra não tem o tributo. Um "ROAS 1,4" no Gerenciador pode ser prejuízo real.

**Shopify, mesma régua, outro nome:** break-even ROAS = 1 ÷ margem, com taxa de pagamento dentro dos custos variáveis e custos fixos fora [ESP] (Shopify, 01/12/2026, https://www.shopify.com/blog/break-even-roas-calculator). O erro clássico que a Eightx aponta é usar margem bruta (sem taxa, sem tributo, sem reembolso) e achar que o equilíbrio é mais baixo do que é [ESP] (https://eightx.co/blog/blended-roas-vs-breakeven-mer).

## 3. MER (ROAS "blended"): a régua que não depende de atribuição
**Definição:** MER = receita total ÷ gasto total de marketing, sem modelo de atribuição nenhum [ESP] (CTC, Dave Rekuc, 29/03/2022, https://commonthreadco.com/blogs/coachs-corner/marketing-efficiency-rating-mer-ecommerce). Na casa: **receita aprovada da Kavoo do produto Corretores (com bumps) ÷ gasto Meta × k.**

**Equilíbrio:** MER de equilíbrio = 1 ÷ margem de contribuição antes do marketing. Acima dele, gastar mais dá lucro; abaixo, cada real a mais tira lucro; a distância entre os dois é a margem de segurança [ESP] (Eightx, Leandro Delia, CFO, 11/07/2026, link acima). Com m = 78%, **MER de equilíbrio (gasto com tributo) = 1,28**.

**Atalho de lucro do dia pelo MER (sem fixos):**
```
Lucro de contribuição do dia = Gasto com tributo × (MER × m − 1)
```
Exemplo (inventado): gasto com tributo 1.000, MER 1,6, m 0,78 → 1.000 × (1,248 − 1) = **248**.

**Como o top 1% usa:**
- CFOs de DTC **gerenciam o negócio pelo MER e a margem**, e usam o ROAS da plataforma só pra decidir anúncio e campanha. "MER não substitui decisão por campanha", e ROAS da plataforma não diz o retorno do próximo real gasto (CTC) [ESP].
- **MER marginal:** compara dois patamares de verba. Se subir de 1.000 pra 1.500/dia trouxe receita extra que dá MER marginal abaixo do equilíbrio, aquela verba extra dá prejuízo mesmo com o MER médio "bonito" (exemplo da CTC: o blended segue acima do equilíbrio enquanto a fatia nova já perde) [ESP].
- **Painel vermelho/verde contra a previsão do dia** (o "Statlas" da CTC: margem de contribuição na 1ª linha, cada métrica pintada contra a previsão) [ESP].

**Limites do MER pra nós:**
- Mistura tudo: venda orgânica, afiliado, e-mail. Se outra oferta passar pelo mesmo checkout, **filtrar pelo produto** na Kavoo.
- Não diz **qual** anúncio vende. Serve pra decidir "quanto gastar no total" e "estamos no lucro?", não "qual criativo cortar". Corte por criativo sem UTMify se faz com a Meta corrigida pelo fator (§4) e com cautela.
- Atraso: o Pix gerado hoje às 23h pode pagar amanhã. Por isso, MER de 1 dia oscila; olhar a média de 7 dias.

## 4. Conciliação diária: Kavoo x UTMify x Meta (por que não batem)
| Diferença | Kavoo (checkout) | UTMify (atribuição) | Meta (pixel) |
|---|---|---|---|
| O que conta | pagamento aprovado, todos os canais | venda aprovada com UTM do anúncio | evento Purchase atribuído |
| Data | data do pagamento | data da venda | **data da impressão/clique**, não da compra [ESP, antigo] (https://www.socialmediaexaminer.com/facebook-attribution-window/, 2018; confirmar no Gerenciador) |
| Janela | não tem | regra da ferramenta (ver docs) | padrão 7 dias de clique + 1 dia de engajamento + 1 dia de visualização [ESP] (Jon Loomer, https://www.jonloomer.com/meta-ads-attribution-reporting/) |
| Fuso | Brasília | conferir | **fuso da conta de anúncio** (conferir nas configurações) |
| Pix pendente | só entra quando paga | conforme status enviado pelo checkout | pode contar pedido que nunca pagou, conforme onde o pixel dispara |
| Reembolso | sai depois | desconta se o checkout avisar (https://docs.utmify.com.br/envio-de-vendas) | não desconta |
| Contagem dupla | não | não | conta conversões, não pessoas (ex. da Loomer: 50 compras pra 40 clientes) [ESP] |

**Rotina de 10 minutos (todo dia, sobre o dia anterior):**
1. Vendas aprovadas Kavoo (produto Corretores) = **A**. Vendas aprovadas UTMify = **U**. Compras Meta = **F**.
2. Cobertura de atribuição = U ÷ A (quanto da venda real a UTMify enxerga). Queda forte de um dia pro outro = integração quebrada, não campanha ruim.
3. **Fator Meta** = F ÷ U, em 7 dias móveis. Na semana de 29/11 a Meta contou ~40% mais compras que a UTMify [CASA] (NOTAS 02/12). Esse fator é o que permite **estimar** o CPA real com a UTMify fora: CPA real ≈ CPA Meta × (F ÷ U da última semana boa).
4. Diferença acima de ~15% entre A e U (ou fator Meta mudando muito) → registrar a causa provável (fuso, Pix pendente, janela, falha de envio) em NOTAS.

## 5. Lucro em caixa x lucro por competência
- **Competência (o que o placar mostra):** a venda conta no dia em que foi aprovada, já com o reembolso **esperado** descontado (provisão) e o tributo da Meta somado ao gasto.
- **Caixa (o que paga a conta):** a Meta cobra no limite de faturamento ou no saldo pré-pago, ou seja, **antes**; Pix cai em D0 a D+2 e cartão em D+15 a D+30 na maioria das plataformas de infoproduto [ESP] (HeroSpark, taxas verificadas em jul/2026, https://herospark.com/guias/taxas-e-margem); o reembolso pode sair até o dia 30 da garantia. **Conferir o prazo real no painel da Kavoo.**
- **A venda do dia só fecha no dia 31:** o placar diário usa a provisão (taxa de reembolso dos últimos 30–60 dias fechados); todo mês, a provisão é comparada com o reembolso real e ajustada.
- **Por que importa agora:** com ~93% de Pix nos Corretores [CASA] (NOTAS 02/12), caixa e competência ficam próximos, o que é ótimo pra escalar com caixa próprio. O risco é o contrário: escalar rápido e o reembolso chegar 2–4 semanas depois, em cima de verba já gasta.

## 6. Média móvel de 7 dias e "x de n"
- **Amostra pequena engana:** com poucas dezenas de vendas por dia, um dia ruim é ruído. Decisão de verba usa a **média móvel de 7 dias (MM7)** de MER, CPA e lucro (FUNDAMENTOS §5; NUCLEO regra 4).
- **"x de n":** escrever "5 de 7 dias acima do equilíbrio", nunca só "lucro na semana". A meta do Protocolo é por média de 7 dias mantida [CASA] (PLANO-1000).
- **Por que 7 e não 3:** o dia da semana muda o comportamento (fim de semana costuma ser diferente) e a Meta reprocessa dias anteriores; 7 dias tiram os dois efeitos. Pra mexer em verba depois de um degrau, a regra de 3 dias do Tráfego continua (aula de 04/12 §4), mas lida com o lucro da MM7 ao lado.
- **Quebra de série:** fonte que revisa o passado (a Meta reprocessa; a UTMify pode reenviar vendas quando voltar) é quebra, não tendência (LICOES 27/11).

## 7. Painel diário mínimo (7 números) e alertas
| # | Número | Fonte | Leitura |
|---|---|---|---|
| 1 | Gasto Meta com tributo (G × k) | Meta + multiplicador da fatura | contra o teto do dia (privado) |
| 2 | Vendas aprovadas e receita aprovada (com bumps) | **Kavoo** | dia e MM7 |
| 3 | **MER** do dia e MM7, contra o MER de equilíbrio | Kavoo ÷ (2) | régua principal enquanto a UTMify estiver fora |
| 4 | **Lucro de contribuição** do dia e MM7, em % da meta | (2) × m − (1) | o número do Protocolo |
| 5 | CPA real (UTMify) ou estimado (Kavoo ÷ gasto; Meta × fator) contra CPA de equilíbrio e alvo | UTMify / contingência | dizer qual das três foi usada |
| 6 | Ticket médio e aceite de bump % | Kavoo | alavanca de margem sem mídia |
| 7 | Aprovação do Pix (pagos ÷ gerados) e reembolso % (30 dias) | Kavoo | saúde do checkout e da oferta |
| + | **Data da última coleta de cada fonte** | status.json | número com fonte velha não entra |

**Alertas escritos antes (cada um com quem age):**
- MER MM7 abaixo do equilíbrio por **3 dias seguidos** → proposta de corte de verba ao Léo.
- Fonte sem atualizar há mais de 24h → aviso no mesmo dia (a UTMify ficou 8 dias parada sem leitura de lucro [CASA] CEREBRO).
- Gasto acima de 1 CPA de equilíbrio em ~3h com **zero venda na Kavoo** → checar checkout na hora (lição de 03/12, checkout fora com campanha ligada [CASA] NOTAS).
- Aprovação do Pix cai mais de 10 pontos contra a MM7 → checar checkout/gateway.
- Reembolso de 7 dias acima do dobro da provisão → olhar criativo/promessa (anúncio que promete demais gera reembolso).
- Cobertura UTMify ÷ Kavoo abaixo de ~80% → integração, não campanha.

## 8. Números de referência
| Número | Valor | Fonte |
|---|---|---|
| MER de equilíbrio | 1 ÷ margem de contribuição antes do marketing (45% → 2,22×; 40% → 2,5×) | [ESP] Eightx, 11/07/2026 |
| Faixa de planejamento de marcas grandes (e-commerce físico) | MER 3–5× contra equilíbrio 2,0–2,5× (a própria Eightx diz que não é dado publicado) | [ESP] Eightx |
| ROAS mediano de plataforma (2024) | 2,04 | [ESP] Triple Whale, via Eightx |
| Margem de contribuição saudável (e-commerce físico) | 20–35% das vendas; abaixo de 15% é perigo | [ESP] CTC, 28/03/2026 |
| Tributo repassado pela Meta | 9,25% + 2,9% = 12,15%; R$1.000 → R$1.138,30 na cobrança | [OF*] comunicado Meta · [ESP] sea-ads, 17/11/2026 |
| Janela padrão de atribuição da Meta | 7 dias clique + 1 dia engajamento + 1 dia visualização | [ESP] Jon Loomer |
| Taxa das plataformas de infoproduto no Brasil | de 3,9% + R$1 a 9,9% + R$1 por venda (varia por plataforma) | [ESP] HeroSpark, jul/2026 |
| Prazo de recebimento | Pix/boleto ~D0–D+2; cartão D+15 a D+30 | [ESP] HeroSpark |
| Aprovação de cartão | média ~85%; com antifraude bom, >93% | [ESP] HeroSpark |
| CBS 2027 | alíquota de referência 11,3% (TCU), Senado fixa até 15/12 | [OF] Senado Notícias, 04/12/2026 |
| Google Ads no Brasil em 2027 | +2,9% de "ajuste local" desde 01/01/2027 | [OF*] Google, via Agência Mestre, 17/11/2026 |

Obs.: as faixas de MER e margem de e-commerce físico não valem direto pra infoproduto (que não tem custo de mercadoria nem frete, então a margem antes da mídia é bem maior e o equilíbrio bem mais baixo). Servem pro raciocínio, não como meta.

## 9. Erros comuns
1. Calcular equilíbrio com **margem bruta** (sem taxa do checkout, tributo e reembolso).
2. Esquecer o **tributo da Meta** no gasto, ou usar 1,1215 quando a fatura mostra ~1,138.
3. Descontar o Pix não pago **duas vezes** (na margem e na contagem), ou nenhuma (usar pedido gerado como venda).
4. Decidir lucro pelo **ROAS do Gerenciador** (receita do pixel a mais, gasto sem tributo).
5. Somar **receita de outros produtos** do checkout no MER dos Corretores.
6. Ler **um dia isolado** e mexer na verba; ou comparar dia da Meta (data da impressão, fuso da conta) com dia da Kavoo (data do pagamento, Brasília).
7. Tratar o dia como **fechado** antes da janela de reembolso (dia 31).
8. Ficar **dias sem fonte** e continuar decidindo como se ela estivesse lá (nosso 29/11 a 07/12).
9. Escalar pelo **MER médio** sem olhar o marginal: a verba nova pode estar no prejuízo enquanto a média ainda parece boa.
10. Recalcular o equilíbrio só "quando lembrar": ele muda com preço, aceite de bump, reembolso, taxa e **tributo (janeiro de 2027)**. ⚠️ [mudou em 22/12: cobrança de CBS/IBS só em 01/03/2027, Ato Conjunto RFB/CGIBS 27; ver direcao-geral/NOVIDADES 28/12]

## 10. Como aplicamos aqui (regras práticas)
> Proposta do professor-chefe pro setor. Valores em R$, meta e teto ficam no privado; no público só % e razões (MER, ROAS, "x de 7").

1. **Fonte da verdade:** receita e vendas totais = **Kavoo** (aprovadas, produto Corretores, com bumps); venda por anúncio, CPA e ranking de criativo = **UTMify**; Meta só pra mídia (CPM, CTR, frequência, funil antes do checkout) e pra contar o evento de aprendizado [CASA] (decisoes.md / NOTAS 02/12).
2. **Contingência enquanto a UTMify estiver parada (desde 29/11):** a régua de lucro passa a ser o **MER = receita aprovada Kavoo ÷ (gasto Meta × k)**, em MM7, contra o MER de equilíbrio. O relatório escreve "CPA estimado (Kavoo ÷ gasto)" e nunca chama a compra da Meta de venda.
3. **Por criativo sem UTMify:** CPA Meta × fator Meta/UTMify da última semana com as duas fontes (~1,4 na semana de 29/11 [CASA]), marcado "estimado". Só serve pra pausar o que queima; **escalar criativo só com a UTMify de volta** (ou com o Léo aceitando o risco por escrito).
4. **Margem de contribuição recalculada toda segunda** com a Kavoo dos 7 dias: ticket médio, aceite de cada bump, taxa efetiva do checkout (taxa total ÷ receita), reembolso 30 dias, aprovação do Pix. Daí saem CPA e ROAS de equilíbrio e alvo da semana (privado) e as razões (público).
5. **Multiplicador do tributo da Meta tirado da fatura**, não do comunicado: total cobrado no mês ÷ gasto do Gerenciador. Até conferir, usar **1,138** (pior caso), não 1,1215.
6. **Janeiro de 2027: recalcular tudo na 1ª fatura da Meta e no 1º DAS.** O repasse da Meta é PIS/Cofins + ISS, e o PIS/Cofins vira CBS em 01/01; a Meta ainda não anunciou a regra de 2027 [ESP] (sea-ads, 17/11). Como a Carnucci é do Simples Nacional [CASA] (D-20261204-leo-1), **não aproveita crédito** do tributo da Meta: todo ele é custo. ⚠️ [mudou em 22/12: cobrança de CBS/IBS só em 01/03/2027, Ato Conjunto RFB/CGIBS 27; ver direcao-geral/NOVIDADES 28/12]
7. **Painel das 8h com os 7 números do §7** (dia anterior + MM7 + "x de 7 acima do equilíbrio") e a data da última coleta de cada fonte. Número com fonte de mais de 24h vai com aviso, não como fato.
8. **Conciliação diária Kavoo x UTMify x Meta** (cobertura U÷A e fator F÷U) numa linha do NOTAS (privado). Quando a UTMify voltar e reenviar o passado, marcar **quebra de série** de 29/11 até a volta.
9. **Placar por competência, com provisão de reembolso**; uma vez por semana, olhar o caixa (o que a Kavoo liberou x o que a Meta cobrou) pra não escalar além do caixa.
10. **Decisão de verba pela MM7 do lucro, não pelo dia**; degrau de verba só com o MER marginal do degrau anterior acima do equilíbrio (soma-se à regra de 3 dias do Tráfego, aula de 04/12).
11. **Alertas do §7 ligados** (MER abaixo do equilíbrio 3 dias, fonte parada >24h, gasto sem venda em 3h, Pix caindo, reembolso dobrando). Alerta repetido sem fato novo não sai (LICOES 27/11).
12. **Bump antes de verba:** toda semana o painel mostra quanto o lucro do dia subiria com +5 pontos de aceite de bump, ao lado de quanto subiria com +20% de verba. Alavanca de margem sem mídia vem primeiro (PLANO-1000, alavanca 2).

## Fontes
- Common Thread Collective, MER (Dave Rekuc, 29/03/2022) https://commonthreadco.com/blogs/coachs-corner/marketing-efficiency-rating-mer-ecommerce
- Common Thread Collective, contribution margin (28/03/2026) https://commonthreadco.com/blogs/coachs-corner/the-complete-guide-to-ecommerce-contribution-margin
- Eightx, blended ROAS x breakeven MER (Leandro Delia, 11/07/2026) https://eightx.co/blog/blended-roas-vs-breakeven-mer
- Shopify, break-even ROAS (01/12/2026) https://www.shopify.com/blog/break-even-roas-calculator
- Jon Loomer, atribuição da Meta https://www.jonloomer.com/meta-ads-attribution-reporting/
- Social Media Examiner, data da conversão na Meta (2018, antigo) https://www.socialmediaexaminer.com/facebook-attribution-window/
- sea-ads, tributo na Meta e no Google, 2027 (17/11/2026) https://sea-ads.com.br/blog/impostos-anuncios-meta-google/
- HeroSpark, taxas e prazos de plataformas de infoproduto (atualizado 11/11/2026) https://herospark.com/guias/taxas-e-margem
- Senado Notícias, CBS na pauta da CAE (04/12/2026) https://www12.senado.leg.br/noticias/materias/2026/12/04/calculo-da-aliquota-da-cbs-e-emprestimos-externos-estao-na-pauta-da-cae
- UTMify, envio de vendas https://docs.utmify.com.br/envio-de-vendas
- Não abertos nesta rodada (permissão): comunicado da Meta de 2025 (FONTES), Tecnoblog sobre o repasse, Apple Developer News, changelog da RevenueCat.
