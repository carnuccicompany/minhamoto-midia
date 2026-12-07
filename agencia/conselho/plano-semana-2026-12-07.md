# Plano da semana · 07 a 13/12/2026 · Thomas Shelby

Público: só %, variação e status. Números absolutos estão no Briefing privado (edição 013).

## 1. Onde a semana passada fechou (30/11 a 06/12)

- **Assinantes pagos novos do MinhaMoto: 3,0% do alvo semanal** (`resumo/meta_pct.json` e `semanal.json`, 07/12 01h20). Degrau 1 de 4; a semana anterior fechou em 0%. Subiu de 1,0% (leitura de sexta) para 3,0% com o fechamento do domingo. Abaixo da faixa de 5% a 15% da hipótese; não bateu o degrau.
- **Por que ainda não mede nada:** o app só cobra depois do teste de 7 dias com cartão. Os anúncios de 28/11 entraram, ficaram pausados de 01 a 03/12 e o MinhaMoto só voltou a gastar em 06/12. A 1ª coorte de teste → pago (28/11 a 01/12) só dá leitura útil em 09/12.
- **Testes ativos no RevenueCat: já há dezenas** (mais que quadruplicaram desde 04/12; número no privado). É o estoque que vira pagante nesta semana: cada ponto de conversão do teste vale mais que qualquer criativo novo.
- **Corretores (o que paga o Protocolo):** a UTMify segue parada desde 29/11 (8 dias). Pela Meta, que superestima venda, o custo por compra ficou bem abaixo do teto em 04 a 06/12 e a ESCALA anda no 3º dia; sem UTMify não dá pra dizer se há lucro. Última leitura confiável (até 29/11): custo por venda ~40% acima do teto, ROAS < 1.
- **Casa:** 17 abertas, 2 atrasadas, 33 bloqueadas pelo líder (esperam resposta dos sócios), 114 aceitas. Padrão da casa em Ouro; avaliação por meta fica pra Folha de 11/12.

## 2. Gargalo único

**Ninguém lê o que acontece depois do clique.** Nos Corretores falta o lucro do dia (UTMify parada); no MinhaMoto falta a leitura de teste → pago por coorte. Enquanto isso, corte e escala saem por proxy (Meta, custo por teste). A semana toda é para trocar proxy por número de venda real.

## 3. As 3 prioridades da semana

| # | Prioridade | Dono | Número esperado | Prazo |
|---|---|---|---|---|
| 1 | **Teste → primeiro pagante lido por coorte, e custo por pagante do MinhaMoto (iOS e Android juntos, ordem do Léo de 03/12).** Turing entrega a leitura de coorte em %, por plataforma; Escobar corta ou mantém pela régua de duas camadas (teste só pausa; escalar exige teste → pago). | Turing (leitura) e Escobar (corte) | Pagantes novos **≥ 5% do alvo** na semana (era 3,0%); 1ª leitura de coorte em 09/12 e a 2ª em 13/12; custo por teste lido todo dia, em % do teto | 1ª leitura 09/12 18h; fechamento 13/12 |
| 2 | **Lucro dos Corretores com número do dia.** Religar a UTMify (resolução 2026-12-038, só o Léo) e, até lá, leitura diária pela Meta marcada como "superestima"; ESCALA corta AP-1 se a UTMify não confirmar; vencedor não migra de campanha. | Escobar (corte e leitura) com Turing (número) | Custo por venda **de ~40% acima para dentro do teto** na UTMify; ESCALA passando das 50 vendas lidas | UTMify de volta 08/12; leitura de corte 10/12; fechamento 13/12 |
| 3 | **Conversão da página dos Corretores e cliente do Mapa Visual atendido.** Página do plano único sem contador que reinicia e sem "De R$ 133,40" sem origem (parecer jurídico de 04 e 05/12), com rodapé legal; clique → checkout é o gargalo (13% hoje). O cliente do Mapa Visual está sem material desde 25/11 (risco de estorno). | Cardone (texto e leitura), Léo (aplica a página e manda o material) | Clique → checkout de **13% para 20%** (corta ~35% do custo por venda, hipótese do Turing); Mapa Visual atendido | Página e material até 09/12; 1ª leitura 12/12 |

**Meu compromisso (Shelby):** ponte de % do QG, pergunta com relógio no mesmo dia, 1ª leitura teste → pago com o Turing em 09/12. Falhei nisso na semana passada; entra na Folha de 11/12.

## 4. O que fica de fora

- Orgânico (carrossel, Instagram novo 037, fila que acaba em 17/12): barato e automático; só Dicas e hacks, sem hora nova de ninguém. O Instagram novo só depois de P1 e P2 lerem.
- Norte da gringa (Portugal primeiro, radar da concorrência, RGPD): pesquisa fica no ritmo normal, sem demanda nova.
- Reposição de produção diária, vídeos A/B e novos criativos do MinhaMoto: só depois da 1ª coorte (09/12).
- Mexer em preço, campanha ou app: continua dos sócios.

## 5. Relógios da semana

PIX dLocal 09/12 (resolução 017), IARC e conferências de loja 11/12 (023), Folha de sexta 11/12, opção tributária 12/12 (029), Age Signals 15/12 (014), DAS 20/12, pagamento do Google Play 24/12, declaração de trader no Google Play 01/02/2027 e classificação etária da Apple 12/01/2027 (`D-20261207-professor-2`).

## 6. Ronda do Shelby (07/12)

- **Corrigi:** `merito/metas.json` com os 3,0% da semana de 30/11 e a semana de 07/12 aberta; cancelei `D-20261130-master-1` e `-master-3` (minhas, bloqueadas por falta de acesso a dado) em favor das 3 demandas novas; aceitei `D-20261130-master-7` (plano do teste de 7 dias) e `D-20261126-master-2` (mapa da gringa).
- **Cobrei:** Hemingway (`D-20261130-dados-3`): o funil do relatório de hoje saiu com "0 de 6 etapas" porque a tarefa dele não abre o `carnucci-dados`; a causa é de acesso, não de entrega, e a leitura em % fica com o Turing (demanda nova P1). Moneypenny: `D-20261204-master-secretario-1` segue aberta (tabela de vencimentos depende de datas do Léo; 9 de 14 ferramentas sem data).
- **Demandas abertas hoje:** `D-20261207-master-1` (Escobar), `-master-2` (Turing), `-master-3` (Cardone).
