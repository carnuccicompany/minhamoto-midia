# Decisões do Léo e do Davi (memória da empresa)

Todo agente lê este arquivo antes de começar. Decisão registrada aqui vale até o Léo ou o Davi mudarem. Ninguém propõe de novo o que já foi decidido, a não ser com fato novo (e diz qual é o fato novo).
Formato: data · decisão · contexto. Mais recente em cima. Repositório público: nada de valores em R$, segredo ou dado de cliente.

## 2026-11-26 (decisão do Léo + registro do Shelby)
- **Tráfego (Léo, 26/11):** MinhaMoto começa com tráfego pra landing → loja. A campanha otimiza IC (clique pra loja, pixel novo). Venda por anúncio no AppsFlyer (OneLink da landing recebe as UTMs; Android exato, iOS parcial); conferir o total no RevenueCat. A/B com campanha de app direto pra loja fica pra depois (a semana-ponte iOS do Escobar foi substituída).
- **Compra do app agora chega na Meta (QG, 26/11, registrado em `conhecimento/areas/trafego/LICOES.md`):** o AppsFlyer passou a repassar compra (rc_initial_purchase/renewal → fb_mobile_purchase) e cadastro (af_complete_registration) pra Meta, iOS e Android. Isso fecha o 6º portão do Turing (Meta ligada ao AppsFlyer); falta só ver "Compra" aparecer no dataset do app. UTMify nunca vê venda de dentro do app; a fonte é Meta Events Manager + AppsFlyer + RevenueCat.
- **Shelby, 26/11:** régua do 1º ciclo é custo por assinante pago (IC só dá volume); nenhuma verba até o Léo aprovar. Ver `conselho/rodadas/2026-11-26/master.md`.

## 2026-11-25 (registro da conversa principal)
- **Norte da empresa (Léo, 25/11):** a meta final é migrar a Carnucci pra gringa e vender muito em dólar, euro e libra (EUA e Europa). O foco sempre vai ser levar o máximo possível pra fora; cada agente trabalha pra Léo e Davi chegarem lá e poderem morar em outro país. Está no topo de `merito/CULTURA.md`; números no privado (`metas/norte-gringa.json`).
- **Recuperação de Pix dos Corretores cancelada (Léo, 25/11):** não propor de novo sem ele pedir.
- **Agentes enxutos (Léo, 25/11):** Vigia 2x/dia (8h39 e 21h09); Conselho seg e qui; Mesa de Demandas qua + sob demanda (P1/atrasada); avaliações 1x/dia; treino seg/qua/sex. Agente só trabalha quando outro pede.

## 2026-11-24 (registro do Shelby, ronda do Conselho)
- **Preço (Léo, 24/11):** em anúncio, post e vídeo PODE "R$19,90"; NÃO pode "por mês". Exceção da Apple (diretriz 2.3.14): imagens e vídeos promocionais dentro da App Store não levam preço. Está em DESIGN-MINHAMOTO.md.
- **Canal do Shelby v2 (Léo, 24/11):** bilhete de decisões em dia útil às 9h só se houver decisão nova; plano da semana na segunda 8h41; fechamento na sexta 19h17; fechamento do mês no dia 1; WhatsApp como canal principal (a montar); um briefing só pros dois, com dupla assinatura. Texto em `canal/CANAL-SHELBY.md`.
- **Biblioteca dos diretores (Léo, 24/11):** já registrada abaixo.
- **Conectado em 23/11 (cadastro/itens.json):** RevenueCat, AppsFlyer, Meta Ads (duas contas) e App Store Connect ligados; Play parcial; UTMify e TikTok pendentes no cadastro. Fonte que falta é a **ponte de resumo em %** do carnucci-dados, pendência do QG (PENDENCIAS.md), não decisão do Léo.
- **Correção pequena do Shelby (24/11):** `scripts/insights.py` ganhou o alcance 28d por formato (só leitura, sem chave nova, reversível); coleta diária das 23h41 já aprovada em 23/11.
- **Texto de garantia dos Corretores (Shelby, 24/11):** "Garantia de 30 dias" aprovada sem a palavra "reembolso" até o Léo confirmar os termos da Kavoo. Parecer no fim de `demandas/entregas/D-20261123-mkt-2.md`.

## 2026-11-23 (registro do Shelby, ronda do Conselho)
- **Já respondido pelo Léo em 23/11 (conhecimento/):** a venda dos Corretores é pela Kavoo, tracking pela UTMify; a garantia da página é de 30 dias; a meta de assinantes é em degraus (alvo do império = degrau 4), números só no privado; o custo máximo por assinante já está definido no privado; a BM só de anúncios (contingência) foi adiada em 18/11. Diretor não repete essas perguntas ao Léo.
- **Corretores (Léo, 23/11):** teste de 6 estilos novos × 3 criativos, começando por Historinha, Quiz e Split-screen; recuperação de Pix adiada. Sem Black Friday (19/11) segue valendo.
- **Instagram do MinhaMoto (@minhamotoapp) está com link bloqueado (bio e stories)** (Léo, 23/11, 07-canais). Antes de verba, o destino do anúncio é conferido (D-20261123-master-1).
- **Coleta de insights agora diária** (Shelby, 23/11, correção pequena e reversível): `insights.yml` roda todo dia às 23h41 BRT, depois do slot das 21h. Nenhuma chave nova.
- **Repositório público limpo (Shelby, 23/11):** saíram do texto e-mails pessoais do Léo e da empresa, o número do WhatsApp (que o guia manda passar só por e-mail) e a relação familiar da expert dos Corretores. O histórico do git ainda guarda os e-mails e o telefone; reescrever histórico é do Léo (decisão na pauta só se ele quiser).

