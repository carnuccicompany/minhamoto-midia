# CÉREBRO DA CARNUCCI: o mapa de tudo

> **Toda conversa (chat ou Claude Code) e todo agente começa por aqui.** Este arquivo diz onde está cada assunto e qual é o estado atual. Criado em 30/11/2026 a pedido do Léo: "todas as conversas saberem de tudo, pra isso virar uma empresa completa".
> Repositório público: aqui só vai % e texto. Número absoluto (gasto, venda, receita, assinante) fica no repositório privado `carnucci-dados`.

## 1. Estado atual (atualizado pelo Arquivista toda noite e por qualquer conversa que mudar algo)
| Assunto | Estado em uma linha | Onde está o detalhe |
|---|---|---|
| **MinhaMoto: tráfego** | 10 campanhas de ganchos (G01–G10, IC = clique na loja) e 9 cópias no ar desde 28/11; CA MinhaMoto sem saldo de propósito em 30/11 (voltar a lembrar do saldo a partir de 01/12). Métrica principal: teste iniciado (teste de 7 dias com cartão, Léo 30/11) por campanha; até 04/12 a régua é custo por teste iniciado, custo por assinante pago só a partir de 05/12. Cerca de 3 em 4 instalações dos anúncios vêm do Android. Divisão de trabalho (30/11): Claude sobe tudo pausado pelo conector oficial da Meta na conta da Ana Paula, Léo revisa e liga; nada de mexer em campanha pelo navegador. Pendente com o Léo: liberar "teste de 7 dias" na comunicação e 2º conjunto otimizando teste iniciado (DECISÃO 2 do Conselho, 02/12). | `carnucci-dados/desempenho/`, `agencia/diretoria/05-trafego.md`, `agencia/conselho/plano-semana-2026-11-30.md` |
| **MinhaMoto: app** | Código no 1.0.2 (último commit 25/11); o Play já mostra avaliações da 1.0.3, que não está no repositório (D-20261130-produto-2, pergunta ao Léo). Bug de entrada/login no Android é o assunto da semana (4 de 5 avaliações 1★ do Play); DECISÃO 1 do Conselho pede ao Davi log do login + eventos de funil (`paywall_view`) até 02/12. Vínculo AppsFlyer → RevenueCat no código desde 18/11 (entrou na 1.0.2). Só existe 1 evento de funil (cadastro). Código só pelo repo `minhamotooficial` (o `AGENTS.md` de lá manda). | `minhamotooficial/AGENTS.md`, `agencia/diretoria/06-produto.md`, `agencia/memoria/fios.md` (F-001, F-005) |
| **MinhaMoto: conteúdo orgânico** | Fila automática de carrosséis no ar (93% dos horários cumpridos na semana; dura até ~16/12); reposição só de "Dicas e hacks", "Tutorial do app" sai da reposição (relatório de 30/11). 99,6% do alcance de 28 dias é anúncio: orgânico não carrega a meta. | `agencia/DESIGN-MINHAMOTO.md`, `fila/`, `dados/relatorios/2026-11-30.md` |
| **Corretores** | Um produto só (K1, K2... são só nomes de criativos dele). Na semana, custo por venda acima do teto; os criativos K-3, K-5 e K-6 venderam bem mais barato que a média (1 dia de dado, pista). Decisão: fazer mais no estilo do K-6 (próximo: K7; nome por partes, ex. "K8 - Corretores - G03 B02 C01"). Conta sem saldo de propósito em 30/11. Cliente do Mapa Visual sem material desde 25/11, rascunho de resposta esperando o Léo (D-20261130-master-5). | `carnucci-dados/desempenho/`, `agencia/DESIGN-CORRETORES.md`, `agencia/diretoria/12-infoprodutos.md` |
| **Meta diária e motor de criativos** | Meta diária definida pelo Léo em 30/11 (valor e plano só no privado, `carnucci-dados/metas/`, rascunho aguardando OK). Motor: criar → ler cada parte (gancho, corpo, CTA) → variar vencedores e abrir família nova → escalar. Caminho técnico (usuário do sistema da BM no robô próprio) aguardando OK do Léo; nas 2 primeiras semanas toda verba e todo criativo passa pelo OK dele. | `agencia/memoria/decisoes.md` (30/11), `carnucci-dados/metas/` |
| **Diretoria de agentes** | Conselho de 30/11 rodou (7 diretores, plano da semana com 3 prioridades: custo por teste/assinante do dia 1, funil por plataforma, Corretores no teto + cliente atendido), mas sem acesso ao repositório privado (nenhum diretor leu número real). Mesa de Demandas: 63 abertas/bloqueadas, 35 sem movimento há mais de 2 dias. Teste de fogo da semana ainda não feito (remarcar). | `agencia/conselho/`, `agencia/demandas/`, `agencia/merito/` |
| **Conhecimento** | 30/11: playbook Hormozi completado, Sun Tzu (mentalidade da casa) e guia "Como usar o Claude"; treino do dia em dados-finanças, mercado e tráfego (aulas de LTV com pouca base, JTBD do motoqueiro e funil landing → loja). | `agencia/conhecimento/` (`HORMOZI.md`, `SUN-TZU.md`, `COMO-USAR-O-CLAUDE.md`, `areas/`) |
| **Dados e rastreamento** | Robô de coleta (RevenueCat, AppsFlyer, lojas, Meta, Kavoo) agendado 4x por dia, mas na prática rodou 2x por dia e **falhou em 30/11 de manhã** (push recusado por conflito): os números mais novos de `desempenho/` são de 29/11 19h14 e o diário de 29/11 não existe. Cadeia do teste iniciado conferida: Android e iPhone chegam na Meta em parte; diferença pro RevenueCat ainda aberta (NOTAS 30/11). | `carnucci-dados/README.md`, `carnucci-dados/status.json`, `carnucci-dados/desempenho/NOTAS.md` |
| **Contas e contingência** | Anúncios só pela conta da Ana Paula (Dolphin); perfil do Léo é a Matriz, não anuncia. Automação de campanha só pela via oficial da Meta (conector oficial ou API), ritmo calmo, verba ±20% por vez, todo criativo revisado, contingência pronta antes (BM/conta e pixel reserva); primeira semana só leitura. Tudo que precisar de login/clique do Léo fica aberto no Chrome antes de pedir. | `agencia/memoria/decisoes.md` (30/11) |
| **Gringa** | Norte: vender em dólar, euro e libra. App hoje só em PT-BR e cobra em BRL (Stark, código). Pesquisa de entrada (Portugal x EUA x Reino Unido) aberta, custo zero, prazo 03/12. | `agencia/demandas/` (D-20261126-master-2, D-20261130-mercado-1/-2) |

