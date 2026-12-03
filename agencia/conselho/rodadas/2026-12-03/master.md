# Thomas Shelby (Direção-Geral e Jurídico) · fechamento do Conselho · 03/12/2026

Base: 7 r1 e 3 r2 de 03/12 (cria, dados r1/r2, lojas, mercado, mkt, produto r1/r2, tráfego r1/r2), `decisoes.md` (até 03/12), `fios.md`, CEREBRO (atualizado 19h24), quadro de demandas, entregas, playbooks e memórias. **O `carnucci-dados` (privado) não abriu nesta sessão e `dados/resumo-pct.json` segue inexistente: não há funil abaixo do cadastro, custo por teste nem por pagante. Não inventei número; nada de R$ nem número absoluto.** Todos os JSON de `demandas/itens/` validam (218). Quadro regenerado.

## A. Ronda: o que corrigi e quem acionei

**Corrigi (alcance do repositório), 1 linha cada**
- **CEREBRO.md:** a linha "MinhaMoto: tráfego" ainda dizia PAUSADO; `decisoes.md` de 03/12 religou (BM, conta e pixel novos). Reescrita com a régua de duas camadas de r2 (teste só pausa; escalar exige teste→pago por criativo, coorte de 7 dias, 1ª leitura 09/12) e as pontas abertas (iOS-only, "teste de 7 dias", código no link).
- **CEREBRO.md:** "Play segue na 1.0.3" virou "1.0.4 sem confirmação oficial" (Stark e Bezos: a 5★ de 30/11 cita 1.0.4, é pista, não prova); contagem do quadro trocada pela de hoje.
- **`D-20261203-trafego-3` (Escobar):** o por_que afirmava "não corrigido no Play"; o Stark entregou "não provado". Corrigi o texto e a pergunta ao Léo ficou pronta (bloqueada, líder).
- **"Paywall pago direto"/"sem teste grátis" (ponta 12 do Arquivista):** corrigido em `diretoria/memoria/produto.md`, `conhecimento/02-produto.md`, `areas/produto/NUCLEO.md` (seção 5) e `P-001` (passo 7). Aulas e LICOES datadas ficam como estão.
- **`PENDENCIAS.md` (ponta 15):** SDK AppsFlyer "implementar agora" e "PAUSADO" marcados como fechados (SDK no código desde 18/11 e 24/11; 1.0.4 com funil PostHog).
- **Playbooks `12-infoprodutos.md` e `05-trafego.md`:** a regra de 03/12 (checkout testado de ponta a ponta antes de ligar campanha; vencimento de ferramenta com aviso de 7 dias) estava só no `decisoes.md`; entrou nos dois.
- **Mesa limpa, 13 canceladas com motivo (superadas):** `D-20261122-dados-1`, `D-20261122-produto-3`, `D-20261120-dados-2`, `D-20261123-dados-2`, `D-20261124-produto-3`, `D-20261122-dados_relatorio-semanal-1`, `D-20261124-dados-2` (perguntas ao Davi/Léo sobre SDK, build de 23/11 e 1★ que saiu da janela), `D-20261126-trafego-5` e `D-20261127-trafego-2` (F-004 fechado), `D-20261124-produto_analista-do-paywall-1/-2` (pacote v1 do Davi) e `D-20261203-cria-3` (duplica `D-20261203-mercado-1`; o Stark não executa o app). Aceitei `D-20261125-master-1` (minha).

**Acionei**
- **Greco** `D-20261203-master-1` (P1, 04/12 20h): a r1 escreve Portugal +14,8% jan-out citando um link cujo endereço diz 14,2%; a página da gringa vai pro Léo. Provar ou trocar por "cerca de 14%, fonte secundária".
- **Cobrança 1 por conferência passada de 24 h** (aceitar ou devolver): Stark (`produto-5`, `produto-2` de 27/11; `produto-1` de 27/11 foi pra cobrança 2), Greco (`D-20261126-mercado-3`), Disney (`D-20261130-cria-3`, `-cria-2`), Bezos (`D-20261123-lojas-3`). Diretores em cópia são eles mesmos.

