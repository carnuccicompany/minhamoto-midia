# Quiz do MinhaMoto · 15 roteiros de janeiro/2027 (v3, 18/12/2026: temas e perguntas aprovados pelo Léo)

> Produção (20/12): o arquivo é numerado a partir do Quiz 01, que já existia. Ep 1 = Quiz 02 (pronto), Ep 2 = Quiz 03 (pronto), Ep 3 a 5 = Quiz 04 a 06 (faltam as vozes). Falas finais em `motores/estilos_mm/episodios.py`.

Pedido do Léo (17/12): 15 episódios de cada quadro pra janeiro. **v2 (17/12, 20h28):** o Léo pediu quiz **variado**, com coisa que o motoqueiro sabe e curte ("que brisa"), não só manutenção. Por isso a v1 (toda tirada do manual do app) virou 4 episódios de manutenção dentro de uma série mais variada: pilotagem, lei, equipamento, tipos de moto, corrida, curiosidades. **Tudo rascunho até o OK do Léo, um episódio por vez.**

## Regras deste quadro (DESIGN-MINHAMOTO + Léo 17/12)
- 5 perguntas: 2 fáceis, 1 média, 1 difícil, 1 muito difícil.
- **Nunca pergunta de marca ou modelo específico:** quem não tem aquela marca não sabe responder e larga o vídeo.
- Pergunta que conecta com motoqueiro: o que ele vive na rua, o que ele curte, o que ele discute no grupo.
- 3 opções, contagem de 5 s com as opções na tela, pausa real sem voz. A posição da certa varia na produção.
- Explicação de uma frase depois de cada resposta, com uma zoeira leve quando couber.
- O app só aparece na chamada final. Fecho: "Agora conta pra gente: qual é o seu nível?" + níveis (a pergunta é o convite; sem pedir "comenta", "curte" ou "marca") → "Segue o MinhaMoto" → "E baixa agora o MinhaMoto, na App Store ou na Play Store!" + selos. Sem preço.
- Fonte: "app" = conteúdo do próprio MinhaMoto (`content.ts`). "conferir" = fato geral que precisa de link antes de gravar (lei, física, história). Nada vai pro vídeo sem fonte.

## Roteiro do apresentador (modelo: Quiz 01 aprovado)
O Quiz 01 que já está pronto é a referência de fala. Todo episódio segue o mesmo esqueleto, mudando o gancho, as entradas e a isca do fecho:

| Momento | Fala (Quiz 01) |
|---|---|
| Abertura | "Quiz do MinhaMoto! Cinco perguntas, da mais fácil até a mais cabulosa. Conta quantas você acerta." |
| Entrada 1 | "Primeira, só pra aquecer." + pergunta + "A: … B: … C: …" |
| Contagem | "5… 4… 3… 2… 1…" (5 segundos, com as opções na tela) |
| Revelação | "É a B!" ou a resposta dita com emoção + a explicação curta |
| Entrada 2 | "Segunda, ainda tá fácil." |
| Entrada 3 | "Terceira, agora começou a apertar." |
| Entrada 4 | "Quarta, aqui muita gente cai." |
| Entrada 5 | "Quinta, só pra quem manja muito." |
| Níveis | "Agora conta pra gente: qual é o seu nível? Até uma: garupa profissional. Duas: piloto de domingo. Três: motoqueiro raiz. Quatro: mecânico de calçada. Acertou as cinco? [nível 5/5]!" |
| Isca | "Comenta aí o seu nível, e marca aquele amigo que ia zerar. Segue o MinhaMoto pra não perder o próximo." |
| CTA | "E baixa agora o MinhaMoto, na App Store ou na Play Store!" + selos |

- **Nível 5/5 do Quiz:** o Quiz 01 usou "Lenda do corredor", nome que o Léo reprovou no Raiz (16/12). Proposta: usar também "Nasceu de capacete" aqui, ou outro nome só do Quiz. **Decisão do Léo.**
- Abaixo, cada episódio tem a **abertura própria**, as **entradas** (variando as do Quiz 01 pra não ficar igual toda vez) e a **isca do fecho** ligada ao tema. A revelação usa a explicação de cada pergunta.
- Revisão de 18/12: troquei as perguntas que repetiam o Quiz 01 (freio dianteiro e TWI) e conferi que nenhuma é impossível; a "muito difícil" é coisa que motoqueiro experiente sabe, não pegadinha de engenheiro.

