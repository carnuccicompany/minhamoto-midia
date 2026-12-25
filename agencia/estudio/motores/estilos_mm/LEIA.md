# ESTILOS-MM-Leo · como produzir uma peça (leia inteiro antes de escrever código)

Lote de 6 criativos de VENDA do app MinhaMoto (tráfego pago), um estilo visual por peça, cada um com 2 ganchos (G1 e G2).
Dono: Léo. Ele não tolera erro de execução. A régua completa está em `agencia/DESIGN-MINHAMOTO.md` e
`agencia/estudio/ERROS-QUE-NAO-SE-REPETEM.md` (leia os dois). Abaixo, o que mais pega.

## Onde está cada coisa
- `mm.py`: base visual. Texto medido (`texto`, `bloco`, `pilula`, `cabe`, `quebra`), formas (`ret`, `disco`, `brilho`,
  `particulas`, `fundo_grad`, `camera`), celular com tela real (`tela`, `celular`, `poe_celular`, `entrada_celular`, `toque`),
  legenda falada (`blocos_legenda`, `legenda`), CTA pronto (`cta`, `CTA_DUR`), saída (`render`, `Video`) e provas
  (`folha_quadros`, `folha_recortes`, `fora_da_area`). Leia o arquivo: é curto.
- `voz.py`: roteiros APROVADOS (`ROTEIROS`, `falas`, `QUIZ`) e tempo de cada palavra (`tempos`, `fala_t`, `palavra_t`).
  Enquanto a narração real não existe, `tempos()` devolve uma estimativa; quando existir, o mesmo código usa o tempo real.
  **Toda cena é amarrada ao tempo da fala** (`fala_t`, `palavra_t`), nunca a segundos fixos.
- `som.py`: efeitos (`SFX`), trilha original variada (`trilha`, estilos em `ESTILOS`) e mixagem (`mixar`).
- Telas reais do app: `agencia/designer/assets/telas-app/v1.0.2/` (README lá explica cada tela e os dados fictícios:
  "Minha Titan", Honda CG 160 Titan 2022, 29.800 km). `rolagem/` tem a página inteira.
- **Não edite `mm.py`, `voz.py` nem `som.py`** (outras peças usam ao mesmo tempo). Se precisar de algo novo, escreva no
  arquivo da sua peça. Se achar um bug neles, relate no fim.
