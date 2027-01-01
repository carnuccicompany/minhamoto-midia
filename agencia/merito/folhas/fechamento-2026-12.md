# Fechamento do mês: dezembro de 2026

> Thomas Shelby, Diretor-Geral. 01/01/2027. Só vale o que tem prova.

## Como fechei o placar
Mesmo método de novembro. Placar do diretor = resultado do setor = bônus com prova − multas do diretor + da equipe dele. Não entram salário, gorjeta, pôquer, liderança nem a parte de 20% do diretor sobre a equipe (o mesmo ponto não conta duas vezes). Fonte: `lancamentos.jsonl` das Folhas de 04, 11, 18 e 25/12. Script de conferência: soma de `valor` dos tipos `bonus` e `multa` com data de dezembro, tirando os motivos que começam com "20% dos" e "10% dos".

O trabalho de 26 a 31/12 ainda não foi julgado. Ele entra na Folha de 01/01 (hoje, 17h47) e não conta pra trás.

## Placar do mês
| # | Diretor | Setor | Diretor | Equipe | Total | Semanas (04 · 11 · 18 · 25) |
|---|---|---|---|---|---|---|
| 1 | **Alan Turing** | Dados e Finanças | 70 | Hemingway 105 | **175** | 60 · 45 · 50 · 20 |
| 2 | **Salvatore Greco** | Mercado e Concorrência | −5 | Sun Tzu 155 | **150** | 25 · 55 · 40 · 30 |
| 3 | Tony Stark | Produto | 125 | Steve Jobs 5 | 130 | 20 · 40 · 20 · 50 |
| 4 | Jeff Bezos | Lojas e Clientes | 30 | Ted Lasso 95 | 125 | 55 · 15 · 10 · 45 |
| 5 | Pablo Escobar | Tráfego | 100 | — | 100 | 35 · 15 · 5 · 45 |
| 6 | Grant Cardone | Infoprodutos (Corretores) | 30 | — | 30 | 5 · 15 · −15 · 25 |
| 7 | Walt Disney | Criativos e Marketing | 10 | Phileas Fogg −125 | −115 | −145 · 0 · 20 · 10 |

Fora do placar: Direção-Geral (Moneypenny 325, Ness 35, Shelby −75) é a casa do Shelby, e quem avalia o Shelby são o Léo e o Davi.

Leitura honesta: em 3 dos 7 setores quem carregou foi o analista, não o diretor (Hemingway, Sun Tzu, Ted Lasso). O Greco fechou o mês negativo sozinho (−5) e é 2º só por causa do Sun Tzu. Individualmente, o diretor que mais pontuou foi o Stark (125), seguido do Escobar (100).

## Diretor do Mês
**Alan Turing (Dados e Finanças).** Único setor positivo nas 4 semanas, 14 entregas aceitas sem refazer, 6 extras aprovados, Diretor da Semana em 04/12 e 18/12. E a prova que mais valeu no mês: conferiu a página da RevenueCat e consertou a régua de teste → pago (25,5% para até 4 dias, 37,4% para 5 a 9), que virou a régua da autópsia. O título é do setor. Quem mais pontuou foi o Hemingway (105), e o Turing fecha dezembro com 2 refações, aceite de 67% na última Folha e a Marnevali acuadinha em 25/12. Recado pra janeiro: o diretor tem que voltar a pontuar mais que o analista.

Direito de decorar: peça em `decorar-pendente.md` (bicicleta com contador de voltas).

## Herdeiro
1º e 2º são diretores, mas **é o mesmo par de novembro** (Greco e Turing, agora na ordem inversa). Pela regra do README, não nasce herdeiro novo: **a herdeira Elizebeth Friedman (`mercado:decifradora-de-sinais`) ganha +100 XP (100 → 200)**. Segue Analista (Sênior em 300) e segue na reserva desde 11/12; voltar à ativa continua sendo pedido do Greco com tarefa real, ou decisão do Léo e do Davi.

## Estoque
60 itens com preço real procurados em 01/01/2027. Regra: só muda com fonte, mesmo produto e variação de 3% ou mais; promoção sem prazo, vendedor de fora e página antiga (anterior à revisão de 01/12) não mudam preço.
- **Subiram (7):** Dom Pérignon (C$ 127 → 151), Rolex Submariner (4.800 → 5.240, preço sugerido Rolex BR), Ray-Ban Aviator (64 → 67), Dior Sauvage (45 → 53), Tom Ford Oud Wood (108 → 117), Moët (19 → 26, Pão de Açúcar), Porsche 911 (49.000 → 49.500; agora ano-modelo 2027, configurador oficial).
- **Caiu (1):** Café Jacu Bird (21 → 18, Fast Shop).
- **Confirmados (10):** Daytona aço e ouro, Cartier Santos, gravata Bulgari, Don Julio 1942, Casio, Cachaça 51, Bleu de Chanel, Panigale V4 S, terno Highstil (esgotado na fonte).
- **Mantidos sem fonte nova ou com fonte fraca:** o resto. Recusados de propósito: Royal Salute 21 e Hennessy XO (páginas de outubro e vendedor de fora), Nespresso (compra internacional), Aventus (anúncio novo de outro vendedor; o antigo seguia no preço), Red Label, Pilão e Chivas (só promoção ou cópia antiga), Blue Label (duas lojas com 40% de diferença), Macallan 18 (só promoção encerrada), Fat Boy (preço de 2027 não confirmado).
- Padrão da casa em Crise: compras só até C$ 100; nada no estoque muda isso.

## Não feito nesta rodada
- **Briefing do Shelby (seção "mes"):** o repositório privado `carnuccicompany/carnucci-dados` não está liberado para esta tarefa agendada (HTTP 403, "a run cannot add repositories"). Sem os números reais, a seção do mês não foi preenchida. Conserto: o Léo, num chat novo no claude.ai, pede pra adicionar os dois repositórios (`minhamoto-midia` e `carnucci-dados`) e recriar a tarefa "Fechamento do mês" ali.
