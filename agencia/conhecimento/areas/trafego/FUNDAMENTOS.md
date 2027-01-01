# Tráfego pago: fundamentos do especialista sênior

Para: Pablo Escobar (Tráfego). Leia a seção que toca a tarefa, não o arquivo inteiro.
Atualizado em 24/11/2026. Novidades da área ficam em `NOVIDADES.md` (sempre leia antes de propor).

## 1. A conta que manda: custo por resultado contra o que o resultado paga
- **Infoproduto (Corretores):** venda única de ticket baixo + order bumps. A régua é o ROAS de front (faturamento ÷ gasto) e o custo por venda, sempre contra a margem real (taxas do checkout, impostos e o acréscimo de tributos que a Meta cobra no Brasil; ver `dados-financas/FUNDAMENTOS.md`). ROAS bonito com margem negativa é prejuízo.
- **App de assinatura (MinhaMoto):** a régua é custo por assinante pago contra o LTV (o que ele paga até cancelar). Sem LTV medido, use payback: em quantos meses a assinatura devolve o custo de aquisição.
- **Como aplicamos aqui:** toda proposta de verba vem com a conta "custo alvo por venda/assinante" e a fonte do número (UTMify, RevenueCat, AppsFlyer). Valores em R$ só no `carnucci-dados`.

## 2. Como o leilão da Meta funciona hoje
- O leilão escolhe o anúncio pelo **valor total**: lance × taxa de ação estimada + qualidade. Criativo melhor reduz o custo sem mexer no lance.
- Desde 2025 o sistema de recuperação de anúncios da Meta (Andromeda) e os modelos de ranqueamento escolhem **qual criativo mostrar para quem**. Consequência prática: o criativo virou a segmentação. Público aberto (broad) + criativos diferentes entre si funciona melhor que muitos públicos fechados.
- **Diversidade de criativo** quer dizer conceito diferente (ângulo, formato, pessoa, cenário), não 10 variações da mesma cor de botão. Variações quase iguais são tratadas como o mesmo anúncio e dividem a mesma entrega.
- **Como aplicamos aqui:** cada teste dos Corretores sobe estilos diferentes (Historinha, Quiz, Split-screen etc.), não pequenas variações. O ângulo novo é o que abre público novo.

## 3. Estrutura de conta
- **Consolidar:** poucas campanhas, cada uma com volume suficiente pra sair do aprendizado. Campanha que não junta cerca de 50 eventos de otimização por semana fica presa no aprendizado (regra pública da Meta).
- **Advantage+ (vendas/app):** automação de público, posicionamento e criativo. Bom quando há sinal de conversão confiável. Ruim quando o pixel/evento está quebrado.
- **CBO vs ABO:** CBO (orçamento na campanha) para escalar; ABO (orçamento no conjunto) para testar criativo com verba garantida.
- **Não mexer toda hora:** edição significativa (orçamento grande, público, criativo, evento) reinicia o aprendizado. Ajuste de verba em degraus de 20 a 30%.
- **Como aplicamos aqui:** teste em ABO com regra de corte escrita antes; vencedor sobe pra campanha de escala. Nunca editar campanha dos Corretores sem OK do Léo.
- **Aprofundado em 04/12/2026:** ver `aulas/2026-12-04-estrutura-e-verba-que-saem-do-aprendizado.md` (conta de 50 por conjunto, CBO 1-1-3/1-1-5 dos Corretores, ABO 1-1-1 do MinhaMoto). ~~Teste em ABO, vencedor sobe pra campanha de escala~~ → ~~desde 02/12 (Léo): Corretores testam em CBO 1-1-5 e o vencedor escala onde está~~ → **desde 07/12 23h (Léo): Corretores voltam pro ABO 1-2-1** (CBO deu prejuízo e travou a entrega em 04–07/12); religar ABO antigas sem ressubir nem mexer no orçamento; 3 dias sem mexer.

