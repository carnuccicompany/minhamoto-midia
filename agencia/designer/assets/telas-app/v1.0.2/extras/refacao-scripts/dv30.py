import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
import re
preparar_crops()
gerar('DV30', [
 capa_c("Abastece em mais|de um posto?", "Compare seus|<m>registros.</m>", "Conheça o MinhaMoto e consulte os resultados dos postos usados pela sua própria moto.", "fa-postos-como.png"),
 fone_esq("Informe o posto", "em cada|<m>abastecimento.</m>", "Vincule o registro ao nome e à unidade do posto que você utilizou.", "x9f-abast-26nov.png", fs=50),
 fone_topo("Registre km e litros.", "Identifique os tanques <m>cheios.</m>", "Os dados formam os ciclos que sustentam a análise do consumo da sua moto.", "x8-cc-lista.png", fs=58),
 (lambda r:(r[0], re.sub(r"left:560px;top:\d+px","left:560px;top:740px",r[1])))(dir_("Abra Comparação|de postos.", "Consulte o|<m>rendimento.</m>", "Veja o consumo em km/L dos postos quando houver ciclos válidos para comparar.", "bk-comp-alto.png")),
 texto_fone_dir("Veja também|a capacidade", "do <m>tanque.</m>", "Informe o tanque da moto para o app calcular quanto dá para rodar.", "d1-comb-config.png"),
 icone("Cada comparação", "tem a sua <m>base.</m>", "A quantidade e o tipo dos ciclos usados ajudam a interpretar os resultados."),
 funcoes("Além do combustível, você consulta os sinais de problema e o que fazer em cada caso.", ["Sinais de problema","O que fazer"], "rol-12-sinais-problema-6100.png"),
 final()])
