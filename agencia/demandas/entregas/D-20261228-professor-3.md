# D-20261228-professor-3: mapa de uso de dado de marketing + política de privacidade dos Corretores (Thomas Shelby, 30/12/2026)

Base: aula `conhecimento/areas/direcao-geral/aulas/2026-12-28-lgpd-no-marketing-publico-de-clientes-pixel-e-recuperacao.md` (Guia de Legítimo Interesse da ANPD, fev/2024; LGPD art. 7º e 18). Não é parecer jurídico. Nenhum dado de cliente neste arquivo.

## (1) Mapa de uso de dado de marketing (3 linhas)
| Uso | Finalidade | Base legal (de trabalho) | Onde está o aviso hoje | Como a pessoa diz "não" | Guarda |
|---|---|---|---|---|---|
| Exclusão "Compradores Mapa" (lista de e-mail/telefone em hash enviada à Meta, só o Léo sobe) | Não mostrar anúncio do que a pessoa já comprou | Legítimo interesse (relação prévia, dado mínimo, a favor do cliente). **Falta o teste de balanceamento escrito** | **Não verificado** (política não lida, ver 2) | Pedir ao e-mail de suporte; Léo tira da lista na próxima atualização | Lista só dos compradores ativos; **prazo ainda não definido** |
| Pixel + API de Conversões (e-mail/telefone em hash na compra) | Medir venda de anúncio e otimizar entrega | Legítimo interesse (medição); consentimento se o banner/cookie do site assim exigir. **Teste de balanceamento escrito falta** | **Não verificado** | Sem consentimento de cookie, sem evento; pedido de exclusão por e-mail | Guarda é da Meta; nós não guardamos hash |
| E-mail de pós-venda (entrega do acesso, aviso de garantia) | Cumprir a venda (acesso, arrependimento) | **Execução de contrato** (V) no que é entrega e garantia; oferta nova de outro produto exigiria aviso + descadastro (exemplo 5 da ANPD) | Corpo do e-mail e política: **não verificado** | Descadastro em um toque em qualquer e-mail que não seja de entrega | Enquanto durar o prazo de garantia e a obrigação fiscal; **prazo não definido** |
Remarketing pago pra comprador e recuperação de Pix/WhatsApp **não estão neste mapa**: o primeiro só com aviso e opt-out (aula §5.1), o segundo está cancelado (Léo, 09/12).

## (2) A política de privacidade da página dos Corretores: **não consegui ler**
- Tentei abrir `https://mapavisualdofechamentoimobiliario.online/` (URL do repositório: aulas/infoprodutos/2026-12-02-pagina-de-vendas...). O ambiente bloqueou a leitura da página ("permissão não respondida"). A política e o checkout (Kavoo) também não abriram daqui. **Resposta honesta: não sei se a política cita o envio de dados à Meta. Não cito frase nenhuma.** O repositório só tem o rodapé proposto de 07/12 ("... Termos de uso e política de privacidade", D-20261207-master-3 l.36), que **não cita Meta**.
- O que isso trava: pela aula §5.2, o ajuste "match more events" e qualquer lista/hash novo **não se ligam** sem essa frase. O que já roda (exclusão e Pixel/CAPI) fica na dúvida até alguém ler a política.

## (3) Sim/não pro Léo, com o texto proposto (2 frases)
**Pergunta: "Posso mandar o texto abaixo pro Léo/Ana Paula pôr na política de privacidade da página e do checkout dos Corretores, e o Léo confere que a política já existente está online? (sim/não)"**
> "Usamos o seu e-mail e telefone (convertidos em código, o chamado hash) para medir e melhorar os nossos anúncios na Meta e para não mostrar anúncio de um produto que você já comprou. Para pedir que não usemos os seus dados assim, escreva para o nosso e-mail de suporte; atendemos em até 1 dia útil."
- Recomendação: **sim**, e depois do texto no ar o Léo me manda o link/captura da política pra eu conferir a frase (item 2). Texto de política vale mais com **advogado** (Hamilton/Jurídico em reserva) porque a base legal de legítimo interesse sem teste escrito é o ponto frágil; recomendo pedir a revisão de 1 hora dele, não adiar o texto por isso.
- Enquanto sem resposta: nada de lista nova, nada de "match more events", nada de remarketing pago.

## Como aproxima da meta
Reclamação por uso de dado sem aviso é risco direto pra conta de anúncio que paga o Protocolo; a frase de 2 linhas custa zero e libera o Portão S da 053 sem susto.
