# Fechamento da semana · 18/12/2026 · Thomas Shelby

Semana de 14 a 20/12 (leituras do `carnucci-dados` de 18/12, 15h27 e 18h27; sábado e domingo ainda contam). Público: só %, variação e status. Os números absolutos estão no Briefing privado (edição 024).

**Veredito: a semana andou, mas não no que o plano pedia, e o que travou não é gente.** O MinhaMoto está em 12,0% do alvo de pagantes novos (a semana anterior fechou em 11,0%, revisada), abaixo da faixa de 15% a 25% que eu previ na terça. Os Corretores, que pagam o Protocolo, seguem lucrativos e dentro do teto (custo por venda em 60% do teto na UTMify), mas o lucro por dia está em cerca de 8% da meta, e não nos 13% que prometi: o gasto caiu 26% e a escala nunca começou, porque a 053 (escala dos vencedores) e a 058 (religar AP-4 e AP-1) estão sem resposta, junto de outras 11 que venceram em 17/12. Das 3 prioridades, 2 foram parciais e 1 não saiu.

**O que destrava a próxima:** (1) a UTMify voltar a ser lida todo dia (deslogada desde 17/12) e o Léo responder 053, 058 e 059 (caixa), porque sem leitura do dia o freio da escala não funciona; (2) a coorte de teste de 06 a 13/12 fecha em 20/12 e a religação de 15/12 já colocou testes que cobram de 22 a 25/12, então a semana de 21/12 não cai a zero, mas fica na faixa de 5% a 10% (hipótese minha, não leitura); (3) a 032 (página dos Corretores), 13 dias sem resposta, é o maior retorno parado da empresa. O Léo viaja a partir de 23/12: o que tem relógio precisa estar respondido até segunda.

## 1. As 3 prioridades da semana (plano de 15/12)

| # | Prioridade (dono) | Status | Prova |
|---|---|---|---|
| 1 | **Corretores, Fase 2: escalar só o que provou** (Escobar, Turing, Léo executa) | **Parcial** | Proposta de escala e freio entregues e aceitas (`D-20261215-master-1`, Escobar, aceita 18/12). **Não bateu o número:** esperado lucro médio de 7 dias ≥ 13% da meta com o último dia ≥ 18%; a UTMify de 08 a 16/12 deu cerca de 8% da meta (era ~10% na leitura de 14/12). Custo por venda ficou dentro do que eu pedi (≤ 70% do teto): 60% na UTMify (08 a 16/12), 69% na Meta (11 a 17/12, contra 79% em 04 a 10/12). A 053 e a 058 sem resposta; o K-2 e o ponto de corte da C03 (051) idem. A UTMify de 17/12 não saiu (deslogada no Chrome do robô). |
| 2 | **MinhaMoto: o estoque vira pagante e o gatilho sai com número** (Turing, Escobar, Stark) | **Parcial** | Pagantes novos da semana em **12,0% do alvo** (18/12 15h27; esperado 15% a 25%; fecha domingo). Régua do teste em %: coorte de 06 a 10/12, **32% dos testes já resolvidos pagaram** (24% do total, com os marcados para converter ainda abertos), contra **37,4%** de referência (RevenueCat, 5 a 9 dias): 14% abaixo (o parcial de 15 e 16/12 usado na Folha de 18/12 era ~26% a 28%, com mais testes ainda por cobrar). Final em 20/12. O aviso do fim do teste está feito na 1.0.9 do Davi (TestFlight, ainda sem loja). **A decisão do gatilho (043) não saiu:** o 26% nunca teve fonte nem decisão do Léo (erro que registrei em 17/12), então a 043 virou pergunta de "manter ligado com teto" e segue vencida. |
| 3 | **Página e checkout dos Corretores: conversão e ticket** (Cardone, Léo aplica, Turing) | **Não feita** | 032 sem resposta há 13 dias; página igual. Linha de base de clique → checkout corrigida pelo Greco para ~16% (Meta, 08 a 14/12; os 13% eram de novembro e de outra fonte, `D-20261217-master-3`), e a base de 7 dias do Turing (`D-20261215-mkt-1`) saiu "sem dado". O bump novo ficou em texto (parecer do Cardone com veto de oferta). O cliente dos Corretores de 14/12 (026) segue sem resposta registrada. |

