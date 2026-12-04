# D-20261204-professor-2: carência de cobrança antes da 1ª cobrança da coorte do religamento

De: Tony Stark (produto) · Pra: Davi (decisão) e Léo (acesso às lojas) · 04/12/2026
Status: **bloqueada, líder** (só Davi ou Léo abre App Store Connect e Play Console, e só o Davi decide sobre build). Nada foi mexido no app nem nas lojas.
Código lido só pra conferir: `minhamotooficial`, depois de `git fetch origin` e `git log --all`, branch `origin/fix/codigo-amigo`, `c83cdf1d` (04/12), versão 1.0.4. A `main` não tem a linha de carência nova; a linha abaixo existe nas duas.

## 1. O que está provado (código) e o que NÃO está (lojas)
| Item | Estado | Prova |
|---|---|---|
| Mensagens da loja (folha da Apple iOS 16.4+, barra do Google) | **Desligadas** no app: `shouldShowInAppMessagesAutomatically: false` e nenhuma chamada de exibição manual em `src` | `src/lib/revenuecat-compras-nativo.ts:221`; teste que trava o valor em `revenuecat-compras-nativo.test.ts:430`; vem do commit `f82a041d` (16/11), sem comentário do motivo |
| Servidor com carência | Em produção, `in_grace_period` mantém o Pro até o fim informado pela RevenueCat. Em sandbox vira erro `graca_nao_suportada` | `src/lib/revenuecat-assinaturas.server.ts:237-255`, `:291`, `:427-428` |
| Carência da App Store (qual alcance, quantos dias) | **NÃO SEI.** Sem acesso à loja e sem print | falta resposta do Léo/Davi |
| Carência e suspensão do Play (dias) | **NÃO SEI.** Pela documentação o Play vem com carência e suspensão ligadas por padrão; não confirmei que ninguém mexeu | falta resposta do Léo/Davi |
| Fonte oficial relida por mim hoje | Não. Uso a aula do professor de 04/12 (§2), que cita Apple, Google e RevenueCat com link. Sem abrir a página nova, não afirmo nada além dela | `conhecimento/areas/produto/aulas/2026-12-04-teste-ao-pago-e-cobranca-recusada.md` |

Conferi `decisoes.md` e `cadastro/itens.json`: nada sobre carência nem sobre mensagens da loja (o `itens.json` é o catálogo de itens do mérito, não tem relação). Não é pergunta repetida.

## 2. Por que é P1 (venda)
- Coorte que começa o teste em 05/12 é cobrada por volta de 12/12. Régua de duas camadas do Conselho (03/12): manter ou escalar criativo exige teste→pago por coorte de 7 dias.
- Na Apple, carência em "Only Paid to Paid" **não cobre o fim do teste**: cartão recusado no dia 7 tira o acesso na hora. Em "All Renewals" cobre.
- Referência de mercado, não meta nossa (RevenueCat, 19/03/2026 e 02/04/2026, links na aula §3): cobrança recusada é 31% dos cancelamentos no Play e 14% na App Store; recuperação sobe de cerca de 10-15% para 30-35% com carência, suspensão e mensagem no app. Corte: todos os planos, sem recorte por categoria como a nossa.
- Custo: zero de verba, zero de build para as lojas; o app é uma linha.
- Gringa: carência e mensagem da loja são do sistema e já vêm traduzidas pela Apple e pelo Google, então valem em qualquer país sem texto nosso. Ponto a favor de religar a mensagem em vez de escrever aviso próprio.

## 3. O que o Léo ou o Davi conferem nas lojas (5 minutos, responder com print ou 4 linhas)
Pedir pro Léo/Davi só olhar e dizer. Quem ligar algo, liga primeiro o que está desligado, sem tocar em preço nem paywall.
1. **App Store Connect > o app > Assinaturas > Billing Grace Period.** Está ligada? Alcance: "All Renewals" ou "Only Paid to Paid Renewals"? Quantos dias (3, 16 ou 28)?
   - Se desligada ou em "Only Paid to Paid": recomendação **"All Renewals", 16 dias** (a aula e o artigo da RevenueCat citam 16 ou 28; 28 recupera mais, mas segura o acesso mais tempo sem pagar). Vale pras próximas renovações em até 24 h. Fonte: link da Apple na aula §2.
   - Aviso ao Davi antes do sandbox: o servidor trata carência em sandbox como erro (`graca_nao_suportada`), então testar carência no sandbox vai bater nisso. Em produção funciona. Sugiro ligar direto em produção (mexe só em quem tem cobrança falhando) e ler no RevenueCat; a Apple recomenda sandbox antes, decisão do Davi.