## 2026-11-22 (registro do Shelby, ronda do Conselho)
- ~~**O app MinhaMoto NÃO tem teste grátis** (decisão do Léo em 20/11)~~ → **ATUALIZADO 30/11 (Léo):** o app TEM teste grátis de 7 dias (a pessoa cadastra o cartão e começa o teste; RevenueCat mostra os testes desde 26/11). A medida principal do tráfego passa a ser **teste iniciado** (cartão cadastrado), por campanha, e depois teste → pago. Antes de escrever "grátis" ou "7 dias" em anúncio, loja ou roteiro, confirmar com o Léo se pode usar na comunicação.
- **Black Friday:** a decisão de 19/11 ("não preparar oferta") vale também pros Corretores até o Léo dizer o contrário.
- **Dono da porra toda** (20/11) segue valendo: correção pequena é do Shelby, que corrige e cobra sem perguntar. Ver `diretoria/01-direcao-geral.md`.

## 2026-11-20
- **Batismo dos subagentes feito pelo Thomas Shelby:** os 40 subagentes do livro.json ganharam nome (critério do Léo, decisão de 19/11). Tabela com setor, função, nome e porquê em agencia/merito/batismo-2026-11.md. A função segue em `funcao`; memórias atualizadas com o nome novo.

## 2026-11-20
- **Pets com sistema de recompensa:** Marnevali (fênix) solta fogo pro diretor que fez trampo foda e passa acuada com quem fez trampo fraco; Carnucci (panda) sobe na mesa de quem mandou bem pra ganhar carinho. Gera gorjeta de XP e C$. Todo mundo ama os pets e não quer decepcionar a Marnevali. Fênix menor. Regras em agencia/merito/README.md, seção Os pets.
- Subagentes batizados pelo Shelby (agencia/merito/batismo-2026-11.md).

## 2026-11-19
- **Black Friday:** NÃO vamos preparar oferta de Black Friday. (Resposta à decisão 1 do Conselho de 19/11.)
- **Direção visual A/B:** ainda NÃO liberada. O Léo vai verificar os vídeos A1/A2/B1/B2 antes. Produção diária e vídeos continuam parados até ele liberar. (Decisão 2.)
- **Falha ao sincronizar no Android:** o Davi corrige mais pra frente, não antes da build de 23/11. (Decisão 3.)
- **Notificações no celular:** só o que for realmente importante pro Léo decidir ou fazer. Rotina, "tudo ok" e informativo não notificam: a tarefa termina com "Sem novidade."
- **Nomes dos subagentes:** quem batiza é o Thomas Shelby, com o mesmo critério que o Léo usou nos diretores: nome de personagem, artista, historiador ou personalidade muito foda de qualquer área (esporte, dinheiro, finanças, fama, cinema, ciência, guerra, história...). Vale também pra todo agente novo e herdeiro.
- **Competição:** clima de competitividade total. Qualquer agente pode tomar o lugar de outro, inclusive de diretor, se mostrar mais resultado com prova. Regras em agencia/merito/README.md, seção "Competição".
- **Memória:** todo agente lembra de tudo: decisões, conversas, reuniões, feedback. Regras em agencia/memoria/README.md.
- Piloto do Sistema de Mérito começa já (sem esperar 2 semanas). Teto: saldo sem teto; bônus até C$ 100/semana por agente.
- Mecanismo do herdeiro aprovado.
- Estoque com marcas e preços reais; ambiente liberado pra beber, comer e fumar.

## 20/11/2026 (12h35) — Boletim, meta, padrão da casa e broches
- Boletim semanal de cada agente (stats, o que produziu, o que deixou a desejar, potencial, parecer, elogio sugerido). Léo e Davi veem tudo; diretor vê a equipe; Shelby vê os diretores.
- Meta de assinantes pagos novos por semana. O número vem do Léo (ainda não deu). Número absoluto fora do repo público.
- Meta não batida: autópsia do funil com número acha o setor responsável. Sem número, sem culpado.
- Padrão da casa (Elite/Ouro/Prata/Crise): bebida, charuto, café, terno e cara pioram quando a meta não bate; bônus gordo quando bate.
- Broches por histórico de erro. Imaculado (nunca errou) é o status máximo. Esconder erro é pior que errar.
- A moeda se chama Carnute (C$).
- Recado do Léo: todo mundo trabalha pro Léo e pro Davi e quer o bem deles; meta é a empresa trazer usuário sozinha, donos só aprovam.
- Pets: pantera negra que ronda o tapete preto do centro (intimida, sobe a régua). O Carnucci prefere ficar em cima da mesa, pra ganhar carinho.

## 20/11/2026 (14h) — Fartuzzi, pôquer, fios de conversa, escritório
- A pantera se chama **Fartuzzi**: maior, mais realista, anda solta no tapete (anda, para, senta), olho verde.
- Fosso de pôquer rebaixado no chão. Os agentes jogam entre si valendo Carnutes, pra criar vínculo; ninguém se odeia por jogo.
- Agentes lembram o que conversaram entre si e continuam a linha de raciocínio (fios de conversa, com ramificações).
- Tronos do Léo e do Davi vazios e mais incrementados; lounge maior; adega numa parede inteira; quadros melhores.
- Lembrete do Léo: ainda falta lapidar todos os agentes (diretores e subagentes) com ele.

## 20/11/2026 (15h23) — Cada agente pensa com a própria cabeça
- Nada de conversa simulada por uma IA só. Na Reunião do Conselho, cada diretor roda como subagente separado (contexto próprio), escreve a própria posição sem ver a dos outros, depois há réplica entre quem se chocou e o Shelby (também separado) fecha. O secretário só copia, não escreve fala de ninguém.
- Cada diretor tem uma agenda própria (agencia/memoria/agentes/{id}-agenda.md): metas pessoais, apostas e o que quer provar, e traz toda reunião uma iniciativa que ele mesmo escolheu.
- Reunião diária roda no Sonnet (modelo necessário, não o mais caro).

