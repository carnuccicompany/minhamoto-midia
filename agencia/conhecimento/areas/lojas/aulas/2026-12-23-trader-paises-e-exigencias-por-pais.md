# Aula de 23/12/2026 · Declaração de trader, países de distribuição e exigências legais por país (Google Play e App Store)

Professor-chefe, para Jeff Bezos (Lojas) e Ted Lasso. Também serve ao Shelby e à Moneypenny (prazo de console).

**Por que agora:** é o prazo que pode **tirar o MinhaMoto do Google Play no mundo todo** (01/02/2027) e segue sem dono desde 07/12 (D-20261207-professor-2, bloqueada no líder). O Léo viaja a partir de 23/12; o Davi é quem entra no Console. Cada dia de app fora da loja é zero instalação, zero teste e zero pagante. E a escolha errada (declarar "não trader" vendendo assinatura na Europa) pode **suspender a conta** (resumo da NeoTeo sobre o texto do Google).

---

## 1. O que é
- **Trader** (pela lei da UE/EEE e do Reino Unido, base do DSA): "any natural or legal person acting for purposes relating to their trade, business, craft or profession" (Google). Critérios: motivo de lucro, volume de transações, operar como negócio, status legal (ex.: D-U-N-S). Hobby sem fim comercial provavelmente não é trader (Google; Apple diz o mesmo e acrescenta "Apple can't determine whether you're a trader").
- **Por que o Brasil entra nisso:** o Google exige a declaração de **toda conta ativa, "regardless of where apps are targeted or distributed"**. Não é lei brasileira; é regra da loja pra cumprir a lei europeia/britânica.
- **Não trader:** o Google permite explicitamente: "If you don't distribute apps in the European Economic Area or the United Kingdom, you can declare as a non-trader."

## 2. As regras, loja por loja

### Google Play [OF, lido em cópia de 20/12/2026]
| Item | Regra |
|---|---|
| Quem | Todas as contas de desenvolvedor ativas, no mundo todo; conta nova declara ao ser criada |
| Prazo | **01/02/2027** pra conta existente |
| Se não declarar | "may trigger enforcement including app update blocks and removal from the Play Store globally" |
| O que fica público | A partir de **01/03/2027**, pra trader: contatos, D-U-N-S e link dos Termos de Serviço, pra todo mundo; conta individual de trader mostra telefone e endereço. Na UE/EEE/RU, o nome do desenvolvedor no lugar de "Google" em "Offered by" |
| Se for não trader e estiver na UE/EEE/RU | o Google avisa o consumidor de que os direitos de defesa do consumidor não se aplicam |
| Onde declarar | Conta: **Manage account → Account details → About you**. Por app: **Monitor and improve → Policy and programs → App content**. Trader também se autocertifica e informa o link dos Termos de cada app |
| Declaração falsa | Pode levar à suspensão ou encerramento da conta no mundo todo (NeoTeo, 01/12/2026, resumindo o Google) [pista] |

### App Store [OF, lido em parte; final da página por resumo]
| Item | Regra |
|---|---|
| Desde quando | **17/02/2025**: apps sem status de trader foram **removidos da App Store na UE** "until trader status is provided and verified" (Apple Developer News) |
| Tamanho do corte | ~135 mil apps inativos na UE em 30 h, 137 mil no dia seguinte (Appfigures via TechCrunch, 18–20/02/2025) |
| Quem declara | Account Holder ou Admin: **Business → Agreements → Compliance → Digital Services Act** ("This is a trader account" / "This is not a trader account"); por app em **App Compliance → Digital Services Act** |
| Fora da UE | Texto da Apple: "Even if you don't distribute apps in the EU, you'll still need to declare a trader status" (a mesma página também diz que quem não distribui na UE não age como trader) |
| Escolher "não"/"não vou distribuir na UE" | **Não tira os países sozinho:** é preciso remover os 27 países da UE na disponibilidade do app, à mão (fórum da Apple, resposta da comunidade, não oficial) [pista] |
| Trader | Verificação de telefone e e-mail; documento que prove nome e endereço; contato aparece na página do produto em toda a UE |

