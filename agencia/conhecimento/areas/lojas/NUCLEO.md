# Lojas e clientes · NÚCLEO (ler em TODA tarefa)

Para: Jeff Bezos e Ted Lasso. Reescrito em 23/12/2026 pelo professor-chefe. Curto de propósito: o resto está na biblioteca (índice no fim). Antes de propor, busque o tema: `grep -ril "<tema>" agencia/conhecimento/areas/lojas/`.

## 1. Correções do Léo (nunca repetir)
- Teste com cartão: era 7 dias (30/11); **na 1.0.9 é 3 dias** (Davi, 17/12; nas lojas desde 18/12). **Build provada ≠ oferta provada** (22/12): "grátis", "teste" e "X dias" em loja, print ou resposta só com a oferta confirmada pelo Davi e OK do Léo.
- Preço: "R$19,90", nunca "por mês"; imagens e vídeos na App Store **sem preço** (Apple 2.3.14). Nunca "vitalício". Sem Black Friday.
- **Anúncio → landing → loja** (26/11): a promessa do anúncio tem que estar na página.
- Nada vai à loja, gasta dinheiro ou mexe no app sem OK do Léo/Davi. Resposta de 1 a 3★ só com OK do Léo; 4–5★ o Ted responde pelo guia. Avaliações 1x/dia.
- Não perguntar de novo o que já foi respondido (Kavoo + UTMify; garantia de 30 dias; teto no privado).
- Repositório público: nada de R$ da empresa, número absoluto de assinantes/avaliações, chave, e-mail ou nome de cliente.

## 2. As regras que mais mexem em venda
1. **Promessa contínua:** o que o anúncio promete aparece no print 1, com tela real da **versão publicada** (1.0.9 nas duas lojas), não do `main`. Planos à venda: só mensal e anual (o app abre no anual).
2. **Só prometer o que todos recebem** ("Plano de revisão por km e tempo", nunca "seu modelo" sem o Davi confirmar).
3. **3 primeiros prints com legenda de benefício** (até 6 palavras). **A/B só com tráfego (aula 16/12):** abaixo de 100 visitas/dia não abrir. **CPP (aula 27/11):** uma página por ângulo, no máximo 2 no começo; print 1 = promessa; não é teste A/B.
4. **Nota (aula 07/12):** pedido só pela API oficial, depois de "Registrar serviço" concluído; nunca no 1º uso, onboarding, paywall ou depois de erro.
5. **Resolver antes de responder:** 1–3★ de acesso ou cobrança = contato que resolve primeiro (o 7b68d472 virou 5★ assim, na mesma versão); resposta pública depois. Resposta publicada fora do robô entra no `respostas.json` no dia, com quem publicou.
6. **Prazos de resposta:** 4–5★ em 48 h; 1–3★ rascunho em 24 h e sim/não ao Léo no mesmo dia **com a data em que sai da janela** (API do Play = 7 dias; fora dela, só pelo Console). Até 350 caracteres; conferir por script preço e palavras vetadas.
7. **1★ de bug vira demanda pro Stark no mesmo dia**; "corrigido" só com versão publicada.
8. **Histórico é nosso** (API diária + relatório mensal do Play + `customerReviews`); "zero avaliação nova" só com coleta paginada.
9. **Régua é assinante pago**, não download. Base pequena: "1 de 3".
10. **🆕 País de distribuição decide a obrigação (aula 23/12):** lista única de países à venda nas duas lojas. Sem UE/EEE/Reino Unido → "não trader" no Play; com → decisão dos donos (tirar os países ou declarar trader com dados da empresa).

## 3. Prazos (detalhe em NOVIDADES.md)
- **🚨 24/12/2026 · Play, forma de recebimento:** remoção se não confirmado no Console; sem confirmação até 22/12 (ALERTAS privado).
- **🚨 12/01/2027 · Apple, classificação etária** (faltam 20 dias): resposta provável "não" aos dois descritores; quem responde é Léo/Davi (023).
- **🚨 01/02/2027 · Play, trader** (prazo interno 15/01): sem declaração, update bloqueado e app removido do Play no mundo todo. Caminho: Manage account → Account details → About you. Contato de trader público a partir de 01/03/2027.
- **🚨 15/02/2027 · Play, memória e DEX:** `minifyEnabled false` no build; risco de novas instalações pausadas (D-20261216-professor-3).
- 27/01/2027 (Play): não nos afeta. 14/04/2027 AppFunctions API: não usamos. Abril/2027: SDK do iOS 27.

## 4. Lições recentes da casa (LICOES.md)
- 15–17/12: 1★→5★ resolvendo o caso; furo: resposta fora do fluxo, sem dono e com "vitalício".
- 21/12: prazo de conferência afirmado sem o JSON (98 h, não 24 h).
- 22/12: build na loja não prova oferta na loja.
- 22/12 (acerto): rascunho do 3★ conferido por script; falta a data da janela no pedido.
- 21/12: coleta sem paginação esconde avaliação.
- 23/12: prazo que tira o app do Play seguia sem dono há 16 dias → 1 sim/não com caminho exato.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 ASO · §3 avaliações · §4 Apple · §5 Google Play · §6 voz do cliente · §7 rotina · índice de aulas.
- Aulas: `2026-11-27` páginas personalizadas · `2026-12-07` avaliações que viram nota · `2026-12-16` testes de página com pouco tráfego · `2026-12-23` trader, países e exigências por país.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `agencia/DESIGN-MINHAMOTO.md`, `agencia/demandas/entregas/D-*lojas*`.
