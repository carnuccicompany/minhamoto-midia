# Aula de 11/12/2026 · Ativação no dia 0 do teste: a primeira sessão que faz o teste virar pago

Para: Tony Stark (Produto) e Steve Jobs (paywall e jornada). Professor-chefe, treino de 11/12/2026.
Código lido só pra conferir (nada mexido): `minhamotooficial`, branch `origin/fix/codigo-amigo`, ponta `c5ac2e79` (10/12/2026; a versão mais nova no código é a 1.0.7, `d736d65b`, mesmo código da 1.0.6). Sem número absoluto: tudo em %.
**Limite desta rodada:** o ambiente não abriu nenhuma página de fora (Apple, RevenueCat e Google barrados; só busca com título). Os números com fonte abaixo são os que a casa **já leu** em rodadas anteriores (link e data de leitura em `aulas/2026-12-04-...` e LICOES); o que veio só de título de busca está marcado **[confirmar]** e não entra em proposta pro Davi até alguém abrir a página.

## 1. O que é
**Ativação** é o momento em que a pessoa sente, na própria moto dela, o valor que vai pagar. Num app com teste de 7 dias com cartão, a ativação tem prazo: se não acontecer na **primeira sessão (dia 0)** ou no dia seguinte, a pessoa entra na loja e desliga a renovação, e o teste morre antes da cobrança.
- **Momento "aha"** = a ação que separa quem paga de quem cancela. Não é "abriu o app"; é uma ação de valor (no MinhaMoto, a candidata é: **moto configurada com o km de hoje e a próxima manutenção com data**).
- **Taxa de ativação no D0** = % dos testes iniciados que chegam ao "aha" no mesmo dia.
- **Cancelamento no D0/D1** = % dos testes iniciados que desligam a renovação no dia 0 ou 1. É o espelho da ativação.

Diferença pra aula de 04/12: aquela cuida das **4 saídas** do teste e da cobrança recusada (involuntário). Esta cuida da saída voluntária que acontece cedo, que é a maior.

