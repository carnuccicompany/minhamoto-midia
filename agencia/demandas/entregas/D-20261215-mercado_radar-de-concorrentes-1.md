# D-20261215-mercado_radar-de-concorrentes-1: TVS no catálogo do app (Sun Tzu, 16/12/2026)

**Resposta curta: 3 de 4 têm arquivo. A Apache RTR 160 4V não tem.** Nada foi alterado no app. Catálogo lido em `/home/claude/minhamotooficial/src/data/models` (commit 70341381). Esta é leitura de arquivo, não teste no app instalado.

## Os 4 modelos da estreia da TVS no Brasil
Fonte: AutoPapo, 13/11/2026 (https://autopapo.com.br/motos/tvs-no-brasil-4-motos-com-mottu/), que lista NTorq 125 (124,8 cm³), Raider 125 (124,8 cm³), Apache RTR 160 4V (159,7 cm³) e Apache RTR 200 4V (197,8 cm³), sem informar ano-modelo. Venda direta em janeiro de 2027 é a nota de Motor em Ação (14/11/2026) citada na demanda.

| Modelo | No catálogo? | Arquivo | Cobertura declarada | Observação |
|---|---|---|---|---|
| NTorq 125 | **Sim, parcial** | `tvs-ntorq-125-race-xp.ts` | doc "2024_2025_br"; anos-modelo 2024 e 2025 | Só a versão **Race XP**. O próprio arquivo diz que "nenhum ano adicional foi inferido". Se a NTorq vendida em 2027 for outra versão ou ano-modelo, não está coberta. Não confirmei qual versão a TVS vende |
| Raider 125 | **Sim, parcial** | `tvs-raider-125.ts` | doc "2024_2025_br"; carburador, 124,76 cm³ | Não achei fonte dizendo se a Raider da estreia (2027) é carburada ou injetada; se for injetada, o arquivo não é fiel. Não confirmei |
| Apache RTR 160 4V | **Não** | nenhum | n/a | Existem só a **RTR 150** (`dafra-tvs-apache-rtr-150.ts`, doc 2009–2014, carburada) e a **RTR 200** da Dafra (`dafra-apache-rtr-200.ts`, doc 2019–2024). Nenhuma é a 160 4V (159,7 cm³). Busca por "RTR 160" no código `src` não achou arquivo de modelo |
| Apache RTR 200 4V | **Sim, parcial** | `tvs-apache-rtr-200-4v-fi-abs.ts` | doc "2024_2025_br"; 197,75 cm³, 4 válvulas, injeção, ABS | Nome do arquivo diz "FI ABS". Não confirmei se a versão vendida em 2027 tem ABS. Há também a RTR 200 da Dafra (2019–2024), que é outra moto |

## Correção do meu radar de 15/12
Eu escrevi "não achei arquivo da Apache RTR 160 em src/data/models". Isso está certo para a 160, mas escondi que NTorq 125, Raider 125 e RTR 200 4V existem. Fica registrado: a pergunta para o Stark/Davi é só a RTR 160 4V e a conferência de versão/ano dos outros três.

## Proposta pro Davi (decisão dele; nada foi feito)
1. Cadastrar a **Apache RTR 160 4V** como arquivo novo (mesmo caminho dos outros: documento técnico e `ingest-dataset.ts`), com fonte oficial da TVS. Prazo útil: antes da venda direta de janeiro.
2. Conferir com o manual TVS Brasil da estreia a versão e o ano-modelo de NTorq e Raider (hoje só 2024/2025, e NTorq só Race XP).
3. A Motoo noticiou que a Apache 160 "já aparece no site da Mottu com manual" (https://www.motoo.com.br/tvs-apache-160-ja-aparece-no-site-da-mottu-com-manual/): é o primeiro lugar pra buscar o manual. Não abri essa página nesta rodada, só o título da busca.

## O que eu não sei
- Quantos usuários do app têm essas motos (sem dados internos).
- Se a busca do app acha "Apache 160" por apelido: só olhei os arquivos de modelo, não a busca.
