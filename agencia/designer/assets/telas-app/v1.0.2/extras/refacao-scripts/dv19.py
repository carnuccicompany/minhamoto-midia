import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
import re
preparar_crops()
gerar('DV19', [
 icone("Você sabe|quanto gastou", "com a sua moto|neste <m>mês?</m>", "Conheça o MinhaMoto, o app para registrar gastos com manutenção e combustível."),
 capa_e("Anote o valor pago", "em cada|<m>manutenção.</m>", "Registre os serviços e consulte a soma dos valores que você informou no histórico.", "r5-hist-ed-ago.png"),
 fone_esq("Confira|quando foi|feito", "e quanto|você <m>pagou.</m>", "No histórico, consulte a data e o valor pago em cada manutenção registrada.", "bk-x7-hist-w1.png"),
 fone_topo("Registre os valores", "de cada <m>abastecimento.</m>", "Acompanhe os valores pagos, os litros e a quilometragem nos registros de combustível.", "x9f-abast-26nov.png"),
 dir_("Veja o consumo", "e o custo por|<m>quilômetro.</m>", "Consulte os resultados calculados a partir dos abastecimentos que você registrou.", "05-combustivel.png"),
 (lambda r:(r[0], re.sub(r"<div class='fone' style='left:580px;top:330px;width:396px;height:\d+px'>","<div class='fone' style='left:580px;top:767px;width:446px;height:926px'>",r[1])))(texto_fone_dir("Compare os|resultados", "dos postos|que você|<m>usa.</m>", "Veja consumo, custo e ciclos válidos por posto nos abastecimentos registrados.", "bk-comp-alto.png")),
 funcoes("Você também consulta o plano de revisão e guarda os documentos da sua moto.", ["Revisões","Documentos"], "j-lista-motor.png"),
 final()])
