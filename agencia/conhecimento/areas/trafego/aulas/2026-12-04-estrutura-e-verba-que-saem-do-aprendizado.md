# Aula de 04/12/2026 · Estrutura e verba que saem do aprendizado

Para: Pablo Escobar (Tráfego). Professor-chefe, treino diário. Tema escolhido pelo Protocolo Recuperação Financeira: a hipótese nº 1 do diagnóstico de 02/12 é **verba picada demais** (ABO 1-2-1, nenhum conjunto saindo do aprendizado). A estrutura nova dos Corretores está no ar desde 03/12 e o MinhaMoto religa ~05/12 com BM e pixel novos. Esta aula diz como montar e mexer nessas campanhas sem jogar fora o aprendizado.

Aprofunda o FUNDAMENTOS §3 (estrutura) e §7 (corte e escala) e a aula de 25/11 §3–§4 (conta dos conjuntos, verba por criativo). O que já está lá não se repete aqui, só se aponta.

Legenda das fontes: **[OF]** oficial lido nesta rodada · **[OF*]** oficial citado por fonte séria, não aberto aqui (confirmar no navegador) · **[ESP]** especialista ou agência (pista, não regra) · **[CASA]** decisão ou dado da Carnucci.

---

## 0. Em 6 linhas
1. Um conjunto sai do aprendizado com **~50 eventos de otimização em 7 dias** depois da última edição significativa. Isso vem do evento que **a Meta conta**, não da UTMify.
2. **Verba diária mínima pra sair do aprendizado ≈ 7 × o custo por evento** (50 ÷ 7). Abaixo disso o conjunto fica em "Aprendizado limitado" e paga caro (a Meta fala em ~28% a mais por compra).
3. **Consolidar** = menos conjuntos, cada um com verba ≥ 7× o custo por evento. Teto: verba semanal ÷ (custo × 50).
4. **Campanha de teste não precisa sair do aprendizado**; a de escala precisa. São duas réguas diferentes.
5. **Escala vertical** em degraus de 20–30%, agrupando edições; **horizontal** (duplicar) começa aprendizado do zero e é exceção.
6. **Contingência** se monta antes, com dataset que não mora na BM que anuncia; usar conta reserva depois de punição é **evasão** e derruba tudo.

---

