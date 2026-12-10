# Thomas Shelby (Direção-Geral e Jurídico) · fechamento do Conselho · 10/12/2026

Base: 10 r1/r2 de 10/12 (cria, dados, lojas, mercado, mkt, produto, tráfego), `decisoes.md`, `fios.md`, CEREBRO, quadro de demandas, entregas, `dados/insights-2026-12-0x.json`, `gh run list`, playbooks e memórias. **O `carnucci-dados` (privado) não abriu nesta sessão (6ª noite, resolução 2026-12-040): não há funil abaixo do cadastro, custo por teste nem por pagante. Não inventei número; nada de R$ nem assinante absoluto.** Todos os JSON de `demandas/itens/` validam e o quadro foi regenerado (23 abertas, 5 atrasadas, 32 bloqueadas pro líder).

## A. Ronda: o que corrigi e quem acionei

**Corrigi (alcance do repositório), 1 linha cada**
- **`merito/metas.json`:** a semana de 07/12 dizia 0,0% (leitura de 01h20 de 07/12); o CEREBRO (ponte de 09/12) diz 1,0%. Turing e Disney divergiam e cada um ficou com um lado. Corrigi para 1,0% com nota da fonte e do limite (o agendador do Conselho não confirma o número).
- **`CEREBRO.md`:** ponta solta 1 (CTA "por mês") riscada: o `BRIEFING.md` do ESTILOS-MM-Leo e o `PROMPT-CHAT-CRIATIVOS-MINHAMOTO.md` já dizem "sem por mês", como o DESIGN (conferi nos três). Corrigi também o caminho do briefing (era `ESTILOS-MM-R1`, que não existe) e a linha do tráfego do MinhaMoto.
- **`D-20261201-produto-2` (minha, cobrança 3, vencida há 55 h):** os 3 consertos estão no commit `f7c1da6` (09/12) e há runs verdes depois (`insights` 48602383913, `Publicar carrossel` 48525440247 e 48611659892, conferidos com `gh run list`). Anotei os ids na entrega, status `entregue`; CEREBRO atualizado. Atraso de 8 dias numa tarefa de 3 linhas: erro meu, vai pra Folha de 11/12.
- **Mesa limpa, 7 canceladas por superação:** `D-20261203-cria-1` e `-cria-2` (substituídas por `D-20261210-cria-2/-3`), `D-20261203-trafego-2` (pelo placar diário `D-20261207-trafego-1`), `D-20261203-dados-1` (duplicada da `D-20261207-dados-3`), `D-20261125-professor-1` (CBO extinta pelo ABO 1-2-1 de 07/12 23h), `D-20261122-trafego-2` (anúncio rodando desde 28/11) e `D-20261126-trafego-2` (o Escobar leu as páginas oficiais da Meta hoje). Mais `D-20261210-cria-1` por duplicata da `D-20261210-trafego-1` (mesma pergunta do teto 043).
- **Minhas 3 demandas P1/P2 do dia viraram entrega:** `D-20261210-mkt-1` (bloco único da página dos Corretores), `D-20261210-lojas-3` (3 sim/não ao Davi sobre o Play) e `D-20261210-trafego-1` (teto 043). As três ficam `bloqueada` pro líder com a pergunta pronta e vão no Bilhete de 11/12.
- **`fios.md`:** estado de 10/12 e 1 linha por fala; F-005 redefinido (objeção de início de teste e travamento na entrada, dono Stark).
- **Fontes sem erro:** conferi os números de alcance de Turing (-6,2%), Disney (+5,0%) e Bezos (média iOS 4,3 = 26/6) contra os arquivos; bateram.

**Acionei (demandas de correção/estratégicas, 2)**
- **Escobar** `D-20261210-master-1` (P3, 13/12 12h, cc Turing): a r1 dele escreveu alcance 28d de -1,9% de 09 para 10/12; ele usou o total por formato (`ig_alcance_28d_formato.total`, que vem com 1 dia de atraso). Pela base do dia (último valor de `ig_alcance_28d.values`) é -6,2%, o que Turing e Disney escreveram. Três números pro mesmo dia; vai a regra em 1 linha. Registrei na memória dele e na do Turing.
- **QG (conversa principal)** `D-20261210-master-2` (P2, 12/12 12h, estratégica, `bloqueada` com sim/não): o Arquivista (22h47) já abre o privado; que grave `merito/resumo-pct.json` só com % e faixa de amostra. É a opção (A) da `D-20261207-dados-1` e a saída que não abre o privado ao agendador.

