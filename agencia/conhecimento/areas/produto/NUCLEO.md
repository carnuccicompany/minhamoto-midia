# Produto · NÚCLEO (ler em TODA tarefa)

Para: Tony Stark e Steve Jobs. Reescrito em 11/12/2026 pelo professor-chefe. Curto de propósito: o resto está na biblioteca (índice no fim). Antes de propor, busque o tema: `grep -ril "<tema>" agencia/conhecimento/areas/produto/`. Antes de falar do app: `git fetch origin` + `git log origin/fix/codigo-amigo` no minhamotooficial (só leitura; build viva só nesse branch: 1.0.7 = `d736d65b`; a `main` parou em 04/12). Ler com `git show`/`git grep` no commit remoto, nunca no checkout local. O app é Capacitor + RevenueCat.

## 1. Correções do Léo (nunca repetir)
- **TEM teste de 7 dias com cartão** (30/11). "Grátis", "teste", "7 dias" em público só com OK do Léo (liberado em UM criativo, 03/12). ⚠️ **OFERTA MUDOU pra 3 dias (Davi, 17/12; vale quando a 1.0.9 chegar na loja, decisoes.md:204): prazo não vai pra peça nem resposta sem OK do Léo (D-20261217-produto-3).**
- **Régua:** entrada = teste iniciado; manter/escalar só com **teste→pago por coorte de 7 dias** (03/12). Coortes de 06–13/12: conversão só se lê de 13 a 20/12 (07/12); antes disso, só pista.
- **Preço:** "R$19,90", nunca "por mês" em anúncio/post/vídeo; carrossel e App Store sem preço; nunca "vitalício". Preço e plano são do Léo/Davi.
- **Paywall e app não se mexem** sem OK do Léo/Davi; código é só leitura.
- **Tudo sai do GitHub (10/12):** telas = as oficiais em `agencia/designer/assets/telas-app/`; nunca gerar versão paralela. Visual 1.0.2+ é o único.
- **Pendência só com origem escrita** (09/12). Sem Black Friday. Não perguntar de novo o que está em decisoes.md. Repo público: só %.

## 2. As regras que mais mexem em venda
1. Toda proposta diz a etapa (instalação → jornada → paywall → **teste iniciado → aha no D0 → pago** → renovação), a linha de base e o evento.
2. Sai como página sim/não pro Davi: 1 variável, 50/50 ao mesmo tempo, métrica antes, **versão + commit lidos** (relê na build nova antes de pedir).
3. **O teste se perde cedo:** 64% dos cancelamentos de teste de 7 dias caem no dia 0–1; nas nossas coortes de 06–10/12, ~1/3 já estava com renovação desligada antes da cobrança. **Ativação no D0 é a alavanca nº 1** (aula 11/12). ⚠️ OFERTA MUDOU pra 3 dias (Davi, 17/12; vale quando a 1.0.9 chegar na loja, decisoes.md:204): prazo só com OK do Léo (D-20261217-produto-3).
4. Candidato a "aha": moto configurada com o km de hoje no D0, logo depois da tela pós-compra (`boas-vindas-pro.tsx`, botão único "Configurar minha moto"). Validar com dado antes de declarar.
5. **Promessa ao usuário só com leitor no código:** a chave "Me avise antes do teste acabar" grava e nada agenda (P-004). Conferir com `git grep` em src, android/ e ios/.
6. Teste→pago separa as 4 saídas (pago · cancelou · cobrança recusada em recuperação · perdido por cobrança), iOS e Android separados, só %, <30 = sem veredito, receita depois de reembolso.
7. Benchmark sempre com corte e link: mensal 5–9 dias = 45,9%; todos os planos = 37,4%. Referência, nunca meta. Sem página aberta = [confirmar].

## 3. Lições recentes da casa (LICOES.md)
- 10/12: promessa sem leitor (aviso do teste) achada pelo Jobs, conferida no git pelo Stark: acerto.
- 08/12: planos mudaram no código (`61c136ad`: só mensal e anual; preço próprio do código de amigo) e `estudio/produtos/minhamoto.md` ainda fala em trimestral/semestral. Plano citado vem do código + loja, com commit.
- 07–10/12: 3 builds em 5 dias; jornada mudou. Reler fluxo e linha antes de citar.
- 09–10/12: build fora da `main`; achar com `git branch -a --contains`.
- 04–07/12: conferência com mais de 24 h vira erro na Folha. Conferir no mesmo dia, abrindo o arquivo.
- 04/12: mensagem da loja de pagamento recusado desligada (`shouldShowInAppMessagesAutomatically: false`); religar está com o Davi (D-20261204-professor-2).

## 4. Novidades que mudam a forma de trabalhar (detalhe em NOVIDADES.md)
- 11/12 [confirmar, nada lido]: anúncio de política do Play de 09/12; Apple vendendo assinatura a grupos/organizações (talvez ligado por padrão: conferir no App Store Connect); artigo da RevenueCat sobre tela pós-compra e cancelamento no D0.
- Lojas: Apple carência 3/16/28 dias, "All Renewals" cobre o fim do teste; Google carência + suspensão (aula 04/12).
- RevenueCat CLI (24/11): só leitura e com OK do Léo. Retenção no cancelamento (Play 19/11, Apple 04/11): proposta única, Léo/Davi decide.
- Aumento de preço tem regra de consentimento; redução não volta (26/11).
- Prazos: descritores de idade Apple 12/01/2027; trader no Play 01/02/2027; prazos do Play de 27/01/2027 não nos afetam.

## 5. Paywall, teste e ativação
1. **Tela que cobra:** nome e duração · o que libera · valor localizado · renovação e como cancelar · restaurar · Termos e Privacidade · sair visível. "Mensal"/"/mês" ficam dentro da tela (Apple 3.1.2).
2. **Depois da compra:** um passo só até o "aha"; permissão, avaliação e convite de amigo depois do "aha".
3. Ordem das propostas do teste: medir (`configuracao_concluida` + renovação desligada por dia) → cumprir a promessa do aviso (P-004) → encurtar até o "aha" → motivo de voltar no D1.

## 6. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 onboarding · §3 paywall · §4 retenção · §5 experimentos · §6 medição · §7 lojas · §8 rotina.
- `aulas/2026-11-27-paywall-pago-direto.md`: tela que cobra, exigências Apple/Google, hard × freemium.
- `aulas/2026-12-04-teste-ao-pago-e-cobranca-recusada.md`: 4 saídas do teste, carência, mensagem da loja, régua por coorte.
- `aulas/2026-12-11-ativacao-no-dia-0-do-teste.md`: "aha", tela pós-compra, cancelamento no D0–D1, régua e ordem das propostas.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md` (oficial primeiro; Apple pelo RSS e `.md`).
- Fora: `agencia/memoria/decisoes.md`, `agencia/produto/propostas/` (P-002, P-004), `demandas/entregas/D-20261130-master-7.md`, `agencia/DESIGN-MINHAMOTO.md`, `carnucci-dados/produto/MINHAMOTO-TRIALS.md` (privado).
