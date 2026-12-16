# -*- coding: utf-8 -*-
"""15 roteiros do quadro do mascote -> ROTEIROS.md, fontes.md e HTML (pra PDF). Uso: python roteiros.py <pasta> <html>"""
import sys, html
POSE = dict(mao="mão estendida (quiz-nome)", caderno="caderno de revisão (quiz-como)", grana="cartão e dinheiro (quiz-gasto)",
  duvida="dúvida, “?” (quiz-motivos)", moto="pilotando (quiz-uso)", cel="mostrando o celular (quiz-virada)",
  oculos="óculos e dedo pra cima (quiz-resumo)", fumaca="agachado na moto fumaçando (quiz-situacoes)",
  sentado="sentado, apontando (paywall-mascote)", festa="comemorando (mascote-festa)")
BORDAO = "Quem cuida, roda. Quem enrola, empurra."
CTA = "E baixa agora o MinhaMoto, na App Store ou na Play Store!"
T = ["Problema e solução", "Curiosidade do app", "Lenda da oficina"]
AP = "tela do app v1.0.2 · "
E = [
(0,"Trocou quando?","31-sistema-motor (óleo: 3.300 km pro próximo)",[
 ("mao","Você trocou o óleo da sua moto quando? Mentira, né."),
 ("fumaca","O motor já tá até cantando diferente, e você fingindo que não ouviu."),
 ("oculos","Anota a letra: óleo não vence só por quilômetro. Vence por tempo também. Vale o que chegar primeiro, e o prazo certo tá no manual da sua moto."),
 ("cel","Aqui no MinhaMoto eu vejo quanto falta pra próxima troca. Sem chutar, sem adesivo apagado.")],
 ["app08","vrum"]),
(0,"Corrente chorando","28-item-proximo (lubrificar e ajustar a corrente)",[
 ("duvida","Tá ouvindo um grilo na sua moto? Não é grilo, não. É a corrente pedindo socorro."),
 ("fumaca","Você pegou chuva a semana inteira, guardou a moto molhada e achou que ela ia se resolver sozinha."),
 ("oculos","A letra é essa: choveu, limpa, seca e lubrifica a corrente antes de rodar de novo. A água leva o lubrificante embora."),
 ("cel","No MinhaMoto a corrente tem o próprio prazo. Passou o lubrificante, toca em “Lubrifiquei agora” e pronto.")],
 ["corrente","app11"]),
(0,"O freio também vence","10-lista-revisao (rolagem: fluido de freio, DOT 4, trocar a cada 24 meses)",[
 ("sentado","Pastilha você até lembra. Agora me fala: quando foi que você trocou o fluido de freio?"),
 ("duvida","Esse silêncio aí já me respondeu."),
 ("oculos","Presta atenção: o fluido puxa umidade com o tempo, mesmo com a moto parada. Aí o freio pode perder eficiência. Muita moto pede troca a cada dois anos. Confere no manual da sua."),
 ("cel","E o MinhaMoto mostra qual fluido a moto usa e de quanto em quanto tempo troca.")],
 ["fluido","app10"]),
(0,"A luz que você ignora","12-sinais-problema (rolagem: luz de pressão do óleo, “Pare agora”)",[
 ("duvida","Acendeu a luz do óleo no painel, e você fez o quê? Continuou andando. Parabéns, campeão."),
 ("fumaca","Aquilo ali não é enfeite de Natal, não. É a moto gritando com você."),
 ("oculos","Acendeu andando? Para num lugar seguro, desliga o motor, espera uns minutos e confere o nível. Nível normal e a luz continua? Não roda. Chama a oficina."),
 ("cel","No MinhaMoto tem isso explicado, luz por luz: o que significa e o que fazer.")],
 ["app12"]),
(0,"Não pega de manhã","21-item-atrasado (vela: era pra trocar aos 29.500 km)",[
 ("sentado","Todo dia de manhã a mesma novela: você, a moto e quinze tentativas de ligar."),
 ("fumaca","E a culpa é do frio, né? Coitado do frio."),
 ("oculos","A letra: partida difícil, engasgo na acelerada e marcha lenta instável podem ser vela gasta. Pode ser bateria também. Manda olhar antes de sair trocando peça."),
 ("cel","O MinhaMoto me mostra quando a vela passou do prazo. Olha aqui: era pra ter trocado aos vinte e nove mil e quinhentos.")],
 ["vela","app12"]),
(1,"Ele avisa antes","15-notificacoes (“Um cuidado está chegando”)",[
 ("mao","Sabia que dá pra sua moto te dar um toque antes da revisão vencer?"),
 ("duvida","Porque na sua cabeça eu não confio. Você esquece até onde largou o capacete."),
 ("oculos","E a letra é simples: manutenção em dia é escolher quando parar. Atrasada, quem escolhe é a moto. E ela escolhe na chuva."),
 ("cel","Você liga o aviso no MinhaMoto, atualiza o quilômetro, e ele te chama quando o prazo tá chegando.")],
 ["cod_aviso"]),
(1,"Qual posto rende mais?","24-comparacao-postos (custo por km de cada posto)",[
 ("grana","Você atravessa a cidade pra economizar cinco centavos na gasolina. E chega lá gastando mais."),
 ("duvida","Aí eu te pergunto: será que o posto barato é barato mesmo?"),
 ("oculos","A conta certa é por quilômetro rodado. Enche o tanque, roda, enche de novo e divide os quilômetros pelos litros."),
 ("cel","Ou deixa o MinhaMoto fazer a conta. Você registra os abastecimentos, e ele compara os postos por quilômetro.")],
 ["cod_posto"]),
(1,"Eu adivinho a data","04-uso-km (projeção pelo seu ritmo)",[
 ("sentado","Eu vou adivinhar o dia em que a sua corrente vai pedir lubrificação. Duvida?"),
 ("duvida","Não é bola de cristal, não. É matemática."),
 ("oculos","Se você sabe quanto roda por dia e quanto falta pro serviço, você sabe a data. Quem roda trinta por dia faz uns novecentos por mês."),
 ("cel","O MinhaMoto faz essa conta com o seu ritmo e já mostra daqui a quantos dias vence cada coisa. É previsão, mas ajuda demais.")],
 ["app04"]),
(1,"Documento na mão","07-documentos (CRLV, CNH, licenciamento, seguro)",[
 ("mao","Parou na blitz. Agora começa o espetáculo: carteira, bolso, baú, mochila…"),
 ("duvida","Cadê o documento, meu querido?"),
 ("oculos","A letra: o licenciamento só é dispensado se o agente conseguir consultar no sistema. O sistema caiu? Você vai querer o documento no celular. O oficial tá na Carteira Digital de Trânsito."),
 ("cel","E no MinhaMoto você guarda a cópia de tudo num lugar só: CRLV, CNH, seguro e nota fiscal.")],
 ["ctb","cod_docs"]),
(1,"Moto com currículo","06-historico (registros e “Exportar histórico”, PDF)",[
 ("grana","Vai vender a moto e fala assim: “tá toda revisadinha”. E a prova? Cadê?"),
 ("duvida","Todo mundo fala isso. Até aquela que chegou no guincho."),
 ("oculos","A letra: guarda nota e anota data, quilômetro e serviço. Quem compra confia mais no que vê do que no que você jura."),
 ("cel","No MinhaMoto fica tudo no histórico. Na hora da venda, você exporta em PDF e mostra pro comprador.")],
 ["cod_pdf"]),
(2,"Óleo a cada mil?","31-sistema-motor (óleo: 3.300 km pro próximo)",[
 ("duvida","“Troca o óleo a cada mil quilômetros, senão funde.” Quem te falou isso? O cara que vende óleo?"),
 ("grana","Tem gente jogando óleo bom fora e achando que tá cuidando."),
 ("oculos","Fora a primeira troca, que costuma vir cedo, quem manda é o prazo do manual. Só encurta em uso severo, tipo rodar o dia inteiro em entrega. Aí fala com o seu mecânico."),
 ("cel","No MinhaMoto você acompanha quanto falta de verdade. Nem antes, nem depois.")],
 ["oleo1000"]),
(2,"Óleo de carro serve?","10-lista-revisao (óleo: SAE 10W-30 API SL+ JASO MA)",[
 ("sentado","“Sobrou óleo do carro, joga na moto, é tudo igual.” Igual é a minha paciência: acabou."),
 ("fumaca","Na maioria das motos, o mesmo óleo do motor banha a embreagem."),
 ("oculos","E óleo de carro tem redutor de atrito. A embreagem precisa de atrito. Resultado: pode patinar. Procura o óleo que o manual pede. Em moto de embreagem banhada, é comum aparecer JASO MA."),
 ("cel","No MinhaMoto, a especificação do óleo tá aqui. Mostra essa tela no balcão.")],
 ["oleocarro","app10"]),
(2,"Esquentar dez minutos","11-cuidados (rolagem: “Aquecimento: rode os primeiros minutos sem exigir giro alto”)",[
 ("sentado","Seis da manhã, e tá lá o vizinho: dez minutos acelerando a moto parada. Acordou a rua inteira."),
 ("fumaca","Ele jura que tá cuidando do motor."),
 ("oculos","Alguns segundos já bastam. Moto refrigerada a ar precisa de vento. Parada muito tempo, ela esquenta demais. Liga, espera um pouquinho e sai de boa, sem esgoelar."),
 ("cel","Tá aqui no MinhaMoto, em Cuidados: roda os primeiros minutos sem giro alto. E o vizinho dorme.")],
 ["esquentar","app11"]),
(2,"Corrente esticadinha","10-lista-revisao (rolagem: corrente, folga 15–25 mm)",[
 ("duvida","“Estica bem essa corrente, que aí não faz barulho.” Meu amigo, é corrente, não é corda de violão."),
 ("fumaca","Esticada demais, ela força rolamento e gasta tudo mais rápido."),
 ("oculos","Corrente tem que ter folga. Nem frouxa, nem dura. E a medida muda de moto pra moto, então não copia a do seu primo."),
 ("cel","No MinhaMoto eu vejo a folga do modelo. Nessa aqui, de quinze a vinte e cinco milímetros.")],
 ["folga","cg"]),
(2,"Gasolina que dá potência","05-combustivel (média de 37,4 km/L)",[
 ("grana","Botou gasolina premium na cento e sessenta e já tá se achando piloto. Calma, campeão."),
 ("moto","O vento na cara é o mesmo. O que mudou foi o preço."),
 ("oculos","Octanagem alta é pra motor que pede isso no manual. Em motor comum, não espera milagre. Abastece num posto de confiança e usa o que o manual manda."),
 ("cel","Quer saber se mudou alguma coisa? Anota no MinhaMoto e olha a média. Número não tem ego.")],
 ["premium","cod_posto"]),
]
F = {
"app08":("App: ficha da CG 160 Titan 2022, do manual: “Revisões a cada 6.000 km ou 6 meses, o que ocorrer primeiro”","telas-app/v1.0.2/08-moto-especificacoes.png","lida"),
"vrum":("Óleo de moto: prazo por km e também por tempo","https://www.vrum.com.br/aceleradas/2024/11/6980214-troca-de-oleo-em-motos-com-quanto-tempo-ou-km-rodados-deve-ser-feita.html","só o trecho da busca; apoio"),
"corrente":("AutoPapo com especialista da Motul: depois da chuva, lubrificar antes da próxima saída","https://autopapo.com.br/motos/lubrificacao-corrente-da-moto-quando-fazer/","lida"),
"app11":("App, Cuidados com a moto: “Chuva remove o lubrificante: limpe e relubrifique” e “Rode os primeiros minutos sem exigir giro alto”","telas-app/v1.0.2/rolagem/11-cuidados.png","lida"),
"fluido":("O Mecânico com a Harley-Davidson: o fluido absorve água, se deteriora com o tempo, troca a cada dois anos","https://omecanico.com.br/harley-davidson-destaca-importancia-da-troca-do-fluido-de-freio-em-motos/","lida"),
"app10":("App, Lista para revisão: fluido DOT 4 a cada 24 meses; óleo SAE 10W-30 API SL+ JASO MA","telas-app/v1.0.2/rolagem/10-lista-revisao.png","lida"),
"app12":("App, Sinais de problema: luz de pressão do óleo (“Pare agora”) e partida difícil pela manhã (bateria, vela ou combustível)","telas-app/v1.0.2/rolagem/12-sinais-problema.png","lida"),
"vela":("Mecânica Online com a NGK: partida difícil, engasgo e marcha lenta instável podem ser vela gasta","https://mecanicaonline.com.br/2026/11/cinco-sinais-de-desgaste-das-velas-de-ignicao-da-moto/","lida"),
"cod_aviso":("Código do app (main): avisos de prazo chegando e de prazo vencido; só com o aviso ligado no aparelho","src/lib/notificacoes/planejador.ts e textos.ts","lida"),
"cod_posto":("Código do app (main): comparação entre postos por tanque cheio; média de consumo","src/lib/comparacao-postos.ts e combustivel.ts","lida"),
"app04":("App, Uso da moto: 30 km por dia, 913 por mês, projeção em dias por item","telas-app/v1.0.2/04-uso-km.png","lida"),
"ctb":("Código de Trânsito, art. 133, parágrafo único: porte dispensado se for possível consultar o sistema","https://www.planalto.gov.br/ccivil_03/leis/l9503compilado.htm","lida"),
"cod_docs":("App, Documentos da moto: “cópias dos documentos para consulta rápida”","src/lib/dicas-moto.ts","lida"),
"cod_pdf":("Código do app (main): “Exportar histórico · PDF para guardar ou mostrar na venda”","src/components/historico-previa.tsx","lida"),
"oleo1000":("AutoPapo: trocar a cada 1.000 km é medida extrema; vale o manual; uso severo encurta","https://autopapo.com.br/motos/trocar-oleo-moto-jogar-dinheiro-fora/","lida"),
"oleocarro":("Motonline: a embreagem úmida pede óleo sem os redutores de atrito dos lubrificantes de carro; senão patina","https://motonline.com.br/noticia/engrenagens-lubrificadas/","lida"),
"esquentar":("AutoPapo com Bismark do Vale (Honda): alguns segundos, menos de um minuto; parada por vários minutos pode esquentar demais","https://autopapo.com.br/motos/o-que-mais-destroi-motor-de-moto/","lida"),
"folga":("Portal do Trânsito e Correio Braziliense: corrente muito tensionada sobrecarrega e acelera desgaste, inclusive de rolamentos; não há medida genérica","https://www.portaldotransito.com.br/noticias/mobilidade-e-tecnologia/veiculos/veja-os-sinais-de-que-a-corrente-da-moto-precisa-de-manutencao/ · https://www.correiobraziliense.com.br/cbradar/corrente-moto-barulho-tensao-alinhamento-lubrificacao/","lidas"),
"cg":("Manual Honda CG 160 Titan S: folga de 15 a 25 mm (checado no CM06 em 24/11)","https://www.honda.com.br/pos-venda/motos/sites/customer_service_motos/files/manuais/MP%20CG%20160%20TITAN%20S%20%282021%29%20D2203-MAN-1256_WEB.pdf","lida em 24/11"),
"premium":("CNN Brasil com Boris Feldman: a premium rende em motor que pede; em veículos comuns, sem perda significativa usando a comum","https://www.cnnbrasil.com.br/auto/gasolina-comum-aditivada-ou-premium-saiba-qual-a-opcao-correta/","lida"),
}
def seg(ls):
    n=sum(len(x.split()) for _,x in ls)+len(BORDAO.split())+len(CTA.split()); return n, n/2.9
