# Aula de 07/12/2026 · Avaliações que viram nota

Para: Jeff Bezos (Lojas) e Ted Lasso (respostas às avaliações), com cópia útil pro Stark (app) e pro Turing (coleta). Professor-chefe, treino diário.
Por que importa agora (Protocolo Recuperação Financeira): a loja é a última etapa do caminho anúncio → landing → loja. Cada visita que chega pela verba paga vê a nota antes do botão "Obter/Instalar". Com base pequena de avaliações, **uma** 1★ sem resposta pesa muito na média e na primeira impressão. E a casa já perdeu uma: um 1★ do Play ("não conecta após o login") saiu da janela da API sem resposta, e há um 3★ do iOS com rascunho esperando OK do Léo.

Aprofunda o FUNDAMENTOS §3 (avaliações) e §6 (voz do cliente). O que já está lá não se repete aqui, só se aponta.

Legenda das fontes: **[OF]** oficial lido nesta rodada (07/12/2026) · **[OF*]** oficial citado por terceiro ou não aberto aqui (confirmar antes de virar regra dura) · **[ESP]** especialista ou fornecedor (vende ferramenta; caso de cliente é vitrine, não média) · **[CASA]** decisão ou dado da Carnucci.

---

## 0. Em 6 linhas
1. **A nota é por país nas duas lojas.** Pra nós só importa a nota do Brasil. Apple: média por país, que pode ser zerada a cada versão nova (não vale a pena com base pequena). Google: média que pesa mais as avaliações recentes, por país e por tipo de aparelho.
2. **Pedido dentro do app só pela API oficial** (Apple: `requestReview`, até 3 vezes por usuário em 365 dias; Google: In-App Review API, cota escondida). Nada de "Gostou do app?" antes, nada de botão que chama a API, nada de prêmio.
3. **Momento certo = logo depois de uma vitória** (serviço registrado com sucesso), nunca no primeiro uso, no onboarding, no paywall ou depois de erro.
4. **Responder muda nota:** o Google diz que responder uma avaliação negativa sobe aquela nota em **+0,7 estrela em média**; a Apple e o Google avisam o usuário da resposta e ele pode editar. Resposta curta, sobre o problema dele, **sem pedir nota maior** (o Google proíbe).
5. **1★ de bug é demanda, não só resposta:** vira tarefa pro Stark; quando a correção sai, a resposta é editada dizendo "a versão X corrige". A loja avisa o usuário.
6. **Histórico é nosso:** a API do Play só entrega os últimos 7 dias; o histórico completo vem do relatório mensal no Google Cloud Storage e, na Apple, da API `customerReviews`. Sem histórico guardado, "a nota subiu" não se prova.

---

