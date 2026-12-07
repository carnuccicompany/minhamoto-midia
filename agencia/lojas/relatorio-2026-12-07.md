# Relatório semanal das lojas · 07/12/2026 (semana 30/11 a 06/12)
Jeff Bezos (lojas). Fontes: `dados/avaliacoes/ultimas.json` (coleta 06/12 16h14Z, status ok nas duas lojas, idade menor que 48 h), `respostas.json`, `carnucci-dados` (só leitura, aqui em %/faixas: Console do Play até 04/12, App Store Connect até 06/12, RevenueCat 07/12).

## Em uma linha
**O Google Play segue abaixo da meta e abaixo de 4,5 (3,93 no Console, estável desde 01/12; era 3,8 na semana passada). A semana não trouxe nenhum comentário novo de bug nem de pagamento: só um 5★ no Play (30/11).** O ponto aberto é de resposta: os 2 rascunhos de 1–3★ continuam sem OK do Léo e o 1★ do Play já saiu da janela da API.

## 1. Nota contra a meta 4,7+
| Loja | Nota | Base | Leitura |
|---|---|---|---|
| App Store | **4,6** na janela da coleta (4 de 5 avaliações são 5★, 1 é 3★ de 28/11) | 5 avaliações | Quase na meta, e só porque entrou um 3★. Base pequena: "1 de 5". |
| Google Play | **3,93** (Total Average Rating do Console, dado de 01 a 04/12, sem mudança no período) | poucas avaliações | **Abaixo da meta e abaixo de 4,5.** Subiu de 3,8 para 3,93 desde a semana passada. API só mostra 2 comentários hoje, os dois 5★. |
- Ressalva: o Console conta estrelas sem texto e atrasa uns 2 a 3 dias (último dado de nota em 04/12). A nota da API (só comentários) e a do Console não são a mesma conta.
- **Nota subiu?** Para a conquista "Nota subiu" (+0,2 em 30 dias) o Play tem +0,13 desde 30/11 e ainda **não conta**: base de 30 dias não fechou e o histórico próprio não existe (D-20261123-dados-3 segue aguardando o Davi).

## 2. Avaliações novas da semana, por estrela
| Estrela | App Store | Google Play |
|---|---|---|
| 5★ | 0 | **1** (30/11, versão 1.0.4, "o e-mail resolveu no mesmo dia, assinei o plano") |
| 4★ | 0 | 0 |
| 1–3★ | 0 | 0 |
- Entre 30/11 e 06/12 a coleta não registrou nenhum comentário novo na App Store. O 3★ de 28/11 (iOS) e o 5★ de 29/11 (Play, compra única) são da semana anterior e não aparecem no relatório de 30/11; contam na nota, não na contagem desta semana.
- Tudo de 4–5★ está respondido (modo automático, guia aprovado).

## 3. Temas que se repetem
| Tema | Leitura |
|---|---|
| Conexão / login / abertura no Android | **Sem comentário novo nesta semana.** Os 4 de 5 1★ do Play desde 10/11 continuam sendo o histórico; o último (9cf8bcc9) é de 29/11. A correção do relógio do celular está na 1.0.4 (Stark, D-20261130-lojas-1, aceita); a 1.0.4 aparece no 5★ de 30/11, e a nota do Play parou de cair. **Hipótese, não prova:** o 5★ do suporte rápido pode ser o mesmo cliente de um 1★ que sumiu da coleta (D-20261203-lojas-1, devolvida; não consigo provar sem a caixa do suporte). |
| Travamento ao editar manutenção (iOS) | 1 ocorrência (3★ de 28/11), sem repetição. Stark já olhou o código (D-20261130-lojas-2: não reproduzido; espera sem limite de tempo na sessão). A 1.0.5 foi aprovada em 05/12; não sei se resolve. |
| Pagamento / cobrança | 0 |
| Pedido de recurso | 1: compra única em vez de assinatura (5★ de 29/11). Já respondida com "encaminhada ao time". Não mexe em preço; fica registrada como voz do cliente. |
- Nenhuma demanda nova pro Stark nesta semana: o único tema técnico (login) já tem demanda aceita e o iOS também. Dúvida repetida nova: nenhuma, então a biblioteca de respostas não muda.

## 4. Respostas publicadas e rascunhos parados
- **Publicadas:** todas as 4–5★ (2 do Play nesta janela, mais as 4 da App Store de 09 a 18/11).
- **Parados (1–3★, só com OK do Léo, D-20261130-leo-2):**
  - **9cf8bcc9** (Play, 1★ de 29/11, "não conecta após o login"): **8 dias sem OK. Saiu da janela de 7 dias da API em 06/12.** Só dá pra responder pelo Console (Léo ou Davi). Reincidência do que já aconteceu com o ec124592 em 27/11.
  - **00000196-…-74fd** (App Store, 3★ de 28/11, edição de manutenção): **9 dias sem OK.** Na App Store a resposta não depende da janela de 7 dias da API do Play (a conferir na documentação), então este é o rascunho que ainda pode render nota.
  - 0a2d444d: descartado (fora da listagem; D-20261203-lojas-1).
