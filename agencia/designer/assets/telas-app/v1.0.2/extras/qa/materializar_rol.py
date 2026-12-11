"""Gera em /tmp/telas-titan (e sem-abas) as janelas de rolagem do banco como arquivos rol-<pagina>-<y>.png:
cabeçalho real da tela oficial + página rolada a partir de y, começando e terminando num vão limpo, com indicador."""
import glob, os, json
import numpy as np
from PIL import Image, ImageDraw
T='/tmp/telas-titan'
def vazio(a): return (a.max(axis=(1,2))<12)
def janela(n,y0):
    melhor=None
    for dy in [0,60,-60,120,-120,180,-180,240,-240,300,-300,360,-360,420,-420]:
        c,fim=_janela(n,y0+dy)
        if melhor is None or fim>melhor[1]: melhor=(c,fim)
        if fim>=2556*0.9: break
    return melhor[0]
def _janela(n,y):
    r=Image.open(f'{T}/rolagem/{n}.png').convert('RGB'); H=r.height; y=max(0,min(y,H-2556+365))
    of=f'{T}/sem-abas/{n}.png' if os.path.exists(f'{T}/sem-abas/{n}.png') else f'{T}/{n}.png'
    topo=Image.open(of).convert('RGB').crop((0,0,1179,365))
    a=np.asarray(r)[:, 40:1139]; v=vazio(a)
    # início: primeiro vão >= 12 px a partir de y-200
    yy=y
    for i in range(max(0,y-250), min(H,y+250)):
        if v[i:i+12].all(): yy=i+6; break
    alt=2556-365
    seg=r.crop((0,yy,1179,min(H,yy+alt)))
    c=Image.new('RGB',(1179,2556)); c.paste(topo,(0,0)); c.paste(seg,(0,365))
    # fim limpo: último vão >= 18 px nos 30% de baixo; abaixo dele, preto
    b=np.asarray(c)[:,40:1139]; vb=vazio(b); fim=2556-90
    for i in range(2556-110, int(2556*0.70), -1):
        if vb[i-18:i].all(): fim=i-9; break
    ImageDraw.Draw(c).rectangle((0,fim,1179,2556),fill=(0,0,0))
    ImageDraw.Draw(c).rounded_rectangle((1179//2-205,2556-36,1179//2+205,2556-22),radius=7,fill=(255,255,255))
    return c,fim
gs=json.load(open('/home/claude/refazer/qa/clusters_banco.json'))
nomes=[n for g in gs for n in g if n.startswith('rol:')]
for nm in nomes:
    pg,y=nm[4:].split('@'); im=janela(pg,int(y))
    f=f'rol-{pg}-{y}.png'; im.save(f'{T}/{f}'); im.save(f'{T}/sem-abas/{f}')
    w=300; im.resize((w,round(2556*w/1179)),Image.LANCZOS).save(f'/tmp/banco_prev/{nm}.png')
print(len(nomes))
