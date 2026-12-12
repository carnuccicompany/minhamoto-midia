# D-20261211-professor-5: planos em vigor do MinhaMoto (tirados do código) e o que o material da agência ainda diz errado

**Autor:** Tony Stark (produto) · **Data:** 11/12/2026 · **Só leitura:** nada mexido no app, em preço, loja ou campanha.

## Como li (prova)
- `git fetch origin` no repo do app, depois `git show`/`git grep` na branch viva `origin/fix/codigo-amigo` (a `main` está parada em `7034138`, 04/12, e nem tem esses commits; checkout local fica solto e velho).
- **Ponta da branch:** `c5ac2e79` (10/12 21h09, só ajuste de teste). Último commit de produto: **`d736d65b` = versão 1.0.7** (`android/app/build.gradle:49` versionName "1.0.7"; `ios/App/App.xcodeproj/project.pbxproj:330,352` MARKETING_VERSION 1.0.7). A 1.0.7 tem o mesmo código da 1.0.6 mais o commit de planos (ver linha do tempo).
- **Loja (App Store Connect / Play Console / RevenueCat): sem acesso nesta rodada.** O que sei das lojas vem do registro do próprio app (`docs/INDICACOES_PIX.md:78-87`, seção "Anual novo", escrita em 08/12). Não vi o preço ao vivo.

## (1) Planos e preços em vigor (código na ponta `c5ac2e79`)

| O que | Mensal | Anual | Trimestral / Semestral | Prova (arquivo:linha) |
|---|---|---|---|---|
| **Jornada antes da conta** (preço fixo no app, a loja só é conferida depois da conta) | R$ 19,90 | R$ 119,90 (= R$ 9,99/mês; "Economize 50%") | **fora** | `src/lib/planos-jornada.ts:22-23` (valores), `:2-3` (comentário "Davi, 08/12/2026: só mensal e anual; o semestral saiu"), `:46-50` (economia arredondada: 49,8% aparece como 50%) |
| **Paywall depois da conta** (preço vem da loja via RevenueCat) | mostra o que a loja devolve | idem | **escondidos**: a tela filtra `meses === 1 \|\| meses === 12` | `src/components/pro-producao-checkout.tsx:177-182` (se a loja não devolver nem mensal nem anual, mostra o que vier, nunca fica sem plano) |
| **Código de amigo** (desconto = comissão de quem indicou) | R$ 5 de desconto (R$ 14,90) | R$ 20 de desconto (R$ 99,90) | fora | `src/components/convite-amigo.tsx:19-22`, `src/components/indicacoes-perfil.tsx:16-19`; preços finais em `docs/INDICACOES_PIX.md:78-80` |
| **Teste grátis** | 7 dias | 7 dias | | `src/components/paywall-novo.tsx:274,332` ("Começar 7 dias grátis"); na conta só aparece se a loja confirmar o mesmo teste em todos os planos (`pro-producao-checkout.tsx:189-192`) |
| **Pacotes que o app ainda aceita da loja** | `$rc_monthly` | `$rc_annual` | `$rc_three_month`, `$rc_six_month` (ainda aceitos) | `src/lib/revenuecat-compras.ts:149`. Quem já assina trimestral ou semestral continua assinante; o app só não vende mais |

**Por plataforma (loja), segundo o registro do app, não conferido ao vivo:**
- **App Store:** anual do Brasil agendado para R$ 119,90 a partir de **10/12/2026** (antes disso o app mostrava R$ 179,90 na loja), sem preservar preço de quem já assina; oferta de código nova `amigo-anual-2` (R$ 99,90 no 1º ano). Falta, pelo próprio registro, desativar a `amigo-anual` antiga por volta de 10/12 (`docs/INDICACOES_PIX.md:85-87`).
- **Google Play:** plano base `anual` do Brasil de R$ 199,90 para R$ 119,90, só para novas assinaturas; a oferta `amigo` é desconto de R$ 20 (R$ 99,90) (`docs/INDICACOES_PIX.md:79-84`).
- **Mensal, trimestral e semestral não mudaram nas lojas nem no Supabase** (`:87`). Ou seja: trimestral e semestral ainda existem nas lojas; só saíram da vitrine do app.

## Linha do tempo (corrige a premissa da demanda: não foi "só mensal e anual desde a 1.0.6")
| Quando | Versão | O que o app vende |
|---|---|---|
| até 03/12 | 1.0.4 e 1.0.5 (`80250017`, 03/12) | jornada com mensal, semestral e anual (aprovada 02/12); paywall da conta ainda podia mostrar o trimestral da loja |
| **04/12** (Davi), commit `e9a45b8f` | **1.0.6** (`dffec0a4`, 05/12) | **trimestral saiu da conta também** ("Paywall da conta igual ao da jornada, sem trimestral"); ficam mensal R$ 19,90, **semestral R$ 99,90 e anual R$ 199,90** (`dffec0a4:src/lib/planos-jornada.ts`, `dffec0a4:src/components/pro-producao-checkout.tsx:177-179`) |
| **08/12** (Davi), commit `61c136ad` | **1.0.7** (`d736d65b`, 10/12) | **semestral saiu**; ficam **só mensal R$ 19,90 e anual R$ 119,90** |

