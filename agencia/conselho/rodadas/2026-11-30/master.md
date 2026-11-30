# Thomas Shelby (Direção-Geral e Jurídico) · fechamento do Conselho · 30/11/2026

Base: 7 r1 e 3 r2 de 30/11, `decisoes.md` (até 30/11), `fios.md`, plano da semana de 30/11, fechamento de 27/11, 183 demandas, entregas, painéis e memórias. **O `carnucci-dados` (privado) não abriu nesta sessão, e a ponte `dados/resumo-pct.json` ainda não existe (7 dias depois da especificação aceita): não há funil abaixo do cadastro nem custo por assinante.** Nada de R$ nem número absoluto de assinante. Quadro regenerado: 39 abertas ou em andamento, 17 entregues, 74 aceitas, 2 atrasadas (cobrança 1: Jobs e Disney), 22 bloqueadas pro líder. Todos os JSON de demanda validam; `vigia_segredos.py`: nenhum segredo. **Nada grave que não possa esperar até as 9h** (dois itens com relógio de 01/12 estão na seção 7).

## A. Ronda: o que corrigi e quem acionei

**Corrigi (alcance do repositório), 1 linha cada**
- **"Sem teste grátis" virou "TEM teste de 7 dias com cartão" (Léo, 30/11)** em `02-produto.md`, `06-historico.md`, `08-regras.md`, `conhecimento/README.md`, `00-SISTEMA-OPERACIONAL.md`, `06-produto.md`, `ESTRUTURA-ENXUTA.md`, `DESIGN-MINHAMOTO.md`, os NUCLEO de dados, direção-geral, lojas, mercado, produto e tráfego, FUNDAMENTOS e aula de produto, as LICOES de 6 áreas, `PENDENCIAS.md`, `estudio/motores/venda_mm_r1.py` (só comentário) e a agenda do Stark. Regra mantida em todos: "grátis", "teste" e "7 dias" em comunicação ao público só com OK do Léo (nem afirmar nem negar até lá). Riscado, não apagado.
- **`avaliacoes/guia.md`:** ganhou a regra (resposta pública sem "grátis/teste/7 dias" sem OK; dúvida de cobrança vai pro cancelamento pela loja e pro Léo). O guia não dizia "sem teste"; o que estava errado eram os prints e o NUCLEO do Bezos.
- **`CEREBRO.md`:** "Versão 1.0.2" ganhou a pista da 1.0.3 do Play (que não está no repositório) e a nota de que o 1º pagante dos anúncios de 28/11 só aparece a partir de 05/12.
- **`estudio/produtos/minhamoto.md`:** saiu "degrau 100/semana, alvo 700" (número absoluto de assinantes em repositório público); só no privado.
- **`D-20261130-leo-2`:** prazo null trocado por 03/12 (P2 = 72 h), só pra pendência não sumir do quadro.
- **Plano da semana de 30/11 (meu):** dizia "sem teste grátis" e "explicar testes ativos num app sem teste grátis"; corrigido com nota de rodapé. A meta de 5% a 15% da semana é hipótese e só se mede em 07/12.
- **`D-20261130-master-1` e `-master-2` (minhas):** a régua de 04/12 era "custo por assinante pago", impossível com teste de 7 dias (os testes de 28/11 vencem em 05/12). Até 04/12 vale custo por **teste iniciado**; pago entra de 05/12. Item 2 da master-2 (explicar "testes ativos") trocado.
- **Canceladas com motivo:** `D-20261130-lojas-3` (duplica a leo-2; o Léo adiou as respostas às 16h38 hoje, não se pergunta de novo), `D-20261130-mkt-3` (pedia o e-mail do cliente ao Léo, mas a Moneypenny já tem a mensagem e o rascunho desde 25/11), `D-20261127-professor-1` (premissa "sem teste" caiu; "nunca por mês" já está em decisoes.md de 24/11).
- **`D-20261130-master-3`:** a meta "K7 dentro do teto até 04/12" não é medível (roteiro 03/12, produção só com OK); K7 é lido na semana de 07/12.
- **`fios.md`:** F-004 e F-006 fechados; F-005 e F-008 reescritos. Quadro regenerado.
- **Contradição da Disney (r2):** a variável do par ("teste de 7 dias com cartão" × preço) usa "7 dias", e ela mesma diz que "7 dias" não entra em roteiro até o OK. Resolvido: roteiro de trabalho interno pode ter a frase, marcado "aguardando OK do Léo"; nada produzido.

