import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV25', [
 icone("Abasteceu a moto?", "Registre no <m>MinhaMoto.</m>", "Conheça o app para acompanhar os abastecimentos e o consumo pelos seus próprios registros."),
 fone_esq("Anote os litros,|o valor", "e o <m>posto.</m>", "Registre as informações do abastecimento para consultar os dados depois.", "x9f-abast-26nov.png"),
 fone_topo("Informe o tanque da moto.", "Ciclos mais <m>precisos.</m>", "Com a capacidade do tanque e os tanques cheios, o app forma os ciclos do cálculo de consumo.", "d1-comb-config.png"),
 centro("Consulte o consumo", "dos ciclos <m>válidos.</m>", "Veja o resultado em km/L quando houver dados suficientes entre tanques cheios.", "c:cc-limpa"),
 fone_esq("Veja o|resumo do|mês.", "Confira|litros e|<m>valores.</m>", "Consulte o volume abastecido e o valor registrado no período selecionado.", "bk-x7-comb-resumo.png"),
 dir_("Vincule o|abastecimento", "ao posto <m>utilizado.</m>", "O posto informado nos registros ajuda a comparar os ciclos da sua própria moto.", "fa-postos-como.png"),
 funcoes("Você também consulta os sinais de problema e quando levar a moto à oficina.", ["Sinais de problema","Oficina"], "rol-12-sinais-problema-3100.png"),
 final()])
