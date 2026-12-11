import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
import re
preparar_crops()
gerar('DV05', [
 capa_e('Quanto você gasta', 'com <m>combustível</m>|por mês?', 'Conheça o MinhaMoto. Registre os abastecimentos e acompanhe o consumo da sua moto.', 'c:c-resumo'),
 fone_esq('Anote os litros', 'e o <m>valor pago.</m>', 'Inclua data e quilometragem para acompanhar os gastos e calcular o consumo da sua moto.', 'x9f-abast-26nov.png'),
 fone_topo('Marque os abastecimentos', 'com <m>tanque cheio.</m>', 'O cálculo considera a distância e os litros registrados entre dois tanques completos.', 'c:c-ciclos'),
 dir_('Veja o consumo médio', 'e o custo por|<m>quilômetro.</m>', 'Consulte os resultados calculados a partir dos abastecimentos que você registrou.', 'c:c-media'),
 icone('Informe o posto', 'em cada|<m>abastecimento.</m>', 'O MinhaMoto compara os ciclos válidos da mesma moto e do mesmo combustível.'),
 (lambda r:(r[0], re.sub(r"left:560px;top:\d+px",'left:560px;top:740px',r[1])))(dir_('Consulte os resultados', 'dos postos|que <m>você usa.</m>', 'Veja rendimento, custo e quantos tanques foram medidos em cada posto.', 'bk-comp-alto.png')),
 funcoes('O MinhaMoto também organiza revisões, histórico de serviços e documentos da moto.', ['Revisões','Histórico','Documentos'], 'rol-06-historico-2600.png'),
 final()])
