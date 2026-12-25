# Erros que não se repetem (designer lê antes de todo lote; revisor confere um por um)

Regra do Léo (26/11): erro de design é inadmissível. O revisor aponta uma vez, o erro entra aqui e nunca mais aparece.

1. Texto saindo do card ou encostando na borda / em outro texto. Título sempre medido e com o corpo ajustado pra caber (`cabe()`), apoio quebrado pela largura real da fonte (`quebra()`).
2. Linha quebrando diferente do planejado (palavra sozinha, título com uma linha a mais).
3. Coisa mal centralizada (centralizado tem que estar no centro exato do card; texto à esquerda alinha com a margem).
4. Tela do app fora do mockup do celular, card solto imitando o app, notificação montada. O app só aparece como tela REAL inteira dentro do celular.
5. Tela do app no visual antigo (antes da 1.0.2).
6. Ícone grande e forte demais (ícone é apoio, discreto).
7. Preço nos carrosséis.
8. Emenda visível de foto (corte seco entre foto e fundo): a transição é feita no canal alfa da imagem.
9. Na versão 9:16 (TikTok), texto ou "Deslize" fora da zona segura (de 300 a 1480 px de altura, 140 px de cada lado).
10. Metade do card vazia sem motivo.
11. Mesmo fundo azul em tudo (variar branco, preto e azul).
12. Prometer função que o app não tem (ex.: aviso de chuva).

