# Placar diário do MinhaMoto, dia 0 (07/12/2026) · D-20261207-trafego-1

Alan Turing (dados) · só % e variação, sem R$, sem número absoluto de assinantes · **Entrega parcial: estrutura pronta + o que o repositório público prova; custo por clique/teste/pagante, iOS x Android, criativo e dataset = "sem dado + quem libera".** Os dias 08 a 13/12 ainda não existem (hoje é 07/12): cada um vira um arquivo `placar-minhamoto-AAAA-MM-DD.md` no dia, copiando este molde.

## 1. O que o público prova hoje (fonte: `dados/insights-2026-12-07.json`, coleta 07/12, `erros` vazio)
| Linha | Valor | Leitura |
|---|---|---|
| Alcance 28d da conta, variação | +101% (30/11 → 07/12, relatório do Hemingway de 07/12) | efeito do anúncio religado em 03/12 (correlação) |
| Parcela do anúncio (AD) no alcance 28d | 99,7% (era 98,9% em 26/11) | quase todo alcance é pago |
| AD 28d, variação contra 26/11 | +405% | janela móvel: ainda sobe até 28 dias de entrega |
| Orgânico (feed + Story) | 0,3% do alcance | não explica pagante |
| Seguidores IG | +3,4% em 30/11 → 07/12 | correlação com o anúncio, não prova |
| Dia sem arquivo na série | 02/12 (cron não disparou) | variação de 03/12 em diante vale por 2 dias |

Limite: esse alcance é da conta inteira, **sem quebra por plataforma (iOS/Android), conjunto ou criativo**. Não dá pra tirar custo de nada daqui.

## 2. Molde diário (08 a 13/12). Cada célula traz valor em % do teto, ou "sem dado + quem libera"
| Linha | iOS | Android | Fonte necessária | Hoje |
|---|---|---|---|---|
| Custo por clique na loja, % do teto | sem dado | sem dado | Gerenciador de Anúncios (export diário) | Léo/Davi liberam |
| Custo por teste iniciado, % do teto por pagante | sem dado | sem dado | Gerenciador + RevenueCat/AppsFlyer | idem + teto em % (Turing, depende do print do RevenueCat) |
| Custo por pagante, % do teto | sem dado | sem dado | RevenueCat cruzado com AppsFlyer | idem |
| Impressões por conjunto vs 10.000 (piso de pausa) | sem dado | sem dado | Gerenciador | idem |

Por criativo (código `k<n>_g<nn>_b<nn>_c<nn>` em `utm_content`, regra da D-20261203-dados-1): uma linha por K, mesmas 3 colunas de custo, mais "% do piso de 10.000 impressões". Hoje: **sem dado** (os K/G de cada criativo não estão no repositório; bloqueio da D-20261203-cria-1).

Linha fixa diária: **"dataset novo recebe StartTrial: sem dado"**. O mapeamento conhecido era do pixel antigo (D-20261203-dados-1, pré-condição b); quem confere é o Léo na tela do Gerenciador/Eventos.

## 3. Como o Escobar lê (regra já escrita)
Corte do dia 1 só por custo por teste (<= 25,5% do teto por pagante, mediana RevenueCat 2026, citada na D-20261203-dados-1), só com 10.000 impressões por conjunto e só quando o teto em % existir. Manter ou escalar só por teste→pago de coorte (1ª leitura 09/12).

## 4. O que destrava (um pedido só, com dono)
Por 5 noites o agendador não abre o carnucci-dados e o Gerenciador não é público. A ponte mais curta: **o Léo (ou o Claude com ele, no Gerenciador, filtro "Hoje" fechado) cola 1 vez por dia o export por conjunto/criativo e iOS/Android**, ou o Davi libera a leitura do agendador ao carnucci-dados. Com isso o placar sai em % no mesmo dia. Sem isso, este arquivo continua com "sem dado" e eu não estimo.