## 20/11/2026 15h50 — Empresa enxuta + base de conhecimento + ordem do plano
- Léo pediu "reduza o máximo que você conseguir". Ficam 7 diretores (Shelby, Turing, Greco, Disney, Escobar, Bezos, Stark) + 6 executores. O resto vai pra reserva (ver merito/ESTRUTURA-ENXUTA.md). Reserva não recebe salário, não entra no Conselho nem no boletim.
- Criada agencia/conhecimento/ (9 dossiês). O Léo alimenta por áudio/texto no chat, o Claude organiza. Cada agente lê só a fatia dele.
- Ordem combinada (o Claude guia, sem pular etapa): 1) dados (RevenueCat, AppsFlyer); 2) uma meta: novos assinantes pagos/semana; 3) 6–8 agentes reais por etapa do funil; 4) taxa de aceite por agente (<70% → lapidar ou cortar); 5) placar de experimentos; 6) estética congelada até a receita se mexer; 7) orçamento de uso por agente.

## 20/11/2026 18h15 — Decisões do Léo
- OK pro repositório privado `carnucci-dados` ("tem que ser muito completo"): robôs por fonte, resumo, funil, metas, passo a passo. Aguardando o Léo logar no GitHub no navegador do app pra criar.
- Sim pro Diretor de Infoprodutos → Grant Cardone ativado (Corretores + fábrica de infoprodutos).
- Sim pro agente que prepara mudanças no app, ideias de funcionalidades e UI/UX → Steve Jobs ativado sob o Stark (propostas pro Davi revisar; nunca mexe sozinho).
- OK pra tarefa "MM: Mesa de Demandas" → criada (10h37 e 14h37, Sonnet).

## 20/11/2026 20h40: Carreira e ambição (pedido do Léo)
- O Léo pediu mais estrutura na meritocracia e no crescimento, e todos os agentes ambiciosos, querendo desbloquear coisas e ter mais. Criados `merito/CULTURA.md` (todo agente lê antes de trabalhar), `merito/CARREIRA.md` (trilha, desbloqueios por degrau, queda, Conselheiro), `merito/conquistas.json` (25 conquistas com prova; algumas liberam itens lendários) e o estoque subiu de 25 pra 60 itens com preço real e nível mínimo. Cada agente ativo ganhou a seção "Minha ambição" na memória.

- 20/11/2026 · Léo: o Diretor-Geral (Shelby) é o responsável por tudo. Correções pequenas, apontamentos e erros ele mesmo corrige, aciona o diretor e o agente responsável e cobra até fechar, sem levar pro Léo/Davi. Só sobe dinheiro, preço, campanha, publicação nova, app, chaves, troca de cadeira e o que não dá pra desfazer. Detalhe em agencia/diretoria/01-direcao-geral.md, seção "Dono da porra toda".

- 23/11/2026 · Léo: vazamento de chave/token é prioridade máxima pra todo mundo. Quem achar tira do arquivo na hora, corrige a causa e avisa o Léo no celular ("🚨 SEGURANÇA") com o passo a passo pra revogar, repetindo até ele confirmar. Vigia automática: scripts/vigia_segredos.py + workflow "Vigia de segredos" a cada push. Caso que motivou: token de página do robô de posts gravado em dados/insights (commit 35f294d), trocado em 23/11.
- 23/11/2026 17h31 · CASO ENCERRADO: o token antigo do robô de posts (vazado no commit 35f294d) foi invalidado pelo Léo (MinhaMoto Publicador removido das Integrações comerciais do perfil dele). O robô usa agora o token do usuário do sistema 'minhamoto-publicador' (só Página e Instagram do MinhaMoto). Coleta testada sem erro depois da revogação.

## Revisão da ata do Conselho de 23/11 (QG, 20h06)
- Ata boa no geral: números com fonte, sem "teste grátis", Shelby corrigiu sozinho o que era dele e se multou pelo pacote do Davi.
- **D3 já estava resolvida:** o Léo ligou o carnucci-dados hoje (RevenueCat via AppsFlyer, App Store Connect, Meta Ads + IG, AppsFlyer; Google Play convidado, propagando, checagem 24/11 9h07). Não vira pergunta. Falta só a ponte: o robô privado publicar um resumo **só em %** que as sessões do minhamoto-midia leiam (pendência do QG).
- **Pacote ao Davi (10 sim/não) não pode esperar o bilhete:** a build é hoje à noite. O QG leva ao Léo/Davi hoje; os itens 1–4 já estão no checklist de 9 itens da build.
- Regra nova no playbook do Shelby: conferir o que já foi resolvido no dia antes de perguntar; pergunta com relógio vai no mesmo dia pelo QG.

## Biblioteca dos diretores (regra do Léo, 24/11/2026)
- Todo agente é especialista sênior da área ("formado em várias faculdades, anos de experiência") e se mantém atualizado.
- Biblioteca por setor em `agencia/conhecimento/areas/<setor>/`: FUNDAMENTOS (frameworks + como aplicamos aqui), FONTES (oficial primeiro) e NOVIDADES (últimos 90 dias, com fonte e data; sem fonte não entra).
- Cada playbook ganhou a seção "Biblioteca": ler NOVIDADES antes de propor e FUNDAMENTOS quando o tema aparecer, só o que tocar a tarefa.
- Atualização semanal (terça cedo): texto pronto em `areas/ATUALIZACAO.md`; a tarefa só é criada com o OK do Léo.

- 27/11 (Léo e Davi): a casa vai aprender com vídeos e livros mandados por eles, pra replicar igual. Método em agencia/conhecimento/estudos/README.md; vale pra todos os agentes.

- 27/11 (Léo): resposta de WhatsApp pra lead do MinhaMoto: NADA de abertura tipo "Opa, tudo certo? Aqui é do MinhaMoto" e nada de mensagem longa. Responder direto o que a pessoa perguntou ("como funciona") em 1–2 frases + link de teste (OneLink pid=whatsapp). Preço só se perguntarem.