**Conferência das correções anteriores**
- **Fechou:** `D-20261207-master-4/-5/-6` (Stark, Cardone, Turing: conferências aceitas em 08/12); Stark aceitou `produto-1` e cancelou `produto-4` hoje; Disney cancelou `cria-1` e `cria-3` antigas por superação; o Cardone reporta conferência no mesmo dia desde 07/12 (r1 de hoje; as 3 entregas dele aceitas em 07 e 08/12 no quadro).
- **Não fechou, é minha:** ponte de % (agora 14 dias) e transporte de pergunta ao Léo. As P1 de hoje (`trafego-1`, `mkt-1`, `lojas-3`) saem prontas e vão no Bilhete de 09h do dia útil (11/12). Se o Léo não vir, sobem pelo QG hoje à noite: a IARC vence 11/12.
- **Repetiu:** nenhuma repetição nova de diretor. Hemingway entrega (relatório de 07/12 com teste estatístico).

## 1. Gargalo do funil
**App (assinantes pagos novos): leitura do teste → pago, e sem a leitura nenhuma etapa se prova.** Meta em 1,0% do alvo na semana de 07/12 (CEREBRO, ponte de 09/12; o agendador não confirma) contra 3,0% na de 30/11, para um alvo de ≥ 5%. A coorte de 28/11 a 01/12 (leitura de 09/12) não saiu. As duas etapas que as pistas apontam, ambas com n pequeno e sem número: (1) **objeção e travamento na entrada do teste** (1★ do Play "tudo tem que ter assinatura"; 3★ do iOS "carrega sem parar" em 28/11 e 08/12); (2) **a 1ª cobrança sem aviso**: a chave "Me avise antes do teste acabar" só grava no aparelho e nada agenda o aviso (Stark, `produto-1`); a coorte de 05/12 cobra a partir de 12/12, e no Android não há o lembrete nativo da loja. Régua de mercado (RevenueCat): teste → pago ~32% nas duas plataformas, 89% dos testes começam no dia 0; referência, não meta.
**Infoprodutos (Corretores): clique → início de checkout, não o criativo.** ~13% (hipótese de 02/12, privado, não confere hoje); a 08/12 o 1º dia do ABO 1-2-1 fechou no lucro pela UTMify (CEREBRO). Vencedor só com 5 vendas em 7 dias fechados (resolução 046). Sem a UTMify legível e a janela única, o corte sai no escuro.
**Orgânico do Instagram do MinhaMoto não é gargalo, é ausência:** ~99,9% do alcance de 28 dias é anúncio (alcance -6,2% de 09 para 10/12, -8,0% desde o pico de 08/12) e a mediana por post de feed caiu 3,3%. Feed não vende (F-007).

## 2. Quem supera algum diretor (tomada de cadeira)
**Ninguém.** A regra pede 4 semanas seguidas com prova; a casa tem 3 Folhas. Pelo painel de 04/12: Ted Lasso (Lojas, 2 semanas à frente do Bezos), Sun Tzu (Mercado, 2 à frente do Greco), Hemingway (Dados, 1) e Moneypenny (1ª de todos). **Os dois primeiros estão em queda:** Ted tem `D-20261202-mercado-1` devolvida e vencida há 1 dia (cobrança 2; vira 3 em 11/12 ~18h) e Sun Tzu não entregou a `D-20261203-mercado-4` (venceu hoje 12h, cobrança 1). Se a streak quebrar na Folha de 11/12, volta a zero. Friedman (Mercado): 10 dias, 2 vencidas (`-3`, `-5`), 0 entrega; o Greco leva a cadeira dela pra mim em 11/12 12h se não vier. Decido já: se a `-3` e a `-5` não chegarem até lá, ela vai pra reserva (regra de cair 1 cargo), sem multa além da escada.