## 2. Onde fica cada tipo de informação
| Tipo | Arquivo |
|---|---|
| Decisão ou correção do Léo/Davi (vale a mais nova) | `agencia/memoria/decisoes.md` |
| Pendências abertas (nenhuma ponta solta) | `agencia/PENDENCIAS.md` |
| Trabalho entre agentes, com prazo e dono | `agencia/demandas/itens/` |
| Função e cobrança de cada diretor | `agencia/diretoria/NN-*.md` |
| Regras de conteúdo por produto | `agencia/DESIGN-MINHAMOTO.md`, `agencia/DESIGN-CORRETORES.md` |
| Como o estúdio produz | `agencia/estudio/ESTUDIO.md` |
| Negócio (empresa, produto, cliente, concorrentes, marca, números em %) | `agencia/conhecimento/01..09` |
| Métodos estudados (livros, vídeos, Hormozi, Sun Tzu) | `agencia/conhecimento/HORMOZI.md`, `agencia/conhecimento/SUN-TZU.md`, `agencia/conhecimento/COMO-USAR-O-CLAUDE.md`, `agencia/conhecimento/estudos/` |
| Números absolutos e ranking de criativos | `carnucci-dados/desempenho/` (privado) |
| Erros que não podem se repetir | `agencia/estudio/ERROS-QUE-NAO-SE-REPETEM.md` |

