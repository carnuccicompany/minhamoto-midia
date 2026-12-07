# Lojas e clientes · NÚCLEO (ler em TODA tarefa)

Para: Jeff Bezos e Ted Lasso. Reescrito em 07/12/2026 pelo professor-chefe (treino do rodízio). Curto de propósito: o resto está na biblioteca (índice no fim). Antes de propor, busque o tema: `grep -ril "<tema>" agencia/conhecimento/areas/lojas/`.

## 1. Correções do Léo (nunca repetir)
- App MinhaMoto **TEM teste de 7 dias com cartão** (30/11). Em loja, print ou resposta de avaliação, "grátis", "teste" e "X dias" só com OK do Léo (anúncio: só UM criativo, 03/12).
- Preço: "R$19,90", nunca "por mês"; imagens e vídeos na App Store **sem preço** (Apple 2.3.14). Nunca "vitalício". Sem Black Friday.
- **Anúncio → landing → loja** (26/11): a promessa do anúncio tem que estar na página.
- Nada vai à loja, gasta dinheiro ou mexe no app sem OK do Léo/Davi. Resposta de 1 a 3★ só com OK do Léo; 4–5★ o Ted responde pelo guia. Avaliações 1x/dia.
- Não perguntar de novo o que já foi respondido (Kavoo + UTMify; garantia de 30 dias; teto no privado).
- Repositório público: nada de R$ da empresa, número absoluto de assinantes/avaliações, chave, e-mail ou nome de cliente.

## 2. As regras que mais mexem em venda
1. **Promessa contínua:** o que o anúncio promete aparece no print 1, com tela real da **versão publicada** (1.0.5 no iOS desde 05/12), não do `main`.
2. **Só prometer o que todos recebem** ("Plano de revisão por km e tempo", nunca "seu modelo" sem o Davi confirmar).
3. **3 primeiros prints com legenda de benefício** (até 6 palavras), testados pelo PPO/experimento do Play; barra +10% visita→download.
4. **Nota (aula 07/12):** pedido só pela API oficial (Apple `requestReview`, 3x em 365 dias; Google In-App Review), logo depois de "Registrar serviço" concluído; nunca no 1º uso, onboarding, paywall ou depois de erro; proibido perguntar "gostou?" antes, dar prêmio ou botão que chama a API. Plugin `@capacitor-community/in-app-review`, só com OK do Davi.
5. **Responder sobe nota:** o Google mede +0,7★ em média na avaliação negativa respondida. Prazos: 4–5★ em 48 h (Ted); 1–3★ rascunho em 24 h e pedido ao Léo pelo QG no mesmo dia, com data-limite; meta 72 h publicada. Nunca pedir nota maior; até 350 caracteres.
6. **Relógio do Play:** a API mostra só 7 dias (oficial). 1–3★ com 4 dias sem OK = aviso "sai da janela em 3 dias". Fora da janela ainda se responde pelo Console (Léo/Davi).
7. **1★ de bug vira demanda pro Stark no mesmo dia**; quando a correção sair, editar a resposta ("a versão X corrige") com OK do Léo.
8. **Histórico é nosso:** API diária + relatório mensal do Play (`reviews_*.csv` no Cloud Storage) + `customerReviews` da Apple, no carnucci-dados. Nota se prova com histórico + nota oficial do Brasil no Console. Sem reset de nota na Apple com base pequena.
9. **Régua é assinante pago**, não download. Base pequena: "1 de 3".
10. **CPP (aula 27/11):** uma página por ângulo, no máximo 2 no começo; print 1 = promessa; não é teste A/B.

## 3. Prazos e novidades (detalhe em NOVIDADES.md)
- **🚨 Apple, classificação etária: 12/01/2027 (36 dias em 07/12), sem dono.** Brasil: "Localização compartilhada" A16, "Namoro" A18. Resposta provável "não"; quem responde é Léo/Davi (D-20261207-professor-2).
- **🚨 Google Play, declaração de trader: 01/02/2027.** Sem ela, atualização bloqueada e app removido no mundo todo. Conferir países; se só Brasil, provável "não trader" (D-20261207-professor-2).
- Play, políticas de 27/01/2027: não nos afetam. Fev/2027: requisitos de qualidade do app (a conferir).
- ECA Digital: fiscalização jan/2027; Play Age Signals 0.0.6 é a peça do Android se Léo/Davi decidirem ler o sinal de idade.
- Apple, SDK do iOS 27: "a partir de abril de 2027", sem dia.
- Verificação de desenvolvedor Android (Brasil, 30/09/2026): conferir na Home do Play Console.

## 4. Lições recentes da casa (detalhe e prova em LICOES.md)
- 07/12: prazo de loja tem dono e data no Briefing no mesmo dia em que aparece.
- 06/12: o 1★ do Play ("não conecta após o login") saiu da janela sem resposta (reincidência de 27/11): relógio de janela + resposta pelo Console.
- 05/12: dado de avaliação sem arquivo/commit volta (D-20261203-lojas-1); o que não está commitado não existe.
- 05/12: reclamação repetida vira proposta com a tela onde o cliente trava (e-mail de suporte no login, D-20261205-lojas-1).
- 03/12: texto de suporte conferido no código da versão publicada (aceita).
- 24/11: coleta boa = `status` ok **e** idade ≤ 48 h.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 ASO · §3 avaliações · §4 Apple · §5 Google Play · §6 voz do cliente · §7 rotina · índice de aulas.
- `aulas/2026-11-27-paginas-de-produto-personalizadas.md`: CPP e fichas do Play, limites, OneLink, erros.
- `aulas/2026-12-07-avaliacoes-que-viram-nota.md`: cálculo da nota, pedido no app, momento, respostas, 1★ de bug, histórico próprio, modelos por estrela.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `agencia/DESIGN-MINHAMOTO.md`, `agencia/demandas/entregas/D-*lojas*`.
