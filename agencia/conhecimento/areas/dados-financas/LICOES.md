# Dados e finanças: lições da casa (histórico completo)

Cada acerto ou erro da casa vira lição: data · o que aconteceu · a regra · a prova. Correção do Léo vale mais que qualquer fonte e nunca se repete. Nada se apaga. Mais novo em cima.
Semente de 25/11/2026 (professor-chefe), tirada de decisoes.md e das demandas de 20 a 24/11; o treino completo deste setor (leitura das entregas aceitas e devolvidas) vem no rodízio.

## Rodada de 30/12/2026 (professor-chefe) · lições de 24 a 30/12
### Correções e decisões do Léo
- **25/12 · MRR e retenção mês a mês viram métricas principais do MinhaMoto; o anual conta 1/12 por mês e o mensal é o recorrente de verdade.** **Regra:** todo relatório do MinhaMoto mostra MRR separado em mensal e anual (1/12) e a tabela de retenção por mês de entrada; o anual inteiro nunca vira receita do mês. **Prova:** `memoria/decisoes.md` 25/12.
- **23/12 · "Active Trials" da RevenueCat inflado com quem está em carência: não usar.** **Regra:** teste = robô `revenuecat_testes` (em teste de verdade + cancelou no prazo); cartão recusado à parte. **Prova:** `memoria/decisoes.md` 23/12 20h40.
### Lições da equipe
- **24 → 28/12 · A ata do Conselho de 24/12 dizia que a coorte de 3 dias fechava em 26/12; o robô mostrava 29 e 30/12.** **Regra:** data em que uma coorte fecha sai do robô (data de cobrança prevista), nunca de conta de cabeça; quem escreve a data cita o arquivo. **Prova:** `memoria/decisoes.md` 28/12 noite (3).
- **28/12 · "0,0% da meta da semana" era atraso do gráfico, não semana zerada (29/12 já mostrava 5,0%).** **Regra:** reforça 21/12: leitura do 1º dia da semana é "parcial, coleta HHhMM"; zero com venda vista em outro lugar = dado atrasado. **Prova:** CEREBRO.md 29/12 (linha meta).
- **28/12 · "A Meta conta mais que a UTMify" não vale: +40% em 02/12, −40% em 19/12, igual em 25/12.** **Regra:** fator Meta÷UTMify só com 7 dias das duas fontes e sempre com o sentido escrito; nunca uma regra fixa. **Prova:** `memoria/decisoes.md` 28/12 noite (2); itens/D-20261228-mkt-1.json.
- **28/12 · Demandas "aceitas" sem entrega voltaram para `em_andamento`.** **Regra:** aceite só fecha com entrega conferida (arquivo e prova). **Prova:** `memoria/decisoes.md` 28/12 noite (4); itens/D-20261228-dados-3.json.
- **28/12 · Acerto: mapa build → versão (Stark) mostrou que o id do build é a hora do pacote, não a da loja.** **Regra:** coorte por versão usa a data de liberação em cada loja; sem ela, "sem dado + quem libera (Davi)". **Prova:** `demandas/entregas/D-20261228-dados-1.md`.
- **28/12 · Acerto: o relatório de segunda pôs hora em toda % e separou a coorte de 3 dias da de 7.** **Prova:** itens/D-20261224-dados-3.json (aceita).
- **30/12 (treino) · Fechamento do mês e DRE gerencial:** anual 1/12, receita bruta × comissão da loja, provisão de reembolso, ponte de caixa, export da Kavoo antes de 31/12 17h41. **Prova:** aulas/2026-12-30-fechamento-do-mes-e-dre-gerencial.md.

## Rodada de 23/12/2026 (professor-chefe) · lições de 16 a 23/12
### Correções e decisões do Léo
- Nenhuma correção nova do Léo registrada de 16 a 23/12. As 4 respostas do caixa (059, D-20261216-professor-2) seguem sem resposta desde 17/12: a previsão de 13 semanas continua vazia. Regra da casa: "sem dado + quem libera", nunca número inventado.