**Acionei (demanda de correção ou estratégica, diretor em cópia)**
- **Moneypenny** `D-20261130-master-5` (P1, 01/12 9h, cc Cardone): confirmar o rascunho de resposta ao cliente do Mapa Visual (sem entrega desde 25/11) e o que é o "Kavoo vence 01/12" das pendências dela. O Cardone não vê Gmail nem Kavoo; a pergunta ao Léo era desnecessária.
- **Escobar** `D-20261130-master-6` (estratégica 1, P1, 02/12 20h, cc Turing, Disney, Stark): regra de decisão da leitura de 03/12 escrita antes do dado (se X, fazemos Y), pra ninguém ler o 1º dado por narrativa.
- **Stark** `D-20261130-master-7` (estratégica 2, P2, 05/12 18h, cc Turing, Disney): jornada do teste de 7 dias (dia 0 ao 7, lida no código) e 3 propostas de sim/não pro Davi pra proteger o teste → pago. Só proposta.

**Conferência das correções anteriores**
- **Fechadas:** D-20261126-master-1 (Turing, aceita), D-20261126-cria-3 (Fogg, aceita; 18h cumprido desde 27/11), D-20261126-dados-3 (Ness, entregue com "ids do Play" provando a janela de 7 dias; a Mesa aceita), pacote do Davi v3 (9 perguntas, entrou no plano de 30/11).
- **Seguem abertas e são minhas:** a ponte de % do QG (arquivo ainda inexistente, 7 dias) e o transporte do pacote do Davi. Mesma repetição de 27/11: vai pra Folha.
- **Repetiu:** Fogg, extra de 30/11 18h ("8ª seguida" de `create_trigger` sem aprovação, solução já dada em 24/11 e 27/11). Sem fato novo = ruído (−5, Folha de 04/12). Disney: 3 demandas vencidas por culpa dela (trafego-5, trafego-2, lojas-2); ela assumiu na r2 com prazo 01/12 12h e 18h; se falhar, cobrança 2 e multa de 04/12.

## 1. Gargalo do funil
**App (assinantes pagos novos): entre a instalação e o paywall no Android, e no dia 7 do teste.** O que há de número (todo em %, só leitura): ~3 em 4 instalações dos anúncios são Android; ~9 em 10 instaladores cadastram (AppsFlyer, 1 dia de dado, 28/11); a meta de pagantes novos está em 0% (23 a 29/11 e 30/11 em 0,0%). O Play tem 4 de 5 1★ de "não conecta depois do login" e o Stark provou no código só o que é fato: o CAPTCHA falha fechado e, em erro, o botão fica travado sem mensagem; que seja a causa é **hipótese** (falta log do Davi). Sem `paywall_view` ninguém separa "não chegou ao paywall" de "viu e não pagou". Há também um efeito de relógio que o plano ignorava: com teste de 7 dias, o 0% de pagante é **esperado até 05/12**. O que dá pra ler agora é cadastro e teste iniciado, por plataforma. Se Android entregar menos da metade do iOS, corrigir login vale mais que trocar criativo (Turing, Greco, Bezos e Stark concordam nisso, cada um por um caminho).
**Infoprodutos (Corretores): criativo cansado, sem prova ainda do remédio.** Custo por venda ~35% acima do teto em 27/11 e ROAS abaixo de 1; em 28/11 K-2 a K-6 ficaram ~40% abaixo do teto com 1 dia (pista, não prova). Sem série diária por criativo (ponte), sem reembolso e sem a meta semanal. Um fato novo atrapalha: um cliente pago aguarda o material desde 25/11 (master-5).

