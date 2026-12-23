# Aula de 23/12/2026 · Autópsia de queda: árvore de diagnóstico quando venda, lucro ou gasto caem

Professor-chefe, para Alan Turing (Dados), Ernest Hemingway (relatório semanal), Michael Burry (lucro e alertas) e `dados:alerta-de-anomalias` / `dados:analista-de-funil`.

**Por que agora (Protocolo):** nas últimas 48 h a casa viu três quedas e não explicou nenhuma no dia: (1) gasto dos Corretores −83% e MinhaMoto −97% em 21/12, sem causa escrita; (2) semana do MinhaMoto em 2,0% do alvo no 2º dia; (3) confirmação na loja do anual (~17%) contra o mensal de 7 dias (~31%), que já foi lida como "~9%" com 2 dias. Queda sem autópsia vira decisão no escuro (cortar o que estava certo, escalar o que estava sem saldo). O `FUNDAMENTOS §7` manda "autópsia quando a meta não bate"; esta aula dá o método.

---

## 1. O que é
Autópsia é responder, **em ordem e com prova**, quatro perguntas: (1) **o número caiu de verdade ou é o dado?** (2) **quando exatamente** mudou? (3) **em qual pedaço** (fator da fórmula ou segmento)? (4) **o que mudou naquele momento** que explica **a queda inteira**? Só depois vem a ação. As fontes de analytics de produto convergem nessa ordem: medição antes de comportamento (Educative: travar "o contrato da métrica" antes de culpar o redesenho, senão "transforma timing em causalidade"); dados, visão ampla, contexto, fatiar, decompor e conferir se a causa explica tudo (Mansurova, TDS 2023).

## 2. Como o top 1% faz: os 7 passos
1. **Reproduzir (fazer você mesmo).** Comprar/abrir o caminho do cliente afetado. Queda grande é fácil de reproduzir (TDS 2023). Aqui: compra de teste do Mapa (10 min) e abrir o paywall da 1.0.9 no aparelho.
2. **Conferir o dado.** (a) Está atualizado? (relatório de ontem com meio dia). (b) Duas fontes contam igual? Queda que só aparece numa fonte é problema de dado (TDS 2023). (c) Janela e atraso: coorte recente ainda não teve tempo de converter; envio em lote atrasa dias → **cortar o último período do gráfico** (TDS 2023). (d) Contrato da métrica: mesmo numerador, mesmo denominador, mesmo filtro, mesma versão (Educative).
3. **Visão de helicóptero.** Janela maior: é sazonalidade, volta à média ou ruptura? Marcar o **momento exato** da mudança; mudança em minutos aponta pra servidor/configuração, não pra versão nova do app (usuário demora dias pra atualizar) (TDS 2023).
4. **Contexto no momento da mudança.** Internos: versão, experimento, preço, oferta, campanha pausada/religada, ferramenta (BI, coletor). Externos: feriado, notícia, rede. Concorrentes. Voz do cliente (suporte, avaliação). Causa provável = evento colado no momento; se for mudança nossa, **reverter primeiro** quando possível (TDS 2023).
5. **Decompor a métrica (árvore).** Absoluta = produto de fatores; razão = numerador e denominador separados; conversão = etapa por etapa do funil (TDS 2023; Uxcel: "receita = usuários ativos × valor por usuário"). Métrica que muda devagar (retenção, preço) raramente explica queda rápida; fator que ficou plano sai da lista, com o motivo escrito (Uxcel).
6. **Fatiar.** Plataforma, versão, produto, criativo/conjunto, novo × existente. Ignorar segmento < ~1% e juntar em "outros"; normalizar pela média dos 7 primeiros dias (TDS 2023). **Impacto normalizado** = (fatia da queda) ÷ (fatia do total antes): segmento com 90% do volume explicar 85–95% da queda é normal; segmento de 10% explicar 90% é a anomalia (TDS 2025). Em razão, separar **efeito dentro do segmento** de **efeito de mix**: a média pode cair com todos os segmentos subindo (paradoxo de Simpson; ex. do artigo: conversão total 74,9% → 34,8% com cada maturidade subindo ~10 pontos, porque entrou muito usuário novo) (TDS 2025).
7. **Fechar a conta.** A causa achada explica a queda **inteira**? Simular o número sem ela; no exemplo do TDS a fraude explicava só ~70% e havia outro fator. Registrar hipóteses descartadas, não só a vencedora (TDS 2023). Separar fato de premissa; confiança alta → agir; baixa → teste pequeno ou coleta dirigida (Uxcel).

## 3. As árvores da Carnucci (copiar na autópsia)

