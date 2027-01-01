# Tráfego · NÚCLEO (ler em TODA tarefa)

Para: Pablo Escobar. Reescrito em 01/01/2027 pelo professor-chefe. **Protocolo: primeiro "isso aproxima a gente do lucro diário?". Quem paga as contas são os Corretores.** Antes de propor: `grep -ril "<tema>" agencia/conhecimento/areas/trafego/` e a última entrada de `carnucci-dados/desempenho/NOTAS.md`.

## 1. Correções e decisões dos donos (nunca repetir)
- **Dolphin (26/12): uma conta Free por PC;** nunca entrar em outra conta Free nesse PC. Campanha só pela **conta da Ana Paula, feita pelo Léo**; Tráfego entrega PACOTE. Nada de verba, recarga ou regra sem OK. Léo viajando: pedido = recado curto + link de celular.
- **Corretores no ABO 1-2-1 (07/12):** religar ABO pausadas < 7 dias sem ressubir nem mexer no orçamento; 3 dias sem mexer; pausar, não excluir; "publicação existente".
- **Escala 053:** AP-1 e LC8 a +20%/dia com freio; **só o Léo decide** (sem resposta até 01/01: nada sobe).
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
11. **🆕 Estado se escreve no dia e se prova no Histórico de alterações (aula 01/01):** 1 linha por mudança (quem, o quê, por quê) + coluna "confere com o histórico". Dúvida de autoria ("quem ligou F4-1/F2-1?") vai ao Léo como **pedido de 1 print** (Visão geral da conta → Histórico de alterações, filtro "Alterado por", período), não sim/não de memória. Ler em até 7 dias (sem alerta, retenção não publicada). Parecer de corte/escala diz a data da última mudança significativa. Alcance 28 dias é pista atrasada, nunca registro; valor repetido = coleta atrasada.
12. **Rotina de 5 min do Léo pelo celular (proposta):** gasto × média 7 dias por conjunto · reprovado/0 gasto · saldo · histórico 24 h · UTMify logada. Recado de 3 linhas.

## 3. Novidades que mudam o trabalho (NOVIDADES.md)
- **01/01 [imprensa]: Cide-Digital (Lei 15.588/2026), até 5% sobre receita de publicidade de big techs, cobrança a partir de 01/04/2027;** repasse ao anunciante depende da Meta (já repassa PIS/Cofins/ISS). Se repassar, o CPA de equilíbrio recalcula em abril.
- 01/01 [pista, sem data]: posicionamento manual saindo aos poucos em Vendas/App/Leads (Advantage+ placements). No próximo pacote, conferir se "manual sem WhatsApp Status" ainda existe; se sumiu, sim/não ao Léo.
- **28/12: CBS/IBS só cobrados a partir de 01/03/2027** (Ato Conjunto 27) → CPA de equilíbrio recalcula com a fatura de **março**.
- 18–22/12 [imprensa]: eventos automáticos do Pixel ligam após 30 dias (~13/01; sugerido entra em 7 dias sem revisão) e "match more events" (90 dias): conferir Event setup/History até 10/01, anotar, não ligar sem o Léo.
- Nenhuma mudança oficial de regra de campanha de 05/12 a 01/01. TikTok sem novidade datada.

## 4. Lições recentes (LICOES.md)
- 28/12: F4-1/F2-1 no ar sem autor (~34% do gasto) → autoria por print do histórico.
- 31/12 (acerto): sem print, nada pausado às cegas.
- 31/12: "alcance +23%" de janela de 4 dias e base revista → dizer janela, coleta e revisão.
- 26–27/12 (acerto): "SEM DADO" honesto com UTMify deslogada.
- 25–26/12: AP-4 2 dias sem entrega → §2.1 por conjunto.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md` §1 conta · §2 leilão · §3 estrutura · §4 sinal · §5 atribuição · §6 funil · §7 corte e escala · §8 TikTok · §9 políticas · §10 rotina.
- Aulas: `2026-11-25` teste de criativo · `2026-11-30` web-to-app · `2026-12-04` estrutura e verba · `2026-12-09` poucas vendas · `2026-12-18` remarketing e exclusões · `2026-12-23` entrega parada e regras automáticas · `2026-12-28` qualidade do sinal (CAPI, EMQ, deduplicação, portão S) · `2027-01-01` histórico de alterações e rotina de 5 min pelo celular.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `carnucci-dados/desempenho/NOTAS.md`, `metas/PLANO-1000.md`.
