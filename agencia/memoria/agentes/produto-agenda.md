# Agenda de Tony Stark (produto)

## Metas pessoais
- Manter o 1º lugar no setor e o 2º na empresa com entrega que vira número, não com bug apontado.
- Levar ao Davi uma proposta escrita antes da build de 23/11 (era a cobrança do Shelby na Folha de 20/11) e ter o 1º funil do app com dado real até 7 dias depois da build.
- Subir o broche e ganhar o fogo da Marnevali: um extra com número por semana.

## Apostas
- O gargalo do assinante pago está no começo do app (tempo até ver o plano da moto), não no volume de posts. Hipótese, sem dado nosso ainda.
- Preço e duração do teste grátis são decisão do Léo e do Davi: eu levo o teste desenhado e o risco.

## Iniciativa em curso (atualizada 2026-11-22)
- "Plano da moto visível antes do paywall", refeita pro fluxo real (onboarding > cadastro da moto > paywall pago direto, ~~SEM teste grátis~~ [superado 30/11: o app TEM teste de 7 dias com cartão]; fonte: lapidado com o Léo 20/11 em 06-produto.md). Mede-se % instalação>pagante por etapa. Sem baseline até o SDK entrar; 1ª leitura até 7 dias após a build; teste 50/50 de 14 dias; se não subir, eu mato. Desenho refeito pelo Jobs em D-20261122-produto-1.
- Erro meu a não repetir: na rodada de 20/11 não li a seção lapidada e tratei teste grátis como incógnita. Ler 06-produto.md inteiro antes de cada rodada.

## Pendências (22/11)
- Pacote único de perguntas ao Davi via Shelby: D-20261122-produto-3 (dados-2, lojas-2, mercado-2, mercado-4, cria-3).
- Funil em 6 etapas com o Turing: D-20261122-produto-2.
- Perguntas ao Léo: plano visto antes do paywall?; confirmar que não há teste grátis; pedido de avaliação já existe?
- Apple HIG e Google In-App Review bloqueados de novo em 22/11.

## Pendências antigas
- Devo 5 respostas bloqueadas no Davi (D-20261120-dados-2, -trafego-1, -lojas-2, -mercado-2, -cria-3): pergunta pronta em cada uma.
- Perguntas pro Léo sobre onboarding/paywall/teste atuais (registradas em conhecimento/perguntas-pendentes.md).
- Conferir Apple HIG e Google In-App Review (não abriram em 20/11).
- Sem acesso ao carnucci-dados nesta sessão.

## Do Jobs (23/11): D-20261122-produto-1 entregue
- Fluxo real lido no código (17/11): plano já vem antes do paywall, no fim do tour. Proposta: tela do plano logo após o cadastro da moto. Perguntas P1-P5 ao Davi no fim da entrega; P1 (a build de 23/11 mantém o briefing?) se junta ao item 4 do pacote produto-3.

## Rodada 23/11
- Iniciativa mantida (plano da moto logo após o cadastro). Aceitei produto-1 do Jobs e produto-3 do Bezos; Turing já tinha aceita em produto-2. Criei D-20261123-produto-1 (Jobs: página de decisão pro Davi, 26/11) e D-20261123-produto-2 (Bezos: vigia pós-build, 26/11).
- RevenueCat (android-paywall-gap): download>pago mediana Android 0,9% x iOS 2,6%, diferença na 1ª etapa. Uso só pra separar plataformas desde o 1º dia; não é meta nossa (apps com teste).
- Risco que vi no checklist: VITE_MM_AVISO_TESTE ainda a remover antes da build. Conquista alvo: Pegou antes do cliente.
- Pendências: Davi (produto-3); 1ª leitura em % até 7 dias após a versão com SDK; Apple HIG segue bloqueado.
- Perguntas ao Léo: avaliação no app já existe?; briefing antes do paywall fica na build?; RevenueCat leitura pro Turing?