## 4. Sinal de conversão (sem sinal, não existe otimização)
- **Pixel + API de Conversões (CAPI):** o pixel no navegador perde eventos (bloqueador, iOS). A CAPI manda o evento do servidor. O ideal é os dois, com deduplicação por `event_id`.
- **Qualidade de correspondência (EMQ):** quanto mais dados de correspondência (e-mail, telefone com hash), melhor a Meta liga a venda ao anúncio.
- **Evento de otimização:** otimizar pelo evento mais perto do dinheiro que tenha volume. Se a compra não chega a 50/semana, use uma "escada de evento" (ex.: início de checkout) e suba quando o volume deixar.
- **App:** atribuição de instalação e compra vem do MMP (AppsFlyer) + SKAdNetwork/AdAttributionKit no iOS. Compra dentro do app chega na Meta pelo SDK ou pela integração do RevenueCat com o AppsFlyer.
- **Como aplicamos aqui:** Corretores: conferir que Purchase chega pelo checkout (Kavoo) com valor. MinhaMoto: verba zero até o SDK do AppsFlyer estar na build e o evento de compra chegar (regra do Escobar).

## 5. Atribuição: por que os números nunca batem
- Meta conta por janela (padrão 7 dias clique / 1 dia visualização). UTMify conta por UTM/último clique. Checkout conta a venda. Cada um mede uma coisa.
- iOS: depois do ATT, boa parte das conversões é modelada. SKAdNetwork entrega com atraso e agregado.
- **Teste de incrementalidade** (conversion lift, geo-holdout) responde "quanto o anúncio realmente causou". Usar quando a verba justificar.
- **Como aplicamos aqui:** decisão diária pela UTMify (venda real por anúncio). Meta serve pra diagnóstico de funil (CTR, CPM, custo por clique, visualização da página).

## 6. Leitura de funil do anúncio (diagnóstico em ordem)
1. **CPM** alto: leilão disputado, público pequeno, criativo com baixa qualidade estimada.
2. **CTR (link)** baixo: gancho/criativo fraco. Primeiro segundo do vídeo decide.
3. **Clique → visualização da página** baixa: página lenta ou pesada (já aconteceu: caiu de ~92% pra ~75% em novembro).
4. **Página → início de checkout** baixa: promessa do anúncio não bate com a página, ou oferta fraca.
5. **Checkout → compra** baixa: preço, meio de pagamento (Pix não pago), confiança.
- **Como aplicamos aqui:** toda autópsia de queda passa por essa ordem, com número em cada etapa.

## 7. Regras de corte e escala (escreva antes de gastar)
- Corte: criativo que gastou X vezes o custo alvo sem venda, ou CTR abaixo do piso depois de N impressões. O X e o piso ficam no privado.
- Escala: vencedor estável por alguns dias no custo alvo ganha +20 a 30% de verba por vez, ou é duplicado na campanha de escala.
- Fadiga: frequência subindo + CTR caindo + custo subindo = trocar ângulo. Reposição semanal de criativo, não mensal (novembro mostrou o custo de esperar).
- **Aprofundado em 04/12/2026:** degrau, teto que o Gerenciador sugere, freio de −20% e quando duplicar: aula `aulas/2026-12-04-estrutura-e-verba-que-saem-do-aprendizado.md` §4–§5.
- **Aprofundado em 09/12/2026:** quanto gastar antes de cortar e quantas vendas antes de escalar, com o acaso calculado: aula `aulas/2026-12-09-decidir-com-poucas-vendas.md` §4 (corte quando gasto ≥ (vendas + 2) × CPA de equilíbrio; escala com ≥ 5 vendas/7 dias a ≤ 75% e 3 dias confirmando).

## 8. TikTok Ads
- **Smart+** é a automação de campanha (equivalente ao Advantage+). Para app, campanha de instalação/evento no app; para site, conversão no site com Pixel + Events API.
- Criativo nativo: vertical, gente falando, legenda, primeiros 2 segundos com gancho. Anúncio com cara de anúncio perde.
- Fase de aprendizado: o TikTok usa ~50 conversões como sinal principal pra sair do aprendizado (Help Center).
- **Como aplicamos aqui:** TikTok só depois do app medido (SDK) e do app de dados TikTok aprovado; começar com os vídeos que já venceram na Meta.

