# Aula · Segurança das contas da empresa (Google, Meta, Apple) e contingência em viagem

21/12/2026 · professor-chefe · Para: Shelby, Moneypenny e Ness.
**Por que mexe em venda:** uma conta de e-mail costuma abrir a loja, o anúncio, o checkout, o rastreio e o GitHub. Quem perde essa conta para de vender em todos os canais no mesmo dia. O Protocolo depende dos Corretores no ar, e o Léo viaja em 23/12 só com o celular.
**Regra desta aula em repositório público:** aqui fica só o método. Qual conta usa qual fator, telefone, e-mail de reserva, código e buraco achado vão pro privado ou pro cofre de senhas, nunca pra cá.

## 1. O que é
Segurança de conta tem três partes, e a empresa precisa das três:
1. **Porta:** como se entra (senha, código, aparelho, passkey).
2. **Chave reserva:** como o dono volta se perder o celular. É também a porta preferida do ladrão.
3. **Segundo dono:** quem continua operando se o primeiro ficar sem acesso.

Recuperar a conta toda semana não é rotina: é sinal de que a porta normal não funciona pro dono (senha esquecida, aparelho não reconhecido, vários aparelhos) ou de que há outra pessoa tentando. Nos dois casos se resolve a causa.

## 2. Números e fatos com fonte
| Fato | Fonte |
|---|---|
| Mudança de telefone, e-mail ou fator no Google **pode levar até 7 dias pra valer**; passkey ou chave confiável acelera | [OF] https://support.google.com/accounts/answer/7684753 |
| Depois de trocar a recuperação, o Google pode mandar código **ao dado antigo por 7 dias** | [OF] https://support.google.com/accounts/answer/183723?hl=en |
| Contato de recuperação: o convite vale 7 dias e, aceito, ainda há **7 dias** até poder ser usado; até 10 contatos; ele não vê a conta | [OF] mesma página e https://blog.google/innovation-and-ai/technology/safety-security/world-password-day-2026 |
| Ordem de força do segundo fator: chave de segurança > aviso no aparelho > código por SMS | [OF] https://support.google.com/accounts/answer/46526?hl=en |
| Contra ataque **direcionado**: SMS segura 76%, aviso no aparelho 90%, chave de segurança não teve vítima no estudo (2019, dado antigo) | [OF] https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html |
| Aviso de método de recuperação suspeito: **30 dias** pra confirmar ou recusar | [OF] https://support.google.com/accounts/answer/6294825?hl=en |
| Meta: conta em portfólio **que anuncia** tem Proteção Avançada obrigatória (2FA ou passkey) e não consegue sair | [OF] https://www.meta.com/help/meta-account/1791497342067051/ |
| Meta: recomendado **2 pessoas ativas** com controle total, no máximo ~10; tirar quem não entra há 90 dias e quem não tem 2FA | [espelho da ajuda da Meta] https://support.chatarchitect.com/books/meta-business-portfolio-setup/page/best-practices-for-making-a-business-portfolio-more-secure |
| Apple: recuperação de conta pode levar **vários dias ou mais**; o suporte não encurta | [OF] https://support.apple.com/en-euro/118574 |
| Apple: chave de recuperação tem 28 caracteres, **desliga** a recuperação normal e, se perdida, tranca a conta pra sempre | [OF] https://support.apple.com/en-lamr/109345 |
| Apple Developer: só o titular (Account Holder) transfere a titularidade | [OF] https://developer.apple.com/support/account-holder-transfer/ |

