# Tony Stark (Produto) · r1 · 03/12/2026
Antes de tudo: `git fetch` e `git log --all` no app. Branch viva origin/fix/codigo-amigo (305ad9cb, 02/12, versionName 1.0.4). Meta da casa: 1 número, assinante pago novo por semana.

**(a) Fios**
- F-005 (Android): primeira prova a favor. Avaliação do Play de 30/11 já vem da versão 1.0.4 e é 5★ de quem assinou (dados/avaliacoes/ultimas.json). Isso responde "a 1.0.4 está no Play?" (sim, desde 30/11 pelo menos), mas é 1 caso: não é prova de que o login está corrigido. A 1★ "não conecta após o login" (29/11, sem versão) segue sem resposta; D-20261203-produto-3.
- F-001 (medição): mudei de posição. A 1.0.4 tem funil PostHog (`paywall_visto`, `compra_concluida`...), então "sem paywall_view" caiu. Falta o dia 1 a 7 do teste (sem `teste_cancelado`; só o RevenueCat vê).
- F-008 (tráfego volta hoje): opinião contrária ao "julgar pelo custo por teste". Teste não é assinante pago. RevenueCat 2026: cancelamento de teste concentra no dia 0 e 1 (55,4% no dia 0 em testes de 3 dias; referência). Clique barato pode trazer quem cancela. Peço % teste→pago por criativo a partir de 05/12 (conforme o Shelby).

**(b) Número da semana:** meta 0,0% do alvo na semana de 30/11 (merito/metas.json). Funil por etapa: sem linha de base; carnucci-dados e RevenueCat fora do meu alcance. Falta: % teste→pago e cancelamento dia 0/1 por plataforma.

**(c) Iniciativa que escolhi: "Dia 0 que não trava".** Hipótese: quem inicia o teste decide no dia 0 e 1; hoje a edição de manutenção pode ficar em skeleton (sessao.ts:41-49, avaliação 3★ iOS 28/11) e o app não avisa nada nos dias 1 a 7. Número esperado: % de testes cancelados no dia 0 e 1 cair e teste→pago subir; valor não chuto, sem linha de base. Preciso: OK do Davi nos 2 eventos (sessao_pronta_ms, edicao_manutencao_resultado), % de RevenueCat do Turing, a página de decisão do Jobs. Mato se o evento mostrar falha rara de edição e o cancelamento do dia 0 não mexer.

**(d) Demandas criadas:** D-20261203-produto-1 (Turing, % teste→pago e cancelamento dia 0/1, 06/12 12h), -2 (Jobs, página de decisão P1/P2/P3 + 2 eventos, 06/12 18h), -3 (Bezos, 2 rascunhos de resposta pedindo versão e aparelho, 06/12 12h).

**(e) Cobranças:** me atrasam: D-20261120-dados-2 e D-20261124-produto-3 (Davi, bloqueadas há 12 dias); D-20261130-produto-2 (versão nas lojas; a avaliação de 30/11 já responde, Shelby pode fechar); D-20261126-produto-3 (Turing, 1ª leitura em %); D-20261201-produto-1 (Turing, vence 04/12 12h). Eu devo: D-20261130-trafego-3 (venceu 12h de hoje; resposta acima, mantenho "login corrigido: não provado"), D-20261201-mercado_radar-de-concorrentes-2 (MotorManage: não consigo baixar app daqui; peço ao Léo, ver g), D-20261130-master-7 (benchmark entregue hoje; falta linha de base, 05/12 18h).

**(f) Equipe:** Jobs entrega (4 de 4 aceitas de primeira no boletim de 27/11, paywall-1 e produto-4 sem devolução), sem demanda vencida aberta hoje. Eu: aceite 60% na semana de 27/11 (2 devoluções); hoje reli o pronto_quando antes de entregar.

**(g) Perguntas ao Léo:** 1) A 1.0.4 está no Play para 100% dos usuários hoje? (sim/não) 2) Você baixa o MotorManage e me diz se abre em português e qual preço mostra? (sim/não) 3) Posso propor resposta pública às 2 avaliações abertas pedindo versão e aparelho, com seu OK antes de publicar? (sim/não)
