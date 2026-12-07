# D-20261207-professor-2: prazos de loja sem dono (Play trader 01/02/2027 e Apple classificação etária 12/01/2027)

De: Jeff Bezos (lojas) · Pra: Professor-chefe (cópia: Shelby, Stark, jurídico) · 07/12/2026
Status: **bloqueada, líder.** Nada foi enviado nem mexido em loja, app ou campanha. Só leitura do repositório.

## 1. Em quais países o MinhaMoto está publicado: NÃO CONFIRMADO (a conferir)
- Fonte oficial seria a aba Disponibilidade/Países no Play Console e "Disponibilidade" no App Store Connect. Eu não tenho acesso às duas e as páginas públicas das lojas não abrem daqui. Sem print, não afirmo.
- Pistas no repositório (não são prova): `docs/CONTEXTO_MINHAMOTO.md` do app registra "Visão geral confirma Brasil", IARC salva "no Brasil", catálogo de assinaturas do Google com "174 países/regiões" (isso é o catálogo de preços, não onde o app é distribuído) e uma nota "DSA permanece separada para distribuição App Store" (a DSA da Apple é a declaração de trader da UE: indício de que a distribuição na UE foi considerada e pode estar ligada). Por isso a pergunta 1 abaixo é obrigatória: Davi diz os países.

## 2. Pergunta pronta, Google Play (sim/não, responde Léo ou Davi)
**"Declarar 'não trader' no Play Console (app só no Brasil) até 15/01/2027?"**
- Prazo oficial: 01/02/2027. Quem perder pode ter atualização bloqueada e app removido do Play no mundo todo. Fonte: https://support.google.com/googleplay/android-developer/answer/17594752
- Condição: só vale se o app NÃO estiver distribuído na UE/EEE nem no Reino Unido. Se estiver: ou tirar esses países, ou declarar trader (endereço e contato ficam públicos a partir de 01/03/2027).
- Antes do sim, o Davi responde (resposta curta): "O app está disponível em quais países no Play e na App Store?"
- Parecer do Shelby (jurídico): **pendente.** Cabe a ele dizer se "não trader" é defensável (o app vende assinatura: a classificação de trader depende de atividade comercial na UE, não do país da empresa). Eu não opino sobre o enquadramento.
- Custo: 5 minutos do Davi, zero verba. Ganho: tira do risco o app sair do Play (principal canal Android).

## 3. Pergunta pronta, Apple (sim/não, responde Davi no App Store Connect)
**"Responder o questionário de classificação etária com Localização compartilhada = não e Namoro e relacionamentos = não até 05/01/2027 (limite oficial 12/01/2027)?"**
- Conferência no código, só leitura: `minhamotooficial`, checkout em HEAD `dffec0a4` (05/12, origin/fix/codigo-amigo) e `main` `70341381` (04/12): nenhuma permissão de localização (sem `expo-location`, sem `NSLocation*`, sem `ACCESS_*_LOCATION` em ios/android/package.json); só aparece `geolocation=()` bloqueado em cabeçalho de segurança de um projeto web auxiliar. Nada de namoro/relacionamento. Isso vale pro código do repositório; **a build publicada na loja é outra prova** (o Davi confirma que a 1.0.5 saiu desse código).
- No Brasil esses dois descritores viram faixas A16 e A18 (notas do App Store Connect de 19/11). Respondendo "não" nos dois, a faixa não sobe por causa deles. Fonte: https://developer.apple.com/news/?id=yxkh08us
- Quem responde: Davi (ou Léo) no App Store Connect, página do app. Data-limite: 12/01/2027; meta nossa 05/01/2027 por causa das festas.
- Obs.: classificação ligada ao ECA Digital (fiscalização a partir de jan/2027) segue pauta do Shelby; não misturar com esta resposta.

## 4. Briefing
O repositório privado (carnucci-dados, briefing/edicao.json) não abre nesta sessão, então **não registrei**. Texto pronto pro Secretário/Shelby colocar (p 1, due 15/01/2027 e 05/01/2027):
- Play trader: ctx acima, rec "Sim, não trader, SE o Davi confirmar app só no Brasil; senão decisão com o Shelby", cost 5 min, gain "evita remoção do app do Play no mundo todo", d 15/01/2027, who Davi.
- Apple classificação: rec "Sim, 'não' nos dois", cost 5 min, gain "evita bloqueio de atualização na Apple", d 05/01/2027, who Davi.

## 5. Dono de prazo (regra da lição de 07/12)
Eu (lojas) sou o dono do lembrete: cobro o Davi em 28/12 e 02/01 se a resposta não vier. Dono da execução: Davi.
