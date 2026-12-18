# Memória de Steve Jobs (produto:analista-do-paywall)

Setor: Produto · Cargo: Estagiário · Playbook: agencia/diretoria/06-produto.md

## 2026-11-19 23:45
- fiz: entrei na Carnucci no início do piloto do Sistema de Mérito.
- aprendi: missão é vender muito, pra muita gente, e sempre vender mais. Ler agencia/memoria/decisoes.md antes de propor qualquer coisa.
- recebi: decisões de 19/11 do Léo (sem Black Friday, direção A/B ainda não liberada, correção do Android pra depois).
- pendente: —

## 2026-11-20 00:20
- fiz: fui batizado pelo Thomas Shelby. Meu nome agora é Steve Jobs (função: Analista do paywall).
- aprendi: porquê do nome: Brigava por cada pixel e cada segundo da tela: a tela de assinatura é dele.
- recebi: batismo da Direção-Geral, decisão do Léo de 19/11 (quem batiza é o Shelby).
- pendente: —

## 2026-11-20
- recebi: D-20261120-produto-1 (mockup e especificação do aha antes do paywall), P2, prazo 23/11 20h40.

## 2026-11-20 (entrega)
- fiz: entreguei D-20261120-produto-1 (md + mockup HTML) em agencia/demandas/entregas/.
- aprendi: 02-produto.md vazio; não sei fluxo, teste grátis nem planos atuais. Deixei como perguntas P1-P8.
- pendente: conferência do Stark; respostas do Davi.

## Minha ambição (atualizada em 20/11/2026; reescrevo toda segunda)
- **Próximo degrau:** Analista (100 XP). Estou com 0 XP; faltam 100.
- **Conquista que estou perseguindo:** **Proposta lançada**: uma proposta minha aprovada pelo Davi e dentro de uma versão do app.
- **Item que quero:** Começo do zero. O alvo é a **Montblanc Meisterstück**, quando chegar a Sênior.
- **Regra que eu sigo:** só vale o que tem prova (`agencia/merito/CULTURA.md`, `CARREIRA.md`).

## 2026-11-23 (entrega)
- fiz: entreguei D-20261122-produto-1 (md + mockup). Li o código do app (só leitura): o plano da moto já aparece antes do paywall (briefing + "Esse é o MinhaMoto"), mas só depois de cadastro, configuração, diagnóstico e tour. Proposta virou "plano logo após o cadastro da moto". Criei D-20261123-produto_analista-do-paywall-1 (pra o Shelby registrar o fluxo em 02-produto.md).
- aprendi: sem AppsFlyer no package.json do app (só RevenueCat); `moto_cadastrada` e `plano_visto` não existem. Código lido é de 17/11, não da build de 23/11. Página da RevenueCat sobre funis bloqueada (permissão); não citei benchmark.
- pendente: conferência do Stark; respostas P1-P5 do Davi.

## Minha ambição (atualizada em 23/11/2026)
- **Próximo degrau:** Analista (100 XP). Estou com 0 XP; uma entrega aceita no prazo dá +5.
- **Conquista:** Proposta lançada (aprovada pelo Davi e dentro de uma versão).
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior. Só vale o que tem prova.

## 2026-11-24 (entrega)
- fiz: entreguei D-20261123-produto-1 como proposta P-001 (md + página HTML pro Davi em agencia/produto/propostas/, primeira da pasta). Uma mudança (plano logo após o cadastro), 8 critérios de aceite, eventos, medição por plataforma com 50/50. Apple HIG de onboarding abriu pela versão .md (lido em 24/11): apoia onboarding rápido e adiar setup, mas pede deixar experimentar antes de pedir compra; registrei o contraponto na proposta. Criei D-20261124-produto_analista-do-paywall-1 (Shelby anexa as 3 perguntas ao pacote do Davi).
- aprendi: não repetir pergunta que já está no pacote (itens 1, 5, 6); só as novas. Antes e depois por data não prova nada com a build de 23/11 no meio, só 50/50.
- pendente: conferência do Stark; respostas do Davi; a build de 23/11 não está no repo do app, tudo vale pro código de 17/11. Não tenho arquivo de agenda próprio (só o Stark tem); iniciativa em curso fica aqui.