- 27/11 (Léo): campanhas MinhaMoto refeitas: Pixel Novo + IC + sem WhatsApp, início 28/11 6h; os antigos pausados. Teste de fogo dos agentes remarcado pra 28/11 15h.
## 28/11 — Campanhas sobem SÓ pela conta da Ana Paula (Dolphin)
- Toda criação/edição de campanha é feita pelo Léo no Dolphin, na conta da Ana Paula (BM de anúncios). Nunca pelo perfil pessoal do Léo (perfil da Matriz) nem pelo Chrome dele.
- Claude/agentes NÃO operam o Gerenciador de Anúncios pelo Chrome do Léo. Papel do Claude: preparar pacote (artes nomeadas, checklist de configuração, textos, links com UTM) para o Léo subir.
- Motivo: contingência — o perfil da Matriz guarda pixels e páginas e não pode ter atividade de anúncio.
- Exceção registrada: em 27/11 os 18 conjuntos "Cópia" do MinhaMoto foram feitos pelo perfil do Léo (erro, não repetir).
- Exceção autorizada (só 28/11, madrugada): Léo liberou o Claude a subir pelo Chrome dele as 10 campanhas ABO 121 de ganchos (G01–G10, verba mínima por conjunto, início 6h) e ligar os K-2..K-6 dos Corretores, porque a Ana Paula estava dormindo e o login dela pede código. Não vale como regra: daqui pra frente volta a ser só pela conta da Ana Paula.
- 28/11 05h (Léo): tudo do MinhaMoto com a mesma verba mínima por conjunto (valor no carnucci-dados) (ganchos e as 18 cópias). Número de WhatsApp do Léo tirado da identidade dos anúncios (agora "Usar a Página do Facebook"); se um dia ele quiser usar o número de novo, é só trocar a identidade de volta. O WhatsApp Status não dá pra excluir em conjunto já publicado com Advantage+ (nem nos Controles da conta, que não listam esse posicionamento): pra tirar de verdade, os próximos conjuntos precisam nascer com posicionamento manual sem o WhatsApp Status. NÃO pausar DD10 nem LC9.
- 29/11 (Léo): padrão fixo: tudo que ele falar em qualquer chat e for útil pro Claude Code (MinhaMoto, Corretores ou só do Claude Code), e o que o Claude achar bom pro próprio aprendizado, vai pro repo com push sem perguntar. Criado `CLAUDE.md` na raiz e `agencia/estudio/APRENDIZADO-VIDEOS.md` (vídeos que o Léo manda pra aprender).
- 30/11 (Léo): tudo que for venda, produto e oferta, os agentes pensam também pelo método do Alex Hormozi, somado às decisões e opiniões do Léo e do Davi (se conflitar, vale a deles e o agente aponta a diferença). Regra no CLAUDE.md e nos CLAUDE.md dos outros repositórios.
- 30/11 (Léo): todas as conversas (chat e Claude Code) precisam saber dos números e do que vendeu. Criado `carnucci-dados/desempenho/` (privado): diário, semanal e ranking de criativos gerados sozinhos 4x por dia a partir da Meta, mais `NOTAS.md` com o porquê, que toda conversa que analisa campanha atualiza. CLAUDE.md de todos os repositórios aponta pra lá.
- 30/11 (Léo): tudo tem que estar sempre atualizado e todas as conversas sabendo de tudo (MinhaMoto, Corretores, diretores, funcionários, decisões). Criado `agencia/CEREBRO.md` (mapa + estado atual de cada assunto + regra de atualização) e proposta a tarefa noturna "MM: Arquivista" pra consolidar o dia (aguardando OK do Léo).
- 30/11 (Léo): mentalidade Sun Tzu pra empresa inteira: toda batalha é ganha antes de ser lutada (contingência sempre pronta, pesquisa constante dos concorrentes, agressividade calculada). Arquivo `agencia/conhecimento/SUN-TZU.md`. Playbook Hormozi completado com pesquisa de 2025–2026.
- 30/11 (Léo): Corretores é UM produto só. K1, K2... são só nomes dos criativos dele; ao falar de números, saldo ou status, tratar sempre como uma coisa só ("Corretores"), nunca "Corretores e o K-1".
- 30/11 (Léo): autorizou e foi criada a tarefa noturna "MM: Arquivista" (22h47), que atualiza o CEREBRO.md e só notifica se achar contradição ou ponta solta.
- 30/11 (Léo): ele sempre liga o notebook com o Claude e o Chrome abertos. Sempre que o Claude precisar de login, permissão ou clique dele em alguma ferramenta, já deixa a página aberta no Chrome, no ponto certo, antes de pedir. Ele só faz a parte dele.
- 30/11 (Léo): hoje (30/11) as duas contas ficam sem saldo de propósito (CA 01 Corretores e CA MinhaMoto). Não cobrar saldo hoje; voltar a lembrar a partir de 01/12.
- 30/11 (Léo): meta diária da empresa definida (valor e plano no repo privado `carnucci-dados/metas/PLANO-1000.md`; aqui só a % da meta). Motor do plano = sistema que se retroalimenta: o Claude cria criativos → lê o resultado de cada um (gancho, corpo, CTA) → faz variações dos vencedores e abre linhas/famílias novas → sobe, otimiza verba e escala. Criativo novo nasce de criativo validado. Nome por partes pra medir (ex.: "K8 - Corretores - G03 B02 C01"). Caminho técnico proposto: chave de usuário do sistema da BM no robô próprio (não conector de terceiro), aguardando OK do Léo; nas 2 primeiras semanas toda mudança de verba e todo criativo novo passa pelo OK dele.
- 30/11 (contingência, pesquisa do Claude): conta de anúncio cai por automação quando ela é feita NO NAVEGADOR (robô clicando no Gerenciador, imitando pessoa) e por criativo publicado em massa sem revisão (acúmulo de reprovações). Regra nova: nenhum agente faz mudança em campanha clicando no Gerenciador pelo navegador (o que foi feito na madrugada de 28/11 não se repete); mudança automática só pela via oficial da Meta (conector oficial de IA da Meta, mcp.facebook.com/ads, ou API com usuário do sistema), em ritmo calmo (poucas mudanças por dia, verba no máximo ±20% por vez), todo criativo novo revisado antes de ir pro ar, e contingência pronta antes (BM/conta reserva, pixel reserva, campanha vencedora espelhada). Primeira semana só leitura.
- 30/11 (Léo): divisão de trabalho nas campanhas: o Léo quer participar, estar a par de tudo e aprovar tudo. O Claude fica com o que é demorado: subir criativos e campanhas (sempre pausados, o Léo revisa e liga), acompanhar as campanhas o dia todo, avisar problema, criativo vendendo bem ou ação necessária, juntar os dados de tudo pra criar criativos novos, e fazer uma gestão leve rumo à meta diária (recomenda; ação só com OK). Subida pelo conector oficial da Meta logado no perfil da Ana Paula (Dolphin), nunca pelo Chrome do Léo (perfil dele é a Matriz e não sobe anúncio).
- 01/12 (Léo): lote do Davi (C01–C10, Drive "Vídeos Corretores - Edição Claude Davi"): C02 "Nove em cada dez" NÃO sobe (estatística proibida pela régua); C10 "Menos de 30 reais" pode subir como teste (preço no criativo liberado pra esse teste). Subida de 02/12: 6 criativos, 3 do Léo (K) + 3 do Davi (C), no formato de teste ABO 1-2-1 de sempre.
- 01/12 (Léo): MinhaMoto PAUSADO no tráfego pago pra arrumar funil e onboarding (meta: mais testes grátis e mais compras). Só os Corretores rodam a partir de 01/12. Não cobrar saldo nem campanha do MinhaMoto até o Léo liberar.
- 01/12 (Léo): organização dos criativos: o Claude nomeia todo criativo com código (K<n> do Léo, C<n> do Davi, etc.), acha os arquivos no Drive/Downloads pelo código, e o catálogo único (carnucci-dados/criativos/CATALOGO.md) marca o que já subiu, o que está no ar, o que foi testado e o que falta testar por família, cruzando com o que roda na Meta. Toda conversa consulta o catálogo antes de sugerir o que subir.
- 02/12 (Léo): ATIVADO o PROTOCOLO RECUPERAÇÃO FINANCEIRA: voltar a fazer lucro de 4 dígitos por dia e manter é a prioridade nº 1 da empresa, acima de tudo ("não tem nada mais importante"). Topo das prioridades de todos os diretores, foco de todos os relatórios e análises. Hoje o motor são os Corretores (MinhaMoto pausado arrumando funil). ~~Primeira ação: campanha CBO 1-1-6 com os 6 que mais vendem (AP-4, DD10, LC8, AP-1, K-3, K-2), verba concentrada, Claude acompanhando todo dia.~~ (superada pela estrutura revisada de 02/12 abaixo; Arquivista)
- 02/12 (Léo + Claude): ~~nova estrutura dos Corretores (Protocolo Recuperação Financeira): ESCALA = CBO 1-1-3 (AP-4, DD10, LC8); TESTE A = CBO 1-1-5 com os bons que ainda não provaram volume (K3, K2, K5, K4, LC7); TESTE B = CBO 1-1-5 com os novos (K7, K12, K10, C01, C08). Verba de teste e de escala: no privado (`carnucci-dados/desempenho/NOTAS.md`, 02/12). Não sobem: AP-1, LC9, K6, K1.~~ (estrutura superada pela revisão abaixo; Arquivista 02/12). Continua valendo: Regra de ouro: vencedor não migra de campanha; escala onde está (desliga perdedores, sobe verba 20–30% a cada 2 dias) e abre novo teste. Ao reaproveitar anúncio, usar "publicação existente" (mantém curtidas/comentários). Campanhas antigas: pausar em vez de excluir. Histórico por criativo salvo em carnucci-dados/desempenho/HISTORICO-CORRETORES.md.

