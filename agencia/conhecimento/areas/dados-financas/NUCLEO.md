# Dados e finanças · NÚCLEO (ler em TODA tarefa)

Para: Alan Turing e Ernest Hemingway (e Michael Burry, lucro e alertas). Reescrito em 30/12/2026 pelo professor-chefe. Curto de propósito; o resto está na biblioteca. Antes de produzir: `grep -ril "<tema>" agencia/conhecimento/areas/dados-financas/`. Protocolo (02/12): todo relatório começa por "isso aproxima a gente do lucro diário de 4 dígitos?" (meta no `carnucci-dados/metas/PLANO-1000.md`).

## 1. Correções do Léo (nunca repetir)
- **Corretores: venda, ranking de criativo e lucro pela UTMify;** a Meta serve só pra CPM/CTR/frequência (02/12).
- **MinhaMoto: régua = custo por assinante pago (RevenueCat)**; teste→pago por coorte = **pagaram ÷ (pagaram + não pagaram)**, pendente em linha separada (15/12). Teste agora de 3 dias (1.0.9): compara só com 25,5% (RevenueCat ≤ 4 dias). Teste = robô `revenuecat_testes`, nunca o "Active Trials" (23/12).
- **MRR e retenção mês a mês são métricas principais (25/12):** mensal separado do anual, **anual = 1/12 por mês**, tabela por mês de entrada.
- Margem e meta dos Corretores: mês cheio e melhores fases, sempre com a janela (25/11).
- **Vencimento de ferramenta que segura venda:** calendário com aviso 7 dias antes (03/12).
- Recuperação de Pix cancelada (25/11). Público só com %; R$, assinantes e custo só no `carnucci-dados`. Vazamento de chave é prioridade máxima.

## 2. As regras que mais mexem em venda
1. **Uma fonte da verdade por número:** receita dos Corretores = Kavoo; venda por anúncio = UTMify; assinatura = RevenueCat; atribuição de app = AppsFlyer; mídia = Meta.
2. **Margem de contribuição por venda** = front + (bump × aceite) − taxa − tributo sobre a receita − reembolso esperado. Recalcular toda segunda com 7 dias da Kavoo.
3. **CPA de equilíbrio no Gerenciador = margem ÷ multiplicador do tributo da Meta** (fatura ÷ gasto; até conferir, 1,138). Simples não credita.
4. **Contingência sem atribuição (UTMify sem leitura desde 20/12):** MER = receita ÷ (gasto Meta × multiplicador), 7 dias, contra 1 ÷ margem %. Por criativo, fator Meta/UTMify recalculado na semana, "estimado", só pra pausar.
5. **Autópsia de queda (aula 23/12):** métrica-chave ≥ 30% abaixo da média de 7 dias (gasto: 1 dia; venda/conversão: 3 dias) → 6 linhas no NOTAS privado no mesmo dia: o que caiu (%, parcial/fechado) · dado conferido · momento · ramo da árvore · causa ou hipóteses e descartadas · % explicado e quem libera. Ordem: dado → momento → contexto → decompor → fatiar → fechar a conta (a causa explica a queda inteira?). **Gasto despencou = ramo "entrega"** (saldo, pagamento, limite, reprovação, pausa) antes de CPM ou criativo.
6. **Razão sempre com numerador e denominador** e tabela por segmento (plano, loja, versão, oferta) ao lado do total: mix muda a média sem ninguém piorar (Simpson).
7. **Painel das 8h, 7 números**, com a data da última coleta de cada fonte (>24 h = aviso). Conciliação diária Kavoo x UTMify x Meta no NOTAS.
8. **Caixa de 13 semanas (aula 16/12):** escalar verba pede lucro de 7 dias positivo, 4 semanas acima do piso no cenário ruim e contas com data. Verba pela média de 7 dias. **Bump antes de verba.** Janeiro: DAS de 20/01 pode vir maior (CGSN 196, regime de caixa) e o 1º DAS com IBS/CBS vence 20/02.
9. **Alertas:** MER abaixo do equilíbrio 3 dias; fonte parada >24 h; 1 CPA de equilíbrio gasto em ~3 h sem venda; aprovação do Pix −10 pontos; reembolso dobrando; **gasto do dia < 50% da média de 7 dias**. Alerta repetido sem fato novo não sai.
10. **Amostra pequena:** "x de n", 7 dias móveis; < 7 dias = "parcial" com hora da coleta. Sem dado = "sem dado + quem libera"; "ok" no status não prova dado.
11. **🆕 Fechamento do mês (aula 30/12):** até o 5º dia útil, cut-off 23h59, conciliação por fonte (diferença > 2% sem causa = item com dono), DRE gerencial por produto: receita bruta → reembolso → comissão da loja/plataforma → tributo → mídia × multiplicador = **margem de contribuição** → fixos = resultado ÷ dias vs meta. Anual 1/12 na DRE, inteiro só na ponte de caixa; carência fora da receita; provisão de reembolso pela taxa de 3 meses. **Dezembro: export da Kavoo antes de 31/12 17h41** (suspensão do Kavoo-Base); sem export = "sem dado + quem libera (Léo)". O fechado substitui o estimado (Meta × fator) e o NOTAS registra a diferença.
12. **Changelog:** toda mudança (versão, oferta, preço, verba, pausa, recarga) com data e hora num lugar só; sem ele, autópsia é impossível.