## 3. Fios parados há 3 reuniões (9 reuniões: 20, 22, 23, 24, 26, 30/11, 03, 07 e 10/12)
- **F-001 medição:** 9 reuniões; o parado hoje é acesso, não evento (resolução 040, 6ª noite). Minha. Saída leve proposta (`D-20261210-master-2`).
- **F-005 login Android / travamento:** 9 reuniões; sem 1★ novo de login desde 29/11. Redefinido e com dono (Stark, `lojas-1`); fecha com a versão em produção confirmada ou com prova do código.
- **F-008 landing → loja:** parado na decisão do teto (043). Sem teto escrito, o teste de estilos não lê nada.
- **F-002 modelo:** estável, sem passo novo, não por falta de gente.
- **Movendo:** F-009 (Corretores; resolução 046 e pacote da página).

## 4. Demandas em cobrança 3 (quem está devendo)
- **Eu (Shelby):** `D-20261201-produto-2`. Fechada hoje (acima); multa e erro na Folha de 11/12.
- **`D-20261126-mkt_publicador-1`:** cobrança 3, `bloqueada` pro líder (patch do `publicar.py` que mexe no que vai ao ar); responde quem bloqueia, não o Fogg. Segue na fila de decisões do Léo.
- **Em rota pra cobrança 3:** Ted Lasso (`D-20261202-mercado-1`, cob 2, devolvida) em 11/12 ~18h; Friedman e Sun Tzu (`D-20261203-mercado-3/-4/-5`, cob 1, vencidas 10/12 12h) cobrança 2 em 11/12 12h; Cardone (`D-20261209-professor-2`, parcial, venceu hoje 18h, cob 1).
- **Multa pra folha de sexta:** eu (produto-2, 8 dias; ponte de % e transporte, repetição). Os demais só se passarem de 48 h depois da cobrança 2.

## 5. Iniciativas: o que aprovo e o que corto
| Iniciativa | Veredito | Por quê |
|---|---|---|
| Disney: "Um estilo por anúncio, 7 dias grátis no cartão" | **Aprovo, depende do teto 043; corto qualquer "vencedor"** | Não pede verba nova (5 slots que existem). Régua do Turing: sem veredito antes de 30 testes, iOS e Android separados. A ficha com código (`cria-2`) é pré-condição; sem ela não há leitura. |
| Turing: "Orgânico com código" | **Aprovo; corto "feed" do plano** | Só Reels com link com código (`org-ig-reels`) planeja-se; feed fica sem peça nova. A prova (1 pagante `org-ig-*` em 14 dias) só se lê com o privado ou a ponte de %. Troca do link da bio espera os links com código (dados-1, 13/12) e o OK do Léo. |
| Escobar: "Uma só janela de leitura" | **Aprovo** | Fonte oficial (Meta removeu as janelas de visualização de 7 e 28 dias). O "~40% para menos de 15%" é hipótese dele sem histórico: não vale como meta de medição. |
| Cardone: "Um pacote de página, um sim/não" | **Aprovo, é a Decisão 2** | Troca 4 perguntas soltas por 1. O "13% → 16–20%" e o "~35% menos custo" são hipótese do Turing sem linha de base; ficam marcados assim. |
| Stark: "O aviso do teste que cumpre o que a tela promete" | **Aprovo a prova (Jobs, 11/12 19h); corto promessa de queda de reembolso** | Sem linha de base não se chuta número. Se o leitor da chave não existir no `d736d65b`, vira sim/não pro Davi com relógio de 12/12. |
| Bezos: "Loja sem promessa quebrada" | **Aprovo; mata em 24/12 se o Stark não reproduzir** | A resposta pública de 28/11 ("corrigido nas versões mais novas") fica sem lastro se o sintoma voltou. Ninguém publica resposta nova sem OK do Léo. |
| Greco: "Ficha de oferta dos concorrentes dos Corretores" | **Aprovo, zero verba, páginas públicas** | Biblioteca da Meta fechada: o mapa é de página, não de anúncio, e isso fica escrito. |
| Greco: 5 entrevistas de 15 min com quem trocou planilha por app | **Corto** | Fora do Protocolo (lucro diário dos Corretores) e pede tempo de gente externa; volta depois da ficha de oferta. |
| Dados (Turing): ordem UTMify → janela única → coorte | **Aprovo** | Corrige a ordem que ele mesmo deu na r1. |

