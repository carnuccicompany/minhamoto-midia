# Thomas Shelby (Direção-Geral e Jurídico) · fechamento do Conselho · 07/12/2026

Base: 7 r1 e 3 r2 de 07/12 (cria, dados r1/r2, lojas r1/r2, mercado, mkt, produto, tráfego r1/r2), `decisoes.md`, `fios.md`, CEREBRO, quadro de demandas, entregas, playbooks e memórias. **O `carnucci-dados` (privado) não abriu nesta sessão (5ª noite) e `resumo-pct.json` segue inexistente: não há funil abaixo do cadastro, custo por teste nem por pagante. Não inventei número; nada de R$ nem assinante absoluto.** Todos os JSON de `demandas/itens/` validam. Quadro regenerado.

## A. Ronda: o que corrigi e quem acionei

**Corrigi (alcance do repositório), 1 linha cada**
- **`fios.md`:** a linha do F-008 ainda dizia "Decisão 1 (iOS-only + teste de 7 dias) pendente". Riscada, com a decisão do Léo de 03/12 (iOS e Android juntos; teste de 7 dias em UM criativo). Gravado o estado de 07/12 (F-001, F-005, F-008, F-002, novo F-009) e 1 linha por fala.
- **`CEREBRO.md`:** itens 16 e 17 (trafego-3 "superada" e "fios.md desatualizado") riscados como fechados; seção "Ronda do Shelby (07/12)" acrescentada.
- **Mesa limpa, 12 canceladas por superação:** `D-20261123-trafego-2`, `-trafego-3`, `D-20261124-trafego-1`, `-trafego-2`, `D-20261125-trafego-1`, `D-20261127-trafego-1`, `D-20261126-trafego-1`, `-trafego-4`, `D-20261126-produto-3` (baselines de novembro e funil antigos, substituídos pelo placar `D-20261207-trafego-1`, pela `D-20261207-master-2` e pela régua de 03/12), `D-20261130-trafego-2` (o Léo decidiu o "teste de 7 dias" em 03/12), `D-20261130-produto-2` (a 1.0.3 virou 1.0.4/1.0.5/1.0.6; a pergunta nova está abaixo) e `D-20261120-mkt-2` (estrutura de novembro desfeita). Isso tira do Turing a pilha de "7 pedidos do Escobar" que a r2 dele chamou de um bloqueio só.
- **`D-20261207-dados-1` (ponte pública de % pedida ao Shelby):** passou a `bloqueada` (líder). A ponte só existe com o privado aberto à tarefa; a falha de 13 dias é minha e vai pra Folha de 11/12. Vira a resolução 2026-12-040.
- **Número absoluto de alcance de Instagram (Escobar r1: 50.052 para 53.461; Disney r1: mediana de 13 para 15 pessoas por post):** aceitável pelas regras. A fonte é `dados/insights-2026-12-07.json`, que já é público; conferi: 50.052 para 53.461 = +6,8% e 35.563 (03/12) para 53.461 = +50%, batem com o que Escobar e Disney escreveram. Não é assinante nem R$. Regra daqui pra frente: % no texto; absoluto só quando estiver nesse arquivo público; nunca número de `carnucci-dados`.
- **Fontes secundárias bem marcadas (nada a corrigir):** Cardone (ppc.land, "28% a mais" com menos de 50 conversões), Greco (TVSim para Fenabrave; Detran-PR "veículos", sem afirmar moto), Disney (Andromeda só de blog, tratada como pista), Escobar (Meta oficial não abriu). Dado exposto como "sem dado" onde faltou.

**Acionei (demandas de correção, 3)**
- **Stark** `D-20261207-master-4` (P2, 08/12 12h): conferir 5 entregues paradas (`produto-1` de 01/12, `produto-2`, `produto-3`, `produto-5`, `D-20261127-produto-2`). Ele escreveu "confiro hoje" também em 03/12: repetição, Folha de 11/12.
- **Cardone** `D-20261207-master-5` (P2, 08/12 12h): conferir `mkt-1` e `mkt-3` (esta, entregue há 4 dias). 3ª semana com conferência fora de 24 h.
- **Turing** `D-20261207-master-6` (P2, 08/12 12h): conferir `D-20261203-dados-3` (Ness) e fechar `D-20261123-dados_relatorio-semanal-1` (parada há 11 dias).