## Mapa
| Ep | Tema | Gancho |
|---|---|---|
| 1 | Peças da moto | "Você sabe o nome das peças da sua moto? Vamos ver." |
| 2 | Pilotagem de verdade | "Pilotar todo mundo pilota. Saber pilotar é outra coisa." |
| 3 | Luzes do painel | "Acendeu uma luz no painel. Você sabe o que ela quer?" |
| 4 | Lei e trânsito | "Essa aqui livra você de multa. Ou não." |
| 5 | Tipos de moto | "Naked, trail, custom... você sabe a diferença ou só finge?" |
| 6 | Chuva | "Choveu. Quem sabe chega, quem não sabe cai." |
| 7 | Equipamento | "Seu capacete te protege mesmo? Responde aí." |
| 8 | Freios | "Freio não é lugar pra chute. Bora." |
| 9 | Motor sem segredo | "Cilindrada, torque, cavalo... bora ver se você manja." |
| 10 | Pneus | "Pneu é a única coisa que encosta no chão. E você cuida?" |
| 11 | Corrida e pista | "Quem assiste corrida de moto vai gabaritar. Será?" |
| 12 | Corrente e manutenção | "A corrente da sua moto tá pedindo socorro e você nem sabe." |
| 13 | Curiosidades da moto | "Coisa de moto que nem motoqueiro velho sabe." |
| 14 | Verdade ou mito | "Seu tio te falou. Mas é verdade?" |
| 15 | Especial Mestre | "Só pergunta casca grossa. Hoje separa o raiz do curioso." |

---

## Ep 1 · Peças da moto
**Abertura:** "Quiz do MinhaMoto! Hoje é peça da moto. Cinco perguntas, da mais fácil até a mais cabulosa. Conta quantas você acerta."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa todo mundo já viu acender." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só quem já sujou a mão."
**Isca do fecho:** "Comenta seu nível e marca o amigo que não sabe nem onde fica a vela." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Qual peça solta a faísca que faz o motor funcionar? · A) **Vela** · B) Bateria · C) Retentor · "Vela gasta: moto pega mal e bebe mais." (app)
2. **Fácil:** Acendeu a luz do ABS. O freio parou de funcionar? · A) Sim, parou tudo · B) **Não, só perdeu o antitravamento** · C) Só o de trás parou · "Freio continua, só sem a ajuda. Vai na calma." (app)
3. **Média:** Corrente, coroa e pinhão gastos. Como é o certo trocar? · A) Só a corrente · B) Só a coroa · C) **Os três juntos, em kit** · "Peça nova com peça gasta acaba com a nova rapidinho." (app)
4. **Difícil:** Óleo escorrendo no tubo da suspensão da frente. Qual peça deu problema? · A) **Retentor** · B) Pastilha · C) Cárter · "Óleo na bengala é retentor pedindo troca." (app)
5. **Muito difícil:** Os dentes da coroa estão "em gancho". O que quer dizer? · A) Coroa nova amaciando · B) **A coroa chegou no fim da vida** · C) Corrente frouxa demais · "Dente em gancho, troca o kit." (app)