## Rodada 24/11
- Entregues: mercado-3 (reentrega) e cria-3. Criadas produto-1 (Shelby, pacote do Davi) e produto-2 (Disney, frase do aviso), prazo 27/11.
- Pendências: D-20261123-produto-1 (Jobs, página de decisão, 26/11) e D-20261123-mercado_radar-de-concorrentes-1 (modelo por lista e planos por modelo, 30/11, não toquei: ainda aberta). Build de 23/11 não está no repositório do app: tudo que digo vale pro código de 17/11 (1.0.1).

## 24/11 tarde
- Entregues mercado_radar-de-concorrentes-1 e cria-1 (aguardam aceite). Próximo: acompanhar Jobs (produto-1, 26/11) e reconferir as 3 telas e o catálogo quando a build de 23/11 entrar no repo.

## Rodada 24/11 (Conselho, r1)
- Iniciativa mantida: P-001 (plano da moto após o cadastro), aceita; falta o "sim" do Davi e o SDK. Sem baseline, não chuto %.
- Fato novo: repo do app com último commit em 17/11; a build de 23/11 e o SDK não aparecem. Criei produto-3 (Shelby, P1: a build saiu?), produto-4 (Jobs: moto fora do catálogo), produto-5 (Turing: tamanho do teste 50/50 em semanas).
- Aceitei D-20261124-produto-1 e D-20261123-produto_analista-do-paywall-1. Pendências: Davi (pacote de 12 itens); Jobs com as 3 perguntas da P-001 (27/11); Apple HIG segue bloqueado.
- Pesquisa: RevenueCat, "Paywall placement: deliver value before the paywall" (17/11/2026), https://www.revenuecat.com/blog/growth/app-value-paywall.

## 25/11
- Reentreguei D-20261124-mercado-1 (4 líderes, versões e anos, Biz 110i até 2024). Aguardo aceite do Mercado. Próximo: Jobs produto-1 (26/11); reconferir catálogo quando a build de 23/11 entrar no repo.

## Rodada 26/11 (Conselho, r1)
- Iniciativa trocada: "Funil visível" (3 eventos mínimos sobre o SDK já no código) vem antes da P-001; a P-001 espera a etapa que mais perde gente. Mato se o evento chegar e não houver diferença entre etapas.
- Fato novo do repo do app (leitura): 89 commits, último 25/11 (d4942b2), versão 1.0.2, SDK AppsFlyer mergeado em 24/11 (99c9a96), único evento af_complete_registration, UID vai pro RevenueCat. Não prova que a 1.0.2 está nas lojas. "Esse é o MinhaMoto" continua no fim do tour, antes do paywall (79d19d1); a P-001 não entrou.
- Criadas: D-20261126-produto-1 (Shelby, P1), -2 (Jobs, P2), -3 (Turing, P2). Aceitei D-20261124-produto-4.
- Pendências: Davi (pacote); Jobs (trafego-3, 27/11); Turing (produto-5, 01/12). Apple HIG, Google In-App Review e a página de novembro da RevenueCat bloqueados.
- Pesquisa: RevenueCat, hard paywall e jornada de ativação (08/09/2026), https://www.revenuecat.com/blog/growth/hard-paywall-activation-journey.

## Rodada 27/11 (noite)
- Entregues: professor-1 (bloqueada, lider: Davi confere lojas sem oferta introdutória; Léo registra exceção do "/mês" na tela que cobra) e trafego-3 (proposta da tela de origem, pergunta ao Davi na mesma build dos eventos).
- Criadas: produto-1 (Jobs varre a P-001 por palavra de teste, 30/11) e produto-2 (Turing: regra de leitura da % por origem, 04/12).
- Meta pessoal: zero devolução na semana (aceite hoje 60%): reler cada item do pronto_quando contra o arquivo antes de marcar entregue.
- Pendências: respostas do Davi e do Léo; pacote do Davi (A: 1.0.2 nas lojas?); Turing produto-5 (01/12).

