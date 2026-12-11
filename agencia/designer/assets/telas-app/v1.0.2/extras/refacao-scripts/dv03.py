import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
gerar('DV03', [
 dir_('Veja os cuidados', 'pendentes|da sua <m>moto.</m>', 'Conheça o MinhaMoto. Acompanhe os<br>itens feitos e os que pedem atenção<br>no seu modelo.', 'c:s-cuidados'),
 texto_fone_dir('Cadastre a|quilometragem', 'e os serviços|já <m>feitos.</m>', 'O resumo da moto considera o plano de manutenção e as informações que você registra.', 'x9f-jafiz-folga.png'),
 fone_esq('Confira os|itens feitos', 'e os que|ainda <m>faltam.</m>', 'A manutenção mostra os cuidados em dia e os que ainda estão pendentes no plano.', 'bk-x7-manut-topo.png'),
 fone_topo('Abra um cuidado.', 'Consulte o último <m>registro.</m>', 'Confira quando o serviço foi realizado e em qual quilometragem.', 'd1-tempo-pneus.png'),
 fone_esq('Fez uma|manutenção?', 'Atualize o|registro da|<m>moto.</m>', 'Registre o serviço para manter o acompanhamento dos próximos cuidados atualizado.', 'f6-embreagem.png'),
 funcoes('O MinhaMoto também mostra projeções de uso, histórico de serviços e documentos.', ['Projeções de uso','Histórico','Documentos'], 'c:u-resumo'),
 final()])
