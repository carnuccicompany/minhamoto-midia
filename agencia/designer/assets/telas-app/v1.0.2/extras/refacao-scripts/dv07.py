import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV07', [
 icone('Tem mais de|uma moto?', 'Organize cada|uma no <m>app.</m>', 'Conheça o MinhaMoto. Cadastre suas motos e acompanhe os cuidados e registros de cada uma.'),
 fone_esq('Adicione|suas motos', 'com modelo,|versão e <m>ano.</m>', 'Selecione o perfil correspondente a cada moto para começar o acompanhamento.', 'dv-adicionar-moto.png'),
 capa_e('Cada moto tem|seu histórico', 'de <m>serviços.</m>', 'Abra a moto escolhida para consultar os registros e o plano de manutenção dela.', 'c:h-1'),
 fone_topo('Acesse a moto', 'que você quer <m>acompanhar.</m>', 'Na Garagem, escolha a moto e consulte seus cuidados, gastos e documentos.', 'c:g2-motos'),
 funcoes('Você também consulta especificações e registra a manutenção de cada moto cadastrada.', ['Especificações','Manutenção','Documentos'], 'd1-conheca-dimensoes.png'),
 final()])