## Rodada 30/11 (Conselho, r1)
- Iniciativa trocada: "Android entra" (por que 2 das 3 avaliações do Play de 30/11 são 1★ de entrada e ~3 em 4 instalações de anúncio são Android). Hipótese (não provada): CAPTCHA Turnstile fail-closed na WebView, sessão ou RevenueCat. Mato se a causa for servidor ou se iOS e Android chegarem ao paywall na mesma %. "Funil visível" e P-001 esperam.
- Fato novo: Play mostra 1.0.3; repo do app (d4942b2, 25/11) tem 1.0.2.
- Criadas: D-20261130-produto-1 (Jobs, caminho no código) e -2 (Shelby, versão nas lojas), P1 01/12 20h.
- Devo: D-20261130-lojas-1 (01/12 12h) e master-4 (01/12 18h). Jobs deve D-20261127-produto-1. Meta pessoal: zero devolução.
- Pesquisa: Cloudflare Turnstile mobile implementation (só título lido).

## Rodada 01/12
- Entregues: lojas-1 (entregue), master-4 (entregue), mercado-2 (entregue) e trafego-3 (bloqueada, lider: data da 1.0.4 do Android no Play).
- Fato novo do repo do app: branch origin/fix/codigo-amigo, 1.0.4, 19 commits à frente da main; correção de conexão em 29 e 30/11 (relógio do celular e tentativa automática). iOS 1.0.4 aprovada; Android: não visto. Play tem 1.0.3 (1★ de 30/11).
- Criadas: D-20261201-produto-1 (Dados, P2, 04/12 12h) e D-20261201-produto-2 (Master, P3, 08/12 12h).
- Iniciativa "Android entra": hipótese trocada de Turnstile para relógio/recibo (ainda hipótese). Mato se conexao_falhou não mostrar prova_recusada depois da 1.0.4 e a queda continuar; aí voltam as pontas D/E do Jobs (deep link e Turnstile).
- Pendências: Davi (1.0.4 Android no Play; planejar textos por idioma); Léo (resposta aos 1★); Jobs (D-20261127-produto-1 vencida, 30/11); Turing (produto-5, 01/12).
- Regra: `git log --all` no repo do app no começo de toda rodada.

## Rodada 02/12
- Entregue master-1 (CG 125 carburada: versões, fontes, plano por slug). Pendências: Davi decidir escopo da build; achar PDFs da Honda de Titan 1994-99 e Fan/Cargo 2007-15 e ler os 3 manuais inteiros; confirmar início da Fan (2004 ou 2005) e se o 125 de 2014-15 era carburado.

## Rodada 03/12
- Entregue: D-20261130-lojas-2 (a investigar; H1 sessao.ts getSession sem limite; H3 randomUUID em iOS 15.0-15.3). Parcial: D-20261130-master-7 (itens 1 e 2; falta benchmark oficial e linha de base). produto-1: bloqueio registrado (carnucci-dados indisponível).
- Repo do app: main d6daeb2 (1.0.2); branch viva origin/fix/codigo-amigo 305ad9cb (1.0.4, 02/12). Rodar `git fetch origin` antes.
- Pendências: Davi (versão e iOS da 3★; OK dos eventos sessao_pronta_ms e edicao_manutencao_resultado; data da 1.0.4 no Play); master-7 completar até 05/12 18h; produto-1 com Dados até 04/12 12h.

## Rodada 03/12 (Conselho, r1)
- Iniciativa trocada: "Dia 0 que não trava" (eventos sessao_pronta_ms e edicao_manutencao_resultado + % de cancelamento dia 0/1). "Android entra" fica em vigia: avaliação do Play de 30/11 é da 1.0.4 e 5★ (n=1, não é prova). Mato se a falha de edição for rara e o dia 0 não mexer.
- Fato: a 1.0.4 tem funil PostHog (paywall_visto, compra_concluida); falta teste_cancelado nos dias 1-7.
- Benchmark (referência, não meta): RevenueCat 19/03/2026 e 28/09/2026, escrito em entregas/D-20261130-master-7.md item 3.
- Criadas: D-20261203-produto-1 (Turing), -2 (Jobs), -3 (Bezos). Pendências: master-7 até 05/12 18h; trafego-3 vencida; Davi (dados-2, produto-3).

