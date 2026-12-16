# Aula 16/12/2026 · Order bump em plano único: quais, quanto, em que ordem e com que texto

Para: Grant Cardone (mkt). Cópia útil: Turing (leitura) e Shelby (check de promessa).
Por que importa agora: desde 03/12 a oferta dos Corretores é um plano só + bumps. Com menos valor na frente, **o ticket virou trabalho do bump**. Completa a aula de 25/11 (o que é bump, upsell, downsell); não repete.
Legenda: **[VEND]** fonte que vende checkout (direção, nunca meta) · **[CASA]** dado nosso, só em % (origem no privado) · **[CALC]** conta feita aqui com preço público.

## 1. O que é, em uma linha
Bump bom é o **próximo problema** do comprador, resolvido por um valor que ele não precisa pensar, aceito antes de pagar. Bump ruim é pedaço da oferta principal vendido de novo.

## 2. A primeira regra: mapa de entrega antes do bump
Antes de escrever o texto, montar esta tabela e só seguir se a coluna final for "não":

| Item do bump | Quem já recebe? | % dos pedidos que já levam | Repetido? |
|---|---|---|---|
| ex.: 3 PDFs complementares | quem compra "Mapa Visual + Materiais Complementares" | ver UTMify, vendas por produto | **sim, pra esse grupo** |

**Caso da casa (15/12).** O bump proposto, "Kit Pós-Proposta", junta os 3 PDFs complementares. A leitura de "vendas por produto" da UTMify mostra que o item **"Mapa Visual + Materiais Complementares" continuou saindo depois de 03/12**: foi ~2/3 dos pedidos na semana de 02 a 08/12 e ~2/3 no dia 08/12 [CASA]. Esses compradores já recebem os 3 PDFs (decisão de 08/12). Oferecer o Kit a todo mundo cobraria duas vezes a mesma coisa: reclamação, devolução e risco de CDC (arts. 30 e 37).
**O que não sabemos:** se o item "+ Complementares" ainda é um segundo plano, um bump ou só o nome antigo no checkout. Nem a decisão de 03/12 ("um plano só") nem a UTMify respondem. Quem responde é o checkout aberto ou o Léo.

**Três saídas, conforme a resposta:**
1. "+ Complementares" **já é bump ou segunda opção:** o Kit não entra. O trabalho é melhorar o texto do que já existe.
2. **Não existe mais no checkout** e a UTMify mostra nome antigo: conferir o que esses compradores receberam e só então lançar os complementares como **primeiro bump**, com os 5 itens (3 PDFs + 2 planilhas), não só 3.
3. **Existe em um checkout e não no outro:** o Kit só aparece no checkout de quem não leva os complementares.

## 3. Quais bumps e em que ordem
- **Critério de escolha (nota de 0 a 2 em cada):** resolve o passo seguinte? usa na mesma semana? entende só pelo nome? não repete nada? entrega automática pronta? Abaixo de 7, não entra.
- **Ordem:** o mais aceito em cima. Plataformas tratam isso como campo próprio (na Cakto, `position` menor aparece primeiro): https://docs.cakto.com.br/api-reference/order-bumps/create. A Kavoo precisa ser conferida no painel.
- **Quantos:** Hotmart recomenda começar com 1 e diz que 3 ou mais causam paralisia de escolha [VEND]; HeroSpark aceita até 5, mas manda validar o primeiro antes do segundo [VEND]. **Nós já temos 4 e vendem** (Léo, 23/11: "todos validados"). Então não é cortar por regra de blog: é **testar 4 contra 2**, e um bump novo entra **no lugar** do menos aceito, nunca como quinto.
- **Nosso sinal:** Cálculos do Mercado Imobiliário e Dicionário Visual são os dois mais levados nas leituras de novembro e dezembro; Perfis e Carisma ficam atrás [CASA, amostra pequena]. Isso responde o "não sei qual é o menos vendido" da proposta de 15/12.

## 4. Quanto cobrar
| Regra | Fonte | No nosso preço de frente (R$ 27,90) |
|---|---|---|
| 10% a 25% da frente; acima de 30% vira nova decisão | Hotmart, 15/06/2026 [VEND] | R$ 3 a R$ 7 |
| 20% a 40% da frente | HeroSpark, 11/11/2026 [VEND] | R$ 6 a R$ 11 |
| O que já praticamos | página (público) | R$ 12,90 e R$ 14,90 (46% a 53%) |

O exemplo da própria HeroSpark quebra a regra dela: bump de R$ 19 numa frente de R$ 27. **Leitura:** porcentagem serve pra frente cara; em ticket baixo o que conta é o valor absoluto parecer troco perto do ganho. Não baixar preço porque um blog mandou.
**A conta que decide preço é receita por pedido, não aceite:** `aceite × preço líquido`. A R$ 14,90 com 20% de aceite rende R$ 2,98 por pedido; a R$ 9,90 precisa de **30%** pra empatar [CALC]. Só baixa quem ganha nessa conta.
Hotmart: aceite acima de 70% = preço baixo demais.

