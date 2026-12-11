"""Recorte limpo de página rolada (rodada 7): cabeçalho real + conteúdo começando num vão e terminando
no fim de um bloco grande (card), nunca num título de seção solto. Escolhe o início perto de y que deixa
menos preto no pé. Uso: from histcrop import recorte; nome=recorte('06-historico.png', y, 'rol7-hist-x.png')"""
import numpy as np
from PIL import Image, ImageDraw
T='/tmp/telas-titan'; H=2556; H0=360; IND=2524
def _segs(r):
    a=np.asarray(r.convert('L')).astype(int)
    on=(a[:,60:1120]>8).sum(1)>300
    segs=[];s=None
    for i,v in enumerate(list(on)+[False]):
        if v and s is None: s=i
        if not v and s is not None: segs.append((s,i)); s=None
    return segs
def recorte(rol, y, nome, janela=900, max_preto=0.12):
    r=Image.open(f'{T}/rolagem/{rol}').convert('RGB')
    global _segs_all
    _segs_all=_segs(r); segs=[s for s in _segs_all if s[0]>=H0]
    avail=IND-40-H0               # altura útil antes do indicador
    best=None
    for i,(s0,s1) in enumerate(segs):
        if abs(s0-y)>janela: continue
        prev=[q for q in _segs_all if q[1]<=s0]
        ini=max(H0+1,(prev[-1][1]+12) if prev else s0-28)   # começa no vão acima do bloco (inclui o título do mês)
        fim=None
        for (t0,t1) in segs[i:]:
            if t1-ini>avail: break
            if t1-t0>=150: fim=t1     # só termina depois de bloco grande (card)
        if fim is None: continue
        preto=(avail-(fim-ini))/(H-H0)
        cand=(preto, abs(s0-y), ini, fim)
        if best is None or cand<best: best=cand
    preto,_,ini,fim=best
    out=Image.new('RGB',(1179,H),(0,0,0))
    out.paste(r.crop((0,0,1179,H0)),(0,0))
    out.paste(r.crop((0,ini,1179,fim+24)),(0,H0))
    d=ImageDraw.Draw(out); d.rectangle((0,H0+fim+24-ini,1179,H),fill=(0,0,0))
    d.rounded_rectangle((589-201,IND,589+201,IND+15),radius=8,fill=(255,255,255))
    out.save(f'{T}/{nome}')
    return nome, round(preto,3), ini
if __name__=='__main__':
    import sys
    print(recorte(sys.argv[1],int(sys.argv[2]),sys.argv[3]))

def tela_limpa(src, nome, H0p=360):
    """Tela única: tira bloco cortado logo abaixo do cabeçalho e termina no fim de um bloco inteiro."""
    r=Image.open(src).convert('RGB')
    segs=[s for s in _segs(r) if s[1]>H0p+4]
    i=0
    if segs and segs[0][0]<H0p+16: i=1          # primeiro bloco entra cortado sob o cabeçalho
    s0=segs[i][0]; prev=[q for q in segs if q[1]<=s0]
    ini=max(H0p+1,(prev[-1][1]+12) if prev else s0-28)
    avail=IND-40-H0p; fim=None
    for (t0,t1) in segs[i:]:
        if t1-ini>avail: break
        if t1-t0>=150: fim=t1
    out=Image.new('RGB',(1179,H),(0,0,0))
    cab=Image.open(f'{T}/rolagem/06-historico.png').convert('RGB').crop((0,0,1179,H0p))
    out.paste(cab,(0,0))
    prox=[q[0] for q in _segs(r) if q[0]>fim]
    corte=min(fim+24,(prox[0]-2) if prox else fim+24)
    out.paste(r.crop((0,ini,1179,min(r.height,corte))),(0,H0p))
    d=ImageDraw.Draw(out); d.rounded_rectangle((589-201,IND,589+201,IND+15),radius=8,fill=(255,255,255))
    out.save(f'{T}/{nome}'); return nome, round((avail-(fim-ini))/(H-H0p),3), ini