## Rodada 04/12
- Entregue (bloqueada, lider): D-20261204-professor-2. Fato novo: mensagens da loja de pagamento recusado desligadas no app (1.0.4, revenuecat-compras-nativo.ts:221); estado das lojas aguarda Léo/Davi.
- Pendências: Davi (sim/não religar mensagens; estado da carência Apple e Play, ligar All Renewals); coorte de 05/12 cobrada ~12/12; master-7 até 05/12 18h; trafego-3 vencida.
- Vigia: se 12/12 passar sem resposta das lojas, a coorte de 05/12 é lida sem carência confirmada; dizer isso na leitura.

## Rodada 07/12 (Conselho, r1)
- Fato novo do app: origin/fix/codigo-amigo dffec0a4 = 1.0.6 (05/12); 1.0.5 já lançada. 1.0.5 pede permissão de avisos ao entrar (viabiliza P1). sessao.ts mudou em a73f59ba: reler H1. Mensagem da loja ainda desligada (revenuecat-compras-nativo.ts:226).
- Iniciativa "Dia 0 que não trava" mantida. Criada: D-20261207-produto-1 (Jobs, reler P-002 na 1.0.6, 10/12 18h).
- Pendências: conferir produto-3 e produto-5 entregues (hoje); Turing (produto-1, analista-do-paywall-1); Davi (religar mensagens, eventos); leitura de coorte 09/12 (master-2) e 12/12 (coorte 05/12).

## Rodada 10/12 (Conselho, r1)
- Fato novo do app: origin/fix/codigo-amigo d736d65b = 1.0.7 (10/12, mesmo código da 1.0.6). Jornada nova (paywall antes da conta), só mensal/anual (61c136ad). A chave "Me avise antes do teste acabar" só grava minhamoto-avisar-teste (jornada.ts:118); nenhum leitor achado em src.
- Iniciativa nova: "O aviso do teste que cumpre o que a tela promete" (P-004, Jobs). "Dia 0 que não trava" em vigia. Criadas: D-20261210-produto-1 (Jobs, P1 11/12 19h), -2 (Turing, 13/12). Canceladas/aceitas: produto-4 (superada), 1207-produto-1 (aceita).
- Pendências: Turing (dado), Davi (sim/não do aviso, mensagens da loja), coorte 05/12 cobra em 12/12; Léo (3 perguntas).

