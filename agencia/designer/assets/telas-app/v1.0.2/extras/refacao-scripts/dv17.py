import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV17', [
 icone("Sua moto|fica parada", "durante a <m>semana?</m>", "Conheça o MinhaMoto. Consulte as datas e os intervalos por tempo previstos para a sua moto."),
 capa_e("Informe a data", "da última|<m>manutenção.</m>", "Registre quando o serviço foi feito para acompanhar os prazos do item.", "x7b-jafiz-vela.png"),
 fone_esq("Ative os|avisos", "dos|<m>prazos.</m>", "Ligue os avisos de manutenção para saber quando um cuidado por tempo se aproxima.", "k-perfil-notif.png"),
 dir_("Consulte o|critério por km", "e o critério <m>por tempo.</m>", "Nos itens com os dois limites, acompanhe o que for atingido primeiro.", "dv-tempo-oleo.png"),
 fone_topo("Realizou um cuidado?", "Atualize o <m>registro da moto.</m>", "Guarde data e quilometragem para consultar a manutenção feita entre os períodos de uso.", "bk-x7-hist-w3.png"),
 funcoes("Você também consulta os sinais de problema e o que cada luz do painel indica.", ["Sinais de problema","Painel"], "12-sinais-problema.png"),
 final()])
