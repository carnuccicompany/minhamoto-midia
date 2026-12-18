# Aula 18/12/2026 · Remarketing e exclusões no pós-Andromeda para low ticket: recuperar quem iniciou checkout, excluir quem já comprou, e saber quando não vale pagar por isso

Para: Pablo Escobar (Tráfego). Escrita pelo professor-chefe na rodada de 18/12/2026. Lê junto: NÚCLEO §1–2, aula de 09/12 (poucas vendas) e aula de 30/11 (funil por etapa).

**Por que hoje.** O lucro diário hoje vem dos Corretores (Protocolo Recuperação Financeira; caixa curto, 07/12). Em low ticket, cada real tem que voltar rápido. Existem duas fugas de dinheiro que não aparecem no ranking de criativos: (1) **pagar pra mostrar o anúncio de front a quem já comprou o Mapa** (gasto sem venda possível; o produto se compra uma vez) e (2) **pagar remarketing pra quem ia comprar de qualquer jeito** (venda que a Meta "assume" mas que não foi causada pelo anúncio). A primeira se fecha com exclusão de compradores, quase sem custo. A segunda pede cuidado, porque o Advantage+ já faz remarketing sozinho. Esta aula diz o que fazer, o que não fazer e como medir com pouca verba. **Nada aqui sobe sem OK do Léo; a ABO 1-2-1 atual não se mexe sem OK.**

Graus de certeza: **[OF]** = documentação oficial aberta nesta rodada · **[OF*]** = oficial citado, não aberto aqui · **[ESP]** = especialista reconhecido ou estudo de mercado com método declarado · **[MAT]** = conta feita aqui (reproduzível) · **[CASA]** = regra/decisão nossa (decisoes.md, NÚCLEO).

---

## 1. O que é

- **Remarketing (retargeting):** mostrar anúncio para quem já teve contato (visitou a página, iniciou checkout, gerou Pix e não pagou). No low ticket, o público "quente" que interessa é **IC sem compra** nos últimos dias.
- **Exclusão:** impedir que um público veja o anúncio. O caso clássico é **excluir compradores** do anúncio de aquisição.
- **Pós-Andromeda:** o sistema de recuperação e ranqueamento da Meta escolhe quem vê cada anúncio com base no histórico do usuário. A Meta publicou em 04/12/2026 que o ranqueamento usa até interações antigas ("Long Memory Search") [OF*]. Na prática: **o conjunto "amplo" já mostra o anúncio para quem visitou e iniciou checkout**, sem você pedir.
- **Peças que a Meta oferece:**
  - **Públicos personalizados** (site via pixel/CAPI, lista de clientes, app). Retenção de público de site: a tabela da API diz 1 a 180 dias, o FAQ da mesma página diz 365 [OF] (divergência; e Jon Loomer relata 730 dias para evento de compra [ESP]). Para a regra da casa, conte com **180 dias** e complete com lista.
  - **Exclusão de público personalizado é trava dura**, mesmo com Advantage+ audience: "Non-negotiable business constraints are not expanded… location, minimum age, language, and custom audience exclusions" [OF].
  - **Segmentos de público** (Configurações de anúncio da conta): você define "Clientes existentes" e "Público engajado". Servem para (a) o detalhamento de resultados por segmento (novo / engajado / existente) e (b) a opção **Customer Lifecycle Strategy** ("Adquirir novos clientes" exclui os existentes), lançada para todos em 06/10/2026 [OF*, registrada em NOVIDADES 06/10]. Sem segmento definido, a opção não exclui nada (Jon Loomer, 02/04/2026) [ESP].
  - O antigo **teto de gasto com clientes existentes** do Advantage+ Shopping não existe mais em campanhas novas; a própria documentação manda replicar com dois conjuntos (um só com clientes, outro amplo excluindo clientes) [OF].
- **Incrementalidade:** quanto da venda o anúncio causou de verdade. Mede-se com **holdout** (um grupo que não vê o anúncio). O estudo de lift da Meta separa contas em teste e controle (ex.: 90/10), mas é **acesso limitado** (via representante) e pede ≥ 100 conversões somando os grupos para detalhamentos [OF].

## 2. Como o top 1% faz

