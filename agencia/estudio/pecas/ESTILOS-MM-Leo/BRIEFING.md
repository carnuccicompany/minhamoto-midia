# ESTILOS-MM-Leo · 6 criativos de venda do MinhaMoto em 6 estilos diferentes (briefing aprovado pelo Léo em 08/12)

> Para o chat de criativos do MinhaMoto no Claude Code. Leia antes o `agencia/estudio/PROMPT-CHAT-CRIATIVOS-MINHAMOTO.md` e tudo o que ele manda ler. **Os roteiros abaixo estão APROVADOS pelo Léo**: produza exatamente estas falas (pode ajustar uma palavra para caber no tempo, nunca o sentido).

## Objetivo da rodada
- **Conversão:** são criativos de tráfego pago pra vender. Cada segundo precisa trabalhar pra prender e converter: gancho forte, ritmo dinâmico e design no nível mais alto possível.
- **Testar ESTILOS diferentes**, um por criativo. O estilo que vender vai ser replicado em quantidade.
- **Preferência do Léo:** desenho e animação de verdade, com bonecos e cenas. Não só motion de palavra com ícone.
- **Referência que já vendeu:** os criativos do Davi em 3D low-poly com bonecos de capacete, a moto azul do MinhaMoto e a cidade à noite: "Se você não quer se piii", "3 coisas", "Bento x Maurício lojas" e "Bento cabaço bateria".
  - Os arquivos estão no PC do Léo em `7 FIGURES/MinhaMoto/CRIATIVOS LANÇAMENTO/DD/`.
  - Estude o molde antes de começar: narração, legenda palavra a palavra com a palavra-chave colorida, celular entrando com tela real e etiqueta flutuante, final com o logo e "Baixe agora".

## Fluxo de produção (vale pros 6)
1. **Narração primeiro.** Gere a voz de cada roteiro no ElevenLabs.
   - Use a mesma voz dos criativos do Davi (pergunte o ID da voz pro Léo ou pro Davi).
   - A chave da API tem que estar como segredo do ambiente (`ELEVENLABS_API_KEY`), nunca no chat ou em arquivo.
   - Sem a chave, entregue o texto pronto pra o Léo gerar e espere os MP3.
2. **Vídeo em cima da narração.** Monte no tempo de cada palavra (marcas de tempo da fala). Nunca corte no meio de uma palavra ou frase.
3. **Revisão dupla e prova de formato** (seção 4 do prompt), depois entregue.
4. **Nesta rodada o Léo quer os 6 juntos:** você entrega os 6, ele lapida os 6 de uma vez, você corrige todos e repete até aprovar. Cada criativo leva os 2 ganchos (G1 e G2) como versões separadas, pra medir qual vende.

## Regras que valem pros 6
- **Formato:** 9:16 (1080×1920). Tudo o que importa fica entre y 300 e 1500 e x 90 e 990, inclusive a legenda. Nos vencedores do Davi a legenda fica no topo, e isso é cortado no feed: aqui não. Entregue com a folha dos 3 recortes.
- **Telas:** as do app mais atual (confira o GitHub antes; `telas-app/v1.0.2/` está em dia em 08/12). Moto simulada: Honda CG 160 Titan 2022.
- **Final de todos:** logo do MinhaMoto + "Baixe agora o MinhaMoto na App Store e no Google Play" + selos das lojas mais embaixo e separados.
- **[OFERTA] LIBERADA (Léo 09/12):** no final de todos entra "7 dias grátis" em destaque, com "Depois, apenas R$ 19,90" embaixo, no mesmo molde dos vencedores do Davi, **sem "por mês"** (~~"Depois, apenas R$19,90 por mês pra deixar sua moto sempre em dia"~~, regra do Léo de 08/12 no DESIGN-MINHAMOTO.md; alinhado pelo Shelby em 10/12). Nos ganchos e no corpo, não. ⚠️ **OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, quando a 1.0.9 chegou na App Store, decisoes.md): prazo não vai pra peça nem resposta sem OK do Léo (D-20261217-produto-3).**
- **Duração:** 25 a 35 s.
- **Linguagem:** português com "você". Sem rosto real, sem marca ou placa legível.
- **Estilo 2 (3D low-poly):** use os mesmos bonecos e a mesma moto do Davi. Pergunte ao Léo ou ao Davi onde estão os arquivos do projeto (Blender ou outro) antes de começar. Se não houver, avise antes de recriar.

---

## 1 · Antes × depois · estilo: DESENHO 2D (cartoon flat de série animada), tela dividida em cima/embaixo
- **G1:** "Quando foi a última vez que você trocou o fluido de freio da sua moto? Responde rápido."
- **G2:** "Seu mecânico vai perguntar quando você trocou a vela. Você vai saber responder?"

| Narração | Tela |
|---|---|
| "Se você travou pra responder… sua moto tá rodando no chute." | Em cima, em cinza: post-it voando, calendário rasgado, boneco coçando o capacete |
| "E chute em moto vira freio borrachudo na hora de parar, corrente estourada, moto parada no meio da semana." | Três quadros rápidos, com a cor de alerta entrando |
| "Agora olha o outro lado." | A metade de baixo ganha cor e o celular entra (entrada aprovada) |
| "No MinhaMoto, cada troca fica salva, com data, km e valor. Você nunca mais esquece." | Rolagem suave pelo **Histórico** real |
| "E na hora de vender a moto, você mostra o histórico inteiro, e ela vale mais." | Toque em **Exportar histórico** |
| "Baixe agora o MinhaMoto." [OFERTA] | CTA final |

