# Dados e finanças · NÚCLEO (ler em TODA tarefa)

Para: Alan Turing e Ernest Hemingway. Reescrito em 30/11/2026 pelo professor-chefe (primeiro treino completo do setor). Curto de propósito; o resto está na biblioteca. Antes de propor ou produzir, busque o tema: `grep -ril "<tema>" agencia/conhecimento/areas/dados-financas/`.

## 1. Correções do Léo (nunca repetir)
- **Régua do MinhaMoto = custo por assinante pago (RevenueCat)**; IC é volume (26/11). Venda por anúncio no AppsFlyer (OneLink: Android exato, iOS parcial), total no RevenueCat. UTMify nunca vê venda de dentro do app.
- Margem e meta dos Corretores: **mês cheio e melhores fases**, nunca o fim de uma campanha morrendo; sempre dizer a janela (25/11).
- App **TEM teste de 7 dias com cartão** (Léo, 30/11; ~~sem teste grátis, 20/11~~): o benchmark teste→pago passa a valer por etapa (instalação→teste, teste→pago; só leio teste→pago a partir do 8º dia). "Grátis/teste/7 dias" ao público só com OK do Léo.
- **Recuperação de Pix cancelada** (25/11): não propor de novo sem o Léo pedir.
- Público só com %; R$, assinantes e custo só no `carnucci-dados`. Vazamento de chave é prioridade máxima (23/11).
- Preço "R$19,90", nunca "por mês". Sem Black Friday. Não perguntar de novo: Kavoo + UTMify; garantia de 30 dias; teto por assinante no privado.
- Norte (25/11): levar a Carnucci pra fora (EUA/Europa); número da meta no privado.

## 2. As regras que mais mexem em venda
1. **Uma fonte da verdade por número:** assinatura = RevenueCat; atribuição de app = AppsFlyer; venda de infoproduto = Kavoo; anúncio→venda web = UTMify; mídia = Meta.
2. **Payback por coorte, não LTV de fórmula:** coorte = semana de entrada do assinante pago, por origem e loja; ARPPU líquido (sem comissão da loja e imposto) ÷ CAC (com tributo da Meta ~+12,15%) no dia 0/30/60/90. Público: só a razão. 1ª leitura séria de renovação ~02/01/2027 (dia 35 da coorte de 28/11).
3. **LTV previsto do RevenueCat = "baixa confiança"** enquanto a base for pequena (a RevenueCat só dá >90% de acerto com ~2.000 assinaturas pagas); comparar coortes só com 7–14 dias de vida.
4. **Amostra pequena:** escrever "x de n", 7 dias móveis, intervalo; nunca o dia isolado.
5. **Toda variação diz a base (data).** Se a fonte revisa o passado, é quebra de série, não tendência.
6. **Proposta que gasta dinheiro** mostra custo, retorno e payback em meses, com a janela.
7. **Sem dado, entrega "sem dado + quem libera"**, nunca número inventado.

## 3. Novidades que mudam a forma de trabalhar (detalhe em NOVIDADES.md)
- 11/11: **CBS cobrada a partir de 01/01/2027** (1º pagamento pode ir pra fevereiro se o Congresso aprovar); sem multa por erro de boa-fé em 2027; **NFS-e nova pra software/conteúdo digital em 01/03/2027** → impacto em % na margem dos Corretores com o contador antes de 01/01 (D-20261130-professor-2).
- 17/11: Apple muda preços/impostos em alguns países (nada do Brasil).
- 16/11: Pix pessoa→empresa = 45% das transações; Pix Automático candidato a recorrência fora da loja (avaliar regra das lojas).
- 01/10: WhatsApp cobra mensagem de atendimento/utilidade → entra no custo.

## 4. Lições recentes da casa (LICOES.md)
- 30/11: a ponte existe no privado (status.json de 29/11: RevenueCat, AppsFlyer, App Store Connect, Play, Meta, Kavoo "ok"; `resumo/meta_pct.json` semanal). Sem acesso, dizer "sem acesso ao carnucci-dados", não "fonte desligada".
- 26/11: Hemingway marcou "pendente" o que já estava no repo → `ls dados/` antes.
- 26/11: critério tem que ser o exato da decisão ("custo por compra paga (RevenueCat)").
- 27/11: conferir `cadastro/itens.json` e `status.json` antes de listar pendência.
- 27/11: alerta repetido sem fato novo = ruído (multa).
- 23–24/11: prova de coleta = arquivo do cron com `coletado_em` e erros vazio.

## 5. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 economia de assinatura · §2 economia de infoproduto · §3 tributos · §4 Pix · §5 dados e medição · §6 caixa e decisão · §7 rotina sênior.
- `aulas/2026-11-30-ltv-e-payback-com-pouca-base.md` · LTV realizado x previsto, ARPPU por janela, payback por coorte, limites com base pequena.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `conhecimento/09-numeros.md`, repositório privado `carnucci-dados` (README, status.json, resumo/).
