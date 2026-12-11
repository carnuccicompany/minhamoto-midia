import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV14', [
 capa_c('Vai fazer uma|viagem longa?', 'Consulte os|cuidados da <m>moto.</m>', 'Conheça o MinhaMoto, o app para consultar cuidados e registros da moto antes de viajar.', 'c:x-1'),
 fone_esq('Antes de|sair,', 'confira os|<m>cuidados.</m>', 'Veja as recomendações do manual para conferir pneus e freios antes de rodar.', 'rol-11-cuidados-3100.png'),
 capa_e('Confira as', 'manutenções|<m>registradas.</m>', 'Consulte as datas e os quilômetros dos serviços que você informou no histórico.', 'bk-x7-hist-w2.png'),
 texto_fone_dir('Consulte as|especificações', 'do modelo da|sua <m>moto.</m>', 'Veja os dados de suspensão, freios e das outras categorias no perfil cadastrado.', 'd1-conheca-suspensao.png'),
 fone_topo('Organize as cópias', 'dos documentos da <m>moto.</m>', 'Guarde PDFs e imagens para consulta. As cópias não substituem os documentos oficiais.', 't3-doc-seguro.png'),
 texto_fone_dir('Abasteceu|na viagem?', 'Anote litros,|valor e <m>posto.</m>', 'Consulte depois os abastecimentos registrados e os resultados de consumo da sua moto.', 'x7e-abast-litros.png'),
 funcoes('Você também consulta a média de rodagem e registra os serviços realizados.', ['Rodagem','Histórico'], 'rol-04-uso-km-2100.png'),
 final()])
