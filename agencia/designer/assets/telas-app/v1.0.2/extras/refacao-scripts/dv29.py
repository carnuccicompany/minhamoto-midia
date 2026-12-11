import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_b import *
preparar_crops()
gerar('DV29', [
 capa_c("Recebeu um aviso?", "Registre o serviço no|<m>MinhaMoto.</m>", "O app avisa quando um cuidado passa do prazo. Depois da manutenção, guarde o que foi feito.", "15-notificacoes.png"),
 fone_esq("Informe o|serviço,", "a data e a|<m>quilometragem.</m>", "Registre o que foi feito usando as informações reais do atendimento.", "x8-registrar-vela.png", fs=50),
 dir_("Consulte o|que foi salvo.", "Revise os dados|do <m>serviço.</m>", "Abra o registro para conferir a data, a quilometragem e o valor do cuidado realizado.", "x9f-vela-salva.png"),
 icone("O marco atual mostra", "o que foi <m>concluído.</m>", "Na revisão, os itens registrados ajudam a mostrar o que já foi feito naquele marco."),
 dir_("Consulte o|próximo marco.", "Veja quanto|falta <m>em km.</m>", "A Saúde mostra quantos km faltam para o próximo marco do plano.", "f6-saude-info.png"),
 capa_c("Volte à Manutenção.", "Veja os <m>próximos cuidados.</m>", "Cada item mantém sua própria situação conforme os registros e os prazos aplicáveis.", "bk-x7-chegando.png"),
 funcoes("O app também organiza documentos e acompanha os abastecimentos da moto.", ["Documentos","Combustível"], "rol-07-documentos-3100.png"),
 final()])
