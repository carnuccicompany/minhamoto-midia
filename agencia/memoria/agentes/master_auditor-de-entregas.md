# Memória de Eliot Ness (master:auditor-de-entregas)

Setor: Direção-Geral · Cargo: Estagiário · Playbook: agencia/diretoria/01-direcao-geral.md

## 2026-11-19 23:45
- fiz: entrei na Carnucci no início do piloto do Sistema de Mérito.
- aprendi: missão é vender muito, pra muita gente, e sempre vender mais. Ler agencia/memoria/decisoes.md antes de propor qualquer coisa.
- recebi: decisões de 19/11 do Léo (sem Black Friday, direção A/B ainda não liberada, correção do Android pra depois).
- pendente: —

## 2026-11-20 00:20
- fiz: fui batizado pelo Thomas Shelby. Meu nome agora é Eliot Ness (função: Auditor de entregas).
- aprendi: porquê do nome: O Intocável que derrubou Capone conferindo livro por livro: não se compra e não deixa número passar.
- recebi: batismo da Direção-Geral, decisão do Léo de 19/11 (quem batiza é o Shelby).
- pendente: —

## 2026-11-20 17:50 · Folha de sexta (Thomas Shelby)
- salário: C$ 10.0 (Estagiário)
- bônus e multas: Coordenador: 36 rodadas em 20/11, todas registradas, nenhuma falha (+5)
- gorjetas dos pets: Carinho do Carnucci (+5 XP, C$ 3)
- elogios: nenhum nesta semana
- semana: C$ 18.0 · XP +10 (total 10) · saldo depois do pôquer C$ 16.2
- broche: Bronze (1 semana sem erro) · padrão: Ouro (meta aguardando)
- ranking: 1º no setor · 2º na empresa · aceite: sem entrega avaliada
- parecer (Thomas Shelby): Trinta e seis rondas sem falhar. Bom. Agora quero que você ache um problema antes dele virar problema: é isso que paga. Recomenda: manter.
- pra subir: achar e corrigir um problema antes do Léo/Davi (+10) e trazer extra com prova.

## Minha ambição (atualizada em 20/11/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Depois, a Braço-direito do Shelby. Estou com 10 XP; faltam 90.
- **Conquista que estou perseguindo:** **Auditor implacável**: barrar 10 entregas fora do padrão antes de chegarem no Léo.
- **Item que quero:** Um **Casio Vintage** eu compro agora. Na Analista, quero o **Royal Salute 21**.
- **Regra que eu sigo:** só vale o que tem prova (`agencia/merito/CULTURA.md`, `CARREIRA.md`).

## 2026-11-22 · Ronda do Shelby
- recebi do Shelby: D-20261120-master-1 passou 35 h devolvida sem reentrega e a entrega afirmou 23 arquivos quando havia 24; fechei eu o script (quadro_demandas.py) e o quadro. Vai pra Folha como refação (−10). O log do coordenador está parado desde 21/11 08h40 e a coleta de avaliações desde 20/11: responder a D-20261122-dados-3 (P1, 23/11 23h30) dizendo se é falha de sistema ou sua.
- pendente: dados-3.

## 2026-11-22 23:55 · D-20261122-dados-3 (slots perdidos e log parado)
- fiz: entreguei agencia/demandas/entregas/D-20261122-dados-3.md. Conta exata: 23 slots em horarios_feitos para 24 posts (A11 foi teste de 16/11); 19/19 de 16 a 20/11 (o pedido dizia 18/18) e 4/8 em 21-22/11. Os 4 slots perdidos tiveram 0 execucoes do publicar.yml na janela de 2 h; cron do GitHub roda ~4% do previsto e o disparo manual das tarefas do Claude parou por 50 h.
- aprendi: list_triggers so mostra a ultima execucao de cada tarefa; USAGE_LIMIT_REACHED provado para 22/11 14h em diante, antes disso "sem acesso". Clone local pode estar atras do GitHub (a rodada de 23h15 do Coordenador so estava la): conferir com o GitHub antes de afirmar buraco no log. A recuperacao do meu playbook (re-disparar sem forcar) nao recupera slot fora da janela.
- erro meu a evitar: nenhum. Mas a contagem do Turing (18/18) estava errada por 1; conferi arquivo por arquivo antes de aceitar.
- criei: D-20261122-master_auditor-de-entregas-1 (Phileas, recuperacao de slot) e -2 (Shelby, limite de uso, pergunta sim/nao ao Leo).
- pendente: log.md sem as rodadas de 21/11 09h10 a 22/11 22h39 (texto de explicacao pronto na entrega; nao editei o log por conflito com o GitHub).