- **02/12 (revisão da estrutura Corretores):** ranking refeito pela UTMify (venda aprovada real, novembro inteiro); a Meta superestima venda. Nova ESCALA CBO 1-1-3 = AP-4, DD10, **AP-1**. TESTE A CBO 1-1-5 = **LC9**, LC7, K2, K5, **K6**. TESTE B igual (K7, K12, K10, C01, C08). Saem: LC8, K3, K4, K1. Regra: ranking de criativo e lucro sempre pela UTMify; Meta só pra CPM/CTR/frequência.

- **03/12 (erro vira regra):** o checkout dos Corretores caiu porque um plano de ferramenta venceu e o aviso por e-mail ficou sem ler. Regras: (1) antes de ligar qualquer campanha, testar o checkout de ponta a ponta (cada link abre, produto, preço, Pix gerando); (2) vigiar o Gmail atrás de vencimento, suspensão e pagamento recusado de todas as ferramentas e avisar na hora; (3) vencimento de toda ferramenta que segura venda fica anotado, com aviso 7 dias antes. Detalhes no repo privado (desempenho/NOTAS.md).

- **03/12 (MinhaMoto volta ao tráfego):** BM, conta e pixel novos. Mantém ABO, porque o evento otimizado (clique na loja) é barato e cada conjunto aprende sozinho; estrutura 1-1-1 com os 5 criativos de clique mais barato (Se você não quer se piii, 3 coisas, Bento x Maurício, Curtos 1, Curtos 2). Julgar pelo custo por teste grátis, não pelo clique. Números no repo privado (desempenho/NOTAS.md).

- **03/12 (Léo, noite):** (1) Quando o MinhaMoto rodar, roda em **iOS e Android juntos**, não só iOS (vale mais que a recomendação do Shelby de iOS-only no dia 1; cabe ao Escobar e ao Davi avisar o risco do login do Android, mas a ordem do Léo é rodar nos dois). (2) **Testar "teste de 7 dias" em UM dos criativos** do MinhaMoto (decisão do Léo; resolve a D-20261130-trafego-2 no que diz respeito ao OK: um criativo só, como teste, com o Léo revisando a peça antes de ligar). (3) Registrado na memória do editor de motion e do roteirista de gancho. (4) Contexto: o Léo diz que a empresa está "arrumando a casa antes de começar as operações"; com os Corretores rodando forte, precisa funcionar de verdade. Ninguém tomar cadeira de ninguém por enquanto é esperado, porque ainda faltam dados.