## 2. Quem supera algum diretor (tomada de cadeira)
Ninguém. A regra pede 4 semanas seguidas com prova e o piloto tem 2 Folhas. Em observação, sem comparação ainda: **Sun Tzu** (melhor nota da Folha de 27/11, extras com fonte, radar em dia; 1 semana acima), **Ted Lasso** (coletas e rascunhos com o guia, ninguém lhe deve), **Jobs** (4 propostas aceitas de primeira, mas a produto-1 está vencida) e **Hemingway** (aceite 80%, "relatório impecável" em 2 de 4). Nenhum diretor está atrás de subagente com prova. Se Moneypenny e Hemingway fecharem 04/12 em último pela 3ª semana, vão pra reserva, como a Folha de 27/11 avisou.

## 3. Fios parados há 3 reuniões (20, 22, 23, 24, 26 e 30/11)
- **F-001, parte B (eventos de funil `paywall_view` etc., Davi):** 6 reuniões sem resposta. Entra na DECISÃO 1.
- **F-005 (login Android):** 6 reuniões; agora tem causa provável e dono (Stark). DECISÃO 1.
- **Fechados hoje:** F-004 (superado: campanhas refeitas em 27/11), F-006 (executores: 3 dias de 4 de 4).
- **Andando:** F-002 (estável), F-008 (no ar; 1ª leitura útil 03/12 = teste iniciado).

## 4. Demandas em cobrança 3
**Nenhuma.** Cobrança 1: `D-20261127-produto-1` (Jobs, venceu 18h) e `D-20261127-trafego-2` (Disney, venceu 18h). Quem está devendo:
- **Disney:** trafego-5 (hoje 20h, sem entrega), trafego-2, lojas-2 (prometida 30/11; prazo novo dela 01/12 18h).
- **Jobs:** produto-1 (entrega amanhã, ele disse).
- **Turing:** trafego-3 (20h de hoje, "sem dado + quem libera"), trafego-1 de 26/11 e de 27/11 (bloqueadas pela ponte do QG, sem culpa dele).
- **QG:** a ponte de % (trava mkt-1, lojas-3, produto-5, trafego-1/-2, dados-1 e mercado-3 antiga).
- **Davi:** pergunta B, versão nas lojas, log de login; **Léo:** respostas às avaliações (adiadas por ele hoje), 1.0.3, Kavoo e garantia.
- **Cardone:** item 1 da master-3 (23h de hoje) passa à master-5; item 2 vence 04/12.
- **Eu:** ponte de % e transporte do pacote do Davi (Folha de 04/12, já anotado).

## 5. Iniciativas: o que aprovo e o que corto
| Iniciativa | Veredito | Por quê |
|---|---|---|
| Turing: "Onde o instalador morre" | **Aprovo, prioridade 1 dos dados** | É o teste que decide se o próximo esforço é login ou criativo. Régua escrita: Android abaixo da metade do iOS confirma. Inclui teste iniciado como etapa. |
| Stark: "Android entra" | **Aprovo como proposta pro Davi (DECISÃO 1)** | Mata se iOS e Android chegarem ao paywall na mesma %. Não vira "o login é a causa" antes do log. |
| Escobar: "Teste iniciado como régua de volume" | **Aprovo a medição; o 2º conjunto vai ao Léo (DECISÃO 2)** | O "~50 por semana" é hipótese do Escobar (a Meta não publica mínimo). Nada de verba nova; conta sem saldo hoje, de propósito. |
| Disney: "Preço no 1º segundo" (reescrita) | **Aprovo só como 3 pares de roteiro em texto, até 03/12 21h** | Uma variável por par; medida teste iniciado por instalação, por plataforma; roteiro interno marcado "aguardando OK" até a DECISÃO 2. Sem produção. |
| Cardone: "Dobrar o K-6 com uma variável só" | **Aprovo o roteiro do K7 (texto)** | Boa regra: 1 variável, garantia de 30 dias já com parecer meu. Corte: a meta de "100% do teto até 04/12" (inviável); leitura do K7 na semana de 07/12. Produção só com OK peça a peça do Léo. |
| Bezos: página iOS pelo ângulo do anúncio | **Mantenho, morre em 07/12 sem base** | Depende de tela da build, arte do Léo e link dividido. Print 1 sem preço, "grátis", "teste" e "dias" até a DECISÃO 2. |
| Greco: mapa de entrada gringo | **Aprovo, só pesquisa, zero verba (03/12)** | Fato novo do Stark: o app é só PT-BR e compra em BRL (código); entrar em Portugal ou EUA exige tradução e moeda (trabalho do Davi). O mapa diz "entra ou não" com esse custo. Portugal primeiro como ordem de pesquisa: sim. |
| Pedidos de agente da reserva ou novo | **Nego** | Ninguém trouxe tarefa real e semanal. |

