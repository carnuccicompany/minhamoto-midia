# Produto · NÚCLEO (ler em TODA tarefa)

Para: Tony Stark (o Jobs está na reserva desde 18/12). Reescrito em 28/12/2026 pelo professor-chefe. Antes de propor: `grep -ril "<tema>" agencia/conhecimento/areas/produto/`. Antes de falar do app: `git fetch` + `git log origin/fix/codigo-amigo` no minhamotooficial (só leitura; ler com `git show`/`git grep` no commit remoto). App: Capacitor + RevenueCat.

## 1. Decisões e correções dos donos (nunca repetir)
- **25/12 (Léo): meta de MRR e retenção mês a mês são as métricas principais do MinhaMoto.** Mensal conta cheio; anual 1/12 por mês. Toda proposta diz o efeito esperado em MRR e no 2º mês, em %.
- **23/12:** "Active Trials" da RevenueCat fica inflado com a carência: nunca usar como nº de testes. O painel "Dinheiro a entrar" separa teste de cartão recusado.
- **1.0.9 (Davi, 17/12), nas lojas desde 18/12:** "Assinar" **cobra na hora**, abre no **anual**; só "3 dias grátis" abre o teste. O teste de 3 dias cobra nas duas lojas (conferido cliente a cliente em 23/12). "7 dias" em peça é promessa falsa; "3 dias" em público só com OK do Léo.
- **Quem cancela na folha da loja não vê oferta** (Davi, 15/12); desconto só ao fechar o cartão dos planos.
- **Preço:** "R$19,90", nunca "por mês" em anúncio/post/vídeo; App Store sem preço; nunca "vitalício". Preço e plano são do Léo/Davi. Só mensal e anual.
- **Paywall e app não se mexem** sem OK. Código é só leitura. Tudo sai do GitHub (telas em `agencia/designer/assets/telas-app/`). Repo público: só %.

## 2. As regras que mais mexem em venda
1. Toda proposta diz etapa (instalação → jornada → paywall → folha → teste/pago → **renovação do 2º mês**), linha de base, evento e amostra; sai como sim/não pro Davi, 1 variável, 50/50.
2. **Retenção (aula 28/12):** ler por **coorte do 1º pagamento**, mensal e anual separados, n e "parcial". Anual: o sinal precoce é **% com renovação desligada no 1º mês** (35% dos cancelamentos de anual do mercado acontecem aí). Turma de novembro em 67% no 2º mês (n < 30): pista, não prova.
3. **Cobrança recusada primeiro:** ~1/3 dos cancelamentos do Play são por cobrança (App Store ~14%); a mensagem da loja está desligada desde 16/11 (068, sim/não do Davi). É a alavanca de retenção mais barata.
4. **Teste de 3 dias decide no dia 0:** 55,4% dos cancelamentos de teste curto são no D0 (mercado). Ativar no D0 (moto configurada com o km de hoje) segura teste→pago **e** o 2º mês. Leitor: eventos "km atualizado" e "aviso de km aberto" (D-20261224-produto-3).
5. **Folha da loja (aula 21/12), Android:** confirmou ÷ iniciou 33,1% (mensal 7 dias, 06–17/12) × 27,2% (anual 3 dias, 18–24/12). Três mudanças juntas: não dá pra culpar uma. Não decidir plano pela taxa da folha; métrica = pagantes e entrada por 100 que viram o paywall.
6. **Coorte "fechada" = último início + dias de teste + carência**, com a conta escrita. A de 3 dias fecha ~29–30/12 (não 26/12).
7. Referência teste→pago 3 dias = 25,5% (todos os planos, RevenueCat); 7 dias fechou em 35,9% dos resolvidos. Todo número de mercado leva plano, faixa de dias e "mediana, não meta".
8. Menos de 30 pessoas = sem veredito; menos de 7 dias = "parcial", com data e hora. Suspeita de bug de cobrança se confere em cliente real antes de ir ao Davi.
9. Promessa ao usuário só com leitor no código e conferida no aparelho. PostHog: `versao_app` é código de build. Teste → pago só na RevenueCat.

## 3. Lições recentes (LICOES.md)
- 23→27/12: data de fechamento da coorte errada na própria entrega → escrever a conta.
- 25/12: argumento sem prova ("o mercado abre no mensal") fica fora da proposta (acerto do Stark).
- 25/12: conferência tardia repetida (58,5 h; 8 dias) → 24 h.
- 24/12: as 29 marcas "vale quando a 1.0.9 chegar" foram trocadas pelo Shelby → a marca é do dono.
- 18/12: três mudanças na mesma build → listar o que a leitura não vai poder dizer.

## 4. Novidades que mudam o trabalho (NOVIDADES.md)
- **14/12 Apple Group Purchases LIGADA por padrão** [OF]: conferir Purchase Options; recomendação "No" até os donos decidirem (D-20261221-professor-2).
- 23/12 Apple "Age assurance frameworks and updates" (só título): ler antes de 05/01; prazo de idade **12/01/2027**.
- Play: nada novo depois de 09/12; **15/02/2027** memória e código (R8 desligado); trader 01/02.
- Festas: revisão da Apple pode demorar; 1.0.10 bloqueada até a coorte de 3 dias fechar.

## 5. Tela que cobra
Nome e duração · o que libera · valor cobrado em destaque (o equivalente por mês nunca maior; hoje o cartão diz "depois R$9,99/mês" e a cobrança é o ano: lojas-3) · renovação e como cancelar · restaurar · Termos e Privacidade · sair visível. Depois da compra, um passo só até configurar a moto.

## 6. Índice da biblioteca
- `FUNDAMENTOS.md`: §1 funil · §2 onboarding · §3 paywall · §4 retenção · §5 experimentos · §6 medição · §7 lojas · §8 rotina.
- Aulas: `2026-11-27` paywall pago direto · `2026-12-04` teste ao pago e cobrança recusada · `2026-12-11` ativação no dia 0 · `2026-12-21` plano padrão e folha da loja · `2026-12-28` retenção mês a mês e MRR.
- `NOVIDADES.md` · `LICOES.md` · `FONTES.md`. Fora: `agencia/memoria/decisoes.md`, `agencia/produto/propostas/`, `demandas/entregas/D-20261217-produto-1.md` (eventos), `D-20261219-produto-1.md` (consultas), privado `produto/MINHAMOTO-TRIALS.md` e `dados/revenuecat_testes/`.