2. **Play Console > Monetização > Assinaturas > plano base mensal > Cobrança/Recuperação.** Anotar dias de carência e de suspensão de conta. Recomendação: não zerar; carência + suspensão somando a janela cheia (60 dias, o padrão do Play). Mínimo de 30 dias somados segundo a ajuda do Google.
3. **RevenueCat:** nada a ligar; só acompanhar "Billing Issue Trial" e "Billing Issue" na lista de clientes a partir de 12/12.

Resposta mínima aceita: "Apple: [All Renewals / Only Paid to Paid / desligada], [N] dias. Play: carência [N], suspensão [N]."

## 4. Decisão sim/não ao Davi: religar as mensagens da loja na próxima build
- **O que é:** hoje o app diz ao SDK "não mostre as mensagens da loja" (`src/lib/revenuecat-compras-nativo.ts:221`). A proposta é mudar `false` para `true` (ou tirar a linha, o padrão é ligado), sem texto nosso, sem preço, sem "grátis". Uma variável.
- **Efeito esperado:** a pessoa com cartão recusado vê o aviso do próprio sistema ao abrir o app, com atalho pra corrigir o pagamento (folha da Apple no iOS 16.4+; barra do Google no Android). Dado do Google citado pela RevenueCat: recuperação até 2x com a mensagem no Play (02/04/2026; é dado do Google, não nosso).
- **Métrica (iOS e Android separados, só em %):** das contas em "Billing Issue Trial" e "Billing Issue" no RevenueCat, % que voltou a pago até o fim da janela, comparando coortes antes e depois da build. Amostra menor que 30 = sem veredito (regra do Turing). Releitura: D+7+16 (ou D+7+28) e, no Android, no fim da suspensão. A coorte de 05/12 já nasce sem mensagem (build nova não chega a tempo); então a comparação é a coorte de 05/12 contra a primeira coorte da build.
- **Risco, em fato e hipótese:** fato: a mudança mexe em uma linha e um teste que hoje trava o valor `false` (`revenuecat-compras-nativo.test.ts:430`) precisa acompanhar. Hipótese, não conferida: o motivo de ter ficado `false` foi evitar a folha do sistema aparecer em cima do paywall ou do fluxo de entrada; o commit não explica. Por isso a recomendação é só ligar e **testar no iPhone e no Android** que a mensagem não cai em cima do paywall nem da compra. Não consegui conferir a chamada de exibição manual da API do plugin Capacitor 13.7.4 (sem `node_modules` aqui); se o Davi preferir mostrar a mensagem num momento escolhido, ele confirma a chamada no plugin.
- **Prazo útil:** a coorte do religamento (05/12) já é cobrada em 12/12; a build só ajuda quem falhar depois dela. Quanto antes a build, mais coortes cobertas.
- **Recomendação do Stark: SIM**, na próxima build que já for sair (junto com a 1.0.4 se ainda der). Custo de uma linha, ganho de recuperação sem tocar em paywall, preço nem texto público.

## 5. Dois sim/não prontos
- **Davi (código):** religar as mensagens da loja na próxima build (mudar `shouldShowInAppMessagesAutomatically` para ligado)? (sim/não). Recomendo sim.
- **Léo ou Davi (lojas):** podem ligar a carência da App Store em "All Renewals" (16 dias) e confirmar a do Play, respondendo com o estado atual? (sim/não). Recomendo sim.

## 6. Limites desta entrega
- Não vi App Store Connect nem Play Console: o "estado atual das duas lojas" fica **em aberto** até a resposta de vocês. Não afirmei estado de loja nenhum.
- Sem RevenueCat e sem `carnucci-dados` nesta rodada: nenhum número nosso, só referência de mercado com corte e data.
- Não reli as páginas oficiais hoje; as afirmações de loja vêm da aula de 04/12, que traz link e data de cada uma.