1. **Não monta mais remarketing genérico.** Jon Loomer parou de rodar "visitantes 180 dias" porque o algoritmo já inclui essas pessoas; numa conta dele, **25% ou mais da verba de campanhas amplas já ia para quem tinha visitado ou comprado** (2024) [ESP]. Combinar prospecção e remarketing num conjunto deixa o sistema distribuir; conjunto separado de remarketing "esgota rápido" e raramente escala [ESP].
2. **Faz "micro remarketing" só onde há mensagem diferente.** Ex.: carrinho abandonado com mensagem específica, público pequeno, **público original com Advantage custom audience desligado** (senão o conjunto vaza para gente fria) [ESP].
3. **Low ticket que alimenta high ticket** é o caso em que remarketing pago faz sentido: comprador recente do produto barato recebe oferta da próxima etapa. Formato que Loomer descreve: objetivo Reconhecimento com Alcance, **frequência limitada a 1–2 impressões por dia** (o padrão do Alcance é 2 por semana), só os públicos de compradores, Advantage+ audience desligado, Feed/Reels/Stories; **não julgar pelo ROAS do Gerenciador**, que fica inflado [ESP].
4. **Exclui compradores do front com o máximo de fontes**: pixel de compra + lista de clientes do checkout/CRM, atualizada sempre [ESP]. Sabe que a exclusão tem furos: público de site limitado (privacidade/iOS), **lista casa só 20% a 70%** dos perfis (relato) e, raramente, falha da Meta [ESP]. Por isso usa mais de uma fonte.
5. **Define os segmentos de público** só para ler o detalhamento: "quanto do meu gasto amplo já vai para quem iniciou checkout?". Se for muito, aí sim pensa em separar ou excluir [ESP].
6. **Mede incrementalidade em vez de confiar no ROAS.** Quem tem volume usa lift test ou geo-holdout; a Haus (incrementalidade) mediu que o modo de "atribuição incremental" da Meta acertou melhor que a padrão de jul/2025 a jun/2026 (1,26× no agregado; amostra "modesta") [ESP]. Quem não tem volume **não finge que mediu**: usa teto de custo e teste de pausa.
7. **Conserta o checkout antes de remarketing.** Recuperar gente que desistiu por problema do checkout é pagar duas vezes pelo mesmo erro.

## 3. Números de referência

| Número | Valor | Fonte |
|---|---|---|
| Abandono médio de carrinho/checkout (50 estudos, 2006–2025) | **70,22%** | Baymard, atualizado 28/10/2026 [ESP] https://baymard.com/lists/cart-abandonment-rate |
| Motivo nº 1 de abandono (EUA, excluindo "só olhando") | custo extra inesperado **40%**; não confiou o cartão ao site **19%**; checkout longo **17%**; erro no site **17%**; não via o total antes **12%**; cartão recusado **10%** | Baymard [ESP] (mesmo link) |
| Pix/boleto gerados e não pagos (Brasil) | **44,44%** das tentativas | VTEX Notícias (03/10/2026) citando artigo da E-Commerce Brasil de sócio da Awsales; sem método declarado [ESP fraco] https://www.vtex.com/pt-br/noticias/abandono-de-checkout-o-gargalo-da-conversao |
| Recuperação de Pix pendente por WhatsApp/e-mail em infoproduto BR | **sem número confiável** (procurei; só achei promessa de fornecedor sem método) | — |
| E-mail de carrinho abandonado (e-commerce, base Klaviyo, 110 mil clientes) | clique **6,0%** (top 10%: 11,3%); receita por destinatário US$6,77 (top 10%: US$13,70) | Klaviyo, 02/10/2026 [ESP; e-commerce dos EUA, ticket maior que o nosso] https://www.klaviyo.com/marketing-resources/abandoned-cart-benchmarks |
| SMS de carrinho abandonado (mesma base) | clique **10,3%** (top 10%: 18,5%) | Klaviyo [ESP] (mesmo link) |
| Custo por mensagem no WhatsApp (Brasil) | utilidade ≈ **US$0,0068**; marketing ≈ **US$0,0625** por mensagem entregue; 1.000 de atendimento grátis/mês por número | registrado em NOVIDADES 01/10/2026 a partir da página oficial [OF*] https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing · tabelas mudam em 01/01/2027 [confirmar] |
| Parte da verba ampla que já é remarketing natural | **≥ 25%** numa conta de especialista (2024) | Jon Loomer [ESP] https://www.jonloomer.com/qvt/is-remarketing-still-relevant/ |
| Casamento (match) de lista de clientes | **20% a 70%** (relato, não medição) | Jon Loomer [ESP] https://www.jonloomer.com/existing-customers-exclusion-for-meta-ads/ |
| Retenção máxima de público de site | 180 dias (tabela da API) / 365 (FAQ da mesma página) / 730 para compra (especialista) | [OF] https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences · [ESP] https://www.jonloomer.com/audience-segments-4/ |
| Tamanho mínimo de público para entregar | **sem número oficial aberto**: a doc diz só "a certain size" e a API marca o público como "smaller than it should be" (status 300) | [OF] https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/custom-audience |
| Frequência para remarketing pequeno | 1–2 impressões/dia (sugestão de especialista; padrão do Alcance é 2/semana) | Jon Loomer, 01/10/2025 [ESP] https://pubcast.jonloomer.com/when-does-remarketing-actually-make-sense/ |
| Gasto mundial com retargeting de app | US$40,3 bi, **+51%** no ano; CPI +26% | AppsFlyer, 08/12/2026 [OF da AppsFlyer] https://www.appsflyer.com/company/newsroom/pr/app-ad-spend-chatgpt/ |
| Lift test da Meta | acesso limitado; ≥ 100 conversões (teste + controle) para detalhar | [OF] https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lift-studies |
| Pessoas por grupo para enxergar diferença de recuperação num holdout caseiro (95% de confiança, 80% de poder) | 5%→10%: **~434 por grupo** · 5%→8%: **~1.059** · 10%→20%: **~199** · 10%→15%: **~686** | [MAT] teste de duas proporções; script no fim |

