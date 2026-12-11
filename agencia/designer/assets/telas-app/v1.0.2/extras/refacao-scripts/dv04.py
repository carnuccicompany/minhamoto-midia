import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV04', [
 icone('Você usa a moto', 'todos os <m>dias?</m>', 'Conheça o MinhaMoto. Use sua média de rodagem para planejar os próximos cuidados.'),
 capa_e('Informe quanto|você roda', 'por dia, semana ou <m>mês.</m>', 'O MinhaMoto usa essa média para estimar quando os cuidados por quilometragem serão necessários.', 'c:u-media-t'),
 fone_esq('Atualize o|km da moto.', 'Acompanhe|a sua|<m>rodagem.</m>', 'As leituras registradas ajudam você a consultar o uso da moto ao longo do tempo.', 'fa-atualizar-km-a.png'),
 fone_topo('Consulte as médias', 'por dia, semana e <m>mês.</m>', 'Veja quanto a sua moto roda e use essa informação para organizar a manutenção.', '04-uso-km.png'),
 dir_('Veja a previsão', 'dos próximos|<m>cuidados.</m>', 'Consulte as estimativas pela sua média de rodagem e planeje a ida à oficina.', 'bk-marco-36000.png'),
 funcoes('Você também pode registrar os serviços, acompanhar o combustível e guardar documentos.', ['Serviços','Combustível','Documentos'], 'bk-venc-seguro.png'),
 final()])
