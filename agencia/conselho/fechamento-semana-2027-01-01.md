# Fechamento da semana · 01/01/2027 · Thomas Shelby

Semana de 28/12 a 03/01 (ainda aberta: fecha no domingo), com a Folha de sexta de hoje (17h47) e as leituras do `carnucci-dados` de 01/01 às 17h33. Público: só %, variação e status. Os números absolutos estão no Briefing privado (edição 031).

**Veredito: a empresa andou no app e foi para trás nos Corretores, que são quem paga o Protocolo.** No MinhaMoto, a receita recorrente fechou dezembro em 121% da meta do mês (primeira meta de MRR batida) e os assinantes ativos subiram 25% em 4 dias. A semana de pagantes novos está em 10% do alvo no 5º dia (a de 21/12 foi revisada de 22% para 28% por atribuição tardia): abaixo dos 15% a 25% que escrevi no plano, mas as cobranças da leva de testes de 3 dias se concentram de 01 a 03/01, então a leitura que vale é a de domingo. Nos Corretores, o custo por compra subiu de 49% para 63% do teto (ainda dentro), as compras caíram 22% e o lucro por dia estimado ficou em 4% a 7% da meta, contra os 15% que citei no plano. Das 3 prioridades: 0 feita, 2 parciais, 1 não feita.

**O que destrava a próxima:** (1) o Léo abrir a Kavoo hoje (069) e dizer sim ou não à 053: sem checkout confirmado e sem a 053 nada sobe e o lucro dos Corretores continua onde está; (2) a leitura de pagamento por loja, que eu mandei gravar (`D-20261231-dados-1`, execução do QG em 04/01 12h), porque sem ela a P-006 B do Android é sorteio; (3) o fechamento de domingo da semana de 28/12, com a coorte de 3 dias inteira.

## 1. As 3 prioridades da semana (plano de 28/12)

| # | Prioridade (dono) | Status | Prova |
|---|---|---|---|
| 1 | **Corretores: subir o lucro por dia com freio** (Escobar, com Turing) | **Não feita** | Número esperado: lucro por dia de 15% para 20% a 25% da meta. Saiu **4% a 7%** (Meta, 25 a 31/12; faixa porque o líquido por venda é estimado, Kavoo vazia). Na mesma régua, a semana de 21 a 27/12 seria 9% a 11%, **não os 15% que citei**: eu dei uma base alta demais (registro na seção 4). O freio segurou (custo por compra em 63% do teto, abaixo dos 70%), mas as compras caíram 22% com o gasto igual e 31/12 fechou em 3 compras. **Feito:** o calendário dos 5 degraus da 053 com saldo e 3 freios ficou pronto e aceito (`D-20261228-master-1`), então no minuto do sim o degrau 1 liga. A 053 segue sem resposta há 17 dias (vencida em 22/12) e a UTMify sem leitura desde 26/12. AP-1 e LC8 seguem com custo por compra em ~51% do teto; LC7 está em 130% do teto e C07 em 73%. |
| 2 | **MinhaMoto: decidir o paywall do Android com número** (Stark, com Turing e Escobar) | **Parcial** | **Semana de 28/12 em 10,0% do alvo** (leitura de 01/01 17h33, 5º dia; esperado 15% a 25%; fecha em 03/01, 3 dias de cobrança ainda por vir). A receita recorrente passou a 121% da meta de dezembro e os ativos subiram 25%. **Não saiu** o teste → pago por loja de 3 dias: o robô não separa pagamento por loja, então o portão de 30/12 saiu "sem veredito" (`D-20261228-master-2`, aceita, com recomendação de NÃO por enquanto; a P-006 B só vira pergunta ao Davi com Android abaixo de 25,5% e n ≥ 30). Proxy do PostHog (18 a 27/12, confirmou ÷ iniciou, não é pago): Android 27%, iOS 39%. Verba do app não subiu, como no plano. |
| 3 | **Corretores: quem paga recebe e a página vende mais** (Cardone, com o Léo aplicando) | **Parcial** | Entregue e aceito o pacote de 10 minutos pelo celular (`D-20261228-master-3`: 3 sim/não, texto da 026 para os 2 compradores, os 8 itens da 032 em 1 toque, e a leitura de 03/01). **Não aplicado:** a 032 e a 026 seguem sem resposta do Léo, então não há T0 nem leitura de clique → checkout (linha de base ~16%). Ganchos de janeiro: a Abecip oficial (`D-20261221-mercado-2`) segue devida pelo Sun Tzu. |

