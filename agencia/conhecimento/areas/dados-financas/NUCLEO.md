# Dados e finanças · NÚCLEO (ler em TODA tarefa)

Para: Alan Turing e Ernest Hemingway (e Michael Burry, lucro e alertas). Reescrito em 07/12/2026 pelo professor-chefe. Curto de propósito; o resto está na biblioteca. Antes de produzir: `grep -ril "<tema>" agencia/conhecimento/areas/dados-financas/`. Protocolo Recuperação Financeira (02/12): todo relatório começa por "isso aproxima a gente do lucro diário de 4 dígitos?" (meta no `carnucci-dados/metas/PLANO-1000.md`).

## 1. Correções do Léo (nunca repetir)
- **Corretores: venda, ranking de criativo e lucro pela UTMify;** a Meta superestima venda (~1,4x) e serve só pra CPM/CTR/frequência (02/12).
- **MinhaMoto: régua = custo por assinante pago (RevenueCat)**; IC é volume (26/11). Teste de 7 dias com cartão (30/11): teste→pago só a partir do 8º dia, por coorte.
- Margem e meta dos Corretores: mês cheio e melhores fases, sempre com a janela (25/11).
- **Vencimento de ferramenta que segura venda:** calendário com aviso 7 dias antes (03/12, o checkout caiu por isso).
- Recuperação de Pix cancelada (25/11). Público só com %; R$, assinantes e custo só no `carnucci-dados`. Vazamento de chave é prioridade máxima.

## 2. As regras que mais mexem em venda
1. **Uma fonte da verdade por número:** receita total dos Corretores = Kavoo (aprovadas, com bumps); venda por anúncio = UTMify; assinatura = RevenueCat; atribuição de app = AppsFlyer; mídia = Meta.
2. **Margem de contribuição por venda** = front + (bump × aceite) − taxa do checkout − tributo sobre a receita − reembolso esperado; Pix não pago entra na contagem (só venda paga gera margem). Recalcular toda segunda com 7 dias da Kavoo.
3. **CPA de equilíbrio no Gerenciador = margem ÷ multiplicador do tributo da Meta.** Multiplicador = total da fatura ÷ gasto do Gerenciador; até conferir, 1,138 (pior caso), não 1,1215. Simples Nacional não credita: é custo inteiro.
4. **Contingência quando a atribuição cai (agora: UTMify parada desde 29/11):** MER = receita Kavoo ÷ (gasto Meta × multiplicador), média de 7 dias, contra MER de equilíbrio = 1 ÷ margem %. Por criativo: CPA da Meta × fator Meta/UTMify da última semana boa, marcado "estimado", só pra pausar; escalar só com UTMify de volta ou OK escrito do Léo.
5. **Painel das 8h, 7 números:** gasto com tributo · vendas e receita Kavoo · MER do dia e de 7 dias x equilíbrio · lucro de contribuição em % da meta · CPA real/estimado x equilíbrio e alvo · ticket e aceite de bump · aprovação do Pix e reembolso; com a data da última coleta de cada fonte (>24 h = aviso).
6. **Conciliação diária** Kavoo x UTMify x Meta (cobertura e fator) no NOTAS privado; diferença se explica, não se força. UTMify voltando e reenviando o passado = quebra de série.
7. **Competência com provisão de reembolso; caixa toda semana** (Kavoo liberado x Meta cobrado). Verba pela média de 7 dias; degrau novo só se o MER marginal do anterior ficou acima do equilíbrio. **Bump antes de verba:** mostrar +5 pontos de aceite ao lado de +20% de verba.
8. **Alertas:** MER abaixo do equilíbrio 3 dias; fonte parada >24 h; 1 CPA de equilíbrio gasto em ~3 h sem venda na Kavoo; aprovação do Pix −10 pontos; reembolso dobrando. Alerta repetido sem fato novo não sai.
9. **Amostra pequena:** "x de n", 7 dias móveis; payback por coorte (aula 30/11), LTV previsto = "baixa confiança".
10. **Sem dado, "sem dado + quem libera"**, nunca número inventado. "ok" no status não prova dado: conferir a última linha do arquivo.

## 3. Novidades que mudam a forma de trabalhar (NOVIDADES.md)
- **🚨 20/12/2026:** último dia pra cancelar a opção do Simples pela apuração regular de IBS/CBS em 2027 (CGSN 194/2026). Contador confirma + % do DAS 2027 (D-20261130-professor-2, D-20261207-professor-1).
- **15/12:** Senado fixa a alíquota de referência da CBS (TCU: 11,3%); CBS cobrada a partir de 01/01/2027; 1º recolhimento em fevereiro ainda sem lei; split payment só no 2º semestre de 2027.
- 02/12: regulamento CBS/IBS ajustado (nota com pagamento antecipado, brinde/bônus) → pergunta ao contador.
- Tributo da Meta em 2027 ainda sem regra publicada; recalcular o equilíbrio na 1ª fatura de janeiro. Google Ads +2,9% (não usamos).
- NFS-e nova pra produto digital em 01/03/2027.

## 4. Lições recentes da casa (LICOES.md)
- 29/11–07/12: UTMify parada sem régua reserva deixou o lucro 8 dias cego → toda fonte da verdade tem contingência escrita antes.
- 07/12: status "ok" da Kavoo x planilha vazia desde 24/11 (PLANO-1000) → conferir o arquivo.
- 05/12: vigia passou a avisar dia sem arquivo (buraco na série é alerta).
- 04/12: devolução que pede estrutura → estrutura inteira; conferência da equipe em até 24 h.
- 30/11: sem acesso, dizer "sem acesso ao carnucci-dados", não "fonte desligada".

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 assinatura · §2 infoproduto · §3 tributos · §4 Pix · §5 medição · §6 caixa · §7 rotina.
- `aulas/2026-11-30-ltv-e-payback-com-pouca-base.md` · LTV realizado x previsto, ARPPU, payback por coorte.
- `aulas/2026-12-07-lucro-diario-e-roas-de-equilibrio.md` · margem de contribuição, CPA/ROAS de equilíbrio, MER de contingência, conciliação, caixa x competência, painel e alertas.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `carnucci-dados` (README, status.json, metas/, desempenho/NOTAS.md).
