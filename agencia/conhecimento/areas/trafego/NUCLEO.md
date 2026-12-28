# Tráfego · NÚCLEO (ler em TODA tarefa)

Para: Pablo Escobar. Reescrito em 28/12/2026 pelo professor-chefe. **Protocolo: primeiro "isso aproxima a gente do lucro diário?". Quem paga as contas são os Corretores.** Antes de propor: `grep -ril "<tema>" agencia/conhecimento/areas/trafego/` e a última entrada de `carnucci-dados/desempenho/NOTAS.md`.

## 1. Correções e decisões dos donos (nunca repetir)
- **Dolphin (26/12): uma conta Free por PC;** nunca entrar em outra conta Free nesse PC. Campanha só pela **conta da Ana Paula, feita pelo Léo**; Tráfego entrega PACOTE. Nada de verba, recarga ou regra sem OK. Léo viajando: pedido = recado curto + link de celular.
- **Corretores no ABO 1-2-1 (07/12):** religar ABO pausadas < 7 dias sem ressubir nem mexer no orçamento; 3 dias sem mexer; pausar, não excluir; "publicação existente".
- **Escala 053:** AP-1 e LC8 a +20%/dia com freio; **só o Léo decide** (sem resposta até 28/12: nada sobe).
- **Ranking e lucro pela UTMify;** Meta só CPM/CTR/frequência (02/12). **UTMify deslogada desde 26/12 ~20h35: sem leitura do dia, a verba não sobe.**
- **MinhaMoto:** teste de 3 dias na 1.0.9 (desde 18/12); anúncio com "7 dias grátis" sai ou troca (064, sem resposta). Pixel/BM novos, ABO 1-1-1, landing → loja otimizando IC; régua = teste iniciado e pagante, em %.
- Checkout testado ponta a ponta antes de ligar/religar (03/12). Conjunto novo: manual sem WhatsApp Status, identidade "Página do Facebook", recomendações desmarcadas, Destinos conferidos.
- "Decisão do Léo" só com linha em decisoes.md. "R$19,90", nunca "por mês". Recuperação de Pix cancelada.

## 2. As regras que mais mexem em venda
1. **🚨 Entrega parada antes de leilão (aula 23/12):** gasto ≥ 50% abaixo da média de 7 dias = trava. **Vale por conjunto:** conjunto ativo com 0 gasto 2 dias (AP-4, 25–26/12) vira sim/não ao Léo (pausa? reprovação? limite?). Causa no NOTAS no dia.
2. **🆕 Portão S, sinal (aula 28/12), antes de qualquer degrau da 053:** (a) EMQ da Purchase; (b) compra por Pixel **e** servidor, deduplicada (mesmo `event_name` + `event_id`); (c) uma Purchase só, com valor e moeda, nenhuma criada por evento automático; (d) compras Meta ÷ pedidos pagos de ontem entre ~0,8 e 1,1. Sem as 4: "sinal não provado". Razão > 1,1 por 2 dias = suspeitar de duplicata, escala congela. Não sabemos se a Kavoo manda CAPI nem o EMQ: "SEM DADO" até print.
3. **Portões antes de verba:** checkout ok · UTMs · ponta a ponta iPhone e Android · evento no dataset certo · eventos automáticos e "match more events" conferidos (até 10/01) · idade 18 · sem "outros dispositivos" · oferta da peça = oferta da loja.
4. **Poucas vendas (aula 09/12):** < 5 vendas, o CPA mente. **Corte:** gasto ≥ (vendas + 2) × CPA de equilíbrio. **Escala:** ≥ 5 vendas/7 dias a ≤ 75% do equilíbrio e 3 dias ≤ 85%.
5. **Leitura:** 7 dias fechados + mês; com 1× o CPA gasto, CTR (criativo) × clique→checkout (página).
6. **Caixa curto:** criativos novos/semana = verba de teste ÷ (2 × CPA de equilíbrio). Escala +20–30% a cada 2 dias; freio: custo +30% em 3 dias → −1 degrau. Verba ≥ ~7× o custo por evento pra sair do aprendizado.
7. **Regras automáticas (23/12): só "notificar" até o OK do Léo** (R1 corte, R2 entrega parada, R3 escala). Regra da Meta vê a compra da Meta: freio, não decisão.
8. **Remarketing (18/12):** "Compradores Mapa" excluído em todo conjunto novo, só em hash e pelo Léo (LGPD, aula de direção-geral 28/12); remarketing pago só com 4 portões.
9. **Número de proposta tem fonte e coorte, ou sai** (25/12). Benchmark só com página aberta e escopo.
10. **Sem gasto ≠ perdedor:** "não testado". MinhaMoto: manter/escalar = teste→pago por coorte; anúncio no ar sem texto lido não entra em escala nem ranking.
11. **Estado se escreve no dia** (ligou, pausou, recarregou, verba: quem e por quê). Alcance 28 dias é pista atrasada, nunca registro.

## 3. Novidades que mudam o trabalho (NOVIDADES.md)
- **28/12: CBS/IBS só cobrados a partir de 01/03/2027** (Ato Conjunto 27) → o CPA de equilíbrio recalcula com a fatura de **março**, não de janeiro (corrige o item de 18/12).
- 22/12 [imprensa]: Events Manager "match more events" (dados dos últimos 90 dias): anotar o estado na conferência até 10/01, não ligar sem o Léo.
- 18/12 [imprensa]: eventos automáticos do Pixel ligam após 30 dias (~13/01) e cada sugerido entra em 7 dias sem revisão: conferir Event setup, Added e History até 10/01.
- 14/12 [OF]: Partnership Ads no WhatsApp Status. 21/12: "Facebook Reel Overlay". 02/12: janela de 28 dias de valor em app (Android).
- Nenhuma mudança oficial de regra de campanha de 05 a 28/12; imprensa parada nas festas. TikTok sem novidade.

## 4. Lições recentes (LICOES.md)
- 26–27/12 (acerto): placar "SEM DADO" honesto com UTMify deslogada.
- 25–26/12: AP-4 2 dias sem entrega, causa não conferida → §2.1 por conjunto.
- 25/12: religações de 06, 15 e 20/12 sem autor → registro no dia.
- 25/12: chute sem coorte cortado; trafego-3 do Stark 95 h sem conferência → 24 h.
- 21/12: entrega −83%/−97% sem causa escrita → §2.1.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md` §1 conta · §2 leilão · §3 estrutura · §4 sinal · §5 atribuição · §6 funil · §7 corte e escala · §8 TikTok · §9 políticas · §10 rotina.
- Aulas: `2026-11-25` teste de criativo · `2026-11-30` web-to-app · `2026-12-04` estrutura e verba · `2026-12-09` poucas vendas · `2026-12-18` remarketing e exclusões · `2026-12-23` entrega parada e regras automáticas · `2026-12-28` qualidade do sinal (CAPI, EMQ, deduplicação, portão S).
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `carnucci-dados/desempenho/NOTAS.md`, `metas/PLANO-1000.md`.
