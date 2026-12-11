import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV10', [
 icone('Sua moto roda pouco?', 'Acompanhe|os <m>prazos.</m>', 'Conheça o MinhaMoto. Consulte os cuidados por tempo e quilometragem do seu modelo.'),
 fone_esq('Informe a data', 'da última|<m>manutenção.</m>', 'Registre quando o serviço foi feito para acompanhar o próximo prazo do item.', 'fa-jafiz-oleo.png'),
 capa_e('Veja os intervalos', 'por tempo e|<m>quilometragem.</m>', 'Consulte os critérios disponíveis para cada cuidado no perfil da moto cadastrada.', 'bk-x7-manut-topo.png'),
 dir_('Confira a|última realização', 'e a próxima|data <m>prevista.</m>', 'Abra o item para consultar o registro do serviço e a referência de prazo.', 'd1-tempo-bateria.png'),
 dir_('Veja a previsão', 'pelo seu|<m>ritmo.</m>', 'Pela média de uso, o app estima quando cada cuidado por quilometragem se aproxima.', 'c:u-proj'),
 funcoes('O MinhaMoto também reúne combustível, histórico e documentos das suas motos.', ['Combustível','Histórico','Documentos'], 'rol-05-combustivel-2100.png'),
 final()])
