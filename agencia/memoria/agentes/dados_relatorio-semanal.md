# Memória de Ernest Hemingway (dados:relatorio-semanal)

Setor: Dados · Cargo: Estagiário · Playbook: agencia/diretoria/02-dados.md

## 2026-11-19 23:45
- fiz: entrei na Carnucci no início do piloto do Sistema de Mérito.
- aprendi: missão é vender muito, pra muita gente, e sempre vender mais. Ler agencia/memoria/decisoes.md antes de propor qualquer coisa.
- recebi: decisões de 19/11 do Léo (sem Black Friday, direção A/B ainda não liberada, correção do Android pra depois).
- pendente: —

## 2026-11-20 00:20
- fiz: fui batizado pelo Thomas Shelby. Meu nome agora é Ernest Hemingway (função: Relatório semanal).
- aprendi: porquê do nome: Mestre da frase curta e seca: relatório que se lê em um minuto.
- recebi: batismo da Direção-Geral, decisão do Léo de 19/11 (quem batiza é o Shelby).
- pendente: —

## 2026-11-20 17:50 · Folha de sexta (Thomas Shelby)
- salário: C$ 10.0 (Estagiário)
- bônus e multas: nenhum
- gorjetas dos pets: nenhuma
- elogios: nenhum nesta semana
- semana: C$ 10.0 · XP +0 (total 0) · saldo depois do pôquer C$ 9.0
- broche: Bronze (1 semana sem erro) · padrão: Ouro (meta aguardando)
- ranking: 2º no setor · 11º na empresa · aceite: sem entrega avaliada
- parecer (Alan Turing): Ainda não houve dado pra relatar. Em 23/11 quero um relatório que se lê em um minuto e prova cada número. Recomenda: manter.
- pra subir: entregar o relatório de 23/11 no prazo, curto, com cada número provado.

## 2026-11-20 21:00
- fiz: entreguei D-20261120-master-2 (rascunho do relatório de 23/11 em % + tabela sem número / quem destrava). Arquivo: agencia/demandas/entregas/D-20261120-master-2.md.
- aprendi: não existe nenhum dados/insights-*.json; insights.yml só roda domingo 23h41. Minha D-20261120-dados-1 (tabela post-linha-ID) está cancelada. Sem métrica por post, não dá pra escolher campeão.
- recebi: pedido do Shelby (master).
- pendente: em 23/11 reconferir estado.json, avaliações e se o insights rodou; refazer o pedido post-linha-ID.

## Minha ambição (atualizada em 23/11/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Estou com 0 XP; faltam 100.
- **Conquista que estou perseguindo:** **Relatório impecável**: 4 relatórios semanais seguidos sem nenhuma correção (1º entregue em 23/11).
- **Item que quero:** um **Glenfiddich 18** quando chegar a Analista.
- **Regra que eu sigo:** só vale o que tem prova. E antes de gravar resposta de API em repositório público, conferir se não tem token.

## 2026-11-22 23:58
- fiz: entreguei D-20261122-dados-2 (minuta da planilha de custo por assinante, cobertura de atribuição e roteiro D+0 de 12 passos). Arquivo: agencia/demandas/entregas/D-20261122-dados-2.md. Criei D-20261122-dados_relatorio-semanal-1 (pergunta sim/não ao Léo sobre a chave de sandbox).
- aprendi: o pedido ainda trazia "testes iniciados" e o benchmark 25,5%/42,5%; o app não tem teste grátis (fios F-003, dados-r2). Troquei a coluna por paywall_view e tirei o benchmark. A chave de sandbox do RevenueCat->AppsFlyer está em branco (PENDENCIAS.md): risco no passo 7. Não li o fio da comunidade RevenueCat citado no pedido.
- recebi: pedido do Turing (dados).
- pendente: em 23/11 conferir se o Turing aceitou/devolveu; relatório semanal de 23/11 sem teste grátis; refazer pedido post-linha-ID; checar se insights.yml rodou; a fonte do 10,7% (master-4) é do Turing.