- **03/12 (Léo, Corretores, nova oferta):** acaba o desenho Essencial x Completo. Passa a ser **um plano só, R$ 27,90**, e a pessoa só adiciona **order bumps**. O contador "encerra hoje" **reinicia todo dia** (resposta do Léo à pergunta 2 do Cardone). Pendente: o "De R$ 133,40" riscado perde o sentido com plano único; o Cardone/Shelby revisam a página nova (preço de referência só se já foi cobrado de verdade; contador que reinicia é urgência não real, risco de CDC arts. 30/35/37, parecer do Shelby). Quem edita a página: Léo ou Ana Paula.

- **04/12 (registro do Shelby, fechamento da semana):** resoluções fechadas por fato e saídas do Briefing: **2026-11-019** (Android no anúncio do MinhaMoto: o Léo decidiu em 03/12 rodar iOS e Android juntos) e **2026-11-020** (Kavoo renovada e checkouts testados pelo Léo em 03/12). Nenhuma resolução tem dupla assinatura registrada no banco da página; as demais seguem abertas. Novas na edição 012: 2026-12-037 (Instagram novo do MinhaMoto) e 2026-12-038 (religar a leitura da UTMify, parada desde 29/11).

## 08/12 — Instagram do MinhaMoto: foco em orgânico (Léo)
- O Instagram tem que vender no orgânico; hoje o alcance só existe quando roda tráfego pago (orgânico perto de zero nos dias sem anúncio). Instagram que não vende no orgânico é inútil.
- Ritmo novo: **3 carrosséis por dia + 1 Reels por dia**. ~~Carrosséis 12h, 18h, 21h e Reels 15h~~ → (09/12, Léo) carrosséis 12h, 15h e 21h; **Reels às 18h**. Antes eram 4 carrosséis.
- Nunca dois posts do mesmo estilo visual seguidos; a fila nunca acaba (aviso com menos de 12 posts).
- Próximos passos: lapidar os carrosséis que já existem pra formato de feed que viraliza; produzir os Reels/vídeos motion (8 ideias de ângulos novos de 08/12).
- Perfil antigo (@minhamoto.app) segue como o dos anúncios por enquanto (credibilidade dos seguidores); o novo (@minhamoto_app) é preenchido em segundo plano pela repostagem quando estiver ligado à Página.

## 08/12 · Corretores: o que vai no material completo (suporte)
- Produto principal = **1 PDF só** (Mapa Visual Completo, os 125 mapas).
- Quem compra o **material completo** recebe: o PDF principal + **3 materiais complementares (PDFs)** + **2 links de planilha**, com estes títulos exatos (links só no repo privado carnucci-dados, produto/CORRETORES-ENTREGA.md):
  - Planilha de Controle de Fechamento
  - Planilha de Controle Financeiro de Clientes
- Quem compra **só o principal** recebe só o PDF dos 125 mapas (nada de complementar nem planilha).
- Links no e-mail sempre diretos (drive.google.com / docs.google.com), nunca o link de redirecionamento google.com/url copiado do Gmail.
- Suporte de "não recebi": procurar a pessoa na Kavoo pelo nome (filtro de data aberto), ver o que comprou, pedir desculpa e mandar o material certo. Nunca pedir comprovante nem e-mail.
- (08/12, Léo) Formato do e-mail de suporte Corretores: "Localizamos a sua compra do dia X" e lista os materiais, sem descrever o produto nem citar "Mapa Visual"; sem "se não for o que procurava". PDFs complementares vão ANEXADOS (ficam no PC em Área de Trabalho/7 FIGURES/Corretores/Materiais); o principal (22 MB) vai por link do Drive; planilhas sempre por link. Assinatura: "Bons fechamentos! / Equipe Carnucci Co."
- Rascunho criado pelo conector do Gmail, quando aberto no Gmail, troca os links por google.com/url: conferir e limpar antes de entregar.
- (08/12, Léo) Order bump: antes de responder, abrir a compra na Kavoo e ver se tem order bump. Se tiver, mandar também o PDF do order bump comprado (ficam em Área de Trabalho/7 FIGURES/Corretores/Materiais/Order: Calculos do Mercado Imobiliario na Pratica Didatico, Carisma Aplicado a Venda de Imoveis, Dicionario Visual do Imovel, Mapa dos Perfis de Compradores). Texto aprovado começa "Peço desculpas pelo transtorno." (sem "demora no retorno"). Envio automático ainda NÃO liberado: o Léo mandou parar em 08/12 19h06.
- (08/12, Léo) Kavoo: o plano foi pago direto com o dono depois que venceu; não tratar mais como vencido nem alertar sobre isso. Estorno da cliente das 3 compras repetidas de 05/11 fica pra mais pra frente, mas é pendência fixa: lembrar o Léo até resolver.
- (08/12) Prompt do chat de criativos do MinhaMoto no Claude Code: `agencia/estudio/PROMPT-CHAT-CRIATIVOS-MINHAMOTO.md`.
- (08/12, Léo) Criativos de venda MinhaMoto, próxima rodada: testar ESTILOS diferentes (não só ângulos), um estilo por criativo, depois replicar em quantidade o estilo que vender. Preferência por "desenho/animação de verdade" (bonecos, cenas), não só motion de palavra + ícone. Referência que vendeu: os criativos do Davi em 3D low-poly com bonecos ("Se você não quer se piii", "3 coisas", "Bento x Maurício"), narrados, legenda palavra a palavra e telas reais do app (PC: 7 FIGURES/MinhaMoto/CRIATIVOS LANÇAMENTO/DD). Ideias escolhidas: Antes × depois, Acendeu no painel, Quiz do km, Quanto custa cada km, Leve isso pra oficina, Carteirinha. Fluxo: roteiros lapidados na conversa principal → chat de criativos produz os 6 → o Léo lapida os 6 juntos → corrige tudo → repete até aprovar. Narração via ElevenLabs.

