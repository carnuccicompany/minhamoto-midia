# Aula de 09/12/2026 · Decidir com poucas vendas: corte e escala sem se enganar com o acaso (e sem queimar o caixa)

Setor: Tráfego (Pablo Escobar). Escrita pelo professor-chefe na rodada de 09/12/2026.
Por que hoje: o Protocolo Recuperação Financeira manda o Corretores pagar as contas com o caixa curto (decisoes.md, 07/12 23h40). Com verba de ~1 conjunto por criativo em ABO 1-2-1, cada anúncio faz **menos de 1 venda por dia**. Nessa faixa, quase toda decisão de "vencedor" e "perdedor" que a casa tomou de 25/11 a 08/12 foi feita com 0 a 7 vendas por anúncio, e a janela de 14 dias da Meta já enganou uma vez (AP-1 e LC9 pareciam ruins e eram lucrativos no mês; NOTAS.md privado). Esta aula dá a régua para decidir **rápido onde o dado é claro e devagar onde é acaso**.

Graus de certeza usados: [MAT] = conta feita aqui, distribuição de Poisson (reproduzível; o script está no fim) · [OF] = documentação oficial da Meta · [ESP] = especialista reconhecido · [CASA] = dado nosso (privado em R$, aqui só em %).

---

## 1. O que é o problema

Venda de anúncio é um evento raro e aleatório: mesmo que o "custo real" de um criativo seja fixo, o número de vendas num período varia por sorte. Isso é modelado por uma distribuição de Poisson [MAT]. Consequências práticas:

- **Com poucas vendas, o CPA observado mente muito.** O intervalo de 95% do CPA real, como múltiplo do CPA que você está vendo [MAT]:

| Vendas no período | CPA real fica entre… |
|---|---|
| 1 | 0,18× e 39× o observado (não diz nada) |
| 2 | 0,28× e 8,3× |
| 3 | 0,34× e 4,9× |
| 5 | 0,43× e 3,1× |
| 7 | 0,49× e 2,5× |
| 10 | 0,54× e 2,1× |
| 20 | 0,65× e 1,6× |
| 50 | 0,76× e 1,35× |

  Leitura: um anúncio com **2 vendas a CPA bonito pode ser, de verdade, 8× pior**. Com 7 vendas, o real pode ser metade ou 2,5× o que se vê. Só lá pelas 20 vendas o número começa a ser "preciso" (±50%).

- **Zero venda também tem acaso.** Se o CPA real de um criativo é exatamente o alvo, a chance de ele gastar k × o alvo e não vender nada é [MAT]: 1× → 37% · 1,5× → 22% · 2× → 13,5% · 3× → 5%. Se ele é um vencedor de verdade (CPA real = metade do alvo): 1× → 13,5% · 2× → 1,8% · 3× → 0,2%.

- **Regra de três** (estatística clássica de eventos raros: Hanley e Lippman-Hand, JAMA, 1983, "If nothing goes wrong, is everything all right?"): 0 eventos em N tentativas → o limite superior de 95% da taxa é ~3/N. Em anúncio: **gastou 3× o CPA alvo sem venda → 95% de certeza de que o CPA real está acima do alvo** [MAT].