**Corretores, lucro do dia**
```
Lucro de contribuição = vendas × margem por venda − gasto × multiplicador do tributo
  vendas = gasto ÷ CPA
    gasto = entrega (saldo/pagamento/limite/status) × orçamento   ← queda de 80–100% num dia mora AQUI
    CPA = CPM ÷ (CTR × clique→checkout × checkout→pago)
  margem por venda = front + bump × aceite − taxa − tributo − reembolso
```
**MinhaMoto, pagantes novos da semana**
```
Pagantes = instalações × abre paywall × inicia (teste ou direto) × confirma na loja × teste→pago
  instalações = gasto ÷ custo por instalação (+ orgânico)
  confirma na loja = por plano (anual × mensal) e por loja   ← o ~17% × ~31% mora aqui
  teste→pago = pagaram ÷ (pagaram + não pagaram), por coorte, versão e oferta (3 × 7 dias)
```
Regra de leitura: anda de cima pra baixo e **para no primeiro ramo que caiu o bastante pra explicar o total**. Gasto caiu 83% → a autópsia termina no ramo "entrega" até provar saldo/limite/pausa; CPM e criativo nem entram.

## 4. Números de referência
| Número | O que ensina | Fonte |
|---|---|---|
| 85–95% | Fatia normal da queda num segmento que tem 90% do volume | Mansurova, TDS 2025 |
| ~70% | Causa achada que só explicava 70% da queda: havia outra | Mansurova, TDS 2023 |
| 3–4 dias | Atraso típico de envio em lote; cortar o fim do gráfico | TDS 2023 |
| < 1% | Segmento pequeno demais pra fatiar sozinho | TDS 2023 |
| 5,0% → 4,6% (−8%) | Exemplo de queda de checkout que pode ser só mudança de evento/denominador | Educative |
| 25,5% / 37,4% | Teste→pago mediano RevenueCat 2026 (≤ 4 dias / 5–9 dias): comparar coorte de 3 dias só com 25,5% | RevenueCat (decisoes 17/12) |

## 5. Erros comuns
1. **Pular o passo 2:** "caiu" quando a fonte parou (UTMify sem leitura desde 20/12; Kavoo "ok" com zero linha).
2. **Ler parcial como fechado:** "~9%" com 2 dias virou ~17% com 3 (21/12). Número de menos de 7 dias = "parcial, n = x".
3. **Comparar coortes de contrato diferente:** teste de 3 dias × 7 dias; build × oferta configurada (Bezos, 22/12).
4. **Culpar o fator mais visível** (criativo, página) quando o ramo de cima (entrega, saldo) explica tudo.
5. **Média que esconde mix:** anual abrindo marcado muda o mix de planos; a "confirmação total" cai mesmo se cada plano ficar igual.
6. **Fechar com uma causa que explica metade.**
7. **Autópsia sem registro de descartados** → a próxima sessão refaz o mesmo caminho.

## 6. Como aplicamos aqui (regras práticas)
1. **Gatilho de autópsia:** métrica-chave (gasto, vendas UTMify, lucro em % da meta, pagantes novos, confirmação na loja) ≥ 30% abaixo da média de 7 dias por 1 dia (gasto) ou 3 dias (venda/conversão) → autópsia no mesmo dia, mesmo sem pedido.
2. **Formato fixo, 6 linhas, no `carnucci-dados/desempenho/NOTAS.md`:** (1) o que caiu e quanto, em %, com janela e "parcial/fechado"; (2) dado conferido (fontes, última linha, atraso); (3) momento da mudança (dia/hora); (4) ramo da árvore que explica; (5) causa provada ou "hipóteses: A, B; descartadas: C (motivo)"; (6) % da queda explicado e próximo passo (quem libera). No público, só a versão em % e sem R$.
3. **Gasto despencou = ramo "entrega" primeiro** (aula de Tráfego de 23/12): saldo pré-pago, pagamento, limite de gasto, reprovação, pausa. A pergunta sim/não vai ao Léo no mesmo dia.
4. **Sem a fonte da verdade, autópsia sai como "SEM DADO: tentei X, Y, Z"** e usa a contingência do NUCLEO (MER de 7 dias), marcada "estimado".
5. **Toda razão vem com numerador e denominador** e, se houver mistura (plano, loja, versão), com a tabela por segmento ao lado do total.
6. **Changelog da casa:** cada mudança (versão, oferta, preço, verba, pausa, recarga) com data e hora num lugar só (NOTAS privado ou `decisoes.md`), porque o passo 4 depende dele. Mudança sem registro = autópsia impossível.

## Fontes
- Mariya Mansurova, "Anomaly Root Cause Analysis 101" (TDS, 28/06/2023): https://towardsdatascience.com/anomaly-root-cause-analysis-101-98f63dd12016
- Mariya Mansurova, "Making Sense of KPI Changes" (TDS, 05/05/2025; parte final lida por resumo): https://towardsdatascience.com/making-sense-of-kpi-changes/
- Educative, "Diagnosing a Metric Drop" (texto lido em parte): https://www.educative.io/courses/grokking-the-data-science-interview/diagnosing-a-metric-drop
- Uxcel, "Root-Cause Analysis and Diagnostics" (06/02/2026): https://uxcel.com/lessons/root-cause-analysis-and-diagnostics-450
- Não abriu (permissão): Exponent/aced.io, root cause questions: https://www.tryexponent.com/courses/analytical/how-to-answer-root-cause-questions
