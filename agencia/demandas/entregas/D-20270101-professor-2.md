# D-20270101-professor-2 · Lista dos renders com a oferta velha ("7 dias grátis") e a fonte de F4-1 e F2-1 · Walt Disney (cria), 01/01/2027

Só leitura: nada apagado, renomeado, renderizado de novo ou subido. Sem R$ de receita e sem número de assinante. Caminhos abaixo são relativos a `agencia/`.

## Como li (método, pra repetir)
- Varri **53 vídeos** `.mp4` do repositório (tudo, menos `estudio/motores/mascote/barato/cenas`, que são cenas sem CTA). Em cada um tirei 6 quadros nos últimos 5 s (−5, −4, −3, −2, −1 e −0,4 s) e passei OCR (tesseract). **Conferi por olho 2 quadros finais**: o do F4-1 mostra o cartão "7 dias grátis / Depois, apenas R$ 19,90"; o do cartão B mostra "Experimente / o MinhaMoto Pro".
- Também li por OCR as imagens `folha.jpg` e `recortes.jpg` (F1 a F5, descartados R1-*, cartão B) e busquei no código (`mm.py`, `estilo_*.py`).
- **Data do render:** o clone é **raso** (`git rev-parse --is-shallow-repository` = true, 51 commits). Todos os vídeos aparecem com o mesmo primeiro commit visível (`f2567e3`, 28/12 10h26 UTC) e o `mtime` (31/12) é do checkout. O `git log` só prova **"existe desde 28/12 ou antes"**. A data de aprovação vem de `estudio/pecas/ESTILOS-MM-Leo/FAMILIAS.md` (F1 a F3: 10/12; F4 e F5: 14/12). Quem tiver o clone inteiro (Léo/Davi) fecha a data exata do render.

## Tabela 1 · Renders com o cartão velho "7 dias grátis · Depois, apenas R$ 19,90" (NÃO SUBIR) e o cartão B
| Arquivo | Data do render | Oferta no quadro final (OCR + quadro visto) | NÃO SUBIR |
|---|---|---|---|
| `estudio/pecas/ESTILOS-MM-Leo/F1-1 - Antes x depois.mp4` | ≤28/12 (f2567e3); aprovado 10/12 | "7 dias grátis · Depois, apenas R$ 19,90" (cartão A velho) | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/F2-1 - Acendeu no painel.mp4` | ≤28/12 (f2567e3); aprovado 10/12 | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/F3-1 - Quanto custa cada km.mp4` | ≤28/12 (f2567e3); aprovado 10/12 | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/F4-1 - Leve isso pra oficina.mp4` | ≤28/12 (f2567e3); aprovado 14/12 | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/F5-1 - Carteirinha.mp4` | ≤28/12 (f2567e3); aprovado 14/12 | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/R1-5 - Quiz do km - G1.mp4` | ≤28/12 (f2567e3) | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/R1-5 - Quiz do km - G2.mp4` | ≤28/12 (f2567e3) | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/_descartado/R1-1 - Antes x depois - G2.mp4` | ≤28/12 (f2567e3); descartado | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/_descartado/R1-2 - Acendeu no painel - G2.mp4` | ≤28/12 (f2567e3); descartado | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/_descartado/R1-6 - Quanto custa cada km - G1.mp4` | ≤28/12 (f2567e3); descartado | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/_descartado/R1-7 - Leve isso pra oficina - G1 (HQ).mp4` | ≤28/12 (f2567e3); descartado | idem | **SIM** |
| `estudio/pecas/ESTILOS-MM-Leo/_descartado/R1-8 - Carteirinha - G1.mp4` | ≤28/12 (f2567e3); descartado | idem | **SIM** |
| `estudio/pecas/CARTAO-B-PREPARO/R1-2 - Acendeu no painel - G1.mp4` | ≤28/12 (de57c14, 28/12 19h50) | "Experimente / o MinhaMoto Pro" (cartão B, sem prazo, sem preço) | Não pela oferta; **sem OK do Léo na peça** (DESIGN-MINHAMOTO 31/12) |

Cada vídeo tem ao lado `... - folha.jpg` e `... - recortes.jpg`. O OCR achou "7 dias grátis" ou "apenas R$ 19,90" nas de F1-1, F2-1, F3-1, F4-1 e nas descartadas R1-1, R1-2, R1-6 e R1-7. Em F5-1 e R1-8 o OCR das imagens não deu texto legível; valem o vídeo do lado. **Folha e recortes herdam o NÃO SUBIR do vídeo.** As narrações `.mp3` não têm o cartão.

**Total: 12 vídeos com "7 dias grátis" no quadro final** (F1-1 a F5-1, 2 Quiz do km, 5 descartados R1-*). **Só 1 vídeo tem o cartão B** (o do F2-1). **F1-1, F3-1, F4-1 e F5-1 não têm render com cartão B:** se voltarem, precisam de render novo e do OK do Léo no cartão.

