# Fontes dos 15 roteiros (checadas em 16/12/2026)

Telas: `agencia/designer/assets/telas-app/v1.0.2/`. Código: repo do app, branch main (04/12).

## 1. Trocou quando?
- App: ficha da CG 160 Titan 2022, do manual: “Revisões a cada 6.000 km ou 6 meses, o que ocorrer primeiro” · telas-app/v1.0.2/08-moto-especificacoes.png (lida)
- Óleo de moto: prazo por km e também por tempo · https://www.vrum.com.br/aceleradas/2024/11/6980214-troca-de-oleo-em-motos-com-quanto-tempo-ou-km-rodados-deve-ser-feita.html (só o trecho da busca; apoio)

## 2. Corrente chorando
- AutoPapo com especialista da Motul: depois da chuva, lubrificar antes da próxima saída · https://autopapo.com.br/motos/lubrificacao-corrente-da-moto-quando-fazer/ (lida)
- App, Cuidados com a moto: “Chuva remove o lubrificante: limpe e relubrifique” e “Rode os primeiros minutos sem exigir giro alto” · telas-app/v1.0.2/rolagem/11-cuidados.png (lida)

## 3. O freio também vence
- O Mecânico com a Harley-Davidson: o fluido absorve água, se deteriora com o tempo, troca a cada dois anos · https://omecanico.com.br/harley-davidson-destaca-importancia-da-troca-do-fluido-de-freio-em-motos/ (lida)
- App, Lista para revisão: fluido DOT 4 a cada 24 meses; óleo SAE 10W-30 API SL+ JASO MA · telas-app/v1.0.2/rolagem/10-lista-revisao.png (lida)

## 4. A luz que você ignora
- App, Sinais de problema: luz de pressão do óleo (“Pare agora”) e partida difícil pela manhã (bateria, vela ou combustível) · telas-app/v1.0.2/rolagem/12-sinais-problema.png (lida)

## 5. Não pega de manhã
- Mecânica Online com a NGK: partida difícil, engasgo e marcha lenta instável podem ser vela gasta · https://mecanicaonline.com.br/2026/11/cinco-sinais-de-desgaste-das-velas-de-ignicao-da-moto/ (lida)
- App, Sinais de problema: luz de pressão do óleo (“Pare agora”) e partida difícil pela manhã (bateria, vela ou combustível) · telas-app/v1.0.2/rolagem/12-sinais-problema.png (lida)

## 6. Ele avisa antes
- Código do app (main): avisos de prazo chegando e de prazo vencido; só com o aviso ligado no aparelho · src/lib/notificacoes/planejador.ts e textos.ts (lida)

## 7. Qual posto rende mais?
- Código do app (main): comparação entre postos por tanque cheio; média de consumo · src/lib/comparacao-postos.ts e combustivel.ts (lida)

## 8. Eu adivinho a data
- App, Uso da moto: 30 km por dia, 913 por mês, projeção em dias por item · telas-app/v1.0.2/04-uso-km.png (lida)

## 9. Documento na mão
- Código de Trânsito, art. 133, parágrafo único: porte dispensado se for possível consultar o sistema · https://www.planalto.gov.br/ccivil_03/leis/l9503compilado.htm (lida)
- App, Documentos da moto: “cópias dos documentos para consulta rápida” · src/lib/dicas-moto.ts (lida)

## 10. Moto com currículo
- Código do app (main): “Exportar histórico · PDF para guardar ou mostrar na venda” · src/components/historico-previa.tsx (lida)

## 11. Óleo a cada mil?
- AutoPapo: trocar a cada 1.000 km é medida extrema; vale o manual; uso severo encurta · https://autopapo.com.br/motos/trocar-oleo-moto-jogar-dinheiro-fora/ (lida)

## 12. Óleo de carro serve?
- Motonline: a embreagem úmida pede óleo sem os redutores de atrito dos lubrificantes de carro; senão patina · https://motonline.com.br/noticia/engrenagens-lubrificadas/ (lida)
- App, Lista para revisão: fluido DOT 4 a cada 24 meses; óleo SAE 10W-30 API SL+ JASO MA · telas-app/v1.0.2/rolagem/10-lista-revisao.png (lida)

## 13. Esquentar dez minutos
- AutoPapo com Bismark do Vale (Honda): alguns segundos, menos de um minuto; parada por vários minutos pode esquentar demais · https://autopapo.com.br/motos/o-que-mais-destroi-motor-de-moto/ (lida)
- App, Cuidados com a moto: “Chuva remove o lubrificante: limpe e relubrifique” e “Rode os primeiros minutos sem exigir giro alto” · telas-app/v1.0.2/rolagem/11-cuidados.png (lida)

## 14. Corrente esticadinha
- Portal do Trânsito e Correio Braziliense: corrente muito tensionada sobrecarrega e acelera desgaste, inclusive de rolamentos; não há medida genérica · https://www.portaldotransito.com.br/noticias/mobilidade-e-tecnologia/veiculos/veja-os-sinais-de-que-a-corrente-da-moto-precisa-de-manutencao/ · https://www.correiobraziliense.com.br/cbradar/corrente-moto-barulho-tensao-alinhamento-lubrificacao/ (lidas)
- Manual Honda CG 160 Titan S: folga de 15 a 25 mm (checado no CM06 em 24/11) · https://www.honda.com.br/pos-venda/motos/sites/customer_service_motos/files/manuais/MP%20CG%20160%20TITAN%20S%20%282021%29%20D2203-MAN-1256_WEB.pdf (lida em 24/11)

## 15. Gasolina que dá potência
- CNN Brasil com Boris Feldman: a premium rende em motor que pede; em veículos comuns, sem perda significativa usando a comum · https://www.cnnbrasil.com.br/auto/gasolina-comum-aditivada-ou-premium-saiba-qual-a-opcao-correta/ (lida)
- Código do app (main): comparação entre postos por tanque cheio; média de consumo · src/lib/comparacao-postos.ts e combustivel.ts (lida)
