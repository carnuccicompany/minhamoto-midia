# CÉREBRO DA CARNUCCI: o mapa de tudo

> **Toda conversa (chat ou Claude Code) e todo agente começa por aqui.** Este arquivo diz onde está cada assunto e qual é o estado atual. Criado em 30/11/2026 a pedido do Léo: "todas as conversas saberem de tudo, pra isso virar uma empresa completa".
> Repositório público: aqui só vai % e texto. Número absoluto (gasto, venda, receita, assinante) fica no repositório privado `carnucci-dados`.

## 1. Estado atual (atualizado pelo Arquivista toda noite e por qualquer conversa que mudar algo)
| Assunto | Estado em uma linha | Onde está o detalhe |
|---|---|---|
| **MinhaMoto: tráfego** | 10 campanhas de ganchos (G01–G10) e 9 cópias no ar desde 28/11; CA MinhaMoto sem saldo (Léo segurou de propósito enquanto resolvem problema de cliente). Gargalo: instalação → cartão cadastrado. Métrica principal: teste iniciado (teste de 7 dias com cartão, decisão do Léo de 30/11) por campanha; o primeiro pagante dos anúncios de 28/11 só pode aparecer a partir de 05/12. | `carnucci-dados/desempenho/`, `agencia/diretoria/05-trafego.md` |
| **MinhaMoto: app** | Versão 1.0.2 no código; o Play já mostra avaliações da 1.0.3, que não está no repositório (D-20261130-produto-2, pergunta ao Léo); bugs de login/sincronização no Android em avaliações 1★; vínculo AppsFlyer → RevenueCat (setAppsflyerID) já está no código desde 18/11, entrou na 1.0.2. Código só pelo repo `minhamotooficial` (o `AGENTS.md` de lá manda). | `minhamotooficial/AGENTS.md`, `agencia/diretoria/06-produto.md` |
| **MinhaMoto: conteúdo orgânico** | Fila automática de carrosséis; régua de design no DESIGN. | `agencia/DESIGN-MINHAMOTO.md`, `fila/`, `agencia/estudio/` |
| **Corretores** | Um produto só (os K1–K6 são só nomes de criativos dele); K-3, K-5 e K-6 vendem mais barato; decisão: fazer mais no estilo do K-6 (próximo: K7). CA 01 sem saldo em 30/11 (Léo coloca à mão). | `carnucci-dados/desempenho/`, `agencia/DESIGN-CORRETORES.md`, `agencia/diretoria/12-infoprodutos.md` |
| **Diretoria de agentes** | Conselho, Mérito, Mesa de Demandas e Folha rodando; teste de fogo da semana ainda não feito (remarcar). | `agencia/diretoria/`, `agencia/merito/`, `agencia/demandas/` |
| **Conhecimento** | Playbook Hormozi v1 (30/11); aprendizado com vídeos começando. | `agencia/conhecimento/` (inclui `HORMOZI.md` e `estudos/`), `agencia/estudio/APRENDIZADO-VIDEOS.md` |
| **Dados e rastreamento** | Robôs coletam RevenueCat, AppsFlyer, App Store, Google Play, Meta e Kavoo 4x por dia. | `carnucci-dados/README.md`, `carnucci-dados/resumo/` |
| **Contas e contingência** | Anúncios só pela conta da Ana Paula (Dolphin); perfil do Léo é a Matriz, não anuncia. | `agencia/memoria/decisoes.md` |
| **Gringa** | Norte: vender em dólar, euro e libra. Demanda aberta sobre onde o MinhaMoto entra primeiro. | `agencia/demandas/` |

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
