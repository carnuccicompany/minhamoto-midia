import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV26', [
 icone("Como acompanhar|a bateria da", "sua <m>moto?</m>", "Conheça o MinhaMoto e consulte os itens acompanhados por tempo e os registros de cada cuidado."),
 fone_esq("Veja os itens|por tempo.", "Consulte os|<m>cuidados.</m>", "Na Manutenção, o grupo Por tempo reúne cuidados acompanhados pela idade, como a bateria.", "c:bat-limpa"),
 fone_topo("Abra os cuidados da moto.", "Consulte a <m>orientação do manual.</m>", "Veja como cuidar de cada parte segundo o manual do fabricante.", "11-cuidados.png"),
 dir_("Fez um cuidado|no item?", "Registre o que|foi <m>realizado.</m>", "Informe o serviço, a data e a quilometragem quando tiver esses dados.", "r4-hist-ed6.png"),
 texto_fone_dir("Consulte o|histórico", "antes do|próximo|<m>registro.</m>", "Veja os cuidados já informados para continuar o acompanhamento da moto.", "bk-x7-hist-w3.png"),
 funcoes("O MinhaMoto também organiza os marcos de revisão e as cópias dos documentos.", ["Manutenção","Documentos"], "c:docs-lista"),
 final()])
