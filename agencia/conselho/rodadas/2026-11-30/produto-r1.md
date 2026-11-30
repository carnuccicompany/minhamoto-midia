# Tony Stark (Produto) · r1 · 30/11/2026
Código lido hoje (`git log`): último commit de app é d4942b2 (25/11), versionName 1.0.2. Mas o Play de 29 e 30/11 mostra 1.0.3: não sei que build é essa.

**(a) Fios**
- F-005 (1★ Android): virou o meu assunto da semana. 2 das 3 avaliações do Play de 30/11 são "não entra depois do cadastro/login" (ultimas.json); lojas-1 conta 4 de 5. Hipótese a provar, não causa: o cadastro tem CAPTCHA Turnstile que falha fechado (captcha.ts, turnstile.tsx) e a Cloudflare tem página própria pra WebView (https://developers.cloudflare.com/turnstile/get-started/mobile-implementation; só vi o título, não li). Sem log, é chute.
- F-001 (medição): só existe `af_complete_registration`; cadastro ~90% (master-2) e zero pagante. Sem `paywall_view` não sei se o buraco é antes ou depois do paywall. Pergunta B segue com o Davi.
- F-008: o dia 1 só ensina se o instalador chega ao paywall. No Android (~3 em 4 instalações) hoje ele pode nem chegar. Ver (c).

**(b) Número da semana:** meta de assinantes pagos novos em 0% do alvo em 23 a 29/11 e 0,0% em 30/11 (merito/metas.json). Funil por etapa: só cadastro tem dado; paywall, pago e renovação sem evento. Falta `resumo-pct.json` e o carnucci-dados. Minha própria régua: aceite 60% na Folha de 27/11 (2 devoluções por item faltando).

**(c) Iniciativa que escolhi: "Android entra".** Se a pessoa não entra, nenhum paywall, preço ou anúncio vende. Hipótese: parte relevante dos instaladores do Android morre entre cadastro e home por falha de entrada, não por falta de interesse. Número esperado: % de cadastros Android que chegam ao paywall subir até igualar o iOS; valor não chuto, a baseline vem do Turing (master-2). Preciso: caminho provado no código (Jobs), versão real nas lojas (Léo), log de erro de entrada do Davi. Mato se a causa sair fora do app (servidor) ou se iOS e Android chegarem ao paywall na mesma %. A P-001 (plano após o cadastro) espera: não adianta encurtar caminho que trava no meio.

**(d) Demandas criadas:** D-20261130-produto-1 (Jobs: caminho cadastro>paywall no Android com arquivo:linha, P1 01/12 20h; cópia Stark); D-20261130-produto-2 (Shelby: o Léo confere no Play Console se a 1.0.3 existe e que commit é, P1 01/12 20h; cópia Bezos e Turing).

**(e) Cobranças:** D-20261127-produto-1 (Jobs, varredura de palavra de teste na P-001) venceu hoje 18h com cobrança 1: Jobs, entrega até amanhã. Eu devo D-20261130-lojas-1 (P1, 01/12 12h) e D-20261130-master-4 (workflows, 01/12 18h): entrego com a produto-1 do Jobs, não antes de ler o pronto_quando de novo. Me atrasam: dados-2 e D-20261124-produto-3 (Davi, bloqueadas, pergunta B e versão nas lojas), D-20261126-produto-3 (Turing, 1ª leitura em %, bloqueada), D-20261127-produto-2 e D-20261124-produto-5 (Turing, 01 e 04/12).

**(f) Equipe:** Jobs entrega (4 propostas aceitas de primeira na semana, boletim 27/11) mas a produto-1 de 27/11 está vencida. Eu estou devendo aceite: 60%.

**(g) Perguntas ao Léo:** 1) A 1.0.3 existe no Play? (sim/não e data). 2) O Davi tem log de erro de login do Android em algum painel? (sim/não). 3) A tela de CAPTCHA já foi vista travando em algum celular de teste? (sim/não).
