# Lojas: novidades (últimos 90 dias)

Janela: 29/08/2026 a 30/12/2026. Pesquisado em 30/12/2026 (antes: 24/11, 27/11, 07/12, 16/12, 21/12 e 23/12). Mais novo em cima.

## 30/12/2026 · Conferência de prazos e páginas oficiais (professor-chefe) [OF, cópias de 27 a 30/12]
- **Apple Developer News:** nenhum item depois de 14/12 (lido em 30/12). O release de 12/11 ("11122026a") é software do HomeView, não iOS.
- **Play, anúncios:** só o de 09/12 em dezembro (memória/DEX em 15/02/2027 e selos de governo em "Deceptive Behavior"). **Tabela de prazos (lida 30/12 04h23 UTC):** 27/01/2027 (5 regras; a de desconto por elegibilidade não nos afeta) e 15/02/2027 (memória e DEX, nos afeta). Nada novo em março.
- **Estado dos nossos prazos:** forma de recebimento do Play (047) venceu em 24/12 sem confirmação no Console registrada; trader: linha ao Davi passou de 28/12 para 01/01 (interno 15/01; Google 01/02/2027); Apple, classificação etária: 12/01/2027 (faltam 13 dias).
- **Vitrine sem verba:** lidas as páginas oficiais de In-App Events (Apple) e Conteúdo promocional (Play) → aula de 30/12. Regras que valem pra nós: sem preço na metadata do evento (rejeição), Play sem texto na arte e só pra app com acesso às "Premium growth tools".
- Fontes: https://developer.apple.com/news/ · https://support.google.com/googleplay/android-developer/announcements/13412212 · https://support.google.com/googleplay/android-developer/table/12921780 · https://developer.apple.com/app-store/in-app-events · https://support.google.com/googleplay/android-developer/answer/12932123

## 23/12/2026 · Conferência de prazos e páginas oficiais (professor-chefe) [OF, cópias de 20 e 21/12]
- **Google Play, anúncios:** nenhum depois de 09/12/2026 (memória/DEX, selo de governo). Fonte: https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en
- **Tabela de prazos do Play (dez/2026 a ago/2027):** 27/01/2027 (contatos, botão de localização, registro de chamadas, geofencing, assinatura com desconto por elegibilidade: não nos afetam), **15/02/2027** (memória e DEX: nos afeta, D-20261216-professor-3), **14/04/2027 · AppFunctions API** (anunciado 29/10/2026, faltava aqui): app que expõe funções pra agentes de IA tem de cumprir todas as políticas e é proibido enganar ou manipular agentes de IA ou burlar controles; **não usamos**, até onde o código mostra; reler se o app um dia expuser função pra assistente. 25/08/2027 (rede local e gerenciar contatos: não usamos). Fonte: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
- **Trader (01/02/2027, faltam 40 dias), texto oficial relido:** a declaração vale "regardless of where apps are targeted or distributed"; não declarar "may trigger ... app update blocks and removal from the Play Store globally"; **quem não distribui na UE/EEE nem no Reino Unido pode se declarar não trader**; a partir de 01/03/2027 o contato do trader fica público pra todos (conta individual: telefone e endereço). Onde: Manage account → Account details → About you; por app em Policy and programs → App content. **O que muda pra nós:** a decisão fica simples se o MinhaMoto não estiver à venda na Europa/RU (aula de hoje). Fonte: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
- **Apple:** "Hello Developer: December 2026" (08/12; vídeos de programação agêntica, App Store Awards, Foundation Models e Siri): **sem regra nova**. Na lista do Developer News lida (em parte) não há item depois de 15/12. A ajuda do DSA da Apple diz que **mesmo quem não distribui na UE declara o status de trader**; desde 17/02/2025 app sem status sai da App Store da UE. Fontes: https://developer.apple.com/news/?id=z7a901rb · https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-compliance-information · https://developer.apple.com/news/?id=einwn76m
- **Relógio:** Play, forma de recebimento **24/12 (amanhã)**, sem confirmação no Console (ALERTAS privado de 22/12); Apple, classificação etária **12/01/2027, faltam 20 dias**; trader 01/02; DEX 15/02.