### Adicionados em 26/11 (revisão do lote 2)
13. A mesma foto em duas peças do mesmo lote, ou duas fotos da mesma cena na mesma peça. Também evitar fotos do lote que está na fila ao mesmo tempo.
14. Logo ou marca legível (Kawasaki, Honda, MV, Triumph, Royal Enfield, Benelli/TNT, AGV, Alpinestars, posto Flying J, Shell, app Maxim) e placa legível, principalmente estrangeira. Borrar no motor (`BORRA` em lote2.py) ou trocar a foto.
15. Mockup diferente entre cards (Dynamic Island em uns e não em outros): algumas telas da 1.0.2 vêm com a ilha desenhada. Usar a página de `rolagem/` com o topo fixo, que sai sem ilha.
16. Barra de abas de vidro do app por cima do conteúdo no fim do celular, ou texto fantasma atrás do cabeçalho translúcido. Usar `rolagem/` (sem barra de abas) parada no trecho certo.
17. A tela não prova a frase: o texto promete algo que a tela não mostra, ou os dados da tela contradizem o texto (ex.: texto fala em 150 km/dia e a tela mostra 30 km/dia).
18. Foto que não prova o texto ou é do mundo errado: superesportiva ou custom cromada em peça de motoboy, bomba de gasolina no card do óleo, papel de escritório no card do manual, cenário estrangeiro.
19. Rosto de pessoa à mostra. Pessoa só de capacete, de costas ou sem rosto aparecendo.
20. Linha de apoio terminando em artigo, preposição ou conjunção ("o", "do", "pra", "e"), ou partindo expressão ("não / só", "filtro / sujo"). O motor (`quebra()`) já impede; expressão que não pode partir leva espaço inseparável.
21. Card final "Salve" com o kicker repetindo ou contradizendo o título, e com a metade de baixo vazia: o conjunto vai centralizado.
22. Legenda com imperativo de "tu" ("Faz", "Confere"); o certo é "Faça", "Confira". Mais de 5 hashtags.
23. Capa escura em peça de tema claro: a capa segue o tema da peça (`capa_clara`).
24. Mais de 2 cards de app num carrossel.
25. Motor medindo o texto com uma fonte diferente da que renderiza (a fonte renderizada é a Poppins).
26. Vídeo: legenda quebrada no automático partindo expressão ("nunca / mais"), deixando palavra sozinha ou mudando de tamanho entre blocos. Em vídeo, os blocos de legenda são definidos à mão, por expressão, todos no mesmo corpo; bloco longo vai para duas linhas, não encolhe.
27. Vídeo: fala do roteiro sem texto na tela (gancho só desenhado, fala do CTA sem legenda) ou balão com texto que não está no roteiro. Toda fala tem que ser lida sem som; o código conta as palavras e trava se faltar.
28. Vídeo: legenda junto com outro texto grande dizendo a mesma coisa (balão, manuscrito, letreiro). Um texto por vez: quando o balão é o texto, a legenda sai antes.
29. Vídeo: anel, sublinhado, lápis, tarja ou faixa passando por cima do texto do print do app. O destaque nasce no tamanho final, por fora do texto, e a tela limpa fica pelo menos 1,5 s para ser lida.
30. Vídeo: celular que nunca aparece inteiro, print solto sem moldura de aparelho, borrado ou cortado. O celular entra inteiro primeiro; o zoom vem depois.
31. Vídeo: metade do quadro parada ou vazia por mais de 1,5 s (inclusive o CTA depois do toque). Conferir com `freezedetect` no quadro inteiro e nas metades.
32. Vídeo: personagem com pele à mostra (mecânico de braço de fora). Capacete, viseira, máscara, luva e manga comprida.
33. Vídeo: MP4 cortado por reinício ou queda no meio do render ("moov atom not found"). Depois de qualquer interrupção, conferir todos com `ffprobe` antes de revisar ou entregar. Não rodar mais de 3 renders ao mesmo tempo.
34. Vídeo: legenda no topo (y 330) some no recorte 1:1 (y 420–1500). Legenda a partir de y 430 quando a peça também vai em 1:1.
35. Vídeo do mascote: parte da arte que a mão ou o braço descobrem ao se mexer preenchida com borrão (faixa limão do ombro virando mancha, peito liso). Antes de render, ampliar cada região descoberta em várias poses e conferir textura, faixa e luz.
36. Legenda: frase que não cabe numa linha e sobra uma palavra sozinha ("Vence por tempo / também!"). Mantenha a linha inteira e encolha só ela (`episodio.py` faz sozinho); nunca deixe palavra sozinha.
37. Vídeo de IA (Seedance): no fim do clipe a IA inventa fala a mais depois do áudio real ("na POR ou na Play Store"), e a boca mexe sem som. Transcrever o fim de cada clipe com `ouvir.py` e cortar no fim da última palavra real; completar com o sorriso de boca fechada.
38. Vídeo de IA: objetos inventados pela IA (painel vazio flutuando, moto, lanche). Ver a folha de quadros de cada cena; painel vazio fica sempre escondido pelo celular com a tela real; nada com marca ou placa legível.
39. Roteiro: piada ou termo que só mecânico entende ("folga de válvula", "torque"). Falar pra todo mundo: problema do dia a dia com palavra simples ("o motor tá cantando diferente").
40. Vídeo de IA: a IA às vezes estica uma frase no clipe (pausa maior ou fala mais lenta que a voz oficial) e a boca fica atrasada. Transcrever o áudio do clipe e o da voz, comparar palavra por palavra e remapear o trecho (cortar a pausa a mais, acelerar o pedaço) até as palavras baterem.
41. Mascote com boca trocada pelo motor grátis (`motores/mascote/barato/`, colagem de bocas de outros quadros): o Léo reprovou em 18/12. A boca às vezes não fala o som certo e as bochechas ficam esquisitas, e alisar a pele por cima piorou. Não usar em peça pra publicar. Fala nova do mascote precisa de vídeo gerado por IA com a voz como referência (Seedance, Muse ou avatar com sincronia de boca), feito a partir de `quadros/mascote/referencia-ia-limpa.png`.
42. Ronco que some no meio da contagem (20/12): a gravação tem partes quase mudas (moto longe, motor desligado) e na tela a onda vira um risco. Medir o volume a cada meio segundo dos 7,2 s antes de renderizar; `corta_ronco()` em `montar_voz.py` nivela sozinho, e trecho com mais de 20 dB de variação troca de ponto na mesma gravação, se houver.
43. Gatilho de linha com palavra repetida (23/12, Quiz 06): "Qual é a marca registrada / de uma custom?" usava "de" como gatilho da 2ª linha, mas "de" já aparece antes na fala, então a 2ª linha entrava antes da 1ª e o render parou. Em `episodios.py`, gatilho que repete na mesma fala vai com a ocorrência: `("de", 1)`. Rodar `linha_do_tempo` de cada episódio novo antes de pôr na fila.
44. Texto de tela do quiz com escorregões que só o revisor pegou (25/12, Quizzes 07–16): imperativo de tu na explicação ("freia", "aperta", "leva", "limpa", "pega", "liga" → "freie", "aperte", "leve", "limpe", "pegue", "ligue"), "os dois igual" (→ "iguais"), linha terminando em "o", "com" ou "que" ("É o sistema que / carrega…" → "É o sistema / que carrega…"). Antes de gravar a voz, passar o texto de tela de todo episódio novo por essa régua (grep de imperativo de tu + fim de linha) e, depois do render, rodar o agente revisor antes de mandar pro Léo.
