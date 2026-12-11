import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV08', [
 icone('Os documentos|da sua moto', 'estão fáceis|de <m>encontrar?</m>', 'Conheça o MinhaMoto. Guarde cópias de documentos e consulte os arquivos da sua moto.'),
 texto_fone_dir('Guarde PDFs|e imagens', 'na moto|<m>correspondente.</m>', 'Anexe cópias de documentos, como CRLV, seguro e comprovantes.', 'fa-completar-docs.png', fs=50),
 fone_esq('Escolha o|documento.', 'Adicione o|<m>arquivo.</m>', 'Use as categorias de documentos para organizar os arquivos que você quer guardar.', 'c:d-meio'),
 dir_('Consulte os', 'vencimentos dos|<m>documentos.</m>', 'Veja as datas de licenciamento, CNH e seguro salvas na moto.', 'bk-x7-vencimentos.png'),
 fone_topo('Mantenha os dados', 'da moto <m>atualizados.</m>', 'Na carteirinha, edite apelido, placa e quilometragem sempre que precisar.', 'rol-14-carteirinha-2100.png'),
 funcoes('Além dos arquivos, o MinhaMoto reúne revisões, abastecimentos e histórico de manutenção.', ['Revisões','Abastecimentos','Histórico'], 'rol-05-combustivel-5100.png'),
 final()])
