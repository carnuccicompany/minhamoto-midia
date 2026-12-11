import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV28', [
 icone("Sua moto roda pouco?", "Confira também os <m>prazos.</m>", "Conheça o MinhaMoto para acompanhar cuidados previstos por km ou por tempo no seu perfil."),
 fone_esq("Mantenha o|km atualizado.", "Consulte os|cuidados da|<m>moto.</m>", "A leitura informada participa do acompanhamento dos itens por quilometragem.", "fa-atualizar-km-b.png", fs=52),
 capa_e("Veja os cuidados", "que têm prazo|por <m>tempo.</m>", "A Manutenção apresenta os itens com referência de data quando esse prazo se aplica.", "c:fl-limpa"),
 fone_topo("Consulte a data", "do serviço <m>realizado.</m>", "A data conhecida ajuda a acompanhar o próximo prazo dos cuidados por tempo.", "bk-x7-hist-top.png"),
 texto_fone_dir("Consulte o|manual", "de cada|<m>cuidado.</m>", "Veja a orientação do fabricante para cada parte da moto.", "rol-11-cuidados-6100.png"),
 centro("Veja o estado atualizado.", "Consulte o <m>motivo indicado.</m>", "O acompanhamento considera os dados conhecidos; informações ausentes ficam a completar.", "x8-sistema-freios.png", fs=60),
 funcoes("Você também consulta o histórico de serviços e a média de rodagem da moto.", ["Histórico","Uso da moto"], "bk-x7-uso-mes-resumo.png"),
 final()])