## 14/12/2026 · Apple: Group Purchases, assinatura vendida por assento, **ligada por padrão** [OF]
- Texto da Apple: as compras com vários assentos "are on by default in App Store Connect unless you've previously adjusted this setting". O desenvolvedor define preço único por assento ou até 5 faixas de desconto. Até 100 pessoas por grupo (imprensa). Mostrar isso dentro do app pede StoreKit 2 e Xcode 27.3.
- Segundo a imprensa, valem as assinaturas com StoreKit 2 e sem Compartilhamento Familiar. Não achamos se já vale no Brasil nem o preço que fica sem configurar.
- **O que muda pra nós:** a assinatura do MinhaMoto pode estar liberada pra venda em grupo sem ninguém ter decidido. Risco: preço e acesso de convidado que o nosso servidor não conhece. Oportunidade: frota, motoboy de empresa, clube. **Conferir:** App Store Connect → Apps → MinhaMoto → Monetization → Subscriptions → a assinatura → Purchase Options → "Can a customer purchase multiple seats for this subscription?". Recomendação: **No** até o app tratar convidado e os donos decidirem preço. Demanda D-20261221-professor-2.
- Fontes: https://developer.apple.com/news/scale-subscriptions-with-group-purchases · caminho no painel: https://ppc.land/one-pays-up-to-99-join-app-store-subscriptions-now-sell-by-the-seat/ · https://techcrunch.com/2026/12/15/apple-expands-the-app-stores-business-model-by-letting-devs-offer-group-subscriptions/

## 09/12/2026 · Google Play: limites de memória e de otimização de código até 15/02/2027 [OF]
- **Código (DEX):** app com **mais de 10 MB de DEX** precisa de no mínimo **25%** de cobertura em otimização, redução e ofuscação. Tamanho no explorador de pacotes do Play Console.
- **Memória:** celular e tablet abaixo dos limites do percentil 90 (memória anônima, swap e bitmap), no Android vitals.
- **Quem não cumprir**, a partir de 15/02/2027, pode ter menos visibilidade, limite de atualização ou **novas instalações pausadas**. O Google avisa por e-mail.
- Também em 09/12: selo de governo falso entra como exemplo de comportamento enganoso. Não usamos.
- **O que muda pra nós:** no código do app (só leitura, `main` e `fix/codigo-amigo`, `android/app/build.gradle`), o build de release está com `minifyEnabled false`: a otimização do R8 está **desligada**. Se o DEX passar de 10 MB, o app não cumpre. Falta o tamanho, que só o Davi vê. Ligar o R8 mexe no comportamento do app (plugins do Capacitor, RevenueCat, AppsFlyer) e pede teste de compra e login: não deixar pra fevereiro. Demanda D-20261216-professor-3.
- Fontes: https://support.google.com/googleplay/android-developer/answer/19029379?hl=en · prazos: https://support.google.com/googleplay/android-developer/table/12921780?hl=en

## 16/12/2026 · Conferência de prazos (professor-chefe)
- **Apple, classificação etária:** 12/01/2027, **faltam 27 dias**. O texto oficial não diz o que acontece com quem perder; exige a resposta ao enviar atualização ou mexer no questionário. "Localização compartilhada" é mostrar a localização real a outra pessoa ou grupo. Fonte (cópia de 30/11): https://developer.apple.com/news/?id=yxkh08us
- **Google Play, 27/01/2027:** contatos, botão de localização, registro de chamadas, geofencing em serviço e assinatura com desconto por elegibilidade (ex.: estudante). Teste de 7 dias comum **não** é desse grupo. Se um dia o código de amigo virar desconto contínuo por condição, reler a regra.
- **Trader (01/02/2027)** e **verificação de desenvolvedor (Brasil, desde 30/09/2026):** sem mudança achada.
- **Mais adiante, 25/08/2027:** permissões de rede local e de gerenciar contatos. Não usamos, até onde o código mostra.
- Experimento da página no Play: a ajuda atual diz até 2 variantes e parada automática em 6 meses (guias antigos dizem 3). Ver aula de 16/12.