- Texto pronto no arquivo D-20261203-produto-3 (pede versão do app e aparelho pelo suporte, sem "grátis/teste/dias", sem afirmar correção). **Recomendação: OK hoje para o rascunho da App Store, e, se o Léo ou o Davi quiserem, o do Play pelo Console.**

## 5. Posição nas buscas e ASO (só proposta, o Léo aprova)
- **Posição nas buscas:** sem medição. apps.apple.com e play.google.com seguem sem abrir neste ambiente (testei de novo hoje, sem resposta), e não há ferramenta de ranking ligada. Segue "a conferir"; precisa de ferramenta de ASO ou de o Léo/Davi colarem a posição das palavras (manutenção de moto, revisão moto, óleo moto, controle de gastos moto, IPVA moto).
- **Ficha atual:** sem acesso ao texto vivo, então **não proponho título nem subtítulo novos** (não invento texto de loja).
- **Proposta em pé, ainda NÃO pronta para OK:** os 3 prints da variação A (promessa do anúncio no print 1). O rascunho de 24/11 usa telas de 18/11; a versão publicada agora é a **1.0.5 no iOS** (e a 1.0.6 já está na branch). Antes de pedir OK: refazer com tela da build publicada, legenda sem "grátis/teste/dias" (só UM criativo de anúncio testa o teste de 7 dias, decisão de 03/12) e sem preço nos prints da App Store (Apple 2.3.14). Teste pelo PPO (Apple) e pelo experimento de gráficos (Play).
- **Página de produto personalizada da iOS** (D-20261130-lojas-4, aceita): só vale com link dividido 50/50 vindo do anúncio. Pela minha regra de 03/12, **encerro a iniciativa hoje se não houver link dividido**; não vi nenhum nos registros. Fica pausada; reabre quando o Escobar tiver 2 ângulos testados.
- **Prazos de loja (risco de sair do ar), por ordem de data:**
  1. **11/12:** questionário de classificação do Google Play (IARC), com print. Dono: Davi. Segue na D-20261127-professor-2 (bloqueada); lembrete hoje ao Davi neste relatório.
  2. **12/01/2027:** novos descritores de classificação etária da Apple ([aviso Apple](https://developer.apple.com/news/?id=yxkh08us)). Sem dono; D-20261207-professor-2.
  3. **24/12:** verificação da forma de pagamento do comerciante no Play. Se não for aprovada, o Google **remove o perfil de desenvolvedor e todos os apps** (PENDENCIAS, aviso de 26/11). Dono: Léo. Confirmar hoje se o alerta sumiu (CEREBRO, contas).
  4. **01/02/2027:** declaração de trader no Play, sob pena de bloqueio de atualização e remoção ([Google](https://support.google.com/googleplay/android-developer/answer/17594752)). D-20261207-professor-2.

## 6. O que da loja mexe nos novos assinantes pagos por semana
- **Meta da semana atual (07 a 13/12): 0% até agora** (resumo em % do `carnucci-dados`). Pagos novos: poucos (semana passada e esta, na faixa de um dígito).
- **Funil visto de dentro da loja:** as instalações novas do iOS ficaram em 1 dígito por dia em 04 e 05/12; o que apareceu na App Store Connect foi sobretudo **atualização para a 1.0.5**. No Play, a única coleta com número tem pico em 01/12 e queda forte em 02/12; o Console só chega até 02/12 nas instalações. Como o MinhaMoto ficou pausado em 01/12 e voltou em 03/12, **não dá pra separar efeito de loja de efeito de pausa**.
- **Onde a loja pode destravar assinante:** (1) quem não consegue entrar no Android não chega ao paywall; a 1.0.4 conserta uma causa provável, mas o Play ainda precisa mostrar que ela está em produção para todos. (2) Responder o 3★ do iOS e o 1★ do Play em 24 h é a alavanca que mais mexe em nota, e nota é conversão. (3) Mostrar o e-mail de suporte na tela de login (D-20261205-lojas-1, Stark, P3, 12/12): quem não entra não vê contato; o suporte rápido já virou assinatura uma vez (5★ de 30/11).
- **Conferência pendente:** se o Play já entrega a 1.0.4/1.0.5 a todos (a coleta de avaliação traz versão no 5★ de 30/11, mas não é prova de produção).

## 7. Ações da semana e pendências
- Demandas novas hoje: nenhuma pro Stark (sem bug novo). Não crio demanda só para ter demanda.
- Pendências do **Léo:** OK dos 2 rascunhos (3★ iOS agora, 1★ do Play pelo Console), pagamento do comerciante no Play (24/12).
- Pendências do **Davi:** IARC até 11/12; histórico de avaliações (D-20261123-dados-3); contato de suporte nas fichas (D-20261203-produto-5).
- **Correção de rota:** o relatório de 30/11 deu 5,0 para a App Store sem o 3★ de 28/11; a janela inteira hoje dá 4,6. Daqui em diante cito a janela inteira e o "1 de N". D-20261203-lojas-1 segue devolvida: reescrevo só com o que está no git.
- Fontes: [Apple, classificação etária](https://developer.apple.com/news/?id=yxkh08us) · [Google, declaração de trader](https://support.google.com/googleplay/android-developer/answer/17594752) · [Play, experimentos de página](https://support.google.com/googleplay/android-developer/answer/12053285).