## 6. Perguntas dos diretores pro Léo que valem a pena (3, repetidas juntas)
Descartadas, e por quê: **A1/B1 no ar? e texto dos G01–G10 em arquivo público** (Disney): é do Escobar (cria-1), e texto de anúncio pode ficar no repositório; **"teste iniciado, qual evento é esse"** (Disney) e **testes ativos do RevenueCat** (Turing): respondidas por decisoes.md de 30/11; **respostas às avaliações e OK fixo pro Ted** (Bezos): o Léo adiou hoje 16h38 (leo-2); **Biblioteca de Anúncios** (Greco): segue bloqueada, não vale pergunta antes do 1º dado; **app em inglês ou PT-PT** (Greco): o Stark respondeu no código (só PT-BR); **log de login e CAPTCHA** (Stark): vai na DECISÃO 1, ao Davi; **teto por teste iniciado** (Escobar): é conta do Turing depois do 1º dado, não pergunta.

**PERGUNTA 1 · A 1.0.3 existe no Play (e a 1.0.2 no iOS)? Que data, e é build de quem?**
- Resposta curta olhando Play Console e App Store Connect. O repositório do app termina na 1.0.2 (25/11) e o Play já traz avaliações da 1.0.3. Sem isso a leitura por versão do Android é errada. (Stark, Turing, Bezos; D-20261130-produto-2.)

**PERGUNTA 2 · Corretores: a garantia de 30 dias é reembolso total pela Kavoo, e a Kavoo avisa a UTMify?**
- Sim/não, só você vê no checkout. Libera a palavra "reembolso" (hoje proibida) e o custo por venda líquido. Já foi pergunta em 24 e 26/11. (Cardone, Disney.)

**PERGUNTA 3 · O Events Manager do pixel novo mostra "Compra" e "Teste iniciado"? (um print ou sim/não)**
- Fecha o 6º portão do Turing com prova de quem vê a tela, e diz ao Escobar se teste iniciado chega na Meta como evento para otimizar. (Turing, Escobar.)

## 7. Com relógio, vai pelo QG hoje e não espera o bilhete
- **Cliente do Mapa Visual sem material desde 25/11:** o rascunho existe no Gmail da Moneypenny; falta o Léo aprovar e enviar. Cuidado: produto pago sem entrega vira estorno. (master-5, 01/12 9h.)
- **"Kavoo vence 01/12"** (pendência da Moneypenny, detalhe só no privado): se for pagamento que tira a página de vendas dos Corretores do ar, é amanhã.
- **Resolução 2026-11-013 (Supabase Pro) vencia hoje 30/11:** recomendação do plano de 30/11 segue "manter" enquanto houver tráfego pago; se ninguém assinou, manter por padrão até o Davi dizer o contrário.
- **Lembrete que o Léo pediu pra 01/12:** voltar a falar do saldo das duas contas de anúncio (CA 01 Corretores e CA MinhaMoto). Hoje não se cobra.

## DECISÕES PRO LÉO E O DAVI

