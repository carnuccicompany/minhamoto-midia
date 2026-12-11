import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV23', [
 (lambda r:(r[0], r[1].replace("left:307px;top:627px","left:307px;top:800px")))(capa_c("Quanto você|roda por dia?", "Use essa média|no <m>MinhaMoto.</m>", "O app usa seu ritmo de rodagem para estimar quando os próximos cuidados se aproximam.", "bk-x7-uso-topo.png")),
 icone("Informe a leitura do km.", "Mantenha a base <m>atualizada.</m>", "Escolha quando o app pergunta o km da moto: toda semana ou todo mês."),
 capa_e("Veja a rodagem", "de cada <m>mês.</m>", "O resumo por mês mostra os km rodados e as manutenções de cada período.", "bk-x7-uso-mes-resumo.png"),
 dir_("Você já sabe|a sua média?", "Informe o valor|no <m>aplicativo.</m>", "O app permite informar quanto você roda, além de calcular a média pelas leituras.", "bk-x7-uso-media.png"),
 fone_esq("Abra o|cuidado.", "Veja o km e o|prazo|<m>estimado.</m>", "Consulte o próximo marco em km e o próximo prazo por tempo de cada item.", "d1-tempo-pneus.png", fs=52),
 capa_e("Sua rotina mudou?", "Confira as|<m>previsões.</m>", "Os prazos exibidos acompanham os dados de uso e continuam sendo estimativas.", "c:resumo-prev", fs=66),
 funcoes("Você também acompanha a Saúde da moto e consulta os próximos marcos de manutenção.", ["Saúde","Manutenção"], "bk-x7-saude-sist.png"),
 final()])
