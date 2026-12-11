"""Agrupa todo o material disponível (telas inteiras + janelas de rolagem) com a regra do checar2."""
import glob, os, json, numpy as np, itertools, collections
from PIL import Image
import checar2 as C
T='/tmp/telas-titan'; P='/tmp/banco_prev'; os.makedirs(P,exist_ok=True)
cands=[]
def add(nome, im):
    im=im.convert('RGB'); w=300; h=round(im.height*w/im.width)
    p=f'{P}/{nome}.png'; im.resize((w,h),Image.LANCZOS).save(p); cands.append((nome,p))
vistos=set()
for d in [T+'/sem-abas', T]:
    for f in sorted(glob.glob(d+'/*.png')):
        n=os.path.basename(f)[:-4]
        if n in vistos or n.startswith('_'): continue
        vistos.add(n); add(n, Image.open(f))
# janelas de rolagem: cabeçalho real (365 px da tela oficial) + conteúdo a partir de y
for f in sorted(glob.glob(T+'/rolagem/*.png')):
    n=os.path.basename(f)[:-4]; r=Image.open(f).convert('RGB'); H=r.height
    topo=Image.open(f'{T}/sem-abas/{n}.png' if os.path.exists(f'{T}/sem-abas/{n}.png') else f'{T}/{n}.png').convert('RGB').crop((0,0,1179,365))
    for y in range(1100, H-1400, 1000):
        c=Image.new('RGB',(1179,2556)); c.paste(topo,(0,0)); c.paste(r.crop((0,y,1179,min(H,y+2556-365))),(0,365))
        add(f'rol:{n}@{y}', c)
itens=[]
for n,p in cands:
    im=Image.open(p); vi,vt=C.assinaturas(im); itens.append(dict(n=n,vi=vi,vt=vt))
par={}
def raiz(a):
    while par.get(a,a)!=a: a=par[a]
    return a
for i in range(len(itens)): par[i]=i
for a,b in itertools.combinations(range(len(itens)),2):
    A,B=itens[a],itens[b]; si=float(A['vi']@B['vi'])
    st=float(A['vt']@B['vt']) if A['vt'] is not None and B['vt'] is not None else si
    if si>=C.LIM_INT or st>=C.LIM_TOPO: par[raiz(a)]=raiz(b)
g=collections.defaultdict(list)
for i in range(len(itens)): g[raiz(i)].append(itens[i]['n'])
gs=sorted(g.values(),key=len,reverse=True)
json.dump(gs,open('/home/claude/refazer/qa/clusters_banco.json','w'),ensure_ascii=False,indent=0)
print('candidatos',len(itens),'| tipos distintos',len(gs),'| capacidade (2 por tipo)',2*len(gs))
for x in gs[:12]: print(len(x), x[:8])
