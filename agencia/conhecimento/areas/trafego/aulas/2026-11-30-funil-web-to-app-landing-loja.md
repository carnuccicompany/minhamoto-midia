# Aula 30/11/2026 · Funil web-to-app pago: anúncio → landing → loja → compra no app

Setor: Tráfego (Escobar). Professor-chefe. Por que agora: desde 26/11 (decisão do Léo) o MinhaMoto anuncia pra **landing → loja**, otimizando **IC (clique pro botão da loja, Pixel Novo)**; a compra acontece no app (AppsFlyer → Meta, fb_mobile_purchase, desde 26/11). Esta aula diz como o top 1% mede, otimiza e decide quando trocar de evento nesse funil.

## 1. O que é
Web-to-app = o clique do anúncio cai numa página web antes da loja. Duas variantes:
- **A) Landing + loja (o nosso caso):** a página explica e manda pra App Store/Play; a compra é na loja (comissão da loja).
- **B) Funil web com pagamento no web:** a pessoa paga no site (Stripe etc.) e depois baixa o app e "resgata" a assinatura. Não usamos (e dentro do app a compra tem que ser pela loja).
Fonte: Airbridge, "Web-to-App Funnels Explained" (publicado 14/05/2026, atualizado 19/11/2026) https://www.airbridge.io/en/blog/web-to-app-funnels-explained · RevenueCat, Web-to-App Funnels Handbook https://www.revenuecat.com/guides/web-to-app-funnels

## 2. Por que funciona (e quando não)
- A web devolve à atribuição o que o SKAdNetwork da Apple não dá: cookie + UTM no clique (Airbridge).
- Funciona melhor quando o valor **precisa ser explicado** (app com várias funções, "tudo num lugar só"); perde quando o valor é óbvio na própria página da loja, porque é um passo a mais (Airbridge; RevenueCat Handbook cap. 9: app utilitário que "se explica em segundos" tende a perder com o passo extra).
- Recomendação de quem testa: **tratar como teste, não como virada** — 10–20% de uma campanha pela landing, comparando assinatura e retenção de 90 dias contra a base (Airbridge).
- Comparação Adapty citada pela Airbridge (16 mil+ apps, modelo B, pagamento no web): conversão download→pago 1,65% direto no app vs 1,13% web; retenção mês 1 48,2% vs 84,5%; mês 6 30% vs 20%. **Não serve de régua pra nós** (modelo diferente, sem teste grátis, média de outros apps), só mostra que o web muda o perfil de quem compra: medir retenção, não só a primeira compra.

## 3. Como o top 1% mede (cadeia de números)
Placar por etapa (RevenueCat Handbook cap. 8 e 9, adaptado ao modelo A):
1. **Clique → sessão na landing** (sessões ÷ cliques na página de destino). Diferença grande = link quebrado, página lenta, redirecionamento, consentimento.
2. **Sessão → IC** (clique no botão da loja ÷ sessões). Mede a promessa da página.
3. **IC → instalação** (AppsFlyer, OneLink com UTMs: Android exato, iOS parcial — decisão de 26/11).
4. **Instalação → compra paga** (RevenueCat = verdade; AppsFlyer = atribuição).
5. **Receita numa janela fixa** (dia 7 ou dia 30) e **retenção** (renovação do 1º mês) como guarda-corpo.
Tabela de diagnóstico (RevenueCat cap. 9): cliques bons e sessões baixas → destino lento/quebrado; muita saída na 1ª tela → promessa do anúncio ≠ página; compra boa e receita depois fraca → tráfego ruim, criativo que promete demais, ativação; evento no RevenueCat mas pouco crédito na Meta → identificadores, janela, mapeamento.

## 4. Sinal: um evento de compra só
- RevenueCat recomenda mandar à Meta os **eventos padrão de assinatura** pela Conversions API e **um único remetente autorizado** da compra: se pixel/CAPI web e outro integrador mandam a mesma compra, escolher um e deduplicar (cap. 7 e 8: "designate one authoritative purchase signal").
- "Entrega com sucesso só quer dizer que a Meta aceitou o evento"; o relatório do Events Manager pode levar até 24 h (cap. 7).
- Eventos de "passo do funil" são diagnóstico; a Meta não usa pra otimizar (cap. 7).

