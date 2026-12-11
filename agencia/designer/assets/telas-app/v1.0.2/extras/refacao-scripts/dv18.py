import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV18', [
 dir_("Vai levar a|moto à oficina?", "Consulte os|registros <m>antes.</m>", "Conheça o MinhaMoto, o app para consultar e registrar o histórico de manutenção da sua moto.", "c:resumo-feito"),
 texto_fone_dir("Confira|as datas", "de cada|<m>manutenção.</m>", "Abra o histórico e consulte as datas e quilometragens dos serviços registrados.", "bk-x7-hist-w2.png"),
 icone("Peças e valores", "ficam <m>guardados.</m>", "Os detalhes que você registrou no serviço ajudam na conversa com a oficina."),
 capa_e("Consulte as|especificações", "do modelo <m>cadastrado.</m>", "Localize as informações disponíveis para a versão e o ano da sua moto.", "c:el-limpa"),
 fone_esq("Depois do|atendimento,", "registre o|serviço|<m>realizado.</m>", "Inclua data, km, peças, valor pago e observações para a próxima consulta.", "x7e-registrar-limpar-ok.png"),
 funcoes("Você também guarda comprovantes e acompanha o combustível e os prazos da moto.", ["Documentos","Combustível","Prazos por tempo"], "t3-doc-titulo.png"),
 final()])