Relato de usuário, não confirmado pelo Google: quem rouba uma sessão aberta pode trocar senha, telefone e passkey (https://discuss.ai.google.dev/t/google-cloud-and-ai-studio-takeover-why-can-attackers-replace-every-security-factor/171799). Serve de alerta pra encerrar sessões velhas, não de fato.

## 3. Como o top 1% faz
- **Mapa de contas** (privado): cada conta que segura venda, quem é o dono, quem é o segundo dono, qual fator, quando vence o pagamento.
- **Dois donos de verdade** em Google Play, App Store Connect, portfólio da Meta, checkout, domínio e GitHub. Segundo dono que nunca entrou não conta: ele testa o acesso.
- **Passkey no celular que viaja + um segundo caminho** fora dele (outra passkey ou chave, códigos de backup guardados fora do celular).
- **Nada que mude na véspera.** Fator novo entra 7 dias antes de viajar; na véspera só se testa e se soma, nunca se remove o que funciona.
- **Todo aviso de segurança é respondido** com "fui eu" ou "não fui eu" no mesmo dia.
- **Acesso de ferramenta com o menor poder possível:** relatório lê, não escreve; aplicativo que ninguém usa perde o acesso.

## 4. Erros comuns
1. Trocar telefone ou senha na véspera da viagem e cair na espera de 7 dias em outra cidade.
2. Guardar os códigos de backup só no celular que pode ser perdido.
3. Usar a recuperação de conta como jeito normal de entrar. O aviso de invasão real passa despercebido no meio dos falsos.
4. Ligar a chave de recuperação da Apple sem guardar o papel.
5. Entrar em Wi-Fi ou computador de hotel com a conta principal.
6. Abrir link de "sua página será bloqueada". A Meta não pede senha por mensagem; pagar "contato interno" pra recuperar conta é golpe.
7. Trocar a senha e deixar abertos os aparelhos desconhecidos.
8. Escrever em repositório público qual conta está frágil.

## 5. Como aplicamos aqui
**Só o Léo e o Davi mexem em senha, código e fator. Agente nunca pede, digita nem guarda.**

### Lista de 15 minutos antes de 23/12 (Léo, no celular que vai viajar)
1. Google → Segurança → **eventos recentes e aparelhos**: marcar "fui eu" ou "não fui eu"; sair dos aparelhos que não reconhece.
2. Conferir que o telefone de recuperação é o número que **vai na viagem** e recebe SMS. Se precisar trocar, fazer **já** e levar também o acesso ao antigo.
3. Criar passkey no celular da viagem, sem remover os fatores atuais.
4. Gerar os códigos de backup e guardar em papel ou com o Davi, fora do celular.
5. Convidar o Davi como contato de recuperação. **Só passa a valer 7 dias depois do aceite:** não conta com ele nos primeiros dias da viagem.
6. Testar: sair e entrar de novo no celular, ainda em casa, com o outro aparelho aberto.

### Lista do Davi (mesmo dia)
7. Provar que entra como administrador em Play Console, App Store Connect, GitHub e portfólio da Meta **com a conta dele**. Onde não entra, o Léo dá o acesso antes de viajar.

### Se a conta cair durante a viagem
1. Não abrir vários pedidos de recuperação: na Apple isso pode aumentar a espera.
2. Davi assume com a conta dele; campanha segue como está, sem mexer em verba.
3. Tentar de aparelho e rede já conhecidos.
4. Só depois de voltar: trocar senha, sair de todos os aparelhos, revisar apps com acesso, conferir regras de encaminhamento do Gmail e usuários novos no portfólio da Meta.

### Regras pros agentes
- **Moneypenny:** aviso de recuperação ou login novo vai ao Léo no dia como sim/não ("foi você?"). O estado fecha com a resposta dele, nunca por suposição. Duas recuperações em 30 dias já viram pedido de causa, sem esperar a próxima.
- **Shelby:** viagem de sócio abre esta lista **10 dias antes**. Em 2026 ela chegou a 2 dias da viagem: tarde pra tudo que leva 7.
- **Ness:** no treino mensal, conferir se há dois donos provados por plataforma (sim/não no privado).
- Todos: detalhe de fragilidade fica no privado.

## 6. Não confirmado
- Prazo de recuperação com Proteção Avançada do Google: a página só fala em "passos extras". Não ligar na véspera da viagem.
- Regras de Conta Google de empresa (Workspace) podem ser diferentes das de conta pessoal.