## 5. Qual evento otimizar e quando trocar (regra da casa, com base na Meta)
- A Meta pede ~50 conversões/semana por conjunto pra sair do aprendizado (nossa aula de 25/11). Com verba pequena, **compra no app não dá volume**; por isso o IC (proxy de intenção) — decisão do Léo, 26/11.
- Risco do proxy: a Meta acha quem **clica no botão**, não quem **paga**. O proxy só presta se a taxa IC→compra paga ficar estável entre anúncios/conjuntos.
- **Gatilho pra propor troca pra compra (campanha de app ou conversão de app):** (a) "Compra" aparecendo no dataset do app; (b) compras atribuídas por semana na conta perto de 50 por conjunto planejado (conta: verba semanal ÷ custo por assinante pago alvo); (c) IC→compra variando muito entre anúncios (o proxy está enganando). Sem (a)+(b), manter IC e julgar por **custo por assinante pago** (regra do Shelby, 26/11).
- O que não fazer: otimizar instalação ou "abrir app" (traz o pior público); otimizar StartTrial (o app não tem teste grátis; nunca dispara).

## 6. Erros comuns
- Julgar a campanha pelo custo por IC. IC é volume; a régua é custo por assinante pago (RevenueCat), com a janela escrita.
- Usar `utm_content` pra variante de página e de criativo ao mesmo tempo (mistura tudo). Página = `utm_term`/`af_sub1`; criativo = `utm_content` (entrega do Escobar em D-20261126-mercado-2).
- Landing pesada (já aconteceu: clique→página caiu de ~92% pra ~75% com página de ~25 MB).
- Promessa do anúncio diferente da página (saída na 1ª tela).
- Duas fontes mandando compra pra Meta (contagem em dobro ensina errado o algoritmo).
- Escalar antes de testar o caminho inteiro num aparelho de verdade: clique → landing → loja → compra → evento chegou (RevenueCat cap. 9).

## 7. Como aplicamos aqui (regras práticas)
1. Placar do MinhaMoto por anúncio, em %: clique→sessão, sessão→IC, IC→instalação, instalação→assinante pago, e custo por assinante pago no privado.
2. Antes de cada verba nova: teste ponta a ponta em iPhone e Android (URL com UTMs, OneLink, compra sandbox, evento no Events Manager e no AppsFlyer).
3. **Um remetente de compra pro dataset do app.** Hoje: AppsFlyer → fb_mobile_purchase (26/11). Se a integração Meta do RevenueCat também estiver ligada, desligar uma ou deduplicar (demanda D-20261130-professor-1).
4. Troca de IC → compra só com os gatilhos da §5 e OK do Léo; nunca por achismo.
5. Guarda-corpo: renovação do 1º mês por origem (landing x orgânico) assim que existir; criativo que traz compra que não renova é criativo que promete demais.
6. Teste de página: uma variável por vez, A/B antes de A/B/C/D (RevenueCat cap. 9).

## Fontes
- RevenueCat, Web-to-App Funnels Handbook, cap. 7 (URL e conectores) https://www.revenuecat.com/guides/web-to-app-funnels/paid-tools · cap. 8 (medição) https://www.revenuecat.com/guides/web-to-app-funnels/measuring-paid · cap. 9 (validar e lançar) https://www.revenuecat.com/guides/web-to-app-funnels/launch-paid (lidos em 30/11/2026)
- Airbridge, Web-to-App Funnels Explained (atualizado 19/11/2026) https://www.airbridge.io/en/blog/web-to-app-funnels-explained (fornecedor de MMP: interesse comercial)
- Casa: decisoes.md 26/11 e 27/11; LICOES.md 26/11 e 27/11; aula 2026-11-25 (50 conversões/semana).
