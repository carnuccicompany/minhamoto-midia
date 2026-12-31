# D-20261228-professor-2 · Portão S (sinal) no pacote da 053: 4 linhas sim/não pro Léo + regra da razão + 'março' no CPA de equilíbrio (Pablo Escobar, 30/12/2026)

**Só proposta.** Nada se liga, instala ou muda. Quem lê é o Léo/Ana Paula no Gerenciador de Eventos da conta da Ana Paula (celular, print serve). Só %/sim/não. Base: aula `conhecimento/areas/trafego/aulas/2026-12-28-qualidade-do-sinal-capi-emq-e-deduplicacao.md` §6 (docs oficiais da Meta: EMQ 0–10, cobertura-alvo 75%). A página oficial da Meta não abriu pra mim nesta rodada (permissão negada): os caminhos de menu abaixo estão **[confirmar]**; o Léo segue o que vê na tela.

## (1) Mensagem única pro Léo (cole no celular): portão S + eventos automáticos
> Léo, 5 minutos no celular, Gerenciador de Eventos → conjunto de dados (pixel) dos Corretores. Manda 1 print de cada ou responde sim/não:
> **S1 · EMQ da compra:** abre o evento "Purchase" (Compra) → qualidade da correspondência. Qual nota (0 a 10)? *[confirmar: aba Visão geral → clicar no evento]*
> **S2 · Pixel + servidor:** a Purchase aparece com origem "Navegador" **e** "Servidor" (API de Conversões) e diz "desduplicado"? sim/não. Se só Navegador: "só Pixel" (a Kavoo pode não mandar pelo servidor; hoje é **SEM DADO**). *[confirmar: detalhes do evento → origem/desduplicação]*
> **S3 · Uma Purchase só, com valor e moeda:** existe só uma Purchase e ela traz valor e moeda, e nenhuma foi criada por evento automático? sim/não. *[confirmar: Configurar eventos → Eventos automáticos / Gerenciar eventos → Adicionados / Histórico; vale até 10/01]*
> **S4 · Razão do dia:** compras da Meta de ontem ÷ pedidos pagos de ontem (Kavoo ou UTMify). Entre 0,8 e 1,1? sim/não (mande os dois números por print; eu faço a conta).
> **S5 · Medição no dispositivo (D-20261231-mkt-2, 31/12):** Gerenciador de Eventos → Fontes de dados → Pixel dos Corretores → Configurações: a "medição no dispositivo" (on-device) está ligada ou desligada? sim (ligada) / não (desligada), com print. *[caminho e nome do item: confirmar na tela; pista de imprensa de dezembro, a página oficial da Meta não abriu, então não é fato]* **Não ligue nem desligue nada.**
> **Extra (eventos automáticos, mesma tela):** "Compra" automática ligada? "Match more events" ligado? Só anote, **não ligue nada**.

Leitura: S1–S4 todos sim (o S5 não reprova o portão: só decide qual fonte a regra da 053 usa, abaixo) ⇒ portão S "sim". Qualquer não ou sem print ⇒ **"sinal não provado"**: a 053 não sobe e o motivo vai pro NOTAS. EMQ < 6 [ESP, página oficial não fixa número] não para campanha: vira 1 pergunta ao Léo sobre o que o checkout manda (e-mail e telefone em hash), só com a política de privacidade da página cobrindo o envio.
Cada resposta registra: data, hora, conta, conjunto de dados, quem tirou o print.

> **Com a resposta do S5 (1 linha):** se **ligada**, a regra da 053 usa **pedidos pagos da UTMify**, não a compra da Meta, e o fator Meta ÷ UTMify só com 7 dias das duas fontes; se **desligada** ou sem print, vale a regra atual sem mudança.

## (2) Regra da razão (entra no pacote da 053)
> **Razão = compras da Meta de ontem ÷ pedidos pagos de ontem. Acima de 1,1 por 2 dias seguidos = suspeita de duplicata ou compra disparando no Pix gerado: a escala congela (nada sobe; nada volta por isso) até a causa estar no NOTAS.** Abaixo de 0,8 = evento perdido: não é motivo de subir, é motivo de olhar o Pixel/servidor. Faixa 0,8–1,1 é a referência da aula (ESP, G2); ajusto com 14 dias medidos.
Nota de conciliação: a razão é por **dia**, sem janela de clique, e os "pedidos pagos" são pagos (Pix gerado não conta). Difere do "fator" de 7 dias da D-20261228-master-1 (que compara as duas fontes de leitura); os dois podem andar juntos.

## (3) 'Fatura de janeiro' → 'fatura de março'
- A cobrança de CBS/IBS começa em **01/03/2027** (Ato Conjunto 27, NOVIDADES 22–23/12 [OF* via imprensa especializada]). O CPA de equilíbrio recalcula com a **1ª fatura de março**; janeiro e fevereiro seguem com o tributo de hoje (k = 1,138 provisório).
- Corrigido: `memoria/agentes/trafego.md` e `trafego-agenda.md` (08/01 → conferir fatura de março, sem apagar o histórico); D-20261228-master-1 §4 já escreve março; nota de correção em `D-20261218-professor-2.md`.
- Ressalva: o pedido da D-20261207-professor-1 (razão real "total cobrado ÷ gasto") continua válido pra trocar o k provisório por qualquer fatura recente; só não é mais "janeiro" por causa da CBS.

## Conferência
4 linhas respondíveis por print/sim/não ✓ · razão escrita ✓ · "janeiro" trocado ✓ · nada ligado ✓ · sem R$ ✓. Não provado: se a Kavoo manda CAPI, qual o EMQ (ambos SEM DADO até print).
