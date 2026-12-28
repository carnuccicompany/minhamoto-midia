# Aula 28/12/2026 · Qualidade do sinal: API de Conversões, EMQ, cobertura e deduplicação pra low ticket (Corretores) e web-to-app (MinhaMoto)

Professor-chefe, treino do Tráfego. Para: Pablo Escobar e equipe (gestor de campanhas, testes A/B, controle de verba).
**Por que agora:** a escala 053 dos Corretores depende de a Meta enxergar a compra certa. Até 10/01/2027 a casa tem de conferir os eventos automáticos do Pixel (NOVIDADES 18/12) e um ajuste novo de "match" apareceu na imprensa em 22/12. Antes de pôr mais verba, o sinal precisa estar limpo: com sinal ruim, a Meta aprende a comprar o público errado e o CPA sobe na escala.

## 1. O que é (em uma frase por peça)
- **Pixel:** evento mandado pelo navegador de quem comprou. Perde parte das compras (bloqueador, navegador do Instagram, iPhone, aba fechada antes de carregar).
- **API de Conversões (CAPI):** o mesmo evento mandado pelo servidor (do checkout ou de um conector). Não depende do navegador.
- **Deduplicação:** quando chegam os dois, a Meta conta uma compra só se os dois têm **o mesmo `event_name` e pelo menos o mesmo `event_id`** (ou `external_id` junto com `fbp`). A documentação recomenda mandar todos esses campos. [OF]
- **EMQ (Event Match Quality):** nota de **0 a 10** que diz o quanto a Meta consegue ligar o evento a uma pessoa. Calculada em tempo real, só pra eventos web. Evento sem correspondência serve só pra medição básica; **não entra na otimização de entrega**. [OF]
- **Cobertura de eventos:** % dos eventos do Pixel que também chegam pela CAPI com chave de deduplicação, média de 7 dias. A Meta usa **75%** como meta ("below 75% threshold"). [OF]
- **Data freshness:** atraso entre o evento e a chegada na Meta (tempo real × de hora em hora). Evento atrasado "pode reduzir a eficácia da entrega". A Meta pede tempo real ou "o mais perto possível". [OF]
- Fontes: https://developers.facebook.com/documentation/ads-commerce/conversions-api/best-practices.md · https://developers.facebook.com/documentation/ads-commerce/conversions-api/dataset-quality-api

## 2. Campos que mandam no EMQ
- **Obrigatórios** (oficial): `action_source` em todo evento; `event_source_url` e `client_user_agent` em todo evento de site; `external_id` e `event_id` em todos. [OF]
- **Melhores pra correspondência** (oficial cita como de alta qualidade): e-mail (`em`), IP do cliente, nome (`fn`), sobrenome (`ln`) e telefone (`ph`), sempre normalizados e em hash SHA-256 (o SDK da Meta faz o hash; sem SDK, quem integra faz). [OF]
- `fbp` e `fbc` (cookies do Pixel e do clique) mudam; se forem mandados, precisam estar atualizados. [OF] O G2 diz que a Meta recomenda `_fbc` com 90 dias de validade [ESP, não conferido].
- **Combinações rejeitadas** desde a Graph API v13: evento só com cidade+estado+CEP+gênero+user agent, ou só data de nascimento+user agent, ou nome+gênero. Evento só com isso é descartado. [OF]
- IP: mandar o **mesmo IP** que o Pixel manda; a Meta sugere IPv6 quando houver. [OF]

## 3. Números de referência (com o grau de confiança)
| Item | Referência | Fonte |
|---|---|---|
| Escala do EMQ | 0 a 10 | [OF] best practices + Dataset Quality API |
| Meta de cobertura CAPI | 75% dos eventos do Pixel (média 7 dias) | [OF] Dataset Quality API |
| EMQ "bom" | ≥ 6,0 (dito "recomendação da Meta"); 7,5+ saudável; < 6,0 corrigir antes de escalar | [ESP] G2, 04/12/2026 — **a página oficial lida não fixa número** |
| Janela de deduplicação | 48 h (reenvio depois disso conta como novo) | [ESP] G2 — não achado no oficial |
| Compra automática (eventos automáticos) | vem **sem valor nem moeda** | [imprensa] NOVIDADES 14–18/12 |
- Fonte do G2: https://learn.g2.com/meta-conversions-api-troubleshooting

