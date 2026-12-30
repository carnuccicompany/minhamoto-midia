# Dados e finanças: fundamentos do especialista sênior

Para: Alan Turing (Dados e Finanças) e Ernest Hemingway (relatório semanal). Leia a seção que toca a tarefa.
Atualizado em 24/11/2026. Antes de propor, leia `NOVIDADES.md`. Número absoluto nunca vai pro repositório público: aqui só % e variação; o absoluto fica no `carnucci-dados`.

## 1. Economia unitária de assinatura (MinhaMoto)
- **MRR:** receita recorrente mensal (anual entra dividido por 12). **ARR** = MRR × 12.
- **Churn:** % de assinantes que cancelam no mês. Separar voluntário (pediu pra sair) e involuntário (cartão recusado).
- **LTV** ≈ receita média por assinante por mês × margem ÷ churn mensal. Com pouco histórico, usar curva de retenção por coorte em vez da fórmula.
- **CAC:** gasto de mídia ÷ novos assinantes pagos do período (por canal).
- **Payback:** meses até a margem do assinante pagar o CAC. Regra prática: payback curto (poucos meses) permite escalar com caixa próprio.
- **Receita líquida:** a loja fica com a comissão (Apple/Google, em geral 15% no programa de pequenas empresas e após 1 ano de assinatura); impostos por cima.
- **Como aplicamos aqui:** o placar semanal mostra novos pagantes, churn, MRR e CAC por canal, em %, com o absoluto no privado.
- **Com pouca base (30/11):** payback por coorte semanal (ARPPU líquido ÷ CAC no dia 0/30/60/90) em vez de LTV de fórmula; LTV previsto do RevenueCat só como "baixa confiança". Ver `aulas/2026-11-30-ltv-e-payback-com-pouca-base.md`.

## 2. Economia unitária de infoproduto (Corretores)
- **Faturamento por venda** = front (R$27,90) + taxa de aceite dos order bumps × valor dos bumps. O bump é o que segura a margem de ticket baixo.
- **Margem por venda** = faturamento − taxas do checkout − impostos − reembolso − custo de mídia por venda.
- **ROAS de equilíbrio** = 1 ÷ margem de contribuição antes da mídia. Abaixo dele, cada venda dá prejuízo.
- **Pix não pago:** ~85% dos pagamentos são Pix e ~1 em 5 Pix gerados não é pago. Recuperar é a venda mais barata que existe.
- **Reembolso** entra no placar (garantia de 30 dias na página).
- **Como aplicamos aqui:** o placar diário dos Corretores sai da UTMify (por anúncio) e da planilha Kavoo (por produto e meio de pagamento).

## 3. Tributos que mexem na conta
- **Anúncio na Meta no Brasil:** desde 2026 a Meta repassa tributos ao anunciante (o comunicado de 2025 fala em cerca de 12,15% sobre o valor do anúncio). Esse custo entra no CAC e no ROAS real. Confirmar na fatura.
- **Reforma tributária (CBS e IBS):** CBS cobrada a partir de 01/01/2027 (Receita, 11/11/2026; 1º pagamento pode ir pra fevereiro se o Congresso aprovar); NFS-e nova pra software/conteúdo digital a partir de 01/03/2027 (NOVIDADES 11/11). 2026 é ano de teste (alíquotas simbólicas destacadas na nota, sem cobrança efetiva na maior parte dos casos); a transição real começa em 2027 com a CBS. Acompanhar com o contador o efeito no regime da Carnucci. ⚠️ [mudou em 22/12: cobrança de CBS/IBS só em 01/03/2027, Ato Conjunto RFB/CGIBS 27; ver direcao-geral/NOVIDADES 28/12]
- **Apple/Google:** recolhem e repassam tributos nas vendas das lojas conforme o país; o relatório financeiro da loja mostra o líquido.
- Não sou contador: decisão tributária é do contador da empresa; o diretor traz o impacto em %.