## 2. Por que mexe em venda pra nós (com o nosso dado)
- Na base da RevenueCat, **64% dos cancelamentos de teste de 7 dias acontecem no dia 0 ou 1** (84% no teste de 3 dias). Fonte já lida: https://www.revenuecat.com/blog/growth/7-day-trial-subscription-app (19/03/2026).
- Mediana teste→pago do **mensal com teste de 5 a 9 dias: 45,9%** (28/09/2026, https://www.revenuecat.com/blog/growth/free-trial-length); todos os planos: 37,4% (https://www.revenuecat.com/state-of-subscription-apps). Referência, nunca meta.
- **Nosso dado (privado, `carnucci-dados/produto/MINHAMOTO-TRIALS.md`, leitura de 10/12 21h):** nas coortes de 06 a 10/12, **cerca de 1 em cada 3 testes (~34%) já estava com a renovação desligada** dias antes da 1ª cobrança; nas coortes de 06 e 07/12 (as de tráfego pago) a parte desligada foi de ~33% e ~43%. Ou seja: a briga do teste→pago está sendo perdida **nos primeiros dias**, não no dia 7. A conversão real dessas coortes só se lê de 13 a 20/12 (combinado do Léo, 07/12).
- Conta simples: se o voluntário cedo cai de ~1/3 pra ~1/4, a cada 100 testes ~8 a mais chegam vivos à cobrança, sem gastar um real a mais em anúncio. É a alavanca mais barata do MinhaMoto enquanto o caixa está curto.

## 3. Como o top 1% faz
1. **Define o "aha" com dado, não com opinião.** Cruza "fez a ação X no D0" com "pagou no D+7" e escolhe a ação com maior diferença entre quem fez e quem não fez (e que dá pra empurrar). Depois persegue um número: % de testes que fazem X no D0.
2. **A tela logo depois da compra é a mais importante do app.** É o pico de intenção: a pessoa acabou de pôr o cartão. O top 1% usa essa tela pra **um único próximo passo** que entrega o valor (não um tour, não um menu). A RevenueCat publicou um artigo só sobre isso ("The post-purchase screen: how to stop day 0 cancellations") **[confirmar números: só o título foi visto nesta rodada]**: https://www.revenuecat.com/blog/growth/post-purchase-screen
3. **Corta o caminho até o "aha" depois da compra, não antes.** Perguntas, permissões e cadastro que não entregam valor vão pra depois do "aha" (ou somem).
4. **Diz a verdade sobre o teste na hora:** data da cobrança, como cancelar e o que acontece no dia 7. Quem é surpreendido cancela e pede reembolso; quem sabe a data e já viu valor, fica. (Apple 3.1.2 exige renovação clara na tela que cobra; ver aula de 27/11.)
5. **Dá motivo de voltar no D1** que seja da moto da pessoa (a próxima troca, o km que falta), não "sentimos sua falta". Aviso só do que o app realmente faz.
6. **Mede por coorte diária e por plataforma:** % ativado no D0, % renovação desligada no D0–D1, % pago no D+7, iOS e Android separados (no Android o lembrete nativo do fim do teste é diferente; pista registrada em D-20261210-produto-1, ainda sem leitura própria).
7. **Testa uma coisa por vez, 50/50 ao mesmo tempo,** e julga pela receita depois de reembolso, não pelo % de ativação (dá pra "ativar" mais com truque e pagar menos).

## 4. Números de referência (só os lidos pela casa)
| Número | Corte | Fonte (lida em) |
|---|---|---|
| 64% / 84% | Cancelamentos de teste que caem no dia 0–1 (teste de 7 / de 3 dias) | RevenueCat 19/03/2026, link acima (lido em 03–04/12) |
| 45,9% | Mediana teste→pago, mensal, teste de 5–9 dias | RevenueCat 28/09/2026 (lido em 03–04/12) |
| 37,4% (quartil de cima > 52,8%) | Mediana teste→pago, 5–9 dias, todos os planos | State of Subscription Apps 2026 (lido em 04/12) |
| ~34% | Nossas coortes 06–10/12 com renovação desligada antes da cobrança (foto de 10/12) | `carnucci-dados/produto/MINHAMOTO-TRIALS.md` (privado) |
| 89,4% dos testes começam no dia 0 | Pista citada na D-20261210-produto-1 (RevenueCat 25/03/2026) | **[confirmar]**: não relida |
| "55% dos cancelamentos no 1º dia" | Blog de terceiro (tasu.ai) | **[confirmar]** pista, não usar |

## 5. Erros comuns
- Chamar de ativação o que é vaidade ("abriu o app", "viu o tour"). Ativação é ação de valor ligada a pagar.
- Tela pós-compra com festa e sem próximo passo, ou com 3 caminhos.
- Pedir permissão de notificação, avaliação na loja ou convite de amigo **antes** do "aha" (gasta a atenção do pico de intenção).
- **Prometer um aviso que o app não manda.** É exatamente o caso da chave "Me avise antes do teste acabar" (grava e ninguém lê; D-20261210-produto-1): pior que não ter, porque a pessoa conta com ele e é cobrada sem aviso → reembolso e 1★.
- Ler ativação com a coorte ainda aberta, ou misturar iOS e Android.
- Esconder a data da cobrança "pra não lembrar que vai cobrar": aumenta reembolso e risco na revisão da Apple.
- Copiar número de blog sem abrir a página (lição de 23/11).

## 6. Como aplicamos aqui (regras práticas)
### 6.1 O que o código já tem (ponta `c5ac2e79`, 10/12)
- Tela pós-compra existe: `src/components/boas-vindas-pro.tsx` ("Sua <moto> já está com o plano do manual. Só falta dizer como ela está hoje." → botão único **"Configurar minha moto"**). Bom desenho: um passo só, ligado à moto da pessoa.
- Eventos do funil (`src/lib/funil.ts:20-60`): `compra_concluida`, `configuracao_passo`, `moto_cadastrada`, `manutencao_registrada`, `abastecimento_registrado`, `documento_guardado`, `tela_vista`, `app_aberto`. **Não existe** evento de "configuração concluída" nem de "teste cancelado/renovação desligada" (este só no RevenueCat).
- Perfil mostra "Acesso disponível até" (P-002, releitura de 09/12). O aviso do fim do teste **não é agendado** (P-004 na mão do Davi).

### 6.2 Candidato a "aha" do MinhaMoto
**Configurou a moto com o km de hoje no D0 (até 24 h depois de `compra_concluida`)**, porque é o que transforma "plano do manual" em "a próxima troca da SUA moto é em X km". Validar com dado quando o PostHog/RevenueCat abrir: comparar % pago no D+7 entre quem terminou a configuração no D0 e quem não terminou, por plataforma. Se outro evento separar mais (ex.: `manutencao_registrada`), o "aha" muda. Nada de declarar "aha" sem essa leitura.

### 6.3 Régua da ativação (entra junto da régua da aula de 04/12, por coorte diária)
- % de `compra_concluida` (com teste) que chega ao fim da configuração no D0 · iOS / Android.
- % de testes com renovação desligada no D0–D1 e no D2–D7 (RevenueCat).
- % pago no D+7 e % reembolso na 1ª cobrança.
- Amostra em faixa: coorte com menos de 30 testes = "sem veredito", só pista.

### 6.4 Ordem do que propor (cada item é página sim/não pro Davi, 1 variável, 50/50)
1. **Medir primeiro:** evento `configuracao_concluida` (com `horas_desde_compra`) e leitura de renovação desligada por dia do teste. Custo baixo, sem mexer em tela.
2. **Cumprir a promessa:** o aviso do fim do teste (P-004) ou tirar a chave que promete. Hoje é risco de reembolso e de avaliação.
3. **Encurtar até o "aha" depois da compra:** só o que falta pra mostrar a próxima manutenção com data (km de hoje); o resto da configuração vai pra depois.
4. **Motivo de voltar no D1** com a moto da pessoa (texto e canal que o app já tem; nada de prometer push que não existe).
- Tudo sem "grátis/teste/7 dias" em texto novo até o Léo liberar; data da cobrança pode e deve aparecer onde a loja já mostra (Perfil).

### 6.5 Quem decide o quê
- Produto (Stark/Jobs): leitura no código com arquivo:linha e commit, página sim/não, régua e leitura das coortes.
- Davi: qualquer mudança no app (evento, tela, aviso). Léo: qualquer texto público com "grátis/teste/7 dias" e preço.
- Dados (Turing): números do PostHog/RevenueCat em %, quando o acesso abrir.

## 7. Checklist antes de entregar qualquer proposta de ativação
- [ ] Diz a etapa (compra → configuração → "aha" → D1 → cobrança) e o evento que mede.
- [ ] Commit e arquivo:linha lidos na branch viva (`git fetch` + `git log origin/fix/codigo-amigo`), não na `main` nem no checkout local.
- [ ] Linha de base em % por coorte e plataforma, ou "sem dado" escrito (nunca de cabeça).
- [ ] Nenhuma promessa ao usuário que o código não cumpre.
- [ ] Benchmark com corte, link e data; o que não foi aberto fica [confirmar].
