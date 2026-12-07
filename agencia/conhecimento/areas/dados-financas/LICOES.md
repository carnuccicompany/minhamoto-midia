# Dados e finanças: lições da casa (histórico completo)

Cada acerto ou erro da casa vira lição: data · o que aconteceu · a regra · a prova. Correção do Léo vale mais que qualquer fonte e nunca se repete. Nada se apaga. Mais novo em cima.
Semente de 25/11/2026 (professor-chefe), tirada de decisoes.md e das demandas de 20 a 24/11; o treino completo deste setor (leitura das entregas aceitas e devolvidas) vem no rodízio.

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