## 5. O texto do bump
Estrutura (2 a 3 frases, Hotmart [VEND]): **nome que diz o resultado → quando usa → o que é (formato e tamanho) → preço.**
- Ruim: "Leve também nosso material extra exclusivo".
- Bom (exemplo pra aprovar, conteúdo conferido na ficha): "Cálculos do Mercado Imobiliário na Prática. Pra quando o cliente perguntar quanto dá de entrada, FGTS e despesas. 45 páginas em PDF, com casos e gabarito. R$ 14,90."
- **Riscado ("de R$ 19,90") só com venda provada a esse preço.** As fontes recomendam o riscado; a nossa regra (CDC/Conar, aula de 04/12) vale mais.
- Nunca pré-marcado; nunca "feche mais"; contagem de páginas conferida no PDF.
- O nome do bump é igual no checkout, no e-mail e no arquivo: é assim que o suporte acha a compra.

## 6. Como medir sem se enganar
1. **Três números por semana, em %:** pedidos com ao menos 1 bump · aceite de cada bump · ticket líquido em índice (novembro = 100). Vendas por produto da UTMify somam **itens**, não pedidos: "bumps por pedido" não é "pedidos com bump".
2. **Referência da casa [CASA]:** bumps por pedido ficou perto de 0,4 a 0,5 nas semanas de novembro, caiu pra ~0,25 na semana da CBO (02 a 08/12) e foi ~0,6 no 1º dia do ABO. Ou seja, **o aceite mexe com o público que o anúncio traz**. Comparar bump só com a mesma estrutura de campanha.
3. **Ticket:** na semana de 08 a 14/12 ficou ~15% abaixo da última semana de novembro [CASA]. Parte é a frente mais barata.
4. **Tamanho da amostra [CALC, 90% de confiança, 80% de poder]:** detectar aceite indo de 40% pra 60% pede ~80 pedidos por versão; de 40% pra 50%, ~300. No volume de hoje, só dá pra ler **mudança grande**. Ajuste fino de palavra não se testa agora.
5. **Freio:** se `compra ÷ início de checkout` cair, com a mesma fonte, o bump novo é o primeiro suspeito e sai. O Cardone propôs 5% relativo (15/12): serve de alerta, não de prova, porque a amostra de 7 dias não enxerga diferença tão pequena.
6. Sem teste A/B na plataforma, é antes × depois: anotar data e hora da troca e não mexer em mais nada.

## 7. Quanto vale
Cada +10 pontos em bumps por pedido, a preço médio de R$ 13,90, soma R$ 1,39 por pedido, **5% do preço da frente**, sem gastar mais em anúncio [CALC]. Ir de 0,4 pra 0,7 bump por pedido soma ~15%: recupera, no papel, a queda de ticket. É meta de trabalho, não previsão.

## 8. Erros comuns
1. Vender no bump o que parte dos compradores já recebe (nosso caso).
2. Quinto bump em vez de trocar o pior.
3. Julgar pelo aceite e esquecer `aceite × preço`.
4. Trocar bump, preço e página no mesmo dia.
5. Bump sem entrega automática: cada venda vira chamado.
6. Copiar porcentagem de blog de quem vende checkout como se fosse estudo.

## 9. Como aplicamos aqui
1. **Hoje:** o "Kit Pós-Proposta" sai do pacote da 032 até existir resposta sobre "+ Complementares". Os outros 8 itens da 032 não dependem disso.
2. **Pergunta única ao Léo:** "No checkout de hoje, 'Mapa Visual + Materiais Complementares' ainda aparece pra escolher? (sim/não)".
3. Se entrar bump novo, ele **substitui** Carisma ou Perfis (os dois menos levados), nunca soma.
4. Página e bump em semanas separadas: primeiro a 032, depois o bump.
5. Todo bump novo leva a tabela da §2 preenchida dentro da entrega. Sem ela, o Shelby devolve.
6. Nada muda em página ou checkout sem o Léo ou a Ana Paula.

## Fontes
- Hotmart, 15/06/2026: https://hotmart.com/pt-br/blog/order-bump-da-hotmart (lida em 16/12)
- HeroSpark, atualizado em 11/11/2026: https://herospark.com/guias/esteira-de-ofertas (lida em parte; o aceite de 30% que ela usa é "referência conservadora", não dado dela)
- Cakto, API de order bump: https://docs.cakto.com.br/api-reference/order-bumps/create (lida em 16/12)
- Não abriram em 16/12: ajuda da Hotmart (corpo vazio), SamCart e Focus Digital.
- Casa: `agencia/memoria/decisoes.md` (03/12 e 08/12), `agencia/estudio/produtos/corretores.md` §1, `agencia/demandas/entregas/D-20261215-master-3.md`; privado: `dados/utmify/` (25/11, 29/11, 08/12 e 09/12), `desempenho/NOTAS.md` (14/12).
