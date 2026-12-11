import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV20', [
 capa_c("Você mesmo cuida", "da manutenção|da sua <m>moto?</m>", "Conheça o MinhaMoto, o app para consultar especificações e registrar os serviços que você realiza.", "rol-11-cuidados-2100.png"),
 fone_esq("Consulte as|informações", "do seu|modelo e|<m>ano.</m>", "Confira óleo, fluidos e pneus nas especificações do seu modelo e ano.", "bk-x7-conheca-oleo.png"),
 capa_e("Veja o plano de revisão.", "Consulte trocas|e <m>inspeções.</m>", "Abra o marco de manutenção e confira os itens acompanhados no perfil.", "bk-x7-manut-topo.png", fs=66),
 icone("Registre o serviço", "que você <m>realizou.</m>", "Informe data, km, materiais utilizados e valor pago para consultar depois."),
 fone_topo("Guarde as notas", "dos materiais <m>comprados.</m>", "Anexe os recibos em PDF ou imagem junto dos documentos da moto.", "x8-docs-nota.png"),
 texto_fone_dir("Antes do|próximo|cuidado,", "consulte o|que já|<m>registrou.</m>", "Veja quando o serviço foi realizado e os detalhes dos materiais que você informou.", "bk-x7-hist-w3.png"),
 funcoes("Você também acompanha os abastecimentos e consulta a média de rodagem da moto.", ["Combustível","Rodagem"], "bk-x7-uso-mes-resumo.png"),
 final()])
