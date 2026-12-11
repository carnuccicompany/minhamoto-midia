# Telas derivadas dos Curtos (S) e Temas gerais (G), rodada 2: só Titan (oficiais v1.0.2, 26/11/2026).
# Saída em /tmp/telas-titan/der-sg/. Rodar de novo quando as telas mudarem.
import os
from PIL import Image, ImageDraw
T='/tmp/telas-titan'; O=f'{T}/der-sg'; os.makedirs(O,exist_ok=True)
HDR=365   # barra de status + navegação
def indicador(im):
    d=ImageDraw.Draw(im); W,H=im.size; w=int(W*0.36); h=15
    d.rounded_rectangle([(W-w)//2,H-38,(W+w)//2,H-38+h],radius=h//2,fill=(255,255,255)); return im
def janela(rol, y0, out, aspect=2556/1179, topo=None):
    """Cabeçalho do app + página rolada a partir de y0 (sem ilha de abas). aspect = altura/largura."""
    r=Image.open(f'{T}/rolagem/{rol}').convert('RGB'); W=r.width; H=int(round(W*aspect))
    im=Image.new('RGB',(W,H),(0,0,0))
    if y0<=0:
        im.paste(r.crop((0,0,W,min(r.height,H))),(0,0))
    else:
        im.paste(r.crop((0,0,W,HDR)),(0,0)); im.paste(r.crop((0,y0,W,min(r.height,y0+H-HDR))),(0,HDR))
    ImageDraw.Draw(im).rectangle([0,H-80,W,H],fill=(0,0,0))
    indicador(im).save(f'{O}/{out}'); return im
if __name__=='__main__':
    H='06-historico.png'
    janela(H,620,'hist-topo-a229.png',2.29)          # S05: registros e total R$ 1.610
    janela(H,2880,'hist-ago-a240.png',2.40)        # S01: óleo, pastilhas, revisão 24k
    janela(H,4250,'hist-mai-a221.png',2.21)        # S03: revisão 24k, pneus, bateria
    janela(H,4956,'hist-mar-a221.png',2.21)        # S04: pneus, bateria, kit relação
    janela(H,2163,'hist-out26.png')                # G04: corrente 24/10 28.900, óleo 28/08 27.100
    janela(H,5620,'hist-fim.png')
    janela(H,3530,'hist-jul.png')                  # G06/4: pastilhas, revisão 24k, pneus                  # G03: bateria, kit relação, vela 22/10/2025 17.500
    janela('03-manutencao.png',1690,'manut-km.png')   # G01/5: pendentes por quilometragem

    # S02/3: Manutenção por tempo com cabeçalho limpo (sem borrão da estrada atrás da barra de status)
    _a=Image.open(f'{T}/sem-abas/29-manutencao-tempo.png').convert('RGB'); _b=Image.open(f'{T}/sem-abas/03-manutencao.png').convert('RGB')
    _a.paste(_b.crop((0,0,_a.width,345)),(0,0)); _a.save(f'{O}/manut-tempo-limpo.png')
    print('ok')
    janela('02-saude.png',3774,'saude-info.png')      # G06/3: vela vencida, 200 km para o próximo marco (30.000), uso
    # S04/4: registro preenchido (folha real q-reg-limpar-ok) no formato 2,21 do celular em ângulo
    _q=Image.open(f'{T}/sem-abas/fixo-q-reg-limpar-ok.png').convert('RGB'); _w=int(round(_q.height/2.21)); _x=(_q.width-_w)//2
    _q.crop((_x,0,_x+_w,_q.height)).save(f'{O}/reg-limpar-a221.png')
    # S04/4 (rodada 5): folha real "Editar serviço" (bk-hist-ed8) no formato 2,21 do celular em ângulo
    _p=f'{T}/sem-abas/bk-hist-ed8.png'
    _q=Image.open(_p if os.path.exists(_p) else f'{T}/bk-hist-ed8.png').convert('RGB'); _w=int(round(_q.height/2.21)); _x=(_q.width-_w)//2
    _q.crop((_x,0,_x+_w,_q.height)).save(f'{O}/histed8-a221.png')