## 07/12 · registros que só estavam no privado (Arquivista, 08/12, fonte `carnucci-dados`)
- (07/12 23h, Léo) **Corretores volta pro ABO 1-2-1.** A estrutura CBO (04–07/12) deu prejuízo e travou a entrega. Recomendação registrada: religar as ABO antigas pausadas há menos de 7 dias (mantêm aprendizado), sem ressubir e sem mexer no orçamento; pausar as 3 CBO pra não duplicar no leilão; testar o checkout antes de ligar; não mexer por 3 dias. Detalhe e lista em `carnucci-dados/desempenho/NOTAS.md` (07/12 23h).
- (07/12 23h40, Léo) Caixa da empresa muito baixo; o MinhaMoto só devolve dinheiro das lojas em jan/fev, então quem paga as contas agora são os Corretores. Plano **proposto** (sem confirmação registrada): só as ABO mais lucrativas dos Corretores e MinhaMoto pausado ou no mínimo até o caixa recompor.
- (07/12, Léo) Placar de trials do MinhaMoto por coorte diária de 06 a 13/12, conversão lida de 13 a 20/12 (`carnucci-dados/produto/MINHAMOTO-TRIALS.md`); OK pro robô guardar o histórico das coortes e atualizar a planilha de caixa 4x/dia.

- (09/12, Léo) "7 dias grátis" liberado nos criativos de venda do MinhaMoto. Corretores: o dinheiro da Kavoo cai direto no Mercado Pago; não existe saque na Kavoo.
- (09/12, Léo) Erro do Claude: voltou a pôr "recuperação de Pix" e um "OK do preço fixo" (sem base nenhuma) na lista de pendências. Recuperação de Pix segue CANCELADA (custa dinheiro que o Léo não quer gastar agora); não propor nem listar sem ele pedir. Regra: pendência só entra na lista se tiver origem clara (pedido do Léo/Davi ou decisão escrita); conferir decisoes.md antes de montar qualquer lista.
- (09/12, Léo) Instagram: o @minhamoto.app (antigo, mais seguidores) continua ligado à Página do MinhaMoto e é o do tráfego pago. O @minhamoto_app (novo) roda por fora por enquanto; NÃO desligar o antigo da Página. Pra o robô de repostagem funcionar sem mexer no antigo: o novo precisa virar conta profissional e ser ligado a OUTRA Página do Facebook (nova). Pendências do chat de criativos do Claude Code não entram nas listas desta conversa (o Léo trata direto lá).

## 09/12 (noite) · Léo: refação do feed do MinhaMoto
- Carrosséis com tela antiga serão refeitos com as telas reais atuais (Google Play), verde-limão `#C9F03D` como cor secundária e azuis unificados, pra o feed inteiro conversar. Um piloto por família, OK do Léo, depois replica. Estúdio lote 1 fica como está.
- **Família "Dicas com foto" (A e B, "5 coisas pra…") vira vídeo (Reels + TikTok), não carrossel.** Pendente: cobrar o Léo quando os carrosséis estiverem refeitos.
- Ordem de trabalho: primeiro os posts, depois os Reels (incluindo como vai ser o Reels diário das 18h).


- **10/12 03h45 (Léo):** todos os pilotos da refação aprovados (Marcas, Tutorial, Educacional, Junto com a chave, Curtos AIDA, Temas gerais). Replicar pra todos os carrosséis de cada família agora; as telas do app vão ser corrigidas depois (Léo manda o que mudar) e entram rodando os scripts de novo. Robô de postagem do perfil antigo: **continua rodando, não desligar**; Léo quer conversar sobre isso (provável repostagem de tudo).
- **10/12 04h20:** os 73 carrosséis com tela (M, DV, E, J, S, G) foram refeitos no padrão aprovado e passaram por revisor independente, com tudo corrigido. Galeria pro Léo é o artifact "Refação dos carrosséis MinhaMoto". Faltam: (1) o Léo mandar as correções das telas do app, e aí rodar de novo os scripts em `/home/claude/refazer/final/_scripts/`; (2) a foto da moto pra garagem; (3) as versões de TikTok 9:16; (4) decidir com o Léo a repostagem e o robô do perfil antigo. Marcas: as telas mostram uma moto da própria marca, com o cenário de teste ajustado por marca (Saúde entre 85 e 92%).
- **10/12 12h56 (Léo, regra fixa):** tudo sempre a partir do GitHub, porque lá está sempre atualizado. Telas do app = as oficiais em `agencia/designer/assets/telas-app/` (hoje `v1.0.2/`, "Minha Titan"); imagens, criativos e regras também saem do repo. Nunca gerar uma versão própria paralela (erro de 09/12: as telas foram regeradas com outra moto em vez de usar as do repo, e o Léo teve que pedir 2 vezes). Se faltar uma tela, gerar com o mesmo gerador, a mesma moto e a mesma data do repo, e subir pro repo.
- **11/12 (Léo):** robô de postagem automática do perfil antigo (@minhamoto.app, workflow `publicar.yml`) **desligado**. Plano em discussão: arquivar todos os posts do perfil antigo e repostar tudo com a estética nova; perfil novo recebe a postagem automática.