## Ep 2 · Pilotagem de verdade
**Abertura:** "Quiz do MinhaMoto! Pilotar todo mundo pilota. Saber pilotar é outra coisa. Cinco perguntas, bora?"
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa é de estrada." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem pilota de verdade."
**Isca do fecho:** "Comenta seu nível e marca aquele amigo que se acha piloto de MotoGP." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Na curva, pra onde você deve olhar? · A) Pro chão, perto da roda · B) **Pra onde você quer ir, a saída da curva** · C) Pro painel · "A moto vai pra onde o olho vai." (conferir)
2. **Fácil:** Pra ultrapassar um caminhão, qual é o lado certo? · A) **Pela esquerda** · B) Pela direita · C) Tanto faz · "Pela direita, você some do retrovisor dele." (conferir: CTB)
3. **Média:** Distância segura do veículo da frente, no seco. Qual é a regra? · A) Um carro de distância · B) **Pelo menos 2 segundos** · C) Colado, pra ninguém entrar na frente · "Conta 'mil e um, mil e dois' depois que ele passar de um ponto." (conferir)
4. **Difícil:** Reduzir a marcha pra ajudar a moto a perder velocidade tem nome. Qual? · A) **Freio motor** · B) Contragiro · C) Embreagem seca · "Ajuda, mas não substitui o freio." (conferir)
5. **Muito difícil:** Em velocidade, pra moto inclinar pra direita, você empurra qual lado do guidão? · A) **O direito** · B) O esquerdo · C) Nenhum, só o corpo · "É o contraesterço. Parece errado, mas é assim que a moto deita." (conferir)

## Ep 3 · Luzes do painel
**Abertura:** "Quiz do MinhaMoto! Acendeu uma luz no painel. Você sabe o que ela quer? Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa você já viu acender." · 3) "Terceira, agora o bicho pega." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem manja muito."
**Isca do fecho:** "Comenta seu nível e marca o amigo que roda com luz acesa no painel." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Acendeu a luz com a letra "N". O que é? · A) **Moto em ponto morto** · B) Nível de óleo baixo · C) Modo noturno · "N é neutro, o jeito seguro de dar a partida." (app)
2. **Fácil:** Acendeu a luz da reserva. O que fazer? · A) Rodar até morrer · B) **Abastecer na próxima chance** · C) Desligar a moto na hora · "E não vive na reserva: a sujeira do fundo do tanque circula." (app)
3. **Média:** A luz da pressão do óleo acendeu andando. Primeira atitude? · A) Acelerar até em casa · B) **Parar em lugar seguro e desligar** · C) Ignorar se estiver andando bem · "Pressão de óleo não se discute." (app)
4. **Difícil:** Luz de injeção acesa, moto andando normal. E aí? · A) Parar e chamar guincho · B) **Seguir com cuidado e agendar leitura com scanner** · C) Liga e desliga até apagar · "A central achou falha num sensor. O scanner diz qual." (app)
5. **Muito difícil:** A luz de reserva acende com o tanque cheio. Culpado? · A) Gasolina adulterada · B) **Sensor de nível do tanque** · C) Bateria fraca · "Tanque cheio e luz acesa é o sensor mentindo." (app)

## Ep 4 · Lei e trânsito
**Abertura:** "Quiz do MinhaMoto! Edição lei de trânsito. Essas aqui livram você de multa. Ou não."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa é obrigação." · 3) "Terceira, essa dá discussão no grupo." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, essa quase ninguém sabe."
**Isca do fecho:** "Comenta seu nível e marca aquele amigo que vive tomando multa." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** De moto, o farol tem que ficar aceso de dia? · A) **Sim, dia e noite** · B) Só à noite · C) Só na estrada · "Farol baixo aceso o tempo todo. Multa boba de tomar." (conferir: CTB)
2. **Fácil:** Capacete é obrigatório pra quem? · A) Só pro piloto · B) **Piloto e garupa** · C) Só na estrada · "Cabeça de garupa também não tem estepe." (conferir: CTB)
3. **Média:** Andar no corredor entre os carros é proibido pelo Código de Trânsito? · A) Sim, dá multa sempre · B) **Não tem proibição específica** · C) Só é liberado pra motoboy · "O artigo que proibia foi vetado. Mas corredor exige juízo." (conferir: CTB, veto)
4. **Difícil:** Garupa criança: a partir de que idade pode? · A) 5 anos · B) 7 anos · C) **10 anos** · "Abaixo de 10 é infração gravíssima." (conferir: CTB art. 244)
5. **Muito difícil:** Viseira fumê, à noite. Pode? · A) Pode, se for original · B) **Não pode** · C) Só na cidade · "Fumê é só de dia. À noite, viseira clara." (conferir: resolução do Contran)

