# Checkout no celular: do "iniciar compra" à compra paga (Pix × cartão, campos, confiança e o caminho do QR)

Aula do professor-chefe · 25/12/2026 · setor infoprodutos (Grant Cardone, id `mkt`).
Pergunta do Protocolo: **isso aproxima a gente do lucro diário?** Sim. Hoje ~16% dos cliques iniciam checkout (Meta, 08–14/12) e ~48% de quem inicia termina comprando (placar da casa). O checkout é a etapa onde **metade** de quem já decidiu comprar some. Cada ponto aqui vale mais do que um ponto de CTR, porque a pessoa já pagou o clique e já leu a página.

> Limites da casa que esta aula NÃO muda: **recuperação de Pix está CANCELADA (Léo, 25/11)**, então nada aqui é mensagem atrás de quem não pagou; é só o que a tela do checkout faz enquanto a pessoa ainda está nela. Checkout é da **Kavoo**; a página só o Léo ou a Ana Paula editam; nada muda sem OK; checkout testado ponta a ponta antes de ligar/escalar (03/12).

## 1. O que é
Checkout é o trecho entre o clique em "comprar" e o **pagamento aprovado**. Em infoproduto low ticket no Brasil ele tem 4 telas mentais, mesmo quando é uma página só:
1. **Dados** (nome, e-mail, às vezes CPF e telefone).
2. **Escolha do pagamento** (Pix, cartão, às vezes boleto) e bumps.
3. **Pagar** (no cartão: digitar e aprovar; no Pix: gerar QR → copiar código → abrir o app do banco → colar → confirmar → voltar).
4. **Confirmação** (tela de "pagamento aprovado" + para onde vai o acesso).

O número que manda é **compra paga ÷ checkout iniciado**. Ele se quebra em dois:
- **Pedido gerado ÷ checkout iniciado** (a pessoa preencheu e clicou em pagar).
- **Pago ÷ pedido gerado** (no Pix, quantos QR gerados viraram dinheiro; no cartão, quantos foram aprovados).

Quem só olha o total não sabe se o problema é formulário ou pagamento. São remédios diferentes.

## 2. Por que no celular é diferente
- **O Pix no celular tem uma "troca de app"**: a pessoa sai do navegador, abre o banco, faz login/biometria, cola, confirma e (talvez) volta. Cada troca é uma chance de desistir ou de se distrair. No computador, o QR é lido por outro aparelho; no celular, quase sempre é **copia e cola**. Checkout que mostra o QR grande e o botão "copiar código" escondido está desenhado pro computador.
- **Teclado na tela**: campo errado (e-mail sem teclado de e-mail, CPF sem teclado numérico) e campo que não preenche sozinho (sem `autocomplete`) custam segundos e erros.
- **Navegador do Instagram/Facebook**: quem vem do anúncio está no navegador interno do app. Ele perde sessão, às vezes não volta do app do banco para a mesma aba e não tem os dados salvos do Chrome/Safari. **É o cenário de 100% das nossas vendas pagas** e tem que ser o cenário do teste.
- **Atenção curta**: mensagem do WhatsApp chega no meio do Pix e a compra fica para "depois".

## 3. Como o top 1% faz (prática dos melhores checkouts e da pesquisa de usabilidade)
1. **Menos campos, na ordem certa.** O Baymard Institute mede há anos que o checkout médio pede bem mais campos do que precisa e que "checkout longo ou complicado" está entre os principais motivos de abandono (ver fonte; o número exato muda a cada edição). Em infoproduto: **nome + e-mail** é o mínimo; CPF só se a nota/Pix exigir; telefone opcional ou nada. **Confirmação de e-mail** ("digite de novo") só se a plataforma não tiver correção de domínio; e-mail errado é a causa nº 1 do "não recebi" (aula de 21/12).
2. **Correção de e-mail na hora.** "gmial.com", "hotmal.com", espaço no fim: o checkout sugere "você quis dizer gmail.com?". Isso protege a entrega, não só a venda.
3. **Teclado certo e preenchimento automático.** `type="email"`, `inputmode="numeric"` no CPF/cartão, `autocomplete="name"`, `"email"`, `"cc-number"`. Não é coisa que a gente programa (a Kavoo é que faz), mas é coisa que a gente **confere** no teste.
4. **Pix como primeira opção quando é o que o público usa**, já selecionado ou no topo, com a frase de tempo: "Aprovação em segundos, acesso no e-mail". Cartão logo abaixo, com parcelamento visível só se fizer sentido (em ticket baixo, parcelar costuma confundir mais do que ajudar; o top 1% deixa à vista ou "1x" e não destaca parcela).
5. **Tela do Pix feita pro celular**: botão grande **"Copiar código Pix"** no topo (antes do QR), confirmação "Código copiado ✓", passo a passo de 3 linhas ("1. Copie · 2. Abra o app do seu banco e escolha Pix copia e cola · 3. Volte aqui"), **valor e nome do recebedor** visíveis (o banco vai mostrar o nome do recebedor; se for diferente da marca, explicar antes evita desistência por medo de golpe), **validade do código** dita com clareza e a tela que **atualiza sozinha** para "pagamento aprovado" quando o Pix cai.
6. **Confiança no ponto de pagar, não só na página**: garantia e "acesso imediato (após a aprovação do pagamento)" perto do botão; selo de segurança da plataforma; nada de pop-up, contador ou distração no checkout.
7. **Bump sem atrapalhar**: 1–2 caixas, desmarcadas, texto curto, preço claro, **antes** do botão de pagar e sem empurrar o botão para fora da tela (aulas de 25/11 e 16/12).
8. **Tela de confirmação que entrega**: diz o e-mail para onde o acesso foi, com botão de acesso direto se a plataforma permitir, e onde pedir ajuda. É o fim do checkout e o começo da entrega (aula de 21/12).
9. **Medem cada degrau, por meio de pagamento**: iniciado → pedido gerado → pago, separado em Pix e cartão, todo dia, na mesma fonte.
10. **Testam o checkout como cliente toda semana**, no celular, pelo navegador do Instagram, com e-mail novo, e guardam print com data.

