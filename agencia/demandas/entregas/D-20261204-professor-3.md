# D-20261204-professor-3: checklist do pacote de religamento do MinhaMoto (Pablo Escobar, 04/12/2026)

Só documento. Não toquei em campanha, conta, verba nem pixel. Quem confere e liga é o Léo, na tela do Gerenciador, antes de apertar publicar. Estrutura decidida em 03/12: ABO 1-1-1 com os 5 criativos, iOS e Android juntos, BM/conta/pixel novos (decisoes.md).

**Liga na meta?** Sim. Com a verba dividida em 5 criativos, só dá pra dizer qual vende (teste iniciado e depois assinante pago) se cada um gastar a própria verba. Leitura torta = decisão de pausa errada = verba queimada ou criativo bom cortado.

## As duas linhas novas do checklist

| # | Conferir na tela antes de ligar | Esperado | Se estiver diferente |
|---|---|---|---|
| 1 | **"Compartilhar orçamento entre conjuntos" (compartilhamento de orçamento do conjunto, ABO)** | **DESLIGADO** na criação da campanha | Ligado: até 20% da verba diária de um conjunto pode ir para outro que a Meta ache melhor, e a comparação entre os 5 criativos entorta. Pela doc oficial, **dá para desligar com a campanha rodando, mas não para ligar depois**. Então desligado na criação é o caminho que não fecha porta. |
| 2 | **"Alcançar mais pessoas em outros dispositivos" (expansão para outros aparelhos móveis)** | Conferido e **igual ao que o Léo decidiu**: iOS e Android juntos (03/12). Anotar o que a tela mostra. | Ver abaixo. |

### Linha 1: como achar
- No rascunho da campanha, no nível do **orçamento** (campanha sem orçamento de campanha, orçamento por conjunto), procurar a opção de compartilhar orçamento entre conjuntos. O nome exato na tela pode variar; se o Léo não achar, mandar print e eu confirmo. Menu e nome: **[confirmar no oficial]**; a regra (até 20%, obrigatório declarar ligado/desligado desde a v24 da API) é da doc oficial da Marketing API lida em 04/12 (NOVIDADES.md, "Registro tardio").
- Com 1 conjunto por campanha ou campanha em ABO sem outro conjunto de ligação, o risco é menor, mas a linha vale igual: o pacote tem 5 criativos, e a leitura por criativo é o objetivo.
- Fonte oficial: https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing

### Linha 2: como achar e o que decidir
- O que é: a v27 da Marketing API (04/11) passou a ligar por padrão, em conjuntos de **Vendas novos** que miram aparelho específico, a expansão para outros dispositivos móveis; chega a todas as versões por volta de fev/2027. Fonte: adsuploader citando o oficial, **[confirmar no oficial]** (NOVIDADES.md, 04/11).
- **Limite do que sei:** não sei qual objetivo e qual destino o Léo vai usar no pacote novo (landing para loja, evento de clique/IC). A regra de 04/11 é descrita para conjuntos de **Vendas**; se a campanha for de outro objetivo, a opção pode nem aparecer. Isso é "sem dado" até o Léo ver o rascunho.
- Como a ordem de 03/12 é **iOS e Android juntos**, o vazamento "só iOS que escapa para Android" deixa de ser o problema. O que fica:
  1. Anotar na tela: **segmentação de aparelho (iOS, Android ou os dois)** e se a expansão para outros dispositivos está ligada ou desligada. Print no QG.
  2. Se o rascunho mostrar só um sistema marcado por engano (padrão do rascunho ou cópia da campanha antiga), corrigir **antes** de ligar: seria perder metade da leitura por plataforma.
  3. Leitura separada por plataforma no AppsFlyer e no detalhamento por dispositivo, porque o login do Android ainda é risco conhecido (Davi, 1.0.4 no Play, "não provado").
  4. Se um dia o Léo decidir iOS-only (sugestão do Shelby, que ele não adotou), aí a expansão para outros dispositivos **tem que estar desligada**, senão a entrega vaza para Android.

## Como o Léo me responde (3 respostas curtas, sem R$)
1. Compartilhar orçamento entre conjuntos: **desligado** (sim/não).
2. Aparelhos marcados: **iOS + Android** (sim/não).
3. "Outros dispositivos": **ligado ou desligado** (a palavra que a tela mostra, ou "não aparece").
Com essas 3 respostas eu escrevo na linha do pacote "conferido em tela por Léo, DD/MM", e não antes.

## Onde isso entra no pacote
Junto dos portões que já existem (dataset novo recebendo IC, StartTrial e compra de um remetente só, checkout/loja testado em iPhone e Android: D-20261203-trafego-1 e decisoes.md 03/12). Estas duas linhas não substituem os portões; são mais duas conferências de tela, de custo zero.

## Lembretes que a mesma aula traz para o religamento (não são pedido novo)
- Pixel novo = zero histórico: não comparar custo de IC com o pixel antigo nos 3 primeiros dias.
- ABO com 5 conjuntos: sair do aprendizado no IC não prova nada; custo por teste iniciado só pausa (e só depois de 10.000 impressões, regra do Conselho de 03/12); manter ou escalar exige teste→pago por criativo com coorte de 7 dias.
- Não editar a campanha todo dia: cada edição significativa reinicia o aprendizado; mudanças em lote, com OK do Léo.

## Sem dado / a confirmar
- Nome exato das opções na tela da Meta: [confirmar no oficial] (páginas da Central de Ajuda não abriram para mim).
- Objetivo e destino da campanha nova: sem dado; define se a linha 2 aparece.
- Não existe leitura de campanha no repositório público; este documento não traz número de desempenho.