## 07/12/2026 · Conferência de prazos (professor-chefe)
- **Apple, classificação etária:** 12/01/2027, **faltam 36 dias**, segue **sem dono registrado** (demanda aberta hoje: D-20261207-professor-2). No Brasil, "Localização compartilhada" vira A16 e "Namoro" vira A18 (notas de versão do App Store Connect de 19/11). Fonte: https://developer.apple.com/news/?id=yxkh08us
- **Google Play, declaração de trader:** **01/02/2027, faltam 56 dias** (item abaixo). Sem dono; entra na mesma demanda.
- **Google Play, políticas de 27/01/2027:** faltam 51 dias; não afetam o app.
- **ECA Digital:** página da ANPD alterada em 26/11, cronograma igual (Etapa III jan/2027); regulamento de fiscalização e guia de aferição de idade ainda não saíram.
- **Apple, SDK do iOS 27 (ITMS-90725):** o texto oficial diz "a partir de abril de 2027", **sem dia**. Fonte: https://developer.apple.com/news?id=k1mtkt1k
- Sem novidade de 27/11 a 07/12: Apple Developer News (só App Store Awards, 03/12); App Review Guidelines (última revisão 16/10/2026); página de prazos do Play. Páginas oficiais lidas por cópias de 05 a 07/12 (WebFetch direto bloqueado).

## ~26/11–01/12/2026 · Google Play: todo desenvolvedor declara "trader" ou "não trader" até 01/02/2027 [data de publicação a confirmar no oficial]
- Todas as contas ativas do Play Console declaram se são "trader" (comerciante pelas leis da UE/EEE e do Reino Unido), "seja onde for que os apps são distribuídos". Prazo pra conta existente: **01/02/2027**. Quem perder "pode ter atualizações bloqueadas e o app removido do Google Play no mundo todo". Contato de trader fica público a partir de 01/03/2027. Quem não distribui na UE/EEE nem no Reino Unido pode se declarar não trader.
- **O que muda pra nós:** o Davi declara no Play Console antes de 01/02/2027. Antes, conferir em quais países o MinhaMoto está publicado: se só Brasil, a opção provável é "não trader"; se tiver UE/Reino Unido, tirar esses países ou declarar trader (contato público). Decisão de Léo/Davi com o Shelby. Demanda D-20261207-professor-2.
- Fontes: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en · secundária: https://www.androidheadlines.com/2026/11/google-play-force-developers-publish-home-addresses.html

## 11/2026 · Google Play: biblioteca Play Age Signals 0.0.6
- Método novo `getApplicableAgeFeatures()` diz se a partilha de idade é obrigatória pra aquele usuário (`MANDATORY_SHARING`) antes de pedir acesso; erro novo `DEVICE_NOT_SUPPORTED`. Dia exato não aparece.
- **O que muda pra nós:** é a peça do Android pra decisão do ECA Digital (ler ou não o sinal de idade). Nada a fazer sem a decisão de Léo/Davi.
- Fonte: https://developer.android.com/google/play/age-signals/release-notes?hl=pt

## 29/10/2026 (faltava) · Google Play: anúncio de política de outubro
- Além das regras de 27/01/2027 já registradas, cita "fevereiro/2027: prazo pra novos requisitos de qualidade do app (memória e otimização de código)" e lembretes de Age Signals e da declaração de trader.
- **O que muda pra nós:** a conferir; a página de prazos não lista esse item de fevereiro.
- Fonte: https://support.google.com/googleplay/android-developer/answer/18100766

## 27/11/2026 · Conferência de prazos de loja (professor-chefe)
- **Apple, classificação etária (novos descritores):** prazo **12/01/2027 = 46 dias** a partir de hoje; passa a menos de 45 dias amanhã (28/11). **Sem dono registrado:** nenhuma demanda nem linha em decisoes.md (grep em demandas/, memoria/, diretoria/). O código do app (minhamotooficial, só leitura) não pede localização no Android nem no iOS: a resposta provável a "localização compartilhada" e "namoro" é **não**, mas quem responde no App Store Connect é Léo/Davi.
- **Google Play, target SDK:** o `main` do app já declara `targetSdkVersion = 36` (minhamotooficial/android/variables.gradle, só leitura); falta o Davi confirmar que a build publicada saiu desse commit. Nenhum prazo novo de API alvo publicado (página de prazos lida hoje).
- **ECA Digital:** fiscalização da ANPD a partir de **janeiro/2027** (sem dia marcado), ver entrada de 09/10 abaixo.
- **Verificação de desenvolvedor Android (Brasil, 30/09/2026):** ver entrada abaixo; conferir na Home do Play Console.
- Fontes checadas hoje: https://developer.apple.com/news/ · https://developer.apple.com/news/?id=yxkh08us · https://developer.android.com/distribute/play-policies · https://developer.android.com/developer-verification · https://www.gov.br/anpd/pt-br/assuntos/eca-digital · App Review Guidelines (nenhuma revisão depois de 16/10/2026 encontrada). Bloqueadas no WebFetch hoje: support.google.com/googleplay/android-developer/answer/11926878 e developer.android.com/google/play/requirements/target-sdk (a conferir).