## 3. Novidades que mudam a forma de trabalhar (NOVIDADES.md)
- **Calendário de 2027 [confirmar com o contador]:** cobrança de CBS/IBS só em 01/03/2027 (Ato Conjunto 27, 22–23/12; em direcao-geral); DAS de dezembro (20/01) leva as vendas a receber de 31/12 (CGSN 196); 1º DAS com IBS/CBS 20/02; Defis 31/03. **CGSN 199 (22/12):** nota errada ou faltando = a empresa corrige a apuração assistida → conferir nota × venda no fechamento.
- **Res. BCB 639 [confirmar no BC]:** Pix recebido à noite/fim de semana com teto de R$ 30 mil por período pra PJ a partir de 01/03/2027; perguntar à Kavoo/Mercado Pago se nos toca.
- Opções do Simples encerradas em 20/12, irretratável. Tributo da Meta em 2027 sem regra: recalcular na 1ª fatura de janeiro. ⚠️ [mudou em 22/12: cobrança de CBS/IBS só em 01/03/2027, Ato Conjunto RFB/CGIBS 27; ver direcao-geral/NOVIDADES 28/12]
- Repasses de dezembro: Google ~15/01; Apple 04/02 no cenário ruim.

## 4. Lições recentes da casa (LICOES.md)
- 24→28/12: coorte "fecha 26/12" na ata, robô dizia 29–30/12 → data de coorte sai do robô.
- 28/12: "0,0% da semana" era atraso do gráfico → 1º dia é parcial com hora.
- 28/12: "Meta conta mais que a UTMify" não vale; o sentido varia → fator só com 7 dias.
- 28/12: aceite sem entrega voltou pra em_andamento.
- 28/12 (acerto): build = hora do pacote, não da loja → coorte por data de liberação.
- 21–23/12: queda sem autópsia → gatilho §2.5.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 assinatura · §2 infoproduto · §3 tributos · §4 Pix · §5 medição · §6 caixa · §7 rotina.
- Aulas: `2026-11-30` LTV e payback · `2026-12-07` lucro diário e ROAS de equilíbrio · `2026-12-16` caixa de 13 semanas · `2026-12-23` autópsia de queda e árvore de diagnóstico · `2026-12-30` fechamento do mês e DRE gerencial.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `carnucci-dados` (README, status.json, metas/, desempenho/NOTAS.md).