if __name__=="__main__":
    d,h=sys.argv[1:3]
    m=["# Roteiros do quadro do mascote · 15 episódios (16/12/2026)","","Status: **aguardando o Léo aprovar a lista.** Nada gravado. Gerado por `motores/mascote/roteiros.py` (mude lá).","",f"Todo episódio fecha com o bordão (provisório) **“{BORDAO}”** e a fala **“{CTA}”**, com os selos na tela.",""]
    f=["# Fontes dos 15 roteiros (checadas em 16/12/2026)","","Telas: `agencia/designer/assets/telas-app/v1.0.2/`. Código: repo do app, branch main (04/12).",""]
    H=[]; last=-1
    for i,(t,nome,tela,ls,fs) in enumerate(E,1):
        if t!=last:
            m+=[f"## {T[t]}",""]; H.append(f"<h2>{T[t]}</h2>"); last=t
        n,s=seg(ls); print(i,nome,n,"palavras",round(s),"s")
        m+=[f"### {i}. {nome} (~{s:.0f} s)",""]+[f"- **[{POSE[p]}]** {x}" for p,x in ls]+[f"- **Tela do app:** {tela}","- **Fonte:** "+"; ".join(F[k][0] for k in fs),""]
        H.append(f"<section><h3><b>{i}</b> {nome} <i>~{s:.0f} s</i></h3>"+"".join(f"<p><small>{html.escape(POSE[p].split(' (')[0])}</small>{html.escape(x)}</p>" for p,x in ls)+f"<footer>Tela: {html.escape(tela.split('-',1)[1])}<br>Fonte: {html.escape('; '.join(F[k][0].split(':')[0] for k in fs))}</footer></section>")
        f+=[f"## {i}. {nome}"]+[f"- {F[k][0]} · {F[k][1]} ({F[k][2]})" for k in fs]+[""]
    open(d+"/ROTEIROS.md","w",encoding="utf-8",newline="\n").write("\n".join(m)); open(d+"/fontes.md","w",encoding="utf-8",newline="\n").write("\n".join(f))
    css="@page{size:108mm 192mm;margin:9mm 8mm}body{font:11.5pt/1.42 Poppins,Arial;color:#10131a;margin:0}h1{font-size:21pt;line-height:1.12;margin:0 0 8px;color:#0b3fd6}h2{font-size:17pt;color:#0b3fd6;margin:0 0 10px;break-before:page;break-after:avoid}section{break-inside:avoid}section+section{break-before:page}h3{font-size:14pt;margin:0 0 6px;break-after:avoid}h3 b{background:#b9f000;border-radius:6px;padding:0 7px}h3 i{font:9.5pt Arial;color:#667}p{margin:0 0 8px}small{display:block;font-size:8.5pt;color:#0b3fd6}footer{font-size:8.5pt;color:#556;border-top:1px solid #ccd;padding-top:5px}"
    intro=f"<h1>15 roteiros do mascote</h1><p>Cinco de cada tipo. Em azul, a pose dele em cada fala.</p><p>Todo episódio termina assim:</p><p><b>“{BORDAO}”</b><br>(bordão, opção 1)</p><p><b>“{CTA}”</b></p><p>Outras opções de bordão:</p><p>2. “Tá dada a letra. Agora acelera.”<br>3. “Cuida dela, que ela te leva e te traz.”</p>"
    open(h,"w",encoding="utf-8").write(f"<!doctype html><meta charset=utf-8><style>{css}</style>{intro}"+"".join(H))
