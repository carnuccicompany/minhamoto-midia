import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV27', [
 capa_c("Não sabe a|última troca?", "Use o plano|do <m>fabricante.</m>", "Conheça o MinhaMoto. O app mostra os cuidados previstos no manual e as fontes usadas no seu modelo.", "25-fontes.png"),
 fone_esq("Veja os dados|da moto.", "Identifique o|que <m>falta.</m>", "A Saúde mostra quantos dados já foram informados e o que ainda falta completar.", "fa-completar-extras.png"),
 fone_topo("Abra Inspecionar.", "Consulte os <m>itens previstos.</m>", "Veja quais itens estão disponíveis para acompanhar em cada grupo.", "ed-inspecionar-aberto.png"),
 dir_("Ainda não tem|certeza?", "Use a data|<m>aproximada.</m>", "Se não lembra o dia exato, marque o item e informe uma data aproximada.", "x7c-jafiz-aprox.png"),
 icone("Confirmou o serviço?", "Registre data|e km <m>conhecidos.</m>", "Acrescente as informações reais do cuidado para atualizar o acompanhamento."),
 capa_e("Consulte os registros", "já guardados|na <m>moto.</m>", "O histórico permite verificar o que você informou sobre os serviços realizados.", "bk-x7-hist-w2.png", fs=66),
 funcoes("Você também guarda recibos e consulta o plano de manutenção do seu modelo.", ["Documentos","Manutenção"], "r4-lista-acompanhar.png"),
 final()])