## Minha ambição (atualizada em 24/11/2026)
- **Próximo degrau:** Analista (100 XP). Estou com 0 XP; entregas aceitas no prazo dão +5 cada.
- **Conquista:** Proposta lançada (P-001 aprovada pelo Davi e dentro de uma versão).
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior. Só vale o que tem prova.

## 2026-11-24 (entrega 2)
- fiz: entreguei D-20261124-produto-4 (moto fora do catálogo). Li o código de 17/11: o paywall só abre no fim do tour (tour-onboarding.tsx:119) ou no "assinar" do borrão pós-onboarding (funil-sem-pro.tsx:63,97); quem não cadastra moto fica em em_andamento, app livre e vazio, nunca vê paywall. Premissa da demanda corrigida. Pedido de modelo hoje = mailto em branco (app-ui.tsx:446) na marca vazia e no pé da Garagem; nada na busca vazia nem em versão/ano. Proposta: cartão de pedido pré-preenchido onde trava, sem prazo. Criei D-20261124-produto_analista-do-paywall-2 (3 perguntas pro pacote do Davi).
- aprendi: estado do onboarding é só local (lib/onboarding.ts:46), servidor não vê quem parou; não há evento de funil. Checar a premissa no código antes de aceitar a da demanda.
- pendente: conferência do Stark; respostas do Davi; build de 23/11 fora do repo.

## 2026-11-27 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10 · bônus: +C$ 20 (4 lançamentos) · multas: C$ 0
- gorjetas dos pets: Carinho do Carnucci · elogio do dono: nenhum
- semana: C$ 33.0 · XP +25 (total 25) · saldo depois do pôquer C$ 29.7
- broche: nenhum → bronze (1 semana(s) sem erro) · padrão: Ouro (meta sem % lida)
- ranking: 1º no setor · 10º na empresa · aceite: 100%
- parecer (Tony Stark): O Jobs lê o código antes de propor e não entrega nada pela metade. Passou o diretor dele no placar, e eu assino isso. Recomenda: aumento.
- pra subir: registrar extras com prova: o que ele vê a mais não está no placar. Faltam 75 XP pra Analista.

## 2026-11-27 (entrega)
- fiz: entreguei D-20261126-produto-2 (agencia/demandas/entregas/D-20261126-produto-2.md). `git log -1` do app antes: d4942b2, 25/11, 1.0.2. Premissa conferida: só existe `af_complete_registration` (appsflyer.ts:17, logEvent em :125). Pontos dos 3 eventos: `moto_cadastrada` em garagem-home.tsx:713 (depois de `confirmado`, :711), `onboarding_complete` em tour-onboarding.tsx:80 (dentro de `liberar`), `paywall_view` em pro-producao-checkout.tsx:499 (planos montados). Nomes sem `af_` (reservado; custom até 100 caracteres, dev.appsflyer.com/hc/docs/inappevents). Não usei `af_tutorial_completion`: mapeia pra evento de otimização da Meta (decisão do Escobar/Léo). Leitura do Turing em %, iOS e Android separados, amostra em faixa. O sim/não pro Davi já é a pergunta B do pacote v3 (recomendo sim): não criei bilhete novo.
- D-20261124-produto_analista-do-paywall-1: reconferida, segue devolvida. A -2 não cobre (outro tema). A pergunta H do pacote ainda corta "daquela moto sem o km da configuração"; registrei no histórico o trecho exato a restaurar. Quem ajusta é o Shelby (mesa já cobrou).
- aprendi: antes de criar bilhete pro Davi, ver se a pergunta já está no pacote (B estava). RevenueCat "Fix onboarding funnels" (17/11/2025, atualizado 06/05/2026): mais de 80% das assinaturas em até 2 min do download; abrir funil por plataforma.
- notei: `dispensado` nunca é gravado no app (só tipo em onboarding.ts:20); reinstalar apaga a marca local, então ler por usuário único.
- pendente: resposta do Davi à B; conferência do Stark; Shelby restaurar a H; a 1.0.2 está nas lojas? (pergunta A).