`61c136ad` **não** está na 1.0.6 (`git merge-base --is-ancestor`: não contém em `dffec0a4`, contém em `d736d65b`). Então "só mensal e anual" vale a partir da **1.0.7**. Quem ainda está na 1.0.6 (ou antes) vê semestral e anual de R$ 199,90 na jornada. Se o 1.0.7 já está liberado ao público em cada loja, o repositório não prova: o relatório de Lojas de 07/12 diz que a versão publicada no iOS era a 1.0.5, e a 1.0.7 foi feita "só para trocar as telas da App Store" (mensagem do commit `d736d65b`). **Sem dado + quem libera: Davi (App Store Connect e Play Console).**

## (2) O que diverge no material da agência (linha)

| Arquivo | Linha | Diz | Em vigor | Risco |
|---|---|---|---|---|
| `agencia/estudio/produtos/minhamoto.md` | 5 | "Descontos em trimestral, semestral e anual." | só mensal e anual (1.0.7) | **alto**: é a ficha que o Estúdio e o criativo leem; quem seguir cita plano que o app não mostra |
| `agencia/avaliacoes/guia.md` | 36 (resposta "1★ preço") | "Os planos trimestral, semestral e anual saem mais em conta que o mensal." | só mensal e anual | **mais alto de todos**: é texto de **resposta pública** em loja; o usuário abre o app e não acha esses planos. Vira 1★ e pedido de reembolso |
| `agencia/diretoria/00-SISTEMA-OPERACIONAL.md` | 10 | "R$ 19,90/mês, com desconto no trimestral, semestral e anual" | só mensal e anual | médio (lido por todo agente) |
| `agencia/conhecimento/02-produto.md` | 10 e 28 | "descontos no trimestral, semestral e anual"; linha 28 ainda diz "teste grátis: NÃO existe" | mensal e anual; **tem teste de 7 dias** (Léo 30/11) | médio: tem duas coisas velhas na mesma frase |
| `agencia/atribuicao/comparativo-e-spec.md` | 155 | "mix de planos (mensal, trimestral, semestral, anual)" | trimestral e semestral só em assinantes antigos | baixo: é leitura de dado, pode ficar, mas o mix novo tende a mensal x anual |
| `agencia/DESIGN-MINHAMOTO.md` | (sem linha de plano) | só a regra "por R$19,90, nunca 'por mês'" (linhas 24, 69, 151-152) | nada diverge | **ponto de atenção, não erro:** o app agora mostra o anual como "R$ 9,99/mês" (`paywall-novo.tsx:54`, `:335`); a regra do Léo para criativo continua valendo (sem "por mês"). Quem citar o anual em criativo precisa de OK do Léo. |

O que **não** diverge: preço do mensal (R$ 19,90) e teste de 7 dias no `00-SISTEMA-OPERACIONAL.md` (linha 11 já está certa).

## (3) Pergunta pro Léo/Davi (sim/não)
**Os planos à venda no app são só mensal (R$ 19,90) e anual (R$ 119,90), a partir da 1.0.7 (a 1.0.6 e as anteriores ainda vendem semestral), e o material da agência pode ser corrigido assim, começando pelo texto público de resposta a avaliação de preço?**

- **Recomendação: SIM.** Custo zero; nada muda no app nem em preço.
- **Por que não é pergunta nova:** o Davi já decidiu os dois cortes. 04/12 (trimestral) e 08/12 (semestral) estão escritos como "Davi (…)" no código (`pro-producao-checkout.tsx:177`, `planos-jornada.ts:2`, `convite-amigo.tsx:19`) e em `docs/INDICACOES_PIX.md:78` ("Decisão do Davi: só mensal e anual; anual R$ 119,90"). O que falta é **registrar na agência** (`memoria/decisoes.md` não tem nada de 04/12 nem de 08/12 sobre planos). Se o Shelby preferir, registra a decisão do Davi como fato e a pergunta cai; só fica a conferência de qual versão está em cada loja.
- **O que muda com "sim":** (a) o Shelby/Arquivista registra em `decisoes.md`; (b) Lojas troca a frase da `guia.md:36` por texto que não cita trimestral nem semestral; (c) quem mexe nas fichas troca as linhas da tabela acima.
- **Proposta de texto pra `guia.md:36` (resposta a 1★ de preço), para o Léo aprovar antes de ir ao ar:** "Entendemos a sua opinião! O plano anual sai bem mais em conta que pagar mês a mês. Se precisar de ajuda para escolher, fale com o nosso suporte em suporte@carnucci.com. — Equipe MinhaMoto". (Sem valor e sem "teste/dias/grátis", como o guia manda.)

## Limites desta entrega
- Não vi preço ao vivo nas lojas nem a versão liberada ao público (sem acesso a App Store Connect, Play Console e RevenueCat nesta rodada).
- A "economia de 50%" do app é 49,8% arredondada (`planos-jornada.ts:46-50`, comentário "Davi, 08/12"). Decisão dele; registro só para o jurídico saber, não pergunto.
- Nenhum número de assinantes, receita ou conversão entra aqui.

## Ligação com venda
Plano citado errado (em criativo ou em resposta pública) vira reclamação, reembolso e risco de revisão nas lojas. E o anual a R$ 119,90 (R$ 9,99/mês) é a alavanca de caixa à vista do Protocolo: ficha e criativo precisam falar do plano que de fato existe.
