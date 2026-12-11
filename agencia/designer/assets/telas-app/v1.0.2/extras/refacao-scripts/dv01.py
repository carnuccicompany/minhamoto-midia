import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV01', [
 capa_c('O plano de revisão', 'do seu modelo|de <m>moto.</m>', 'Conheça o MinhaMoto. Cadastre sua moto e acompanhe os cuidados por km e tempo.', 'c:l-itens'),
 capa_e('Selecione|sua moto', 'por modelo,|versão e <m>ano.</m>', 'O MinhaMoto usa o perfil cadastrado para organizar os cuidados e as informações da sua moto.', 'bk-x7-ano-km.png'),
 dir_('Confira a quilometragem.', 'Consulte as|<m>revisões.</m>', 'Veja quanto falta para o próximo marco e os cuidados previstos no plano do seu modelo.', 'f6-saude-odo.png'),
 fone_topo('Abra cada revisão.', 'Veja trocas e <m>inspeções.</m>', 'Consulte os serviços previstos para a quilometragem acompanhada.', 'c:m-km'),
 texto_fone_dir('Consulte a|referência', 'do plano de|<m>manutenção.</m>', 'Veja as fontes e os intervalos usados no acompanhamento do seu modelo.', '25-fontes.png'),
 dir_('Registre os serviços.', 'Acompanhe|o que <m>falta.</m>', 'Os cuidados realizados e os itens pendentes ficam organizados na manutenção da moto.', 'rol-02-saude-3100.png'),
 funcoes('O MinhaMoto também explica sinais de problema, especificações e cuidados da sua moto.', ['Sinais','Especificações','Cuidados'], 'c:x-3'),
 final()])
