# Relatório semanal das lojas · 30/11/2026 (semana 23 a 29/11)
Jeff Bezos (lojas). Fontes: `dados/avaliacoes/ultimas.json` (coleta 29/11 16h15Z, status ok nas duas lojas), `respostas.json`, e o privado (só leitura, aqui em %/faixas).

## Em uma linha
**Nota do Google Play abaixo da meta (3,8 contra 4,7+) e o único comentário novo da semana é um 1★ de "não conecta após o login", o segundo problema de conexão/sincronização/abertura no Play em 2 semanas.** App Store segue 5★. Os anúncios do fim de semana puxaram muito download no iOS; a nota do Play é o ponto frágil agora.

## 1. Nota contra a meta 4,7+
| Loja | Nota | Base | Leitura |
|---|---|---|---|
| App Store | 5,0 | só 5★ na janela da coleta | Acima da meta. Base pequena. |
| Google Play | **3,8** (Total Average Rating do Console, último dado 25/11) | poucas avaliações | **Abaixo da meta e abaixo de 4,5.** Era 5,0 em 10/11, caiu pra 3,4 em 12/11, 3,7 em 19/11 e 3,8 desde 21/11. |
- Ressalvas: a nota do Console conta estrelas sem texto; a API só devolve ~7 dias de texto. O relatório de avaliações do Console parou em 25/11 (**dado do Play com mais de 4 dias; o coletor precisa ser olhado**, já existe a demanda D-20261124-lojas-1 de alerta de coleta parada).
- Com base tão pequena, 1 avaliação mexe muito: "1 de 3" vale mais que qualquer porcentagem.

## 2. Avaliações novas da semana, por estrela
| Estrela | App Store | Google Play |
|---|---|---|
| 5★ | 0 | 0 |
| 4★ | 0 | 0 |
| 1–3★ | 0 | **1 (1★, 29/11)** |
- Play 1★ (id 9cf8bcc9, 29/11, motorola edge 50 neo, sem versão informada): "Não conecta após o login". Rascunho de resposta pronto, **parado esperando o OK do Léo**.
- As 5 avaliações da App Store na janela são de 9 a 18/11 (todas 5★, todas já respondidas).

## 3. Temas que se repetem
| Tema | Ocorrências no Play desde 10/11 | Obs. |
|---|---|---|
| **Conexão / login / sincronização / abertura** | **4 de 5 comentários de 1★** ("não abre", "não funciona", "logou e falha ao sincronizar", "não conecta após o login") | **Se repete.** Vai pro Stark (demanda abaixo). |
| Pagamento / cobrança | 0 | — |
| Pedido de recurso | 0 nesta semana | — |
- Desde 17/11 o 1★ do Play é sempre o mesmo tipo de falha de entrada no app. Nenhum 1★ do iOS: o problema parece de Android (a confirmar com versão e aparelho: o coletor não traz a versão do app no Play).

## 4. Respostas publicadas e rascunhos parados
- **Publicadas:** todas as 4–5★ (modo automático) e as 1★ de 17/11 (OK do Léo no chat).
- **Rascunhos parados (1–3★, só com OK do Léo):** 
  - ec124592 (1★ de ~20/11, "falha ao sincronizar"): **10 dias parado**; já saiu da janela de 7 dias da API do Play (confirmado em 27/11), então a resposta continua possível só pelo Console.
  - 9cf8bcc9 (1★ de 29/11, "não conecta após o login"): novo, 1 dia.
- Texto dos dois está no guia (modelo "1–2★ bug"), sem "grátis/teste". Proposta: o Léo diz "ok" e publicamos os dois no mesmo dia.

## 5. Posição nas buscas e ASO (só proposta, o Léo aprova)
- **Posição nas buscas:** sem medição. O ambiente não abre apps.apple.com nem play.google.com (proxy), e não há ferramenta de ranking ligada. A conferir; precisa de ferramenta de ASO (ou o Léo colar posição das 5 palavras: manutenção de moto, revisão moto, óleo moto, controle de gastos moto, IPVA moto).
- **Ficha atual:** sem acesso ao texto vivo da ficha, então **não proponho título/subtítulo novos** (não invento texto de loja). Regras oficiais de metadados do Play: [Best practice for your store listing](https://support.google.com/googleplay/android-developer/answer/13393723) e [política de metadados](https://support.google.com/googleplay/android-developer/answer/9898842) (a busca só devolveu os links; limites de caracteres ficam "a conferir" até alguém abrir a página).
- **Proposta em pé (já aprovada em parte, aguarda OK final do Léo):** os 3 prints da variação A (rascunho em `agencia/demandas/entregas/D-20261123-lojas-3-print*.png`, PROVISÓRIOS: telas de 18/11, anteriores à build nova). Antes de subir: refazer com tela da build publicada, tamanhos oficiais conferidos, testar pelo PPO (Apple) e pelo experimento de gráficos (Play). Barra: +10% relativo visita→instalação. **Ainda não está pronta pra ir à loja**, por isso não vira pedido de OK hoje.
- **Antes de qualquer ASO no Play:** com nota 3,8, mexer em print rende menos que consertar o login (a nota é conversão).

## 6. O que da loja mexe nos novos assinantes pagos por semana
- **Meta semanal: 0% atingida** (resumo em % do carnucci-dados). A semana teve muito mais download no iOS (dezenas por dia em 27 e 28/11, contra poucos por dia antes), vindo do tráfego dos anúncios; **o gargalo está depois do download**, não na loja.
- Android: o Play registrou só alguns instalados na semana (coleta até 25/11) e a nota é a pior da casa; quem chega pelo Android e vê 3,8 desiste, e quem instala e não conecta nunca chega ao paywall. O reparo do login é a alavanca de loja que mais pode mexer assinante pago.
- Já em andamento: D-20261126-lojas-2 (promessa do anúncio x prints, Disney, 03/12) e D-20261126-lojas-3 (% de instalação por origem, Turing, 03/12). Nada novo nelas hoje.

## 7. Ações da semana
- **Demanda nova pro Stark (P1):** D-20261130-lojas-1, bug de login/conexão no Android, com o relato.
- Dúvida repetida pra biblioteca: nenhuma nova. Resposta pronta pra "não conecta/não abre" já existe no guia.
- Pendências do Léo: OK dos 2 rascunhos de 1★; nota oficial do Play pelo Console (o Console bate com a API?).
- Pendências do Davi (de 27/11, professor-2): registro Android, descritores Apple (até 05/01/2027), IARC (até 11/12/2026). Lembrete em 04/12.