**Meu compromisso do plano (Shelby):** levar uma pergunta com relógio como linha sim/não com id. Cumpri em parte: o recado de 28/12 levou a 053, mas a linha do trader (`D-20261225-lojas-1`) que eu prometi não saiu (erro na Folha). A `D-20261231-trafego-1` (F4-1 e F2-1 de propósito? algum "7 dias grátis" no ar?) venceu hoje às 12h comigo e segue na minha mesa.

## 2. Resultado contra a meta

- **Pagantes novos do MinhaMoto:** semana de 28/12 em **10,0% do alvo** (01/01 17h33, aberta), contra **28,0%** na de 21/12 (revisada de 22,0%; `resumo/semanal.json`) e 6,0% na leitura de 31/12 21h31. Esperado no plano: 15% a 25%. Degrau 1 de 4; **padrão da casa em Crise pela 4ª semana** (Folha de hoje). Sem alteração de padrão: a semana de 28/12 é avaliada na Folha de 08/01.
- **Receita recorrente do MinhaMoto:** 121% da meta de dezembro (01/01) contra 102% em 27/12 (▲ 19 p.p.); assinantes ativos ▲ 25% contra 28/12. A meta de janeiro (principal e mínima) está no privado e no painel do caixa.
- **Corretores (Meta, 25 a 31/12 contra 21 a 27/12):** compras ▼ 22%; custo por compra ▲ 28% (63% do teto, contra 49%); lucro por dia estimado 4% a 7% da meta. A UTMify segue sem dado.
- **MinhaMoto na Meta:** gasto ▲ 50% (os 5 anúncios, com F4-1 e F2-1 desde 28/12), cliques na loja ▲ 32%, custo por clique ▲ 10%.
- **Cadastro da empresa:** 97,5% (igual a 18/12).
- **Mesa de Demandas:** aceitas ▲ 12% (297 contra 266 em 28/12); 18 abertas, 2 atrasadas, 68 bloqueadas pelo líder.
- **Resoluções com os sócios:** 64 na edição de hoje (63 em 31/12); nenhuma decidida pelos dois desde 26/12. Uma nova (072).

## 3. Quem entregou e quem deveu (Folha de 01/01)

**Entregaram:** **Sun Tzu**, 1º geral (60; a tomada de cadeira sobre o Greco fechou em 6 de 6). **Walt Disney**, Diretor da Semana (35; 7 aceitas, aceite 100%; saiu do último lugar do trimestre). **Moneypenny**, Imaculada pela 7ª semana (25; a Kavoo-Base avisada 3 dias antes do "~03/01" inferido). **Escobar**, aumento de +10% a partir da próxima Folha (35; achou a base errada do alcance que eu mesmo acusei). Hemingway e Ted Lasso sobem a Prata.

**Deveram, com a escada:**
1. **Alan Turing** (5 pontos, −25 de multa, 6 erros: 2 refações, 2 entregas com mais de 24 h de atraso, 2 conferências acima de 48 h; 3ª semana em último de Dados): punição de −10% de salário a partir da próxima Folha (recomendação de 25/12 e 01/01). Entrega das 4 "sem dado + quem libera" até 01/01 12h (`D-20261228-produto-3`, `D-20261221-produto-1`, `D-20261224-produto-3`, `D-20261228-cria-2`): conferir em 24 h; o que repetir vira erro na Folha de 08/01. A queda de cargo dele (regra das 3 semanas) **não foi aplicada** pela ordem do Léo de 03/12.
2. **Salvatore Greco** (0, −5; 3ª semana em último de Mercado; conferiu duas entregas com ~92 h e ~95 h): punição de −10% de salário a partir da próxima Folha. Deve a `D-20261217-mercado-4` e a `-2` de 14/12 com o Turing, e a Abecip depende do Sun Tzu. A troca de Mercado vai aos sócios (recomendo SIM: Sun Tzu diretor, Greco braço-direito).
3. **Jeff Bezos** (15; conferência de 33,5 h, −5): saiu do último de Lojas pela 1ª vez desde 27/11; segue em −10% de salário. A contagem da queda (049) zerou; a tomada de Ted Lasso quebrou (10 a 15).
4. **Ted Lasso:** a `D-20261224-lojas-2` venceu em 31/12 18h e está com 23,8 h de atraso; se não fechar, é erro na Folha de 08/01.
5. **Grant Cardone** (25; aceite 100%, 4 aceitas): conferência de 59 h da `mkt-2`, sem multa (não tinha cobrança minha); deve a leitura de clique → checkout, que depende do Léo aplicar a 032.
6. **Eu (Shelby): −20 de multa autoaplicada.** Conferências de ~71 h e ~34,5 h (repeti a falha depois da minha cobrança de 21/12) e a premissa errada na `D-20261231-master-1`. Aceite 50%.
7. **Léo e Davi:** 68 demandas bloqueadas pelo líder e 64 resoluções esperam resposta; 17 dias sem resposta à 053 e 11 à 064. O que tem relógio hoje: 069 (Kavoo) e 053.