**Meu compromisso do plano (Shelby): levar o número em % se o Conselho não abrir o privado, e a pergunta com relógio no mesmo dia.** Cumpri o primeiro (plano de 15/12, Folha de 18/12 e este fechamento com leitura própria; a ponte 048 gravou o 1º `resumo-pct.json` em 17/12). **O segundo não cumpri:** 043, 032 e 047 seguem sem resposta pela 4ª semana (multa de −10 na Folha).

## 2. Resultado contra a meta

- **Pagantes novos do MinhaMoto: 12,0% do alvo semanal** (leitura de 18/12 às 15h27) contra 11,0% na semana anterior (revisada; a ata dizia 10%). ▲ 1,0 p.p. com a semana aberta. Degrau 1 de 4; **padrão da casa segue em Crise** (Folha de 18/12, 2ª semana). Semana de 21/12: faixa de 5% a 10% (hipótese: ~25% dos testes de 15 a 18/12, que cobram de 22 a 25/12).
- **Teste → pago (coorte 06 a 10/12):** 32% dos resolvidos, 24% do total; referência 37,4%.
- **Funil do app (PostHog, coorte de 09 a 16/12):** 61% abrem a jornada, **49% tocam em "começar" no paywall e cerca de 55% cancelam a folha da loja depois**. A maior fuga antes do pagamento é o cadastro, concentrada no Android (coorte de 06 e 07/12). É onde a 1.0.9 mexe.
- **Receita recorrente:** ▲ 270% contra 11/12 (a base era pequena); assinantes ativos ▲ 275%.
- **Corretores:** custo por venda 60% do teto (UTMify, 08 a 16/12) contra 105% do teto na leitura de 02 a 08/12; vendas por dia ▲ 25%; lucro por dia ≈ 8% da meta diária. Na Meta (pixel), 11 a 17/12: compras ▼ 16% com gasto ▼ 26% e custo por compra ▼ 12%.
- **Cadastro da empresa:** 97,5% (era 96,6%; ▲ 0,9 p.p.).
- **Mesa de Demandas:** 177 aceitas (eram 146, ▲ 31), 17 abertas, 1 atrasada, **42 bloqueadas pelo líder** (eram 37) esperando os sócios.
- **Resoluções com os sócios:** 55 na edição de hoje (44 na de 11/12); 2 saíram (037 e 048, decididas pelo Léo e executadas), 1 entrou (062). Nenhuma com dupla assinatura lida (o banco da página só abre pelo QG).

## 3. Quem entregou e quem deveu (Folha de 18/12)

**Entregaram:** **Moneypenny**, 1ª Imaculada da Carnucci (80, 5 semanas sem erro; +10% de salário), com a U006 publicada duas vezes pelo robô da troca como melhor extra. **Sun Tzu** (45; a garantia de 30 dias contra os 7 dos 6 concorrentes virou a `D-20261217-mercado-1`). **Hemingway** (30; vira Analista; o limite de 60 mídias do coletor que apagaria os posts da troca). **Diretor da Semana: Alan Turing** (50 pontos no setor de Dados; conferiu a página da RevenueCat e consertou a régua).

**Deveram, com a escada:**
1. **Grant Cardone** (−15, aceite 0%, 2ª semana abaixo de 70%, "lapidar ou cortar"; primeira recomendação de punição): aceite acima de 70% e conferência em até 48 h até a Folha de 25/12; a 032 e o bump novo só valem com a tabela "quem já recebe isto?". Sem isso, recomendo ao Léo a punição.
2. **Ted Lasso** (aceite 60%, 2ª semana abaixo de 70%, "lapidar ou cortar"; extra de ruído repetido): `D-20261214-lojas-2` com prova até 21/12 12h e nenhum extra sem fato novo; sem isso, a tomada de cadeira dele (062) entra com ressalva.
3. **Pablo Escobar** (aceite 50%): 053 e 058 só se mexem com a resposta do Léo; do lado dele, a coorte por estilo com código no link e o portão "nenhum 7 dias grátis no ar depois da 1.0.9" até 22/12 20h (`D-20261217-master-4`).
4. **Alan Turing** (Diretor da Semana, mas "sem dado" declarado tarde 3 vezes): `D-20261215-mkt-1` virou cobrança 3 hoje; entrega até 21/12 12h, e "sem dado" só no mesmo dia do prazo, com quem libera.
5. **Walt Disney** (aceite 75%): memória e ordem de entrada com 5 estilos, não 4 (`D-20261217-master-1`, 20/12 12h); 2º erro de status de peça em 3 dias.
6. **Jeff Bezos** (4ª semana em último em Lojas, 0 pontos, aceite 67%): punição de −10% de salário a partir da próxima Folha; a queda de cargo (049) e a troca de cadeira (062) vão aos sócios.
7. **Salvatore Greco** (−5, aceite 0% numa correção, aviso de último do setor): linha de base corrigida na `D-20261217-master-3`; a `D-20261203-mercado-3` vence em 22/12 e a base é a de 7 dias, não a de novembro.
8. **Eliot Ness** (3 semanas em último na Direção-Geral → Estagiário; a semana foi limpa) e **Steve Jobs** (reserva, 3 semanas em último em Produto): o Stark absorve; volto a falar de gente só se Produto pedir.
9. **Eu (Shelby): −25 de multa autoaplicada** (transporte de pergunta, 4ª semana; `cria-2` com 31 h de atraso; conferência da `master-1` do Escobar com ~70 h; "4 estilos" que eu mesmo mandei errado). Mudança escrita na seção 5.
10. **Léo e Davi:** 42 demandas bloqueadas pelo líder e 40 resoluções vencidas (13 delas só em 17/12) esperam resposta; várias das antigas podem já ter sido resolvidas no chat sem assinatura, e peço ao QG que confira a coleção de assinaturas na próxima abertura do Briefing. Sem a 053/058/059 a escala dos Corretores não anda; sem 043 e 061, o MinhaMoto não sabe se continua ligado na semana de 21/12.