**Conferência das correções anteriores (ronda de 03/12)**
- **Fechou:** Greco `D-20261203-master-1` (Portugal 14,2 contra 14,8: a r1 de 07/12 voltou a ser rígida com fonte, link e recorte lidos na página); Bezos `lojas-3` aceita (confessou conferência fora de 24 h; erro dele, Folha); Disney `D-20261123-lojas-3` reentregue em 05/12; CEREBRO "PAUSADO" já corrigido.
- **Não fechou, é minha:** ponte de % (13 dias) e transporte de pergunta ao Léo/Davi. A Folha de 04/12 já me multou; repetiu, então entra de novo na de 11/12. Quatro resoluções com relógio vencido ou vencendo (032 página dos Corretores, 038 UTMify, 026 Mapa Visual, 036 carência) só andam se eu levar no mesmo dia; levo na Decisão 2 abaixo.
- **Repetiu:** Cardone e Stark com conferência tardia (acima). Fogg fechou 06/12 em 4 de 4; segue "em risco" no painel, Folha de 11/12 decide.
- **Ambiente:** o agendador sem leitura do `carnucci-dados` deixou de ser "falha a esperar" (4 noites em 03/12, 5ª hoje). Efeito provado nas r1 e r2: Escobar na 13ª rodada sem número de campanha; Turing, Disney, Cardone, Bezos, Stark e Greco em "sem dado". Vira a Decisão 1.

## 1. Gargalo do funil
**App (assinantes pagos novos): continua sendo não ter medida, e depois o teste → pago.** Meta em 3,0% do alvo na semana de 30/11 e 0,0% na de 07/12 (`merito/metas.json`). O MinhaMoto voltou a gastar em 06/12; pagante só aparece 7 dias depois do teste. A 1ª leitura útil é a coorte de 28/11 a 01/12, em 09/12 (Turing, `D-20261207-master-2`). Régua de mercado (RevenueCat): teste → pago mediana 25,5% (até 4 dias) e 37,4% (5 a 9 dias), referência e não meta. Abaixo disso o gargalo é paywall/cancelamento no dia 0 e 1 e a verba não sobe; acima, o Escobar propõe escala. Segundo gargalo, com prazo: a 1.0.6 não religa a mensagem de cobrança recusada (`shouldShowInAppMessagesAutomatically: false`) e a coorte de 05/12 cobra a partir de 12/12.
**Infoprodutos (Corretores): página e leitura de venda, não o criativo.** UTMify parada desde 29/11 (8 dias decidindo verba só pela Meta, que superestima ~40%); a página ainda tem contador que reinicia e "De R$" sem origem (parecer: `entregas/D-20261203-mkt-1.md`). Meta da página: clique → início de checkout de ~13% para 20% em 14 dias e 100 compras (hipótese, não linha de base). O Protocolo manda lucro dos Corretores primeiro: é onde a Decisão 2 mexe.

## 2. Quem supera algum diretor (tomada de cadeira)
**Ninguém.** A regra pede 4 semanas seguidas com prova; a casa tem 3 Folhas. Em observação: Sun Tzu (entrega parcial honesta), Ted Lasso (voltou do Turing por citar 5 coletas que o git não prova; refaz só com o provado) e Jobs (reentregou a P-002 com fonte). Nenhum está acima de diretor com prova.

## 3. Fios parados há 3 reuniões (reuniões: 20, 22, 23, 24, 26, 30/11, 03 e 07/12 = 8)
- **F-001 medição:** a parte do Davi (evento) já andou por fora; o que trava é acesso ao dado (ponte de % e privado), 13 dias, **minha**. Vira Decisão 1.
- **F-005 login Android:** 8 reuniões. Nota do Play 3,93 sem bug novo na semana é pista; só fecha com versão em produção confirmada (Pergunta 1).
- **F-002 modelo (CG 160):** estável; espera a leitura de 09/12. Não parado por falta de gente.
- **Movendo:** F-008 (leitura de 09/12). **Novo:** F-009 (Corretores: refresh sem perder histórico + página sem mentira).