## 1. Como a nota é calculada e mostrada
| | **Apple App Store** | **Google Play** |
|---|---|---|
| Unidade | Uma nota por país/região. O país da avaliação é onde a pessoa comprou (baixou) o app pela primeira vez [OF] (https://developer.apple.com/help/app-store-connect/monitor-ratings-and-reviews/ratings-and-reviews-overview) | Nota por país registrado do usuário desde nov/2021; por tipo de aparelho (tablet, Chrome OS, relógio, carro) desde 2022 [OF] (https://android-developers.googleblog.com/2021/08/making-ratings-and-reviews-better-for.html) |
| Peso | Média das notas desde o último reset (a Apple não publica peso por data) [OF] | "Calculada com base nas suas avaliações mais recentes", com peso maior pras novas, pra refletir as últimas atualizações [OF] (https://support.google.com/googleplay/android-developer/answer/138230) |
| Atraso | Não informado | Nota nova fica retida por **cerca de 24 h** antes de entrar [OF] (mesma página) |
| Reset | Dá pra zerar a nota ao lançar versão nova; aparece o aviso "nota redefinida recentemente" até juntar avaliações suficientes da versão nova. Os textos antigos continuam na página [OF] (https://developer.apple.com/app-store/responding-to-reviews/) | Não existe |
| Mínimo pra mostrar | "Avaliações suficientes" (número não publicado) [OF] | Não publicado |
| Resumo por IA | Resumo das avaliações gerado por IA, por país, em expansão (EUA e mais 8 países de língua inglesa; Brasil ainda não) [OF] | Resumo de temas por IA no Console (só avaliações em inglês) [OF] |

**O que isso quer dizer pra nós:**
- A nota que o cliente brasileiro vê é a do Brasil. Uma avaliação de fora do Brasil não ajuda nem atrapalha a página daqui.
- No Play, **uma 1★ recente pesa mais que uma 5★ antiga**. Uma onda de 1★ depois de uma versão com bug derruba a nota rápido; uma versão boa com pedido bem feito recupera rápido.
- **Reset na Apple quase nunca vale pra app pequeno:** a própria Apple avisa que zerar "tende a deixar menos avaliações no total, o que pode desencorajar o download" [OF] (https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews). Só faz sentido se a nota estiver presa embaixo por um bug já corrigido **e** houver um pedido de avaliação funcionando pra repor rápido.

## 2. Pedido de avaliação dentro do app (o que a regra permite)
**Apple**
- Diretriz **5.6.1**: "Use a API fornecida para pedir avaliações (...) e não vamos permitir prompts de avaliação personalizados" [OF] (https://developer.apple.com/app-store/review/guidelines/, revisão de 16/10/2026).
- Diretriz **3.2.2(x)**: o app não pode obrigar a pessoa a avaliar pra liberar recurso ou conteúdo [OF]. Diretrizes 5.6.3 e introdução da seção 3: manipular avaliação (paga, com prêmio, **filtrada** ou falsa) pode tirar a conta do programa [OF]. "Filtrada" é exatamente o truque de perguntar "gostou?" e só mandar pra loja quem disse sim.
- Limite: o sistema mostra o pedido **no máximo 3 vezes por app em 365 dias** por usuário; a pessoa pode desligar os pedidos de todos os apps; o sistema decide se mostra [OF] (https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews).
- Boas práticas da Apple: pedir só depois de a pessoa mostrar engajamento (concluiu uma tarefa importante); **nunca no primeiro uso ou no onboarding**; não interromper uma tarefa; dar **pelo menos uma ou duas semanas** entre pedidos [OF] (mesma página).

**Google Play**
- In-App Review API: "o app não deve fazer nenhuma pergunta antes ou durante o cartão de avaliação, inclusive sobre opinião ('Você gosta do app?') ou previsão ('Você daria 5 estrelas?')" [OF] (https://developer.android.com/guide/playcore/in-app-review).
- Cartão mostrado como vem, sem mudar tamanho, cor, sem sobrepor nada, sem fechar por código [OF].
- **Cota com tempo**: chamar mais de uma vez num período curto ("por exemplo, menos de um mês") pode não mostrar nada; o valor exato é segredo e muda sem aviso [OF].
- **Sem botão "Avalie-nos" que chama a API:** se a cota já acabou, o botão não faz nada e parece quebrado. Pra botão fixo, mandar a pessoa pra página do app na loja [OF].
- Política "Avaliações, comentários e instalações": proibido prêmio por nota (exemplo oficial: desconto em troca de nota alta), pop-up forçado ou enganoso, e **pedir nota maior na resposta** [OF] (https://support.google.com/googleplay/android-developer/answer/9898684).

**No nosso app (Capacitor)**
- Plugin comunitário `@capacitor-community/in-app-review`: um método só, `InAppReview.requestReview()`; no Android usa a biblioteca oficial `com.google.android.play:review` (versão ajustável no `variables.gradle`); o pedido pode não aparecer, e isso é normal [ESP] (https://github.com/capacitor-community/in-app-review). Alternativa paga/mantida por empresa: `@capawesome/capacitor-app-review` [ESP] (https://capawesome.io/docs/plugins/app-review/).
- A chamada não diz se o cartão apareceu nem a nota dada (a página oficial do Google não promete retorno) [OF]. Então medir pelo Console, não pelo app.

## 3. O momento certo
- **Depois de uma vitória, com a pessoa satisfeita, sem interromper** [OF] (Apple, página de avaliações). No MinhaMoto a vitória clara é **"Registrar serviço" concluído com sucesso** (requisito aceito pelo Stark em 20/11) [CASA] (LICOES 20/11).
- **Quando não pedir:** primeira abertura; onboarding; tela de assinatura; logo depois de erro de sincronização ou login; durante o teste antes de a pessoa usar o recurso principal. A Apple avisa que pedir cedo demais aumenta a chance de avaliação negativa [OF].
- **O top 1% espera o segundo sucesso**, não o primeiro: assim pergunta a quem já voltou ao app e viu valor de novo [ESP] (prática comum em guias de ASO; sem número público confiável). Pra nós: registrar o 2º serviço ou o 1º serviço depois de 3 dias de uso.
- **Contador próprio no aparelho** (data do último pedido e versão): o sistema da Apple segura no 3º pedido do ano, mas o Google não diz a cota; o app tem que se segurar sozinho.

## 4. Responder: o que muda e quanto
**Números oficiais**
- **Google:** "Responder a uma avaliação negativa pode aumentar aquela nota em média **+0,7**" [OF] (https://play.google.com/console/about/ratings/ e https://play.google.com/console/about/reviews/). O Console tem a seção **"Avaliações atualizadas"**, que mostra como quem voltou mudou a nota, separando quem recebeu resposta de quem não recebeu [OF] (https://support.google.com/googleplay/android-developer/answer/138230).
- **Apple:** não publica número. Diz que, ao responder, o usuário é avisado e pode atualizar a avaliação; dá pra responder **qualquer avaliação, de qualquer data**; só a última versão da resposta aparece; dá pra ligar alerta por e-mail quando alguém edita uma avaliação já respondida [OF] (https://developer.apple.com/app-store/responding-to-reviews/).
- **Google:** uma resposta pública por avaliação, editável a qualquer hora; o usuário recebe push e e-mail com a resposta [OF] (https://support.google.com/googleplay/android-developer/answer/138230). Pela API, resposta tem no máximo **350 caracteres** [OF] (https://developers.google.com/android-publisher/reply-to-reviews).

**Números de mercado (com cautela)**
- AppFollow, 92,9 milhões de avaliações, jul/2025 a jul/2026: só **24%** das avaliações recebem resposta. Categoria **Automóveis e veículos** (a nossa): nota média 3,77, taxa de resposta 33%, tempo médio de resposta **139 h** (quase 6 dias) [ESP] (https://appfollow.io/blog/app-review-reply-rate-benchmarks-2026). Responder em menos de 72 h já nos põe à frente da média da categoria.
- AppFollow, jogos, 51,5 milhões de avaliações de 2025: apps que respondem têm nota média 3,61 contra 3,18 dos que não respondem (+0,42) [ESP] (https://appfollow.io/blog/gaming-reply-time-benchmarks-2026). É correlação, não prova de causa.
- O AppFollow recomenda responder em 1 a 3 horas, mas não mostra dados que sustentem isso [ESP] (https://appfollow.io/how-replies-affect-the-average-rating). Não usar como regra.

**Prioridade oficial:** a Apple manda priorizar as notas mais baixas e as que falam de problema técnico na versão atual [OF].

## 5. Modelos por estrela (base pro Ted e pros rascunhos do Léo)
Regras de todos: curto (até 350 caracteres, cabe no Play), responde o que a pessoa disse, sem dado pessoal, sem marketing, sem link estranho, **sem pedir nota maior** [OF] (Apple 5.6.1; Google 9898684). Sem "grátis", "teste", "X dias" ou preço (regra do Léo) [CASA]. Contato sempre pelo canal de suporte do app (no texto real entra o e-mail de suporte; aqui fica `<suporte>`).

- **5★:** "Valeu demais, <primeiro nome se aparecer>! Que bom que o MinhaMoto está ajudando a manter a moto em dia. Boas rodagens!" (variar; nunca colar a mesma frase em todas).
- **4★:** agradecer + perguntar o que faltou pra 5 **sem pedir a nota**: "Obrigado! Se tiver algo que faria o app ficar ainda melhor pra você, manda pra gente em `<suporte>`. A gente lê tudo."
- **3★ (só com OK do Léo):** agradecer, responder o ponto concreto, dizer o que muda ou como resolver hoje, convidar pro suporte.
- **1–2★ com bug (só com OK do Léo):** (1) desculpa sem desculpa esfarrapada; (2) o que já sabemos; (3) o que a pessoa faz agora; (4) contato. Ex.: "Sentimos muito pelo problema no login. Já estamos olhando esse erro. Enquanto isso, fecha e abre o app de novo; se continuar, escreve pra `<suporte>` com o modelo do celular que a gente resolve com você."
- **1–2★ de cobrança/assinatura (só com OK do Léo):** sem discutir; dizer como cancelar ou pedir reembolso **pela loja** (a Apple manda encaminhar problema de cobrança pro suporte dela [OF]); oferecer ajuda pelo suporte.
- **Ofensiva, spam ou fora da política:** não responder; usar "Relatar um problema" (Apple) ou sinalizar (Google) [OF].

## 6. Do 1★ de bug à correção e à nota revista
1. **Ler e classificar no mesmo dia da coleta:** bug (com versão e aparelho), cobrança, pedido de recurso, elogio (FUNDAMENTOS §6).
2. **Bug vira demanda pro Stark** com o texto da avaliação, versão do app, aparelho (o Console do Play mostra) e data.
3. **Primeira resposta rápida** (com OK do Léo): reconhece e dá o caminho de hoje. Não prometer data de correção que o Davi não confirmou.
4. **Quando a versão com a correção sair:** editar a resposta ("a versão X, já nas lojas, corrige esse erro de login; atualiza o app e conta pra gente se resolveu"). A edição avisa o usuário de novo [OF] (Google: push e e-mail; Apple: aviso + opção de atualizar).
5. **Nunca** escrever "muda sua nota" ou "dá 5 estrelas" (Google proíbe pedir nota maior na resposta [OF]). A loja já oferece a edição; o nosso trabalho é resolver o problema.
6. **Medir:** Play → "Avaliações atualizadas" (com resposta x sem); Apple → alerta de avaliação editada. Base pequena: "1 de 2 editou pra cima", nunca "50%" [CASA].

## 7. Guardar histórico (a API do Play esquece em 7 dias)
- **Play, API de respostas:** "só dá pra buscar as avaliações criadas ou alteradas na última semana" e **só as que têm texto** (nota sem comentário não aparece). Cota: 200 leituras por hora, 2000 respostas por dia [OF] (https://developers.google.com/android-publisher/reply-to-reviews). Isso confirma a suspeita da casa de 24/11 (provável ~7 dias): agora é fato oficial [CASA] (LICOES 24/11).
- **Play, relatório mensal no Google Cloud Storage:** arquivo `reviews_<pacote>_AAAAMM.csv` no bucket `pubsite_prod_rev_...`, com versão, aparelho, idioma, data de envio e de edição, nota, texto e resposta; os dados são capturados todo dia e publicados **em 3 a 7 dias**. Há também `stats/ratings/` com a nota média diária e total por país, versão e aparelho. Precisa de conta de serviço com permissão "Ver informações do app" **global** [OF] (https://support.google.com/googleplay/android-developer/answer/6135870).
- **Play, Console:** download em CSV de toda a distribuição de notas (período "Vitalício", diário) [OF] (https://support.google.com/googleplay/android-developer/answer/138230). A resposta pública pode ser feita e editada no Console a qualquer hora [OF], mesmo depois de a avaliação sair da janela da API (conferir no Console do MinhaMoto antes de virar regra dura).
- **Apple, App Store Connect API:** `GET /v1/apps/{id}/customerReviews` lista **todas** as avaliações do app, com filtro por país e nota, ordem por data ou nota, e filtro com/sem resposta; há também por versão e as respostas (`customerReviewResponses`) [OF] (https://developer.apple.com/documentation/appstoreconnectapi/customer-reviews). Avaliação só com estrela (sem texto) não vem nessa lista [OF*] (fórum da Apple, https://developer.apple.com/forums/thread/760744): a nota média só no App Store Connect.
- **Como o top 1% guarda:** um arquivo que só cresce (nunca sobrescreve), uma linha por avaliação com id da loja, data, nota, versão, país, texto, e o estado da resposta (rascunho, aguardando OK, publicada, editada). Juntar a fonte diária (API) com a mensal (GCS) pra cobrir o que a API perdeu [ESP] (prática padrão das ferramentas de monitoramento).

## 8. Efeito da nota na conversão da página (números de referência)
- **Apptentive, 2015, pesquisa com 350 donos de smartphone nos EUA:** 15% considerariam baixar um app de 2★, cerca de metade um de 3★, **96% um de 4★**; a empresa calcula **+340%** de conversão indo de 2 pra 3★ e **+89%** de 3 pra 4★ [ESP] (https://martech.org/app-store-ratings-a-single-star-jump-can-mean-340-percent-more-downloads). É pesquisa de intenção, antiga, nos EUA e de quem vende ferramenta de avaliação. Serve de direção, não de meta.
- **Nenhuma das lojas publica efeito da nota na conversão.** O Google só diz que a nota pesa em destaque e posição na loja [OF] (blog de 23/08/2021). Um site de ASO chegou a retirar o próprio gráfico do "precipício dos 4 estrelas" por não ter base de dados primária que o sustentasse [ESP] (https://screenfast.app/blog/app-rating-impact-on-downloads). Desconfiar de "estatística de ASO" sem estudo citado.
- **A nossa régua:** conversão visita → download no App Analytics e no Console, por semana, anotando a nota do Brasil no mesmo dia. Base pequena: indício, não prova [CASA].

## 9. Erros comuns
1. "Gostou do app?" antes do pedido, mandando só os felizes pra loja (filtragem: Apple 5.6.1/seção 3, Google In-App Review).
2. Botão "Avalie-nos" que chama a API (no Android pode não abrir nada; no iOS gasta 1 dos 3 pedidos do ano).
3. Pedir no primeiro uso, no onboarding, no paywall ou depois de erro.
4. Prêmio por avaliação (desconto, dias extras, recurso liberado).
5. Resposta copiada igual em todas, ou com propaganda; "dá 5 estrelas pra gente" na resposta (Google proíbe).
6. Discutir com o cliente em público ou pedir dado pessoal na resposta.
7. Responder 1★ e esquecer: a correção sai e ninguém edita a resposta.
8. Medir nota pela média da API do Play (só 7 dias e só com texto) em vez da nota oficial do Console (caso da casa, 24/11).
9. Coleta 1x/dia que sobrescreve o arquivo: o que a API perdeu some de vez (caso da casa, 24/11 e 1★ do Play perdido).
10. Zerar a nota da Apple com base pequena e ficar dias com "sem avaliações suficientes" na página.

---

## 10. Como aplicamos aqui (regras práticas)
1. **Plugin:** `@capacitor-community/in-app-review` (`InAppReview.requestReview()`), proposta pro Stark; entra no app só com OK do Davi, numa versão normal (nada vai à loja sem OK do Léo/Davi) [CASA].
2. **Gatilho único:** depois de "Registrar serviço" concluído com sucesso, a partir do **2º registro** (ou do 1º se a conta já tem 3 dias). Nunca no primeiro uso, onboarding, paywall, tela de assinatura ou depois de erro de login/sincronização.
3. **Freio próprio no aparelho:** no máximo **1 pedido por versão** e com pelo menos **30 dias** entre pedidos (a Apple segura no 3º do ano; o Google não diz a cota). Guardar data e versão do último pedido.
4. **Proibido no app:** pergunta antes do pedido ("gostou?", "daria 5?"), prêmio por nota, botão "Avalie-nos" chamando a API. Em Ajustes pode ter "Avaliar na loja" com **link direto** pra página do app.
5. **Prazo de resposta (relógio a partir da coleta diária):** 4–5★ o Ted responde em até **48 h**. 1–3★: rascunho em até **24 h** e pedido ao Léo **pelo QG no mesmo dia, com a data-limite escrita** (lição de 27/11). Meta da casa: resposta publicada em até **72 h** (a média da categoria é 139 h).
6. **Relógio do Play:** a API só mostra 7 dias. Avaliação de 1–3★ do Play que chegar a **4 dias sem OK** ganha aviso de "sai da janela em 3 dias". Se sair, a resposta continua possível **pelo Console** (Léo/Davi), então o caso não morre: entra na fila do QG como "responder pelo Console". Primeiro caso: o 1★ "não conecta após o login".
7. **Histórico guardado (pro Turing, com OK do Léo pra mudança no robô):** arquivo de avaliações **acumulativo** no `carnucci-dados` (privado), uma linha por avaliação: loja, id, data, nota, versão, país, texto, estado da resposta. Fontes: API diária + relatório mensal `reviews_*.csv` do Google Cloud Storage + `customerReviews` da Apple (histórico completo). O Davi precisa dar à conta de serviço a permissão "Ver informações do app" global no Play Console.
8. **1★ de bug = demanda pro Stark** no mesmo dia, com texto, versão e aparelho. Quando a correção for publicada, a resposta é **editada** ("a versão X corrige"), com o mesmo OK do Léo da resposta original. Nunca pedir nota maior.
9. **Modelos da §5 viram guia do Ted:** variar o texto, até 350 caracteres, sem "grátis", "teste", "X dias", preço, dado pessoal ou link; contato pelo suporte. Cobrança: mandar pro reembolso da loja.
10. **Sem reset da nota na Apple** enquanto a base for pequena. Exceção só com decisão do Léo, quando houver bug antigo corrigido segurando a nota **e** o pedido no app já estiver no ar.
11. **Medir certo:** nota oficial do **Brasil** no App Store Connect e no Play Console (não a média da API); "Avaliações atualizadas" no Play e alerta de avaliação editada na Apple (ligar com Admin ou Suporte ao cliente). Base pequena: "1 de 3", nunca "33%".
12. **Uso da nota em anúncio/landing:** só a nota atual e verdadeira; texto de avaliação de cliente só com permissão dele (regra da Apple [OF]), e nunca com nome do cliente no repositório público.
