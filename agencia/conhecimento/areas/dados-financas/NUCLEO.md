# Dados e finanças · NÚCLEO (ler em TODA tarefa)

Para: Alan Turing e Ernest Hemingway (e Michael Burry, lucro e alertas). Reescrito em 16/12/2026 pelo professor-chefe. Curto de propósito; o resto está na biblioteca. Antes de produzir: `grep -ril "<tema>" agencia/conhecimento/areas/dados-financas/`. Protocolo Recuperação Financeira (02/12): todo relatório começa por "isso aproxima a gente do lucro diário de 4 dígitos?" (meta no `carnucci-dados/metas/PLANO-1000.md`).

## 1. Correções do Léo (nunca repetir)
- **Corretores: venda, ranking de criativo e lucro pela UTMify;** a Meta serve só pra CPM/CTR/frequência (02/12).
- **MinhaMoto: régua = custo por assinante pago (RevenueCat)**; IC é volume (26/11). Teste de 7 dias com cartão (30/11): teste→pago só a partir do 8º dia, por coorte, e **= pagaram ÷ (pagaram + não pagaram)**; pendente em linha separada (15/12).
- Margem e meta dos Corretores: mês cheio e melhores fases, sempre com a janela (25/11).
- **Vencimento de ferramenta que segura venda:** calendário com aviso 7 dias antes (03/12, o checkout caiu por isso).
- Recuperação de Pix cancelada (25/11). Público só com %; R$, assinantes e custo só no `carnucci-dados`. Vazamento de chave é prioridade máxima.

## 2. As regras que mais mexem em venda
1. **Uma fonte da verdade por número:** receita total dos Corretores = Kavoo (aprovadas, com bumps); venda por anúncio = UTMify; assinatura = RevenueCat; atribuição de app = AppsFlyer; mídia = Meta.
2. **Margem de contribuição por venda** = front + (bump × aceite) − taxa do checkout − tributo sobre a receita − reembolso esperado; Pix não pago entra na contagem (só venda paga gera margem). Recalcular toda segunda com 7 dias da Kavoo.
3. **CPA de equilíbrio no Gerenciador = margem ÷ multiplicador do tributo da Meta.** Multiplicador = total da fatura ÷ gasto do Gerenciador; até conferir, 1,138 (pior caso), não 1,1215. Simples Nacional não credita: é custo inteiro.
4. **Contingência quando a atribuição cai (robô da UTMify parado desde 09/12, leitura manual):** MER = receita (Kavoo; enquanto ela vier vazia, UTMify) ÷ (gasto Meta × multiplicador), média de 7 dias, contra MER de equilíbrio = 1 ÷ margem %. Por criativo: CPA da Meta × fator Meta/UTMify **recalculado na semana** (foi 1,4 em novembro e ~0,91 em 08–14/12; nunca usar de memória), marcado "estimado", só pra pausar; escalar só com UTMify de volta ou OK escrito do Léo.
5. **Painel das 8h, 7 números:** gasto com tributo · vendas e receita Kavoo · MER do dia e de 7 dias x equilíbrio · lucro de contribuição em % da meta · CPA real/estimado x equilíbrio e alvo · ticket e aceite de bump · aprovação do Pix e reembolso; com a data da última coleta de cada fonte (>24 h = aviso).
6. **Conciliação diária** Kavoo x UTMify x Meta (cobertura e fator) no NOTAS privado; diferença se explica, não se força. UTMify voltando e reenviando o passado = quebra de série.
7. **Caixa de 13 semanas (aula 16/12):** dinheiro no dia em que cai. Escalar verba pede 3 travas: lucro de 7 dias positivo, 4 semanas acima do piso no cenário ruim, contas com data separadas. +20% por dia dobra a verba em 4 dias. Verba pela média de 7 dias; degrau novo só se o MER marginal do anterior ficou acima do equilíbrio. **Bump antes de verba:** mostrar +5 pontos de aceite ao lado de +20% de verba.
8. **Alertas:** MER abaixo do equilíbrio 3 dias; fonte parada >24 h; 1 CPA de equilíbrio gasto em ~3 h sem venda na Kavoo; aprovação do Pix −10 pontos; reembolso dobrando. Alerta repetido sem fato novo não sai.
9. **Amostra pequena:** "x de n", 7 dias móveis; payback por coorte (aula 30/11), LTV previsto = "baixa confiança".
10. **Sem dado, "sem dado + quem libera"**, nunca número inventado. "ok" no status não prova dado: conferir a última linha do arquivo.

## 3. Novidades que mudam a forma de trabalhar (NOVIDADES.md)
- **🚨 18/12 (sexta):** último dia útil pra cancelar a opção pelo regime regular de IBS/CBS (prazo 20/12, domingo, sem prorrogação prevista). **Quem não optou até 30/10 não faz nada.** DAS também vence 20/12.
- **09/12: Senado fixou a CBS de 2027 em 10,5%** (~~11,3% do TCU~~). Não é a alíquota da Carnucci (Simples): o % vem do contador.
- Tributo da Meta em 2027 ainda sem regra publicada; recalcular o equilíbrio na 1ª fatura de janeiro. NFS-e de produto digital em 01/03/2027.
- Repasses: Google por volta do dia 15 do mês seguinte; Apple até 45 dias após o mês fiscal (dezembro: 28/01 ou 04/02/2027, conferir).

## 4. Lições recentes da casa (LICOES.md)
- 15/12: "sem dado" diz qual arquivo tentou abrir e por quais 3 caminhos (add_repo, clone, `gh api`).
- 15/12: relatório devolvido por passar do tamanho pedido.
- 15/12: valor idêntico 3 dias = alerta de fonte, não leitura (acerto).
- Desde 24/11: Kavoo coleta "ok" com zero linha → "ok" não é dado.
- 07/12: fonte da verdade parada sem régua reserva = lucro cego.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 assinatura · §2 infoproduto · §3 tributos · §4 Pix · §5 medição · §6 caixa · §7 rotina.
- `aulas/2026-11-30-ltv-e-payback-com-pouca-base.md` · LTV realizado x previsto, ARPPU, payback por coorte.
- `aulas/2026-12-07-lucro-diario-e-roas-de-equilibrio.md` · margem de contribuição, CPA/ROAS de equilíbrio, MER de contingência, conciliação, caixa x competência, painel e alertas.
- `aulas/2026-12-16-fluxo-de-caixa-de-13-semanas.md` · datas de repasse, cenários, piso, trava de caixa pra verba.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `carnucci-dados` (README, status.json, metas/, desempenho/NOTAS.md).