**Conferência das correções anteriores**
- Fechadas: F-004 e F-006 (30/11); `master-6` (Escobar, aceita) e `master-4` (Stark, aceita); a correção de "teste de 7 dias" de 30/11 está nos playbooks (restou só o que corrigi hoje, acima); `D-20261130-cria-1` caducou (G01 a G10 saíram do ar com a BM nova) e foi substituída pela `D-20261203-cria-1`. Fogg: 12h, 15h e 18h de 03/12 postados (Disney, fila/estado.json).
- **Não fechou:** `D-20261130-master-5` (Moneypenny, cliente do Mapa Visual sem material desde 25/11, 8 dias, já além dos 5 do Decreto 7.962): ficou bloqueada porque a rodada em nuvem não tem Gmail nem Kavoo. É a resolução 2026-12-026 no bilhete; risco de estorno. Entra como item com relógio.
- **Seguem abertas e são minhas:** ponte de % do QG (12 dias, o arquivo não existe) e transporte de pergunta ao Léo/Davi (produto-2, trafego-2, trafego-3, professor-1 aguardam). Repetição: vai pra Folha de 04/12.
- **Repetiu:** Cardone confere com atraso de novo (ele mesmo registrou: mkt-2 e mkt-1 de 30/11, mkt-1 de 26/11, 24 h estouradas); Fogg 15h de 02/12 não saiu (3 de 4), já avisado, sem fato novo agora.
- Problema do **ambiente** (não é decisão do Léo): o agendador não tem acesso de leitura ao `carnucci-dados` (4ª noite; pedido por Turing em r1/r2). Prova do efeito: 9 demandas do Turing, 5 do Escobar, 2 do Cardone, 1 da Disney e 2 do Bezos em "sem dado". Fica registrado como falha de configuração da tarefa agendada; resolve quem recria a tarefa, não vira resolução.

## 1. Gargalo do funil
**App (assinantes pagos novos): a entrada, e não ter medida.** Meta da semana de 30/11 em 0,0% do alvo (`merito/metas.json`); o anúncio ficou pausado de 01 a 03/12, então o 0% não mede criativo nem funil. O que se sabe: ~3 em 4 instalações de anúncio são Android, e o login do Android é a etapa que mais prende (4 de 5 1★ do Play são "não conecta", 1.0.4 sem confirmação no Play); no iOS o risco é a edição de manutenção que fica em "skeleton" (3★ de 28/11). Com teste de 7 dias, pagante só aparece de 05/12 e teste→pago por coorte de 28/11 a 01/12 só em 09/12 (Turing). Gargalo operacional: sem código no link do anúncio e sem ponte de %, não há ranking por criativo.
**Infoprodutos (Corretores): página e checkout, não o criativo.** Última leitura pública (UTMify, 23/11, novembro contra outubro): vendas/dia -43%, custo por venda +19%, clique até página vista de ~92% para ~75%. Fato novo de 03/12: o checkout caiu por plano de ferramenta vencido, e a página tem 3 promessas de risco (Essencial listando os itens do Completo, contador "encerra hoje", "De R$" sem origem) por onde passa toda a verba do pago. Sem número novo (privado fechado).

## 2. Quem supera algum diretor (tomada de cadeira)
**Ninguém.** A regra exige 4 semanas seguidas com prova e a casa tem 2 Folhas fechadas; a de 04/12 é a 3ª. Em observação desde 27/11: Sun Tzu (radar em dia, parcial honesta onde não abriu), Ted Lasso (coletas e 5★ respondida, achou o 1★ que sumiu via Bezos) e Jobs (sem demanda vencida). Nenhum diretor está atrás de subagente com prova.

## 3. Fios parados há 3 reuniões (reuniões: 20, 22, 23, 24, 26, 30/11 e 03/12 = 7)
- **F-001 medição:** andou por fora do Davi: a 1.0.4 tem funil PostHog (`paywall_visto`, `compra_concluida`; Stark mudou de posição). Falta só o dia 1 a 7 do teste (só o RevenueCat vê) e a ponte de % (parada há 12 dias, minha). Parte do Davi encerrada: `D-20261120-dados-2` e `D-20261123-dados-2` canceladas.
- **F-005 login Android:** 7 reuniões; 1ª prova a favor (5★ de 30/11 na 1.0.4), nenhuma prova de que o login foi corrigido. Parado no Davi/Léo: 1.0.4 em produção? (Pergunta 1.)
- **F-002 modelo (CG 160):** estável, espera volume do MinhaMoto; não está parado por falta de gente.
- **Movendo:** F-008 (religado hoje). **Novo:** nada. Estado atualizado em `fios.md`.