## Tabela 2 · Vídeos sem "7 dias" no quadro final (fora do NÃO SUBIR por este motivo)
| Grupo | Caminho | O que o quadro final diz | NÃO SUBIR por "7 dias" |
|---|---|---|---|
| Quiz 01 a 16 | `estudio/pecas/ESTILOS-MM-Leo/R1-5 - Quiz NN - G1.mp4` | "Quiz do MinhaMoto · Baixe agora o MinhaMoto" + selos; sem prazo e sem preço | não |
| Desafio do ronco 01 a 06 | `estudio/pecas/ESTILOS-MM-Leo/R1-9 - Desafio do ronco NN - G1.mp4` | "Baixe agora o MinhaMoto" + selos | não |
| Só Motoqueiro Raiz Sabe 01 | `estudio/pecas/ESTILOS-MM-Leo/R1-10 - So Motoqueiro Raiz Sabe 01 - G1.mp4` | "Baixe agora o MinhaMoto" + selos | não |
| VENDA-MM-R1 V2, V3, V5 | `estudio/pecas/VENDA-MM-R1/V2, V3, V5 ... .mp4` | "Baixe agora o MinhaMoto" + selos | não |
| VP01, VP04, VP05 | `../videos/VPnn/video.mp4` (raiz do repositório) | "Baixe agora" / frase de valor + selos, sem preço | não |
| Direção A/B: B1 e B1 com aviso | `direcao-v2/B/B1/video.mp4`, `video-aviso.mp4` | sem oferta no trecho lido | não |

## Tabela 3 · Atenção que **não é "7 dias"**: quadro final com "por R$19,90" (preço sem prazo)
`estudio/pecas/VENDA-MM-R1/` V1, V4 e V6 · `../videos/VP02/video.mp4` e `VP03` · `direcao-v2/A/A1/video.mp4`, `A1/video-aviso.mp4`, `A/A2/video.mp4`, `B/B2/video.mp4` (nos três de `direcao-v2` o OCR pegou "19,90" num dos 6 quadros; não li o contexto palavra por palavra).
Esses **não prometem teste**, e "por R$19,90" sem "por mês" segue permitido em anúncio (DESIGN-MINHAMOTO 24/11). O risco é outro, já registrado em `conhecimento/areas/criativos/LICOES.md` (22/12): "R$ 19,90" só bate se a folha que a pessoa vê abre no plano com esse preço, e o app abre no anual. **Não marquei NÃO SUBIR; marquei "conferir a folha por loja antes de subir".** Quem decide é o Léo.

## Fonte de F4-1 e F2-1 que estão no ar
- **Uma linha:** os únicos arquivos do repositório com o nome dos dois anúncios vistos no ar em 28/12 (`demandas/entregas/D-20261228-dados-3.md` l.22) são `estudio/pecas/ESTILOS-MM-Leo/F4-1 - Leve isso pra oficina.mp4` (42,8 s, md5 `5e84764a…`) e `estudio/pecas/ESTILOS-MM-Leo/F2-1 - Acendeu no painel.mp4` (32,85 s, md5 `7ece4610…`), **e os dois terminam em "7 dias grátis"**. **Sem dado para provar qual arquivo foi ao Gerenciador: falta o print da D-20261231-cria-1 (bloqueada; só o Léo ou a Ana Paula tiram).**
- O cartão B do F2-1 (`estudio/pecas/CARTAO-B-PREPARO/R1-2 - Acendeu no painel - G1.mp4`, 32,85 s, md5 `d3686cea…`) tem a **mesma duração** do F2-1 aprovado (mesmo roteiro, gancho G1), mas **outro nome e outro arquivo**. O anúncio chamado "F2-1" só é o B se alguém renomeou. Para o F4-1 **não existe arquivo com cartão B**: se o F4-1 está no ar, está com o cartão velho.
- **O que o repositório permite concluir (hipótese, não fato):** F4-1 no ar = "7 dias grátis" (não há outra versão); F2-1 no ar = "7 dias grátis", a menos que tenham subido o arquivo de preparo com outro nome. Só o print fecha. Não pausei nada: pausa e subida são do Léo (064).

## Outros pontos da varredura (sem mexer em nada)
1. **O motor já está limpo:** `estudio/motores/estilos_mm/mm.py` l.392–397 só desenha o cartão B. `estilo_6.py` l.888 e `estilo_8.py` l.500 só têm comentário citando o "7 dias". Re-renderizar um estilo hoje sai com o B.
2. **Risco de recaída por texto, não por código:** `estudio/PROMPT-CHAT-CRIATIVOS-MINHAMOTO.md` l.94 e `estudio/pecas/ESTILOS-MM-Leo/BRIEFING.md` l.26 ainda começam com "no final entra 7 dias grátis… LIBERADA (Léo 09/12)". O aviso "OFERTA MUDOU" só vem no fim da linha, e nenhum cita o cartão B. Um chat novo que leia só o começo recria o cartão velho. Sugestão: pôr no início dessas 2 linhas "cartão atual = B, sem prazo e sem preço (DESIGN-MINHAMOTO 31/12)".
3. **"Marque o amigo que ia zerar" desenhado na tela dos Quiz** (`estilo_5.py:88`). O OCR achou em 11 dos 16 (01, 02, 03, 04, 05, 07, 08, 09, 11, 13, 16); nos outros 5 não leu, o que não prova ausência. É a isca que a regra de 18/12 manda tirar (`demandas/entregas/D-20261218-professor-1.md`, seção "O que NÃO troquei"). Não é oferta, mas se o lote Quiz subir, sobe com a isca proibida.

## Como isso aproxima a empresa da meta
Evita subir de novo criativo com promessa falsa (CDC art. 37 e regra da Meta, já citados no DESIGN-MINHAMOTO 31/12). O risco é conta de anúncio e reembolso, que tiram assinante pago. Pra gringa: o cartão sem prazo e sem preço é o único que traduz sem refazer por loja e por moeda.

## Status
`entregue`. Pendente que não depende de mim: o print do Gerenciador (D-20261231-cria-1, Léo). Nada foi apagado, renomeado, renderizado nem subido.