**Leitura dos números:** com ~70% de abandono, o público "IC sem compra" é grande em proporção, mas pequeno em pessoas quando a verba é pequena. E para provar que um remarketing **causou** venda com pouca verba, você precisa de centenas de pessoas em cada grupo; em semanas de pouco volume isso leva **mais de um mês**. Conclusão prática: com o caixa de hoje, remarketing pago se decide por **teto de custo e pela UTMify**, não por "lift provado".

## 4. Erros comuns

1. **Rodar o front para quem já comprou.** Gasto sem venda possível e comentário confuso no anúncio ("já comprei"). Produto de compra única deve excluir compradores [ESP].
2. **Excluir só pelo pixel.** Público de site tem furos (privacidade, navegador, 180 dias). Sem a lista do checkout junto, parte dos compradores continua vendo [ESP].
3. **Adicionar exclusão em conjunto que está rodando e vendendo** sem pensar no aprendizado: mexer no público costuma contar como edição significativa e reabrir o aprendizado [confirmar na Central de Ajuda; não abriu aqui]. Na ABO 1-2-1 dos Corretores isso só entra **em conjunto novo** ou com OK do Léo.
4. **Remarketing com Advantage custom audience/Advantage+ audience ligado.** O conjunto "de remarketing" vira prospecção e o número fica misturado [ESP].
5. **Julgar remarketing pelo ROAS do Gerenciador.** Ele assume vendas que iam acontecer de qualquer jeito; sempre parece o melhor conjunto [ESP]. A casa decide pela UTMify (NÚCLEO §1).
6. **Público pequeno + frequência sem teto.** As mesmas 200 pessoas vendo o anúncio 10 vezes: custo sobe, comentário negativo, nada de venda extra.
7. **Urgência falsa no remarketing** ("só hoje", contador, "últimas vagas"). Proibido pela casa (sem Black Friday/urgência falsa) e risco de reprovação [CASA].
8. **Remarketing pago antes de consertar o checkout.** Se o motivo é custo surpresa, desconfiança no pagamento ou erro (Baymard), o anúncio traz a pessoa de volta pro mesmo buraco.
9. **Contar a venda duas vezes.** Venda recuperada por e-mail/WhatsApp e "atribuída" também ao anúncio de remarketing. Sem UTM separada, ninguém sabe quem recuperou.
10. **Propor recuperação de Pix por conta própria.** Está **cancelada pelo Léo (09/12)** porque custa dinheiro que ele não quer gastar agora; não propor nem listar sem ele pedir [CASA, decisoes.md].

## 5. Como aplicamos aqui (regras práticas)

> Pergunta-filtro: **isso aproxima a gente do lucro diário?** Exclusão de compradores: sim, custo quase zero. Remarketing pago separado: hoje, quase sempre não (caixa curto, Advantage+ já cobre). Recuperação fora da Meta: só quando o Léo pedir.

