# Relatório semanal das lojas · 14/12/2026 (semana 07/12 a 13/12)
Jeff Bezos (lojas). Fontes: `dados/avaliacoes/ultimas.json` (coleta 12/12 16h15Z), `respostas.json`, `carnucci-dados` (só leitura; aqui em %, faixas e relativos: Console do Play até 12/12, App Store Connect até 13/12, RevenueCat 14/12).

## Em uma linha
**As duas lojas estão abaixo de 4,5 e longe da meta 4,7+: Google Play 3,82 (Console, 12/12; era 3,93 na semana passada) e App Store 4,3 na janela (era 4,6). O "carregando sem parar" do iOS voltou a aparecer (2 de 6 avaliações da janela), e o 1★ do Play e o 3★ do iOS desta semana seguem sem resposta.** Alerta de coleta: a coleta de avaliações não roda desde 12/12 (mais de 48 h).

## 1. Nota contra a meta 4,7+
| Loja | Nota | Base | Leitura |
|---|---|---|---|
| App Store | **4,3** na janela da coleta (4 de 6 são 5★; os dois 3★ são de 28/11 e 08/12) | 6 avaliações | **Abaixo de 4,5.** Caiu de 4,6 por causa do 3★ de 08/12. Base pequena: "2 de 6". |
| Google Play | **3,82** (Total Average Rating do Console, 12/12) | poucas avaliações (menos de 20) | **Abaixo de 4,5.** Série do Console: 3,93 até 06/12, 3,75 em 07/12 (1★), 3,82 em 12/12 (5★ sem texto). |
- Ressalva: a nota do Console conta estrelas sem texto; a da API só conta comentários. Não são a mesma conta.
- **Conquista "Nota subiu" (+0,2 em 30 dias):** não conta. O Play está −0,11 desde 06/12; a iOS caiu.

## 2. Avaliações novas da semana, por estrela
| Estrela | App Store | Google Play |
|---|---|---|
| 5★ | 0 | 1 (12/12, só estrela, sem texto; vem do Console, não aparece na API) |
| 4★ | 0 | 0 |
| 3★ | **1** (08/12) | 0 |
| 1–2★ | 0 | **1** (08/12, versão 1.0.5) |
- Nenhuma avaliação nova de 13 e 14/12 está nos dados (coleta parada, ver §7).
- 4–5★: nenhuma pendente de resposta (o 5★ do Console não tem texto).

## 3. Temas que se repetem
| Tema | Leitura |
|---|---|
| **Travamento / "carregando sem parar" (iOS)** | **2 de 6 na janela** (28/11 e 08/12), os dois 3★. O de 08/12 diz que o app "trava e fica carregando" e que é preciso reiniciar sempre. É a **repetição do bug**. Demanda aceita com o Stark (D-20261210-lojas-1: causa provável é espera de sessão sem prazo, não reproduzido). O commit de 14/12 limita a espera a 2,5 s; ainda **não sei** se está em produção nem se resolve. O iOS em produção é a **1.0.7** (App Store Connect: a 1.0.7 domina as atualizações e instalações de 11 a 13/12). |
| Pagamento / cobrança | 0 relato de falha de cobrança. |
| **Pedido de recurso / modelo de negócio** | 2: (a) 1★ do Play contra "tudo ter assinatura", pede versão grátis com anúncios; (b) 3★ do iOS pede plano de manutenção alinhado ao manual do fabricante do modelo dele. Os dois ficam como voz do cliente; **não mexo em preço nem prometo plano por modelo** (NUCLEO regra 2). |
| Login / conexão (Android) | 0 relato novo desde 29/11; a nota do Play parou de cair por esse motivo. |
- **Demanda nova pro Stark:** nenhuma. O único bug repetido já tem demanda aceita (D-20261210-lojas-1) e a contagem por versão está na D-20261214-produto-2, que **entreguei hoje** (`entregas/D-20261214-produto-2.md`). Não crio demanda só pra ter demanda.
- **Dúvida repetida / resposta pronta:** nenhuma nova. O "1★ de assinatura" já tem texto no guia (sem trimestral/semestral desde 14/12).

## 4. Respostas publicadas e rascunhos parados
- **Publicadas:** todas as 4–5★ (modo automático). Nada novo de 4–5★ nesta semana.
- **Parados (1–3★, só com OK do Léo):**
  - **c27bc698** (Play, 1★, 08/12, 1.0.5, "assinatura"): **6 dias sem OK; sai da janela de 7 dias da API em ~15/12.** Depois só pelo Console. Texto novo pronto, sem trimestral/semestral (`entregas/D-20261211-produto-1.md`).
  - **O 3★ do iOS de 08/12** ("app trava", 6 dias sem OK): rascunho do Ted precisa conferir texto antes (D-20261214-lojas-2). Não promete correção.
  - **Resposta no ar que tem de sair:** o 3★ iOS de 28/11 mostra publicamente "corrigido nas versões mais novas" (texto publicado fora do robô). O sintoma voltou em 08/12 e o Stark não confirma a correção. **Recomendo trocar pelo texto de retirada** (pergunta ao Léo na D-20261214-lojas-1, prazo 15/12 18h).
