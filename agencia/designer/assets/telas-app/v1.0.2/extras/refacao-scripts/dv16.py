import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV16', [
 capa_e("Trabalha com a moto?", "Acompanhe|uso e <m>cuidados.</m>", "Conheça o MinhaMoto, o app para registrar uso, abastecimentos e serviços da sua moto.", "rol-03-manutencao-2100.png"),
 dir_("Informe|quanto você|roda", "por dia,|semana ou|<m>mês.</m>", "Use a média de rodagem e mantenha o km da moto atualizado.", "bk-x7-uso-media.png"),
 fone_esq("Consulte as|estimativas", "dos próximos|<m>cuidados.</m>", "Veja a projeção pela média de uso para organizar as próximas manutenções.", "bk-x7-uso-ritmo-proj.png"),
 fone_topo("Registre litros, valores", "e km ao <m>abastecer.</m>", "Consulte o consumo e os valores registrados nos abastecimentos da sua moto.", "rol-05-combustivel-5100.png"),
 texto_fone_dir("Acompanhe|os serviços", "e os valores|<m>informados.</m>", "No histórico, confira as datas e os valores que você registrou em cada manutenção.", "x8-hist-nov.png"),
 funcoes("Você também guarda documentos e consulta as especificações do seu modelo.", ["Documentos","Especificações"], "c:su-limpa"),
 final()])
