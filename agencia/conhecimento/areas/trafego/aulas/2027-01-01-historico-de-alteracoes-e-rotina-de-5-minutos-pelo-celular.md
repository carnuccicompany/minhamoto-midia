# Aula 01/01/2027 · Histórico de alterações da conta e rotina de 5 minutos pelo celular

Setor: Tráfego (Pablo Escobar). Professor-chefe. Protocolo: **isso aproxima a gente do lucro diário?** Sim: nas últimas duas semanas a casa perdeu leitura de teste e ficou presa em perguntas ao Léo porque não sabia **quem ligou o quê, quando** (F4-1 e F2-1 no ar desde 28/12 sem autor; religações de 06, 15 e 20/12 sem autor; AP-4 parado 2 dias sem causa). A Meta já guarda essa resposta. Esta aula ensina a ler ali e a fechar o dia em 5 minutos pelo celular, com o Léo viajando.

## 1. O que é
- **Histórico de alterações (Change History / "histórico de atividades")** do Gerenciador de Anúncios: registro de cada mudança feita na conta, com **quando, qual item, que tipo de mudança e quem fez** (pessoa, regra automática ou "Meta"). Exemplo de linha: "Daily budget changed from $60.00 to $120.00". Fonte: PodVector, 30/12/2026 (https://podvector.ai/articles/paid-marketing/meta-ads-campaigns-targeting-and-audiences/how-to-see-change-history-in-meta-ads-manager); The Ad Spend, 13/07/2026 (https://theadspend.com/blog/meta-ads-change-history): "It records what changed, who changed it, and when."
- **Onde fica** (as duas fontes concordam; menus podem mudar de nome, marcar [confirmar] até print):
  - Conta inteira: Gerenciador de Anúncios → **Visão geral da conta → Histórico de alterações**.
  - Um conjunto ou anúncio: selecionar → **ícone de relógio** na barra, ou Editar → "Ver histórico" no painel lateral.
- **Filtros:** período, nível (campanha, conjunto, anúncio), tipo (orçamento, agenda, público, lance, status de veiculação, criativo) e **"Alterado por"** (pessoa, regra ou Meta). Mudança feita por **regra automática aparece com o nome da regra**; quem saiu da conta pode aparecer como "Meta" (PodVector, citando a Central de Ajuda; não conferido por nós).
- **Oficial da Meta:** o servidor MCP de anúncios tem a ferramenta `ads_account_get_activity_logs` ("Retrieve activity log entries for an ad account, optionally scoped by object, time window, event category, or user"), que espelha a página de histórico da campanha. Prova que o log existe e é lido por objeto, período e usuário. Fonte [OF]: https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-activity-logs (campos da resposta não publicados na página).

## 2. Limites que mudam o jeito de trabalhar
1. **Sem alerta:** "There is no setting in Ads Manager that pushes a change notification to you" (The Ad Spend). Ninguém avisa que alguém ligou um anúncio: **alguém tem que olhar**.
2. **Sem exportação de 1 clique:** filtrar e tirar print (PodVector). → O print é o registro.
3. **Retenção não publicada:** a Meta não diz por quanto tempo guarda; terceiros falam em ~90 dias ou "alguns meses". → **Ler em até 7 dias** e copiar a linha pro nosso registro; não contar com o histórico de dezembro em março.
4. **Celular:** o painel completo é feito pro computador; a saída indicada é abrir adsmanager.facebook.com no navegador do celular em "versão para computador" (PodVector). **Não achamos fonte dizendo que o app do Gerenciador mostra o histórico:** [confirmar] com 1 print do Léo antes de pôr no roteiro dele.
5. **Aprendizado:** mudança significativa (público, criativo novo, evento de otimização, pausar e religar, orçamento ou lance grande) reinicia o aprendizado; o conjunto precisa de ~50 eventos em 7 dias depois da última mudança significativa (The Ad Spend, PodVector; bate com a aula de 04/12). → O histórico também diz **desde quando** o conjunto está "limpo" pra leitura.

## 3. Como o top 1% faz
- **Um dono por conta e um registro por mudança.** O gestor escreve 1 linha no dia (quem, o quê, por quê); o histórico da Meta é a **auditoria** que confere o registro, não o substituto.
- **Ritual diário curto, sempre igual:** gasto do dia contra a média, status de cada conjunto, reprovações, saldo, e o histórico das últimas 24 h filtrado por "Alterado por". Mudança sem autor conhecido = incidente no mesmo dia.
- **Janela de leitura começa na última mudança significativa**, tirada do histórico, não da memória.
- **Regras automáticas com nome que diz o que fazem** (ex.: "R2 entrega parada · notificar"): no histórico fica claro o que foi regra e o que foi gente.
- **Acesso mínimo:** quem não opera tem acesso de análise; sai quem não trabalha mais (do contrário a mudança vira "Meta" ou anônima).

## 4. Erros comuns
- Perguntar "foi você?" quando 1 print do histórico responde quem, quando e o quê.
- Ler alcance de 28 dias ou gasto agregado pra adivinhar que algo foi ligado (lição de 25/12 e 31/12).
- Julgar criativo com janela que começa antes de uma mudança de orçamento ou de criativo.
- Confiar que o histórico vai estar lá daqui a 3 meses.
- Pausar "às cegas" sem saber o que está no ar (Escobar acertou em 31/12 ao não pausar sem print).

## 5. Como aplicamos aqui (regras práticas)
1. **Pergunta de autoria vira pedido de print.** Toda dúvida "quem ligou/pausou/mudou X?" vai ao Léo como: "abre Visão geral da conta → Histórico de alterações, filtra de <data> a hoje, e manda 1 print". Sim/não só se o print não sair. Vale já para **D-20261231-trafego-1** (F4-1 e F2-1 de 28/12) e para a conta do MinhaMoto e a da Ana Paula (Corretores).
2. **Registro no dia, com a linha do histórico:** a 1 linha por mudança (D-20261231-dados-3) ganha a coluna "confere com o histórico? sim/não/sem print".
3. **Rotina de 5 minutos do Léo pelo celular (proposta; o Léo aprova o formato):**
   1. Gerenciador: gasto de hoje por conjunto contra a média de 7 dias (trava de entrega parada, aula 23/12).
   2. Status: algum anúncio reprovado ou conjunto ativo com 0 gasto?
   3. Saldo/pagamento (conta pré-paga: saldo ≥ 2 dias de verba).
   4. **Histórico de alterações, últimas 24 h, "Alterado por"**: tudo tem autor conhecido? Se não, 1 print pro repositório.
   5. UTMify do dia (ranking e lucro): logada? Se não, "SEM DADO" e nada sobe.
   Sai em 1 recado de no máximo 3 linhas; o Tráfego converte em % no placar.
4. **Janela de leitura:** todo parecer de corte/escala escreve "última mudança significativa em <data>, pelo histórico" (ou "sem print").
5. **Regras automáticas só com nome claro** e em "notificar" até o OK do Léo (aula 23/12); o nome aparece no histórico.
6. **Nada muda no Gerenciador por causa desta aula:** só leitura e print. Campanha continua sendo feita pelo Léo, na conta da Ana Paula, pelo Dolphin (uma conta Free por PC).

## 6. Como conferir o trabalho
- Pergunta de autoria no pacote do Léo tem o caminho do histórico e o pedido de print? sim/não.
- Registro de mudanças tem a coluna "confere com o histórico"? sim/não.
- Parecer de escala tem a data da última mudança significativa com fonte? sim/não.

Fontes: The Ad Spend (vende monitor de mudanças; tratar como fornecedor) https://theadspend.com/blog/meta-ads-change-history · PodVector (vende agente de anúncios) https://podvector.ai/articles/paid-marketing/meta-ads-campaigns-targeting-and-audiences/how-to-see-change-history-in-meta-ads-manager · Meta Ads MCP, activity logs [OF] https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-activity-logs
