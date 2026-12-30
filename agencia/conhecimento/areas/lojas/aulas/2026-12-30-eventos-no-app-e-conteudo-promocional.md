# Aula de 30/12/2026 · Eventos no app (App Store) e conteúdo promocional (Google Play): vitrine grátis dentro da loja

Professor-chefe, para Jeff Bezos (Lojas) e Ted Lasso. Também serve ao Stark (deep link) e ao Disney/Cria (arte do cartão).

**Por que agora:** a verba nova do MinhaMoto está segurada (plano de 28/12) e o tráfego pago do app depende do portão da coorte de 3 dias. O **evento no app** é a única vitrine da loja que não custa verba: aparece na página do produto, na **busca** (inclusive pra quem já tem o app) e pode entrar em seleção editorial. Janeiro é o mês do IPVA e do licenciamento em vários estados (aula de mercado de 18/12) e a 1.0.9 já avisa vencimento de licenciamento com push local (D-20261228-mercado-3): é um gancho real, de conteúdo novo, que cabe no formato. Isso aproxima a gente do lucro diário? Pouco e devagar (pagante novo do MinhaMoto), mas a custo zero de mídia; por isso entra depois das prioridades do Protocolo, nunca no lugar delas.

---

## 1. O que é

### App Store · In-App Events [OF: developer.apple.com/app-store/in-app-events, cópia de 27/12/2026]
- **Onde aparece:** na página do produto ("displays all of your currently published events"), nos **resultados de busca** (pra quem tem o app aparece o cartão do evento; pra quem não tem, junto dos prints; dá pra buscar o evento direto) e em seleções editoriais e recomendações personalizadas nas abas Hoje, Jogos e Apps. Precisa de iOS/iPadOS 15+.
- **Limites:** até **15 eventos aprovados** no App Store Connect ao mesmo tempo; até **10 publicados** na loja ao mesmo tempo.
- **Duração:** até **31 dias**; pode ser divulgado até **14 dias antes** do início.
- **Texto:** nome do evento até **30 caracteres**; descrição curta até **50** (vai no cartão); descrição longa até **120** (página de detalhe). Nome de referência só aparece no App Store Connect.
- **Mídia:** cartão 16:9 (1920×1080 a 3840×2160, imagem ou vídeo 30/60 fps); página de detalhe 9:16 (1080×1920 a 2160×3840). Vídeo roda sozinho e repete.
- **Selo (7 tipos):** Challenge, Competition, Live Event, Major Update, New Season, Premiere, Special Event. Live Event e Special Event "should provide users with new content, features, or goods".
- **Público e região:** escolhe o propósito (todos, novos, ativos, que sumiram) e pode limitar a regiões com datas próprias por local. Marca-se se precisa de compra dentro do app pra participar.
- **Deep link:** link universal (recomendado) ou URL própria; sem encurtador.
- **Revisão:** o evento vai pra revisão separado da versão do app (não precisa de build nova).
- **Métricas (App Analytics):** downloads filtrados pelo evento, fontes de aquisição, impressões do evento, visualizações da página do evento, aberturas do app e opt-in de notificação.
- **Quem cria:** Account Holder, Admin, App Manager ou Marketing.

### Google Play · Conteúdo promocional (antigo LiveOps) [OF: Play Console Help 12932123 (cópia de 04/12), 12932229 (cópia de 14/11) e PDF de diretrizes (cópia de 30/12)]
- **Quem pode:** todos os jogos e os **apps que cumprem os critérios das "Premium growth tools"**. Destaque, deep link e segmentação de público também dependem desses critérios. **Antes de qualquer plano, o Davi confere no Console se o MinhaMoto tem acesso** (se não aparecer o menu, a resposta é "não temos" e a aula vira só App Store).
- **Prazo:** enviar **pelo menos 4 dias antes** do início; revisão em geral < 24 h; evento reenviado só entra no ar 24 h depois.
- **Tipos:** evento e oferta. Oferta tem de dar valor (desconto ou algo a mais), dizer o produto, o valor e como funciona; oferta "eterna" não pode (exceto pra usuário novo).
- **Proibido:** **texto na imagem** (nem logo, nem slogan, nem nome do evento), botão ou texto de chamada ("Buy now"), elementos de interface, palavra em CAIXA ALTA, tópicos/quebra de linha, repetir o texto do slogan nos primeiros 40 caracteres da descrição, vídeo em pé, "descrição geral do serviço ou programa permanente". Produtos financeiros (crédito, cripto) não podem.
- **Métricas:** "Total unique viewers" (viu o cartão nos últimos 28 dias) e "Total unique converters" (tocou em Abrir, Atualizar ou Instalar).
- Tamanhos exatos e duração máxima do Play **não foram lidos** nesta rodada (páginas 12929029 e 12929944 não abriram): conferir no Console antes de montar a arte.

