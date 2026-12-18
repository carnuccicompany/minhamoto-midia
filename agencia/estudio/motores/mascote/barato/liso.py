# pele lisa do mascote (Léo, 18/12: nada no rosto, nem covinha nem pinta). Trabalha no molde 200x220.
# deixa lisa a pele de cada rosto do banco (molde 200x220): some pinta, covinha e furinho
import numpy as np, sys
from scipy.ndimage import median_filter, label, binary_dilation, gaussian_filter
from PIL import Image
def pele(a):
    a=a.astype(int); r,g,b=a[...,0],a[...,1],a[...,2]; return (g>60)&(b<g*.65)&(r>g*.4)&(r<g*1.08)
def liso(p, lim=7, amax=420):
    c=p.astype(np.float32); sk=pele(c)
    g=c[...,1].copy(); g[~sk]=np.nan
    # fundo da pele: mediana grande só sobre pele
    gf=np.where(sk,c[...,1],np.nanmedian(g)); bg=median_filter(gf,size=27)
    cand=sk&(c[...,1]<bg-lim)
    cand[150:,:]=cand[150:,:]  # (queixo protegido pela máscara de pele)
    l,n=label(binary_dilation(cand,iterations=1)); m=np.zeros_like(cand)
    for k in range(1,n+1):
        ys,xs=np.nonzero(l==k)
        if len(ys)<amax and max(np.ptp(xs),np.ptp(ys))<30: m|=(l==k)
    from scipy.ndimage import binary_erosion
    nao=binary_dilation(~sk,iterations=3)          # olho, boca, sobrancelha e capacete + margem
    m=binary_dilation(m,iterations=2)&~nao; m[:88]=0   # só da linha de baixo do olho pra baixo
    if not m.any(): return p
    alvo=np.stack([median_filter(np.where(sk,c[...,i],np.median(c[...,i][sk])),size=27) for i in range(3)],-1)
    alvo=gaussian_filter(alvo,(3,3,0)); w=(np.clip(gaussian_filter(m.astype(np.float32),1.5)*1.5,0,1)*(~nao))[...,None]
    return np.clip(c*(1-w)+alvo*w,0,255).astype(np.uint8)
