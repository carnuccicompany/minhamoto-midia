import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV24', [
 capa_c("Vai sair de moto?", "Organize seus|<m>documentos.</m>", "Conheça o MinhaMoto, o app em que você guarda cópias dos documentos para consulta.", "c:docs-lista"),
 icone("Adicione o PDF", "ou a imagem do <m>documento.</m>", "Escolha a categoria do arquivo e guarde uma cópia vinculada à moto cadastrada."),
 dir_("Abra os|documentos.", "Consulte os|dados <m>salvos.</m>", "Proprietário, Renavam, chassi e cor ficam guardados para quando pedirem.", "d1-doc-identificacao.png"),
 fone_topo("Abra a carteirinha.", "Consulte os <m>dados da moto.</m>", "Km atual, placa e situação geral ficam reunidos para consultar quando precisar.", "f6-cart.png"),
 centro("Confira os|vencimentos", "dos <m>documentos.</m>", "Licenciamento, CNH e seguro aparecem com a data e quanto falta para vencer.", "bk-venc-lic.png"),
 funcoes("Além dos documentos, você acompanha a manutenção e os registros de combustível.", ["Manutenção","Combustível"], "rol-03-manutencao-2100.png"),
 final()])
