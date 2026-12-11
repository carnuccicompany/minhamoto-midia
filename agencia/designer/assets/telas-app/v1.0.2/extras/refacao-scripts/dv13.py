import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV13', [
 dir_('Sua moto custou caro.', 'Acompanhe cada|<m>manutenção.</m>', 'Conheça o MinhaMoto. Plano do<br>seu modelo, serviços, peças e<br>comprovantes organizados.', 'c:h-1'),
 texto_fone_dir('Use o perfil', 'do seu|modelo e|<m>ano.</m>', 'Consulte o plano disponível para a versão da moto cadastrada e acompanhe os intervalos.', 'c:e-ficha'),
 fone_topo('Confira as informações', 'de óleo, fluidos e <m>pneus.</m>', 'Abra as categorias de especificações e consulte os dados disponíveis do seu modelo.', 'c:l-pneus', fs=58),
 texto_fone_dir('Guarde os|serviços', 'com peças|e <m>valores.</m>', 'Registre data, quilometragem, materiais utilizados e o valor que você pagou.', 't3-reg-pastilhas-ok.png'),
 fone_esq('Mantenha as|cópias dos', 'documentos|<m>organizadas.</m>', 'Guarde cópias de seguro, notas e arquivos. Os documentos oficiais continuam necessários.', 'c:d-fim'),
 funcoes('Você também acompanha o combustível e consulta a rodagem da sua moto.', ['Combustível','Rodagem'], 'r5-comb-outubro.png'),
 final()])
