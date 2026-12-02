# Aula 02/12/2026 · Página de vendas de ticket baixo no celular: estrutura, prova e velocidade (da 1ª dobra ao checkout)

Para: Grant Cardone (Infoprodutos), com cópia útil pro Escobar (Tráfego) e pro Turing (Dados).
Por que importa agora: desde 01/12 os Corretores são o único produto da casa no pago. Toda verba passa pela mesma página. Em 02/12 sobem 6 criativos novos, entre eles o C10 ("Menos de 30 reais"), o primeiro com preço. Quando o anúncio fala de preço, a página precisa mostrar o mesmo preço logo de cara. A página já perdeu venda por peso: com ~25 MB, a visualização depois do clique caiu de ~92% pra ~75% (09-numeros.md; aliviada pra ~1 MB em 23/11). Na semana de 25/11 a 01/12, cerca de 3,9% dos cliques viraram compra (carnucci-dados/desempenho/semanal.md, compras ÷ cliques da tabela; "cliques" pode incluir cliques fora do link, então é um número aproximado). Cada ponto ganho na página reduz o custo por venda de todos os criativos ao mesmo tempo.
Legenda: **[OF]** documentação oficial (Google, órgão público, plataforma sobre si mesma) · **[ESP]** especialista ou pesquisa independente · **[VEND]** blog de quem vende ferramenta (tem interesse) · **[3º]** benchmark de terceiro: serve de direção, não de meta.

