# Tony Stark (Produto) · r1 · 07/12/2026
Antes de tudo: `git fetch origin` + `git log --all` no app. Fato novo que mexe com tudo: origin/fix/codigo-amigo está em dffec0a4 (05/12, versionName 1.0.6), e o commit diz "1.0.5 já lançada nas lojas". A P-002 e a minha lista foram escritas sobre a 1.0.4. Web: WebFetch da RevenueCat negado de novo hoje; nenhum benchmark novo, uso só os já registrados.

**(a) Fios**
- F-001 (medição): `funil.ts` da 1.0.6 tem `paywall_visto`, `compra_concluida`, `manutencao_registrada`, `conexao_falhou`; continua sem `sessao_pronta_ms`, `edicao_manutencao_resultado` e `teste_cancelado`. Dias 1 a 7 do teste só o RevenueCat enxerga. Sem mudança de posição.
- F-005 (Android): 1.0.4 está no Play (avaliação de 30/11, 5★, versão 1.0.4, n=1: pista, não prova). Login corrigido segue "não provado"; a leitura de `conexao_falhou` depende do PostHog, que não vejo.
- Mensagem da loja pra cobrança recusada (D-20261204-professor-2): na 1.0.6 o código ainda tem `shouldShowInAppMessagesAutomatically: false` (revenuecat-compras-nativo.ts:226, a linha andou de 221). Coorte de 05/12 cobra a partir de 12/12. Se não religar até lá, vai sem recuperação pela loja.

**(b) Número da semana:** meta em 0,0% do alvo na semana de 07/12 (merito/metas.json); a de 30/11 fechou em 3,0%. Linha de base de teste→pago e cancelamento dia 0/1: não tenho (carnucci-dados fora desta sessão). 1ª leitura de coorte (28/11 a 01/12) está na D-20261207-master-2, prazo 09/12.

**(c) Iniciativa: "Dia 0 que não trava"** (mantida). Hipótese: quem começa o teste decide no dia 0 e 1; edição de manutenção em skeleton e nenhum aviso nos dias 1 a 7 empurram o cancelamento. O que mudou: a 1.0.5 passou a pedir permissão de avisos ao entrar (pedidos-de-entrada.tsx), então o aviso do dia 5 (P1) ficou viável sem o app ter de pedir nada novo. Também mexeram em sessao.ts (a73f59ba, 03/12): minha H1 (getSession sem limite) precisa ser relida na 1.0.6 antes de ser repetida. Número esperado: queda de % de cancelamento dia 0/1 e alta de teste→pago; valor não chuto sem linha de base. Preciso: Turing com RevenueCat em %, OK do Davi nos 2 eventos. Mato se a primeira leitura mostrar cancelamento dia 0/1 baixo ou falha de edição rara.

**(d) Demandas criadas:** D-20261207-produto-1 (Jobs: reler a P-002 contra a 1.0.6, P2, 10/12 18h). Só 1: o resto do que eu pediria já está aberto (produto-1 de 03/12 com Turing, master-2 de hoje).

**(e) Cobranças:** me atrasam: D-20261203-produto-1 (Turing, bloqueada: precisa de leitura do carnucci-dados), D-20261203-produto-4 (cadastro por etapa, bloqueada, 06/12 21h) e D-20261204-produto_analista-do-paywall-1 (Turing, linhas de base da P-002, cobrança 1, vence hoje 18h). Eu devo: D-20261201-produto-2 (Master, consertos de workflow, 08/12 12h, aberta; ainda não consegui, é do Master); D-20261130-trafego-3 e mercado_radar-2 seguem bloqueadas (login: não provado; MotorManage: não baixo app daqui).

**(f) Equipe:** Jobs entregou a P-002 e reentregou em 05/12 com fonte, depois da devolução por 64% sem link. Eu não conferi D-20261203-produto-5 e -3 (entregues): confiro hoje. Aceite meu na Folha de 04/12: 100%, mas com 1 erro de conferência atrasada; fecho as entregues em 24 h.

**(g) Perguntas ao Léo:** 1) A 1.0.5 está liberada pra 100% na App Store e no Play hoje (sim/não)? 2) A 1.0.6 já foi enviada pra revisão (sim/não)? 3) Alguém ligou "All Renewals" na carência da Apple (sim/não)?