1. **Montar (sem ligar nada) o público "Compradores Mapa"** no pacote para o Léo: (a) público de site do evento Purchase do pixel dos Corretores, 180 dias; (b) lista de clientes exportada da Kavoo (e-mail e telefone), subida como lista e **atualizada toda semana**. Os dois juntos, porque um tapa o furo do outro. Quem sobe é o Léo, na conta da Ana Paula (Dolphin) [CASA].
2. **Exclusão só em conjunto novo.** Os conjuntos da ABO 1-2-1 que estão vendendo **não recebem exclusão no meio do caminho** sem OK do Léo (reabre aprendizado). Todo conjunto **novo** dos Corretores passa a nascer com "Compradores Mapa" excluído: item novo do checklist do pacote.
3. **Definir os segmentos de público da conta** (Configurações de anúncio): "Clientes existentes" = os dois públicos da regra 1; "Público engajado" = IC 30 dias + visitantes da página 30 dias. É configuração da conta, não muda entrega por si só: vai como proposta ao Léo, porque é a conta da Ana Paula.
4. **Primeiro medir o remarketing que já acontece, de graça.** Com os segmentos definidos, ler no detalhamento por segmento (7 dias fechados) quanto do gasto e das vendas vem de "engajado". Isso responde se precisamos de remarketing pago antes de gastar um real com ele.
5. **Remarketing pago separado só se passar nos 4 portões:** (a) checkout testado ponta a ponta (NÚCLEO); (b) público "IC 7 dias sem compra" (IC 7d, excluindo compradores) aparece como utilizável no Gerenciador (sem aviso de "pequeno demais"); (c) o detalhamento da regra 4 mostra que o amplo **não** está cobrindo os engajados; (d) verba sai do teste, nunca dos 3 vencedores (resolução 053). Faltou um portão → não propõe.
6. **Formato, se passar:** 1 conjunto ABO, público original (IC 7d menos compradores), **Advantage custom audience/Advantage+ audience desligado**, posicionamento manual sem WhatsApp Status, 1–2 criativos que **respondem objeção real** (preço total claro com order bumps opcionais visíveis, pagamento seguro, o que a pessoa recebe), **sem urgência falsa**. Janela curta: 7 dias depois do IC [hipótese CASA, sem fonte; revisar com dado].
7. **Teto de frequência e de verba.** Frequência acima de ~2 por dia no público de remarketing → reduzir verba ou pausar. Verba diária do remarketing **≤ 10% da verba de teste** [CASA, proposta] até provar.
8. **Régua de corte do remarketing = a mesma da aula de 09/12**, contada só com vendas que a UTMify marca com `utm_campaign` de remarketing (ex.: `RMK-IC7`): gasto ≥ (vendas + 2) × CPA de equilíbrio → pausa. O CPA "bonito" do Gerenciador não conta.
9. **Incrementalidade com pouca verba = semanas alternadas, só se houver volume.** Liga o remarketing numa semana, desliga na outra (mesmo dia da semana), compara a % de "IC que virou compra em 7 dias" na UTMify. Só vale como prova com **≥ ~430 ICs sem compra por semana** para ver 5%→10% [MAT]; abaixo disso, o resultado é **pista**, e a decisão fica pela regra 8. Lift test da Meta não é para nós agora (acesso limitado) [OF].
10. **Recuperação fora da Meta (e-mail/WhatsApp de carrinho e Pix pendente): cancelada desde 09/12.** Só quando o Léo pedir. Quando pedir, a ordem é: (1) ver o que a Kavoo já faz de recuperação nativa e quanto custa (conferir no painel; não assumir); (2) e-mail antes de WhatsApp (custo por mensagem perto de zero); (3) WhatsApp só com opt-in da pessoa e sabendo que lembrete de carrinho tende a ser categoria **marketing** (≈ US$0,0625/msg) e não utilidade [confirmar a categoria na política oficial]; (4) UTM própria (`utm_source=recuperacao`) para não somar com o anúncio.
11. **MinhaMoto (pausado/no mínimo pelo caixa):** quando voltar, excluir de toda aquisição quem **já iniciou teste ou assina** (evento de app/lista), e o remarketing de "instalou e não iniciou o teste" é campanha de app com OK do Léo. Peça de remarketing segue a oferta vigente: **"7 dias" sai no dia em que a 1.0.9 chegar à loja** (3 dias; prazo em peça só com OK do Léo) [CASA, D-20261217-produto-3].
12. **Leitura e registro:** toda proposta de remarketing/exclusão traz a linha fixa do NÚCLEO §2.5 + "% do gasto em público engajado (detalhamento)" + grau (provado/provável/pista). Valor em R$ só no privado (`carnucci-dados`); aqui, % e múltiplos do CPA de equilíbrio.