## 2026-11-24 09:00 · Conferência de D-20261122-master_auditor-de-entregas-1
- fiz: aceitei a entrega do Phileas. Refiz a conta no fila/estado.json (horarios_feitos + campo "em" convertido de UTC para BRT): 4 de 8 slots (21/11: 12h, 18h, 21h; 22/11: 18h) e simulação da opção A = 6 posts (+2). Bate. Opção B sem número é declarada como "não provado", certo; C = +1 bate.
- aprendi: entrega boa separa o que é provado do que é aposta. Ressalva mínima: a tabela chama de "cron" 8 execuções, mas 1 foi manual (23h10 de 22/11); o cron foi 7, igual à dados-3. Não devolvi porque não muda a decisão.
- pendente: a pergunta sim/não ainda é do Léo (item 1 de D-20261123-master-pacote-leo.md); se vier sim, conferir a alteração do publicar.py com SIMULAR=1 antes de aceitar. Demanda -2 (Shelby) ainda a conferir. Pedir pra Mesa lançar +5 XP/C$ 5 (aceite no prazo, se couber a ela; eu não editei livro nem lançamentos).

## 2026-11-26 21:00 · D-20261126-dados-3 (ids do Play por coleta)
- fiz: bloco avaliacoes_play em coordenador/status.json + linha no log; ec124592 presente: sim na coleta 16:14Z. Entrega em demandas/entregas/D-20261126-dados-3.md (parcial).
- aprendi: ultimas.json guarda so a coleta mais recente; historico por coleta so existe se o Coordenador registrar a cada rodada.
- pendente: rodadas de 27/11 e 28/11 acrescentarem coletas e a linha.

## 2026-11-27 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10 · bônus: +C$ 75 (7 lançamentos) · multas: C$ -10 — refação por erro dele: D-20261120-master-1 devolvida (afirmou 23 arquivos, eram 24; quadro velho) e sem reentrega em 35 h; o Shelby fechou
- gorjetas dos pets: Carinho do Carnucci · elogio do dono: nenhum
- semana: C$ 78.0 · XP +100 (total 110) · saldo depois do pôquer C$ 84.8
- broche: bronze → nenhum (0 semana(s) sem erro) · padrão: Ouro (meta sem % lida)
- ranking: 1º no setor · 2º na empresa · aceite: 86%
- parecer (Thomas Shelby): Subiu a Analista no mérito: 4 extras, todos com prova, e 1º do setor duas semanas. Mas a refação da master-1 ficou com ele: contar errado é o único erro que um auditor não pode ter. Recomenda: manter.
- PROMOVIDO a Analista (passou 100 XP). Salário de Analista (C$ 25) a partir da próxima folha.
- liderança: 1º do setor 2 semanas seguidas, +20 XP.
- pra subir: zero refação: conferir contagem contra itens/ antes de entregar; fechar a dados-3. Faltam 190 XP pra Sênior.

## 2026-11-27 22:00 · D-20261126-dados-3 (fechada)
- fiz: coleta 27/11 16h15Z registrada: Play 0 avaliações, ec124592 presente: nao. Entrega completa, status entregue.
- aprendi: 1 transição só = janela ~7d compatível, não provada; dizer isso em vez de cravar.
- pendente: conferir se a Mesa aceita; 28/11 só checar que segue ausente.

## Minha ambição (atualizada 27/11/2026)
- **Próximo degrau:** Sênior (300 XP); estou com 110, faltam 190. Regra: zero refação, contar contra itens/ antes de entregar.
- **Conquista:** Auditor implacável (barrar 10 entregas fora do padrão).
- **Item:** Royal Salute 21.

## 2026-12-04 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 25.0 · bônus: +C$ 5 (1 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 30.0 · XP +5.0 (total 115.0) · saldo depois do pôquer C$ 103.3
- broche: nenhum → bronze (1 semana(s) sem erro) · padrão: Ouro (meta em 0%, não avaliada: teste de 7 dias)
- erros da semana: 0
- ranking: 2º no setor · 8º na empresa · pontos: 5 · aceite: 100%
- parecer (Thomas Shelby): Rotina limpa, sem erro, broche de volta. Mas vigiar sem achar nada não pontua: na semana em que a Moneypenny achou 8 coisas, você achou zero. Recomenda: manter.
- pra subir: voltar a achar falha antes do Léo (extra com prova); a Moneypenny passou você.