## 27/11/2026 · Google Play: políticas com prazo em 27/01/2027
- Na página de prazos: assinaturas com desconto por elegibilidade (ex.: plano estudante) precisam explicar critério, verificação e preço depois; apps que miram Android 17 (API 37+) usam o botão de localização ou declaram localização precisa; contatos amplos com política nova; geofencing sai dos serviços em primeiro plano.
- **O que muda pra nós:** nada hoje (o app não usa localização nem contatos e não tem plano por elegibilidade). Se algum dia houver plano com desconto por grupo, a tela precisa explicar a regra. Data da publicação de cada regra não aparece na página.
- Fonte: https://developer.android.com/distribute/play-policies

## 17/11/2026 · Apple: impostos e preços em alguns países
- Preços mudam em 03/12/2026 em Botswana, Colômbia, Egito, Ruanda e Turquia; imposto da Califórnia em 2027. Assinatura auto-renovável fica fora do ajuste automático.
- **O que muda pra nós:** nada. O Brasil não aparece, e o MinhaMoto é assinatura.
- Fonte: https://developer.apple.com/news/?id=4o5ie73a

## 09/10/2026 · ECA Digital: ANPD marca fiscalização pra janeiro/2027
- Etapa III a partir de jan/2027, com foco em verificação de idade; de novembro/2026 sai a norma de fiscalização e sanções atualizada. Lojas e sistemas operacionais dão sinal de idade por API; o app (art. 14) recebe a faixa etária da loja e bloqueia o que não serve pra idade. Multa até 10% do faturamento no Brasil, teto de R$ 50 milhões por infração.
- **O que muda pra nós:** risco de loja, não de venda. Léo/Davi decidirem até dezembro se o MinhaMoto lê o sinal de idade (Declared Age Range na Apple; equivalente no Play) e se a faixa etária declarada nas duas lojas está certa. Pauta pro Shelby (Jurídico).
- Fontes: https://www.gov.br/anpd/pt-br/assuntos/eca-digital (cronograma oficial, página alterada em 24/11/2026) · https://www.correiobraziliense.com.br/cbradar/lei-15-211-o-eca-digital-preve-multa-de-ate-10-do-faturamento-no-brasil-limitada-a-r-50-milhoes-por-infracao-e-a-anpd-marca-janeiro-de-2027-para-comecar-as-acoes-de-fiscalizacao-com-foco-na-veri/

## 30/09/2026 · Android: verificação de desenvolvedor começa no Brasil
- Desde 30/09/2026, apps instalados de lojas participantes no Brasil (e Indonésia, Singapura, Tailândia), em aparelho certificado Android 8+, precisam ser de desenvolvedor verificado e registrado. O Play registra 99% dos apps sozinho; o resto se registra no Play Console. A página de prazos diz que app não registrado corre risco de remoção global do Google Play. Expansão mundial em 2027.
- **O que muda pra nós:** o Davi confere na Home do Play Console se o MinhaMoto aparece como registrado. Leva 1 minuto e evita sumir da loja.
- Fontes: https://developer.android.com/developer-verification · https://developer.android.com/distribute/play-policies