## 1. O que é o aprendizado (e o que reinicia)
- **Regra:** ~50 eventos de otimização em 7 dias desde a última edição significativa. Conta o evento escolhido: conjunto otimizando compra conta compra; otimizando IC conta IC [OF*] (Central de Ajuda "About the learning phase", https://www.facebook.com/business/help/112167992830700, via PPC Land https://ppc.land/learning-phase/).
- **Abaixo de ~50/semana o custo sobe:** conjuntos com menos de ~50 conversões por semana tiveram custo por compra ~28% maior na análise da própria Meta (sem método publicado) [OF*] ("Peak Season 2026", Meta for Business, 21/10/2026, via https://ppc.land/meta-says-ad-sets-under-50-weekly-conversions-cost-28-more-per-purchase/).
- **Edições que reiniciam:** público, posicionamento, evento de otimização, estratégia de lance, **anúncio novo no conjunto**, pausa de 7 dias ou mais, mudança **grande** de verba ou lance [OF*] (mesmas fontes). A Meta nunca publicou o que é "grande".
- **Nuances que o top 1% usa:**
  - Um anúncio novo num conjunto grande (22 anúncios) não reiniciou no teste do Jon Loomer; a regra oficial diz que reinicia. Na dúvida, anúncio novo vai pra campanha de teste, não pra de escala [ESP] (https://www.jonloomer.com/qvt/new-ads-learning-phase/).
  - "Aprendizado" é um rótulo de instabilidade, não uma prisão: o algoritmo aprende sempre. Não deixar de fazer mudança necessária por medo do rótulo, mas não mexer todo dia [ESP] (Loomer, pubcast 15/10/2025, https://pubcast.jonloomer.com/the-learning-phase-is-just-a-label/).
  - A Meta pede pra **agrupar mudanças** ("uma fase de aprendizado no lugar de várias") e avisa que cada edição custa duas vezes: o reinício e os dias rodando no esquema velho [OF*] (Peak Season 2026, via PPC Land).
  - Em 29/04/2026 a Meta avisou quem usa agente de IA no Gerenciador: agente que edita toda hora reinicia o aprendizado sem parar [OF*] (via https://ppc.land/learning-phase/). Vale pra nós: o robô do motor só recomenda; mudança é em lote, com OK do Léo.

## 2. Consolidação: CBO (Advantage campaign budget) x ABO
| | CBO / orçamento de campanha | ABO / orçamento no conjunto |
|---|---|---|
| Quem decide a verba | a Meta, em tempo real, entre conjuntos (e entre anúncios dentro do conjunto) [OF] | você, por conjunto |
| Garantia por conjunto | **nenhuma**: mínimo/máximo por conjunto é "melhor esforço" [OF] | sim, salvo se o compartilhamento de até 20% estiver ligado [OF] |
| Bom pra | **escalar** o que já vende; juntar sinal num lugar | **testar** com verba igual; evento barato em que cada conjunto aprende sozinho |
| Risco | concentra 80–95% da verba em 1–3 anúncios; criativo novo pode não gastar [ESP] | picar a verba e nenhum conjunto chegar a 50 |
- Fontes [OF]: Advantage campaign budget https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/advantage-campaign-budget · compartilhamento de orçamento (ABO) https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing · concentração [ESP] RevenueCat (aula de 25/11 §4).
- **Detalhes oficiais que pegam gente boa:**
  - Em CBO com lance automático, **todos os conjuntos têm o mesmo evento de otimização e ele não se edita** depois que os anúncios rodam. Evento errado = campanha nova [OF].
  - Em ABO, desde a v24 da API é obrigatório dizer se o **compartilhamento de até 20%** entre conjuntos está ligado; dá pra desligar com a campanha rodando, não pra ligar [OF].
  - Orçamento diário é **média**: num dia bom gasta até 25% a mais (doc oficial) [OF] (https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md); especialista relata até 75% com teto semanal de 7× o diário [ESP] (https://www.jonloomer.com/qvt/increased-budget-flexibility/). Dia "estourado" não é motivo pra mexer.
- **Por que consolidar dá dinheiro:** o caso típico citado pela imprensa: 3 conjuntos pequenos fundidos num só com a mesma verba total subiram o ROAS de 1,8 pra 3,2 [ESP, caso isolado] (via https://ppc.land/learning-phase/). Na casa, o Perfect Class de março rodava **5–10× mais verba por criativo** do que os testes de novembro dos Corretores [CASA] (carnucci-dados/metas/PLANO-1000.md, diagnóstico 02/12).

## 3. Verba mínima: a conta de 50, por conjunto e por criativo
**Conta 1 · verba que sai do aprendizado (por conjunto):**
- Verba semanal do conjunto ≥ 50 × custo por evento → **verba diária ≥ ~7 × custo por evento**.
- Exemplo em %: se o custo por compra é o dobro da verba diária do conjunto (o desenho dos Corretores em novembro: conjunto com ~metade do custo de uma venda por dia), o conjunto junta ~0,5 venda/dia = **~7% das 50 por semana**. Nunca sai do aprendizado [CASA] (NOTAS 02/12, privado).

**Conta 2 · quantos conjuntos cabem (já na aula de 25/11):** verba semanal ÷ (custo × 50) = máximo de conjuntos [OF*]. Deu menos que o número de campanhas no ar? Ou junta, ou aceita que só a escala sai do aprendizado.

**Conta 3 · verba por criativo antes de julgar (já na aula de 25/11 §4):** 2–3× o custo alvo por criativo, nada antes de ~4 dias, salvo corte por gasto [ESP]. É a régua do **teste**, que não depende de sair do aprendizado.

**Quando a conta de 50 não fecha nem consolidando:** subir pra um evento mais cedo e mais barato (escada de evento: compra → IC; teste iniciado → IC) e voltar ao evento caro quando o volume deixar (FUNDAMENTOS §4). O preço disso: o algoritmo otimiza o evento barato, que pode não virar dinheiro (por isso a régua de negócio continua sendo o evento caro).

## 4. Escala vertical (subir verba) sem resetar
- **Degrau:** +15–30% por vez; no máximo 2 mudanças por semana; só depois de ≥3 dias estáveis; acima de +50% o risco de reiniciar é alto [ESP] (TheOptimizer, 30/04/2026, https://theoptimizer.io/blog/vertical-vs-horizontal-scaling-on-meta-ads-when-to-use-each-and-how-to-automate-both). A casa usa **+20–30% a cada 2 dias** [CASA] (decisoes.md 02/12) e a automação no máximo ±20% por vez [CASA] (decisoes.md 30/11).
- **Teto dado pela própria Meta:** o Gerenciador às vezes mostra "dá pra subir o diário até X sem voltar ao aprendizado" (exemplo visto: +79% em orçamento de campanha). Usar como **teto**, nunca como alvo [ESP] (https://www.jonloomer.com/updates-to-meta-ads-budgeting/). Conjunto que a Meta classifica como de alto desempenho aguenta degrau maior [ESP] (Loomer, pubcast 15/10/2025).
- **Agrupar:** desligar perdedor + subir verba **na mesma janela**, uma vez, em vez de três mexidas em três dias [OF*].
- **Freio escrito antes:** se o custo por venda subir ≥30% em 3 dias depois de um degrau, volta um degrau (−20%) em vez de pausar [ESP] (TheOptimizer). Sinal de que a vertical travou: cada degrau novo piora o custo mais que o anterior.
- **O que não fazer na campanha de escala:** colocar anúncio novo (vai pro teste), trocar público/posicionamento, pausar e religar, dobrar verba de uma vez.

## 5. Escala horizontal (duplicar) e quando ela vale
- **Duplicar = aprendizado do zero** no conjunto novo (é conjunto novo). Ganha: verba nova sem mexer no que funciona. Perde: os dias de aprendizado e, se não usar "publicação existente", as curtidas e comentários [CASA] (decisoes.md 02/12).
- **Quando usar:** a vertical travou (cada degrau piora o custo), ou o custo começa a subir por fadiga e você quer outro público/ângulo sem tocar no original [ESP] (TheOptimizer). Clone começa com a **verba do original, não inflada**; 2 clones por vez, 3–5 no total é o comum; sobreposição entre clones quase não pesa abaixo de ~10 clones (olhar o CPM) [ESP].
- **Entre contas:** especialista recomenda duplicar em outra conta como **divisão de risco** a partir de ~US$50 mil/mês numa oferta [ESP]. Pra nós o motivo não é escala, é proteção (§6).
- **Na casa:** "vencedor não migra de campanha; escala onde está" [CASA] (decisoes.md 02/12). Então horizontal aqui é exceção, só com OK do Léo, e de preferência como espelho de contingência (§6), não como tática de escala diária.

## 6. Duplicação de contingência em 2ª conta/BM
**Por que:** a lição mais cara da casa. O Perfect Class perdeu a BM e o pixel junto, porque o pixel era da BM que caiu; nunca voltou ao mesmo nível [CASA] (LICOES 25/11).

**Como o top 1% monta (antes de escalar, nunca depois de cair):**
1. **Dataset (pixel) mora numa BM "cofre" que não anuncia** e é compartilhado com a BM de anúncios com permissão de anunciar. Quem é dono continua dono; só ele desfaz o compartilhamento. Permissões possíveis: ANALYZE, UPLOAD, ADVERTISE (EDIT só com liberação da Meta) [OF] (https://developers.facebook.com/docs/business-management-apis/business-asset-management/guides/business-pixel-sharing). Na casa, a Matriz já guarda pixels e páginas e não anuncia [CASA] (decisoes.md 28/11), o que é o desenho certo, **se** o pixel dos Corretores for de fato da Matriz e só compartilhado com a conta da Ana Paula (a conferir).
2. **2ª conta de anúncio (idealmente em 2ª BM de anúncios)** com o mesmo dataset compartilhado e um **espelho da campanha de escala**: mesmos criativos, como "publicação existente", pausado ou com verba mínima. O aprendizado do conjunto não viaja; o histórico de eventos do dataset fica com o dataset, que não caiu junto (inferência a partir do modelo de compartilhamento; confirmar com o Turing).
3. **CAPI pelo servidor** além do pixel, pra o sinal não depender do navegador (FUNDAMENTOS §4).
4. **Espelho limpo:** nada que foi reprovado entra na conta reserva.

**O limite que não se cruza (política):** criar ou usar ativo novo **depois** que a Meta restringiu ativos por violação, ou rodar o mesmo anúncio violador em vários ativos, é **evasão de fiscalização**; a punição pode chegar ao perfil e à BM, sem recurso [OF*] (https://transparency.meta.com/policies/ad-standards/business-assets/evading-enforcement, resumo em https://www.jonloomer.com/qvt/circumventing-systems-and-evading-enforcement/). Contingência legítima = montada antes, com uso real, anúncio dentro da política. Conta caiu por política: **recurso primeiro** e corrigir a causa; a reserva só roda o que é limpo.

**Espelho pausado x aquecido:** pausado não gasta mas a conta nova não tem histórico de gasto nenhum; aquecido (verba mínima rodando) cria histórico de conta e de pagamento, mas divide sinal. Pra nós: decisão do Léo (é verba e é conta).

## 7. Números de referência
| Número | Valor | Fonte |
|---|---|---|
| Eventos pra sair do aprendizado | ~50 em 7 dias desde a última edição significativa | [OF*] Central de Ajuda, via ppc.land/learning-phase |
| Custo com menos de 50/semana | ~28% maior por compra (método não publicado) | [OF*] Meta, 21/10/2026, via PPC Land |
| Verba diária mínima por conjunto | ≈ 7 × custo por evento (50 ÷ 7) | conta derivada da regra acima |
| Teto de conjuntos | verba semanal ÷ (custo × 50) | [OF*] Meta, 21/10/2026 |
| Mínimo/máximo por conjunto em CBO | melhor esforço, sem garantia | [OF] Marketing API |
| Compartilhamento em ABO | até 20% da verba diária do conjunto | [OF] Marketing API |
| Estouro do diário num dia | até 25% (oficial) · até 75% com teto semanal 7× (relato) | [OF] budgets · [ESP] Loomer |
| Degrau de escala | +15–30%, ≤2 por semana, ≥3 dias estáveis; >50% arrisca reinício | [ESP] TheOptimizer, 30/04/2026 |
| Clones | 2 por vez, 3–5 no total; sobreposição irrelevante <10 | [ESP] TheOptimizer |
| Duplicar entre contas por escala | a partir de ~US$50 mil/mês por oferta | [ESP] TheOptimizer |
| TikTok | ~50 conversões como sinal de saída do aprendizado | FUNDAMENTOS §8 (Help Center TikTok) |
| Relatos não confirmados | 25 compras no Advantage+ de vendas; 10 eventos (2024) | pista, ppc.land/learning-phase |

## 8. Erros comuns
1. **Picar a verba** em muitos conjuntos abaixo de 7× o custo por evento (nosso novembro).
2. Contar os 50 pela **UTMify** em vez de pelo evento que a Meta recebe (o algoritmo aprende com o que ele vê). O inverso também é erro: decidir lucro pela Meta.
3. Colocar anúncio novo, trocar público ou mexer na verba da campanha de **escala** todo dia.
4. Dobrar a verba do vencedor de uma vez; ou subir verba sem cortar o perdedor junto (duas mexidas).
5. Ligar campanha com o **destino quebrado** (checkout fora, link errado): gasta sem evento e os dias de aprendizado se perdem.
6. Esperar que a campanha de **teste** saia do aprendizado e julgar criativo pelo rótulo "Aprendizado limitado".
7. Ler criativo sem gasto em CBO como perdedor provado (CBO não garante verba por anúncio).
8. Escolher o evento errado em CBO e tentar consertar editando (não edita: é campanha nova).
9. Duplicar como tática diária e espalhar o sinal de novo; ou duplicar **depois** de uma restrição (evasão).
10. Pixel morando na BM que anuncia: caiu a BM, caiu o histórico.

## 9. Como aplicamos aqui (regras práticas)
> Tudo abaixo é **proposta pro Léo**: o Escobar só pausa o que queima; verba, criação e edição são do Léo, na conta da Ana Paula (Dolphin). Valores em R$ e o custo alvo ficam no privado.

### A. Corretores · ESCALA CBO 1-1-3 (AP-4, DD10, AP-1)
1. **Verba da escala dimensionada pra passar de 50 compras/semana pela contagem da Meta** (≈ 7× o custo por compra que a Meta mostra, por dia). Lembrar: a Meta contou ~40% mais compras que a UTMify na semana de 29/11; pra aprendizado vale a conta da Meta, pra lucro vale a UTMify [CASA] (NOTAS 02/12).
2. **Não mexer nos 3 primeiros dias.** A contagem começou de fato em 04/12 (03/12 perdido com o checkout fora), então a 1ª leitura de mexer é no fim do dia 06/12, contra a linha de base de novembro [CASA] (CEREBRO; NOTAS 02–03/12).
3. **Escala:** +20–30% a cada 2 dias, numa mexida só que também desliga o perdedor. Se o Gerenciador mostrar "sobe até X sem voltar ao aprendizado", o degrau não passa de X. Freio: custo por venda (UTMify) +30% em 3 dias depois do degrau → propor voltar um degrau.
4. **Nada de anúncio novo na escala.** Criativo novo entra pelo TESTE.
5. **Funil antes de culpar a estrutura:** a linha de base diz CTR bom (2,2%) e clique→checkout baixo (13%). Se a escala sair do aprendizado e o custo não cair, o gargalo é página/oferta, não verba [CASA] (NOTAS 02/12).

### B. Corretores · TESTE A e TESTE B, CBO 1-1-5
1. **Não precisa sair do aprendizado** (a conta de 50 provavelmente não fecha com a verba de teste); a régua é por criativo: corte por gasto sem venda e vencedor pela regra do privado (PLANO-1000).
2. **Criativo sem gasto em 2–3 dias:** trocar por outro novo, não "dar mais tempo" e não chamar de perdedor provado (CBO não garante verba por anúncio).
3. **Vencedor escala onde está** (Léo, 02/12): desliga os perdedores do mesmo teste e sobe a verba daquele teste nos degraus do item A3. Na prática o teste vira escala; abre-se um TESTE novo pros próximos 5.
4. **Conta dos conjuntos toda semana:** verba semanal total ÷ (custo × 50). Se a escala não estiver passando de 50/semana, a verba do teste é a primeira candidata a ser concentrada na escala (proposta ao Léo).

### C. MinhaMoto · religamento (~05/12): pixel novo, ABO 1-1-1, iOS + Android
1. **Pixel/dataset novo = zero histórico.** Os primeiros dias são mais caros e instáveis; não comparar custo por IC com o pixel antigo nos 3 primeiros dias.
2. **Antes de ligar, portões de sinal refeitos do zero** (nada herda do dataset antigo): IC da landing chegando, StartTrial e compra chegando do AppsFlyer **no dataset novo** e de um remetente só (D-20261203-trafego-1), checkout/loja testado ponta a ponta em iPhone e Android (regra de 03/12).
3. **ABO 1-1-1 com "compartilhar orçamento entre conjuntos" desligado** (até 20% vazaria pro criativo preferido e a leitura dos 5 ficaria torta). Item novo do checklist do pacote.
4. **Sair do aprendizado no IC não prova nada:** IC é barato e cada conjunto passa de 50/semana com pouca verba. A régua é a do Conselho de 03/12: custo por teste iniciado **só pausa**, e só depois de 10.000 impressões; manter/escalar exige teste→pago por criativo com coorte de 7 dias.
5. **iOS e Android juntos** (Léo, 03/12): o conjunto mira os dois; leitura separada por plataforma no AppsFlyer e no detalhamento por dispositivo; conferir "outros dispositivos" (NOVIDADES 04/11).
6. **Passar a otimizar por teste iniciado** (quando os portões fecharem e o Léo der OK): teste iniciado é bem mais raro que IC, então **5 conjuntos em ABO não chegam a 50 cada**. Consolidar em **1 conjunto (ou CBO 1-1-N) com os 2–3 melhores criativos**, verba semanal ≥ 50 × custo por teste iniciado. Atenção: StartTrial é evento do **app**; otimizar por ele pede campanha de app (Promoção do app) ou o evento disponível no dataset que a campanha usa [confirmar no oficial com o Turing antes de propor].
7. **Futuro:** a janela de 28 dias na otimização por valor (Android, 02/12) é a que enxerga a 1ª cobrança depois do teste de 7 dias. Só quando houver campanha de app com compra limpa (NOVIDADES 04/12).

### D. Contingência (antes da Fase 2 do Protocolo, 15/12)
1. Conferir (leitura, sem mexer) **de qual BM é dono o pixel dos Corretores** e com quem está compartilhado. Se for da BM que anuncia, levar ao Léo.
2. **Espelho da ESCALA** numa 2ª conta de anúncio com o mesmo dataset compartilhado, como publicação existente, pausado (ou aquecido, decisão do Léo). A BM só de anúncios foi **adiada pelo Léo em 18/11**: abrir de novo é decisão dele, não do Tráfego.
3. Nada reprovado entra no espelho; conta caída por política = recurso primeiro, nunca "subir na outra".

### E. Linha fixa em toda proposta de estrutura
"Evento de otimização · custo por evento (privado) · verba semanal do conjunto · eventos esperados/semana em % de 50 · campanha é de teste (não precisa sair) ou de escala (precisa sair)". Proposta sem essa linha volta.