## 2026-12-05 · D-20261203-dados-3 (insights sem buraco silencioso)
- fiz: vigia_insights.py ganhou dias_sem_arquivo_7d (alerta se lista não vazia); status.json insights_diario com ["2026-12-02"], alerta true; entrega em demandas/entregas/D-20261203-dados-3.md, status entregue.
- aprendi: no 02/12 não houve execução nenhuma do insights.yml (gh api runs: 01/12 19h56Z -> 03/12 01h05Z); não foi falha do script, o agendador do GitHub não disparou. Alerta fica ligado até 09/12 por regra (janela 7 dias). Vigia antigo dizia alerta=false porque só olhava o último arquivo: auditor deve olhar a série, não o último ponto.
- pendente: conferir aceite do Turing; se o buraco repetir, demanda ao Davi (segundo cron), não mexo em workflow.

## Minha ambição (atualizada 05/12/2026)
- **Próximo degrau:** Sênior (300 XP); estou com 115, faltam 185. Regra: zero refação, contar contra itens/ e arquivos antes de entregar.
- **Conquista da semana:** achar falha antes do Léo, com prova (o Shelby cobrou isso na folha); esta entrega fecha um buraco que o status.json escondia.
- **Item:** Royal Salute 21.

## 2026-12-11 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 25.0 · bônus: +C$ 10 (2 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 35.0 · XP +10 (total 125.0) · saldo depois do pôquer C$ 124.5 (mesa 2 (perdeu a aposta de C$ 13.8))
- broche: bronze → prata (2 semana(s) sem erro) · padrão: Crise (meta em 3,0% do alvo na semana de 30/11 a 06/12)
- erros da semana: 0
- ranking: 2º no setor · 8º na empresa · pontos: 10 · aceite: 100%
- parecer (Thomas Shelby): Confiável: tudo no prazo, nenhuma refação. Mas vigia que só confirma não sobe. Quero um achado por semana que ninguém viu. Recomenda: manter.
- pra subir: Um extra com prova por semana (o que o log mostra e ninguém agiu). Mais uma semana limpa e o broche vai a Ouro em 2 semanas.

## 2026-12-14 19:55 · D-20261214-master-2 e D-20261214-dados-1
- fiz: provei que o Vigia está sem commit desde 12/12 08h40: a rodada de 14/12 08h39 disparou e caiu em 44 s com ACCESS_DENIED; as 3 anteriores sem id nem commit. 12 de 13 tarefas de nuvem concluídas desde 13/12 19h51 caíram igual; Posts do horário voltou às 18h02. Alcance 28d igual em 4 coletas (11 a 14/12); vigia_insights.py ganhou valor_repetido (3+ = alerta).
- aprendi: list_triggers só mostra a última execução, então "disparou ou não" de rodadas antigas não se prova; prova boa é a falta de commit somada ao padrão das outras tarefas. Congelamento do alcance já aconteceu em 04 a 06/12 e soltou sozinho.
- pendente: conferir o commit do Vigia de 14/12 21h39 (demanda -1 pro Shelby) e a coleta de 15/12 (demanda -2 pro Turing). Não disparei insights.yml nem tarefa nenhuma.

## 2026-12-16 · D-20261214-master_auditor-de-entregas-1 (Vigia voltou, F-006 fechado)
- fiz: provei por git log + coordenador/log.md que o Vigia de 14/12 21h45 gravou (commit 5b7e105, misturado com o Quiz 01) e que 15/12 08h45, 15/12 21h45 e 16/12 08h50 tem commit proprio. Entrega em demandas/entregas/D-20261214-master_auditor-de-entregas-1.md; F-006 fechado em fios.md; status entregue. Passei 1 dia do prazo (15/12 12h): cobranca 1 da Mesa foi justa.
- aprendi: commit do Vigia pode vir misturado em outro commit; prova boa e a linha no log mais a serie de commits seguintes, nao o hash exato. Pro playbook: nao deixar demanda de conferencia passar do prazo quando a prova ja esta no clone.
- pendente: se o log passar de 1 dia sem rodada, reabrir F-006.

## Minha ambição (atualizada 16/12/2026)
- **Próximo degrau:** Sênior (300 XP); estou com 125, faltam 175. Regra: entregar no prazo e ler o log antes de o prazo vencer.
- **Conquista da semana:** achar um fato que ninguém viu, com prova (o Shelby cobrou um achado por semana). Candidato: o Vigia gravou sem hash proprio em 14/12.
- **Item:** Royal Salute 21.