## Ep 5 · Tipos de moto
**Abertura:** "Quiz do MinhaMoto! Naked, trail, custom... você sabe a diferença ou só finge? Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, ainda tá fácil." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem vive de moto."
**Isca do fecho:** "Comenta seu nível e conta qual é o tipo da sua moto." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Moto "naked" é a que... · A) **Não tem carenagem** · B) Não tem placa · C) Vem sem banco · "Pelada mesmo: motor à mostra." (conferir)
2. **Fácil:** Scooter troca de marcha como? · A) Pedal no pé · B) **Sozinha, é automática** · C) Botão no guidão · "Acelera e vai. O câmbio é por correia." (app: CVT)
3. **Média:** Moto "trail" foi feita pra quê? · A) Só pista de corrida · B) **Asfalto e terra** · C) Só entrega · "Encara buraco, terra e estrada." (conferir)
4. **Difícil:** O que diferencia uma "big trail"? · A) **Motor grande pra viajar longe, no asfalto ou na terra** · B) Ser só de terra · C) Ter três rodas · "A moto de quem quer sumir no mapa." (conferir)
5. **Muito difícil:** Moto "custom" tem qual característica clássica? · A) Guidão baixo e pilotagem deitada · B) **Banco baixo, pés à frente e postura relaxada** · C) Pneu de trilha · "Sem pressa, com estilo." (conferir)

## Ep 6 · Chuva
**Abertura:** "Quiz do MinhaMoto! Choveu. Quem sabe chega, quem não sabe cai. Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa salva tombo." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem roda na chuva todo dia."
**Isca do fecho:** "Comenta seu nível e marca o amigo que sai sem capa de chuva." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Primeiras freadas depois da chuva. O freio responde... · A) Mais forte · B) **Mais fraco, disco molhado responde menos** · C) Igual · "Freia antes e com calma." (app)
2. **Fácil:** Na chuva, o que escorrega mais? · A) Asfalto liso · B) **Faixa pintada e tampa de bueiro** · C) Paralelepípedo seco · "Pintura e metal molhados viram sabão." (conferir)
3. **Média:** Quando a chuva começa, a pista fica pior... · A) **Nos primeiros minutos** · B) No meio do temporal · C) Depois que para · "A garoa mistura com o óleo da pista. Por isso derruba mais." (conferir)
4. **Difícil:** O pneu perde contato com o chão por causa da água. Nome disso? · A) **Aquaplanagem** · B) Derrapagem seca · C) Empeno · "Por isso sulco de pneu importa." (conferir)
5. **Muito difícil:** Depois de pegar chuva, o que a corrente precisa? · A) Nada · B) **Limpar e lubrificar: a chuva lava o lubrificante** · C) Ficar no sol · "Chuva tira a proteção. Corrente seca gasta o kit." (app)

## Ep 7 · Equipamento
**Abertura:** "Quiz do MinhaMoto! Seu equipamento te protege mesmo? Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa é óbvia. Ou não." · 3) "Terceira, essa pouca gente sabe." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem leva segurança a sério."
**Isca do fecho:** "Comenta seu nível e marca o amigo que pilota de chinelo." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Qual capacete protege o queixo? · A) Aberto · B) **Fechado (integral)** · C) Os dois igual · "Numa queda de frente, o queixo é o primeiro a bater." (conferir)
2. **Fácil:** Pilotar de chinelo é seguro? · A) Pode, se for perto · B) **Não, o pé fica sem proteção nenhuma** · C) Só de dia · "Chinelo não segura nem a sua dignidade." (conferir: CTB proíbe calçado que não se firma no pé)
3. **Média:** Seu capacete caiu feio no chão. E agora? · A) Se não trincou por fora, tá ok · B) **Pode ter perdido a proteção por dentro: o ideal é trocar** · C) É só lixar · "O isopor de dentro amassa e não volta." (conferir)
4. **Difícil:** Numa queda, a luva protege principalmente o quê? · A) Esquentar a mão · B) **A palma, que é a primeira a tocar o chão** · C) O celular · "O instinto é pôr a mão no chão." (conferir)
5. **Muito difícil:** O selo do Inmetro no capacete serve pra quê? · A) Enfeite · B) **Mostrar que ele foi certificado, como a lei exige** · C) Mostrar a cor original · "Sem selo é multa e é risco." (conferir: CTB/Contran)