## 4. Demandas em cobrança 3
**Nenhuma ativa.** Cobrança 3 histórica fechada: `D-20261124-dados-5` (aceita). `D-20261125-professor-1` (cobrança 3, Escobar) está bloqueada por acesso ao privado, não é culpa dele, sem multa. Quem está devendo hoje, com prova:
- **Cardone:** conferência atrasada de novo (repetição, entra na Folha).
- **Stark:** `D-20261130-trafego-3` (venceu 03/12 12h; a resposta está na r1: "login corrigido: não provado"; falta formalizar na demanda) e 3 conferências (acima). **Greco:** `D-20261126-master-2` (hoje 20h, diz que escreve hoje) e `master-1` nova. **Disney:** 2 conferências. **Bezos:** `lojas-3` de 23/11.
- **Eu (Shelby):** ponte de % e transporte. Bloqueadas por mim: `trafego-2` (30/11), `trafego-3`, `professor-1`, `produto-2`.

## 5. Iniciativas: o que aprovo e o que corto
| Iniciativa | Veredito | Por quê |
|---|---|---|
| Cardone: "Página honesta antes de escalar" | **Aprovo, prioridade 1 do Protocolo** | É a única que mexe no lugar onde passa toda a verba (Corretores). Não altera página sem OK do Léo; leitura em 14 dias e 100 compras; parecer jurídico `mkt-1` sai comigo até 04/12. |
| Turing: "Régua do teste" (2 camadas) | **Aprovo** | Evita premiar quem cancela no dia 0; custo por teste só pausa depois de 10.000 impressões, escalar exige teste→pago com 7 dias; 1ª leitura 09/12. A régua 25,5%/37,4% é de mercado (RevenueCat), não meta. |
| Escobar: "Dia 1 sem queimar Android" | **Aprovo como proposta; vai na Decisão 1** | Se o Android/iOS no 72 h ficar abaixo de 50%, Android pausa; acima de 80%, junta. |
| Stark: "Dia 0 que não trava" | **Aprovo a medição (2 eventos) como proposta ao Davi; corto qualquer promessa de queda de cancelamento** | Sem linha de base não se chuta número. |
| Bezos: "1★ de entrada vira 5★" | **Mantenho, morre em 10/12 sem prova de que é a mesma pessoa** | Hipótese barata (o suporte pode ter feito isso), mas a nota do Play só se prova com histórico. Resposta pública só com OK do Léo. |
| Disney: "Segunda rodada nasce do vencedor" | **Aprovo o desenho, corto o critério** | O critério "100% do melhor em teste iniciado" contradiz a régua de duas camadas (teste iniciado não premia). Passa a valer: vencedor = teste→pago por coorte de 7 dias, a partir de 09/12. |
| Greco: "Corrida do cadastro rápido" | **Aprovo, só leitura de código** | Mata se o cadastro nosso for mais longo (ele mesmo escreveu). Uma leitura só para `mercado-1` e a cria-3 cancelada. |
| Mapa Visual lá fora (Cardone) | **Concordo com 2ª fila** | O Protocolo manda lucro diário; reabre depois da página corrigida. |
| Gringa (`master-2`) | **Mantenho como pesquisa, fim da fila** | Zero verba; app só PT-BR e compra em BRL. |

## 6. Perguntas dos diretores pro Léo que valem a pena (3, repetidas juntas)
Descartadas: **print do RevenueCat e acesso ao privado** (Turing): é problema do ambiente, e a 1ª leitura útil só sai em 09/12; **Biblioteca de Anúncios** (Disney, Greco): bloqueada, não decide nada hoje; **MotorManage e entrevistas** (Greco, Stark): P3, fora do Protocolo; **dia e hora do 1º clique pago** (Turing): sai da Decisão 1; **publicar rascunhos de 1★/3★** (Bezos): já é a `D-20261130-leo-2` dele, aguardando; **teto por pagante em %** (Escobar): conta do Turing, não pergunta.

**PERGUNTA 1 · A 1.0.4 do Android já está em produção no Play para todos? Desde que dia?** (sim/não + data, olhando o Play Console.) Stark, Bezos, Escobar, Turing e Greco dependem disso para abrir o Android; fecha `D-20261130-produto-2`, `trafego-3` e `lojas-1`.
**PERGUNTA 2 · Página dos Corretores: (a) o plano Essencial entrega só o Mapa? (b) o contador "encerra hoje" é prazo real ou reinicia? (c) o "De R$133,40" do Completo já foi preço cobrado de verdade?** (3 sim/não; se puder, um print da 1ª tela e dos planos de hoje.) Cardone, `D-20261202-professor-1`.
**PERGUNTA 3 · Cole um print do Events Manager do dataset novo (recebe "Iniciar período de teste"?) e a 1ª frase dos 5 anúncios do relançamento.** Escobar (`trafego-1`, P1 04/12 16h) e Disney (`cria-1`, P1 04/12 12h); sem o código no link a leitura por criativo repete o erro de 30/11.