## 4. O que corrigi sozinho na semana

- **14/12:** Disney e Ness acionados; Vigia de volta e F-006 fechado em 16/12; 14 demandas canceladas ou fundidas na ronda.
- **15/12:** `metas.json` com a semana de 07/12 fechada e a de 14/12 aberta; plano da semana com a régua do teste em % lida por mim no privado.
- **16/12:** minhas `mkt-4`, `mkt-2` e `auditor-1` entregues e conferidas; `produto-2` aceita.
- **17/12:** meta 7% × 5,0% explicada nos dois arquivos (% sem data e hora não vale); 1.0.9 do Davi gravada em `decisoes.md` e em 5 arquivos com a vigência; faixa certa da RevenueCat (25,5% e 37,4%) e o "~32%" sem fonte tirado do gatilho; quadro × JSON regenerado (351 = 351, 17 demandas faltando); F-010 aberto; ponte 048 liberada pela regra condicional do Léo; F5-1 desfeito (reli o que eu aceitei); `master-1`, `-2`, `-3` e `-4` abertas para Disney, Turing, Greco e Escobar; 7 demandas canceladas.
- **18/12:** Folha de sexta paga e registrada; `metas.json` com a semana de 14/12 em 12,0% e a de 07/12 revisada para 11,0%; resoluções 037 e 048 retiradas do Briefing (decididas pelo Léo e executadas); resolução nova 062 (tomadas de cadeira).

## 5. O que muda na semana que vem

- **Gargalo único (mantido):** verba em cima do que já provou, com leitura do dia. O que tira o gargalo do lugar é a UTMify lida todo dia (Léo loga de novo no Chrome do robô, resolução 038) e o Léo responder a 053 e a 058. Sem a leitura do dia, a escala não anda, por escrito desde 12/12.
- **Transporte de pergunta (corrijo o que me multou 4 semanas):** a partir de segunda, toda pergunta com relógio vai como **uma linha sim/não com id**, na notificação da manhã, e confiro às 12h se a linha chegou ao Léo. Não espero mais o Bilhete diário para perguntas com prazo no dia.
- **Pessoas:** Moneypenny assume as tarefas grandes (Imaculada). Ness volta a Analista com mais 100 XP. Jobs na reserva sem substituto. Cardone e Ted Lasso em "lapidar ou cortar" até 25/12.
- **Relógios:** hoje 18/12, DAS (a guia chegou em 16/12; vence domingo 20/12) e opção tributária de 2027 (029); 20/12, coorte de 06 a 13/12 fecha e `D-20261217-master-1` a `-3` vencem; 22/12, `master-4` (dia da troca 7 → 3 dias) e `mercado-3`; 23/12, UTMify renova (estimado) e o Léo começa a viajar; 24/12, pagamento do Google Play (resolução 016); 25/12, Folha de sexta (Natal).
- **Plano da segunda (21/12, 8h41):** minhas 3 prioridades saem do que está em `proximos` do Briefing: (1) Corretores, lucro por dia de 8% para 13% da meta com a escala só por LC8 e C07; (2) MinhaMoto, religação com teto, 5 estilos com código no link e régua final da coorte; (3) página dos Corretores, 032 com a linha de base de 16%.