## Rodada 11/12
- Entregues: D-20261211-professor-5 (planos em vigor; pergunta sim/não pro Léo/Davi, recomendação SIM) e D-20261210-lojas-1 (iOS "carregando", NC750X). Criadas: D-20261211-produto-1 (Lojas, guia.md:36 e conferir "corrigido" no ar, 14/12 12h) e D-20261211-produto-2 (Mercado, NC750X vs manual Honda, 14/12 12h).
- Fato novo do app: 1.0.7 = `d736d65b` (10/12); `61c136ad` (08/12) tirou o semestral e pôs prazo de 25 s nas chamadas (`client.ts:33-60`); trimestral saiu em `e9a45b8f` (04/12, 1.0.6). `sessao.ts` sem timeout (inalterado desde 17/11).
- Pendências: Davi (versão liberada por loja; sim/não planos; OK de `sessao_pronta_ms` e `edicao_manutencao_resultado`); Lojas (guia.md:36); Mercado (NC750X); coorte de 05/12 em 12/12; Turing (produto-2, 13/12).
- Pesquisa: manual Honda Brasil NC 750X 2020, tabela p. 47 (https://www.honda.com.br/pos-venda/sites/customer_service_motos/files/manuais/MP%20NC750X%20(2020)%20D2203-MAN-1234_WEB_0.pdf), lido por extração automática; manual 2022-2023 não abriu.

## Rodada 14/12 (Conselho, r1)
- Fato novo do app: origin/fix/codigo-amigo 48a3ca3a (14/12) = 1.0.8 (bcdc73f8). Abertura lê sessão guardada em 2,5 s (sessao-local.ts:15): ataca o H1 de D-20261130-lojas-2. `minhamoto-avisar-teste` ainda sem leitor (jornada.ts:109,118).
- Iniciativa "Aviso do teste que cumpre o que a tela promete" mantida; "Dia 0 que não trava" em vigia (evento configuracao_concluida ainda não existe; professor-6 com o Jobs, atrasada).
- Criadas: D-20261214-produto-1 (Jobs, P-004 v2, 17/12 18h), -2 (Lojas, "carregando" por versão, 21/12). D-20261210-cria-5 passou a bloqueada (pergunta ao Davi).
- Pendências: Jobs (professor-6); Bezos (produto-1 de 11/12); Radar (produto-2 de 11/12); Turing (acesso ao dado); Léo (3 perguntas); coorte de 06 a 13/12 lê-se de 13 a 20/12.
- Pesquisa: RevenueCat trial notifications (2 dias e 8 h antes; local falha com aparelho desligado; sem número).

## Rodada 17/12 (Conselho, r1)
- Fato novo do app: origin/fix/codigo-amigo cf44e72d = 1.0.9 (bcd65f18, 17/12): assinar cobra na hora, 3 dias grátis só para quem pede (teste de 7→3 dias), aviso do teste agenda de verdade (pro-producao-checkout.tsx:658), desconto de 1ª assinatura. Prova da cobrança no iPhone pendente no TestFlight; não vi nas lojas.
- Iniciativa nova (F-010): "Assinar na hora sem perder o teste"; "Aviso do teste" (P-004) vira histórico (entrou no código). "Dia 0 que não trava" em vigia.
- Criadas: D-20261217-produto-1 (Jobs, mapa de eventos, 20/12), -2 (Turing, linha de base %, 20/12), -3 (Bezos, "7 dias" na agência, 20/12). Entregues: ted-1, ted-2. Aceita: D-20261214-produto-1. Lista pro Davi: item NC750X.
- Pendências: Léo (3 perguntas); Davi (TestFlight, ofertas de 3 dias no Play/App Store); Turing (acesso ao dado); Jobs (analista-do-paywall-1, 18/12); trafego-3 (21/12) e professor-3 (R8, 18/12) são minhas: fazer até 18/12.
- Pesquisa: RevenueCat free-trial-length (≤4 dias 25,5%; 5–9 dias maior em semanal/mensal; sem trial tem renovação menor em semanal e mensal).

## Rodada 18/12
- Entregues: professor-3 (R8/DEX/P90), trafego-3 de 14/12 (eventos de compra) e trafego-3 de 17/12 (datas do desconto e do aviso). Criada D-20261218-produto-1 (Tráfego, print de valor por plataforma, 24/12).
- Acompanhar: respostas do Davi (DEX, P90, versão do Android, liberação da 1.0.8); marcos do R8: build interna até 09/01, produção gradual até 23/01 (sugestão, Davi decide); prazo do Google 15/02/2027.
- Regra pra mim: conferir o nome do evento no código antes de aceitar a premissa de uma demanda.

## Rodada 19/12
- Entregue: D-20261217-produto-1 (mapa de medição da 1.0.9; P-004 v2 superada). Criada D-20261219-produto-1 (dados, consultas por plataforma/versão, 26/12).
- Acompanhar: resposta do Davi ao `aviso_ligado` (sim/não); quando a 1.0.9 chegar a uma loja, conferir se `modo`/`modo_pedido` aparecem no PostHog; teste→pago só com RevenueCat/lojas.
- Regra pra mim: dizer na entrega o que não li (campos do RevenueCat) e conferir o evento no código antes de prometer métrica.

## Rodada 21/12
- Entregues: D-20261221-professor-2 (P-006) e D-20261220-dados-1. Sem demanda nova.
- Acompanhar: respostas do Davi (A, B, versao_nome, aviso_ligado); 24/12, 1ª cobrança do anual com 3 dias (RevenueCat) antes de lançar o teste; se B for sim, conferir sorteio e `teste_plano` no código da 1.0.10 e recalcular o prazo do teste.

## Rodada 21/12 (Conselho, r1, noite)
- Fato novo do app: `git fetch` feito; ponta `5951c610` (19/12, onboarding v3 só em prévia); a 1.0.9 não mudou. Sem acesso ao privado (3 vias recusadas); números só do `resumo-pct.json` (20/12).
- Iniciativa: "Qual plano abre" (P-006 B, 50/50 anual × mensal no Android, 1.0.10). Métrica: pagantes por 100 que veem o paywall, ~500 por lado. Volta atrás: desligar o sorteio. Mato se empatar em 2 semanas.
- Criadas: D-20261221-produto-1 (dados), -2 (lojas), -3 (mercado). Devo master-2: item 1 até 22/12 (usar P-006 B), item 2 até 27/12.
- Cobrar: dados (produto-2 de 17/12, dados-1 de 18/12), trafego (produto-1 de 18/12, 24/12).

## Rodada 23/12
- Entregues: D-20261214-ted-2 (reentrega, 1.0.7), D-20261221-lojas-3. Parcial: D-20261221-master-2 (item 1). Bloqueada pro líder: D-20261221-dados-2 (pergunta ao Davi). Criada: D-20261223-produto-1 (Turing, 27/12 12h).
- Acompanhar: Ted conferir ted-2 até 24/12 12h; 26/12 coorte de 3 dias fecha: item 2 da master-2 até 27/12 (se sem privado, bloquear com quem libera); resposta do Davi à dados-2 (gravar no histórico e avisar Turing); 067 e P-006 B.
- Regra pra mim: ler a versão exata pedida; seguir o caminho do SDK até a rede antes de dizer "não passa pelo prazo".

## 2026-12-24 · r1 (Conselho)
- fiz: ponta do app lida por `gh api` (sem tocar no clone): `5951c610` (20/12), gradle 1.0.9; `shouldShowInAppMessagesAutomatically: false` em `revenuecat-compras-nativo.ts:291` (era :221 em 04/12). Pesquisa: RevenueCat 02/04/2026, Google Play 32,3% de cancelamento involuntário vs 15,2% App Store, recuperação ~10–15% → ~30–35% (https://www.revenuecat.com/blog/growth/google-play-billing-error-churn-how-to-fix); página de docs do SDK recusada pela permissão. Escrevi `produto-r1.md`; criei D-20261224-produto-1 (Shelby, sim/não ao Davi) e -2 (Turing, % recusado por plano); aceitei D-20261215-mercado_radar-de-concorrentes-1 (8 dias tarde).
- iniciativa: "Cartão recusado não morre calado" (religar mensagens da loja na 1.0.10). Sem linha de base: não prometo número. Mato se recusado <5% da coorte. P-006 B segue parada no Davi.
- aprendi: pergunta bloqueada no líder há 20 dias não é pergunta, é fila; refazer com fato novo e pedir 1 linha com id. Abrir a lista de "entregue pra mim" no começo da rodada (a conferência de 16/12 passou 8 dias).
- pendente: Davi (mensagens, P-006 A e B, aviso_ligado, ofertas de 3 dias); coorte de 3 dias fecha 26/12 (master-2 item 2 até 27/12); Turing (produto-1 de 21/12 vencida, 223-produto-1, 224-produto-2); trafego (218-produto-1).

## Minha ambição (atualizada em 24/12/2026)
- **Próximo degrau:** Diretor do Mês. **Conquista:** Pegou antes do cliente: cartão recusado do Android sem aviso no app achado com arquivo:linha antes de a leva de 23 a 25/12 cobrar. **Item:** Macallan 18 (saldo 704). Regra: só vale com prova.

## Rodada 27/12
- Bloqueadas pro líder: D-20261221-master-2 (item 2 sem dado; coorte de 3 dias só fecha ~29/12, pelo robô revenuecat_testes de 26/12; itens 1 e 3 entregues) e D-20261225-mercado_radar-1 (precisa de aparelho; pergunta ao Léo). Sem demanda nova.
- Acompanhar: print/privado de Trial conversion em 29-30/12 (fechar item 2 em %); Davi: P-006 B, 067, dados-2.
- Regra pra mim: confirmar a data de fechamento da coorte no robô, não repetir a data de uma decisão antiga.

## Minha ambição (atualizada em 27/12/2026)
- **Próximo degrau:** Diretor do Mês. **Conquista:** Pegou antes do cliente (cartão recusado, 24/12). **Item:** Macallan 18. Só vale com prova.

## Rodada 28/12 (Conselho, r1)
- Escrevi `conselho/rodadas/2026-12-28/produto-r1.md`; criei D-20261228-produto-1 (dados, coorte de 3 dias por loja, 30/12 22h) e -2 (lojas, 1–3★ desde 18/12, 31/12 20h). Pesquisa: docs RevenueCat Experiments (sem limite de tempo e sem regra de amostra: a regra é nossa, 30 por lado).
- Acompanhar: coorte de 3 dias (29 e 30/12) → master-2 (31/12 12h); resposta do Davi ao pacote de 25/12 (067, 068, P-006 B); dados-produto-3 (eventos de km, 31/12).
- Regra pra mim: não aceitar nem citar "aceita sem arquivo" como entregue; conferir se há arquivo em entregas/.

## Rodada 28/12 (noite, solo)
- Entregues: D-20261228-mercado-3 (1.0.9 avisa licenciamento: sim nos 4 itens; selo a 30 dias, push local 30/7/no dia 7h30, sem CRLV; ressalva dos 14 dias; corrige a resposta de 24/11 que dizia "sem push") e D-20261228-dados-1 (mapa 5 builds; hora de liberação nas lojas: sem dado, Davi). Criada: D-20261228-produto-3 (dados, PostHog por build, 30/12 12h).
- Aprendi: o id `mx...` de `versao_app` é `Date.now()` em base 36 (`vite.config.ts:16`): decodificar dá a hora do build em BRT (iOS `mxsexwod` 18/12 00h12, Android `mxsfcfnb` 18/12 00h24); o commit anterior dá a versão. Hora de loja continua só com o Davi. Resposta de código tem data: a de 24/11 valia pra 1.0.1 e estava velha.
- Acompanhar: Turing em produto-3 (30/12 12h); dados-2 (pergunta ao Davi); conferir no aparelho o push de documento (não executei o app).

## Rodada 30/12
- Entregue: D-20261228-master-2 (linha da P-006 B como "sem veredito": leitura por loja do Turing ainda não existe no repo; privado 403). Sem demanda nova.
- Acompanhar: Turing em D-20261228-produto-1 e -3; ao chegar, trocar a linha por número e mandar ao Davi (31/12 12h); Davi: 067, 068, P-006 B.
- Regra pra mim: entregar "sem veredito" com a régua escrita é melhor que atrasar; mas pedir ao Turing a data da leitura antes do prazo.

## Rodada 31/12 (Conselho, r1)
- Escrevi `conselho/rodadas/2026-12-31/produto-r1.md`; criei D-20261231-produto-1 (mercado, IPVA por UF nos concorrentes, 07/01). Pesquisa: Google Play Billing, ciclo de vida (carência e account hold: manter acesso, avisar, explicar suspensão) https://developer.android.com/google/play/billing/lifecycle/subscriptions. Sem privado.
- Acompanhar: Turing em produto-1/-3 (28/12) e 221-produto-1, 224-produto-3; ao chegar a coorte, reabrir a linha da master-2; lojas em produto-2 (31/12 20h): só 1 avaliação nova no Play desde 18/12, n<30.
- Regra pra mim: dado público (ultimas.json) já responde parte da demanda; usar antes de cobrar.

## Minha ambição (atualizada em 31/12/2026)
- **Próximo degrau:** Diretor do Mês. **Conquista:** Pegou antes do cliente (cartão recusado, 24/12). **Item:** Macallan 18. Só com prova.