**Com relógio, vai pelo QG hoje:** (i) Decisão 1, se o Léo já ligou o MinhaMoto com Android; (ii) Mapa Visual sem material há 8 dias (resolução 026); (iii) resposta ao 1★ do Play 9cf8bcc9 sai da janela de coleta ~06/12 (é a `D-20261130-leo-2` dele); (iv) prazo do tributário de 2027 em 20/12 e IARC do Play em 11/12 já estão em bilhete e lembrete. Nada grave que não possa esperar até as 9h, fora (i) e (ii).

## DECISÕES PRO LÉO E O DAVI

**DECISÃO 1 · MinhaMoto religado: só iOS nos primeiros 3 dias e liberar "teste de 7 dias" no anúncio (id sugerido 2026-12-034, P1)**
- **contexto:** o Léo religou o MinhaMoto em 03/12 (ABO 1-1-1, 5 criativos). O Android é ~3 em 4 instalações e o login dele não está provado corrigido; "teste de 7 dias" em anúncio depende do OK dele desde 30/11 (`D-20261130-trafego-2`, vencida).
- **rec:** **Sim às duas.** (a) iOS-only por 72 h; abre o Android, com teto separado, quando você confirmar a 1.0.4 em produção (Pergunta 1). (b) Anúncio e roteiro podem dizer "teste de 7 dias" junto do aviso de cobrança ao fim; sem "grátis" sozinho, sem "por mês"; loja e print seguem sem "grátis/teste/dias".
- **custo:** menos volume nos 3 dias (Android fica sem verba); zero verba nova. Nada sobe sem seu OK em cada peça.
- **ganho:** a razão custo por teste do dia 1 a 3 mede o público e não o bug; texto que diz o que a pessoa ganha tende a subir clique→teste (sem baseline, sem %). Evita queimar verba e nota do Play em login quebrado.
- **un:** `D-20261203-trafego-3`, `D-20261130-trafego-2`, variável dos pares da Disney, régua do Escobar. **due:** 04/12 9h (com relógio: se o Léo já ligou com Android, vai hoje pelo QG).

**DECISÃO 2 · Corrigir hoje as 3 promessas de risco na página dos Corretores antes de escalar o C10 (id sugerido 2026-12-035, P1)**
- **contexto:** desde 01/12 toda a verba do pago passa pela página; o C10 ("Menos de 30 reais") manda gente direto ao Essencial. Essencial listando os itens do Completo, contador "encerra hoje" e "De R$" sem origem podem gerar reembolso e risco de CDC (art. 30, 35, 37); a página não abre pra mim (403), então o parecer depende dos seus 3 fatos (Pergunta 2).
- **rec:** **Sim, corrigir o que a Pergunta 2 confirmar como falso:** Essencial só com o que entrega, tirar contador que reinicia, tirar âncora "De" sem origem. Você ou a Ana Paula editam; o Cardone entrega o texto e eu dou o parecer até 04/12.
- **custo:** meia hora de edição; risco de queda de conversão da página de até 5% relativo (hipótese do Cardone, sem base); leitura em 14 dias e 100 compras.
- **ganho:** protege a margem e a conta (menos reembolso e menos risco de reprovação por oferta enganosa) no único produto que paga o Protocolo.
- **un:** `D-20261202-professor-1`, `D-20261203-mkt-1`, a linha de base `D-20261203-mkt-2`. **due:** 04/12 12h.

## Pra Folha de sexta (04/12)
- **Shelby:** −5 pela repetição de transporte (4 perguntas aguardam) e ponte de % (12 dias); já autoaplicado.
- **Cardone:** −5 pela conferência atrasada repetida (3 itens, 24 h estouradas, registrado por ele); sem multa extra pela mkt-2, que foi bloqueio de acesso.
- **Stark, Greco, Disney, Bezos:** se não conferirem as entregas acima até 04/12 12h, cobrança 2 e entram na Folha como conferência atrasada.
- **Elogio:** Stark, Turing e Escobar por mudar de posição com fato em r2 (regra de duas camadas, iOS-only); Bezos por achar o 1★ que sumiu e dar hipótese honesta; Greco por registrar o próprio erro (MotorManage).
- **Moneypenny e Hemingway:** a regra da 3ª semana em último continua pra Folha de 04/12.