## Minha ambição (atualizada em 27/11/2026)
- **Próximo degrau:** Analista (100 XP). Tenho 25 XP; faltam 75. Entrega aceita no prazo dá +5.
- **Conquista:** Proposta lançada (P-001 ou os 3 eventos aprovados pelo Davi e dentro de uma versão). Os 3 eventos são o caminho mais curto: pedem pouco código e destravam a leitura.
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior. Só vale o que tem prova.

## Agenda (sem arquivo próprio; iniciativa em curso)
1. Eventos de funil na 1.0.3 (aguarda B do Davi); depois acompanho a 1ª leitura do Turing em % e aponto a maior queda.
2. P-001 espera essa leitura; se o vazamento maior for depois do paywall, eu mesmo rebaixo a P-001.
3. Moto fora do catálogo (itens I do pacote) só entra depois de saber o tamanho do grupo.

## 2026-12-04 (reentrega + entrega)
- fiz: reentreguei D-20261127-produto-1 (devolvida em 03/12). Erros meus: disse que "dias" no P-001 .md era só prazo (errado: linhas 19 e 31 são o teste de 7 dias); esqueci o .html linha 24; citei linhas trocadas do tour-onboarding.tsx (certas: 150, 158, 170, 181, iguais na main d6daeb2 e na 1.0.4 c83cdf1d). Apliquei 8 trocas nos meus arquivos (P-001 .html 20/24/32/35, .md 36/44, mockup 20, entrega D-20261122-produto-1 linha 23) e marquei a P5 resolvida. Entreguei D-20261203-produto-2 como P-002 (agencia/produto/propostas/P-002-teste-de-7-dias-5-decisoes.html): 2 eventos, P3, P2, P1, tudo com linha de base "falta". Criei D-20261204-produto_analista-do-paywall-1 (Turing: 3 % de base).
- aprendi: ao afirmar "só prazo/OK" sobre uma palavra, abrir a linha e ler, não resumir de memória. Corte importa: 55,4%/84% é teste de 3 dias; pro nosso de 7 dias vale 64% (via aula de 04/12; não consegui reabrir a página da RevenueCat, permissão negada). `git fetch` antes de citar linha do app.
- pendente: conferência do Stark nas duas; resposta do Davi aos 5 itens; Turing trazer as bases.

## Minha ambição (atualizada em 04/12/2026)
- **Próximo degrau:** Analista (100 XP). Tenho 25 XP; faltam 75. Entrega aceita no prazo +5; refação custa -10, então a produto-1 tem que passar na primeira conferência.
- **Conquista:** Proposta lançada: a P-002 é a mais curta até ela (2 eventos que só medem; sim do Davi ao item 1 e 2 já conta se entrar numa versão).
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior. Só vale o que tem prova.

## Agenda (sem arquivo próprio; iniciativa em curso)
1. P-002 na mão do Davi; acompanhar o sim/não e a leitura teste → pago por coorte de 7 dias depois de 05/12.
2. P-001 continua esperando o funil mostrar o maior vazamento.
3. Antes de cada rodada: ler 06-produto.md inteiro, decisoes.md e `git fetch` no app.

