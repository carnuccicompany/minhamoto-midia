# Aula de 30/12/2026 · Contingência de checkout e plataforma: vender no dia em que a Kavoo cair

Professor-chefe, para Grant Cardone (`mkt`, Corretores). Também serve ao Shelby, à Moneypenny (vencimentos) e ao Tráfego (pausa).

**Por que agora:** a Kavoo é por onde passam **venda e entrega** dos Corretores, que pagam o Protocolo. O plano **Kavoo-Base está em carência e a conta é suspensa em 31/12 17h41** se não renovar (069; e-mail de 28/12), 3 dias antes do "~03/01" que estava inferido, e não é o mesmo plano pago em 03/12 (Kavoo-Pro). Na carência de 01/12 o checkout caiu em 03/12. Hoje a casa tem **um ponto único de falha**: se o checkout cai, o anúncio continua gastando e ninguém compra; se a área de entrega cai, o comprador pede reembolso e o MED do Pix segura dinheiro. Isso aproxima a gente do lucro diário? Diretamente: um dia sem checkout com anúncio ligado é lucro negativo; um dia sem anúncio é lucro zero.

---

## 1. O que é
- **Contingência de checkout:** ter decidido **antes** o que fazer em 3 cenários: (A) checkout fora do ar ou conta suspensa; (B) checkout funciona mas a entrega/área do comprador não; (C) saldo retido/bloqueado (dinheiro preso, venda segue).
- **Checkout reserva:** um segundo checkout **montado e testado**, desligado, com o mesmo produto, preço e entrega, pronto pra trocar o link em minutos. É o "toda batalha é ganha antes de ser lutada" aplicado ao caixa.
- **Por que as plataformas suspendem** (resumo da Tactus sobre os termos da Hotmart de 2020, ainda útil como mapa de risco): esquema de pirâmide, oferta pouco clara (preço, suporte, reembolso), "promessas de ganho financeiro fácil", spam, uso da marca da plataforma, **muito reembolso**, preço desproporcional ao conteúdo e **entrega diferente da página**. Na suspensão, a venda pode seguir mas o vendedor não saca nem muda dados; no bloqueio, ofertas e anúncios ligados à plataforma caem. **Além disso, a mais comum e a mais boba: plano vencido** (nosso caso).

## 2. Como o top 1% faz
1. **Calendário de vencimentos por plano, não por fornecedor.** Cada assinatura (Kavoo-Base, Kavoo-Pro, UTMify, domínio, Dolphin…) com data, cartão e dono; aviso 7 dias antes (regra do Léo de 03/12). Duas assinaturas na mesma conta = duas linhas.
2. **Cartão reserva cadastrado** nas ferramentas que seguram venda (o cartão já foi recusado na Spedy em 27/12).
3. **Checkout reserva testado ponta a ponta** (compra real até abrir o material), com o produto idêntico. Plataformas grandes cobram por venda (Hotmart, Kiwify, Monetizze, Eduzz na faixa de ~9,9% + fixo, pela imprensa; conferir no oficial de cada uma): ter a conta aberta e o produto aprovado não custa nada parado. **A aprovação do produto numa plataforma nova pode levar dias: é isso que tem de estar pronto antes.**
4. **Migração em camadas** (guia da HeroSpark): primeiro as páginas e links próprios, depois os anúncios, depois as automações; as duas operações convivem por um ciclo curto; desligar a antiga só quando a aprovação de cartão, o reembolso e o acesso dos compradores estiverem iguais ou melhores. Teste com parte do tráfego (o guia usa 20% por uma semana) antes de mudar tudo.
5. **Entrega independente do checkout:** o material também guardado num lugar nosso (link direto que o suporte já usa, regra de 08/12), pra atender quem comprou mesmo se a área do comprador cair.
6. **Botão de pânico na mídia:** quem vê o checkout fora pausa os anúncios dos Corretores (ou pede pausa) na hora; checkout quebrado com anúncio ligado é o pior cenário.
7. **Rastreamento pronto no reserva:** Pixel/dataset da mesma conta e as UTMs iguais; a integração da UTMify com a plataforma reserva conferida antes (a doc da UTMify não abriu nesta rodada: conferir quais plataformas ela integra direto).

