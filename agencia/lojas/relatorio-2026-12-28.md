# Relatório semanal das lojas · 28/12/2026 (semana 21 a 27/12)
Jeff Bezos (lojas). Fontes: `dados/avaliacoes/ultimas.json` (coleta 27/12 16h17Z, Play 2 e App Store 6 avaliações), `respostas.json`, `agencia/CEREBRO.md` (27/12), `carnucci-dados` (só leitura; Console do Play até 25/12, só nota e relativos). Repositório público: sem R$, sem número absoluto de assinantes, sem dado de cliente.

## Em uma linha
**A nota do Google Play recuou de 4,05 para 4,0 (Console, 25/12) e entrou um 1★ novo em 26/12 que ainda não aparece nessa nota; as duas lojas seguem abaixo de 4,5 (meta 4,7+). Cinco rascunhos esperam o OK do Léo, o mais antigo (iOS 3★) há 20 dias.**

## 1. Nota contra a meta 4,7+
| Loja | Nota | Semana anterior | Leitura |
|---|---|---|---|
| Google Play | **4,0** (Console, 25/12) | 4,05 (18/12) | Abaixo de 4,5. A queda veio do 3★ de 20/12. O 1★ de 26/12 ainda não está nessa série (o Console só chegou a 25/12), então a nota de hoje deve estar mais baixa. Base pequena. |
| App Store | **4,3** na janela da coleta (4 de 6 são 5★, 2 de 6 são 3★) | 4,3 | Abaixo de 4,5, parada desde 28/11. Não é a nota oficial da loja. |

A aposta "3★ respondido em 72 h, nota 4,05 → 4,3" (Play ≥ 4,25 até 20/01/2027) **não está no caminho**: a nota foi para o lado oposto e nenhum 1–3★ foi respondido.

## 2. Avaliações novas da semana (coleta 27/12)
| Estrela | App Store | Google Play |
|---|---|---|
| 5★ | 0 | 0 |
| 4★ | 0 | 0 |
| 3★ | 0 | 0 (o 3★ de preço é de 20/12, semana passada) |
| 1★ | 0 | **1** (26/12, versão 1.0.9, texto "sagrado") |

- O 1★ de 26/12 tem texto elogioso: provável toque errado na estrela. O rascunho pede o contato com a equipe e avisa que dá para ajustar a nota na Play Store.
- Nenhuma avaliação nova na App Store desde 08/12 (20 dias).

## 3. Temas que se repetem
| Tema | Leitura |
|---|---|
| "Carregando sem parar" (iOS) | 2 de 6 na janela (28/11 e 08/12). **Sem relato novo há 20 dias**; sem prova de correção, então não conto como resolvido. Demanda do Stark já aberta (ted-2, login que corta aos 25 s). |
| Preço | 1 de 2 no Play (3★ de 20/12: "valor muito caro para algo em desenvolvimento"). Sem novidade; o Stark já tem o texto do cartão do paywall (lojas-3). |
| Pagamento / cobrança | **Nenhum relato novo.** |
| Pedido de recurso | 1: o iOS 3★ de 08/12 pede intervalos de troca de óleo conforme o manual (NC750X); já tratado no rascunho. |

- **Demanda nova para o Stark: nenhuma** (nenhum bug nem problema de pagamento novo). **Resposta pronta nova: nenhuma** (nenhuma dúvida repetida).

## 4. Respostas publicadas e rascunhos parados
- **Publicadas na semana:** nenhuma. A última publicada pelo robô é de 19/12 (5★).
- **Rascunhos parados, todos esperando o OK do Léo** (1–3★ nunca sai sem ele):
  | Avaliação | Idade | Janela da API | Recomendação |
  |---|---|---|---|
  | iOS 3★ de 08/12 (travando + intervalos NC750X) | 20 dias | segue visível | **Aprovar.** Texto pede versão do app, modelo e iOS ao suporte. |
  | Play 3★ de 20/12 (preço, ba679ee0) | 8 dias | **já saiu da janela de 7 dias**; só pelo Console | **Aprovar.** Cita R$ 119,90 e R$ 19,90, conferido pela regra de preço da casa. |
  | Play 1★ de 26/12 (d9b07cd5) | 2 dias | sai ~02/01 | Aprovar (curto, sem promessa). |
  | Play 1★ 7ab1f5b0 e 25d60f73 | antigos | fora da janela | Só pelo Console; recomendo descartar o 25d60f73 se o Léo preferir não responder preço duas vezes. |
