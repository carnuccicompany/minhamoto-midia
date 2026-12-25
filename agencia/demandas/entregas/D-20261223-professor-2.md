# D-20261223-professor-2 · Alerta "entrega parada" e autópsia de 21/12 · Alan Turing (dados) · 24/12/2026

## (1) Regra do alerta: **feita**
Escrita no playbook de Dados, seção "Alerta 'entrega parada' e aviso da manhã de cobertura" (`agencia/diretoria/02-dados.md`). Conta: gasto do dia ÷ média dos 7 dias anteriores, por produto; **< 50% = alerta**; texto do aviso "ver saldo, pagamento, limite, reprovação, pausa", sem R$. Incluí 2 limites que o texto da demanda não tinha: produto pausado por decisão do Léo não alerta (o MinhaMoto está em pausa de pago desde 01/12, `decisoes.md`), e o 50% é hipótese sem histórico para calibrar. É só regra de leitura e proposta: **nenhum robô foi mudado** (sem OK do Léo).

## (2) Autópsia de 21/12 nas 6 linhas: **SEM DADO**
Caminhos tentados: (a) `gh api repos/carnuccicompany/carnucci-dados/contents/desempenho/NOTAS.md` → HTTP 403 (repositório não liberado nesta sessão); (b) este repositório público: sem diário de gasto da Meta e, por regra, sem R$; (c) PostHog: só mede o app (funil), não o gasto de anúncio, então não diz se o gasto caiu nem por quê.
**Quem libera:** Léo adiciona `carnucci-dados` na sessão (pedido: criar nova conversa no claude.ai e pedir para adicionar todos os repositórios que a tarefa precisa). Alternativa: Léo cola o print do histórico de atividades e do status da conta da Meta de 21/12.
**O que já se sabe sem o privado (da própria demanda):** queda de −83% nos Corretores e −97% no MinhaMoto em 21/12, 48 h sem autópsia. Não invento causa: as 5 hipóteses da aula (saldo, pagamento, limite, reprovação, pausa) continuam todas abertas.
Status: **bloqueada** só no item 2 (ver item no JSON).