## 3. Números de referência
- Faixa de taxa das plataformas grandes: ~9,9% + R$1 (Hotmart, Eduzz), ~9,9% (Kiwify), 9,89% + R$0,50 (Monetizze), 9,9% a 14,9% (Braip) — Inteligência Setorial, 12/06/2026, **sem fonte oficial; conferir antes de decidir**. As tabelas de fontes diferentes não batem entre si.
- Na nossa casa: carência de 01/12 → checkout caiu em 03/12 (2 dias); carência de 28/12 → suspensão marcada 31/12 17h41 (3 dias). **Regra prática: carência = contar 2 dias, não a data do e-mail.**
- Assinatura no cartão não migra entre plataformas (o cartão fica no processador antigo). Não nos afeta hoje: os Corretores são venda única.

## 4. Erros comuns
- Descobrir a suspensão pelo comprador ("não consigo pagar") ou pela venda zerada no dia seguinte.
- Anúncio ligado com checkout fora (gasta sem vender; e na Meta, link quebrado também pesa na qualidade).
- Trocar o link do checkout sem testar o novo (preço, bump, Pix, e-mail de acesso) → venda que não entrega = reembolso e MED.
- Migrar tudo de uma vez, na pressa, e perder o rastreamento (UTMify sem a nova plataforma = ranking de criativo cego).
- Ter o "reserva" só no papel: conta aberta, produto não aprovado.
- Confundir planos da mesma ferramenta (Base × Pro) e achar que pagar um renova o outro.

## 5. Como aplicamos aqui (regras práticas)
1. **Hoje, antes de 31/12 17h41:** a renovação do Kavoo-Base é do Léo (069). O Cardone não mexe em dinheiro nem em conta; garante que a linha sim/não esteja no topo do recado com o caminho exato e a recomendação do Moneypenny.
2. **Plano B de 1 página, escrito antes de precisar** (`estudio/produtos/corretores-contingencia.md` ou na entrega da demanda): (a) quem percebe e como (alerta "checkout não abre" ou venda da Kavoo zero com gasto > 0 em 3 h → já é o alerta do NUCLEO de dados); (b) **primeiro passo: pedir a pausa dos anúncios dos Corretores** ao Léo/quem opera a conta da Ana Paula (nunca pausar sozinho); (c) recado ao Léo com o print do erro; (d) atendimento: link direto do material pra quem comprou e não recebeu (regra de 08/12), pelo nome; (e) volta: compra de teste antes de religar.
3. **Checkout reserva (proposta, não decisão):** levar ao Léo 1 sim/não: "abrimos conta numa 2ª plataforma com o mesmo produto, desligada, só pra emergência?" com custo zero parado, o que precisa da Ana Paula (dados, produto, aprovação) e o tempo de aprovação. Sem o sim, nada é aberto. Página só Léo ou Ana Paula editam.
4. **Calendário de vencimentos com os 2 planos da Kavoo em linhas separadas**, data e cartão (Moneypenny), aviso 7 dias antes; carência conta 2 dias.
5. **Material dos Corretores guardado fora da Kavoo** (já existe o link direto do suporte): conferir que os 6 arquivos do completo + PDF do bump abrem pelo link, sem login da Kavoo.
6. **Depois de qualquer queda:** autópsia de 6 linhas (aula de dados de 23/12) e lição no LICOES no mesmo dia.
7. **Proibido:** mover dinheiro, pagar plano, digitar senha, abrir conta em plataforma sem o sim do Léo, editar campanha.

## Fontes
- HeroSpark, migração de plataforma sem perder vendas (11/11/2026; fornecedor, usar o método, não os números próprios): https://herospark.com/guias/migracao-de-plataforma
- Tactus, bloqueio na Hotmart (2020/2021; termos antigos, mapa de risco): https://tactus.com.br/bloqueio-hotmart/amp/
- Hotmart, motivos de bloqueio (só a descrição abriu): https://help.hotmart.com/pt-br/article/208278538/
- Inteligência Setorial, taxas das plataformas (12/06/2026): https://inteligenciasetorial.com.br/negocios/melhores-plataformas-para-vender-infoprodutos/
- Interno: CEREBRO.md (29/12, ponta 1 e "Contas e contingência"); `merito/extras/2026-12-29-master_secretario-do-conselho.md`
- Não lida (pedir de novo): https://docs.utmify.com.br/envio-de-vendas
