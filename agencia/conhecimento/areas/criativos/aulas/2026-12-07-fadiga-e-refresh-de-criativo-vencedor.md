# Aula 07/12/2026 · Fadiga e refresh do criativo vencedor

Para: Walt Disney (Criativos), Estúdio Audiovisual e Pablo Escobar (Tráfego). Professor-chefe, treino diário. Tema escolhido pelo Protocolo Recuperação Financeira: nos Corretores quem vende são peças antigas (AP-4, AP-1 antigo, K2, DD10); o TESTE B com 5 criativos novos (K7, K12, K10, C01, C08) está quase sem venda e bem acima do custo médio por compra; e cópias novas de vencedores (LC9 nova, AP-1 na ESCALA) foram mal. Esta aula diz como saber se um vencedor cansou, por que a "versão nova" dele costuma perder e como reembalar e testar sem jogar dinheiro fora.

Aprofunda a aula de 25/11 (§4 iteração de gancho, fadiga = CPM subindo + CTR caindo), a de 02/12 (§1.3 similaridade x fadiga, §5.6 família nova) e, no Tráfego, as aulas de 25/11 (§6–§8 teste de criativo) e 04/12 (§1 o que reinicia o aprendizado, §5 duplicar). O que já está lá não se repete aqui, só se aponta.

Legenda das fontes: **[OF]** oficial lido nesta rodada · **[OF*]** oficial citado por fonte séria, não aberto aqui (confirmar no navegador) · **[ESP]** especialista ou agência (pista, não regra) · **[CASA]** decisão ou dado da Carnucci (números absolutos ficam no privado; aqui só %).

---

## 0. Em 6 linhas
1. **Fadiga é resultado piorando contra o próprio passado do anúncio**, não frequência alta. A Meta marca "Creative fatigue" quando o custo por resultado chega a ~2× o histórico do anúncio e "Creative limited" quando sobe sem dobrar [ESP sobre rótulo da Meta].
2. **Frequência engana no Andromeda:** é média, mistura anúncios diferentes no nível do conjunto, depende da janela e do posicionamento. Só vale lida por anúncio, em 7 dias, junto com custo e CTR.
3. **Cópia nova de vencedor começa sem histórico** e cai no mesmo grupo de similaridade do original: disputa a mesma entrega, aprende do zero e às vezes perde por acaso ou por pegar mais verba. Não herda o veredito do original, nem pra bem nem pra mal.
4. **Vencedor que ainda vende fica rodando e não se edita.** Se precisa mudar de campanha, sobe como "publicação existente" (mesmo post), nunca como arquivo novo.
5. **Refresh na escada:** gancho novo no mesmo corpo → formato novo → cena/roupa/ângulo novos (família). Iteração ensina; só diversidade de verdade ganha entrega nova [OF].
6. **Lote novo perde pro antigo num CBO** porque a Meta concentra a verba em quem tem histórico. Teste justo = gasto parecido por peça, sem sobreposição, 7 dias, com uma régua do vencedor dentro do mesmo teste.

---

