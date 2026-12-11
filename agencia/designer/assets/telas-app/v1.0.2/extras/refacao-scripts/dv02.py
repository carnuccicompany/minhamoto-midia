import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV02', [
 icone('Quando foi a última', 'troca de óleo|da sua <m>moto?</m>', 'Conheça o MinhaMoto. Registre os serviços com data, quilometragem, peças e valor pago.'),
 texto_fone_dir('Registre o|serviço', 'que você|<m>realizou.</m>', 'Selecione o cuidado e informe quando ele foi feito e a quilometragem da moto.', 'bk-item-guia-da-corrente-de-tr.png'),
 fone_esq('Guarde as peças|usadas', 'e quanto você|<m>pagou.</m>', 'Inclua materiais e observações para consultar os detalhes no próximo serviço.', 't3-reg-farol-ok.png'),
 dir_('Veja o histórico', 'de cada|<m>manutenção.</m>', 'Consulte os serviços na ordem das datas e os valores que você registrou.', 'rol-06-historico-2600.png'),
 fone_topo('Na próxima ida à oficina,', 'consulte o que já foi <m>feito.</m>', 'Abra o registro e confira a data, a quilometragem e as peças usadas na manutenção.', 'r4-hist-ed5.png'),
 funcoes('Além dos registros, você acompanha as revisões, o combustível e os documentos da moto.', ['Revisões','Combustível','Documentos'], 'f6-abast26.png'),
 final()])
