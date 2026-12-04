# Produto · NÚCLEO (ler em TODA tarefa)

Para: Tony Stark e Steve Jobs. Reescrito em 04/12/2026 pelo professor-chefe. Curto de propósito: o resto está na biblioteca (índice no fim). Antes de propor, busque o tema: `grep -ril "<tema>" agencia/conhecimento/areas/produto/`. Antes de falar do app: `git fetch origin` + `git log --all` no minhamotooficial (só leitura; o trabalho vivo é o branch `fix/codigo-amigo`, 1.0.4). O app é Capacitor + RevenueCat, não Expo.

## 1. Correções do Léo (nunca repetir)
- **TEM teste de 7 dias com cartão** (Léo, 30/11; ~~sem teste grátis, 20/11~~). "Grátis", "teste" e "7 dias" em público só com OK do Léo; liberado em **UM criativo** com revisão dele (03/12), nada mais.
- **Tráfego volta ~05/12, iOS e Android juntos** (03/12; ~~iOS-only~~). Entrada da régua = **teste iniciado**; manter ou escalar exige **teste→pago por coorte de 7 dias** (Conselho 03/12). ~~Régua = custo por assinante pago (26/11)~~ continua como fim do funil.
- **Preço:** "R$19,90", nunca "por mês" em anúncio, post e vídeo; carrossel e criativo da App Store sem preço. Nunca "vitalício".
- **Paywall não se mexe** sem OK do Léo/Davi; código do app é só leitura.
- **Visual 1.0.2 em diante é o único** em mockup e proposta (26/11).
- Sem Black Friday. Não perguntar de novo o que está em decisoes.md. Repo público: só %, nada de R$, número absoluto, chave ou e-mail.

## 2. As regras que mais mexem em venda
1. Toda proposta diz a etapa (instalação → cadastro → moto → paywall → **teste iniciado → pago** → renovação), a linha de base e o evento.
2. Sai como página sim/não pro Davi: 1 variável, 50/50 ao mesmo tempo, métrica antes.
3. Valor da pessoa (plano da moto) antes de cobrar; no teste, **dia 0 e 1 decidem** (64% dos cancelamentos de teste de 7 dias).
4. ~~Só existe `af_complete_registration`~~ (velho desde a 1.0.4): PostHog tem `paywall_visto`, `compra_concluida` (`com_teste_gratis` = teste iniciado), `manutencao_registrada`. Falta `teste_cancelado`/`cobranca_recusada`: hoje só no RevenueCat.
5. Teste→pago separa as **4 saídas**: pago · cancelou no teste · cobrança recusada em recuperação · perdido por cobrança. iOS e Android separados, só %, amostra em faixa (<30 = sem veredito), receita depois de reembolso.
6. Benchmark sempre com corte e link: mensal 5–9 dias = 45,9%; todos os planos = 37,4%. Referência, nunca meta.

## 3. Lições recentes da casa (LICOES.md)
- 04/12: **mensagem da loja de pagamento recusado desligada** no app (`shouldShowInAppMessagesAutomatically: false`, `revenuecat-compras-nativo.ts:221`). 1º conserto do involuntário é devolver o que a loja já dá (Davi).
- 03/12: ler só a `main` quase gerou "1.0.4 não existe" (2ª vez). `git fetch` antes.
- 03/12: entrega parcial honesta > número de memória. Bloqueio com data de fechamento da coorte (D+7).
- 03/12: avaliação da loja = pista de versão, nunca prova.
- 27/11–30/11: com teste ativo na loja o paywall escreve "dias grátis" sozinho; conferir a tela publicada antes de copy.
- 24–26/11: afirmação sobre o app leva arquivo:linha, commit e versão; conferir a premissa no código; aceite só depois de abrir o arquivo; copiar pergunta sem cortar.

## 4. Novidades que mudam a forma de trabalhar (detalhe em NOVIDADES.md)
- Lojas: **Apple carência 3/16/28 dias, "All Renewals" cobre o fim do teste**; Google carência + suspensão (60 dias no padrão), mensagem no app dobra a recuperação (aula 04/12).
- 24/11 RevenueCat CLI: caminho pra destravar leitura de teste→pago, só credencial de leitura e com OK do Léo.
- 19/11 Play e 04/11 Apple: oferta/mensagem de retenção no cancelamento (proposta única, Léo/Davi decide).
- 26/11: aumento de preço tem regra de consentimento; redução não volta.
- 02/11 Apple: descritores de idade até 12/01/2027. 30/09 Google: verificação de desenvolvedor no Brasil (conferir no Play Console).
- Prazos do Play de 27/01/2027: nada nos afeta (app só INTERNET e AD_ID, target 36).

## 5. Paywall e teste (Léo 30/11)
1. **Tela que cobra:** nome e duração · o que libera · valor localizado em destaque · renovação e como cancelar · restaurar · Termos e Privacidade · sair visível. "Mensal"/"/mês" ficam dentro da tela (Apple 3.1.2).
2. Pré-selecionado: mensal (Davi, 17/11). Anual em destaque só como teste.
3. Ordem das propostas do teste (D-20261203-produto-2): eventos do dia 0 e P3 (data da cobrança no Perfil) → P2 (primeira vitória) → P1 (aviso do dia 5, 50/50).

## 6. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 onboarding · §3 paywall · §4 retenção · §5 experimentos · §6 medição · §7 lojas · §8 rotina.
- `aulas/2026-11-27-paywall-pago-direto.md`: tela que cobra, exigências Apple/Google, hard × freemium.
- `aulas/2026-12-04-teste-ao-pago-e-cobranca-recusada.md`: 4 saídas do teste, carência/nova tentativa/suspensão, mensagem da loja, números, régua por coorte, quem decide.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md` (oficial primeiro; Apple pelo RSS e `.md`).
- Fora: `agencia/memoria/decisoes.md`, `demandas/entregas/D-20261130-master-7.md` (jornada do teste no código), `agencia/produto/propostas/`, `agencia/DESIGN-MINHAMOTO.md`.
