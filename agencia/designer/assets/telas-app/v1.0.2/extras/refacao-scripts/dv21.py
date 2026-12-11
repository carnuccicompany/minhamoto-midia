import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV21', [
 capa_c("Quais cuidados|da sua moto", "precisam de <m>atenção?</m>", "Conheça o MinhaMoto. O app organiza os cuidados pelos registros e prazos da sua moto.", "bk-x7-saude-topo.png"),
 fone_esq("Verde:|em dia.", "Veja os|registros|do <m>item.</m>", "Nos itens em dia, consulte os cuidados segundo os dados informados.", "bk-x7-fluido.png"),
 capa_e("Amarelo: atenção.", "Leia o motivo|de cada <m>item.</m>", "Veja cuidados próximos, verificações recomendadas ou informações a confirmar.", "d1-sistema-transmissao.png"),
 fone_topo("Vermelho: ação necessária.", "Abra o <m>cuidado indicado.</m>", "Consulte o item que atingiu o prazo ou precisa de ação segundo os registros.", "x7e-sistema-motor.png", fs=58),
 dir_("Veja por sistema.", "Consulte a|condição de|cada <m>parte.</m>", "Motor, freios e pneus, transmissão e elétrica aparecem com a sua porcentagem na Saúde.", "f6-saude-sist.png"),
 centro("Faltou uma informação?", "Veja o que falta <m>completar.</m>", "A Saúde mostra quantos dados da moto já foram informados e o que ainda falta completar.", "fa-completar-extras.png", fs=62),
 funcoes("Além da Saúde, você consulta os sinais de problema e o que fazer em cada caso.", ["Sinais de problema","O que fazer"], "rol-12-sinais-problema-9100.png"),
 final()])