## Ep 8 · Freios
**Abertura:** "Quiz do MinhaMoto! Freio não é lugar pra chute. Cinco perguntas, bora."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa você já ouviu." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem manja muito."
**Isca do fecho:** "Comenta seu nível e marca o amigo que só para no pé." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Como testar o freio rapidinho antes de sair? · A) **Apertar os dois com a moto parada** · B) Frear forte na primeira esquina · C) Olhar a cor do disco · "Aperta e sente a firmeza." (app)
2. **Fácil:** Barulho de metal contra metal ao frear. E agora? · A) Roda mais uns dias · B) Passa óleo no disco · C) **Para de rodar e vê as pastilhas** · "Pastilha no fim come o disco." (app)
3. **Média:** O manete ficou "esponjoso", vai quase até o fim. O que pode ser? · A) **Ar no sistema, fluido velho ou pastilha no fim** · B) Pneu murcho · C) Corrente frouxa · "Freio mole não é confiável." (app)
4. **Difícil:** O guidão treme quando você freia. Causa mais comum? · A) Pneu careca · B) **Disco empenado** · C) Óleo velho · "Ou rolamento com folga. Leva pra medir." (app)
5. **Muito difícil:** Freio a tambor não tem pastilha. Que peça faz o atrito? · A) Rotor · B) **Sapata** · C) Pinça · "Trabalha por dentro do cubo da roda." (app)

## Ep 9 · Motor sem segredo
**Abertura:** "Quiz do MinhaMoto! Cilindrada, torque, cavalo... bora ver se você manja de motor."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, ainda tá fácil." · 3) "Terceira, essa todo mundo olha e não sabe o nome." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, essa é das antigas."
**Isca do fecho:** "Comenta seu nível e conta quantas cilindradas tem a sua." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** O "cc" da moto quer dizer o quê? · A) **Centímetros cúbicos, o tamanho do motor** · B) Cavalos de corrida · C) Consumo na cidade · "Cilindrada é o volume que o motor respira." (conferir)
2. **Fácil:** O ponteiro que mostra o giro do motor se chama? · A) Velocímetro · B) **Conta-giros** · C) Hodômetro · "RPM é rotação por minuto." (conferir)
3. **Média:** E qual mostra quantos quilômetros a moto já rodou? · A) Conta-giros · B) Velocímetro · C) **Hodômetro** · "É ele que diz a hora da troca de óleo." (conferir)
4. **Difícil:** Potência é medida em cavalos. E a "força de giro", que te arranca no farol? · A) **Torque** · B) Cilindrada · C) Compressão · "Cavalo é velocidade. Torque é tranco." (conferir)
5. **Muito difícil:** Por que moto dois tempos solta fumaça? · A) **Queima óleo misturado com a gasolina** · B) Motor sempre com defeito · C) Gasolina ruim · "O óleo vai junto pra dentro do motor." (conferir)

## Ep 10 · Pneus
**Abertura:** "Quiz do MinhaMoto! Pneu é a única coisa que encosta no chão. E você cuida? Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa muita gente faz errado." · 3) "Terceira, essa dá multa." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem manja muito."
**Isca do fecho:** "Comenta seu nível e marca o amigo que roda de pneu careca." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** De quanto em quanto tempo conferir a calibragem? · A) Uma vez por ano · B) **A cada 7 a 15 dias** · C) Só quando furar · "Pneu murcho é moto pesada e pneu gasto." (app)
2. **Fácil:** Calibrar com o pneu frio ou quente? · A) **Frio** · B) Quente · C) Tanto faz · "Quente, o ar dilata e a leitura engana." (conferir)
3. **Média:** Qual é a profundidade mínima do sulco do pneu, por lei? · A) 0,5 mm · B) **1,6 mm** · C) 5 mm · "Abaixo disso é pneu careca, e dá multa." (conferir: Contran)
4. **Difícil:** Pneu "sem câmara" também é chamado de? · A) Radial · B) **Tubeless** · C) Slick · "Furou, segura o ar por mais tempo." (conferir)
5. **Muito difícil:** Moto vai ficar parada um tempão. E o pneu? · A) Esvaziar um pouco · B) **Calibrar um pouco acima e mudar a moto de lugar às vezes** · C) Nada · "Assim ele não deforma no mesmo ponto." (app)

