import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV09', [
 dir_('Qual óleo e|quais pneus', 'o seu modelo <m>utiliza?</m>', 'Conheça o MinhaMoto. Consulte informações específicas do modelo e ano da sua moto.', 'c:k-1'),
 capa_c('Selecione sua moto.', 'Consulte as|<m>especificações.</m>', 'O perfil reúne os dados disponíveis para o modelo, a versão e o ano cadastrados.', 'bk-x7-ano-km.png'),
 capa_e('Consulte o|óleo do motor', 'e os fluidos|da sua <m>moto.</m>', 'Confira as informações de óleo, volume na troca e fluido de freio disponíveis no perfil.', 'bk-x7-conheca-oleo.png'),
 fone_topo('Confira as medidas', 'dos pneus do seu <m>modelo.</m>', 'Veja os dados de pneu dianteiro e traseiro indicados para a moto cadastrada.', 'dv-conheca-pneus.png'),
 dir_('Veja também os dados', 'de motor e|<m>transmissão.</m>', 'Abra as categorias para consultar<br>as especificações reunidas<br>no perfil da sua moto.', 'bk-x7-espec-card.png'),
 funcoes('Você também acompanha revisões por km e tempo, registra serviços e guarda documentos.', ['Revisões','Serviços','Documentos'], 'bk-item-sistema-de-freio.png'),
 final()])