## 1. O que é fadiga (e o que se parece com ela, mas não é)
- **Definição da Meta:** "a fadiga sobe quando o público vê o mesmo criativo repetidas vezes"; costuma aparecer como **CTR caindo e custo por ação subindo**. O aviso de fadiga tem 3 níveis (LOW, MEDIUM, HIGH) e avisa quando muda de nível [OF] (webhook de fadiga de criativo: https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-webhooks/creative-fatigue). A Meta não publica a fórmula nem os cortes de cada nível.
- **Os rótulos da coluna Veiculação:** "Creative fatigue" = custo por resultado pelo menos 2× o que já foi; "Creative limited" = mais alto que antes, mas menos que o dobro [ESP] (Jon Loomer, https://www.jonloomer.com/creative-fatigue-meta-ads/; página oficial de recomendações de fadiga [OF*] https://www.facebook.com/business/help/1346816142327858). Ponto-chave: **a régua é o passado do próprio anúncio**, não a média da conta.
- **Fadiga x similaridade [OF]:** "fadiga é sobre-exposição; similaridade é falta de diversidade visual" (Meta, Demystifying creative diversification, 16/12/2025: https://business.meta.com/news/demystifying-creative-diversification/). Já detalhado na aula de 02/12 §1.3.
- **Quatro coisas que imitam fadiga e não são:**
  1. **Leilão mais caro** (fim de ano, concorrente entrando): CPM sobe na conta toda, CTR do anúncio fica igual. Não é a peça.
  2. **Funil quebrado depois do clique:** CTR e CPM normais, venda some. Foi o 03/12 da casa (checkout fora) [CASA] (NOTAS 03/12). Conferir página e checkout antes de culpar o vídeo.
  3. **Mais verba no mesmo anúncio:** quanto mais a Meta gasta numa peça, mais ela entra em público caro; o custo marginal sobe sem a peça ter cansado.
  4. **Acaso de amostra pequena:** três conjuntos idênticos, mesmos anúncios, deram custo por conversão até ~25% diferente entre si [ESP] (Loomer, https://www.jonloomer.com/results-identical-ad-sets/).

## 2. Como detectar fadiga de verdade
**Painel por anúncio (por vídeo, não por nome de campanha), semana contra semana:**

| Sinal | Como ler | Fonte |
|---|---|---|
| Custo por compra (UTMify) dos últimos 7 dias contra os 14–28 dias anteriores **do mesmo vídeo** | ~2× o próprio passado = fadiga clara; subiu menos que isso = "limitado", olhar os outros sinais | rótulo da Meta [ESP] |
| CTR do link caindo + CPM subindo, juntos | os dois juntos no mesmo anúncio = fadiga; só CPM subindo na conta toda = leilão | aula 25/11 §4 [ESP Billo] |
| Taxa de gancho (3 s ÷ impressões) caindo | ~15% abaixo da média histórica do próprio anúncio, ou CTR −15% em 7–10 dias, é o alarme de agência | aula 02/12 §3 [ESP Segwise] |
| Alcance novo caindo enquanto a frequência sobe | a peça está girando nas mesmas pessoas | [ESP] RevenueCat 28/05/2025 |
| Aviso "Creative fatigue/limited" ou recomendação de fadiga no Gerenciador | alerta, não prova; confirmar com a venda | [OF] webhook · [OF*] Central de Ajuda |

**Por que a frequência engana (sobretudo pós-Andromeda):**
- **Nível:** no conjunto, frequência 4 pode ser 4 anúncios diferentes, não o mesmo 4 vezes [ESP] (Loomer, "Frequency is not your problem", 24/09/2025: https://pubcast.jonloomer.com/frequency-is-not-your-problem/).
- **Janela:** 4 vezes em 4 dias não é 4 vezes em 6 meses; o Gerenciador muda a janela e o número muda junto [ESP] (mesma fonte).
- **Posicionamento:** Reels e feed pesam mais que coluna lateral; frequência soma tudo [ESP].
- **Média:** frequência 2 pode ser metade do público vendo 1 vez e uma bolha vendo 5 ou mais. O Andromeda escolhe quem recebe cada anúncio pessoa a pessoa (recuperação personalizada) [OF*] (Meta Engineering, 02/12/2024: https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/), então a média esconde a bolha.
- **Compra pensada aguenta repetição:** produto de decisão (carro, imóvel) pode precisar de mais exposições [ESP] (Loomer). O famoso "−45% depois de 4 exposições" vem de um estudo da Meta de 2022 que ninguém linka; serve de contexto, nunca de corte [ESP].
- **Regra prática:** "se o resultado não está caindo, não importa a frequência" [ESP] (Loomer). Frequência é contexto, nunca gatilho.

## 3. Por que a "versão nova" do vencedor costuma perder
1. **Começa sem histórico.** Anúncio novo entra sem dados próprios; a Meta precisa explorar antes de confiar nele, e o original já tem sinal acumulado. Anúncio novo no conjunto é edição que pode reiniciar o aprendizado [OF*] (aula de Tráfego 04/12 §1). Agências chamam isso de "vantagem de sinal" do legado [ESP] (Segwise, 22/06/2026: https://segwise.ai/blog/new-creatives-not-beating-old-winner).
2. **Cai no mesmo grupo de similaridade.** A Meta "agrupa anúncios que compartilham atributos visuais e temáticos principais" e trata como variações de um criativo só, com aprendizado no nível do criativo [OF] (Demystifying, 16/12/2025). Uma re-edição parecida não ganha entrega nova: disputa a do original. "Entity ID" é o apelido que as agências dão a esse grupo; o termo e os limiares de "60% de similaridade" **não são da Meta** [ESP].
3. **Mudou justamente o que vendia.** Um criativo tem uns 20 atributos; normalmente 2 ou 3 carregam o resultado. Re-edição que mexe em tudo costuma perder um deles [ESP] (Segwise, 22/06/2026). Por isso a casa troca uma parte por vez (G, B ou C).
4. **Pega o público já cansado.** Se o original fatigou, a cópia com o mesmo gancho aparece pras mesmas pessoas e herda o cansaço.
5. **Ganha verba demais.** Em CBO, a cópia que a Meta prefere recebe a maior fatia e entra em público caro; o custo marginal sobe (§1, item 3).
6. **Acaso.** Com poucas vendas por peça, a diferença entre duas cópias idênticas pode ser só ruído (§1, item 4).
- **E a prova social?** O teste mais citado: cópia nova de um anúncio com mais de 6 mil comentários, quase igual, ficou com custo por lead parecido ao do original (diferença dentro do acaso) [ESP, caso único] (Loomer, 06/04/2026: https://pubcast.jonloomer.com/social-proof-might-not-matter-after-all/). Leitura: curtidas ajudam pouco ou nada; manter o mesmo post vale mais por **não criar um concorrente parecido** do que pelos comentários.
- **Na casa (7 dias, pelo robô da Meta) [CASA]:** o mesmo vídeo em campanha nova deu resultados opostos. A cópia do AP-4 na ESCALA virou vencedora (~63% do custo médio); a cópia do K2 no TESTE A também (~72%). Já a cópia do AP-1 na ESCALA ficou acima da média (~134% em 7 dias; ~2,5–3× nos primeiros dias, levando a maior parte do gasto da campanha) enquanto o AP-1 antigo rodava a ~63% em 14 dias; e a LC9 nova não vendeu, contra ~75% da antiga. **Mesmo arquivo, resultado oposto: o que mudou foi lugar, verba e acaso, não o vídeo.** Por isso cópia não herda veredito.

## 4. Quando manter o anúncio antigo rodando
- **Vende abaixo do custo médio em 7 dias: fica, e não se mexe.** Editar texto, link ou mídia de anúncio que funciona é o jeito mais rápido de estragá-lo [ESP] (Loomer, "Do not touch a Facebook ad that's working": https://www.jonloomer.com/do-not-touch-a-facebook-ad-thats-working/).
- **Precisa levar pra outra campanha** (ESCALA, espelho de contingência): usar **"publicação existente"** (ID do post), que mantém o mesmo post com curtidas e comentários [OF*] (Central de Ajuda, anúncio a partir de publicação existente: https://www.facebook.com/business/help/374756690038600). O aprendizado do conjunto não viaja (aula 04/12 §5); o que se ganha é não ter dois posts parecidos competindo.
- **Duas cópias do mesmo vídeo ativas ao mesmo tempo:** evitar. Elas disputam o mesmo grupo e a leitura fica dividida.
- **Pausar e religar o vencedor cansado:** agência relata que pausar 5–7 dias e religar recupera por ~2 semanas [ESP] (RevenueCat, 28/05/2025: https://www.revenuecat.com/blog/growth/creative-fatigue-mobile-apps-roas). Cuidado: pausa de 7 dias ou mais reinicia o aprendizado [OF*] (aula 04/12 §1). Pra nós, só com OK do Léo e nunca como primeira opção.
- **Desligar de vez:** quando os sinais do §2 baterem em 2 semanas seguidas **e** 3–5 ganchos novos no mesmo corpo não recuperarem (critério da aula 02/12 §5.6).

## 5. Como reembalar o vencedor (a escada do refresh)
| Degrau | O que muda | O que fica | O que a Meta enxerga | Custo |
|---|---|---|---|---|
| 1. Gancho novo | 1º segundo: frase, imagem e enquadramento novos | corpo e CTA do vencedor | iteração: provavelmente o mesmo grupo, mas público novo pode parar | baixo (takes da sessão modular) |
| 2. Formato novo | 9:16 ↔ 4:5, versão com B-roll do Mapa na tela, estático/carrossel feito de frames reais | mensagem e ângulo | mais distante do original | baixo a médio |
| 3. Nova cena ou visual da expert | cenário, roupa, posição (em pé, sentada, com o Mapa impresso) | ângulo que vendeu | família nova: diversidade de verdade | médio (sessão nova) |
| 4. Ângulo novo | dor, promessa ou objeção diferente | só a marca e a expert | conceito novo | alto (roteiro novo) |
- **Iteração x diversificação [OF]:** iteração "pode informar conceitos novos, mas não deve substituir a diversificação de verdade" (Demystifying, 16/12/2025). Degraus 1–2 ensinam qual parte carrega o resultado; degraus 3–4 abrem entrega nova.
- **Como o top 1% faz [ESP]:** decompõe o vencedor por atributo antes de refazer (qual gancho, qual prova, qual CTA) e troca **um** por vez (Segwise, 22/06/2026); cópia a cada 7–10 dias com 3–5 ganchos novos no mesmo corpo (aula 25/11 §4, Billo). Dentro da casa isso já é o motor G/B/C (aula 02/12).
- **Refresh barato que não serve aqui:** "melhorias automáticas" e animação por IA do Advantage+ em peça com rosto da Ana Paula. Regra da casa: voz e rosto só dela, takes reais, nunca IA.

## 6. Cadência de reposição pra conta pequena
- **Referência de mercado:** contas com menos de US$10 mil/mês sobem em média ~2,8 criativos novos por semana; as top 25%, ~4,8 [ESP] (Motion 2026, já na aula de Tráfego 25/11 §6). Fadiga hoje em 2–4 semanas [ESP] (Common Thread, mesma aula).
- **Divisão de verba:** 70–80% no que vende e 20–30% no teste, entrando 2–3 peças novas a cada 2–3 dias nas contas de app [ESP] (RevenueCat, 28/05/2025). Pra nós, que agrupamos mexidas (aula 04/12 §1), vira **um lote por semana**.
- **Taxa de acerto:** ~5% dos anúncios viram vencedores (≈4% em conta pequena) [ESP] (Motion 2026, aula de Tráfego 25/11 §6); agência cita ~10% [ESP] (Foxwell via Segwise). Ou seja: com 3–5 novos por semana, é normal passar semanas sem achar vencedor novo. **Por isso o vencedor antigo é patrimônio e não se troca por novidade.**
- **Repor antes de cansar:** a reposição começa quando o vencedor ainda vende, não quando já caiu (erro comum nº 7 da aula de Tráfego 25/11).

## 7. Por que o lote novo perde pro antigo, e como testar justo
- **CBO não testa, escolhe.** A Meta põe 90% ou mais da verba em 2–3 criativos; o novo precisa bater essa linha pra ganhar gasto [ESP] (RevenueCat, 28/05/2025). Num CBO 1-1-5 de novatos, quem não recebe verba nos 2 primeiros dias quase nunca recebe depois.
- **Novo sem gasto = não testado, não perdedor** (aula de Tráfego 25/11 §5). Na casa: K7, K10 e K12 mal receberam entrega no TESTE B [CASA] (NOTAS 06/12). Não sabemos se são ruins.
- **Ferramenta de teste de criativo da Meta:** testa 2–5 anúncios (há relato de até 10) dentro do conjunto, com **gasto parecido por anúncio e cada pessoa vendo só um**; padrão de 7 dias; a Meta sugere usar até 20% da verba; só com lance "maior volume". Depois do teste a distribuição volta a ser livre [ESP] (Loomer, https://www.jonloomer.com/meta-creative-testing/ e https://www.jonloomer.com/qvt/meta-expanding-creative-testing-10-ads/). Página oficial não aberta nesta rodada [confirmar no Gerenciador].
- **Alternativa sem a ferramenta:** ABO com verba igual, um conceito por conjunto, pelo menos 7 dias antes de julgar [ESP] (Segwise, 22/06/2026). Custa caro em conta pequena; usar com no máximo 3–5 peças.
- **Régua dentro do teste:** pôr uma **cópia fresca do vencedor** no mesmo teste como controle (mesmo ponto de partida, sem histórico) [ESP] (Segwise, 02/12/2026: https://segwise.ai/blog/recover-stalled-mobile-game-acquisition-ads). Assim se compara novato com novato; nunca novato de 3 dias contra vencedor com semanas de histórico.
- **Leitura cedo x leitura final:** cedo (2–4 dias) pela taxa de gancho e CTR, que não dependem do histórico; final pela venda (UTMify) em 7 dias com o gasto mínimo do veredito [ESP] (Segwise) + regra da casa.
- **Combinar critério antes de ligar:** escrever "ganha se ficar ≤ X% do custo médio em 7 dias" antes do teste [ESP] (Segwise, 02/12/2026). Tira a tentação de mudar a régua depois.

## 8. Números de referência
| Número | Valor | Fonte |
|---|---|---|
| Rótulo "Creative fatigue" | custo por resultado ≥ 2× o passado do anúncio | [ESP] Loomer sobre o rótulo da Meta · [OF*] Central de Ajuda |
| Rótulo "Creative limited" | acima do passado, abaixo de 2× | idem |
| Níveis do aviso de fadiga | LOW / MEDIUM / HIGH, sem cortes publicados | [OF] webhook de fadiga |
| Sintoma oficial | CTR caindo + custo por ação subindo | [OF] webhook de fadiga |
| Alarme de gancho | taxa de gancho −15% da média própria; CTR −15% em 7–10 dias | [ESP] Segwise (aula 02/12) |
| "−45% após 4 exposições" | estudo Meta 2022 sem link público; só contexto | [ESP] Loomer |
| Fadiga média hoje | 2–4 semanas (antes 6–8) | [ESP] Common Thread (aula Tráfego 25/11) |
| Concentração de verba | ≥90% em 2–3 criativos | [ESP] RevenueCat 28/05/2025 |
| Ruído entre conjuntos idênticos | até ~25% de diferença no custo por conversão | [ESP] Loomer |
| Prova social | cópia sem os 6 mil comentários: custo parecido (caso único) | [ESP] Loomer 06/04/2026 |
| Atributos que carregam o resultado | 2–3 de ~20 | [ESP] Segwise 22/06/2026 |
| Taxa de vencedores | ~5% (≈4% em conta pequena); agência cita ~10% | [ESP] Motion 2026 · Foxwell |
| Criativos novos/semana, conta < US$10 mil/mês | 2,8 (média) / 4,8 (top 25%) | [ESP] Motion 2026 |
| Divisão de verba | 70–80% no que vende, 20–30% teste | [ESP] RevenueCat |
| Pausar e religar vencedor | 5–7 dias de pausa, recupera ~2 semanas (pausa ≥7 dias reinicia aprendizado) | [ESP] RevenueCat · [OF*] aula 04/12 |
| Ferramenta de teste de criativo | 2–5 (até 10) anúncios, gasto parecido, sem sobreposição, 7 dias, ≤20% da verba | [ESP] Loomer |
| Janela mínima de teste | 7 dias | [ESP] Segwise · regra da casa |

## 9. Erros comuns
1. Desligar um vencedor porque a frequência passou de um número mágico, com o custo ainda bom.
2. Ler fadiga na média da conta ou no nome da campanha, em vez do mesmo vídeo contra o próprio passado.
3. Culpar o vídeo quando o CPM subiu na conta toda (leilão) ou quando o checkout caiu (funil).
4. Editar o anúncio vencedor (texto, link, mídia) "pra dar uma refrescada".
5. Subir o mesmo arquivo de novo em campanha nova e esperar o mesmo resultado; ou deixar original e cópia ativos juntos.
6. Dar à cópia o veredito do original ("é o AP-1, então vai vender") sem os 7 dias de leitura.
7. Re-editar tudo de uma vez (gancho, corpo, música, legenda) e perder a parte que vendia.
8. Achar que mudar cor, legenda ou CTA é "criativo novo": é iteração e cai no mesmo grupo [OF].
9. Jogar 5 novatos num CBO e chamar de perdedor quem não recebeu verba.
10. Comparar novato de 3 dias com vencedor de semanas de histórico.
11. Esperar o vencedor morrer pra começar a gravar reposição.
12. Usar IA pra "refrescar" peça com rosto ou voz da expert.

## 10. Como aplicamos aqui (regras práticas, Corretores)
> Tudo abaixo é **proposta pro Léo**: verba, criação e edição são dele, na conta da Ana Paula (Dolphin). Venda, custo por compra e lucro pela UTMify; CPM, CTR e frequência pela Meta (NOTAS 02/12). Valores em R$ e o custo alvo ficam no privado.

1. **Fadiga se lê por vídeo, contra ele mesmo, em 7 dias.** Toda segunda: custo por compra (UTMify) dos últimos 7 dias de cada vencedor contra os 14–28 dias anteriores do mesmo vídeo, mais CTR do link e CPM (Meta). Fadiga = custo ~2× o próprio passado, **ou** CTR caindo e CPM subindo juntos por 7 dias. Antes de declarar fadiga, conferir se o CPM subiu na conta toda (leilão) e se o checkout está de pé (lição de 03/12).
2. **Frequência nunca decide sozinha.** Só entra no placar por anúncio, na janela de 7 dias, ao lado do custo. Frequência alta com custo bom = não mexe.
3. **Vencedor antigo que vende abaixo da média fica e não se edita** (hoje: AP-4, DD10, K2 e o AP-1 antigo). Novidade não substitui vencedor; entra ao lado.
4. **Mover vencedor = "publicação existente" (ID do post)**, mantendo o código do criativo no utm_content. Nunca subir o arquivo de novo, e nunca original e cópia do mesmo vídeo ativos ao mesmo tempo.
5. **Cópia não herda veredito.** Cópia nova de vencedor só é julgada depois de 7 dias e do gasto mínimo do veredito. Exemplo da casa: a cópia do AP-4 venceu e a do AP-1 e a da LC9 foram mal, com o mesmo arquivo.
6. **AP-1 na ESCALA:** antes de culpar o vídeo, separar o efeito verba (ele levou a maior fatia do CBO). Se em 7 dias seguir acima de ~1,5× o custo médio enquanto o AP-1 antigo vende abaixo, propor ao Léo trocar a cópia pelo post antigo (ID do post) na ESCALA. Uma mexida só, junto com o resto da semana (aula 04/12).
7. **Refresh na escada, uma parte por vez:** 1º) 3–5 ganchos novos no corpo e CTA do vencedor (muda só o G no código, ex. "K<n> - Corretores - G<novo> B(AP4) C(AP4)"); 2º) formato (4:5, versão com B-roll do Mapa); 3º) família nova (cenário, roupa, posição). Sempre takes reais da Ana Paula; nunca IA, nem animação ou "melhoria automática" do Advantage+ em peça com rosto dela.
8. **Refresh não acrescenta promessa.** O vencedor reembalado mantém a régua: "R$27,90" só se a peça original tinha preço liberado (C10 é a exceção de "menos de 30 reais"); nada de número ou estatística sem fonte; "Clique em Saiba Mais". Mudar preço ou oferta é teste de oferta, lido à parte.
9. **Novato sem gasto = não testado.** No TESTE B, K7, K10 e K12 quase sem entrega não são perdedores. Propor ao Léo testá-los com gasto parecido (ferramenta de teste de criativo da Meta, se aparecer no Gerenciador, ou ABO com verba igual), até 5 peças, 7 dias.
10. **Toda rodada de teste leva uma régua:** uma cópia fresca do melhor vencedor (mesmo ponto de partida dos novatos). Novato só "ganha" se bater a régua no mesmo teste, com critério escrito antes de ligar. Nunca comparar novato com vencedor de semanas.
11. **Leitura em dois tempos:** dia 2–4, taxa de gancho e CTR (só pra cortar quem não para ninguém); dia 7, venda pela UTMify. Veredito de 1 dia é pista (NÚCLEO §2.2).
12. **Cadência:** um lote de 3–5 peças novas por semana (num dia só, uma mexida), ~70–80% da verba no que vende e 20–30% no teste; família nova a cada ~2 semanas (regra de 02/12, com OK do Léo e autorização dela). Gravar a reposição **enquanto** o vencedor ainda vende. Cada fadiga ou refresh lido vai pro `carnucci-dados/desempenho/NOTAS.md` com data.

### Definição de "pronto e certo" pra um refresh
Vencedor identificado com custo em 7 e 14 dias (UTMify) · sinal de fadiga escrito (qual dos 3 do item 1) · parte que vai mudar escolhida (G, B ou C) e código novo no catálogo · texto passou pelo Shelby · régua (cópia fresca) e critério de vitória escritos antes de ligar · OK do Léo.

## 11. Fontes (com data)
- [OF] Meta for Developers, webhook de fadiga de criativo (níveis LOW/MEDIUM/HIGH, sintomas): https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-webhooks/creative-fatigue
- [OF] Meta, Demystifying creative diversification (16/12/2025): https://business.meta.com/news/demystifying-creative-diversification/
- [OF*] Meta, recomendações de fadiga de criativo no Gerenciador: https://www.facebook.com/business/help/1346816142327858 (não abriu: bloqueio do site a robôs)
- [OF*] Meta, anúncio a partir de publicação existente: https://www.facebook.com/business/help/374756690038600
- [OF*] Meta Engineering, Andromeda (02/12/2024): https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/
- [ESP] Jon Loomer, Creative fatigue (rótulos fatigue/limited): https://www.jonloomer.com/creative-fatigue-meta-ads/
- [ESP] Jon Loomer, Frequency is not your problem (24/09/2025): https://pubcast.jonloomer.com/frequency-is-not-your-problem/
- [ESP] Jon Loomer, Social proof might not matter after all (06/04/2026): https://pubcast.jonloomer.com/social-proof-might-not-matter-after-all/
- [ESP] Jon Loomer, conjuntos idênticos e acaso: https://www.jonloomer.com/results-identical-ad-sets/
- [ESP] Jon Loomer, Do not touch a Facebook ad that's working: https://www.jonloomer.com/do-not-touch-a-facebook-ad-thats-working/
- [ESP] Jon Loomer, ferramenta de teste de criativo da Meta: https://www.jonloomer.com/meta-creative-testing/ · até 10 anúncios: https://www.jonloomer.com/qvt/meta-expanding-creative-testing-10-ads/
- [ESP] Segwise, por que criativo novo não bate o vencedor antigo (22/06/2026): https://segwise.ai/blog/new-creatives-not-beating-old-winner
- [ESP] Segwise, teste justo com controle simultâneo (02/12/2026): https://segwise.ai/blog/recover-stalled-mobile-game-acquisition-ads
- [ESP] RevenueCat, fadiga de criativo em apps (28/05/2025): https://www.revenuecat.com/blog/growth/creative-fatigue-mobile-apps-roas
- Internas: aulas de criativos 25/11 e 02/12; aulas de Tráfego 25/11 e 04/12; `carnucci-dados/desempenho/CRIATIVOS.md` (07/12) e `NOTAS.md` (02–06/12).
- Não abriram nesta rodada (Motion agora redireciona pra runneth.com, bloqueado): artigos da Motion sobre fadiga e iteração; os números da Motion usados aqui vêm da aula de Tráfego 25/11.