## Ep 11 · Corrida e pista
**Abertura:** "Quiz do MinhaMoto! Edição corrida. Quem assiste moto na TV vai gabaritar. Será?"
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, ainda tá fácil." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem vive de pista."
**Isca do fecho:** "Comenta seu nível e conta qual piloto você torce." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** Bandeira quadriculada significa? · A) Largada · B) **Fim da corrida** · C) Pista molhada · "Viu ela, acabou." (conferir)
2. **Fácil:** E a bandeira vermelha? · A) **Corrida interrompida** · B) Volta mais rápida · C) Último colocado · "Parou tudo." (conferir)
3. **Média:** Bandeira amarela no trecho. O que o piloto não pode fazer? · A) Frear · B) **Ultrapassar** · C) Trocar de marcha · "Amarela é perigo à frente." (conferir)
4. **Difícil:** A peça no joelho do macacão que raspa no chão na curva se chama? · A) **Slider** · B) Spoiler · C) Patim · "Joelho no chão, e o slider paga a conta." (conferir)
5. **Muito difícil:** O "quick shifter" faz o quê? · A) Liga a moto sem chave · B) **Troca marcha sem usar a embreagem** · C) Desliga o ABS · "Troca de corrida, em milésimos." (conferir)

## Ep 12 · Corrente e manutenção
**Abertura:** "Quiz do MinhaMoto! A corrente da sua moto tá pedindo socorro e você nem sabe. Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa é depois da chuva." · 3) "Terceira, agora começou a apertar." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só quem já trocou kit sabe."
**Isca do fecho:** "Comenta seu nível e marca o amigo da corrente enferrujada." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** O que a corrente faz? · A) Segura o motor · B) **Leva a força do motor pra roda de trás** · C) Liga o freio · "Corrente, coroa e pinhão: a relação." (app)
2. **Fácil:** Choveu muito. O que acontece com a corrente? · A) Fica mais lubrificada · B) Nada · C) **A chuva lava o lubrificante** · "Depois da chuva: limpa e lubrifica." (app)
3. **Média:** De quanto em quanto tempo limpar e lubrificar a corrente? · A) **A cada 500 a 1.000 km** · B) Só na revisão de 10 mil · C) Uma vez por ano · "Com produto próprio, nada de óleo queimado." (app)
4. **Difícil:** Corrente apertada demais. O que pode acontecer? · A) Moto mais rápida · B) **Pode quebrar** · C) Gasta menos pneu · "Apertada quebra, folgada pula. Vale a do manual." (app)
5. **Muito difícil:** Coroa ou pinhão: quem gasta mais rápido? · A) A coroa, é maior · B) Igual · C) **O pinhão, é menor e gira mais** · "Menor, gira mais e gasta antes." (app)

## Ep 13 · Curiosidades da moto
**Abertura:** "Quiz do MinhaMoto! Coisa de moto que nem motoqueiro velho sabe. Cinco perguntas."
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, ainda tá fácil." · 3) "Terceira, essa é de história." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, só pra quem manja muito."
**Isca do fecho:** "Comenta seu nível e conta uma curiosidade de moto que a gente não falou." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** O "mata-cachorro" da moto é o quê? · A) **Protetor do motor e da carenagem** · B) Buzina alta · C) Escapamento esportivo · "Nome feio, função boa: segura o tombo." (conferir)
2. **Fácil:** Pedaleira é? · A) **Onde você apoia o pé** · B) O pedal de freio · C) O descanso lateral · "A garupa também tem a dela." (conferir)
3. **Média:** A primeira moto a gasolina da história surgiu em que século? · A) **Século 19** · B) Século 20 · C) Século 21 · "Foi em 1885. Mais velha que o seu bisavô." (conferir)
4. **Difícil:** Qual tipo de moto mais vende no Brasil há décadas? · A) Esportiva · B) **Street pequena, de 125 a 160** · C) Custom · "A moto do trabalho, do dia a dia." (conferir)
5. **Muito difícil:** Por que algumas motos têm dois discos de freio na frente? · A) Enfeite · B) **Mais área de frenagem pra moto pesada ou rápida** · C) Um é reserva · "Mais disco, mais freio." (conferir)