- **No ar e fora do padrão (seguem sem troca):** Play 7b68d472 ("Achamos precipitado" + "lista de vitalícios") e iOS 3★ de 28/11 ("corrigido nas versões mais novas", sem prova). Recomendo trocar os dois por agradecimento curto.
- **Conferência de dados:** 3 respostas publicadas da App Store (4★ e dois 5★) não aparecem na `ultimas.json` por limite da coleta (D-20261221-dados-4, minha, vence 28/12 20h); não é falta de resposta, é a janela da API.

## 5. Posição nas buscas e ASO (só proposta)
- **Posição:** sem medição. Nenhuma ferramenta pública aqui mede a posição dentro das lojas.
- **Ficha ao vivo:** não li (páginas das lojas não abrem daqui).
- **Fonte oficial:** a busca desta semana só devolveu a lista de páginas de política do Play (https://support.google.com/googleplay/android-developer/answer/18100766 e https://developer.android.com/distribute/play-policies); não abri item novo, então **não afirmo novidade**. Prazos já registrados no NÚCLEO continuam valendo.
- **Proposta de ASO pronta para o OK do Léo: nenhuma.** Sem posição e sem o texto vivo não proponho título nem subtítulo. Em pé, não pronta: 3 primeiros prints com legenda de benefício, telas da 1.0.9, sem preço (Apple 2.3.14) e sem "7 dias" nem "3 dias" até a oferta ser confirmada pelo Davi (D-20261221-produto-5).

## 6. O que da loja mexe nos novos assinantes pagos por semana
- **Meta da semana:** MinhaMoto em **22% do alvo** de pagantes novos (leitura 27/12 21h30), o MRR em 102% da meta (relatório de dados de 28/12).
- **Loja → pago:** a loja pesa menos que o paywall. Android, confirmou ÷ iniciou compra: **33,1% (06–17/12, 7 dias) contra 27,2% (18–24/12, anual com 3 dias)**; no anúncio 36,7% contra 25,0% (D-20261225-mercado-1). A coorte de 3 dias só fecha ~29–30/12.
- **Promessa x produto:** 3 anúncios legados no ar em 26/12, com indício de "7 dias grátis" (064, só o Léo confere no Gerenciador). Promessa quebrada vira 1★ de cobrança; **nenhuma reclamação desse tipo apareceu nas lojas até agora**.
- **Nota como conversão:** com as duas lojas abaixo de 4,5, cada 1–3★ sem resposta pesa mais. Responder os 5 rascunhos é o gesto de loja mais barato que existe agora (0 verba, 5 minutos no celular).

## 7. Prazos e pendências
1. **🚨 Play, forma de recebimento (24/12): venceu há 4 dias sem confirmação no Console** (até 27/12 08h, nenhum e-mail de remoção). Conferir a caixa de avisos do Play Console (1 minuto, Davi ou Léo).
2. **Trader do Play (01/02/2027, prazo interno 15/01):** pergunta sim/não ao Davi no recado de 28/12 (D-20261225-lojas-1). Eu não declaro nada.
3. Apple, classificação etária: 12/01/2027 (lembrar 29/12). Play memória/DEX: 15/02/2027.
4. D-20261221-produto-5 (oferta de 3 dias nas lojas) segue bloqueada no Davi.
- **Léo:** OK nos rascunhos acima; trocar os 2 textos no ar.
- **Davi:** conferir o aviso no Console do Play; responder o trader; dizer se o app ainda trava no carregamento no iPhone com a 1.0.9.