## 1. O que é e qual o papel da página no funil low ticket
- **Papel:** o criativo vende o clique. A página só precisa **confirmar a promessa, provar e levar ao checkout sem atrito**. Em ticket baixo (R$27,90), a compra é por impulso: a pessoa decide em segundos, no celular, muitas vezes no meio de outra coisa (Baymard viu interrupção a cada ~20 min em testes no celular [ESP]).
- **Continuidade (message match):** a primeira tela tem que repetir o que o anúncio prometeu, com as mesmas palavras, o mesmo visual (as páginas do Mapa, a Ana Paula) e o mesmo preço, se o anúncio citou preço. Quem clica em "Você saberia responder?" e cai numa headline sobre "formas de aquisição" precisa fazer um esforço pra ligar uma coisa à outra. Em ticket baixo, quem tem que se esforçar costuma desistir [ESP] (Unbounce e KlientBoost tratam message match como a primeira alavanca da landing; https://www.klientboost.com/cro/message-match/).
- **Funil medido em 3 passagens:** clique → **visualização da página** (o pixel carregou) → **início de checkout** (clicou no botão) → **compra**. A página manda nas duas primeiras. A "visualização da página de destino" da Meta só conta quando a página carrega e o pixel dispara; uma página lenta perde gente antes disso [ESP] (Jon Loomer, glossário: https://www.jonloomer.com/glossary/landing-page-view/).

## 2. Como o top 1% faz
### 2.1 Primeira dobra (o que aparece sem rolar)
- Leva **57% do tempo de leitura**, e as duas primeiras telas levam 74% [ESP] (NN/g, 15/04/2018). Tudo o que decide a venda precisa estar ali.
- **Tem que mostrar, nesta ordem:** (1) pra quem é ("Para corretores de imóveis"); (2) a headline com o resultado; (3) uma imagem real do produto (página do Mapa ou a Ana Paula segurando o impresso); (4) uma prova curta (selo de garantia, "feito por corretora e advogada", número real de compradores); (5) o botão.
- **A imagem da dobra é o maior elemento da tela (é ela que define o LCP).** Imagem leve, no tamanho do celular, nunca vídeo em autoplay no topo.

### 2.2 Headline
- Fala do **resultado do corretor**, não do conteúdo do PDF. Teste mental: a headline responde "o que eu ganho?" em até 2 segundos?
- Texto simples. Em landings imobiliárias, quanto mais fácil a leitura, mais conversão (Unbounce [3º], set/2024). Em educação, texto em nível escolar converte de 54% a mais de 2× melhor que texto "universitário" (Unbounce [3º], 05/11/2024).
- Uma headline por ângulo de anúncio: o top 1% tem variações da dobra (ou do título) pra cada família de criativo, e assim mantém o message match.

### 2.3 Prova
- **Demonstração vale mais que adjetivo.** Mostrar 3 a 6 páginas reais do Mapa, legíveis no celular (zoom em card, ALERTA, REGRA, SAÍDA). É a mesma prova que vende nos criativos (DESIGN-CORRETORES §3).
- **Autoridade:** quem é a Ana Paula (corretora + advogada, CRECI e OAB), em 2 linhas e com foto. Sem estatística inventada ("9 em cada 10" é proibido).
- **Prova social:** só número real e conferível. Depoimento só real e com autorização (print de WhatsApp com nome borrado, se a pessoa permitir). Depoimento inventado viola o CDC art. 37 e as regras da Meta.

### 2.4 Oferta, ancoragem honesta e garantia
- **Equação de valor (Hormozi):** subir o resultado sonhado e a chance de conseguir, baixar o tempo e o esforço. Na página isso vira: "abre o assunto na hora que a dúvida aparece" (menos tempo), "não precisa decorar" (menos esforço), "feito por quem faz isso todo dia" (mais chance). Ver `conhecimento/HORMOZI.md` §2.
- **Dois planos lado a lado:** o Essencial precisa mostrar **o que não tem** e o Completo **o que tem a mais**. A diferença entre os dois é o que justifica a ancoragem. Se os dois listam os mesmos itens, a ancoragem perde o sentido e a página parece erro (é o ponto de atenção da ficha, ver §5).
- **Âncora "De R$X" só se X for verdade:** soma real dos itens já vendidos separado, ou preço praticado antes. "De/por" falso é publicidade enganosa (CDC art. 37) e regra do Léo.
- **Urgência só se for real.** Contador que reinicia todo dia é urgência falsa (regra do Léo; CDC art. 37).
- **Garantia:** "Garantia de 30 dias" em selo grande, perto do preço **e** perto do botão final. Sem a palavra "reembolso" até o Léo confirmar a Kavoo. É vantagem real: os concorrentes dão 7 dias.

### 2.5 FAQ de objeções
- De 5 a 7 perguntas, cada uma matando uma objeção da ficha: "já sei isso", "é trabalho do correspondente", "não tenho tempo", "é material genérico", "como recebo o acesso?", "posso pagar no Pix?", "e se eu não gostar?" (garantia de 30 dias).
- Em formato sanfona (fecha e abre), pra não esticar a página.

### 2.6 Botão (CTA)
- **Repetir o botão de 3 a 4 vezes** (dobra, depois da prova, nos planos, no fim) [VEND] (Hotmart, 27/05/2026, recomenda pelo menos 3).
- O texto do botão diz o que acontece ("Quero o Mapa Completo"), não "Enviar".
- Botão grande, fácil de tocar com o polegar e com contraste. Baymard achou área de toque pequena em **todos** os sites testados no celular [ESP].
- **Botão fixo no rodapé:** comum, mas **não é ganho garantido**. Num teste A/B publicado, o botão fixo aumentou o "adicionar ao carrinho" e reduziu a compra, sem significância (Clean Commit [ESP], 7.948 visitantes). Em página de produto único, se for usar, é algo a testar, e não a primeira mudança.

### 2.7 Ordem das seções e tamanho
- **Ordem que o mercado usa** [VEND] (Hotmart, 27/05/2026): headline → subheadline → vídeo/texto curto → produto com benefícios → prova social → autoridade → oferta e preço → garantia → CTA final. Pra nós, colocar **"veja uma página real"** logo depois da dobra, porque demonstração é o que mais vende neste produto.
- **Longa ou curta?** Oferta simples e de pouco compromisso tende a ir melhor com página curta. Oferta cara ou complexa pede mais texto (CXL [ESP]: em B2B, a página curta deu +65% de agendamentos; nenhum formato vence sempre). Unbounce indica ~363 palavras como alvo em educação [3º]. **Pra R$27,90:** a dobra e as duas primeiras telas vendem sozinhas pra quem já veio "quente" do vídeo da Ana Paula. O resto (FAQ, detalhes) fica embaixo, pra quem precisa de mais. A conferência na casa já existe: copy longa perdeu nos criativos (corretores-aprendizados.md).
- **Sem "fundo falso":** a página não pode parecer terminada antes do fim (NN/g). Uma faixa cortada ou uma seta ajuda a mostrar que tem mais.

### 2.8 Transição pro checkout
- O botão leva **direto** ao checkout do plano escolhido, sem página no meio.
- O checkout repete nome do produto, preço e garantia (continuidade de novo). Pouca coisa pra preencher: o checkout médio tem 11,3 campos e 8 bastam [ESP] (Baymard, ver aula de 25/11).
- **Custo total visível antes:** 40% abandonam por custo extra e 12% por não ver o total antes (Baymard [ESP], 28/10/2026). Em produto digital não tem frete, mas o mesmo vale pro bump: o bump tem que estar claro e nunca pré-marcado.
- **Confiança:** 19% abandonam por não confiar em dar o cartão (Baymard). Com ~85% de Pix, a página tem que dizer "Pix ou cartão" e "acesso por e-mail na hora".
- **UTM:** o link do botão tem que levar as UTMs da UTMify até o checkout (senão a venda chega sem origem).

### 2.9 Velocidade (o que mais se paga em ticket baixo)
- **Metas oficiais (Core Web Vitals, percentil 75 das visitas)** [OF] (web.dev, atualizado 07/05/2025):
  | Métrica | O que mede | Bom | Ruim |
  |---|---|---|---|
  | LCP | quando aparece o maior elemento da 1ª tela | ≤ 2,5 s | > 4 s |
  | INP | quanto tempo a página demora pra reagir ao toque | ≤ 200 ms | > 500 ms |
  | CLS | o quanto as coisas pulam de lugar enquanto carrega | ≤ 0,1 | > 0,25 |
- **O que mais resolve** [OF] (web.dev, "The most effective ways to improve Core Web Vitals"):
  1. A imagem da dobra tem que estar **no HTML inicial**, com `fetchpriority="high"` e **sem** `loading="lazy"`. 35% das imagens LCP não estão no HTML inicial, e só 15% das páginas usam `fetchpriority`.
  2. **Todas as imagens com largura e altura definidas.** 66% das páginas têm imagem sem tamanho, e é isso que faz o texto pular (CLS).
  3. **Imagens em WebP/AVIF, no tamanho do celular** (~1080 px de largura no máximo). As de baixo da dobra com `loading="lazy"`.
  4. **Scripts de terceiros (pixel Meta, TikTok, UTMify, chat, contador) carregam depois da 1ª tela** (`defer`/`async`). Tag velha sai. Script pesado piora o INP.
  5. **Fontes:** no máximo 2 famílias e 2 pesos, com `font-display: swap`, de preferência hospedadas junto com a página.
  6. **CDN e cache** (TTFB baixo). Só 33% dos HTML são servidos por CDN.
- **Peso:** a mediana da web no celular é ~2,2 MB por página (HTTP Archive [ESP], 15/01/2026). A nossa regra (~1 MB) já é melhor que a média; o ganho agora está em **o que carrega primeiro**, não só no total.
- **Lovable (onde está a nossa página):** projetos antigos (React + Vite) são **SPA**: o visitante humano recebe um HTML vazio e a página só aparece depois que o JavaScript roda. Projetos criados a partir de 13/05/2026 usam **SSR** (TanStack Start), que manda o HTML pronto. Dá pra migrar um projeto antigo e republicar [OF] (docs.lovable.dev/features/seo). Numa SPA, a imagem da dobra não está no HTML inicial, que é exatamente o problema nº 1 da lista acima.
- **Como medir:** PageSpeed Insights na URL publicada, aba "Celular" (dados de campo quando houver volume, senão laboratório). A Lovable recomenda isso porque a revisão dela não roda mais Lighthouse [OF].

## 3. Números de referência (direção, não meta)
| Item | Número | Fonte e data |
|---|---|---|
| Velocidade × conversão | 0,1 s mais rápido no celular: +8,4% de conversão no varejo, +10,1% em viagens, +21,6% no avanço até o formulário em geração de leads | Deloitte/Google, "Milliseconds Make Millions", web.dev atualizado 24/06/2020 [ESP] (https://web.dev/case-studies/milliseconds-make-millions) |
| LCP × vendas (teste A/B) | LCP 31% melhor (8,3 → 5,7 s) = +8% vendas, +11% carrinho/visita | Vodafone, web.dev 17/03/2021 [OF/caso] (https://web.dev/case-studies/vodafone) |
| Abandono por lentidão | 53% das visitas no celular abandonadas se demora mais de 3 s (dado Google de 2016) | blog do Google, 26/02/2018 [OF] (https://blog.google/products/ads/speed-scorecard-impact-calculator/) |
| Atenção na página | 57% do tempo acima da dobra; 74% nas 2 primeiras telas | NN/g, 15/04/2018 [ESP] (https://www.nngroup.com/articles/scrolling-and-attention/) |
| Conversão mediana de landing | 6,6% geral; 8,4% educação; 2,2% imobiliário (a maioria é **lead em formulário**, não compra) | Unbounce, 2024 [3º] (https://unbounce.com/conversion-benchmark-report/education-conversion-rate/ · https://unbounce.com/industry/real-estate/) |
| Abandono de carrinho | 70,22% (média de 50 estudos) | Baymard, atualizado 28/10/2026 [ESP] (https://baymard.com/blog/cart-abandonment-rate-statistics) |
| Motivos de abandono | 40% custo extra · 19% não confia no cartão · 18% exige conta · 17% checkout longo · 17% erro/trava · 12% não vê o total | Baymard, 28/10/2026 [ESP] |
| Peso de página (mediana, celular) | ~2,2 MB; JavaScript ~646 KB | HTTP Archive Web Almanac 2025, 15/01/2026 [ESP] (https://almanac.httparchive.org/en/2025/page-weight) |
| Botão fixo no rodapé | +6,8% carrinho, −7,7% conversão, inconclusivo | Clean Commit, teste A/B [ESP] (https://cleancommit.io/ab-tests/mobile-bottom-sticky-add-to-cart-button/) |
- **Atenção:** não existe benchmark público confiável de "visualização ÷ clique" nem de "compra ÷ visualização" pra infoproduto low ticket no Brasil. A régua é **a nossa série histórica** (UTMify), que começa com ~92% de visualização por clique antes da página pesada.

## 4. Erros comuns
1. **Dobra que não repete o anúncio** (promessa diferente, preço diferente, cara diferente).
2. **Planos iguais com preços diferentes**, que confundem e tiram a razão de escolher o mais caro.
3. **Âncora "De R$X" e contador "encerra hoje" sem base real.** É risco no CDC, na Meta (práticas comerciais inaceitáveis) e na confiança, além de quebrar regra do Léo.
4. **Vídeo autoplay ou GIF pesado no topo**, imagem de 3000 px, carrossel na dobra.
5. **Scripts de rastreio no `<head>` bloqueando a 1ª tela.** Pixel duplicado (Meta via UTMify + Meta direto) dispara evento em dobro e pesa.
6. **Botão que abre outra página antes do checkout**, ou link de checkout que perde as UTMs.
7. **Depoimento genérico, inventado ou "+1000" sem conferir.**
8. **Rodapé sem dados do vendedor.** O Decreto 7.962/2013 (art. 2º) manda mostrar em local de destaque o nome empresarial, o CNPJ, o endereço e as condições completas da oferta. O art. 5º manda dizer como exercer o arrependimento [OF] (https://planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm).
9. **Mexer em tudo de uma vez** e não saber o que funcionou.

## 5. Como aplicamos aqui
### 5.1 Situação da auditoria
- **Não consegui abrir a página hoje** (https://mapavisualdofechamentoimobiliario.online/): a rede deste ambiente recusou o domínio e o pedido de permissão expirou. A auditoria abaixo usa a ficha `estudio/produtos/corretores.md` (lida da página em 23/11) e precisa ser **confirmada abrindo a página no celular** (Léo ou uma sessão com acesso ao domínio) e rodando o PageSpeed Insights.
- **Achados da ficha que já pedem atenção (23/11, a confirmar hoje):**
  1. 🔴 **Essencial lista os mesmos 6 itens do Completo.** O Essencial (R$27,90) deveria mostrar só o Mapa, com os 5 complementares riscados ou marcados "só no Completo". Hoje pode estar acontecendo uma de duas coisas: (a) quem compra o Essencial esperando os 6 itens recebe só o Mapa (risco de reclamação, reembolso e CDC, porque a oferta vincula), ou (b) a página não dá motivo pra pagar R$10 a mais. Os ~85% de Completo mostram que a maioria escolhe o Completo mesmo assim. O risco maior está nos ~15% que compram o Essencial achando que levam os 6 itens. **Isso pesa ainda mais a partir de hoje: o C10 ("Menos de 30 reais") manda gente direto pro preço do Essencial.**
  2. 🔴 **Contador "esta condição encerra hoje".** Se reinicia todo dia, é urgência falsa: fere a regra do Léo e o CDC art. 37. Tirar, ou trocar por algo verdadeiro ("acesso imediato no e-mail", "garantia de 30 dias").
  3. 🟡 **Âncora "De R$133,40" no Completo e bumps riscados "de R$19,90".** Confirmar com o Léo se esses valores já foram praticados ou se são a soma real dos itens vendidos separado. Se não forem, é "de/por" falso.
  4. 🟡 **"Mais de 1000 corretores já adquiriram".** Conferir com a Kavoo/UTMify se é verdade hoje (número absoluto só no privado; na página pode ficar se for real).
  5. 🟡 **Headline fala de "formas de aquisição"**, mas os criativos que vendem falam de "depois do sim", de "responder o cliente" e de "não perder a venda". Message match fraco com a maioria dos anúncios.
  6. 🟡 **Página em Lovable**: descobrir se o projeto é SPA (React + Vite, antigo) ou SSR (TanStack, criado depois de 13/05/2026). Se for SPA, migrar pra SSR é o maior ganho de LCP possível sem mudar nada no visual (não muda a oferta, mas é mudança na página: OK do Léo).
  7. ⚪ **Risco operacional (fora da página):** "Kavoo vence 01/12" (CEREBRO/conselho 30/11). Se a cobrança da Kavoo cair, o checkout para e toda a verba vira clique perdido. Confirmar hoje que o checkout abre.

### 5.2 Checklist de auditoria (rodar no celular, em 4G, aba anônima)
| # | Item | Como conferir | Certo quando |
|---|---|---|---|
| 1 | Dobra | Abrir pelo link do anúncio | Mostra "para corretores", headline de resultado, imagem real do Mapa, garantia e botão, sem rolar |
| 2 | Message match | Comparar com 3 criativos no ar (DD 10, LC 8, C10) | Mesma promessa; se o anúncio fala de preço, a dobra mostra "R$27,90" |
| 3 | Planos | Ler as duas caixas | Essencial = só o Mapa; Completo = Mapa + 5; diferença visível |
| 4 | Âncora e urgência | Perguntar ao Léo a origem de "De R$133,40", "de R$19,90" e do contador | Tudo verdadeiro, ou removido |
| 5 | Prova | Rolar até a 2ª tela | Páginas reais legíveis; Ana Paula com foto e credencial; número de compradores real |
| 6 | Garantia | Procurar o selo | "Garantia de 30 dias" perto do preço e do botão final, sem "reembolso" |
| 7 | FAQ | Abrir as perguntas | 5–7 objeções da ficha respondidas, incluindo "como recebo" e "Pix" |
| 8 | Botões | Contar e tocar em todos | 3–4 botões, grandes; cada um abre o checkout do plano certo, com UTMs na URL |
| 9 | Checkout | Ir até a tela de pagamento sem pagar | Mesmo nome, preço e garantia; bumps desmarcados; Pix e cartão; poucos campos |
| 10 | Rodapé legal | Rolar até o fim | Razão social, CNPJ, contato, como pedir o arrependimento (Decreto 7.962, arts. 2º e 5º) |
| 11 | Velocidade | PageSpeed Insights, aba Celular | LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1; ≤ ~1 MB no 1º carregamento |
| 12 | Imagem da dobra | PageSpeed: "LCP request discovery" | Imagem no HTML inicial, `fetchpriority=high`, sem lazy, WebP |
| 13 | Scripts | PageSpeed: "terceiros" | Pixel Meta só uma vez (UTMify ou direto, não os dois), TikTok/UTMify com `async`/`defer` |
| 14 | Pixels e eventos | Gerenciador de Eventos | PageView na página, InitiateCheckout no clique, Purchase sem duplicar |

### 5.3 Métricas a acompanhar (sempre em %; absolutos só no `carnucci-dados`)
- **Visualização da página ÷ clique no link** (Meta: visualizações da página de destino ÷ cliques no link). Régua: ~92% antes da página pesada; abaixo de ~85% = página lenta ou quebrada.
- **Início de checkout ÷ visualização da página** (InitiateCheckout ÷ visualização). Mede a página: dobra, prova, oferta.
- **Compra ÷ início de checkout** (UTMify/Kavoo). Mede o checkout e o Pix (Pix gerado e não pago entra aqui).
- **Mix de planos:** % Essencial × % Completo. Se a página for corrigida (Essencial só com o Mapa), esse número mostra se a âncora segura.
- **LCP / INP / CLS no celular** (PageSpeed), uma vez por semana e depois de toda mudança na página.
- **Por criativo:** as mesmas três passagens por anúncio. Criativo com boa visualização e pouco início de checkout = message match ruim entre aquele anúncio e a página.

### 5.4 Hipóteses de teste (só propostas: nada muda sem OK do Léo; um teste por vez)
1. **Corrigir os planos (Essencial só com o Mapa, complementares marcados "só no Completo").**
   - Hipótese: deixa a oferta honesta (tira o risco de CDC/reembolso) e dá motivo claro pro Completo, sem derrubar a compra ÷ visualização.
   - Antes de testar: confirmar com o Léo o que o Essencial entrega hoje. **Se entrega só o Mapa, não é teste, é correção** e entra assim que ele aprovar.
   - Regra de decisão, escrita antes: manter se, depois de 14 dias **e** pelo menos 100 compras, a compra ÷ visualização não cair mais que 10% em relação aos 14 dias anteriores e o % de Completo ficar ≥ 70%. Se o % de Completo cair abaixo de 70%, reforçar a diferença visual entre os planos antes de mexer em preço.
2. **Dobra com message match por família de criativo** (variante com a headline "do aceite às chaves / o que fazer depois do sim" × headline atual).
   - Hipótese: a dobra alinhada aos criativos que vendem aumenta o início de checkout ÷ visualização.
   - Regra: A/B 50/50 na mesma campanha (se a Lovable ou a UTMify permitir dividir o tráfego), pelo menos 1.000 visualizações por braço e 14 dias. Vence se o início de checkout ÷ visualização subir ≥ 15% relativo **e** a compra ÷ visualização não cair. Empate = fica a mais simples.
3. **Velocidade: migrar a página pra SSR (se for SPA) e arrumar a imagem da dobra + scripts com `defer`**, sem mudar texto nem oferta.
   - Hipótese: LCP ≤ 2,5 s no celular sobe a visualização ÷ clique e a compra ÷ clique.
   - Regra: comparação antes/depois (7 dias × 7 dias, mesmos criativos e mesma verba, sem outra mudança junto). Manter se a visualização ÷ clique subir ≥ 3 pontos ou o LCP de campo cair ≥ 30% sem piorar a compra ÷ visualização. Se piorar a compra, voltar a versão (Lovable guarda histórico).
- **Ordem sugerida:** 1 (honestidade e risco agora) → 3 (técnico, não mexe em copy) → 2 (copy).

## 6. Fontes
**Oficiais [OF]**
- web.dev, "How the Core Web Vitals metrics thresholds were defined" (publ. 21/05/2020, atual. 07/05/2025): https://web.dev/articles/defining-core-web-vitals-thresholds
- web.dev, "The most effective ways to improve Core Web Vitals": https://web.dev/articles/top-cwv
- web.dev, caso Vodafone (17/03/2021): https://web.dev/case-studies/vodafone
- web.dev, "Milliseconds make millions" (Deloitte; atual. 24/06/2020): https://web.dev/case-studies/milliseconds-make-millions
- Google blog, Speed Scorecard e Impact Calculator (26/02/2018): https://blog.google/products/ads/speed-scorecard-impact-calculator/
- Lovable Docs, SEO e renderização (SSR em projetos desde 13/05/2026): https://docs.lovable.dev/features/seo.md
- Decreto 7.962/2013 (comércio eletrônico): https://planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm
- CDC (art. 37, publicidade enganosa): https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- Meta, Práticas comerciais inaceitáveis: https://transparency.meta.com/policies/ad-standards/fraud-scams/unacceptable-business-practices/

**Especialistas e pesquisa [ESP]**
- NN/g, "Scrolling and Attention" (15/04/2018): https://www.nngroup.com/articles/scrolling-and-attention/
- Baymard, abandono de carrinho (atual. 28/10/2026): https://baymard.com/blog/cart-abandonment-rate-statistics
- Baymard, usabilidade no celular: https://baymard.com/blog/mobile-commerce-design
- HTTP Archive, Web Almanac 2025, Page Weight (15/01/2026): https://almanac.httparchive.org/en/2025/page-weight
- CXL, "Long form or short form?": https://cxl.com/blog/long-form-or-short-form/
- Clean Commit, A/B de botão fixo no celular: https://cleancommit.io/ab-tests/mobile-bottom-sticky-add-to-cart-button/
- Jon Loomer, Landing Page View: https://www.jonloomer.com/glossary/landing-page-view/
- KlientBoost, message match: https://www.klientboost.com/cro/message-match/
- Hormozi, equação de valor: `agencia/conhecimento/HORMOZI.md` §2

**Benchmarks de terceiros e vendedores [3º]/[VEND]**
- Unbounce, Conversion Benchmark Report 2024, educação (atual. 05/11/2024): https://unbounce.com/conversion-benchmark-report/education-conversion-rate/
- Unbounce, imobiliário (atual. 02/09/2024): https://unbounce.com/industry/real-estate/
- Hotmart, "Página de vendas" (27/05/2026): https://hotmart.com/pt-br/blog/pagina-de-vendas

**Internas**
- `estudio/produtos/corretores.md` (ficha da página, 23/11) · `corretores-aprendizados.md` · `DESIGN-CORRETORES.md` · `conhecimento/09-numeros.md` · `memoria/decisoes.md` (01/12: C10 com preço; só Corretores no pago) · `carnucci-dados/desempenho/semanal.md` (só %).