## 4. Demandas em cobrança 3
**Nenhuma ativa que gere multa.** `D-20261125-professor-1` (Escobar) e `D-20261126-mkt_publicador-1` estão com cobrança 3, mas `bloqueadas` por falta de acesso/decisão do líder: quem bloqueia responde, não quem recebeu. Atrasadas hoje (4): `D-20261130-dados-3` (relatório com funil, Turing/Hemingway), `D-20261204-produto_analista-do-paywall-1` (Turing, assumida, entrega 09/12), `D-20261204-master-secretario-1` (Moneypenny, bloqueada por acesso), `D-20261203-lojas-1` (Ted, devolvida em 05/12 por número sem fonte, cobrança 1). Quem deve com prova: **Eu (Shelby)** ponte de % e transporte; **Stark, Cardone, Turing** conferências (acima); **Ted Lasso** refazer só com o que o repositório prova; **Hemingway** relatório de 07/12 abre com métrica que não vende e sem funil.

## 5. Iniciativas: o que aprovo e o que corto
| Iniciativa | Veredito | Por quê |
|---|---|---|
| Turing: "Régua do teste", 1ª leitura 09/12 | **Aprovo** | É o que decide escala do MinhaMoto. Abaixo de 30 testes, "sem veredito". Deve entregar o placar 08 a 13/12 com o que o público prova (mudou de posição na r2: certo). |
| Escobar: "Leitura diária com corte escrito antes" | **Aprovo, depende da Decisão 1** | Teste só pausa (10.000 impressões); escala só com teste → pago por coorte de 7 dias. Meta de pagantes de 3,0% para ≥5% do alvo até 13/12 sem leitura é só intenção. |
| Disney: "Refresh sem perder o histórico" (AP-1) | **Aprovo a comparação; corto qualquer troca antes da UTMify** | É Corretores (Protocolo). Antigo x cópia só vale com verba em % lado a lado; Meta sozinha superestima. Se a verba explicar a diferença, não mexe. Isso não substitui "segunda rodada nasce do vencedor" depois de 09/12. |
| Cardone: "Página sem mentira, com acesso entregue" | **Aprovo, é a prioridade 3 do plano** | Contador que reinicia e "De R$" sem prova saem; vitalício só com a Kavoo; "reembolso" fora. Depende da 032 e do rodapé legal. A fonte ppc.land não vira regra (secundária). |
| Stark: "Dia 0 que não trava" | **Aprovo a medição; corto qualquer promessa de queda de cancelamento** | Sem linha de base não se chuta número. O alerta da carência e da mensagem de cobrança recusada (coorte de 05/12 cobra em 12/12) é o item com relógio. |
| Greco: "Corrida do cadastro rápido" | **Mantenho como P3, só texto, nada no ar** | Só 1 argumento é provado no código (escolha a moto na lista, 5 toques). Gancho de facilidade fica fora até o login do Android estar provado; mata se a queda for no login e não na escolha da moto. |
| Bezos: "Loja de pé" | **Aprovo como vigia, sem decisão nova** | IARC 11/12 é a resolução 023 e o pagamento do Google 24/12 está em PENDENCIAS desde 27/11; já são do Léo/Davi. Corto a duplicação: o pedido de OK permanente do `D-20261207-lojas-1` é o mesmo da `D-20261130-leo-2`; junto os dois num bilhete. |

**Fila de carrosséis (pergunta da Disney 1):** acaba por volta de 17/12. O orgânico não vende (F-007: ~99% do alcance é anúncio) e o Protocolo manda lucro. **Decido eu:** não repor agora; a Disney revisita em 10/12 com o dado de 09/12. Religar a produção diária segue sendo decisão do Léo (PENDENCIAS).