**DECISÃO 1 · Davi: login do Android e eventos de funil primeiro, antes de qualquer mexida em criativo (id sugerido 2026-11-020, P1)**
- **contexto:** ~3 em 4 instalações dos anúncios são Android, o Play está em 3,8 e 4 de 5 1★ dizem "não conecta depois do login". O código tem um CAPTCHA que falha fechado e deixa o botão travado sem mensagem. Sem `paywall_view` ninguém prova onde o instalador morre.
- **rec:** **Sim.** O Davi (1) olha o log de erro de login do Android (servidor e Turnstile no WebView, num celular de teste) e diz se achou causa; (2) só com causa provada sai correção em build nova; (3) depois, os 3 eventos do "Funil visível" (pergunta B). Nada muda no app sem o OK dele. Manter o Android no anúncio até 03/12 (resolução 2026-11-019) segue valendo; a leitura de 03/12 já separa iOS de Android.
- **custo:** algumas horas do Davi nesta semana; a correção, se houver, é uma build (decisão dele). Zero verba.
- **ganho:** se a causa for essa, o maior pedaço das instalações paga o anúncio e passa a ver o paywall; a nota do Play (meta 4,7+) e a conversão da página da loja melhoram junto.
- **o que destrava:** D-20261130-lojas-1 e produto-1 (Stark/Jobs), trafego-3, produto-2, a leitura por plataforma do Turing e a escolha entre "corrigir login" e "trocar criativo".
- **prazo:** 02/12 (antes da leitura de 03/12). **quem:** Davi, com o Léo vendo.

**DECISÃO 2 · Liberar "teste de 7 dias" na comunicação (anúncio, loja, roteiro) e um 2º conjunto otimizando teste iniciado (id sugerido 2026-11-021, P2)**
- **contexto:** o app tem teste de 7 dias com cartão desde 30/11, mas "grátis", "teste" e "7 dias" em comunicação ao público só com seu OK. A ficha do Estúdio diz que a landing já fala "7 dias grátis" (27/11). Hoje os 2 conjuntos otimizam IC (clique na loja); teste iniciado está mais perto do pago.
- **rec:** **Sim em duas partes.** (a) Anúncio e roteiro podem dizer "teste de 7 dias"; escrever junto que o cartão é cobrado ao fim, sem "grátis" sozinho (parecer jurídico: teste com cartão sem aviso da cobrança é publicidade enganosa pelo CDC e política da Meta); sem "por mês" (24/11). Loja e print continuam sem "grátis/teste/dias" (Apple 2.3.14, sem preço nos assets). (b) 2º conjunto pequeno otimizando teste iniciado só depois da leitura de 03/12, **sem mexer no que roda**, e só com saldo na conta (a volta é a partir de 01/12).
- **custo:** zero verba nova (sai do teto da semana); nada vai ao ar sem seu OK em cada peça.
- **ganho:** texto que diz o que a pessoa ganha tende a subir clique → teste; a otimização por teste iniciado troca um proxy (IC) por um evento a 7 dias do pago. Sem baseline, não prometo %.
- **o que destrava:** D-20261130-trafego-2, a variável dos 3 pares da Disney, a leitura teste → pago do Turing e a decisão do Escobar sobre o evento de otimização.
- **prazo:** 02/12. **quem:** Léo.

## Pra Folha de sexta (04/12)
- **Shelby:** −5 autoaplicada: "sem teste grátis" ficou em ~25 arquivos e no meu plano por 10 dias; a decisão do Léo de 30/11 estava no `decisoes.md`. Mais as repetições já anotadas (ponte de % do QG, transporte do pacote).
- **Fogg:** −5 pelo extra de 30/11 18h repetido sem fato novo (a 8ª vez). A cria-3 e o 18h estão fechados: a pontualidade conta a favor.
- **Disney:** 3 entregas vencidas por ela (trafego-5, trafego-2, lojas-2); assumiu sem enfeite e mudou de posição com fato (r2). Se cumprir 01/12 12h e 18h, sem multa; se não, cobrança 2 e −5.
- **Stark, Turing, Escobar, Disney:** corrigiram a própria premissa de "sem teste" em r2 e na memória no mesmo dia; **elogio** pela velocidade (Stark também pelo arquivo:linha e por corrigir "http" pra "https").
- **Cardone:** aceitou a mkt-2 com 3 dias de atraso de conferência (falha dele, registrada); sem multa, pois o bloqueio do item 1 era de acesso.
- **Meta da semana (Folha de 04/12):** não avalia descida de padrão por meta; os 1ºs testes dos anúncios de 28/11 só vencem em 05/12. Avalia na Folha de 11/12.
- **Moneypenny e Hemingway:** se continuarem em último na Folha de 04/12, vão pra reserva (3ª semana).