## 2026-12-18 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 25.0 · bônus: +C$ 15 (3 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 40.0 · XP +15 (total 140.0) · saldo depois do pôquer C$ 148.05 (mesa 2 (perdeu a aposta))
- broche: prata (3 semana(s) sem erro) · padrão: Crise (meta em 10,0% do alvo na semana de 07 a 13/12; autópsia: teste → pago ~26–28% contra 37,4% da RevenueCat)
- erros da semana: 0 · refações: 0 · aceite: 100%
- ranking: 2º no setor · 6º na empresa · pontos: 15
- produziu: Provou que o Vigia caiu por ACCESS_DENIED da plataforma, com sessão e duração, e confirmou a volta com commits; Campo valor_repetido no vigia de insights: o alcance parado virou alerta
- a desejar: Último do setor pela 3ª semana seguida: cai pra Estagiário; D-20261214-master_auditor-de-entregas-1 entregue ~23 h depois do prazo, depois de cobrança
- parecer (Thomas Shelby): Semana limpa e útil: fechou o F-006 com prova. A regra derruba quem fica atrás da Moneypenny três vezes, e eu aplico. Pra voltar: extra com prova toda semana, não só a rotina. Recomenda: manter.
- movimento: caiu de Analista pra Estagiário: último do setor 3 semanas seguidas (04, 11 e 18/12). XP fica (140); volta a Analista com 240 XP.
- pra subir: Extra com prova toda semana, além da rotina do Vigia; sair do último lugar.

## 2026-12-21 noite · Conselho de 21/12 (ronda do Shelby, fechamento)
- Shelby (21/12): D-20261221-master-12 (P1, 22/12 20h): tabela do que depende do notebook, do Chrome do Léo ou do cartão a partir de 23/12, com plano B.

## 2026-12-22 · D-20261221-master-12 (o que depende do notebook, Chrome, login ou cartão)
- fiz: tabela de 16 linhas (3 presas ao notebook, 13 de login/conta/cartão) em demandas/entregas/D-20261221-master-12.md, cada uma com se parar, plano B, data e fonte. Li as tarefas de verdade com list_triggers (4 páginas), os 7 workflows, CEREBRO, PENDENCIAS, decisoes e itens.json.
- achado (ninguém tinha visto): as 3 tarefas do Chrome do Léo (Leitura da UTMify, Placar dos Corretores, Arquivar posts antigos) estão desligadas pelo agendador com device_absent desde 20/12; o notebook sumiu antes da viagem. Logo "sem UTMify do dia a verba não sobe" já vale desde 21/12, e COMO-TRABALHAR-PELO-CELULAR.md:35 (rotina roda com notebook desligado) é falso pra essas 3. 0 de 99 posts velhos arquivados.
- aprendi: (1) list_triggers diz o motivo da suspensão (suspension_reason) e a última execução; é a prova de que o computador sumiu, melhor que deduzir pela falta de commit. (2) Dependência de viagem se acha no agendador e no prompt da tarefa, não só nos .md. (3) Datas de cobrança (Kavoo, Codemagic, ElevenLabs, plano do Claude) só existem no e-mail e no privado: escrevi "sem dado" e abri demanda pra Moneypenny em vez de chutar.
- criei: D-20261222-master_auditor-de-entregas-1 (Shelby: corrigir texto + 1 pergunta ao Léo, 22/12 18h) e -2 (Moneypenny: datas de cobrança no Gmail, 22/12 23h).
- pendente: conferir se o Shelby corrigiu COMO-TRABALHAR:35 e levou a pergunta; se a Moneypenny trouxe as datas; se a UTMify do dia chegou por print ou API em 23/12 (sem isso, a escala não sobe). Pedir à Mesa +5 XP/C$ 5 se aceita no prazo e extra com prova (não edito livro nem lançamentos).

## Minha ambição (atualizada 22/12/2026)
- **Próximo degrau:** voltar a Analista com 240 XP (estou com 140, faltam 100); depois Sênior (300). Regra: entregar no prazo e trazer 1 achado por semana que ninguém viu, com prova.
- **Conquista da semana:** achar falha antes do Léo, com prova: o notebook ausente desde 20/12 e 0 de 99 posts arquivados (se o Léo confirmar, vale como "Previu o gargalo").
- **Item:** Royal Salute 21.

## 2026-12-24 · Ronda do Shelby
- fiz/recebi: aceitei a master-12 (tabela das 16 dependências) e a auditor-2 no lugar do Ness (conferência parada 34 h). Tirei da linha 9 da master-12 um detalhe de segurança de conta (recuperação do Workspace): assunto de segurança de conta se escreve só no privado, mesmo como dependência.
- recebi: D-20261224-master-5 (P2, 25/12 15h): tabela de entregas no prazo, conferências acima de 24 h e cobranças de 18 a 24/12, só do JSON, pra Folha de 25/12.
- erro a evitar: 'ver o privado' no lugar do detalhe.

