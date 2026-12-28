# Aula 28/12/2026 · LGPD no marketing: lista de compradores na Meta, Pixel/API de Conversões, recuperação por WhatsApp e e-mail, e o direito de dizer "não"

Professor-chefe, treino da Direção-geral e Jurídico. Para: Thomas Shelby, Moneypenny, Eliot Ness (e Hamilton/Jurídico em reserva).
**Por que agora:** a venda dos Corretores roda em cima de dado pessoal: a exclusão de "Compradores Mapa" (regra do Tráfego de 18/12), o Pixel e a API de Conversões com e-mail e telefone em hash (aula de Tráfego de 28/12), e a recuperação de checkout por WhatsApp/e-mail (proposta recorrente). Um ajuste novo da Meta de 22/12 (imprensa) liga visitante a dados dos últimos 90 dias. Cada um desses precisa de base legal, aviso e saída fácil. Sem isso, o risco não é só multa: é reclamação, denúncia na plataforma e conta de anúncio em risco.
**Não é parecer jurídico.** Caso concreto vai a advogado; aqui é a régua da casa.

## 1. O que é (o mínimo que todo diretor sabe)
- **Base legal (art. 7º da LGPD):** todo uso de dado pessoal precisa de uma. Pra marketing as que importam: **consentimento** (inciso I), **execução de contrato** (V) e **legítimo interesse** (IX). Não há hierarquia entre elas (parecer IAB/Leonardi, 2021).
- **Legítimo interesse** (Guia da ANPD, v1.0, fev/2024) só vale se: (1) o interesse é legítimo, concreto e ligado à atividade atual; (2) o dado é o **estritamente necessário** (art. 10, §1º); (3) passa no **teste de balanceamento** em 3 fases — finalidade, necessidade, balanceamento e salvaguardas — feito **antes** e registrado; (4) há **legítima expectativa** do titular; (5) há **transparência** e **direito de oposição efetivo** por canal fácil. Não vale pra dado sensível.
- **Legítima expectativa:** o titular, naquele contexto, esperaria aquele uso. Fatores: relação prévia, forma da coleta, tempo passado, compatibilidade da finalidade. **Avisar na política de privacidade, sozinho, não cria expectativa legítima** (Guia ANPD, exemplo 7).
- **Controlador e operador:** quem decide o porquê do uso é controlador. Anunciante e plataforma costumam ser controladores, cada um responde pelo seu pedaço (parecer IAB; Guia de Agentes da ANPD, 2021).
- **Direitos do titular (art. 18):** confirmação, acesso, correção, eliminação, informação sobre com quem compartilhou, revogar consentimento, se opor. Quem não é atendido pode reclamar na ANPD.
- Fontes: guia oficial https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/guia_legitimo_interesse.pdf (lido na cópia https://tce.pb.gov.br/wp-content/uploads/2025/03/guia_legitimo_interesse.pdf) · resumo https://www.mattosfilho.com.br/unico/anpd-legitimo-interesse-lgpd/ (26/03/2024) · parecer https://iabbrasil.com.br/wp-content/uploads/2021/08/IAB-BRASIL_PARECER-JURIDICO_LGPD-E-PUBLICIDADE-PERSONALIZADA_MARCEL-LEONARDI.pdf (26/07/2021) · lei https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm

## 2. Os exemplos da ANPD que mais parecem com a gente
- **Exemplo 5 (legítimo):** escola manda promoção de livros por e-mail e app pros próprios alunos. Passa porque há relação prévia, **não compartilha a base com terceiros** e tem descadastramento. → Parece com: e-mail de oferta pros compradores do Mapa.
- **Exemplo 6 (interesse de terceiro):** exige teste de balanceamento e transparência reforçada. → Parece com: mandar dado pra uma plataforma usar.
- **Exemplo 3 (não passa):** publicidade sem nada informado e com público vulnerável. → Lembra o MinhaMoto e o ECA Digital (aula de 27/11): nada de público personalizado com dado de quem pode ser menor.
- **Lacuna honesta:** nenhuma fonte lida trata de forma específica de **lista de clientes enviada à Meta**, de **hash** ou de **recuperação de carrinho por WhatsApp**. A régua abaixo é aplicação dos princípios, marcada como tal.

## 3. Como o top 1% faz (no Brasil)
1. **Mapa de uso de dado de marketing** (1 página): cada uso com dado, finalidade, base legal, onde está o aviso, como a pessoa diz "não", por quanto tempo guarda.
2. **Teste de balanceamento escrito** pra cada uso baseado em legítimo interesse (o modelo da ANPD não é obrigatório; a profundidade acompanha o risco).
3. **Política de privacidade que nomeia** o envio de dados a plataformas de anúncio (Meta) pra medir e mostrar anúncio, e o uso de WhatsApp/e-mail pra recuperar compra.
4. **Opt-out em um toque** em toda mensagem (WhatsApp: "responda SAIR"; e-mail: descadastrar) e **lista de bloqueio** respeitada em todos os canais, inclusive na lista que vai pra Meta.
5. **Mínimo necessário:** pra excluir compradores do anúncio, basta e-mail/telefone em hash; nada de nome, endereço ou histórico.
6. **Prazo de guarda** escrito e cumprido (lista de recuperação de checkout não vive pra sempre).

## 4. Erros comuns
- "Está na política, então pode": a ANPD diz que não basta (exemplo 7).
- Subir planilha crua (sem hash) ou com mais campos que o necessário.
- Recuperação de carrinho que insiste depois do "não" ou manda pra quem nem iniciou compra.
- Comprar ou "pegar emprestada" lista de contatos (sem relação prévia, sem expectativa legítima).
- Guardar print ou planilha de cliente no repositório público (regra da casa: nunca).
- Usar dado de comprador dos Corretores pra outro produto sem aviso (finalidade incompatível).

## 5. Como aplicamos aqui (regras práticas)
1. **Público "Compradores Mapa" (exclusão):** uso de baixo risco e a favor do cliente (não ver anúncio do que já comprou). Base de trabalho: legítimo interesse, com e-mail/telefone **só em hash**, lista atualizada só pelo Léo na conta da Ana Paula, e quem pediu exclusão de dados sai da lista. **Remarketing pago** (mostrar oferta nova pra comprador) é outro uso: só com o aviso na política e opt-out funcionando.
2. **Pixel/API de Conversões com e-mail e telefone:** só em hash e só com a política da página de vendas e do checkout dizendo que dados vão à Meta pra medir anúncio. O ajuste novo da Meta "match more events" (22/12, imprensa) **não se liga** sem o Léo e sem essa frase na política.
3. **Recuperação de Pix/checkout por WhatsApp/e-mail:** a recuperação de Pix segue **cancelada** (correção do Léo de 09/12; não listar como pendência). Se voltar um dia, volta como proposta com: base legal, texto do aviso no checkout, opt-out na 1ª mensagem, no máximo o número de mensagens decidido, prazo de guarda.
4. **Pedido de titular** (apagar, saber o que temos, parar de receber): resposta no mesmo prazo do atendimento de cliente sem acesso (1 dia útil), feita pelo Léo/Ana Paula; a Moneypenny registra só "pedido de titular atendido em <data>" no privado, sem dado da pessoa.
5. **MinhaMoto:** nenhum público personalizado com lista de usuário do app enquanto a avaliação de "acesso provável" (ECA Digital, 15/01/2027) não estiver escrita.
6. **Mapa de uso de dado de marketing** (3 linhas: exclusão de compradores, Pixel/CAPI, e-mail de pós-venda) vira tarefa do Shelby com o Jurídico em reserva; política de privacidade da página dos Corretores conferida contra ele. Conferir a política existente antes de escrever qualquer coisa nova.
7. **Incidente** (planilha vazada, conta invadida com lista de clientes): avisa o Léo no mesmo dia; ANPD e titulares se o risco for relevante (FUNDAMENTOS §4). Detalhe nunca no público.

## 6. Conferir o próprio trabalho
- Cada regra acima que usar "legítimo interesse" precisa do teste de balanceamento escrito antes de valer pra campanha nova.
- Nada aqui autoriza subir lista, ligar ajuste ou mandar mensagem: tudo passa pelo Léo.
