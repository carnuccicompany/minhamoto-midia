# Relatório semanal das lojas · 21/12/2026 (semana 14/12 a 20/12)
Jeff Bezos (lojas). Fontes: `dados/avaliacoes/ultimas.json` (coleta 20/12 16h15Z), `respostas.json`, `CEREBRO.md`, `merito/resumo-pct.json` (20/12) e `carnucci-dados` (só leitura; Console do Play até 18/12, Apple até 19/12; aqui só notas, % e relativos).

## Em uma linha
**O Google Play subiu de 3,82 para 4,05 e nenhuma avaliação nova de 1 a 3★ entrou na semana. As duas lojas seguem abaixo de 4,5 (meta 4,7+), e três rascunhos continuam parados esperando o OK do Léo.**

## 1. Nota contra a meta 4,7+
| Loja | Nota | Semana anterior | Leitura |
|---|---|---|---|
| Google Play | **4,05** (Console, 18/12) | 3,82 (12/12) | Abaixo de 4,5. Base pequena. Série: 3,95 em 13/12, 4,00 em 15/12, 4,05 em 18/12. |
| App Store | **4,3** na janela da coleta (4 de 6 são 5★, 2 de 6 são 3★) | 4,3 | Abaixo de 4,5, parada. Não é a nota oficial da loja. |

"Nota subiu" (+0,2 desde 12/12) vale como sinal no Play; ainda não dá para atribuir a uma ação só.

## 2. Avaliações novas da semana
| Estrela | App Store | Google Play (com texto) |
|---|---|---|
| 5★ | 0 | **2** (uma é o 1★ que virou 5★ depois do suporte; a outra é da 1.0.9, 18/12) |
| 1 a 4★ | 0 | 0 |

## 3. Temas que se repetem
| Tema | Leitura |
|---|---|
| "Carregando sem parar" (iOS) | **2 de 6 na janela** (28/11 e 08/12). Sem relato novo desde 08/12 (13 dias). Não está provado que foi corrigido. Demandas já abertas com o Stark (D-20261214-ted-2, devolvida, sobre o limite de 25 s). |
| Pagamento / cobrança em avaliação | Nenhum relato novo. |
| Suporte que resolve vira nota | Os dois 5★ do Play falam do contato com a equipe ou com o desenvolvedor. |

- Demanda nova para o Stark: nenhuma (não há reclamação nova). Resposta pronta nova: nenhuma (não há dúvida repetida).
- Aposta "Loja sem promessa quebrada": sem relato novo, mas também sem reprodução do bug. A regra de encerrar em 24/12 segue.

## 4. Respostas publicadas e rascunhos parados
- **Publicada:** 5★ a2c08f55 (19/12, automática).
- **Parados (só com OK do Léo):**
  - **iOS 3★ de 08/12 (7784-313e):** 13 dias. É o único ainda visível sem resposta; dá para publicar já. **Recomendo aprovar.**
  - **Play 1★ c27bc698 e 9cf8bcc9:** saíram da janela da API; agora só pelo Play Console.
- **No ar e fora do padrão:** (a) Play 7b68d472, hoje 5★, com resposta que diz "Achamos precipitado" e cita a lista de vitalícios; recomendo trocar por um agradecimento curto. (b) iOS 3★ de 28/11 diz "corrigido nas versões mais novas", sem prova.

## 5. Posição nas buscas e ASO (só proposta)
- **Posição:** sem medição. A busca geral na web (servidor nos EUA) não devolveu a nossa ficha, o que **não** mede posição dentro das lojas.
- **Ficha ao vivo:** não li. A abertura das páginas das lojas ficou esperando permissão que ninguém podia dar nesta execução.
- **Proposta pronta para OK do Léo: nenhuma.** Sem posição e sem o texto ao vivo não proponho título nem subtítulo.
- Em pé, não pronta: 3 prints com legenda de benefício, com telas da 1.0.9 (no ar no iOS desde 18/12), sem preço e sem prazo de teste.

## 6. O que da loja mexe nos novos assinantes pagos por semana
- **Meta da semana:** 12% do alvo (11% na anterior). Amostra menor que 30.
- **Teste → pago (coorte 06 a 13/12, teste de 7 dias):** 28%, abaixo do cenário base de 35%.
- **1.0.9 (teste de 3 dias):** pista forte no CEREBRO de 20/12: o paywall abre no anual e, no Android em 18 e 19/12, cerca de 9% de quem iniciou o teste no anual confirmou na loja. Isso pesa mais em assinante que a ficha; a proposta ao Davi já está aberta (D-20261221-master-2).
- **Promessa x produto:** o teste agora é de 3 dias no iOS. Qualquer anúncio ainda falando "7 dias" arrisca reclamação de cobrança e 1★. O CEREBRO diz que ninguém conferiu os 2 anúncios que rodaram.
- **Instalação (Play, até 16/12):** subiu em 15 e 16/12, em dias com campanha; não separo loja de anúncio.

## 7. Prazos e pendências
1. **24/12, Play, forma de recebimento:** há sinais de resolvido (conta verificada em 01/12, pagamento enviado em 16/12), mas falta conferir no Play Console. Se não estiver, o app é removido.
2. 12/01/2027 Apple, classificação etária (data a conferir) · 01/02/2027 trader no Play · 15/02/2027 memória/DEX.
3. IARC (venceu 11/12) e registro do app Android: sem confirmação nos registros (Davi).
- **Léo:** OK no rascunho do iOS; troca dos dois textos no ar; conferir o alerta do Play.
- **Davi:** testar no iPhone com a 1.0.9 se o app ainda trava no carregamento; confirmar a 1.0.9 no Android.