**Linha de pacote pronta (para o Léo conferir):** "Conjunto novo Corretores: excluir público 'Compradores Mapa' (pixel Purchase 180d + lista Kavoo de <data>); Advantage+ audience conforme estrutura aprovada; sem WhatsApp Status; compartilhar orçamento desligado; checkout testado em <data>."

## 6. Fontes

**Oficiais**
- [OF] Advantage+ audience, travas não expansíveis (exclusão de público personalizado): https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience
- [OF] Advantage+ campaigns (fim do teto de clientes existentes; como replicar com dois conjuntos): https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns
- [OF] Públicos personalizados de site (retenção, exclusão, tamanho mínimo sem número): https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences
- [OF] Públicos personalizados (guia e referência; status "smaller than it should be"): https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/custom-audiences · https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/custom-audience
- [OF] Estudos de lift (holdout teste/controle, acesso limitado, 100 conversões): https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lift-studies
- [OF*] Meta Advertising Week 2026 (Customer Lifecycle Strategy para todos): https://about.fb.com/br/news/2026/10/advertising-week-new-york-2026-novas-capacidades-de-ia-para-guiar-campanhas-e-alcancar-clientes/
- [OF*] Preços do WhatsApp Business: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- [OF*] Meta Engineering, Long Memory Search (04/12/2026): https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/
- [OF da AppsFlyer] Relatório de gasto com app, 08/12/2026: https://www.appsflyer.com/company/newsroom/pr/app-ad-spend-chatgpt/

**Especialistas e estudos**
- Jon Loomer, remarketing ainda vale? (25%+ da verba ampla já é remarketing): https://www.jonloomer.com/qvt/is-remarketing-still-relevant/
- Jon Loomer, como faço remarketing agora (micro remarketing, Advantage custom audience desligado): https://www.jonloomer.com/qvt/how-i-approach-remarketing-now/
- Jon Loomer, quando remarketing faz sentido (low ticket → high ticket, 1–2/dia): https://pubcast.jonloomer.com/when-does-remarketing-actually-make-sense/
- Jon Loomer, 3 furos da exclusão de clientes (match 20–70%): https://www.jonloomer.com/existing-customers-exclusion-for-meta-ads/
- Jon Loomer, exclusões (modificado 03/11/2026): https://www.jonloomer.com/targeting-7/
- Jon Loomer, definir clientes existentes (segmentos): https://www.jonloomer.com/audience-segments-4/
- Jon Loomer, Customer Lifecycle Strategy (02/04/2026): https://www.jonloomer.com/customer-lifecycle-strategy/
- Jon Loomer, fim do teto de clientes existentes: https://www.jonloomer.com/qvt/no-more-existing-customer-budget-cap/
- Jon Loomer, atribuição incremental: https://www.jonloomer.com/qvt/new-incremental-attribution-details/
- Haus, atribuição incremental x padrão (16/07/2026): https://haus.io/blog/is-metas-incremental-attribution-outperforming-standard-attribution-what-the-data-shows
- Baymard, abandono de checkout (28/10/2026): https://baymard.com/lists/cart-abandonment-rate
- Klaviyo, benchmarks de carrinho abandonado (02/10/2026): https://www.klaviyo.com/marketing-resources/abandoned-cart-benchmarks
- VTEX Notícias, abandono no checkout brasileiro (03/10/2026): https://www.vtex.com/pt-br/noticias/abandono-de-checkout-o-gargalo-da-conversao
- Common Thread, públicos só de exclusão (12/08/2026; sem link oficial, [confirmar]): https://commonthreadco.com/blogs/coachs-corner/meta-exclusion-only-audiences-ecommerce-2026

**Casa**
- `agencia/memoria/decisoes.md` (09/12: recuperação de Pix cancelada; 17/12: oferta de 3 dias; 07/12: ABO 1-2-1 e caixa) · NÚCLEO de Tráfego · aula de 09/12 (régua de corte) · aula de 30/11 (um remetente de compra).

**Script [MAT] (tamanho de grupo do holdout caseiro)**
```python
from math import sqrt
def n(p1, p2, za=1.96, zb=0.8416):  # 95% de confiança, 80% de poder, bicaudal
    pb = (p1 + p2) / 2
    return ((za*sqrt(2*pb*(1-pb)) + zb*sqrt(p1*(1-p1) + p2*(1-p2)))**2) / (p2 - p1)**2
for a, b in [(0.05, 0.08), (0.05, 0.10), (0.10, 0.15), (0.10, 0.20)]:
    print(a, b, round(n(a, b)))   # 1059, 434, 686, 199
```