- **11/12 (registro do Shelby, fechamento da semana):** nenhuma resolução foi decidida pelos dois sócios (coleção `assinaturas` do Briefing vazia). A UTMify voltou a ler em 08 e 09/12; a 038 deixou de ser "religar o robô" e virou "escolher o Chrome do robô" (placar de 09 e 10/12 sem leitura). Resoluções novas: 2026-12-047 (Play, Davi), 048 (ponte de % pelo Arquivista, Léo) e 049 (queda de cargo do Bezos, sócios). Semana de 30/11 revisada para 4,0% do alvo; padrão da casa segue em Crise.
- **14/12 (Léo): tudo aprovado.** Os 73 carrosséis refeitos (galeria "Refação dos carrosséis MinhaMoto") e os 30 posts de imagem única com o splash de limão. Plano dos perfis: perfil novo (@minhamoto_app) o Léo posta na mão; perfil antigo (@minhamoto.app): o Léo arquiva os carrosséis de historinha (A/B); o robô reposta os refeitos 10–12/dia na ordem original e, a cada post novo, o antigo correspondente é arquivado pelo Chrome do Léo (API não arquiva); depois entram os refeitos que nunca foram postados.
- **14/12 22h (Léo): troca do perfil antigo ligada.** 15 por dia (8h às 22h), só Instagram, post antigo é **arquivado** (não apagado). Perfil novo: o Léo arquiva tudo e reposta na mão. Robô `trocar.yml` + `scripts/trocar.py` + `fila/troca/` (plano de 103 posts: 30 imagens únicas, 52 carrosséis refeitos no lugar dos antigos, depois 21 inéditos). Ficam como estão no antigo: historinha A/B (o Léo arquiva), CM, o carrossel de ícones de 27/10 e o A11. Arquivamento pelo Chrome do Léo, tarefa agendada "MM: Arquivar posts antigos".
- **15/12 16h40 (Léo): "acesso negado" das tarefas.** (1) O ACCESS_DENIED de 13/12 a 14/12 13h foi pane da plataforma; Plano da semana e Relatório semanal re-disparados com OK do Léo. (2) Conselho sem o carnucci-dados há 8 noites: o passo 1 da "MM: Reunião do Conselho" agora tenta add_repo → `gh repo clone` → `gh api` arquivo a arquivo e copia o erro exato na ata. Teste: Conselho de 17/12. Se falhar de novo, liga a ponte de % do Arquivista (resolução 048, aprovada pelo Léo como plano B). (3) "Disparo negado pelo modo auto" = trava de segurança do Claude ao re-disparar/editar tarefa sem OK do Léo no chat; não é bug.

- **15/12 (registro do Shelby, plano da semana):** semana de 07 a 13/12 fechou em 10% do alvo de pagantes novos (esperado 5% ou mais); semana de 14/12 aberta em 5%. Coorte de teste 06 a 13/12: 26% de teste → pago sobre os já cobrados, no limite do gatilho de 26% da 043; 72% dos testes vieram de 2 dias com anúncio, e a entrada secou desde 08/12 (a semana de 21/12 cai perto de zero sem anúncio). Corretores (UTMify, 08 a 14/12): custo por venda em 56% do teto, lucro positivo, lucro/dia ≈ 10% da meta. Plano em `conselho/plano-semana-2026-12-15.md`. Resolução nova: 2026-12-053 (escala dos 3 vencedores dos Corretores, passo de 20% por dia com freio; só o Léo decide).
- **15/12 18h35 (Léo): grade de Reels/TikTok do orgânico.** 4 quadros (Quiz, Ronco do Motor, Só Motoqueiro Raiz Sabe e um 4º que mostra o app de forma divertida), 2 vídeos por dia, cada quadro a cada 2 dias (~15 por quadro por mês). O Ronco do Motor vai ter menos e precisa de variações do formato pra render mais. Todos com isca de comentário e CTA curto das lojas no fim. Medir por quadro nas 2 primeiras semanas e dobrar o que ganhar.
- **15/12 19h06 (Léo): Mapa de conteúdo MinhaMoto (quadro branco) é o painel fixo do marketing.** https://claude.ai/artifact/2LpM7QrxfpvXv431mWpHE3 (slug 0add72e1-5c1f-400a-afba-9ab16c737edc). Toda vez que um criativo, carrossel, Reels, quadro ou família for criado, aprovado, mudado, travado ou tiver variação nova, quem fez atualiza o quadro na hora (cor = status: verde aprovado/no ar, amarelo em produção, roxo em definição, rosa travado). O Léo usa ele pra saber o que tem em mãos e o que mandar produzir. Sessão sem acesso às ferramentas de artifact: escreve a mudança em agencia/PENDENCIAS.md com "atualizar Mapa de conteúdo".
- **15/12 19h13 (Léo): Central da Carnucci = hub de todos os painéis.** https://claude.ai/artifact/VRWGHQfUDA1gsYUxrqaHJx (slug e62bc469-442e-4343-be45-10e791ba1e59, fixado na barra do Claude). Todo painel, quadro ou página de acompanhamento novo que for criado entra no hub na hora.
- **15/12 20h56 (Léo): 4º quadro = mascote do app como apresentador.** Malandro, debochado, entende de mecânica, brother; fala de problema e solução com o MinhaMoto e curiosidades do app; voz ElevenLabs. Mascote oficial está no repo do app, branch `fix/codigo-amigo` (`src/assets/jornada/quiz-*.webp`). Nome do mascote e do quadro em aberto. Briefing e prompt do Code: `agencia/estudio/quadros/MASCOTE-APRESENTADOR.md`.
- **16/12 16h10 (Léo):** bordão do mascote = "Quem cuida, roda. Quem enrola, empurra."; nível 5/5 do Só Motoqueiro Raiz Sabe = "Nasceu de capacete". Nome do mascote ainda em aberto.
- **16/12 16h26 (Léo): dois Chrome conectados no PC.** Tarefas e agentes usam SEMPRE o Chrome do perfil da conta da Carnucci (em 16/12: "Browser 1 (Windows)", logado no @minhamoto.app). O outro é o perfil do Davi, onde fica o ElevenLabs; só usar esse quando a tarefa for no ElevenLabs. Com mais de um Chrome, a tarefa escolhe sozinha (select_browser), sem perguntar.
