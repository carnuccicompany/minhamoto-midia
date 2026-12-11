import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV22', [
 capa_c("Qual é a próxima|revisão?", "Consulte no|<m>MinhaMoto.</m>", "O app mostra o plano do perfil da sua moto e os cuidados previstos por quilometragem.", "bk-x7-chegando.png"),
 fone_esq("Veja o|próximo|marco.", "Saiba|quanto falta|<m>em km.</m>", "Consulte a próxima faixa de revisão do modelo e ano que você cadastrou.", "c:saude-marco"),
 dir_("Atualize a|quilometragem.", "Toque em <m>Atualizar.</m>", "Informe a leitura do hodômetro para acompanhar sua posição no plano de revisão.", "fa-atualizar-km-a.png"),
 fone_topo("Abra o marco da revisão.", "Consulte os <m>itens previstos.</m>", "Veja as trocas e inspeções disponíveis para aquela faixa de quilometragem.", "j-lista-motor.png"),
 dir_("Veja a projeção|pelo ritmo.", "Saiba o que|vem <m>depois.</m>", "Consulte os próximos cuidados do plano antes de a moto chegar àquela quilometragem.", "bk-x7-uso-proj.png"),
 texto_fone_dir("Veja quanto|falta em km.", "Registre os|serviços <m>feitos.</m>", "O app mostra a distância ao próximo marco e guarda as confirmações dos cuidados.", "bk-item-sistema-de-freio.png"),
 funcoes("Você também acompanha os estados dos cuidados e consulta projeções pelo seu uso.", ["Saúde","Uso da moto"], "x8-sistema-freios.png"),
 final()])