## 4. Como o top 1% faz
1. **Pixel + CAPI pros mesmos eventos** (Purchase, InitiateCheckout), com o mesmo `event_id` gerado no pedido. Redundância é o padrão, não exceção. [OF]
2. **Confere toda semana no Gerenciador de Eventos** (ou pela Dataset Quality API): EMQ da compra, cobertura, % deduplicado e freshness. Qualquer queda depois de mudança no checkout é tratada como incidente.
3. **Fecha a conta contra o caixa:** compras na Meta (dia, sem janela de clique) × pedidos pagos no checkout. Meta com **mais** compras que o checkout = deduplicação quebrada ou evento disparando antes do pagamento (Pix gerado ≠ Pix pago). Meta com **menos** = perda de evento. [ESP, G2]
4. **Compra dispara na confirmação do pagamento**, nunca na geração do Pix ou no carrinho.
5. **Valor e moeda na compra** batendo com o pedido real (inclusive bump), senão otimização por valor e ROAS da Meta mentem.
6. **Testa com compra de verdade** e a ferramenta Test Events (oficial recomenda dados reais de cliente no teste, porque evento sem correspondência pode ser descartado). Repete o teste a cada mudança de checkout, página ou tag.
7. **Não deixa a Meta criar evento por cima do seu** (eventos automáticos): uma compra só no conjunto de dados, com valor.

## 5. Erros comuns
- Pixel e CAPI com `event_id` diferente → compra contada em dobro; CPA da Meta parece ótimo e a escala "dá errado" (a UTMify mostra o real).
- Compra disparando no Pix gerado: com Pix, boa parte não paga; a Meta otimiza pra quem gera Pix, não pra quem paga.
- Evento só com dados fracos (cidade, gênero) → descartado sem aviso.
- Achar que EMQ alto = venda: EMQ é a capacidade de ligar o evento à pessoa, não a qualidade do público.
- Trocar o checkout ou o domínio (página 032) e não refazer a compra de teste.
- Ler ROAS da Meta como verdade: a correção de 02/12 continua (ranking e lucro pela UTMify).

## 6. Como aplicamos aqui (regras práticas)
1. **Portão S (sinal) antes de qualquer degrau da 053:** 4 linhas sim/não, lidas no Gerenciador de Eventos da conta da Ana Paula pelo Léo (print serve): (a) EMQ da Purchase dos Corretores — nota; (b) compra chegando por Pixel **e** servidor, com deduplicação; (c) uma Purchase só, com valor e moeda (nenhuma criada por evento automático); (d) compras da Meta de ontem ÷ pedidos pagos de ontem (Kavoo/UTMify) entre ~0,8 e 1,1. Sem as 4 linhas: o Escobar escreve "sinal não provado" na proposta de escala.
2. **EMQ da compra < 6 [ESP]:** não é motivo pra parar campanha, é motivo pra levar ao Léo 1 pergunta sobre o que o checkout manda (e-mail e telefone em hash). Nada se instala sem o OK dele.
3. **Meta conta mais compra que o checkout (razão > 1,1) por 2 dias:** suspeitar de duplicata antes de comemorar; escala congela até a causa estar no NOTAS.
4. **MinhaMoto:** a landing otimiza IC no Pixel Novo (27/11); a compra/teste vem do app pelo AppsFlyer. Conferir que IC tem `event_id` e que não há "Purchase" automática no Pixel da landing (a compra acontece no app; Purchase na landing seria falsa).
5. **Toda mudança de checkout, página (032) ou domínio** reabre o portão S e a compra de teste (D-20261221-mkt-1, roteiro de 8 checks de 25/12).
6. **O que não sabemos e vamos escrever como "SEM DADO" até provar:** se a Kavoo manda Purchase pela CAPI ou só pelo Pixel; se manda valor do bump; o EMQ atual. Ninguém afirma nenhum dos três sem print.
7. **Privacidade:** e-mail e telefone só vão em hash e só com a política de privacidade da página cobrindo o envio à Meta (aula de direção-geral de 28/12). Nunca subir lista de clientes sem o OK do Léo.

## 7. Conferir o próprio trabalho
- Toda leitura do portão S diz data, conta, conjunto de dados e quem tirou o print.
- Número de EMQ "bom" citado sempre como [ESP] até alguém abrir a página oficial que fixe o número.