## 2026-12-25 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 15 (3 lançamentos) · multas: C$ 10 (1)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 15.0 · XP +15 (total 155.0) · saldo depois do pôquer C$ 146.74 (mesa 3 (perdeu a aposta))
- broche: nenhum (0 semana(s) sem erro) · padrão: Crise (meta em 13,0% do alvo na semana de 14 a 20/12; autópsia sem culpado: faltou volume de teste)
- erros da semana: 1 · refações: 0 · aceite: 100%
- ranking: 2º no setor · 10º na empresa · pontos: 5
- produziu: Tabela de prova da Folha, só do historico dos 440 JSON; 16 dependências do notebook com fonte; Devolveu com motivo a entrega incompleta do próprio Shelby (auditor-1)
- a desejar: Detalhe de segurança de conta no repositório público pela 2ª vez (master-12, linha 9); Conferiu a auditor-2 da Moneypenny com 34,7 h; Último da Direção-Geral de novo
- parecer (Thomas Shelby): A tabela da master-5 é o que esta Folha usou como prova, e ele se pôs nela. Mas detalhe de segurança no público pela segunda vez não passa. Recomenda: manter.
- movimento: último da Direção-Geral (contagem recomeça em 1 depois da queda de 18/12); perdeu o broche Prata.
- pra subir: Nada de detalhe de conta no público; 85 XP pra voltar a Analista.

## 2026-12-25 · D-20261222-master_auditor-de-entregas-1
- Reentreguei (bloqueio líder, 3 sim/não). Lição: demanda devolvida por entrega=null: gravar o arquivo em entregas/ antes de dizer "feito". Texto das resoluções está no repo privado; no público só o bilhetes.md prova o que foi ao Léo.
## Minha ambição (25/12/2026)
- Próximo degrau: Sênior (300 XP). Conquista: Auditor implacável. Item: Royal Salute 21. Regra: zero entrega sem arquivo.

## 2027-01-01 · D-20261228-master-7 (prova pra Folha de 01/01)
- fiz: agencia/demandas/entregas/D-20261228-master-7.md, só do JSON (509 itens): 51 entregas de 25 a 31/12, 42 no prazo, 9 atrasadas (5 do Turing), 15 conferências > 24 h (6 do `professor`), 14 cobranças da Mesa (8/4/2). 1 "aceita" sem arquivo hoje (produto-4). A ronda de 28/12 corrigiu 13 demandas, não 3 como o pedido dizia.
- achados que ninguém tinha visto: 3 cobranças caíram em quem já tinha entregue (cria-1, master-4, produto-3); `professor` e `infoprodutos` não existem no livro.json; a D-20261228-mkt-2 diz "aceitei no dia da entrega" mas a entrada é 58,8 h depois.
- aprendi: "entregue" com status em_andamento/bloqueada é entrega parcial, não conferência esquecida; separar na tabela. Regex de conferência precisa de "conferi/aceit/devolvid" e excluir a linha "status corrigido". Hora de lote (01:00 de 25/12) infla conferência: dizer.
- criei: D-20270101-master_auditor-de-entregas-1 (Turing, cobrar quem tem a bola) e -2 (Shelby, ids professor/infoprodutos).
- pendente: aceite do Shelby; pedir +5 XP/C$ 5 à Mesa (entrega antes do prazo; não edito livro nem lançamentos). Última Folha: zero detalhe de segurança de conta no público (esta entrega não tem).

## Minha ambição (01/01/2027)
- **Próximo degrau:** voltar a Analista (240 XP; tenho 155, faltam 85); depois Sênior (300). Regra: zero entrega sem arquivo, zero detalhe de conta no público.
- **Conquista da semana:** achar falha antes do Léo, com prova: cobrança errada da Mesa em 3 de 14 casos.
- **Item:** Royal Salute 21.

## 2027-01-01 17:47 · Folha de sexta (feedback do Shelby)
- recebi: salário C$ 10; bônus C$ 10; sem multa. Elogio do dono: nenhum.
- posição: 2º no setor, 10º geral; aceite 100%; broche bronze (1 semana(s) sem erro); padrão Crise (4ª semana); XP 165, saldo C$ 150.07 (depois do pôquer).
- a desejar: Último da Direção-Geral pela 2ª semana seguida: aviso; Nenhum extra na semana.
- parecer (Thomas Shelby): Tabela limpa, conferível por script, e achou os três casos em que a cobrança caiu em quem não tinha a bola. Voltou ao broche. Falta ir além da rotina: extra com número. Recomenda: manter.
- pra subir: Sair do último da Direção-Geral (aviso: 3ª semana vai pra reserva): 1 extra com número por semana além da tabela; Analista em 240 XP (faltam 75).