## 3. Como o top 1% faz
1. **Decide por país, não por loja.** Lista única "países onde o app está à venda" nas duas lojas, revista a cada lançamento. Fora do mercado-alvo, não está à venda (menos obrigação, menos avaliação em outra língua, menos chargeback).
2. **Não declara "não trader" e continua vendendo na Europa.** Ou tira os países (e então "não trader" é verdade), ou declara trader com contato da **empresa** (endereço comercial, e-mail e telefone de suporte, nunca o pessoal).
3. **Usa conta de organização** (D-U-N-S) pra que o que fica público seja da empresa, não do sócio.
4. **Tem Termos de Serviço no ar** e link pronto antes do prazo (o Google pede o link de cada app de trader).
5. **Faz com folga:** a declaração é rápida, mas verificação, D-U-N-S e documento podem travar dias. Prazo interno = 2 semanas antes.
6. **Guarda a prova** (print datado da tela de declaração e da lista de países) no arquivo da empresa.

## 4. Erros comuns
1. "Só vendemos no Brasil, então não precisa fazer nada." Precisa: o Google exige a declaração de toda conta.
2. Escolher "não trader" na Apple achando que isso tira a UE da disponibilidade.
3. Declarar trader numa conta individual e expor telefone e endereço pessoal a partir de 01/03/2027.
4. Deixar pro fim de janeiro e cair numa verificação que demora.
5. Confundir com a **verificação de desenvolvedor Android** (Brasil desde 30/09/2026) ou com a **forma de recebimento** do Play (alerta de 24/12): são três coisas diferentes no mesmo Console.

## 5. Como aplicamos aqui (regras práticas)
1. **Primeiro, a lista de países (Davi, 5 min por loja):** Play Console → Test and release → Production → Countries/regions; App Store Connect → o app → Pricing and Availability. A pergunta é sim/não: "o MinhaMoto está à venda em algum país da UE, do EEE ou no Reino Unido?"
2. **Se a resposta for não (provável, o app é em português e o preço em real):** no Play, declarar **não trader** em Manage account → Account details → About you **até 15/01/2027** (prazo interno; o do Google é 01/02). Na Apple, conferir se o status já foi declarado (desde 2025 a Apple pede) e que os países da UE estão **fora** da disponibilidade.
3. **Se a resposta for sim:** a escolha é dos donos (Léo e Davi, com o Shelby): (a) tirar UE/EEE/RU das duas lojas e declarar não trader, ou (b) declarar trader com dados **da empresa**, Termos no ar e link por app. Recomendação: (a) até existir plano de gringa (o norte de vender em euro/libra está atrás dos Corretores enquanto o caixa estiver curto, CEREBRO).
4. **Gringa no futuro:** abrir Europa ou Reino Unido = declarar trader antes de ligar o país, com conta de organização, e-mail de suporte, telefone comercial e Termos. Entra no checklist da skill `fabrica-de-apps`.
5. **Ninguém do Claude entra no Console nem declara.** O Lojas entrega a pergunta sim/não e o caminho exato; quem declara é o Davi ou o Léo. Print datado da declaração vai pro privado.
6. **Três prazos diferentes no Console, um por linha no NUCLEO:** forma de recebimento (24/12/2026), trader (01/02/2027), memória/DEX (15/02/2027). Não misturar.

## Fontes
- Google Play, declaração de trader (cópia de 20/12/2026): https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
- NeoTeo (01/12/2026, secundária): https://www.neoteo.com/en/google-play-sets-2027-dates-for-developer-status-and-address-disclosure
- Apple, ajuda do DSA no App Store Connect: https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-compliance-information
- Apple Developer News, remoção na UE desde 17/02/2025: https://developer.apple.com/news/?id=einwn76m
- Fórum da Apple, "I don't plan to distribute in the EU" (comunidade): https://developer.apple.com/forums/thread/762934
- TechCrunch (18/02/2025): https://techcrunch.com/2025/02/18/apple-purges-apps-without-contact-info-from-eu-app-store-as-dsa-deadline-hits