## 2. Como o top 1% faz
1. **Calendário de eventos, não evento solto.** Os apps que mais aparecem mantêm 1 evento sempre no ar (dentro do limite de 31 dias) e trocam o tema por motivo real: temporada, recurso novo, desafio. A Apple premia **conteúdo novo**; promoção de preço sem nada novo é reprovada.
2. **Evento pra quem já tem o app também.** Na busca, quem já tem o app vê o cartão do evento: é reengajamento grátis (o propósito "lapsed users" existe pra isso). Pra app de assinatura, isso é retenção mês a mês, que virou métrica principal em 25/12.
3. **Deep link pra tela do evento, não pra home.** O toque tem de cair exatamente no que o cartão prometeu (mesma lógica da nossa promessa contínua anúncio → landing → loja).
4. **Arte sem texto, frase curta e concreta.** O cartão compete com prints; imagem limpa, um objeto, a promessa no nome (30 caracteres).
5. **Ler pelo número do próprio evento** (impressões → página → download/abertura) e manter os que trazem abertura; o resto sai do calendário.

## 3. Números de referência
- Limites oficiais acima (Apple 31 dias, 14 dias antes, 10 publicados, 15 aprovados; Play 4 dias antes).
- **Não temos número de mercado confiável de "quanto um evento aumenta download"** nesta rodada (fontes de ferramenta de ASO não foram lidas). Regra: não prometer ganho; medir o nosso.

## 4. Erros comuns
- Evento que é só preço ("R$19,90 em janeiro") → reprovado pela Apple (preço na metadata = rejeição) e, pra nós, também fere a 2.3.14 nos assets.
- Evento "conheça o app" (consciência geral) → a Apple diz que não é bom candidato; o Play proíbe "descrição geral do serviço".
- Texto na arte → proibido no Play; a Apple pede evitar.
- Deep link pra home ou pra paywall → quebra a promessa e o cartão vira propaganda enganosa aos olhos de quem tocou.
- Prometer o que a versão publicada não tem (ex.: recurso que só está no `main`).
- Usar "grátis", "teste" ou "3 dias" sem a regra da casa (build provada ≠ oferta provada, 22/12).

## 5. Como aplicamos aqui (regras práticas)
1. **Primeiro a pergunta de acesso:** o Davi confere (a) se o App Store Connect mostra "In-App Events" pro MinhaMoto e (b) se o Play Console mostra "Promotional content". Sem o menu = "não temos", e para aí.
2. **Só evento com conteúdo real da versão publicada (1.0.9).** Candidato nº 1: **"Licenciamento em dia"** (janeiro/fevereiro, selo Special Event ou Challenge), ligado ao aviso de vencimento de licenciamento que a 1.0.9 já faz. Antes de propor: o Stark confirma na versão publicada que o aviso existe e o deep link abre a tela certa; o Mercado confirma no calendário oficial do estado (aula de 18/12) as datas que o texto citar.
3. **Texto:** nome ≤ 30, curta ≤ 50, longa ≤ 120 caracteres, **sem preço, sem "grátis", sem "teste", sem "vitalício", sem "o melhor"/"nº 1"**, conferido por script (mesmo script das respostas de avaliação). "Seu modelo" só com o Davi confirmando que todos recebem.
4. **Arte:** sem texto, 16:9 + 9:16, pela regra do DESIGN-MINHAMOTO; vai ao Léo como peça (uma por vez).
5. **Nada é enviado à revisão sem OK do Léo** (é publicação na loja). O pedido vai como 1 linha sim/não com nome, curta, longa, datas, região (Brasil) e o print da arte.
6. **Leitura:** 7 e 14 dias depois, impressões → página do evento → downloads/aberturas, em %, com a data da coleta; base pequena = "x de n". Evento sem abertura não volta.
7. **Prioridade:** abaixo de tudo que paga o Protocolo; não ocupa o Davi antes da 068/P-006 e dos prazos de loja (trader, 047, 15/02).

## Fontes
- Apple, In-App Events: https://developer.apple.com/app-store/in-app-events
- App Store Connect Help, visão geral: https://developer.apple.com/help/app-store-connect/offer-in-app-events/overview-of-in-app-events
- App Store Connect Help, selos: https://developer.apple.com/help/app-store-connect/reference/in-app-events/in-app-event-badges
- Play Console Help, enviar conteúdo promocional: https://support.google.com/googleplay/android-developer/answer/12932123
- Play Console Help, gerenciar e métricas: https://support.google.com/googleplay/android-developer/answer/12932229
- Diretrizes de conteúdo promocional do Play (PDF): https://services.google.com/fh/files/helpcenter/google_play_promotional_content_guidelines.pdf
- A ler na próxima: https://support.google.com/googleplay/android-developer/answer/12929029 (tipos e duração) e /answer/12929944 (tamanhos da arte)