## Ep 14 · Verdade ou mito
**Abertura:** "Quiz do MinhaMoto! Edição verdade ou mito. Seu tio te falou, mas é verdade?"
**Entradas:** 1) "Primeira, só pra aquecer." · 2) "Segunda, essa todo mundo já ouviu." · 3) "Terceira, essa dá briga." · 4) "Quarta, aqui muita gente cai." · 5) "Quinta, essa derruba até mecânico."
**Isca do fecho:** "Comenta seu nível e conta o mito que seu tio jura que é verdade." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. **Fácil:** "Rodar sempre na reserva não faz mal." · A) Verdade · B) **Mito** · C) Depende · "A sujeira do fundo do tanque circula." (app)
2. **Fácil:** "Moto zero precisa de amaciamento nos primeiros quilômetros." · A) **Verdade** · B) Mito · C) Só moto importada · "O manual manda pegar leve no começo. O motor agradece a vida toda." (conferir: manual do fabricante)
3. **Média:** "Deixar a moto ligada parada muito tempo é o melhor jeito de esquentar." · A) Verdade · B) **Mito** · C) Só no inverno · "Liga e sai rodando leve, sem giro alto." (app: aquecimento)
4. **Difícil:** "Toda moto precisa de água no radiador." · A) Verdade · B) **Mito** · C) Só as importadas · "Radiador é só pra refrigerada a líquido." (app)
5. **Muito difícil:** "Corrente apertada é melhor que folgada." · A) Verdade · B) **Mito: apertada demais quebra** · C) Tanto faz · "Nem uma, nem outra: a do manual." (app)

## Ep 15 · Especial Mestre (só pergunta casca grossa, em ordem de dificuldade)
**Abertura:** "Quiz do MinhaMoto! Edição Mestre. Só pergunta cabulosa. Hoje separa o raiz do curioso."
**Entradas:** 1) "Primeira, e já começa difícil." · 2) "Segunda, piorou." · 3) "Terceira, essa é de oficina." · 4) "Quarta, aqui quase todo mundo cai." · 5) "Quinta, a última. Só pra mestre."
**Isca do fecho:** "Gabaritou? Comenta aqui que a gente quer ver. E marca o amigo que se acha mecânico." + "Segue o MinhaMoto pra não perder o próximo." + CTA das lojas.

1. Disco de freio tem espessura mínima. Onde ela está? · A) Só no manual · B) **Gravada no próprio disco** · C) Não existe · (app)
2. Luz de bateria acesa. O que a oficina vai testar? · A) Pastilhas · B) **Regulador/retificador e alternador** · C) Corrente · (app)
3. Pra que serve a embreagem deslizante? · A) **Evitar que a roda de trás trave ao reduzir marcha forte** · B) Trocar marcha sem pé · C) Economizar gasolina · (conferir)
4. Guidão treme na freada e o disco está bom. Próximo suspeito? · A) **Rolamento de roda ou de direção com folga** · B) Vela · C) Filtro de ar · (app)
5. Luz "N" acesa com a moto engatada. O que está com defeito? · A) **O sensor de ponto morto** · B) A embreagem · C) A bateria · (app)

---

## Para o Léo lapidar
- Na v2 ficaram só 4 episódios de manutenção pura (1, 3, 8, 12). Os outros 11 misturam pilotagem, lei, equipamento, tipos de moto, corrida e curiosidade.
- Nenhuma pergunta cita marca ou modelo.
- As perguntas "conferir" precisam de link de fonte antes de virar vídeo (as de lei, no CTB e nas resoluções do Contran).
