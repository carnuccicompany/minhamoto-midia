# Aula 30/11/2026 · Jobs to be Done do motoqueiro com entrevistas e avaliações das lojas

Setor: Mercado (Greco, Sun Tzu). Professor-chefe. Por que agora: o MinhaMoto está rodando ganchos (G01–G10) e landing por modelo (CG 160). Gancho e página que vendem saem do **momento de aperto** do motoqueiro, na palavra dele. O FUNDAMENTOS §1 tinha a ideia; esta aula dá o método.

## 1. O que é
- A pessoa não compra um app, ela "contrata" algo pra fazer um progresso numa situação. **Contexto × resultado desejado = o trabalho** (Bob Moesta, citado na Intercom).
- Persona diz **quem** é; o trabalho diz **que progresso** a pessoa busca naquela situação (jobstobedone.org/learn).
- Toda troca começa num **momento de aperto** ("isso não está funcionando, preciso fazer algo"). Saídas: troca, continua procurando, ou não faz nada — o concorrente mais comum é "não fazer nada" (jobstobedone.org, The Struggling Moment).

## 2. As 4 forças
- **Empurrão:** a dor da situação atual (ex.: esqueci a troca de óleo, levei multa de licenciamento).
- **Puxão:** a atração da solução nova ("tudo num lugar só").
- **Ansiedade:** medo do novo (vai dar trabalho cadastrar? vou pagar e não usar?).
- **Hábito:** o conforto do jeito atual (caderno, memória, a oficina avisa).
- Regra: a troca só acontece quando empurrão + puxão vencem ansiedade + hábito (jobstobedone.org/learn). **Anúncio que só fala de puxão perde pra quem também derruba a ansiedade.**

## 3. Entrevista de troca (como o top 1% faz)
- Entrevistar quem **trocou há 30–90 dias** (e quem quase trocou e desistiu); nunca o cliente fã antigo — "não há energia numa compra de hábito" (Moesta).
- 45–90 min, de trás pra frente como documentarista: "quando você pensou nisso pela primeira vez?", "o que aconteceu depois?", onde estava, com quem. Linha do tempo: primeiro pensamento → procura passiva → um evento → procura ativa → outro evento → decisão → compra (jobstobedone.org, Switch Interview).
- Não perguntar "quais foram as forças"; elas aparecem quando se pergunta o que aconteceu. Fato, não opinião. Anotar **as frases exatas** — viram anúncio e página.
- Padrões aparecem em **5 a 8 entrevistas** por trabalho (jobstobedone.org); "10 entrevistas valem mil questionários" (Moesta, Intercom 2016).
- Distinguir **grande contratação** (a compra) da **pequena contratação** (o uso de cada dia): o valor real nasce no uso; o onboarding liga as duas (Intercom).
- Pra cancelamento e "pagante que não usa": perguntar "por que você ainda não cancelou?" (Intercom).

## 4. Mineração de avaliações (escala sem entrevista)
- RevenueCat (Daphne Tideman, 02/10/2025): definir o objetivo antes ("mineração sem objetivo é perda de tempo"); separar estrela de sentimento (há 5★ com reclamação); segmentar por loja e versão; tirar dado pessoal antes de jogar num LLM; com menos de 5 mil avaliações, leitura direta + LLM resolve; ferramenta de NLP só com 5 mil+ ou 100+ por mês. https://www.revenuecat.com/blog/growth/review-mining-for-subscription-apps
- Também vale: avaliação de **concorrente** (com cautela), comentários, Reddit/grupos, perguntas de busca, conversas de suporte.
- **Etiquetas JTBD por avaliação (método da casa, a partir de jobstobedone.org e RevenueCat):** situação/gatilho · empurrão · puxão · ansiedade · hábito · "de onde veio / pra onde foi" (caderno, planilha, outro app, oficina) · frase exata · tipo do trabalho (funcional / emocional / social) · analgésico ou vitamina.
- Analgésico x vitamina (RevenueCat, 21/01/2025): analgésico = uso frequente, mais engajamento, LTV maior; vitamina = uso raro, LTV menor. Funcional pede assinatura; emocional (tranquilidade) também paga bem. https://www.revenuecat.com/blog/growth/what-drives-users-to-pay-jobs-to-be-done

## 5. Como escrever o trabalho
- História de trabalho: **"Quando eu [situação], quero [motivação], pra [resultado]."** Sem a solução dentro (thoughtbot).
- Cavar palavra vaga ("fácil", "prático") até virar ação concreta (Moesta).
- Exemplos-modelo do motoqueiro (hipóteses, validar com avaliação/entrevista antes de usar como fato):
  - "Quando passo dos 1.000 km sem lembrar da última troca de óleo, quero saber na hora o que está vencendo, pra não estragar o motor."
  - "Quando vou vender a moto, quero mostrar o histórico de revisões, pra conseguir um preço melhor."
  - "Quando chega janeiro, quero saber quanto e quando pago IPVA e licenciamento, pra não levar multa nem ter a moto apreendida."
  - "Quando rodo o dia todo de entrega (Mottu/aplicativo), quero controlar gasto e manutenção, pra a moto não parar e eu não perder dia de trabalho."

## 6. Erros comuns
- Segmentar por idade/renda em vez de situação.
- Colocar a nossa palavra na boca do cliente (pergunta que induz).
- Generalizar além da fonte (lição da casa: "Honda sem app nas populares", D-20261124-master-1).
- Tratar 3 avaliações como padrão: escrever "3 de 40", e só chamar de padrão com repetição.
- Ignorar o concorrente "não fazer nada" / caderno.

## 7. Como aplicamos aqui (regras práticas)
1. **Banco de trabalhos do motoqueiro**: cada avaliação (nossa e de concorrentes) lida pelo Sun Tzu ganha as etiquetas da §4, com link, loja, data e nota; frases exatas guardadas (sem nome de usuário).
2. Cada gancho e cada landing por modelo nasce de **um trabalho + um empurrão + a frase exata**, e derruba **uma ansiedade** (ex.: "escolhe a moto numa lista, sem digitar" — fato provado pelo Produto em 24/11).
3. Pauta ou anúncio cita o trabalho com a fonte (link da avaliação). Sem fonte, é hipótese e vai marcado.
4. Pedir ao Produto/Lojas, quando houver base, 5–8 entrevistas de troca com assinantes de 30–90 dias (só com OK do Léo/Davi pra contato com cliente).
5. Radar semanal ganha uma linha: "trabalho/força novo visto esta semana" com prova.
6. Prioridade: trabalhos **analgésicos e frequentes** (manutenção, gasto do entregador) antes de vitaminas (status, comunidade).

## Fontes
- jobstobedone.org (Moesta e Spiek): Switch Interview https://jobstobedone.org/switch-interview/ · Learn https://jobstobedone.org/learn/ · The Struggling Moment https://jobstobedone.org/the-struggling-moment/ (lidos 30/11/2026)
- Intercom, Bob Moesta on JTBD (12/05/2016) https://www.intercom.com/blog/podcasts/podcast-bob-moesta-on-jobs-to-be-done/
- thoughtbot, JTBD (job stories) https://thoughtbot.com/playbook/validation/jtbd
- Dovetail, Jobs to be done (15/04/2026) https://dovetail.com/research/jobs-to-be-done/
- RevenueCat, review mining (02/10/2025) e JTBD/what drives users to pay (21/01/2025), links acima.