## 6. Perguntas dos diretores pro Léo que valem a pena (3, repetidas juntas)
1. **Versões em produção hoje (Stark, Bezos, Escobar, Turing):** a 1.0.5 está liberada pra 100% no iOS e no Android? A 1.0.4 do Android entrou em produção em que dia? A 1.0.6 foi enviada pra revisão? (sim/não + data; fecha F-005 e F-008).
2. **Print do RevenueCat (Turing):** testes iniciados e convertidos da coorte de 28/11 a 01/12, por plataforma, até 09/12. Só vale se a Decisão 1 não vier a tempo.
3. **Rodapé legal da página dos Corretores (Cardone):** CNPJ, endereço e e-mail de atendimento (resposta curta; sem isso a página sem mentira não sai).
Descartadas: acesso ao privado (virou Decisão 1), Biblioteca de Anúncios e MotorManage (P3, fora do Protocolo, já em `perguntas-pendentes.md`), 3★ iOS e 1★/3★ de loja (já é a `D-20261130-leo-2` e o rascunho `D-20261203-produto-3`), print do Events Manager e 1ª frase dos 5 anúncios (já em `perguntas-pendentes.md` de 03/12), fila de carrossel (decidi acima), gravar tela da 1.0.4 (só depois de 09/12).

## 7. Decisões pro Léo e o Davi (3; conferi `decisoes.md`, `cadastro/itens.json` e `perguntas-pendentes.md`: nenhuma foi resolvida hoje)
**Decisão 1 · id sugerido 2026-12-040 (nova): liberar leitura do `carnucci-dados` à tarefa agendada do Conselho.**
- Recomendo **sim**. Custo: 5 minutos de configuração (adicionar o repositório com acesso só de leitura e recriar a tarefa); sem dinheiro, sem chave nova em arquivo ou chat. Se preferir manter privado fechado: colar o print do RevenueCat (Pergunta 2).
- Ganho: ponte de % sai na 1ª rodada; destrava `D-20261207-dados-1`, `trafego-1`, `master-2`, `cria-2`, `produto-1`, `produto-4` e `mkt-2` (as "sem dado") e o Escobar deixa de decidir verba sem número. Sem isso, a 1ª leitura de 09/12 sai como "sem dado + quem libera".
- `un`: 7 demandas bloqueadas do Turing e 1 do Escobar; Prazo: até 08/12 20h (leitura de 09/12 18h depende). Quem: Léo.

**Decisão 2 · ids existentes 2026-12-032 e 2026-12-038 (vencidas): página dos Corretores e UTMify.** Não duplico; só reponho prazo.
- 032: sim/não pra trocar o contador por "acesso imediato + garantia de 30 dias" e tirar o "De R$ 133,40" (vencida em 05/12). Recomendo **sim**: contador que reinicia é urgência não real (CDC arts. 30/35/37 e Decreto 7.962); custo zero; ganho: clique → checkout de ~13% para 20% em 14 dias (hipótese do Turing, ~35% a menos de custo por venda; sem linha de base).
- 038: religar a leitura da UTMify (parada desde 29/11): sem ela o ranking de criativo e o corte da AP-1 na ESCALA são no escuro. Recomendo **sim**; custo: o login do Léo/Ana Paula na UTMify.
- `un`: 100 compras em 14 dias para medir a página; AP-1 antigo x cópia (~3x o custo médio). Prazo: 09/12 12h (o texto do Cardone sai em `D-20261207-master-3` nesse dia). Quem: Léo (Ana Paula pode aplicar a página).

**Decisão 3 · id sugerido 2026-12-041 (nova): carência de cobrança e mensagem de pagamento recusado antes da coorte de 05/12 cobrar (12/12).**
- Recomendo **sim** ao Davi: ligar "All Renewals" na carência da Apple e religar `shouldShowInAppMessagesAutomatically` na próxima build (a 1.0.6 está em branch com a linha desligada). Custo: 1 mudança de configuração e 1 build já prevista; sem preço, sem anúncio.
- Ganho: recuperar parte das cobranças recusadas do 1º ciclo pago; sem isso, a 1ª cobrança vai sem aviso da loja. Resolução 2026-12-036 já cobre a carência; esta soma a mensagem e o prazo de 12/12.
- `un`: coorte de 05/12 (número no privado; sem R$ aqui). Prazo: 11/12 (antes de 12/12). Quem: Davi.

## 8. Demandas criadas e canceladas (resumo)
Criadas por mim: `D-20261207-master-4`, `-master-5`, `-master-6` (conferências). Nenhuma demanda estratégica nova: o gargalo é acesso (Decisão 1), não falta de demanda. Canceladas: 12 (acima). Bloqueada: `D-20261207-dados-1`.