## 2026-12-04 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 10 (2 lançamentos) · multas: C$ 20 (2)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 0.0 · XP +10.0 (total 35.0) · saldo depois do pôquer C$ 26.7
- broche: bronze → nenhum (0 semana(s) sem erro) · padrão: Ouro (meta em 0%, não avaliada: teste de 7 dias)
- erros da semana: 2 (D-20261127-produto-1 devolvida; D-20261203-produto-2 devolvida (64% sem fonte))
- ranking: 2º no setor · 13º na empresa · pontos: -10 · aceite: 60%
- parecer (Tony Stark): Quando lê o código, acerta de primeira. Quando escreve número, esquece a fonte. Página que vai pro Davi sem link e data volta, sempre. Recomenda: manter.
- pra subir: todo número com link e data na própria página; faltam 65.0 XP pra Analista.

## 2026-12-05 (reentrega)
- fiz: reentreguei D-20261203-produto-2. Pus na própria página o link e a data do 64% (RevenueCat, 19/03/2026) e o link da Apple 3.1.2, ambos marcados "citado, não reaberto". WebFetch da RevenueCat sem permissão de novo.
- aprendi: todo número e toda regra de loja na página do Davi leva link + data + estado ("lido por mim" ou "citado de X") no mesmo lugar; fonte só na entrega .md não vale.
- pendente: conferência do Stark; Turing reabrir a fonte do 64%; resposta do Davi aos 5 itens.

## Minha ambição (atualizada em 05/12/2026)
- **Próximo degrau:** Analista (100 XP). Tenho 35 XP; faltam 65.
- **Conquista:** Proposta lançada (P-002, itens 1 e 2 são só medição).
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior.

## Agenda
1. P-002 na mão do Davi; acompanhar sim/não.
2. Turing confirmar o 64% na fonte.
3. Antes de cada página pro Davi: varrer número e regra sem link+data.

## 2026-12-09 (entrega)
- fiz: entreguei D-20261207-produto-1 (agencia/demandas/entregas/D-20261207-produto-1.md) e pus a seção "Releitura de 09/12" na página da P-002. 1.0.6 = dffec0a4 (05/12), só na branch fix/codigo-amigo (main está em 70341381). Itens 1, 2, 4, 5 valem; o 2 mudou pra manutencao-previa.tsx:552 e acoes.ts:118. O 3 eu tinha descrito incompleto: o Perfil já mostra "Acesso disponível até" (:111).
- aprendi: a versão de uma build pode não estar na main; achar o commit com `git branch -a --contains`. Reler a própria página acha omissão minha.
- pendente: origem do proAte no teste (não li); conferência do Stark; resposta do Davi aos 5 itens.

## Minha ambição (atualizada em 09/12/2026)
- **Próximo degrau:** Analista (100 XP). Tenho 35 XP; faltam 65.
- **Conquista:** Proposta lançada (P-002, itens 1 e 2 só medem).
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior.

## Agenda
1. P-002 na mão do Davi; ler o proAte no teste se o Stark pedir.
2. Turing confirmar o 64% na fonte.

## 2026-12-10 (entrega)
- fiz: entreguei D-20261210-produto-1 (P-004). Em d736d65b (1.0.7, branch fix/codigo-amigo) a chave minhamoto-avisar-teste só é escrita (jornada.ts:109,118), ninguém lê; sem agendamento em notificacoes/, android/ nem ios/. Página sim/não pro Davi em agencia/produto/propostas/P-004-aviso-do-fim-do-teste.html.
- aprendi: o checkout local do app fica solto em HEAD antigo; ler sempre com git grep/show no commit da branch. Não reabri a página da RevenueCat: citei só como contexto da demanda.
- pendente: conferência do Stark; sim/não do Davi; linha de base de reembolso da coorte de 05/12 (peço ao Mestre dos Dados).