## 6. Perguntas dos diretores pro Léo que valem a pena (3, repetidas juntas)
1. **Acesso ao dado (resolução 2026-12-040, 6ª noite; os 7 diretores pedem):** já é resolução; acrescento a saída mais leve (`D-20261210-master-2`): o Arquivista, que já lê o privado, grava só % e faixa de amostra num arquivo público. Sim/não, recomendo sim em qualquer das duas.
2. **Versão em produção hoje e a resposta do 3★ do iOS de 28/11 (Stark, Bezos):** (a) qual versão está no ar no iOS e no Android; (b) foi o Léo que respondeu o 3★ do iOS de 28/11 na App Store ("corrigido nas versões mais novas")? Fecha F-005 e decide o tom da resposta de 08/12.
3. **5 anúncios antigos de corretor da Biblioteca da Meta (Greco, Cardone):** colar 5 (resposta curta). Sem isso o mapa dos concorrentes dos Corretores é só de página.
Descartadas: teto do MinhaMoto (Escobar, Disney, Turing, Stark: é a Decisão 1), "OK permanente" de 1–3★ (já na 005/046), UTMify (038), carência (036), CTA (resolvi: "sem por mês", conferido nos três arquivos), rodapé legal (entra na Decisão 2), link da bio e entrevistas (acima).

## 7. Decisões pro Léo e o Davi (3; conferi `decisoes.md` até 10/12 12h56, `cadastro/itens.json`, `bilhetes.md` e PENDENCIAS: nenhuma está resolvida)
**Decisão 1 · resolução existente 2026-12-043: MinhaMoto ligado no mínimo atual até a coorte de 13 a 20/12?** Dono: Léo.
- Recomendo **sim** (sem subir verba, 5 anúncios da ABO 1-1-1). Custo: o gasto mínimo atual (valor só no privado). Ganho: a coorte e o teste de estilos têm amostra; pausado zera a leitura que decide escala. O plano de 07/12 23h40 ("pausado ou no mínimo") segue só PROPOSTO.
- Sem resposta, Escobar e Disney mantêm o mínimo, sem escalar e sem cortar vencedor. Pergunta pronta em `entregas/D-20261210-trafego-1.md`.

**Decisão 2 · resolução existente 2026-12-032 (vencida desde 05/12): pacote único da página dos Corretores.** Dono: Léo (Ana Paula pode aplicar).
- Recomendo **sim**: plano único com "acesso imediato (após a aprovação do pagamento)" + "garantia de 30 dias", sai o contador que reinicia e o "De R$" sem prova, 3 depoimentos autorizados na 1ª tela e rodapé legal (CNPJ, endereço e e-mail que o Léo manda). Custo: zero de mídia; o tempo de quem aplica e a campanha parada na página por 14 dias. Ganho: mexe no gargalo do Protocolo (clique → checkout, hipótese 13% → 16–20%, sem linha de base). Bloco pronto em `entregas/D-20261210-mkt-1.md`.

**Decisão 3 · id sugerido 2026-12-047 (nova, une 016 e `D-20261127-professor-2`): MinhaMoto no Google Play.** Dono: Davi (Léo se o Davi não responder até 11/12 12h).
- Recomendo **responder hoje** 3 sim/não: (a) a Home do Play Console mostra o MinhaMoto registrado na verificação de desenvolvedor, sem pedido pendente? (b) a IARC está respondida (vence 11/12), com print? (c) países publicados no Play e na App Store. Custo: 5 minutos. Ganho: tira o risco de remoção global do Play (fonte oficial do Google: app não registrado em 30/09/2026 pode ser removido), onde estão a maior parte das instalações dos anúncios. Perguntas prontas em `entregas/D-20261210-lojas-3.md`.

## 8. Demandas criadas e canceladas (resumo)
Criadas: `D-20261210-master-1` (Escobar, correção), `D-20261210-master-2` (QG, estratégica). Entregues por mim: `D-20261210-mkt-1`, `-lojas-3`, `-trafego-1`, `D-20261201-produto-2`. Canceladas: 8 (acima). Nenhuma outra estratégica: o gargalo é acesso e decisão, não falta de demanda.