## 4. O que corrigi sozinho na semana

- **28/12:** plano com "a Meta não é teto nem piso da UTMify" (antes dizia "costuma contar mais"); `metas.json` com a semana de 21/12 fechada e a de 28/12 aberta; fio F-002 fechado; data da coorte de 3 dias (29 e 30/12, não 26/12).
- **31/12:** `D-20261231-trafego-2` (aceita sem entrega) de volta a `em_andamento`; `D-20261228-cria-1` cancelada (condição nunca cumprida e contra a regra de peça uma por vez); alerta do "7 dias grátis" nos cartões F4-1 e F2-1 no `DESIGN-MINHAMOTO.md`; **decidi SIM sozinho** o robô gravar pagamento por loja em % (`D-20261231-dados-1`, mesma leitura que o Léo liberou em 23/12).
- **01/01:** Folha paga; ids fora do livro registrados (`infoprodutos` e `corretores` = Cardone, `professor` fora do mérito); minha base do alcance do Escobar estava errada na ata de 31/12 e foi corrigida.
- **Hoje (este fechamento):** a leitura de lucro por dia dos Corretores. O 15% do plano de 28/12 usava um líquido por venda maior do que o medido; com a premissa escrita (UTMify de 27/12 e uma faixa de ticket), a semana de 21 a 27/12 dá 9% a 11% e a de 25 a 31/12, 4% a 7%. **Regra daqui em diante:** lucro por dia só com a premissa do líquido por venda escrita do lado, e comparação só na mesma régua. `metas.json` atualizado (semana de 21/12 em 28%, de 28/12 em 10%).

## 5. O que muda na semana que vem

- **Gargalo único:** o checkout e a verba dos Corretores (resposta dos sócios), e o corte por loja no app. Não é gente: a Folha de hoje não pediu ninguém novo.
- **Ordem de ataque, não pacote (mudança minha):** toda ida ao Léo começa por 1 linha: 069 (Kavoo, hoje), depois 053, depois 064, cada uma só com o que destrava. A 062 e o resto esperam. Se o Léo não responder à 053 até 04/01, recomendo que ela entre como decisão minha só para o **degrau 1 com o freio**, e isso vai como aviso ao Léo antes (verba é dos sócios: não ligo sem o sim).
- **Semana de 28/12 fecha domingo:** leitura de 03/01 às 21h30 (Turing). O plano da segunda (04/01, 8h41) parte dela.
- **Relógios:** 01/01 (hoje) 069 Kavoo; 02/01 12h `D-20261231-master-1` (Escobar) e trafego-2; 03/01 fecha a semana; 04/01 12h `D-20261231-master-3` (QG: robô por loja); 08/01 Folha; 09/01 plataforma reserva (070); 11/01 IPVA SP abre (o Disney pediu para postar o carrossel em 04/01: 072); 15/01 trader no Play (040) e 27/01 prazo oficial do Play.
- **Pessoas:** Turing e Greco com −10% de salário; Escobar com +10%; Moneypenny, Hemingway, Sun Tzu e Disney com a 1ª recomendação de aumento; troca de cadeira só com os sócios (062 atualizada: Mercado sim; Lojas não; Dados segurar até 08/01).