- Resposta a 1–3★ levou mais de 6 dias nas duas lojas: é o gargalo que mais mexe em nota (o Google mede +0,7★ em média quando a avaliação negativa é respondida).

## 5. Posição nas buscas e ASO (só proposta, o Léo aprova)
- **Posição nas buscas:** sem medição. Nenhuma ferramenta de ranking ligada; apps.apple.com e play.google.com não abrem neste ambiente. Segue "a conferir". Precisa de ferramenta de ASO ou de Léo/Davi colarem a posição das palavras (manutenção de moto, revisão moto, óleo moto, controle de gastos moto, IPVA moto).
- **Dados de loja (Play, Console, só relativos):** instalações novas em 2 picos (01/12 e 06 a 07/12, dias de campanha) e **1 dígito por dia nos outros dias**. Desinstalações no mesmo dia dos picos chegam a cerca de 40% das instalações do dia. Não separo efeito de loja de efeito de anúncio.
- **Proposta de ASO pronta para OK do Léo: nenhuma.** Sem o texto vivo da ficha não proponho título nem subtítulo (não invento texto de loja). Em pé, **não pronta**: 3 prints da variação A com tela da build publicada (1.0.7 no iOS agora, não a 1.0.5), legenda sem "grátis/teste/dias" fora do único criativo de teste e sem preço nos prints da App Store (Apple 2.3.14). Depende da D-20261207-lojas-2 (bloqueada na arte).
- **Página de produto personalizada iOS:** continua pausada (sem link dividido 50/50 do anúncio).
- **Prazos de loja (risco de sair do ar), por data:**
  1. **11/12 (venceu): questionário IARC do Play.** Dono: Davi. Sem confirmação nos registros; D-20261210-lojas-3 segue bloqueada pro Davi.
  2. **24/12: pagamento do comerciante no Play** (alerta de 26/11). A informação fiscal foi aprovada em 11/12 e a conta bancária foi confirmada em 01/12 (ALERTAS); **confirmar na Home do Play Console que o alerta sumiu.** Dono: Léo.
  3. **12/01/2027: descritores de idade da Apple.** Tentei confirmar a data hoje: a página oficial ([Apple, requisito 31/01/2026](https://developer.apple.com/support/upcoming-requirements/requirement-20260131a)) só trata da atualização de 2026; o prazo de 12/01/2027 segue "a conferir".
  4. **01/02/2027: declaração de trader no Play** ([Google](https://support.google.com/googleplay/android-developer/answer/17594752)). Dono: Davi.
  5. **Verificação de desenvolvedor Android (Brasil, desde 30/09/2026):** app não registrado sofre remoção ([Google](https://android-developers.googleblog.com/2026/06/android-developer-verification.html)). Pergunta ao Davi aberta desde 27/11.

## 6. O que da loja mexe nos novos assinantes pagos por semana
- **Meta da semana (14 a 20/12):** 0% hoje (início da semana). **Semana passada:** mais da metade dos pagos novos dos últimos 35 dias.
- **Funil de dentro da loja (iOS, 11 a 13/12):** o App Store Connect mostra instalações novas em 1 dígito por dia; o resto são atualizações para a 1.0.7. Início de teste e conversão de teste em pago aparecem nos eventos do dia (11 e 13/12), em 1 dígito.
- **Alavancas que a loja pode puxar:**
  1. **Responder 1–3★ em 24 h** (hoje passa de 6 dias). É o que mais mexe em nota.
  2. **Abertura rápida:** 89,4% dos testes começam no dia 0 ([RevenueCat](https://www.revenuecat.com/blog/engineering/android-paywall-gap)); um app que "carrega sem parar" derruba o teste antes do paywall. A 1.0.8 limita a espera da sessão a 2,5 s; conferir quando sair.
  3. **E-mail de suporte na tela de login** (D-20261205-lojas-1, Stark): quem não entra não vê contato; o suporte rápido já virou assinatura uma vez.

## 7. Ações da semana e pendências
- **Alerta de coleta (D-20261124-lojas-1):** a última coleta é de 12/12 16h15Z, e **não há coleta de 13 e 14/12** no git. Já passou de 48 h; o relatório vale até 12/12. Quem confere: Turing/Davi (workflow de avaliação).
- **Entregue hoje:** D-20261214-produto-2 (contagem por versão).
- **Pendências do Léo:** OK nos textos do 1★ do Play e na retirada do "corrigido" no iOS (D-20261214-lojas-1, 15/12 18h); versão no ar nas duas lojas; confirmar o alerta do pagamento no Play (24/12).
- **Pendências do Davi:** IARC (venceu 11/12), registro Android e países, coleta parada.
- D-20261214-mkt-1 (chamados dos Corretores): **sem dado**; não tenho acesso a Gmail nem Kavoo neste ambiente.
- Fontes: [Apple, atualização de classificação etária](https://developer.apple.com/support/upcoming-requirements/requirement-20260131a) · [Google, declaração de trader](https://support.google.com/googleplay/android-developer/answer/17594752) · [Google, verificação de desenvolvedor](https://android-developers.googleblog.com/2026/06/android-developer-verification.html) · [RevenueCat](https://www.revenuecat.com/blog/engineering/android-paywall-gap).