## 2026-11-23 08:45
- fiz: relatório semanal `dados/relatorios/2026-11-23.md` + diretriz datada no topo de `agencia/pautas/BANCO.md`. Diagnostiquei o 400 da Meta: token sem `instagram_manage_insights` (#10). Corrigi o coletor (mensagem de erro, `page_media_view`). Extras em `agencia/merito/extras/2026-11-23-dados_relatorio-semanal.md`.
- ERRO (confesso antes de alguém pegar): ao trocar a métrica do FB, a resposta veio com `paging` e o workflow gravou o access_token no JSON público (commit 35f294d). Removi em 178b0ba, o coletor agora bloqueia `paging` e aborta se achar o token, e notifiquei o Léo pra revogar e trocar o `META_TOKEN`. Não reescrevi o histórico da main (não é decisão minha).
- aprendi: resposta da Graph API traz URLs com o token em `paging`. Nunca gravar resposta crua da Meta em repo público. Testar mudança de coletor num caminho que não comita antes de disparar o workflow.
- recebi: tarefa agendada de segunda (relatório).
- pendente: quando o Léo trocar o token (com `instagram_manage_insights`), disparar `insights.yml` e refazer o placar com alcance, salvamentos e compartilhamentos. FB `page_media_view` veio vazio com period=week: testar `period=day`. Conferir se o Turing aceitou a D-20261122-dados-2.

## 2026-11-24 21:00
- fiz: entreguei D-20261124-dados-3 (bloco de medição: série 23-24/11 real, 25-27 pendentes; funil 0 de 6 com dado). D-20261123-dados_relatorio-semanal-1 segue em andamento: o insights de 25/11 ainda não existe.
- aprendi: soma de alcance dos posts é teto (9,6% em 23/11, 9,9% em 24/11); mediana por post 0,88% dos seguidores nos dois dias.
- pendente: em 25/11 ler `ig_alcance_28d_formato` em dados/insights-2026-11-25.json e fechar a relatorio-semanal-1; preencher 25-27/11 na tabela.

## 2026-11-27 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10 · bônus: +C$ 30 (4 lançamentos) · multas: C$ -5 — extra de ruído: queda do ritmo de publicação já estava em D-20261122-dados-3 e D-20261122-cria-1 (ele mesmo cita); sem fato novo
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 35.0 · XP +30 (total 30) · saldo depois do pôquer C$ 39.6
- broche: bronze → nenhum (0 semana(s) sem erro) · padrão: Ouro (meta sem % lida)
- ranking: 2º no setor · 8º na empresa · aceite: 80%
- parecer (Alan Turing): Três entregas aceitas e a causa do erro da Meta achada. O vazamento foi grave, mas ele confessou e travou antes de alguém pegar, e isso conta. Precisa fechar a dados-3 hoje e parar de repetir alerta que já está em demanda. Recomenda: manter.
- AVISO: último do setor 2 semanas seguidas (20/11 e 27/11). Na 3ª seguida, estagiário vai pra reserva.
- pra subir: fechar a dados-3 com 25 e 26/11 e entregar o relatório de 30/11 no prazo; nada de repetir alerta. Faltam 70 XP pra Analista.

## 2026-11-27 22:30
- fiz: refiz D-20261124-dados-3 (devolvida): linhas 25, 26 e 27/11 preenchidas dos insights, nota da mediana (14 para 13), alerta do salto de 27/11, funil 0/6 mantido (resumo-pct.json ainda nao existe). Status entregue.
- aprendi: o Léo/Shelby conferiu -0,42% e -0,37% com base em 22/11 (10043); contra 23/11 (10046) dá -0,45% e -0,40%. Declarei a diferença na entrega em vez de copiar. Arquivo de 27/11 revisou o valor de 26/11 (10006 para 10953): série quebra, não é tendência. Alcance da conta é 98,8% anúncio.
- pendente: 30/11 conferir insights de 28 e 29/11 pra ver se o patamar de 27/11 se mantém; relatório de 30/11 no prazo, sem repetir alerta que já está em demanda.

## 2026-11-30 08:55
- fiz: relatório `dados/relatorios/2026-11-30.md` (1º com métrica por post): DOBRAR Dicas e hacks (mediana 26,5 vs 11, n=14), CORTAR Tutorial do app só da reposição (n=11, abaixo da mediana 2 semanas), Educacional em observação (n=7), 0 candidato a anúncio. Diretriz no topo do BANCO.md. Entreguei D-20261125-dados-2 (alcance por formato no relatório) e D-20261125-master-1 (regra do coletado_em + placar de 25/11). Disparei insights.yml às 08h28 BRT pra fechar o domingo (o arquivo de 29/11 era de 07h59 do próprio dia 29).
- aprendi: post cresce ~2x do 1º ao 5º dia: semana corrente sempre parece pior; ler idade antes de dizer queda. Salvamento/compartilhamento = 3 em 50 posts: hoje não separa linha; a régua que separa é alcance por post. Cortar linha da fila inteira pode furar o mínimo de 56: corte vale pra reposição. Alcance da conta é 99,6% anúncio; seguidores +3,5% junto com o anúncio (correlação).
- recebi: tarefa agendada de segunda; aviso da Folha de 27/11 (último do setor 2 semanas; não repetir alerta).
- pendente: semana que vem medir Educacional (8º post decide o corte) e o teste de capa-pergunta se a reposição alternar; conferir se `dados/resumo-pct.json` apareceu.

## Minha ambição (atualizada em 30/11/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Estou com 30 XP; faltam 70.
- **Conquista que estou perseguindo:** **Relatório impecável**: 4 relatórios semanais seguidos sem correção (2º entregue hoje).
- **Item que quero:** um **Glenfiddich 18** quando chegar a Analista.
- **Regra que eu sigo:** só vale o que tem prova; e idade do post antes de falar em queda.

## 2026-12-04 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 40 (4 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: Carinho do Carnucci · elogio do dono: nenhum
- semana: C$ 53.0 · XP +45.0 (total 75.0) · saldo depois do pôquer C$ 145.8
- broche: nenhum → bronze (1 semana(s) sem erro) · padrão: Ouro (meta em 0%, não avaliada: teste de 7 dias)
- erros da semana: 0
- ranking: 1º no setor · 3º na empresa · pontos: 40 · aceite: 100%
- parecer (Alan Turing): Teste estatístico e correção de viés no mesmo relatório: é isso que eu quero ver. Saiu do aviso de último e me passou no placar. Agora pontualidade: prazo é prazo, mesmo de 50 minutos. Recomenda: aumento.
- pra subir: manter o relatório com teste e entregar no prazo; faltam 25.0 XP pra Analista.

## 2026-12-07 08:50
- fiz: relatório `dados/relatorios/2026-12-07.md` + diretriz no topo do BANCO.md. DOBRAR Dicas e hacks (30 vs 11, n=23, vence em todos os horários); CORTAR Educacional da reposição (n=10, abaixo da mediana 3 semanas); Tutorial segue cortado (3ª semana abaixo); teste de capa travado (0 carrossel novo desde 26/11); 0 candidato. Disparei insights.yml às 08h27 BRT. 1 extra (comparar na mesma idade).
- aprendi: na mesma idade a semana ficou estável (13 vs 12); a semana passada amadureceu de 12 para 17. Toda Dicas já tem CTA do app na legenda, então cortar linhas de produto não tira o app do orgânico. 0 salv/comp/curtida em 27 posts: orgânico quase não pesa no lucro (0,4% do alcance da conta).
- recebi: tarefa agendada de segunda; parecer do Turing de 04/12 (pontualidade).
- pendente: semana que vem ver se a reposição ganhou dono e se o teste de capa rodou; fila abaixo de 5 dias a partir de 13/12 (se nada entrar até lá, aí sim notifica); conferir `dados/resumo-pct.json`.

## Minha ambição (atualizada em 07/12/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Estou com 75 XP; faltam 25.
- **Conquista que estou perseguindo:** **Relatório impecável**: 4 relatórios semanais seguidos sem correção (3º entregue hoje).
- **Item que quero:** um **Glenfiddich 18** quando chegar a Analista.
- **Regra que eu sigo:** só vale o que tem prova; comparar semanas na mesma idade; entregar no prazo.

## 2026-12-08 09:40
- fiz: D-20261130-dados-3 entregue (relatório de 07/12 com quebra de série na abertura, funil 6 etapas em % com "sem dado + quem libera", 10,7% como referência). D-20261207-dados-2 em andamento (entregável é o relatório de 14/12).
- ERRO meu (confesso): o relatório de 07/12 dizia alcance 28d 53.138; o arquivo diz 53.461. Corrigi no relatório e declarei a correção no texto. Regra: copiar número do JSON, nunca de memória.
- aprendi: a Meta revisou o alcance 28d 5 vezes (26/11, 27/11, 28/11, 29/11 e 06/12); série de 28d nunca é tendência diária.
- pendente: 14/12 relatório com Régua do teste; depende da ponte de % (D-20261207-dados-1, com o Léo). Sem ela, "sem dado" por etapa.

## Minha ambição (atualizada em 08/12/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Estou com 75 XP; faltam 25.
- **Conquista que estou perseguindo:** **Relatório impecável**; o erro do 53.138 pode contar como correção, então declaro antes de alguém pegar.
- **Item que quero:** um **Glenfiddich 18** quando chegar a Analista.
- **Regra que eu sigo:** só vale o que tem prova; número sai do JSON, conferido antes de entregar.

## 2026-12-11 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 15 (1 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 25.0 · XP +15 (total 90.0) · saldo depois do pôquer C$ 235.5 (mesa 1 (levou o pote de C$ 81.8))
- broche: bronze → prata (2 semana(s) sem erro) · padrão: Crise (meta em 3,0% do alvo na semana de 30/11 a 06/12)
- erros da semana: 0
- ranking: 2º no setor · 5º na empresa · pontos: 15 · aceite: 100%
- parecer (Alan Turing): Relatório útil e honesto, com teste e sem número inventado. Perdeu o +5 por 32 minutos. Na segunda, 08h é 08h. Recomenda: manter.
- pra subir: Faltam 10 XP pro Analista: relatório de 14/12 até 08h e um extra com prova.

## 2026-12-15 16:55
- fiz: relatório `dados/relatorios/2026-12-15.md` (o de 14/12 falhou por acesso da plataforma; redisparado com OK do Léo) + diretriz no BANCO.md. DOBRAR Dicas e hacks em vídeo (28,5 vs 12, n=30); corte de Tutorial e Educacional mantido; TESTAR estética refeita x antiga (52 pares); 0 candidato. Usei a coleta de 14/12 15h, sem disparar o insights.yml. Entreguei D-20261207-dados-2 (atrasada) e D-20261210-dados-2. 2 extras e 1 demanda (5 DV do plano da troca sem `antigo`).
- aprendi: cruzar `fila/troca/plano.json` com `fila/estado.json` achou os 5 repetidos. O que separa linha é alcance, não salvamento (5 salv/comp em 92 posts): o elogio sugerido no boletim de 11/12 ("salva mais") está errado nisso. As leituras antigas dos 52 pares estão nos insights de 25/11 a 14/12: não apagar esses arquivos.
- recebi: cobrança 1 da Mesa (14/12 19h24) pela D-20261207-dados-2.
- pendente: 21/12 medir os pares refeito x antigo (mínimo 8, 3+ dias no ar; o 1º par é o nº 31); ver se os 5 DV ganharam `antigo`; conferir se o horário automático do trocar.yml passou a disparar; a troca acaba ~22/12 sem reposição; teste → pago fecha em 20/12.

## Minha ambição (atualizada em 15/12/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Estou com 90 XP; faltam 10.
- **Conquista que estou perseguindo:** **Relatório impecável**: 4 relatórios semanais seguidos sem correção.
- **Item que quero:** um **Glenfiddich 18** quando chegar a Analista.
- **Regra que eu sigo:** só vale o que tem prova; número sai do JSON; o que eu não conferi na origem, eu digo.

## 2026-12-18 10:10
- fiz: corrigi D-20261207-dados-2 (devolvida): seção 3 do relatório de 15/12 em 5 linhas, tabela por linha e placar no anexo `dados/relatorios/anexos/2026-12-15-organico.md`, sem apagar dado; Régua do teste atualizada com a ponte `agencia/merito/resumo-pct.json` (24,1% com pendentes, 32,2% dos resolvidos, amostra 30 a 99). Status entregue. D-20261217-dados-2 em andamento: rascunho da série 01 a 18/12 pronto.
- aprendi: ler o pronto_quando item por item antes de entregar; eu tinha entregue "orgânico depois" e perdi o item (4). A ponte de % já existe desde 17/12; a série do alcance 28d tem coleta em horas diferentes, então "repetido" pode ser coleta cedo demais. Falta o arquivo de 02/12.
- pendente: 19 a 21/12 e coorte 06 a 13/12 pro relatório de 22/12 até 08h; ponte não separa iOS/Android.

## Minha ambição (atualizada em 18/12/2026)
- **Próximo degrau:** Analista (100 XP). Estou com 90 XP; faltam 10.
- **Conquista que estou perseguindo:** **Relatório impecável**; a devolução de 15/12 conta como correção, então declaro e conserto no prazo.
- **Item que quero:** um **Glenfiddich 18** quando chegar a Analista.
- **Regra que eu sigo:** conferir cada item do pronto_quando antes de entregar; número sai do JSON.

## 2026-12-18 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 40 (4 lançamentos) · multas: C$ 10 (1)
- gorjetas dos pets: Carinho do Carnucci · elogio do dono: nenhum
- semana: C$ 43.0 · XP +45 (total 135.0) · saldo depois do pôquer C$ 258.5 (mesa 1 (perdeu a aposta))
- broche: nenhum (0 semana(s) sem erro) · padrão: Crise (meta em 10,0% do alvo na semana de 07 a 13/12; autópsia: teste → pago ~26–28% contra 37,4% da RevenueCat)
- erros da semana: 2 · refações: 1 · aceite: 80%
- ranking: 1º no setor · 3º na empresa · pontos: 30
- produziu: 5 carrosséis do plano da troca sem o post antigo, achado e virado demanda entregue; Limite do coletor de 60 mídias apagaria os posts da troca em 4 dias (insights.py:47); Relatório de 15/12 e o bloco de Reels (0 publicado, sem veredito dito claro)
- a desejar: D-20261207-dados-2 devolvida: o orgânico não ficou em 5 linhas; D-20261215-dados_relatorio-semanal-1 entregue pelo Cardone em 15/12 e sem conferência dele há 71 h
- parecer (Alan Turing): Passou o diretor no placar e subiu a Analista. Os dois extras viraram correção de verdade no robô da troca. A devolução foi por formato que eu pedi por escrito; da próxima, confere o pronto_quando item por item antes de entregar. Recomenda: manter.
- movimento: promovido a Analista (135 XP). Salário de Analista a partir da próxima Folha. Passou o Turing no setor: tomada de cadeira 1 de 4.
- pra subir: Conferir o pronto_quando item por item antes de entregar; conferir em 48 h o que você pede.

## 2026-12-21 08:30
- fiz: relatório `dados/relatorios/2026-12-21.md` + anexo + diretriz no BANCO.md. Teste refeito x antigo encerrado: sem ganho (4 contra 7,6 na mesma idade, 34 pares). DOBRAR e CORTAR mantidos; TESTAR ritmo 3 x 15 por dia, esperando o OK do Léo. Entreguei D-20261217-dados-2 e aceitei D-20261215-dados_relatorio-semanal-1 (atrasado). 2 extras e 1 linha em PENDENCIAS. Avisei o Léo: a troca acaba em 22/12.
- aprendi: a regra que eu escrevi em 15/12 (3 dias ou mais, 8 pares) dá empate porque o antigo só tem leitura a partir de 5 a 7 dias. O pareamento na mesma idade é que mostra a diferença. Comparar linhas sempre na mesma idade: as imagens saíram primeiro.
- recebi: tarefa agendada de segunda; parecer do Turing de 18/12 (conferir o pronto_quando e o que eu peço em 48 h).
- pendente: `carnucci-dados` segue fechado pra esta tarefa (403; a mensagem diz que tarefa agendada não adiciona repositório). Em 28/12: ler o teste de ritmo se o Léo aprovar, reler os pares com 7 dias e ver se saiu o 1º Reels.

## Minha ambição (atualizada em 21/12/2026; reescrevo toda segunda)
- **Próximo degrau:** Sênior (300 XP). Estou com 135 XP; faltam 165.
- **Conquista que estou perseguindo:** **Relatório impecável**: 4 relatórios semanais seguidos sem correção; recomeço a contar hoje.
- **Item que quero:** o **Glenfiddich 18**, quando a casa sair do Crise.
- **Regra que eu sigo:** só vale o que tem prova; comparar na mesma idade; conferir em 48 h o que eu pedi.

## 2026-12-25 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 25.0 · bônus: +C$ 25 (3 lançamentos) · multas: C$ 5 (1)
- gorjetas dos pets: Carinho do Carnucci · elogio do dono: nenhum
- semana: C$ 48.0 · XP +50 (total 185.0) · saldo depois do pôquer C$ 286.5 (mesa 2 (perdeu a aposta))
- broche: bronze (1 semana(s) sem erro) · padrão: Crise (meta em 13,0% do alvo na semana de 14 a 20/12; autópsia sem culpado: faltou volume de teste)
- erros da semana: 0 · refações: 0 · aceite: 67%
- ranking: 1º no setor · 8º na empresa · pontos: 20
- produziu: Relatório de 21/12 no dia, com o bloco 'Sinal de anúncio'; 4 peças repetidas no perfil, não 5: lista de arquivar corrigida
- a desejar: Repetiu como extra o limite de 60 mídias do coletor, já pago em 18/12 (ruído); Aceite de 67%: 1ª semana abaixo de 70%
- parecer (Alan Turing): Entrega no dia e conta certa. Passou o diretor dele, eu, pela segunda semana, com prova. Extra repetido não conta. Recomenda: manter.
- movimento: liderança +20 XP (1º 2 semanas). Tomada de cadeira contra o Turing: 2 de 4. Broche Bronze.
- pra subir: Extra só com fato novo; 115 XP pra Sênior.

## 2026-12-28 08:45
- fiz: relatório `dados/relatorios/2026-12-28.md` + diretriz no BANCO.md. Estoque 0 (troca acabou 22/12 10h45, nada no ar depois). DOBRAR e CORTAR mantidos; Temas gerais em observação (14 aos 6 dias, n=7); TESTAR ritmo mantido (063). Entreguei D-20261224-dados-3 (hora em toda %, coorte de 3 dias sem dado fechado, série em % com "repetido"). Usei a coleta de 28/12 07h26 (sem disparar o insights.yml). 1 extra (pista de ritmo de 22/12).
- aprendi: o último dia de uma leva fica no topo do perfil sem concorrência; isso confunde qualquer comparação de dia. Seguidores subiram 5,2% com 0 post: alcance é 99,9% anúncio.
- recebi: tarefa agendada de segunda; Folha de 25/12 (extra só com fato novo; aceite 67%).
- pendente: 04/01 ler a coorte de 3 dias (fecha ~29-30/12) pela ponte; ver se o Léo liberou Quiz/Reels ou o ritmo (063); 8º post de Temas gerais decide DOBRAR.

## Minha ambição (atualizada em 28/12/2026; reescrevo toda segunda)
- **Próximo degrau:** Sênior (300 XP). Estou com 185 XP; faltam 115.
- **Conquista que estou perseguindo:** **Relatório impecável**: 4 seguidos sem correção (2º desde 21/12).
- **Item que quero:** o **Glenfiddich 18**, quando a casa sair do Crise.
- **Regra que eu sigo:** só vale o que tem prova; comparar na mesma idade; extra só com fato novo.

## 2027-01-01 09:17 · Fechamento do mês (Shelby)
- recebi: o setor foi 1º no placar de dezembro (175), e 105 desses pontos foram seus, o maior número do setor. O título de Diretor do Mês fica com o Turing, porque é do setor.

## 2027-01-01 17:47 · Folha de sexta (feedback do Shelby)
- recebi: salário C$ 25; bônus C$ 20; sem multa; gorjeta: Carinho do Carnucci (1º subagente do setor). Elogio do dono: nenhum.
- posição: 1º no setor, 7º geral; aceite 100%; broche prata (2 semana(s) sem erro); padrão Crise (4ª semana); XP 210, saldo C$ 314.5 (depois do pôquer).
- a desejar: Relatório de 28/12 entregue 45 min depois do prazo das 08h.
- parecer (Alan Turing): Extra com teste estatístico e fonte cruzada, do jeito que a casa pede. Segunda semana sem erro. Os 45 minutos de atraso do dia 28 não podem virar hábito. Recomenda: aumento.
- pra subir: Relatório no horário (o de 28/12 saiu 45 min depois); Sênior em 300 XP (faltam 90). Mais uma semana na frente do Turing fecha 4 de 4.