## 2 · Acendeu no painel · estilo: 3D LOW-POLY (o dos vencedores do Davi)
- **G1:** "Se essa luz acender agora, você sabe o que fazer?" (close no painel 3D, luz âmbar pisca com bip)
- **G2:** "Essa luz acendeu. Você tem 3 segundos: para ou segue?" (contagem 3-2-1 na tela, rápida)

| Narração | Tela |
|---|---|
| "Parar no meio da avenida? Seguir e torcer? Ligar pro cunhado?" | Boneco olha o painel, 3 balões em sequência rápida |
| "Errar essa decisão pode transformar uma luz acesa em conserta-motor." | A luz pulsa; corte seco |
| "Com o MinhaMoto, você abre o app e em segundos sabe o que a luz significa e o que fazer agora." | Boneco tira o celular; tela real **Sinais de problema**, toque no item |
| "Sem achismo. Sem pânico. Explicado do jeito que você entende." | Explicação na tela real |
| "Baixe agora e nunca mais fique na dúvida." [OFERTA] | CTA final |

Use só sinais e textos que existem na tela real pra moto simulada.

## 5 · Quiz do km · estilo: PROGRAMA DE AUDITÓRIO (palco, holofote, telão, placar, buzina, plateia)
- **G1:** "Valendo! Se você acertar essa, você entende de moto." (holofote acende)
- **G2:** "Tem 3 segundos. Sua moto depende disso." (contagem já correndo)

| Narração | Tela |
|---|---|
| "Uma CG 160 com 15 mil km. O que já devia ter sido trocado? Pausa o vídeo e escolhe." | A, B e C gigantes no telão |
| (plateia) "3… 2… 1…" + buzina | Contagem e buzina |
| "Se você escolheu a A… sua moto agradece pouco. Escolheu a B? Faltou coisa." | As letras erradas apagam |
| "A resposta certa tem coisa que quase ninguém lembra." | O telão vira o celular com o **plano real** nos 15 mil km; itens aparecem um a um |
| "O MinhaMoto monta esse plano pro SEU modelo e SEU km, e avisa antes de vencer." | Selos de status, aviso |
| "Comenta a letra que você chutou. E baixa o app pra não chutar mais." [OFERTA] | CTA final |

**Obrigatório:** as opções A, B e C e a resposta saem do plano real do app pra CG 160 com 15.000 km. Confira antes de animar e ajuste as falas sobre a A e a B ao resultado real. Mostre as opções ao Léo junto com a primeira entrega.

## 6 · Quanto custa cada km · estilo: DESENHO À MÃO EM CADERNO (lápis rabiscando, papel quadriculado)
- **G1:** "Motoboy: você sabe quanto paga pra rodar 1 km?"
- **G2:** "Você pode estar trabalhando de graça e nem sabe." (lápis risca "LUCRO")

| Narração | Tela |
|---|---|
| "Se você não sabe quanto custa cada km, você não sabe quanto sobra no fim do dia." | Contas rabiscadas, moto e entregas em doodle |
| "No MinhaMoto, você lança o abastecimento e ele mostra na hora quanto custa cada km rodado." | Tela real **Combustível** (custo por km) |
| "E compara os postos: qual rende mais e sai mais barato. Abastecer certo é dinheiro no seu bolso." | **Combustível comparado** real |
| "Baixe agora e descubra quanto sua moto custa por km." [OFERTA] | CTA final |

## 7 · Leve isso pra oficina · estilo: HQ / GIBI (quadros, balões, onomatopeias)
- **G1:** "A pergunta que custa caro na oficina." (balão do mecânico: "E aí, o que vai ser?")
- **G2:** "Nunca chegue na oficina falando 'dá uma olhada geral'."

| Narração | Tela |
|---|---|
| "Quando você não sabe o que pedir, você paga pelo que não precisava, ou esquece o que precisava." | Quadros: boneco "Ééé… dá uma olhada geral?", cara de dúvida |
| "Com o MinhaMoto, você chega com a lista pronta: o que trocar, qual fluido, qual vela, direto do manual do seu modelo." | Quadro com a **Lista para revisão** real e a ficha técnica |
| "Você no controle, sem passar vergonha." | Quadro final: mecânico com joinha, "Assim fica fácil!" (mecânico é parceiro, nunca vilão) |
| "Baixe agora e leve a lista na próxima revisão." [OFERTA] | CTA final |

## 8 · Carteirinha · estilo: PRODUTO PREMIUM EM ESTÚDIO (tipo comercial da Apple), SEM VOZ, só texto + trilha original
- **G1:** "Sua moto tem RG?"
- **G2:** "Isso é a sua moto." (carteirinha girando na luz)

| Texto na tela (uma batida cada) | Tela |
|---|---|
| "Apelido. Placa. Km. Situação." | Câmera passeia pela **Carteirinha** real (placa fictícia Mercosul) |
| "Tudo que ela já fez. Tudo que ela vai precisar." | Celular com **Saúde da moto** e o plano |
| "Moto bem cuidada vale mais." | Close final |
| "Baixe agora o MinhaMoto." [OFERTA] | CTA final |

Trilha original feita por você (`trilha.py`), diferente das outras peças, com cortes no compasso.

---

## Entrega
Pasta: `agencia/estudio/pecas/ESTILOS-MM-Leo/`. Por criativo, entregue:
- os 2 MP4 (G1 e G2);
- a folha quadro a quadro;
- a folha dos 3 recortes;
- o MP3 da narração.

**Nomes provisórios:** `R1-<n> - <ideia> - G1/G2`. Só depois de aprovado vira `K<n> - MinhaMoto - <nome>`.

Notifique o Léo (selo "🎬 ESTÚDIO MM") quando os 6 estiverem prontos pra lapidar.
