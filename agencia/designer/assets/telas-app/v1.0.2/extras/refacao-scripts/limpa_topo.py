"""Tira o borrão colorido atrás da barra de status nas folhas (fundo desfocado): barra limpa em preto + degradê.
uso: python3 limpa_topo.py nome.png [...]  -> grava fixo-<nome>.png em /tmp/telas-titan e sem-abas/"""
import sys, os, numpy as np
from PIL import Image
T='/tmp/telas-titan'
ref=Image.open(f'{T}/sem-abas/03-manutencao.png' if os.path.exists(f'{T}/sem-abas/03-manutencao.png') else f'{T}/03-manutencao.png').convert('RGB')
def limpa(nome):
    p=f'{T}/sem-abas/{nome}' if os.path.exists(f'{T}/sem-abas/{nome}') else f'{T}/{nome}'
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(float)
    # topo da folha: primeira linha (abaixo de 200) onde a faixa central fica cinza-escura uniforme por >=40 px
    H=a.shape[0]; top=None
    g=a[:, 200:980].mean(1); sd=a[:, 200:980].std(1).mean(1)
    for y in range(200, H//2):
        blk=a[y:y+40, 120:1060]
        if blk.std()<6 and 18<blk.mean()<70: top=y; break
    if top is None: top=600
    fim=max(260, top-30)  # até onde escurecer
    out=a.copy()
    sb=150
    out[:sb]=np.asarray(ref)[:sb]
    for y in range(sb, fim):
        t=(y-sb)/max(1,fim-sb); k=0.12+0.5*t  # quase preto perto da barra, clareando até a folha
        out[y]=a[y]*k
    o=Image.fromarray(out.clip(0,255).astype('uint8'))
    for d in (T, T+'/sem-abas'): o.save(f'{d}/fixo-{nome}')
    return top
for n in sys.argv[1:]: print(n, limpa(n))
