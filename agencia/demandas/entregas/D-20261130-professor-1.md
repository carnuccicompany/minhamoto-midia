# D-20261130-professor-1: quem manda a compra do app pro dataset da Meta (Pablo Escobar, 30/11/2026)

Só texto; nada foi mexido. **BLOQUEADA (lider):** não consigo provar o lado do RevenueCat, que só o Léo vê na tela.

## O que o repositório prova
| Plataforma | AppsFlyer manda a compra? | RevenueCat manda a compra pra Meta? |
|---|---|---|
| iOS | **Sim**: `rc_initial_purchase`/`rc_renewal` -> `fb_mobile_purchase` e cadastro -> `fb_mobile_complete_registration`, mapeados em 26/11 (QG; decisoes.md 26/11, `areas/trafego/LICOES.md` 26/11) | **Sem dado** |
| Android | **Sim**, mesmo mapeamento (iOS e Android) | **Sem dado** |

- O RevenueCat está ligado "via AppsFlyer" (decisoes.md 23/11, D3): isso diz que o RevenueCat manda pro AppsFlyer, **não** que ele tenha integração direta com a Meta. Pode existir os dois; o repositório não registra nenhum print ou arquivo de configuração da integração Meta do RevenueCat (nem ligada, nem desligada).
- "Compra" ainda não foi vista no dataset do app (decisoes.md 26/11); a campanha segue em IC.
- Risco: se as duas integrações estiverem ligadas, a mesma compra conta em dobro e ensina errado o algoritmo (RevenueCat Web-to-App Handbook cap. 7 e 8: um único remetente autorizado). Hoje o risco é **baixo na prática**: a campanha otimiza IC e ainda não há compra no dataset; vira real só quando eu trocar o evento pra compra ou o 2º conjunto por teste iniciado.

## Prova que falta (só o Léo)
RevenueCat > Integrações > Meta (Facebook): está **ligada ou desligada**? Print ou resposta curta. E no Meta Events Manager > dataset do app > Origem dos eventos de compra: aparece só AppsFlyer ou também RevenueCat?

## Pergunta pro Léo (sim/não)
Léo, sim ou não: a integração direta do RevenueCat com a Meta está LIGADA hoje? Se SIM, desligue-a (o AppsFlyer fica como único remetente da compra). Se NÃO, a demanda fecha sem mudar nada. Recomendação: conferir hoje; leva 2 minutos.
