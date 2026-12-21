# Produto · NÚCLEO (ler em TODA tarefa)

Para: Tony Stark (o Jobs está na reserva desde 18/12). Reescrito em 21/12/2026 pelo professor-chefe. Antes de propor: `grep -ril "<tema>" agencia/conhecimento/areas/produto/`. Antes de falar do app: `git fetch` + `git log origin/fix/codigo-amigo` no minhamotooficial (só leitura; a 1.0.9 só existe nesse ramo). Ler com `git show`/`git grep` no commit remoto. App: Capacitor + RevenueCat.

## 1. Decisões e correções dos donos (nunca repetir)
- **1.0.9 (Davi, 17/12), na App Store desde 18/12** (Android: forte indício, Davi confirma): "Assinar" **cobra na hora**, abre no **anual**, e só "3 dias grátis" abre o teste. ~~Teste de 7 dias~~ no app novo. "7 dias" em peça ou resposta é promessa falsa pra quem baixa hoje; escrever "3 dias" em público só com OK do Léo.
- **Quem cancela na folha da loja não vê oferta** (Davi, 15/12); desconto só ao fechar o cartão dos planos.
- **Régua:** teste → pago por coorte, separada por versão e dias de teste. Nunca comparar 3 dias com 7.
- **Preço:** "R$19,90", nunca "por mês" em anúncio/post/vídeo; App Store sem preço; nunca "vitalício". Preço e plano são do Léo/Davi. Só mensal e anual à venda.
- **Paywall e app não se mexem** sem OK. Código é só leitura.
- **Tudo sai do GitHub** (10/12): telas oficiais em `agencia/designer/assets/telas-app/`. Pendência só com origem escrita. Repo público: só %.

## 2. As regras que mais mexem em venda
1. Toda proposta diz etapa (instalação → jornada → paywall → folha da loja → teste/pago → renovação), linha de base, evento e amostra.
2. Sai como página sim/não pro Davi: 1 variável, 50/50, métrica antes, versão + commit lidos.
3. **Folha da loja (aula 21/12), Android:** mensal com 7 dias confirmava ~31%; anual com 3 dias na 1.0.9 ~17% (parcial até 21/12). Três mudanças juntas: não dá pra culpar uma.
4. **Não decidir plano pela taxa da folha.** Na conta com número de mercado, mensal traz ~3× mais pagantes e anual ~2× mais dinheiro na 1ª cobrança. Métrica: pagantes e entrada por 100 que viram o paywall. Escolher é dos donos.
5. **O teste se perde cedo:** ativar no dia 0 (moto configurada com o km de hoje). Com 3 dias, ainda mais. Coorte de 7 dias fechou em 28%; referência de 3 dias = 25,5% (todos os planos), 39,6% mensal, 24% anual.
6. **"Vai converter" na véspera pagou em ~50% dos casos**, não 90%.
7. **Promessa ao usuário só com leitor no código e conferida no aparelho.** O aviso do fim do teste entrou na 1.0.9; falta ver no celular.
8. Menos de 30 pessoas = sem veredito; menos de 7 dias = "parcial", com data e hora.
9. PostHog: `versao_app` é código de build (corte provisório `mxsexwod`), não "1.0.9". Teste → pago só na RevenueCat.

## 3. Lições recentes (LICOES.md)
- 18/12: loja mudou e a casa seguiu dois dias achando que não → versão se prova no relatório de vendas, não no plano.
- 18/12: três mudanças na mesma build → listar o que a leitura não vai poder dizer.
- 20/12: "~9%" de dois dias virou manchete → parcial com data.
- 17/12: número do plano semanal usado como geral → plano e faixa de dias sempre.
- 10/12: promessa sem leitor achada no código: acerto, repetir.

## 4. Novidades que mudam o trabalho (NOVIDADES.md)
- **14/12 · Apple Group Purchases vem LIGADA por padrão** [OF]: conferir Purchase Options no App Store Connect; recomendação "No" até os donos decidirem (D-20261221-professor-2).
- Festas: revisão da Apple pode demorar; o que não é urgente fica pra janeiro.
- Prazos: idade Apple **12/01/2027** · trader Play **01/02** · memória e código no Play **15/02/2027** (R8 desligado).
- Retenção no cancelamento (Play 19/11, Apple 04/11): proposta única, Léo/Davi decide.

## 5. Tela que cobra
Nome e duração · o que libera · valor cobrado em destaque (o equivalente por mês nunca maior) · renovação e como cancelar · restaurar · Termos e Privacidade · sair visível. Depois da compra, um passo só até configurar a moto.

## 6. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 onboarding · §3 paywall · §4 retenção · §5 experimentos · §6 medição · §7 lojas · §8 rotina.
- `aulas/2026-11-27-paywall-pago-direto.md` · tela que cobra, exigências das lojas.
- `aulas/2026-12-04-teste-ao-pago-e-cobranca-recusada.md` · 4 saídas do teste, carência.
- `aulas/2026-12-11-ativacao-no-dia-0-do-teste.md` · "aha", cancelamento no D0–D1.
- `aulas/2026-12-21-plano-padrao-e-abandono-na-folha-da-loja.md` · anual × mensal, folha, teste 50/50.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `agencia/produto/propostas/`, `demandas/entregas/D-20261217-produto-1.md` (eventos), `D-20261219-produto-1.md` (consultas), privado `produto/MINHAMOTO-TRIALS.md`.