### Lições da equipe
- **21/12 · "~9%" de confirmação do anual no Android (2 dias) virou ~17% com 3 dias.** **Regra:** número de menos de 7 dias sai como "parcial, n = faixa" e não entra em manchete nem em decisão. **Prova:** `decisoes.md` 21/12 (ronda da noite).
- **21/12 · Acerto: a diferença 12% × 13% da semana era a hora da leitura.** **Regra:** toda % de semana em andamento leva data e hora da coleta. **Prova:** `memoria/agentes/dados.md` 21/12 (Shelby: "a hora em toda %").
- **20/12 · Coorte rotulada por data de calendário sem conferir o que cada loja liberou.** **Regra:** coorte por data de entrada × versão × oferta (3 ou 7 dias); build provada não é oferta provada. **Prova:** `memoria/agentes/dados.md` ("erro a evitar"); `entregas/D-20261221-produto-5.md`.
- **21/12 · Entrega devolvida com 6 pontos (semente, fonte, diff).** **Regra:** antes de entregar, cada afirmação conferida contra `arquivo:linha`. **Prova:** D-20261211-ted-1 (devolvida), `memoria/agentes/dados.md`.
- **18 a 22/12 · Número revisado ficou velho em outro arquivo** (a Folha de 18/12 diz 10,0% na semana de 07/12; o revisado é 11,0%). **Regra:** revisou um número, troca em todos os arquivos que o citam no mesmo dia (grep). **Prova:** CEREBRO.md 22/12, ponta 18(g).
- **17 a 22/12 · Acerto: ponte de % (048) segurou o Conselho sem o privado** (11 rodadas sem acesso). **Regra:** plano B de leitura escrito antes da falha. **Prova:** `decisoes.md` 17/12; `agencia/merito/resumo-pct.json`.
- **21 a 23/12 · Queda de gasto de 21/12 sem autópsia em 48 h.** **Regra:** gatilho de autópsia (aula de 23/12): ≥ 30% abaixo da média de 7 dias → 6 linhas no NOTAS no mesmo dia, começando pelo ramo "entrega". **Prova:** CEREBRO.md 22/12; aula de 23/12.

## Rodada de 16/12/2026 (professor-chefe) · lições de 08 a 15/12

### Correções e decisões do Léo
- **15/12 · Teste → pago = pagaram ÷ já resolvidos** (pagaram + não pagaram). Quem ainda está no teste fica fora da conta. O mesmo grupo dava ~26% por essa régua e ~20% contando pendentes, e a 043 decide em 26%. **Regra:** uma fórmula só, escrita ao lado do número, com a parte pendente em linha separada. **Prova:** CEREBRO.md 15/12 (Dados e rastreamento; Tráfego); D-20261215-master-2.
- **15/12 16h40 · "Acesso negado" era pane da plataforma (13 a 14/12);** o acesso ao privado agora tenta três caminhos (add_repo, `gh repo clone`, `gh api` arquivo a arquivo). **Regra:** só escrever "sem acesso" depois dos três, com o erro exato. **Prova:** decisoes.md 15/12.
- **07/12 23h40 · Caixa muito baixo;** quem paga as contas são os Corretores até o MinhaMoto receber das lojas. **Regra:** recomendação de verba passa a trazer a trava de caixa (aula de 16/12 §4). **Prova:** decisoes.md 07/12.

### Lições da equipe
- **08 a 14/12 · O fator Meta × UTMify não é fixo.** Em novembro a Meta contava ~1,4 vez as vendas da UTMify. Na semana do ABO foi o contrário: a Meta contou **~9% a menos**. **Regra:** recalcular o fator toda semana com os mesmos dias; nunca aplicar "÷ 1,4" de memória numa contingência. **Prova:** privado NOTAS.md 29/11, 14/12 e 15/12; conta de 16/12 em `dados/meta_ads/`.
- **14 e 15/12 · "Sem dado" que existia no privado.** Três demandas pararam na Mesa, mas o dado estava em NOTAS.md e CATALOGO.md. Nesta rodada o `carnucci-dados` abriu normalmente. **Regra:** "sem dado" diz qual arquivo tentou abrir; quem tiver acesso fecha a demanda no mesmo dia. **Prova:** CEREBRO.md 15/12 (ponta 17); D-20261214-trafego-1, D-20261214-cria-1, D-20261215-mkt-1.
- **24/11 a 16/12 · Kavoo coleta todo dia e traz zero linha.** O robô roda sem erro com "planilha vazia". **Regra:** receita por pedido vem da UTMify até a Kavoo ter linha; "ok" do robô não é dado (reincidência de 07/12). **Prova:** privado `dados/kavoo/ultimo.json` (16/12).
- **15/12 · Devolvida: relatório com orgânico longo demais.** O pedido era 5 linhas; vieram duas seções. **Regra:** limite de tamanho é item do pronto; o excedente vai pra anexo, sem apagar. **Prova:** `itens/D-20261207-dados-2.json`.
- **15/12 · Acerto: número parado foi investigado, não explicado por palpite.** O alcance de 28 dias repetiu 4 coletas e soltou em 15/12: era a Meta. **Regra:** valor idêntico 3 dias seguidos vira alerta de fonte, não leitura de desempenho. **Prova:** D-20261214-master_auditor-de-entregas-2; memoria/agentes/dados.md 15/12.
- **15/12 · Acerto: "0 Reels medido" sem veredito.** **Regra:** menos de 8 = sem veredito. **Prova:** `itens/D-20261210-dados-2.json` (aceita).
- **16/12 (treino) · Fluxo de caixa de 13 semanas.** Aula do dia. A conferência achou divergência na data da Apple (28/01 × 04/02/2027), a confirmar no App Store Connect.