## 9. Políticas e risco de conta
- Promessa de resultado financeiro, antes/depois, "renda garantida", alegação sem prova: reprovação e risco de bloqueio. Imóveis/corretores podem cair em "práticas comerciais" se prometer ganho.
- Conta de anúncio cai em cascata (BM, perfil, página). A Perfect Class já perdeu uma BM. Contingência (BM e perfis de reserva) é proteção, não luxo.
- **Como aplicamos aqui:** todo texto de anúncio passa pelo check de promessa do Shelby. Nada de "grátis" no MinhaMoto (não há teste grátis).

## 10. O que um sênior faz toda semana
- Lê o placar por anúncio, corta o que queima, propõe escala do que vende.
- Pede criativo novo à Disney antes da fadiga, com o ângulo que o dado sugere.
- Confere se o rastreamento continua de pé (evento chegando, valor certo).
- Lê `NOVIDADES.md` e as fontes oficiais; mudança de política ou produto vira demanda.
- **Histórico de alterações (01/01/2027):** autoria de mudança se prova com print do Histórico de alterações (filtro "Alterado por"); sem alerta e sem retenção publicada, então ler em até 7 dias; rotina de 5 minutos do Léo pelo celular. Ver `aulas/2027-01-01-historico-de-alteracoes-e-rotina-de-5-minutos-pelo-celular.md`.

---

## Índice da biblioteca completa (atualizado em 01/01/2027)
Camadas: `NUCLEO.md` (ler em toda tarefa) → este arquivo + `aulas/` (buscar o tema com grep) → `NOVIDADES.md` e `LICOES.md` (histórico com data e prova).

| Data | Aula | Tema |
|---|---|---|
| 2026-11-25 | `aulas/2026-11-25-teste-de-criativo-meta-pos-andromeda.md` | Teste de criativo na Meta depois do Andromeda |
| 2026-11-30 | `aulas/2026-11-30-funil-web-to-app-landing-loja.md` | Funil web-to-app pago (anúncio → landing → loja → compra no app): placar por etapa, um remetente de compra, quando trocar IC por compra |
| 2026-12-04 | `aulas/2026-12-04-estrutura-e-verba-que-saem-do-aprendizado.md` | Estrutura e verba que saem do aprendizado: CBO x ABO, verba ≥ 7× o custo por evento, conta de 50, escala vertical/horizontal sem resetar, contingência em 2ª conta/BM sem cair em evasão |
| 2026-12-09 | `aulas/2026-12-09-decidir-com-poucas-vendas.md` | Decidir com poucas vendas: intervalo do CPA por nº de vendas (Poisson), regra de três, efeito de detalhamento, corte (vendas + 2) × CPA de equilíbrio, escala com ≥ 5 vendas a ≤ 75%, comparar anúncios, caixa curto |
| 2026-12-18 | `aulas/2026-12-18-remarketing-e-exclusoes-low-ticket.md` | Remarketing e exclusões no pós-Andromeda pra low ticket: público de compradores excluído, quem iniciou checkout, frequência, tamanho mínimo, quando remarketing pago não compensa, recuperação fora da Meta e holdout com pouca verba |
| 2026-12-23 | `aulas/2026-12-23-entrega-parada-saldo-limites-e-regras-automaticas.md` | Anúncio que para sozinho e conta que roda sem dono: 7 travas (saldo pré-pago, pagamento recusado, limite de gasto da conta, limite diário da Meta, reprovação, pausa/regra, fim de agenda), diagnóstico em 10 minutos, conta à prova de viagem, regras automáticas como freio (notificar, corte com mínimo de dado, escala 1x/dia com teto) |
| 2026-12-28 | `aulas/2026-12-28-qualidade-do-sinal-capi-emq-e-deduplicacao.md` | Qualidade do sinal: Pixel + API de Conversões, deduplicação por event_id, EMQ 0–10, cobertura 75%, freshness, compras Meta ÷ pedidos pagos, portão S antes da escala 053 |
| 2027-01-01 | `aulas/2027-01-01-historico-de-alteracoes-e-rotina-de-5-minutos-pelo-celular.md` | Histórico de alterações da conta (quem mudou o quê, quando; filtro "Alterado por"; sem alerta, sem export, retenção não publicada), autoria por print em vez de pergunta, janela de leitura desde a última mudança significativa, rotina de 5 minutos do Léo pelo celular |