- **Não faça commit, push, nem instale nada.** Não leia nem escreva fora de `C:\Users\repal\estudio-mm` e da pasta
  temporária que você criar dentro dela (`C:\Users\repal\estudio-mm\_tmp\<peça>\`).

## O que entregar
`estilo_<n>.py` nesta pasta, com:
- `python estilo_<n>.py G1` e `G2` → `agencia/estudio/pecas/ESTILOS-MM-Leo/R1-<n> - <nome> - G1.mp4` (e G2), 1080×1920, 30 fps,
  com áudio (trilha original + efeitos; a voz entra sozinha quando `tempos()` trouxer `audio`);
- junto de cada MP4: `... - folha.jpg` (`folha_quadros`, 2 a 4 fps) e `... - recortes.jpg` (`folha_recortes` do 1º quadro,
  do gancho, da prova com o app e do CTA);
- um modo rápido `python estilo_<n>.py G1 --quadros` que salva só quadros-chave em PNG (pra revisar sem renderizar tudo).
Estrutura do código: uma função `desenha(t)` que devolve a imagem RGBA do tempo t; camadas pesadas (personagens,
cenários) desenhadas UMA vez em cache (desenhe em 2× e reduza, pra ficar sem serrilhado) e só transformadas por quadro.
Mire em menos de 0,4 s por quadro.

## Regras de formato (regra do Léo de 08/12)
- Tela 1080×1920. **Tudo o que importa** (texto, legenda, personagem principal, celular/tela do app, botão, selos, logo)
  **entre y 300 e 1500 e x 90–990; todo texto entre x 140 e 940.** Fora disso só fundo, cenário e cor sangrando até a borda.
- O celular aparece inteiro dentro dessa área quando é apresentado. Pra ler um detalhe, use zoom/empurrão de câmera: o trecho
  da tela que prova a frase fica dentro da área; o resto do aparelho pode sair.
- A folha dos 3 recortes (9:16 com a interface, 4:5, 1:1) tem que provar que nada some.

## Estrutura que vende
- **1º segundo:** movimento + o elemento mais forte da peça. Proibido abrir parado ou com celular e pergunta genérica.
- **Corpo:** prova com tela REAL do app. A tela prova a frase (falou de histórico → Histórico; nunca tela genérica).
- **CTA:** use `mm.cta(img, t_local)` (4 s; logo, "Baixe agora o MinhaMoto na App Store e no Google Play", cartão
  "7 dias grátis · Depois, apenas R$ 19,90", botão que recebe o toque, selos mais embaixo). Ele entra quando começa a fala ⚠️ OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, quando a 1.0.9 chegou na App Store, decisoes.md): prazo só com OK do Léo (D-20261217-produto-3).
  do CTA e fica no mínimo 4 s. Pode trocar o fundo (`fundo=False`) pra combinar com o estilo, mantendo contraste.
- Duração alvo: 25 a 35 s. Ritmo de corte médio. Nenhum quadro vazio em transição (o próximo elemento entra antes de o
  anterior sumir). Nenhum trecho parado por mais de 1,5 s.
- Legenda falada sempre na tela (a maioria vê sem som): `mm.legenda`, branca, palavra-chave em limão, dentro da área.
  **Nunca legenda e outro texto grande ao mesmo tempo.** Texto de tela fica tempo suficiente pra ler.

## Régua visual e de texto
- Cores: azuis oficiais (`AZUL`, `AZUL_ESC`, `AZUL_CLARO`, `NAVY`), verde-limão (`LIMAO`) só em detalhe pequeno,
  vermelho/âmbar SÓ em alerta. Cada estilo tem paleta própria de cenário, mas a marca aparece nesses tons.
  Nada de "PowerPoint azul", nada de "gritante estilo TikTok".
- Fonte: Poppins (a do `mm.py`). Nunca tudo em maiúscula. Pouco texto: frase de impacto + no máximo 1 linha de apoio.
  Linha nunca termina em artigo/preposição; nenhum texto vaza, encosta em outro ou sai da área (meça com `cabe`/`larg`).
  Balões de HQ e letreiros podem usar outra forma, mas a fonte continua Poppins.
- App: **só tela real e inteira dentro do celular do `mm.py`** (um mockup só, idêntico em tudo). Proibido: card solto imitando
  o app, notificação montada, tela desenhada, tela antiga, recorte flutuando. Pode destacar um trecho com zoom de câmera,
  anel/seta desenhados por fora ou `mm.toque`; não apagar/escurecer partes do print.
- Pessoas: **nenhum rosto**. Boneco sempre de capacete com viseira (ou de costas). Nenhuma marca ou placa legível
  (a placa fictícia da tela do app pode aparecer na tela do app).
- Mecânico é parceiro, nunca vilão. Sem palavrão. Português com "você" (nunca "tu", nunca imperativo de tu).
- Nunca prometer o que o app não faz; nunca citar outro app; número em R$ só o que está na tela real.
- Preço só "R$ 19,90", **nunca "por mês"/"/mês"**. "7 dias grátis" só no cartão do CTA. ⚠️ **OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, quando a 1.0.9 chegou na App Store, decisoes.md): prazo não vai pra peça nem resposta sem OK do Léo (D-20261217-produto-3).**
- Ícone é apoio (pequeno, discreto). Um tratamento de cor por peça. Painel de moto só em km/h.
- Causa técnica crível pra quem entende de moto.
- **Feito do zero:** não copie o visual dos vídeos antigos do Davi (3D low-poly de moto azul na cidade à noite com
  etiqueta flutuante). Cada peça tem cara própria.

## Revisão antes de dizer que terminou (obrigatória)
1. Gere a folha a 3 fps e OLHE (abra a imagem). Confira quadro a quadro: texto vazando/encostando, coisa descentralizada,
   quadro vazio, serrilhado, elemento fora da área, personagem com rosto, tela do app cortada errado, cor fora da régua.
2. Abra em tamanho cheio pelo menos: 1º quadro, gancho, cada cena com o app e o CTA.
3. Confira o `ERROS-QUE-NAO-SE-REPETEM.md` item por item.
4. Pergunta final: "o Léo vai ficar puto com isso?". Se sim, refaça antes de entregar.
No fim, relate em poucas linhas: o que ficou pronto, a duração de G1/G2, o que você mesmo acha fraco, qualquer coisa do
roteiro que a tela real não prova, e bugs achados nos módulos comuns.