- **Conjuntos idênticos dão resultados diferentes.** Jon Loomer rodou conjuntos idênticos (mesmo anúncio, público, verba) e os custos por resultado saíram bem diferentes entre si; a lição dele é que boa parte da diferença entre anúncios em amostra pequena é acaso, não criativo [ESP] (https://www.jonloomer.com/results-identical-ad-sets/ · https://www.jonloomer.com/qvt/problem-with-small-sample-size-results/ · podcast https://pubcast.jonloomer.com/when-are-ad-results-actually-meaningful/). Não foi possível abrir as páginas nesta rodada para copiar os números exatos: [confirmar].

- **Efeito de detalhamento ("breakdown effect").** A Meta gasta onde o *próximo* real rende mais, não onde a média ficou mais barata; por isso o anúncio/posicionamento com CPA médio mais caro às vezes recebe mais verba, e cortar "o caro" pode piorar o total. A própria Meta documenta o efeito na Central de Ajuda [OF, citado por ESP; a página da Meta não abre aqui] (resumo: https://www.jonloomer.com/breakdown-effect/ · quando um anúncio pega toda a verba: https://www.jonloomer.com/one-ad-gets-all-the-budget/). Vale principalmente em CBO e em conjunto com vários anúncios; em ABO 1-1-1 cada anúncio tem a própria verba e o efeito some entre conjuntos.

## 2. Como o top 1% faz

1. **Escreve o corte e a escala antes de gastar**, em múltiplos do CPA alvo, e decide pelo gasto acumulado, não pelo calendário (aula de 25/11 §4; FUNDAMENTOS §7).
2. **Separa "matar rápido" de "coroar devagar".** Cortar um perdedor custa pouco se errar (o criativo volta depois); escalar um falso vencedor custa caro (verba grande no lugar errado e aprendizado resetado). Por isso o corte é agressivo e a escala exige mais vendas.
3. **Usa indicador antecipado onde a venda é rara**: CTR, clique→checkout, checkout→Pix pago. Com 1× o alvo gasto, o funil já mostra se o problema é criativo (CTR) ou página (clique→checkout) [CASA: o gargalo de base dos Corretores é clique→checkout, 13% em novembro].
4. **Tolera dias ruins**: lê 7 dias fechados + mês; não decide com 1 dia, nem com a janela de 14 dias da Meta isolada [CASA, NOTAS 02/12].
5. **Régua de CPA de especialista** (Cedric Yarish, via RevenueCat, 2025, já na aula de 25/11) [ESP]: teste a 80% da média = bom; até 160% = talvez; 200%+ = sai.
6. **Uma fonte de verdade para o placar** (a mesma do CPA alvo). Para nós: UTMify, porque a Meta contou ~40% mais compras (LICOES 02/12).

## 3. Números de referência

- Saída do aprendizado: ~50 eventos de otimização em 7 dias por conjunto [OF; ver aula de 04/12]. **Com verba diária ≈ metade do CPA, um conjunto faz ~3–4 vendas por semana**: nunca sai do aprendizado e nunca terá 20 vendas num mês. Decisão por anúncio nessa faixa é sempre decisão com pouca venda [MAT].
- Custo de testar um criativo até a regra de corte (com 0 venda): **2× o CPA de equilíbrio** (seção 4). Número de criativos que dá para testar por semana = verba de teste da semana ÷ (2 × CPA de equilíbrio) [MAT].
- Probabilidade de a regra de corte da seção 4 matar um vencedor de verdade (CPA real = metade do equilíbrio): **≤ 1,8%** em qualquer ponto [MAT].

## 4. A régua da casa (regras práticas)

**CPA de equilíbrio (CPA_eq)** = o CPA em que a venda dá lucro zero, já com taxa, imposto e custo da plataforma (aula de dados de 07/12; valor no privado). Toda regra abaixo é em múltiplos dele, nunca em R$ no público.

### 4.1 Corte (proteger o caixa)
- **Regra (vendas + 2):** pausar o anúncio quando **gasto acumulado ≥ (vendas + 2) × CPA_eq**, contando pela UTMify. Exemplos: 0 venda → corta com 2×; 1 venda → 3×; 3 vendas → 5×.
  - Chance de matar um vencedor real (CPA = 0,5× eq): 1,8% com 0 venda, 1,7% com 1, 1,4% com 2, 1,0% com 3 [MAT].
  - Chance de matar um anúncio "no equilíbrio" (lucro zero): 13% a 30%; aceitável, porque ele não dá lucro e volta como refresh depois.
  - Perdedor real (CPA = 2× eq) é cortado quase sempre no primeiro ponto.
- **Antes do corte por venda, o funil:** com 1× CPA_eq gasto, CTR abaixo do piso do privado → é criativo; CTR ok e clique→checkout baixo → é página/oferta, não adianta trocar o criativo.
- **Anúncio sem gasto** (CBO ou conjunto travado) não é "perdedor provado": é "não testado" (aula de 25/11 §4; NUCLEO).
- Pausar, nunca excluir (Léo, 02/12).

### 4.2 Escala (coroar devagar)
- **Candidato:** ≥ 5 vendas em 7 dias fechados e CPA ≤ 75% do CPA_eq, confirmado na UTMify. Chance de ser só sorte (real = equilíbrio): 14% a 24% conforme o gasto [MAT]. Por isso:
- **Escala só com 2ª leitura:** o candidato mantém CPA ≤ 85% do CPA_eq nos 3 dias seguintes antes do 1º degrau (+20–30%, aula de 04/12 §4).
- **"VENCEDOR" com 2 vendas é pista, não veredito.** O ranking automático do privado (CRIATIVOS.md) chama de VENCEDOR qualquer anúncio com 2+ vendas abaixo da média; pelo quadro da seção 1, 2 vendas não separam um bom de um péssimo. Usar o ranking para **escolher o que observar**, e a régua 4.2 para decidir verba.

### 4.3 Comparar dois anúncios
- Diferença de CPA entre dois anúncios com menos de ~10 vendas cada quase sempre é acaso. Exemplo [CASA, em %]: em 01–07/12, AP-1 vendeu 7 a ~147% da média e AP-4 vendeu 6 a ~61%. Teste de razão de taxas (binomial condicional) dá p ≈ 0,10: **AP-4 provavelmente é melhor, mas não está provado**. O plano de 07/12 23h40 religou os dois (AP-4, DD10, AP-1), o que bate com a régua: não se tira AP-1 só por esse número; ele sai se a regra 4.1 disparar.
- Se for preciso decidir já (caixa), a régua 4.1 decide o corte de cada um isoladamente, sem comparar.

### 4.4 Janelas e fonte
- Leitura: **7 dias fechados + mês corrente**, UTMify (Corretores) / coorte de teste→pago (MinhaMoto). Nunca 1 dia, nunca a janela de 14 dias da Meta sozinha.
- Depois de religar ou mexer: **3 dias sem tocar** (Léo, 07/12), salvo a régua 4.1 disparar.
- Placar sempre com o grau de certeza: "provado (≥20 vendas)", "provável (p≤0,10)", "pista (<5 vendas)".

### 4.5 Caixa curto (Protocolo)
- Antes de abrir criativo novo: **teste da semana cabe no caixa?** Verba de teste ÷ (2 × CPA_eq) = nº máximo de criativos novos por semana. O resto espera.
- O dinheiro dos cortes vai para o anúncio com mais vendas confirmadas (não para o de CPA mais bonito com 2 vendas).
- MinhaMoto: a mesma conta vale para teste iniciado (custo por teste em múltiplo do teto de custo por teste do privado); o pago só se lê com coorte de 7 dias fechada.

## 5. Erros comuns
1. Coroar "vencedor" com 1–2 vendas e mover verba (o número real pode ser 8× pior).
2. Cortar criativo com 0 venda e gasto < 1× o alvo (37% de chance de ser só azar mesmo estando no alvo).
3. Comparar CPA médio de anúncios dentro de um CBO e cortar "o caro" (efeito de detalhamento).
4. Decidir pela janela de 14 dias da Meta ou por 1 dia (já aconteceu: AP-1 e LC9, NOTAS 02/12).
5. Misturar fontes: alvo calculado na UTMify e placar lido na Meta (que conta ~40% a mais).
6. Esperar 50 vendas por anúncio com verba de meio CPA por dia: nunca chega; a régua 4.1/4.2 existe para isso.
7. Mudar a estrutura inteira (ABO → CBO → ABO) com 4 dias de dado: a troca em si reseta o aprendizado e custa mais que o acaso [CASA, 03–07/12].

## 6. Como aplicamos aqui (resumo para o NÚCLEO)
- Corte: **gasto ≥ (vendas + 2) × CPA_eq → pausa** (UTMify). Risco de matar vencedor ≤ 2%.
- Escala: **≥ 5 vendas/7 dias a ≤ 75% do CPA_eq + 3 dias confirmando ≤ 85%** → 1º degrau.
- "VENCEDOR" do ranking automático com < 5 vendas = pista.
- Toda proposta de corte/escala traz: vendas, gasto em múltiplo do CPA_eq e o grau de certeza (provado/provável/pista).
- Nº de criativos novos por semana = verba de teste ÷ (2 × CPA_eq).

## Script (reproduzir as contas)
```python
from scipy.stats import chi2, poisson, binom
for n in [1,2,3,5,7,10,20,50]:
    lo = chi2.ppf(.025, 2*n)/2; hi = chi2.ppf(.975, 2*n+2)/2
    print(n, round(n/hi, 2), round(n/lo, 2))       # fator do CPA real
for n in range(6):                                  # regra (vendas+2)
    k = n + 2
    print(n, poisson.cdf(n, k), poisson.cdf(n, 2*k)) # mata "no equilíbrio" / mata vencedor 0,5x
```

## Fontes
- Hanley JA, Lippman-Hand A. "If nothing goes wrong, is everything all right? Interpreting zero numerators." JAMA, 1983 (regra de três).
- Jon Loomer [ESP]: https://www.jonloomer.com/results-identical-ad-sets/ · https://www.jonloomer.com/qvt/problem-with-small-sample-size-results/ · https://www.jonloomer.com/breakdown-effect/ · https://www.jonloomer.com/one-ad-gets-all-the-budget/ · https://pubcast.jonloomer.com/when-are-ad-results-actually-meaningful/
- Regras de corte de mercado (pista, sem fonte oficial): https://segwise.ai/blog/when-to-kill-a-creative · https://www.flighted.co/blog/how-to-know-when-to-pause-a-meta-ad
- Casa: `carnucci-dados/desempenho/NOTAS.md` (02/12, 06/12, 07/12) e `CRIATIVOS.md` (coleta de 08/12), lidos em %, e `trafego/aulas/2026-11-25-…` (régua do Yarish) e `2026-12-04-…` (conta de 50).
- Obs.: nesta rodada o ambiente só tinha a busca (títulos e links), sem leitura das páginas; os trechos de especialista ficam [confirmar] até alguém abrir as páginas. As contas [MAT] não dependem disso.
