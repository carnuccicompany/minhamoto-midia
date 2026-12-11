import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV15', [
 icone('Participa de|um motoclube?', 'Acompanhe|a sua <m>moto.</m>', 'Conheça o MinhaMoto, o app para acompanhar o plano de revisão do seu próprio modelo.'),
 fone_esq('As motos|do grupo', 'podem ter|cuidados|<m>diferentes.</m>', 'No MinhaMoto, selecione modelo, versão e ano para consultar o perfil da sua moto.', 'dv-adicionar-moto.png'),
 fone_topo('Confira os intervalos', 'usados para o seu <m>modelo.</m>', 'Consulte o plano e as referências que orientam os cuidados da moto cadastrada.', 'c:l-itens'),
 capa_e('Acompanhe o|combustível', 'dos seus|<m>deslocamentos.</m>', 'Registre os abastecimentos para consultar consumo e valores pagos na sua moto.', 'c:c-resumo'),
 dir_('Tem mais de|uma moto?', 'Consulte cada|uma na <m>Garagem.</m>', 'Abra a moto que vai usar para consultar o plano, o histórico e os documentos dela.', 'x9-garagem2.png'),
 funcoes('Você também consulta as especificações e os cuidados por tempo de cada moto.', ['Especificações','Prazos por tempo'], 'b-bateria-aberta.png'),
 final()])