## Rodada de 07/12/2026 (professor-chefe) · lições de 01 a 07/12

### Correções e decisões do Léo
- **02/12 · Ranking de criativo e lucro sempre pela UTMify; a Meta superestima venda e serve só pra CPM/CTR/frequência.** **Prova:** decisoes.md 02/12 (revisão da estrutura Corretores).
- **02/12 · Protocolo Recuperação Financeira:** lucro diário de 4 dígitos é a prioridade nº 1; todo relatório começa por "isso aproxima a gente da meta de lucro diário?". **Prova:** decisoes.md 02/12; carnucci-dados/metas/PLANO-1000.md.
- **03/12 · Erro vira regra:** checkout caiu porque um plano de ferramenta venceu com o aviso sem ler. **Regra:** calendário de vencimentos das ferramentas que seguram venda, com aviso 7 dias antes. **Prova:** decisoes.md 03/12; D-20261203-dados-2 (bloqueada sem o privado).

### Lições da equipe
- **29/11 a 07/12 · Fonte da verdade parada sem régua reserva = lucro cego.** A UTMify parou em 29/11 (resolução 038) e o lucro dos Corretores ficou 8 dias sem leitura, enquanto a estrutura nova rodava. **Regra:** toda fonte da verdade tem uma régua de contingência escrita antes (para venda por anúncio: MER = Kavoo ÷ gasto Meta com tributo, contra 1 ÷ margem %); fonte parada há mais de 24 h é alerta no mesmo dia. **Prova:** CEREBRO.md 06/12; carnucci-dados/status.json (utmify "manual"); aula 2026-12-07; D-20261207-professor-1.
- **07/12 · "ok" no status não prova que há dado.** O status.json marca a Kavoo "ok", mas o PLANO-1000 diz que a planilha está vazia desde 24/11. **Regra:** conferir o arquivo e a data da última linha antes de usar uma fonte como régua. **Prova:** carnucci-dados/status.json; metas/PLANO-1000.md.
- **05/12 · Acerto: vigia avisa dia sem arquivo.** O dia 02/12 ficou sem insights sem ninguém ver; a D-20261203-dados-3 acrescentou `dias_sem_arquivo_7d` com alerta. **Regra:** buraco na série é alerta, não silêncio. **Prova:** demandas/itens/D-20261203-dados-3.json.
- **04/12 · Devolução que pede estrutura se responde com a estrutura inteira** (linhas por plataforma, fonte e quem libera por célula), não com uma linha "sem dado". Conferência da equipe em até 24 h (o setor teve 3 conferências com mais de 48 h). **Prova:** memoria/agentes/dados.md (04/12, rodada e folha do Shelby).
- **07/12 (treino) · Tributo da Meta pelo multiplicador da fatura.** O comunicado diz 12,15%, mas a cobrança pode sair ~13,8% sobre o gasto do Gerenciador (exemplo sea-ads). **Regra:** multiplicador = total cobrado ÷ gasto do Gerenciador; até conferir, usar o pior caso. **Prova:** NOVIDADES.md 07/12.

## Rodada de 30/11/2026 (primeiro treino completo do setor) · lições de 23 a 30/11

### Correções e decisões do Léo
- **26/11 · Régua do MinhaMoto = custo por assinante pago (RevenueCat); IC é só volume.** Venda por anúncio no AppsFlyer (OneLink: Android exato, iOS parcial), total conferido no RevenueCat; UTMify nunca vê venda de dentro do app. **Prova:** decisoes.md 26/11.
- **25/11 · Margem se calcula sobre mês cheio rodando e melhores fases, nunca sobre o fim de uma campanha morrendo;** sempre mostrar a janela. **Prova:** trafego/LICOES.md 25/11 (correção do Léo).
- **25/11 · Recuperação de Pix dos Corretores cancelada:** não propor de novo sem ele pedir (o FUNDAMENTOS §2 ainda fala em "recuperar Pix é a venda mais barata": vale como fato de mercado, não como proposta). **Prova:** decisoes.md 25/11.