## 4. Números de referência (com fonte e com cuidado)
| Indicador | Referência | Fonte | Leitura pra nós |
|---|---|---|---|
| Abandono de carrinho médio (e-commerce, todos os setores) | ~70% (70,22% na atualização de 28/10/2026) | Baymard, cart abandonment rate (FONTES) | Varejo físico com frete; nosso "carrinho" é mais simples. Serve de teto do problema, não de meta. |
| Motivos de abandono no checkout | custo extra inesperado, exigir conta, checkout longo/complicado e desconfiança com o cartão aparecem no topo | Baymard, mesma página | Em infoproduto sem frete, sobram: **longo/complicado** e **desconfiança**. É onde mexemos. |
| Desistência concentrada no pagamento (Brasil) | pesquisa Visa (Panorama e-commerce 2026) diz que a maioria das desistências online acontece na etapa de pagamento | Times Brasil/Visa, dez/2026 [só título lido, confirmar número] | Bate com o nosso ~48%: o funil vaza no pagamento. |
| Falta do meio de pagamento preferido | 31% dos brasileiros abandonam quando não acham a opção de pagamento | Propmark [só título lido, confirmar] | Pix e cartão cobrem quase todo mundo; não vale abrir boleto sem dado. |
| Velocidade | LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1 | web.dev (FONTES, aula 02/12) | Vale para o checkout também. Medir a URL do checkout, não só a da página. |
| **Placar da casa** | Pix ~85% dos pedidos; ~1 em 5 Pix gerados não pago (nov); compra ÷ início ~48% | UTMify/Kavoo, `infoprodutos/LICOES.md` 23/11 e NUCLEO | Se metade some e o Pix é 85%, **o caminho do Pix no celular é o primeiro suspeito**. |

Números de fora são direção, não meta. **A meta é a nossa linha de base melhorando, na mesma fonte e janela** (lição de 08–14/12).

## 5. Erros comuns
1. **Medir só "compra ÷ início"** e não separar Pix gerado não pago de formulário abandonado. Leva a mexer na página quando o problema é o QR.
2. **Testar no computador ou no Chrome com dados salvos.** O cliente real está no navegador do Instagram, sem nada salvo.
3. **QR grande e "copiar" escondido** no celular.
4. **Nome do recebedor no banco diferente da marca sem aviso**: a pessoa vê um nome estranho no app do banco e desiste com medo de golpe. Com MED 2.0 e o clima de golpe na Meta, isso pesa mais.
5. **Campo a mais "porque sim"** (telefone obrigatório, endereço, CPF sem necessidade).
6. **Pop-up de saída, contador ou "últimas vagas" no checkout**: distrai, e contador falso é vetado na casa (aula 04/12).
7. **Parcelamento em destaque em ticket baixo**: "12x de R$ 2,xx" com juros confunde e pode virar reclamação.
8. **Bump pré-marcado** (proibido na casa) ou bump que empurra o botão de pagar para baixo da dobra.
9. **Tela de "aprovado" que não diz para onde foi o acesso** → vira "não recebi".
10. **Mudar checkout e página ao mesmo tempo** e não saber o que funcionou.
11. **Tratar a "falta de Pix pago" com mensagem atrás do cliente**: na nossa casa isso é a recuperação de Pix, **cancelada pelo Léo**. Não propor.

