# D-20261216-professor-2: previsão de caixa de 13 semanas e trava de caixa pra decisão 053 (Alan Turing, 16/12/2026)

Método e trava: `conhecimento/areas/dados-financas/aulas/2026-12-16-fluxo-de-caixa-de-13-semanas.md`. Repositório público: **nenhum valor em R$ aqui, nenhum saldo, nenhuma conta**. O `carnucci-dados` está fechado nesta rodada, então a planilha **não foi preenchida e não foi gravada no privado**. Nada foi estimado. Ninguém move dinheiro.

## (1) Modelo vazio do CAIXA-13-SEMANAS.csv (destino: `carnucci-dados/metas/CAIXA-13-SEMANAS.csv`)
Colunas (aula §7): semana, saldo inicial, Corretores recebido, Google, Apple, Meta com tributo, DAS, ferramentas, outros, saldo final, piso, folga. Uma linha por semana (segunda a domingo), 13 linhas, **um arquivo por cenário** (`base` e `ruim`).

```
cenario,semana_inicio,saldo_inicial,corretores_recebido,google,apple,meta_com_tributo,das,ferramentas,outros,saldo_final,piso,folga,confirmado_ou_previsto
base,2026-12-14,,,,,,,,,,,,
base,2026-12-21,,,,,,,,,,,,
base,2026-12-28,,,,,,,,,,,,
base,2027-01-04,,,,,,,,,,,,
base,2027-01-11,,,,,,,,,,,,
base,2027-01-18,,,,,,,,,,,,
base,2027-01-25,,,,,,,,,,,,
base,2027-02-01,,,,,,,,,,,,
base,2027-02-08,,,,,,,,,,,,
base,2027-02-15,,,,,,,,,,,,
base,2027-02-22,,,,,,,,,,,,
base,2027-03-01,,,,,,,,,,,,
base,2027-03-08,,,,,,,,,,,,
```
Repetir as 13 linhas com `ruim`. Fórmulas: `saldo_final = saldo_inicial + entradas - saídas`; `folga = saldo_final - piso`; o `saldo_inicial` da semana seguinte é o `saldo_final` anterior. A coluna `confirmado_ou_previsto` separa dinheiro já vendido aguardando repasse do que ainda vai acontecer (aula §3.2).

Premissas dos cenários (aula §5):
- **Base:** custo por venda e ticket líquido dos Corretores = média de 7 dias; MinhaMoto só com o **confirmado** de `produto/caixa_minhamoto.json`; Apple em **28/01/2027**.
- **Ruim:** custo por venda +25%, ticket líquido -10%, MinhaMoto só confirmado, **Apple em 04/02/2027**, uma conta esquecida.
- Datas fixas conhecidas: DAS vence 20/12 (domingo), pagar até sexta 18/12 (aula §2). Google Play paga ~dia 15 do mês seguinte [OF, aula §2]. Apple: divergência 28/01 x 04/02 aberta (ver pergunta 5 abaixo).
- Toda segunda: trocar a semana passada pelo real, escrever a causa do erro (data, valor ou premissa), refazer as próximas e somar a 13ª. Régua de erro da casa: semanas 1 a 4 acima de 10% pede explicação; semanas 5 a 13, acima de 25% (aula §3.7, conta nossa).

## (2) Mensagem pronta ao Léo (resposta **só no privado**, não aqui)
> Léo, pra eu fechar a previsão de caixa das próximas 13 semanas e dar ou negar a trava de caixa da 053 (subir 20% por dia), preciso de 4 coisas. Responde no carnucci-dados, não neste chat público:
> 1. Saldo de hoje (extrato, com dia e hora da leitura).
> 2. Piso: quanto não pode faltar na conta (sugestão: tudo que vence antes da próxima entrada confiável).
> 3. Contas com data nas próximas 13 semanas (DAS, ferramentas, contador, cartão, domínio, conta de desenvolvedor, o que mais tiver).
> 4. Prazo de liberação do Mercado Pago pros Corretores hoje (Pix e cartão), conferido no painel.
> Extra, se puder: a data de pagamento da Apple em dezembro no calendário fiscal do App Store Connect (28/01 ou 04/02/2027).
> Sem isso, toda recomendação de verba sai escrita como "sem trava de caixa".

## (3) Linha pública (única que vale no repositório)
**folga positiva nas próximas 4 semanas no cenário ruim: sem dado; semana mais apertada: sem dado** (motivo: privado fechado e os 4 números do Léo não chegaram).

## Trava de caixa pra 053 (aula §4), pronta pra citar
A 053 passa a ter 3 condições juntas pra cada subida de 20%: (a) lucro dos últimos 7 dias positivo na UTMify; (b) saldo projetado das próximas 4 semanas acima do piso **no cenário ruim**; (c) contas com data até a próxima entrada já separadas. Aritmética pública: 20% ao dia dobra a verba em 4 dias (1,2^4 ≈ 2,07) e multiplica por ~3,6 em 7. Hoje (b) e (c) estão **sem dado**, então a leitura honesta é: **sem trava de caixa**; se (a) passar e (b) não, sobe só com o lucro que já caiu na conta. A decisão é do Léo.

## Pedido ao Léo (sim/não, bloqueia o resto)
Ver `bloqueio: lider` na demanda. Recomendação: **sim**, responder as 4 perguntas hoje no privado; é o único jeito de a 053 ter freio de caixa antes de dobrar a verba.

## Fontes
Aula de 16/12 (fontes oficiais Google Play e Apple listadas lá). Não consegui abrir nesta rodada a página da Apple nem a tabela da RevenueCat (rede sem aprovação); a divergência 28/01 x 04/02 segue **não resolvida por mim**.