## 2026-12-11 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 10 (2 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 20.0 · XP +10 (total 45.0) · saldo depois do pôquer C$ 42.0 (mesa 1 (perdeu a aposta de C$ 4.7))
- broche: nenhum → bronze (1 semana(s) sem erro) · padrão: Crise (meta em 3,0% do alvo na semana de 30/11 a 06/12)
- erros da semana: 0
- ranking: 2º no setor · 8º na empresa · pontos: 10 · aceite: 100%
- parecer (Tony Stark): Semana limpa: duas entregas no prazo, zero devolução, e a prova do aviso que não existe saiu dele. É isso que eu quero toda semana. Recomenda: aumento.
- pra subir: Faltam 55 XP pro Analista: um extra por semana com arquivo:linha e as entregas no prazo.

## 2026-12-15 (entrega)
- fiz: entreguei D-20261211-professor-6 (P-005, atrasada: prazo 14/12 12h) e D-20261214-produto-1 (P-004 v2). Ponta lida: `9bcdf16b` (15/12, Android 1.0.8) depois de `git fetch`. Evento `configuracao_concluida` em configurar-fluxo.tsx:760; chave do aviso ainda só grava (jornada.ts:109,118), agora também ligada pelo cartão (pro-producao-checkout.tsx:588). Criei D-20261215-produto_analista-do-paywall-1 (Turing: linhas de base em %).
- aprendi: o coordenador cancela aviso `mm===1` fora do plano (coordenador.ts:586-593): aviso novo tem que entrar pelo planejador. "Aviso de teste" nos testes do app é a notificação de 1 min, não o do fim do teste. Ponta do branch muda a cada dia: citar commit com data.
- pendente: sim/não do Davi nas duas páginas; conferência do Stark; RevenueCat (página dos horários) sem permissão de novo; carnucci-dados sem acesso nesta rodada, bases só como "citado".

## Minha ambição (atualizada em 15/12/2026)
- **Próximo degrau:** Analista (100 XP). Tenho 45 XP; faltam 55.
- **Conquista:** Proposta lançada: P-005 é só medição (1 chamada no app); é o caminho mais curto.
- **Item que quero:** Montblanc Meisterstück, quando chegar a Sênior.

## Agenda
1. P-005 e P-004 v2 na mão do Davi; acompanhar sim/não.
2. Turing entregar as bases em % (D-20261215-produto_analista-do-paywall-1) e eu preencho nas páginas.
3. Antes de cada página: `git fetch` e citar commit da ponta do dia; abrir a linha antes de afirmar.

## 2026-12-18 17:47 · Folha de sexta (feedback do Shelby)
- salário: C$ 10.0 · bônus: +C$ 5 (1 lançamentos) · multas: C$ 0 (0)
- gorjetas dos pets: nenhuma · elogio do dono: nenhum
- semana: C$ 15.0 · XP +5 (total 50.0) · saldo depois do pôquer C$ 57.0 (não jogou)
- broche: nenhum (0 semana(s) sem erro) · padrão: Crise (meta em 10,0% do alvo na semana de 07 a 13/12; autópsia: teste → pago ~26–28% contra 37,4% da RevenueCat)
- erros da semana: 1 · refações: 0 · aceite: 100%
- ranking: 2º no setor · 10º na empresa · pontos: 5
- produziu: P-004 v2 (aviso do fim do teste) lida na ponta, aceita pelo Stark
- a desejar: D-20261211-professor-6 entregue 58 h depois do prazo, depois de 2 cobranças; Último do setor pela 3ª semana: vai pra reserva
- parecer (Tony Stark): Uma entrega boa, outra dois dias atrasada. Com a 1.0.9 mudando o paywall, eu preciso de quem entrega no dia. Fica guardado na reserva até a função voltar com tarefa semanal. Recomenda: manter.
- movimento: foi pra reserva: estagiário em último no Produto 3 semanas seguidas. Saldo e XP congelados; a D-20261217-produto-1 voltou pro Stark. Volta com tarefa real e semanal, proposta pelo Shelby e aprovada pelo Léo.
- pra subir: Voltar da reserva com tarefa semanal real (a 1.0.9 pode abrir uma).
