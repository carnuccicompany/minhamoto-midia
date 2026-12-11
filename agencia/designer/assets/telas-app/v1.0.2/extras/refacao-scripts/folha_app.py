"""Rodada 10: folha (bottom sheet) sobre a tela NÍTIDA do app escurecida (como o iOS mostra), no lugar do fundo preto.
Uso: python3 folha_app.py <folha.png> <fundo.png> <saida.png> [escurecer=0.45]"""
import sys, numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/refazer/final/_scripts')
from fundo_folha import topo_folha, base_folha, mascara_folha
def compor(folha, fundo, dim=0.45, barra=150):
    a=np.asarray(Image.open(folha).convert('RGB')).astype(float); H,W,_=a.shape
    b=np.asarray(Image.open(fundo).convert('RGB').resize((W,H))).astype(float)
    T=topo_folha(a)
    if T is None: raise SystemExit('sem folha: '+folha)
    B=base_folha(a,T)
    m=mascara_folha(W,H,T,B)[...,None]
    bg=b*dim
    bg[:barra]=b[:barra]          # barra de status fica normal
    if B is not None:
        bg[B-120:]*=0.12            # abaixo da base da folha: escurece mais (sem texto do app aparecendo)
    if B is not None:             # indicador de início abaixo da folha: o da tela original
        bg[B+4:]=np.maximum(bg[B+4:], a[B+4:]*(a[B+4:].mean(2,keepdims=True)>170))
    out=a*m+bg*(1-m)
    return Image.fromarray(out.clip(0,255).astype('uint8')),T,B
if __name__=='__main__':
    d=float(sys.argv[4]) if len(sys.argv)>4 else 0.45
    im,T,B=compor(sys.argv[1],sys.argv[2],d); im.save(sys.argv[3]); print('ok',T,B)