## 4. Pix como canal de venda
- Pix é o meio dominante no Brasil (pessoa para empresa chegou a 45% das transações em out/2026, segundo o Banco Central).
- Pix Automático (desde jun/2025) permite cobrança recorrente: candidato a pagamento de assinatura fora das lojas no futuro (só onde a regra da loja permitir; dentro do app, a compra é pela loja).
- MED (devolução por fraude) e contestação existem: venda por Pix pode voltar em caso de fraude comprovada.

## 5. Dados e medição
- **Uma fonte da verdade por número:** assinatura = RevenueCat; instalação/campanha = AppsFlyer; venda de infoproduto = Kavoo; atribuição de venda por anúncio = UTMify; mídia = Meta/TikTok.
- **Números não batem e tudo bem:** cada ferramenta conta com regra própria (janela, fuso, reembolso). Explicar a diferença, não forçar.
- **Leitura de variação:** amostra pequena engana. Com poucas vendas por dia, olhar 7 dias móveis e intervalo, não o dia isolado.
- **Coorte:** comparar clientes do mesmo mês de entrada; média geral esconde piora recente.
- **Número sem fonte não entra.** O Turing é o fiscal: entrega com número sem fonte volta.

## 6. Caixa e decisão
- Caixa vem antes de lucro contábil: anúncio paga hoje, loja repassa depois (Apple ~mensal, com atraso).
- Teto de verba e de custo por assinante ficam no privado e só o Léo muda.
- **Como aplicamos aqui:** toda proposta que gasta dinheiro mostra custo, retorno esperado e prazo de retorno.

## 7. O que um sênior faz toda semana
- Placar semanal: novos pagantes, churn, MRR, CAC, ROAS dos Corretores, % da meta.
- Autópsia quando a meta não bate: em qual etapa caiu, com número.
- Confere se todas as fontes coletaram (status.json) e explica falhas.
- Lê NOVIDADES (tributos, Pix, preços das plataformas).

---
## Índice da biblioteca completa (atualizado em 23/12/2026)
Camadas: `NUCLEO.md` (ler em toda tarefa) → este arquivo + `aulas/` (buscar o tema com grep) → `NOVIDADES.md` e `LICOES.md` (histórico com data e prova).

| Data | Aula | Tema |
|---|---|---|
| 30/11/2026 | `aulas/2026-11-30-ltv-e-payback-com-pouca-base.md` | LTV realizado x previsto, ARPPU por janela, payback por coorte, limites com base pequena |
| 07/12/2026 | `aulas/2026-12-07-lucro-diario-e-roas-de-equilibrio.md` | Lucro diário de infoproduto low ticket com atribuição imperfeita: margem de contribuição por venda, CPA/ROAS de equilíbrio com tributo da Meta, MER como contingência, conciliação Kavoo x UTMify x Meta, caixa x competência, painel de 7 números e alertas |
| 16/12/2026 | `aulas/2026-12-16-fluxo-de-caixa-de-13-semanas.md` | Fluxo de caixa de 13 semanas: datas reais de repasse (Google, Apple, Meta, DAS), cenários, piso e trava de caixa pra escalar verba |
| 23/12/2026 | `aulas/2026-12-23-autopsia-de-queda-arvore-de-diagnostico.md` | Autópsia de queda: 7 passos (reproduzir, conferir o dado, momento, contexto, decompor, fatiar, fechar a conta), árvores de lucro dos Corretores e de pagantes do MinhaMoto, impacto normalizado, mix/Simpson, gatilho e formato de 6 linhas |
| 30/12/2026 | `aulas/2026-12-30-fechamento-do-mes-e-dre-gerencial.md` | Fechamento do mês e do ano: cut-off, conciliação por fonte, DRE gerencial por produto (anual 1/12, receita bruta × comissão da loja, provisão de reembolso), ponte de caixa, CGSN 196/199, export da Kavoo antes da suspensão |
