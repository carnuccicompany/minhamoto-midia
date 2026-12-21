# Plano da semana · 21 a 27/12/2026

Thomas Shelby · escrito na segunda, 21/12. Só % e status (repositório público).

## Onde a semana passada fechou
- **MinhaMoto, 14 a 20/12: 13% do alvo de pagantes novos** (`carnucci-dados/resumo/semanal.json`, leitura de 21/12 06h05; a de 20/12 21h30 dava 12%). A anterior fechou em 11%. **Esperado era 15% a 25%: não bateu.** Padrão da casa segue em Crise.
- **Teste → pago (coorte 06 a 13/12, 7 dias, fechada):** 28% do total, 35,9% dos resolvidos, contra 37,4% de referência da RevenueCat (amostra 30 a 99).
- **Corretores, que pagam o Protocolo:** UTMify, 7 dias até 19/12: custo por venda em 60% do teto e **lucro por dia em 8% da meta** (o plano da semana passada pedia 13%: não bateu). Pela Meta, 14 a 20/12, custo por compra em 53% do teto; 20/12 foi o melhor dia (~31% da meta, estimativa do pixel, um dia só).

## Gargalo
- **Lucro diário:** volume com lucro nos Corretores. O custo está dentro do teto e a verba quase não subiu; a página (032) segue parada, então ticket e conversão também.
- **Funil do MinhaMoto:** de **abriu o app → começou o teste (~8%)**, e dentro dele a folha de pagamento da loja: ~55% cancela depois de tocar em começar (PostHog, leitura de 17/12, builds anteriores à 1.0.9). Na 1.0.9 o paywall abre no anual e, no Android em 18 e 19/12, ~~só ~9%~~ ~17% de quem iniciou no anual confirmou, contra ~31% do mensal de 7 dias (aula do Produto de 21/12, parcial, amostra 30 a 99, pista; o ~9% de 20/12 eram 2 dias, corrigido pelo Shelby na ronda de 21/12 noite). Entrada de teste também é baixa, mas subir verba do app agora não cabe no caixa.

## As 3 prioridades
| # | Prioridade | Dono | Número esperado | Prazo |
|---|---|---|---|---|
| 1 | **Corretores: mais lucro por dia, com freio, e leitura que sobrevive à viagem** | Pablo Escobar (com Turing) | lucro por dia de 8% para **13% ou mais** da meta (7 dias), custo por venda ≤ 70% do teto | regra de leitura sem notebook até 22/12; número em 27/12 |
| 2 | **MinhaMoto: não perder quem toca em começar na 1.0.9** | Tony Stark (com Turing e Escobar) | semana em **10% a 15% do alvo** (hipótese); teste → pago da 1ª coorte de 3 dias ≥ 25,5% | proposta do paywall até 22/12; régua em 27/12 |
| 3 | **Corretores: quem paga recebe, e a página vende mais** | Grant Cardone (com o Léo aplicando) | zero comprador sem acesso; clique → checkout de ~16% para 20% e ticket +10% | compradores até 22/12; página aplicada até 22/12; 1ª leitura 27/12 |

**1. Corretores.** Na semana (Meta, % do teto): AP-1 34%, LC8 43%, LC7 46%, AP-4 50%, C07 56%. AP-1 e AP-4 voltaram a gastar (nº 058 cumprida por fato). ~~Escala só por LC8 e C07~~ → **AP-1 e LC8**, +20%, depois de conferir a UTMify do dia (nº 053). Contingência: a UTMify é lida pelo Chrome do notebook; a partir de 23/12, sem leitura da UTMify não se sobe verba, e anúncio acima de 70% do teto na Meta por 2 dias volta à verba anterior.

**2. MinhaMoto.** A hipótese de 10% a 15% vem dos testes ainda ativos com renovação ligada (NOTAS 20/12) vezes os ~50% que "vão converter" viraram pagamento; o plano de sexta dizia 5% a 10%, antes de saber que a entrada continuou. Na primeira cobrança de 3 dias (a partir de 21/12) a comparação é só com 25,5%. Verba: a que já existe, sem subir (043). Nenhum anúncio com "7 dias grátis": os 2 no ar ainda não foram conferidos por ninguém, e os 5 estilos (061) precisam de novo render sem o cartão.

**3. Página e entrega.** Dois compradores em 5 dias sem o e-mail de acesso: é entrega, reembolso e reputação. A página está parada há mais de 2 semanas e é o maior retorno sem verba. Cardone está em "lapidar ou cortar" até a Folha de 25/12; esta é a prova dele.

## Fica de fora nesta semana
- Verba nova no MinhaMoto e troca de cadeira (062 segue com os sócios).
- Criativo ou carrossel novo do orgânico como prioridade da empresa: em 87 posts, 0 salvamento e 0 compartilhamento (relatório de 21/12). A troca acaba em ~22/12 sem fila depois (nº 063).
- Gringa além da pesquisa que já roda; função nova no app que não seja o paywall.

## Antes da viagem (23/12): o que tem relógio
- Google Play: conferir no Console que o aviso de remoção de 24/12 sumiu (016).
- Gerenciador: os 2 anúncios do app falam "7 dias grátis"? Se falam, trocar ou pausar.
- UTMify: renovação estimada em 23/12 (conferir cartão).
- Contas: lista de 15 minutos de segurança antes de viajar (resolução 065; detalhe só no privado).

## Ronda (resolvido sem os sócios)
- `metas.json`: semana de 14/12 fechada em 13% e a de 21/12 aberta.
- Aceitas as 3 entregas que pedi (D-20261217-master-1, -3 e -4).
- `COMO-TRABALHAR-PELO-CELULAR.md`: ambiente corrigido para **Default** (vale o `CLAUDE.md` de 18/12).
- Correção ao Turing: a D-20261219-trafego-1 rotula a coorte de 15 a 22/12 como "7 dias"; desde 18/12 há testes de 3 dias misturados (entra na D-20261221-master-2).
- Demandas abertas: D-20261221-master-1 (Escobar), -2 (Stark), -3 (Cardone).