## 6. Como aplicamos aqui (regras práticas)
1. **Placar do checkout em 2 degraus, por meio de pagamento, em %**: `pedido gerado ÷ checkout iniciado` e `pago ÷ pedido gerado` (Pix e cartão separados), mesma fonte (UTMify; Kavoo quando o robô gravar linha) e janela de 7 dias fechados. Sem os dois degraus, ninguém propõe mudança no checkout.
2. **A compra de teste (D-20261221-professor-3) vira também auditoria do checkout**, sem custo extra. Somar estes 8 checks ao roteiro de 10 minutos, com print:
   1. Feita no **navegador interno do Instagram**, a partir do link da página (não do Chrome).
   2. Quantos campos pede? Quais obrigatórios? (anotar a lista)
   3. Teclado certo no e-mail e no CPF? O e-mail errado de propósito ("gmial") é avisado?
   4. Pix vem primeiro? Botão "copiar código" está acima do QR e confirma a cópia?
   5. A tela diz a validade do código e o passo a passo?
   6. **Nome do recebedor no app do banco** é qual? Bate com o que a pessoa espera (Ana Paula / Mapa / Carnucci)?
   7. Depois de pagar e **voltar** ao navegador do Instagram, a tela atualizou sozinha para "aprovado"? Ou ficou no QR?
   8. A tela final diz para qual e-mail foi o acesso?
3. **Cada "não" do teste vira uma linha sim/não para o Léo**, uma por vez, com print (regra de 10–14/12: um assunto, uma pergunta). O que é configuração da Kavoo vira pergunta ao suporte da Kavoo via Léo, não chute.
4. **Prioridade de conserto** (ordem): (a) e-mail errado sem aviso (quebra venda e entrega), (b) "copiar código" escondido ou tela que não atualiza depois do Pix, (c) nome do recebedor estranho sem aviso, (d) campo a mais, (e) parcelamento confuso.
5. **Texto perto do botão** (já aprovado em 07/12): "Acesso imediato (após a aprovação do pagamento)" + "Garantia de 30 dias". Sem "reembolso", sem contador, sem "de/por". Na tela do Pix, se a Kavoo deixar personalizar: "Copie o código, pague no app do seu banco e volte aqui: o acesso chega no seu e-mail". Qualquer texto novo passa pelo check de texto do NUCLEO (§2.3) e pelo parecer CDC.
6. **Teste de checkout segue a regra do teste de página**: um por vez, 14 dias e 100 compras pela UTMify, tudo que mudou listado; e **não junto com a 032** (a página), para não misturar.
7. **Conta antes de propor** (regra 4 do NUCLEO + correção do Shelby de 21/12): ganho de checkout se calcula sobre a base da mesma fonte. Exemplo de forma (sem número da casa): se `compra ÷ início` sobe de *b* para *b'*, o custo por venda cai `1 − b/b'`, tudo mais igual. De 48% para 55%, o custo por venda cai ~13%. É hipótese, não promessa.
8. **Freio**: mudança no checkout que derrubar `compra ÷ início` por 3 dias fechados em relação à semana anterior volta ao que era (regra de 08–14/12: voltar ao que vendia).

## 7. Perguntas abertas (sem dado hoje)
- A Kavoo mostra no painel "Pix gerado" × "Pix pago"? Exporta? (o robô da Kavoo grava zero linha desde 23/12: ver `CEREBRO.md` ponta 18i).
- Qual o nome do recebedor que aparece no app do banco (Mercado Pago, onde cai o dinheiro)?
- Validade do QR da Kavoo e se a tela atualiza sozinha.
- O checkout pede CPF? Telefone?

## Fontes
- Baymard Institute, abandono de carrinho e motivos (atualizado 28/10/2026): https://baymard.com/blog/cart-abandonment-rate-statistics · usabilidade de checkout: https://baymard.com/blog
- web.dev, limites de LCP/INP/CLS: https://web.dev/articles/defining-core-web-vitals-thresholds
- Visa, Panorama e-commerce 2026 (PDF): https://review.visa.com.br/content/dam/VCOM/regional/lac/brazil/visa-conecta/panorama-ecommerce-2026.pdf · notícia: https://timesbrasil.com.br/empresas-e-negocios/servicos-e-varejo/maioria-das-desistencias-de-compras-online-acontecem-no-pagamento-diz-pesquisa-da-visa/ [páginas não abertas em 25/12: proxy bloqueia; confirmar números]
- Propmark, 31% abandonam sem a opção de pagamento: https://propmark.com.br/mercado/31-dos-brasileiros-abandonam-compras-quando-nao-encontram-opcoes-de-pagamento/ [não aberta; confirmar]
- Consumidor Moderno, checkout brasileiro, abandono, Pix e cartão: https://consumidormoderno.com.br/checkout-ecommerce-brasileiro-abandono-pix-cartao/ [não aberta]
- Mercado Pago, checkout mobile (onde cai o nosso dinheiro): https://www.mercadopago.com.br/blog/otimizacao-checkout-mobile-vender-pelo-smartphone · https://www.mercadopago.com.br/blog/checkout-mobile-reduzir-cliques-compra-celular [não abertas]
- Kiwify, upsell e Pix (comportamento de checkout brasileiro): https://ajuda.kiwify.com.br/
- HTML `autocomplete` e `inputmode` (padrão da web): https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete
- Internas: aulas de 25/11, 02/12, 04/12, 16/12 e 21/12 deste setor; `infoprodutos/LICOES.md` (23/11, 08–14/12); `entregas/D-20261221-professor-3.md`.
