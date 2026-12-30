# D-20261230-professor-2 · Fechamento de dezembro: linha pro Léo e roteiro até 06/01 (Turing, 30/12/2026 10h55 BRT)

Sem R$ no público. Método: `conhecimento/areas/dados-financas/aulas/2026-12-30-fechamento-do-mes-e-dre-gerencial.md`. Itens marcados [confirmar] não foram lidos na fonte oficial nesta rodada (privado 403, RevenueCat e lojas bloqueadas pelo proxy antes).

## (1) Linha sim/não para o recado do Léo de 31/12 cedo
> **Léo, sim ou não: hoje ou amanhã até as 15h, você exporta da Kavoo (vendas, reembolsos e taxas de 01/12 a 31/12, mais 01 a 30/12 se o painel só deixar por período) e salva no carnucci-dados em `financeiro/kavoo/2026-12/`?** A Kavoo-Base suspende em 31/12 às 17h41 e, sem o export, o fechamento dos Corretores fica "sem dado". **Recomendo SIM:** leva ~10 minutos e é a fonte que confirma o lucro diário do Protocolo e calibra o fator Meta÷UTMify de janeiro.

Caminho no painel: **não confirmei o caminho exato do menu da Kavoo** (sem acesso). Peça ao Léo para usar o relatório de vendas com filtro de data aberto (é como ele já faz o suporte, decisoes 08/12) e exportar também reembolsos/estornos. Se o menu não tiver export, vale print de cada página do período. Corte pelo horário de Brasília, 31/12 até a hora do export (anotar a hora).
Aviso: se o Léo exportar às 15h de 31/12, as vendas de 31/12 depois disso entram em export complementar em 01/01 (se a conta ainda abrir) ou ficam "sem dado + quem libera".

## (2) Roteiro do fechamento de dezembro (cut-off 31/12 23h59 BRT; fechado até 06/01, 5 dias úteis)
| Dia | Passo | Fonte e hora de corte | Dono |
|---|---|---|---|
| 31/12 até 15h | Export da Kavoo (vendas, reembolsos, taxas) | Kavoo, hora do export anotada | Léo |
| 31/12 noite | Último placar do mês (Meta, gasto e compras por conjunto) | Gerenciador da Meta, até 23h59 BRT; coleta do Arquivista 01/01 | Arquivista |
| 01/01 | Congelar MinhaMoto: assinantes e mensal do mês pela RevenueCat; anuais ativos | RevenueCat, leitura 01/01 (hora anotada) | Turing |
| 02 a 05/01 | Conciliações abaixo | extratos | Turing + Léo |
| 05/01 | Subir DRE gerencial para o privado (R$) e a versão em % para o público | carnucci-dados | Turing |
| 06/01 | Checklist assinado e arquivado com a data; mês fechado só reabre com nota | NOTAS.md | Turing / Shelby |

**Conciliações (diferença > 2% sem causa = item aberto com dono):**
1. Corretores: vendas da Kavoo × entradas no Mercado Pago (o dinheiro cai direto lá, decisoes 09/12), com reembolsos/MED.
2. MinhaMoto: RevenueCat × relatório de repasse da Apple (dezembro cai em 28/01 ou 04/02) e do Google (~15/01); em dezembro o que existe é "a receber", conciliar na ponte de caixa. [confirmar prazos no oficial de cada loja]
3. Mídia: fatura da Meta × gasto do Gerenciador (multiplicador do tributo da fatura).

**Ordem das linhas da DRE gerencial** (Corretores e MinhaMoto separados, depois empresa):
1. Receita bruta: Corretores = front + bumps pela Kavoo; MinhaMoto = mensal do mês + 1/12 de cada anual ativo (decisão do Léo, 25/12), nunca o anual inteiro.
2. (−) reembolsos, estornos e MED
3. (−) comissão da plataforma/loja e taxa do meio de pagamento
4. (−) tributo sobre a receita (DAS)
5. = receita líquida
6. (−) mídia
7. = margem de contribuição
8. (−) ferramentas e custos fixos (Kavoo, UTMify, Dolphin, ElevenLabs, contas de loja, contador)
9. = resultado do mês; ao lado resultado ÷ 31 dias = lucro médio por dia contra a meta do PLANO-1000.
Abaixo: ponte de caixa (anual entra inteiro no caixa e 1/12 na DRE) e provisão de reembolso (taxa de 3 meses × vendas dentro da garantia de 30 dias). Cobrança recusada em carência não é receita.

**O que fica "sem dado + quem libera" hoje:**
- UTMify de 29/12 em diante e fator Meta÷UTMify real: Léo (religar/logar ou print de 7 dias); ver D-20261228-trafego-1.
- Teste→pago por loja de 18 a 27/12: Léo/privado (D-20261228-produto-1).
- Kavoo antes do export: Léo. Taxa exata cobrada (percentual) da Kavoo: sem leitura; vem do export.
- Critério bruto × líquido da receita da RevenueCat: não lido; conferir no painel antes de somar com a Kavoo.
- Repasses de dezembro da Apple/Google: só caem em janeiro/fevereiro.
- Estorno das 3 compras repetidas de 05/11 (pendência fixa do Léo, decisoes 08/12): lembrar no fechamento.

**Versão pública (só %):** margem de contribuição ÷ receita líquida, lucro médio por dia ÷ meta, variação ÷ novembro.

## (3) Pergunta ao contador em 1 linha (via Léo)
"As vendas a receber em 31/12 (Pix/cartão ainda não repassados pela Kavoo e repasses das lojas) entram no DAS de dezembro, como diz a CGSN 196 (vence 20/01/2027), no nosso regime?" Fonte da norma: imprensa (Jovem Pan, 25/11/2026); [confirmar com o contador, e se o app vendido por loja entra]. Sem resposta, o fechamento mostra os dois cenários.