### Lições da equipe
- **26/11 · Hemingway marcou "pendente" o que já existia.** A minuta da dados-3 saiu sem as linhas de 25 e 26/11, mas os arquivos de insights já estavam no repositório. **Regra:** antes de escrever "pendente", `ls dados/` e abrir o arquivo do dia. **Prova:** D-20261124-dados-3 (devolvida 26/11).
- **27/11 · Acerto do Hemingway: declarar a base da comparação.** O Turing tinha conferido contra 22/11; contra 23/11 o número muda. **Regra:** toda variação diz a base (data) usada. **Prova:** memória dados_relatorio-semanal.md 27/11.
- **27/11 · Série que muda pra trás não é tendência.** O arquivo de 27/11 revisou o valor de 26/11 (a Meta reprocessa). **Regra:** quando a fonte revisa o passado, marcar quebra de série; não ler salto como crescimento. Idem 12/11 (Meta passou a medir conversão no aparelho). **Prova:** memória dados_relatorio-semanal.md 27/11; trafego/NOVIDADES.md 12/11.
- **26/11 · Critério escrito tem que ser o exato.** PENDENCIAS dizia "teste iniciado" e "custo por assinante pago" onde a régua era "custo por compra paga (RevenueCat)". **Regra:** critério copiado da decisão, palavra por palavra; app sem teste grátis. **Prova:** D-20261126-dados-2 (devolvida).
- **27/11 · Conferir o cadastro antes de dizer que algo falta.** O Turing dizia UTMify pendente; `cadastro/itens.json` marcava feito desde 25/11. **Regra:** checar cadastro/itens.json e status.json antes de listar pendência. **Prova:** memória dados.md 27/11.
- **27/11 · Multa por alerta repetido.** Extra que repete alerta já em demanda, sem fato novo, é ruído (−C$ 5 ao Hemingway). **Regra:** alerta novo só com fato novo; senão cita a demanda aberta. **Prova:** memória dados_relatorio-semanal.md (Folha 27/11).
- **27/11 · Acerto do Turing: não inventar número.** 9 entregas aceitas, nenhuma devolvida, toda falta de dado entregue como "sem dado + quem libera". **Regra:** manter. **Prova:** Folha 27/11 (memória dados.md).
- **30/11 · A ponte de dados existe no privado.** Em 29/11 o `carnucci-dados/status.json` mostrava RevenueCat, AppsFlyer, App Store Connect, Google Play, Meta Ads e Kavoo "ok" (TikTok sem chave; UTMify manual), e `resumo/meta_pct.json` já sai por semana. **Regra:** a sessão do Dados que tiver o privado lê lá e publica só %; sem o privado, a entrega diz "sem acesso ao carnucci-dados", não "fonte desligada". **Prova:** carnucci-dados status.json (29/11 19h14) e resumo/meta_pct.json.
- **30/11 · LTV de fórmula com pouca base engana.** **Regra:** payback por coorte (ARPPU:CAC no dia 0/30/60/90) e LTV previsto marcado "baixa confiança". **Prova:** aulas/2026-11-30-ltv-e-payback-com-pouca-base.md.

## Correções e decisões do Léo
- **20–22/11 · App sem teste grátis.** Regra: nada de "grátis", "teste", "X dias". Prova: decisoes.md 22/11. **Superada em 30/11 (Léo): o app TEM teste de 7 dias com cartão; o que segue valendo é "grátis/teste/7 dias" ao público só com OK do Léo.**
- **24/11 · Preço "R$19,90" sem "por mês"; App Store sem preço.** Prova: decisoes.md 24/11.
- **19/11 · Sem Black Friday.** Prova: decisoes.md 19/11.
- **23/11 · Perguntas já respondidas não voltam ao Léo.** Prova: decisoes.md 23/11.
- **23/11 · Vazamento de chave é prioridade máxima;** repositório público sem e-mail, telefone, R$ ou número absoluto. Prova: decisoes.md 23/11.

## Lições da equipe
- **20–24/11 ·** Tudo em % no público; absoluto só no carnucci-dados. A ponte de resumo em % é pendência do QG, não do Léo (24/11).
- **20–24/11 ·** Benchmark de teste→pago não vale (app sem teste grátis). **Superada em 30/11: o benchmark teste→pago passa a valer por etapa (app tem teste de 7 dias).**
- **20–24/11 ·** Prova de coleta = arquivo gerado pelo cron com coletado_em e erros vazio; manual não conta (D-20261123-dados-5, devolvida 24/11).
- **20–24/11 ·** Tributo da Meta (~+12,15% desde 01/01/2026) entra no custo de aquisição.

## 18/12 · Regras do Arquivista (D-20261217-master-2)
- **18/12 · Toda % de meta, funil ou coorte sai com data, hora (-03:00), semana/coorte e fonte; sem hora, não se compara.** Leituras antigas ficam registradas com hora (a semana é revisada depois do fechamento: 1% → 5% → 10%). **Prova:** conselho/rodadas/2026-12-17/master.md; entregas/D-20261217-master-2.md.
- **18/12 · Status de estilo/peça ("aprovado", "no ar") só se lê em FAMILIAS.md ou decisoes.md no dia, com arquivo e data; nunca de memória de agente.** **Prova:** F5-1 aprovado 14/12 20h04 em FAMILIAS.md, dado como "reservado" por agentes em 17/12.
