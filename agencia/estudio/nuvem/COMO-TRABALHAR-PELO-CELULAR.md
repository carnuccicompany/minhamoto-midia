# Trabalhar pelo celular com o notebook desligado (viagem a partir de 23/12)

## A ideia
- **Controle remoto** (o que o Léo usa hoje) só funciona com o notebook ligado.
- **Sessão na nuvem** roda num computador da Anthropic. Dá pra abrir pelo app do Claude no celular, aba Code, ou pelo navegador do tablet em claude.ai/code.
- Ela baixa este repositório, trabalha e devolve o resultado num ramo do GitHub. O notebook pode ficar desligado.
- Por isso tudo que o estúdio precisa mora aqui no repositório: regras, roteiros, motores, cenas do mascote, trilha e telas do app.

## Configurar uma vez (Léo ou Davi, uns 10 minutos, antes de 23/12)
1. Entre em **claude.ai/code** com a conta de sempre e conecte o GitHub (`carnuccicompany`), se ele pedir.
2. ~~Crie um ambiente na nuvem chamado **Estúdio MinhaMoto**~~ Use o ambiente **Default** (vale o `CLAUDE.md` de 18/12; corrigido em 21/12) e confira se está preenchido:
   - **Acesso à rede:** Limited, com "Allow package managers" marcado.
   - **Domínios liberados** (um por linha): `huggingface.co`, `*.huggingface.co` e `*.hf.co`. É de lá que vem o modelo que escuta a fala.
   - **Segredo de rede** (Network secret):
     - host: `api.elevenlabs.io`
     - cabeçalho: `xi-api-key`
     - valor: a chave do ElevenLabs, que **você** digita.
     - O Claude nunca vê a chave, e ela não aparece depois de salva. Nunca mande a chave no chat.
   - **Setup script:** cole o conteúdo de `agencia/estudio/nuvem/setup.sh`. Ele instala ffmpeg, numpy, scipy, pillow e faster-whisper.
3. Abra uma sessão nesse ambiente e mande: **"teste do estúdio na nuvem"**. A sessão faz o teste de baixo.

## Teste do estúdio na nuvem (o que a sessão deve fazer)
1. Rodar `python3 -X utf8 agencia/estudio/motores/mascote/barato/ouvir.py <um mp3 qualquer>`. Isso confere ffmpeg e o modelo que escuta a fala.
2. Gerar uma fala curta com a voz "Mascote MinhaMoto" usando `agencia/estudio/motores/estilos_mm/voz.py`. Isso confere a chave.
3. Trocar a boca de uma cena:
   - comando: `python3 -X utf8 agencia/estudio/motores/mascote/barato/fala2.py 2 108 <fala.mp3> "<texto exato>" teste.mp4`
   - na primeira vez ele monta o banco de bocas, o que leva uns 10 minutos.
4. Commitar o mp4 em `agencia/estudio/pecas/nuvem/` num ramo e passar o link do arquivo no GitHub. No celular ele abre pelo botão "View raw".

## Limites da nuvem
- A máquina tem 4 processadores, 16 GB de memória e nenhuma placa de vídeo. Dá conta do motor de boca e da montagem. Gerar vídeo com IA continua sendo pelo ElevenLabs.
- Não tem o Chrome do Léo com as contas logadas. Nada de Instagram, ElevenLabs pelo site ou Gerenciador de Anúncios por lá.
- Arquivos do notebook (`_tmp`, Documentos, 6/7 FIGURES) **não existem** na nuvem. Também não existe a memória local do Claude: o que importa tem que estar neste repositório.
- Os vídeos voltam por commit num ramo. Mandar o link do GitHub pro Léo abrir no celular.
- Tarefa agendada (rotina) da nuvem roda com o notebook desligado, com essas mesmas regras. **Exceção (fato de 22/12, D-20261221-master-12):** as 3 tarefas presas ao Chrome do notebook (Leitura da UTMify, Placar dos Corretores, Arquivar posts antigos) ficam suspensas pelo agendador (`device_absent`) enquanto o notebook estiver desligado; sem leitura da UTMify do dia, a verba não sobe (vale desde 21/12).

## Onde está o motor do mascote
- ~~`agencia/estudio/motores/mascote/barato/`: troca só a boca das cenas aprovadas.~~ **Reprovado pelo Léo em 18/12** (boca errada às vezes, bochecha esquisita). Fica só como teste técnico; ver erro 41 em `ERROS-QUE-NAO-SE-REPETEM.md`.
  - `cenas/s1..s7.mp4`: as 7 cenas aprovadas do episódio 1.
  - `fala2.py`: `fala2.py <cena> <quadro inicial> <audio> "<texto exato>" <saida.mp4>`. O texto precisa ter o mesmo número de palavras que o Whisper ouvir.
  - `banco.py` monta o banco de bocas (`banco.npz`, gerado na hora e fora do git). `rosto.py` acha o rosto em cada quadro (`r1..r7.npy`).
  - Trechos de frente bons pra trocar a boca (quadros a 24 por segundo):
    - s1: 8–72 e 148–169
    - s2: 108–217
    - s3: 40–66 e 148–200
    - s4: 146–193
    - s5: 134–150 e 162–193
    - s6: 2–72
    - s7: 38–169
  - `modelo_ep1/`: a montagem do vídeo-modelo aprovado (celular com telas reais, legenda Placa, cartão final com os selos), mais a narração e a trilha dele. Episódio novo parte daqui.
- Roteiro do episódio 2: `agencia/estudio/quadros/mascote/EP02-roteiro.md`.
