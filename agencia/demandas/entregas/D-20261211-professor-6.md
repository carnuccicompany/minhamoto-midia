# D-20261211-professor-6 · P-005: medir a ativação no dia 0 (entrega de 15/12, atrasada; prazo era 14/12 12h)
Página sim/não pro Davi: `agencia/produto/propostas/P-005-medir-ativacao-no-dia-0.html`.
- Código lido em `9bcdf16b` (ponta de `origin/fix/codigo-amigo`, 15/12, depois de `git fetch`; Android 1.0.8). Nada mexido.
- Evento `configuracao_concluida`: dispara em `src/components/configurar-fluxo.tsx:760` (gravação confirmada), só na primeira configuração (`:221`); tipo novo em `src/lib/funil.ts` (`EventoFunil`, ~`:44-46`). D0 = janela de 24 h no PostHog a partir de `compra_concluida` (`funil-assinatura.ts:74`); renovação desligada vem do RevenueCat (não é evento do app). `plataforma`/`versao_app` já vão em todo evento (`funil.ts:184`).
- Régua por coorte diária e plataforma: % configurou no D0, % renovação desligada D0–D1 e D2–D7, % pago no D+7, % reembolso. Linha de base: "sem dado" escrita onde não há; únicos números são ~1/3 (privado, citado) e 26% teste→pago (decisoes.md 15/12).
- Custo: pequeno (1 chamada + 1 linha), estimativa minha. Pergunta sim/não pro Davi com recomendação sim.
- Não abri: MINHAMOTO-TRIALS.md (sem acesso ao privado) nem a página da RevenueCat do 64% (citada da aula de 11/12, marcada como não reaberta na página).
- Causa do atraso: demanda passou pelas cobranças 1 e 2 sem eu pegar a rodada; assumo.