## 29/09/2026 · Google Play: novos recursos de assinatura
- API de mensagens no app (avisar falha de pagamento e mudança de preço) disponível pra todos; em acesso antecipado: ofertas de retenção no fluxo de cancelamento do Play, troca pra plano mais barato, ofertas de reconquista na própria loja, carência dinâmica depois de pagamento recusado, pacotes entre desenvolvedores.
- **O que muda pra nós:** é o par Android da mensagem de retenção da Apple (04/11). Proposta pro Stark: mensagem de falha de pagamento pela API (sem desconto). Qualquer oferta com desconto mexe em preço: só com OK do Léo.
- Fonte: https://android-developers.googleblog.com/2026/09/unlocking-Google-play-subscription-growth.html

## 04/11/2026 · Apple: mensagens de retenção para assinaturas
- Dá pra configurar no App Store Connect uma mensagem mostrada quando o usuário vai cancelar a assinatura. API de mensagens de retenção sob pedido.
- **O que muda pra nós:** proposta pro Stark e pro Bezos: mensagem de retenção no cancelamento do MinhaMoto (ex.: lembrar a próxima revisão da moto).
- Fonte: https://developer.apple.com/news/

## 02/11/2026 · Apple: novos descritores na classificação etária
- A partir de 16/11/2026, declarar se o app tem "localização compartilhada" e "namoro e relacionamentos". Todos os apps precisam responder até 12/01/2027. O Brasil tem regras próprias (A16 e A18).
- **O que muda pra nós:** responder o questionário de classificação no App Store Connect antes de 12/01/2027. Se o app compartilha localização (posto, rota), marcar. Tarefa do Davi/Léo, com lembrete do Bezos.
- Fonte: https://developer.apple.com/news/ (item: https://developer.apple.com/news/?id=yxkh08us)

## 16/10/2026 · Apple atualiza as diretrizes de revisão
- Nova **2.3.14**: as imagens e vídeos promocionais (topo da página e resultado de busca) não podem ter preço específico nem preço com desconto, nem alegação que não dá pra verificar.
- Nova **2.5.19**: proíbe recurso escondido ou não documentado. App que se mostra diferente na revisão pode ser removido e a conta encerrada.
- Esclarecimentos em 1.2, 3.1.1(a) e 5.
- **O que muda pra nós:** nada de "R$ 19,90" ou "promoção" nos assets promocionais da App Store; preço continua permitido na tela de compra do app. Garante que o botão "Testar aviso em 1 minuto" não vai pra versão pública (2.5.19).
- Fontes: https://developer.apple.com/news/ · https://9to5mac.com/2026/10/16/apples-new-app-store-rules-crack-down-on-ai-nudification-and-bait-and-switch-apps/

## 05/10/2026 · Apple: novos assets na página da App Store
- Novo cabeçalho da página do produto, assets nos resultados de busca, ferramenta de prévia e biblioteca de assets no App Store Connect.
- **O que muda pra nós:** espaço novo pra destacar o MinhaMoto na busca. Respeitar a 2.3.14 (sem preço).
- Fonte: https://developer.apple.com/news/

## 16/09/2026 · Apple: assinaturas no iOS 27 (pacotes e compra por várias pessoas)
- "Bundles and Suites" permitem acesso a várias assinaturas com uma compra; compra multiusuário ligada por padrão; compra em volume para empresas e escolas desde 22/10. Apple recomenda StoreKit 2.
- **O que muda pra nós:** sem ação agora; registrar como ideia pra quando houver segundo app.
- Fonte: https://developer.apple.com/news/

## 31/08/2026 · Google Play: novas versões precisam mirar o Android 16 (API 36)
- Apps novos e atualizações precisam ter `targetSdk` 36; apps existentes precisam de API 35 pra continuar visíveis a novos usuários em versões novas do Android. Havia extensão até 01/11/2026 para quem pediu.
- **O que muda pra nós:** conferir o `targetSdkVersion` da build Android antes do envio (Davi). Confirmar o prazo na página oficial.
- Fontes: https://developer.android.com/google/play/requirements/target-sdk · https://support.google.com/googleplay/android-developer/answer/11926878

> Escopo da 2.3.14 (Léo, 24/11): vale SÓ para os assets promocionais dentro da App Store. Em anúncio (Meta/TikTok), post e vídeo segue a regra da casa: pode "R$19,90", nunca "por mês" (agencia/DESIGN-MINHAMOTO.md).
