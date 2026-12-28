# Base de conhecimento da Carnucci (o combustível do motor)

Tudo que os agentes precisam saber pra trabalhar como se estivessem na empresa há anos. **Uma fonte da verdade por assunto.** Quem alimenta: o Léo (e o Davi), conversando com o Claude no chat. O Claude organiza aqui. Os agentes leem só os arquivos da área deles (contexto enxuto = trabalho melhor e mais barato).

| Arquivo | O que tem | Quem lê |
|---|---|---|
| 01-empresa.md | Carnucci, missão, sócios, como decidimos, o que nunca fazemos | Todos |
| 02-produto.md | MinhaMoto: o que faz, funções, planos e preços (teste com cartão desde 30/11; 3 dias desde 18/12, 1.0.9), plataformas, o que vem por aí | Todos |
| 03-cliente.md | Quem compra, por que compra, dores, linguagem, objeções, por que cancela | Disney, Escobar, Bezos, Stark, Greco |
| 04-concorrentes.md | Quem são, preço, força, fraqueza, o que fazem melhor | Greco, Disney, Escobar, Stark |
| 05-marca.md | Tom, visual, regras (o detalhe fica em agencia/DESIGN-MINHAMOTO.md) | Disney, Bezos, Escobar |
| 06-historico.md | O que já testamos: criativos que bombaram e floparam, campanhas, preços, ideias descartadas e por quê | Todos |
| 07-canais.md | Contas e canais (Insta, TikTok, YouTube, Meta, lojas), o que roda onde, restrições | Disney, Escobar, Bezos |
| 08-regras.md | Limites: o que precisa de OK, o que é proibido, regras das lojas e da Meta que já nos pegaram | Todos |
| 09-numeros.md | Só % e tendências (absoluto fica no repositório privado carnucci-dados) | Turing, Shelby |

## Como alimentar (o jeito mais rápido)
1. O Léo manda áudio ou texto no chat, do jeito que vier, sem organizar ("o cliente típico é...", "aquele criativo da corrente bombou porque...").
2. O Claude transforma em fato limpo e salva no arquivo certo, com a data.
3. Sessões de entrevista: o Claude faz 10 perguntas por vez, de um arquivo, até cada um ficar completo.
4. Fontes automáticas complementam: avaliações das lojas, radar de concorrentes, relatórios das redes e, quando ligados, RevenueCat e AppsFlyer.

Regra: fato do Léo vale mais que suposição de agente. Agente que descobre algo novo (com fonte) propõe a inclusão via Mesa de Demandas pro Shelby aprovar.

## Biblioteca de especialista por área (24/11/2026)
Além destes arquivos da empresa, cada setor tem a própria biblioteca em `areas/<setor>/` (FUNDAMENTOS, FONTES, NOVIDADES). Índice e tarefa de atualização semanal: `areas/ATUALIZACAO.md`.
