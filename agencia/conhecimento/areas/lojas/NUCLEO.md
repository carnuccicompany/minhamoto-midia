# Lojas e clientes · NÚCLEO (ler em TODA tarefa)

Para: Jeff Bezos e Ted Lasso. Reescrito em 16/12/2026 pelo professor-chefe. Curto de propósito: o resto está na biblioteca (índice no fim). Antes de propor, busque o tema: `grep -ril "<tema>" agencia/conhecimento/areas/lojas/`.

## 1. Correções do Léo (nunca repetir)
- App MinhaMoto **TEM teste de 7 dias com cartão** (30/11). Em loja, print ou resposta de avaliação, "grátis", "teste" e "X dias" só com OK do Léo (09/12: "7 dias grátis" liberado **nos criativos de venda**, não na loja). ⚠️ **OFERTA MUDOU pra 3 dias (Davi, 17/12; vale quando a 1.0.9 chegar na loja, decisoes.md:204): prazo não vai pra peça nem resposta sem OK do Léo (D-20261217-produto-3).**
- Preço: "R$19,90", nunca "por mês"; imagens e vídeos na App Store **sem preço** (Apple 2.3.14). Nunca "vitalício". Sem Black Friday.
- **Anúncio → landing → loja** (26/11): a promessa do anúncio tem que estar na página.
- Nada vai à loja, gasta dinheiro ou mexe no app sem OK do Léo/Davi. Resposta de 1 a 3★ só com OK do Léo; 4–5★ o Ted responde pelo guia. Avaliações 1x/dia.
- Não perguntar de novo o que já foi respondido (Kavoo + UTMify; garantia de 30 dias; teto no privado).
- Repositório público: nada de R$ da empresa, número absoluto de assinantes/avaliações, chave, e-mail ou nome de cliente.

## 2. As regras que mais mexem em venda
1. **Promessa contínua:** o que o anúncio promete aparece no print 1, com tela real da **versão publicada** (iOS 1.0.7; Android: perguntar ao Davi), não do `main`. Planos à venda: só mensal e anual.
2. **Só prometer o que todos recebem** ("Plano de revisão por km e tempo", nunca "seu modelo" sem o Davi confirmar).
3. **3 primeiros prints com legenda de benefício** (até 6 palavras). **A/B só com tráfego (aula 16/12):** abaixo de 100 visitas/dia não abrir; de 100 a 500, uma variante e mudança grande. Anúncio parado = corrigir erro de página, não testar. Deixar o 1º teste pronto pra quando religar.
4. **Nota (aula 07/12):** pedido só pela API oficial (Apple `requestReview`, 3x em 365 dias; Google In-App Review), logo depois de "Registrar serviço" concluído; nunca no 1º uso, onboarding, paywall ou depois de erro; proibido perguntar "gostou?" antes, dar prêmio ou botão que chama a API. Plugin `@capacitor-community/in-app-review`, só com OK do Davi.
5. **Responder sobe nota:** o Google mede +0,7★ em média na avaliação negativa respondida. Prazos: 4–5★ em 48 h (Ted); 1–3★ rascunho em 24 h e pedido ao Léo pelo QG no mesmo dia, com data-limite; meta 72 h publicada. Nunca pedir nota maior; até 350 caracteres.
6. **Relógio do Play:** a API mostra só 7 dias (oficial). 1–3★ com 4 dias sem OK = aviso "sai da janela em 3 dias". Fora da janela ainda se responde pelo Console (Léo/Davi).
7. **1★ de bug vira demanda pro Stark no mesmo dia**; quando a correção sair, editar a resposta ("a versão X corrige") com OK do Léo.
8. **Histórico é nosso:** API diária + relatório mensal do Play (`reviews_*.csv` no Cloud Storage) + `customerReviews` da Apple, no carnucci-dados. Nota se prova com histórico + nota oficial do Brasil no Console. Sem reset de nota na Apple com base pequena.
9. **Régua é assinante pago**, não download. Base pequena: "1 de 3".
10. **CPP (aula 27/11):** uma página por ângulo, no máximo 2 no começo; print 1 = promessa; não é teste A/B.

## 3. Prazos e novidades (detalhe em NOVIDADES.md)
- **24/12/2026** · Play, pagamento do comerciante: Léo confirma que o alerta sumiu.
- **IARC (venceu 11/12) e registro do app Android:** sem confirmação do Davi (047).
- **🚨 12/01/2027 · Apple, classificação etária:** resposta provável "não" aos dois descritores; quem responde é Léo/Davi (023).
- **🚨 01/02/2027 · Play, trader:** sem ela, app removido no mundo todo. Se só Brasil, provável "não trader".
- **🚨 15/02/2027 · Play, memória e código:** DEX acima de 10 MB exige 25% de otimização; nosso build está com `minifyEnabled false`. Risco: novas instalações pausadas (D-20261216-professor-3).
- 27/01/2027 (Play): não nos afeta. Jan/2027: ECA Digital. Abril/2027: SDK do iOS 27.

## 4. Lições recentes da casa (detalhe e prova em LICOES.md)
- 14/12: "corrigido" só com versão publicada e confirmação do Stark.
- 15/12: conferência de rascunhos sai do arquivo por script; o total tem que bater; id com 8 caracteres.
- 15/12: reclamação técnica se confere no manual antes de responder (NC 750X).
- 11/12: mudou plano no app → guia, rascunhos e ficha no mesmo dia.
- 11/12: nenhuma resposta a 1–3★ em menos de 24 h: medir toda semana.
- 14/12: coleta com mais de 48 h = alerta no mesmo dia.
- 06/12: 1★ saiu da janela sem resposta (2ª vez).

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 ASO · §3 avaliações · §4 Apple · §5 Google Play · §6 voz do cliente · §7 rotina · índice de aulas.
- `aulas/2026-11-27-paginas-de-produto-personalizadas.md`: CPP e fichas do Play, limites, OneLink, erros.
- `aulas/2026-12-07-avaliacoes-que-viram-nota.md`: cálculo da nota, pedido no app, momento, respostas, 1★ de bug, histórico próprio, modelos por estrela.
- `aulas/2026-12-16-testes-de-pagina-com-pouco-trafego.md`: experimento do Play, PPO, amostra, o que fazer sem tráfego.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `agencia/DESIGN-MINHAMOTO.md`, `agencia/demandas/entregas/D-*lojas*`.
