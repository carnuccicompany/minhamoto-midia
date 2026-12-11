import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV12', [
 icone('Comprou uma|moto usada?', 'Comece o|seu <m>histórico.</m>', 'Conheça o MinhaMoto, o app para registrar e acompanhar os cuidados da sua moto usada.'),
 capa_e('Selecione o modelo,', 'a versão e o|ano <m>corretos.</m>', 'Cadastre a moto e a quilometragem atual para começar o acompanhamento.', 'bk-x7-ano-km.png'),
 fone_esq('Registre os|serviços', 'que você|consegue|<m>confirmar.</m>', 'Guarde as informações dos cuidados conhecidos e acompanhe os itens que ainda precisam de registro.', 'bk-item-folga-da-coluna-de-dir.png'),
 fone_topo('Consulte o plano da moto.', 'Veja os itens <m>acompanhados.</m>', 'Abra as revisões e confira os cuidados disponíveis para o perfil cadastrado.', 'r4-lista-acompanhar.png', fs=58),
 fone_topo('Fez um serviço na moto?', 'Acrescente ao seu <m>histórico.</m>', 'Registre cada novo cuidado e mantenha o histórico da sua moto sempre completo.', 'd1-hist-importar.png', fs=58),
 texto_fone_dir('Guarde notas e|comprovantes.', 'Anexe as|cópias na|<m>moto.</m>', 'Mantenha PDFs ou imagens dos serviços e documentos vinculados à moto cadastrada.', '07-documentos.png'),
 funcoes('Você também consulta as especificações do modelo e acompanha os abastecimentos.', ['Especificações','Combustível'], 'd1-conheca-transmissao.png'),
 final()])
