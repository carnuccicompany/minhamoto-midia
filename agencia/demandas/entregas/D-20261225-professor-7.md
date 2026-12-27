# D-20261225-professor-7 · 8 checks de checkout no celular somados à compra de teste (Grant Cardone, 27/12/2026)

Anexo da `entregas/D-20261221-professor-3.md` (§1, roteiro de 10 minutos). Base: aula `conhecimento/areas/infoprodutos/aulas/2026-12-25-checkout-no-celular-do-inicio-a-compra-paga.md` §6.2. Nada foi comprado, enviado, mudado na Kavoo ou na página. Sem pergunta nova: vale a pergunta já aberta na D-20261221-mkt-1 (sim/não da compra de teste).

## 1. Roteiro de 10 minutos, agora com os 8 checks
Mesma compra, mesmo tempo, mesmo gasto (1 plano + 1 bump no Pix). O que muda: a compra sai do **navegador interno do Instagram** e cada check tem "anote" e **print**.

| Min | Faça | Anote | Print |
|---|---|---|---|
| 0 | Mandar o link da página pra si mesmo no Instagram (Direct) e abrir **por lá**, aba nova, Gmail que nunca comprou. Não usar Chrome/Safari. **[check 1]** | hora; "abriu no navegador do Instagram: sim/não" | tela da página já dentro do Instagram |
| 1 | Clicar em comprar e **contar os campos** do checkout. **[check 2]** | lista: campo, obrigatório ou não (nome, e-mail, CPF, telefone...) | tela do formulário inteira |
| 1–2 | Tocar no campo e-mail e no CPF. Digitar o e-mail com erro de propósito (`teste@gmial.com`) e sair do campo. **[check 3]** | teclado de e-mail e numérico: sim/não; a tela avisou o erro / sugeriu gmail.com: sim/não. Depois corrigir pro e-mail certo | print do teclado e do aviso (ou da falta dele) |
| 2 | Escolher pagamento + 1 bump. **[check 4]** | Pix vem primeiro ou já marcado? "Copiar código" está **acima** do QR? aparece "código copiado ✓"? | print da tela do Pix, do topo até o QR |
| 2–3 | Olhar a tela do Pix. **[check 5]** | diz a validade do código? tem passo a passo? | mesmo print do check 4 (ou rolar e tirar outro) |
| 3 | Copiar o código, abrir o app do banco, colar. **Antes de confirmar**, ler o recebedor. **[check 6]** | nome do recebedor exato; valor; bate com Ana Paula / Mapa / Carnucci: sim/não | print do app do banco antes de pagar |
| 3–4 | Pagar, **voltar** ao navegador do Instagram sem recarregar. **[check 7]** | em quantos segundos a tela virou "aprovado" sozinha? ou ficou no QR? (precisou recarregar: sim/não) | print da tela ao voltar |
| 4 | Tela final. **[check 8]** | diz pra qual e-mail foi o acesso? tem botão de acesso? tem onde pedir ajuda? | print da confirmação |
| 4–10 | Segue a professor-3: e-mail (minutos, pasta), link, senha, PDF principal/complementares/planilhas/bump abrem no celular, painel Kavoo (reenviar acesso, registro de envio) | como na professor-3 §1 | como na professor-3 |

- O banco mostra o recebedor antes do "confirmar"; **não vale pagar sem ler o nome** (check 6 só existe nesse segundo).
- Se o navegador do Instagram não abrir o link ou o Pix não voltar à mesma aba, isso **é** o achado: anotar e seguir.
- Hora do Pix pago continua indo pro Turing pra a venda não contar como anúncio.

## 2. O que cada "não" vira
Uma linha sim/não por vez pro Léo, com print, na ordem da aula §6.4: (a) e-mail errado sem aviso; (b) "copiar código" escondido ou tela que não atualiza depois do Pix; (c) nome do recebedor estranho sem aviso; (d) campo a mais; (e) parcelamento confuso. Configuração da Kavoo vira pergunta ao suporte da Kavoo via Léo, não chute. Nada disso mexe em recuperação de Pix (cancelada em 25/11) nem na página (só Léo/Ana Paula).

## 3. Placar do checkout em 2 degraus (linha semanal, em %)
Janela: 7 dias fechados. Fonte no nome da linha.

| Linha | Pix | Cartão |
|---|---|---|
| `pedido gerado ÷ checkout iniciado` (UTMify) | **sem dado** | **sem dado** |
| `pago ÷ pedido gerado` (UTMify; Kavoo se o robô gravar) | **sem dado** | **sem dado** |

- **Por que sem dado:** o repositório público não tem essas duas linhas separadas por meio de pagamento (`dados/` traz só custo por venda e lucro em % do teto no relatório de 21/12; o carnucci-dados não está aberto nesta rodada). Os únicos números da casa são os antigos da aula: compra ÷ início ~48% e Pix ~85% dos pedidos (LICOES 23/11), que **não** são os dois degraus nem separam Pix de cartão. Não os repito como placar.
- **De onde viria:** (1) UTMify, dashboard de vendas filtrado por método de pagamento, status "aguardando pagamento" (pedido gerado) e "pago", e o evento de checkout iniciado do pixel; a leitura da UTMify caiu de novo em 26/12 (CEREBRO, item 2), então depende de ela voltar; (2) Kavoo, lista de vendas por status/método, quando o robô voltar a gravar (zero linhas desde 23/12, CEREBRO 18i).
- **Quem preenche:** Turing, na linha da D-20261224-mkt-2, quando a UTMify estiver logada; eu confiro a conta antes de citar. Até lá a meta é só "ter a linha", sem alvo inventado.
- Freio (aula §6.8): mudança de checkout que derrubar `compra ÷ início` por 3 dias fechados volta ao que era.

## 4. Conferência
- 8 de 8 checks da aula §6.2 presentes, cada um com "anote" e print; navegador do Instagram é o ponto de partida (check 1).
- Sem pergunta nova ao Léo. Sem número da casa inventado.
- Impacto em venda: o checkout perde ~metade de quem já decidiu comprar (linha de base antiga); a compra de teste que já era necessária pra entrega passa a dizer também **onde** a tela vaza, sem custo extra. Em moeda forte (gringa): o mesmo roteiro serve de molde pra qualquer checkout novo em outro idioma.
