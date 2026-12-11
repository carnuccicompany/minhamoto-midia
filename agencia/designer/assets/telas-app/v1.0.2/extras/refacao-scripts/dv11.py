import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV11', [
 capa_c('Comprou a|primeira moto?', 'Conheça os|cuidados <m>dela.</m>', 'Conheça o MinhaMoto, o app para acompanhar o plano e os registros da sua moto.', 'c:k-4'),
 capa_e('Cadastre a|sua moto', 'com modelo,|versão e <m>ano.</m>', 'Escolha o perfil correspondente para consultar os cuidados e os dados disponíveis.', 'bk-x7-versao-titan.png'),
 capa_e('Veja o plano|de revisão', 'por <m>sistema.</m>', 'Consulte os itens acompanhados e os intervalos previstos para a moto cadastrada.', 'c:l-grupos'),
 fone_topo('Confira as medidas', 'e a calibragem dos <m>pneus.</m>', 'Abra as especificações do seu modelo e consulte os pneus indicados para a moto.', 'bk-x7-conheca-pneus.png'),
 texto_fone_dir('Fez a primeira|manutenção?', 'Registre data e|<m>quilometragem.</m>', 'Guarde o serviço realizado para consultar depois o que já foi feito na moto.', 'x9f-reg-pastilhas.png', fs=46),
 funcoes('Você também registra abastecimentos e guarda cópias dos documentos da sua moto.', ['Combustível','Documentos'], 'rol-05-combustivel-5100.png'),
 final()])