## 3. Regra de atualização (vale pra toda conversa e todo agente)
1. **Mudou alguma coisa? Atualize na hora**, no arquivo certo da tabela acima, e dê push. Não espere pedir.
2. **Decisão nova do Léo ou do Davi** vai pro `decisoes.md` com data, e a linha do assunto na seção 1 deste arquivo é atualizada.
3. **Ideia que surgiu numa conversa** (oferta, criativo, produto) vai pro arquivo do assunto, marcada como ideia, com data e quem teve.
4. **Número** vai pro `carnucci-dados`, nunca pra cá.
5. **Toda noite o Arquivista** (tarefa agendada "MM: Arquivista", criada em 30/11, roda 22h47) confere o que mudou no dia, atualiza a seção 1 e avisa o Léo só se achar contradição ou ponta solta.

## Pontas soltas (Arquivista, 30/11)
> Substitui a lista da noite anterior. Precisa de decisão do Léo/Davi marcado com **[sócios]**.
1. **[sócios] Coleta de dados parada desde 29/11 19h14.** O robô falhou em 30/11 de manhã (push recusado porque havia commit manual no `carnucci-dados`) e não rodou mais; o workflow não faz `git pull --rebase` antes do push e só roda ~2 de 4 horários. Mudança no robô só com revisão do Claude e OK do Léo.
2. **Contradição: "app tem teste de 7 dias" (decisão do Léo 30/11) x arquivos que ainda dizem "paywall pago direto" e "zero grátis/teste/dias":** `conhecimento/02-produto.md` (fluxo do app), `conhecimento/areas/produto/NUCLEO.md` §5 e `LICOES.md`, proposta P-001 e a iniciativa "Preço no 1º segundo" da Disney (parte de "o app é pago direto"). Corrigir nos arquivos (trabalho dos agentes, não precisa dos sócios).
3. **[sócios] Contradição: a ficha do Estúdio (27/11) diz que a landing já fala "7 dias grátis", mas `decisoes.md` manda confirmar com o Léo antes de usar "grátis"/"7 dias".** Resolve com a DECISÃO 2 do Conselho (prazo 02/12).
4. **Contradição em `carnucci-dados/desempenho/NOTAS.md`:** a nota de 28/11 diz que as 9 cópias não fizeram nenhum IC, mas o diário de 28/11 mostra as cópias com a maior parte dos IC do dia. Conferir e corrigir a nota.
5. **[sócios] Cliente do Mapa Visual sem material desde 25/11:** rascunho de resposta esperando o Léo aprovar e enviar (D-20261130-master-5, 01/12 9h). E o "vencimento da Kavoo em 01/12" segue sem detalhe; a Kavoo está sem vendas registradas desde 24/11, o que trava a medição do plano da meta diária.
6. **[sócios] Versão 1.0.3 no Play que não está no repositório do app** (D-20261130-produto-2): só o Léo/Davi confirmam no Play Console.
7. **[sócios] Davi: login do Android + eventos de funil (DECISÃO 1, 02/12).** A pergunta B (evento de paywall) está parada há 6 reuniões (F-001).
8. **[sócios] Supabase Pro (resolução 2026-11-013) venceu em 30/11 sem decisão registrada;** recomendação do Conselho: manter enquanto houver tráfego pago.
9. **[sócios] Aguardando OK do Léo:** plano da meta diária, caminho técnico do motor (usuário do sistema da BM) e o padrão de nome do pago (D-20261123-trafego-1). Lembrete pedido por ele: saldo das duas contas a partir de 01/12.
10. **[sócios] Conselho rodou sem acesso ao `carnucci-dados`:** nenhum diretor leu número real em 30/11. Liberar o repositório privado nas tarefas do Conselho e dos diretores.
11. **Mesa de Demandas entupida:** 35 demandas abertas/bloqueadas sem movimento há mais de 2 dias (11 com o master esperando resposta dos sócios, 11 com o Dados, várias travadas pela falta da ponte em %). Várias de 22–23/11 ainda pedem "sem teste grátis" (D-20261122-produto-1, D-20261122-master-1/-2/-4): rever ou cancelar.
12. **`agencia/PENDENCIAS.md` desatualizado:** ainda diz SDK AppsFlyer "pausado" (já está no código desde 18/11 e na 1.0.2) e "revisar vídeos A1/B1" (F-004 fechado em 30/11).
