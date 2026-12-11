"""QA automático dos carrosséis: telas parecidas no feed, dentro do carrossel e preto vazio.
uso: python3 checar.py  -> imprime relatório; grava qa/rel.json"""
import glob,os,json,itertools,sys
import numpy as np
from PIL import Image
from scipy import ndimage
F='/home/claude/refazer/final'
def telas(im):
    a=np.asarray(im.convert('L')).astype(int); H,W=a.shape
    m=a<30; m=ndimage.binary_opening(m,iterations=3)
    lab,k=ndimage.label(m); out=[]
    if k==0: return out
    s=ndimage.sum(m,lab,range(1,k+1))
    for i in np.argsort(-s)[:2]:
        if s[i]<0.06*H*W: continue
        ys,xs=np.where(lab==i+1); x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max()
        w,h=x1-x0,y1-y0
        if h<1.3*w*0.9 or w<0.15*W: continue
        bx=int(w*0.06); by=int(h*0.05)
        c=im.crop((x0+bx,y0+by,x1-bx,y1-by)).convert('L')
        out.append(((x0,y0,x1,y1),c))
    return out
def assin(c):
    v=np.asarray(c.resize((24,48),Image.BILINEAR)).astype(float).ravel()
    v-=v.mean(); n=np.linalg.norm(v); return v/n if n else v
def preto(c):
    a=np.asarray(c).astype(int); H=a.shape[0]
    rows=(a<14).mean(1)>0.985
    # maior faixa contínua de linhas pretas
    best=cur=0
    for r in rows: cur=cur+1 if r else 0; best=max(best,cur)
    return best/H
cards=[]
for d in sorted(os.listdir(F)):
    if not (os.path.isdir(f'{F}/{d}') and d[:1] in 'MDEJSG' and d[-2:].isdigit()): continue
    for f in sorted(glob.glob(f'{F}/{d}/*.jpg')):
        im=Image.open(f).convert('RGB')
        for j,(bb,c) in enumerate(telas(im)):
            cards.append(dict(id=d,card=int(os.path.basename(f)[:2]),k=j,v=assin(c),preto=preto(c)))
LIM=float(os.environ.get('LIM','0.95'))
rel={'parecidas_feed':[],'parecidas_carrossel':[],'preto':[]}
fam=lambda i:'DV' if i.startswith('DV') else i[0]
for a,b in itertools.combinations(cards,2):
    if a['id'].startswith('M') and b['id'].startswith('M') and a['id']!=b['id'] and 'M01' not in (a['id'],b['id']): continue
    s=float(a['v']@b['v'])
    if s>LIM:
        par=(f"{a['id']} c{a['card']}",f"{b['id']} c{b['card']}",round(s,3))
        (rel['parecidas_carrossel'] if a['id']==b['id'] else rel['parecidas_feed']).append(par)
    elif a['id']==b['id'] and s>0.85: rel['parecidas_carrossel'].append((f"{a['id']} c{a['card']}",f"{b['id']} c{b['card']}",round(s,3)))
for c in cards:
    if c['preto']>0.18: rel['preto'].append((f"{c['id']} c{c['card']}",round(c['preto'],2)))
# grupos no feed: telas com >2 parecidas
grupo={}
for x,y,s in rel['parecidas_feed']:
    grupo.setdefault(x,set()).add(y); grupo.setdefault(y,set()).add(x)
par={}
def raiz(x):
    while par.get(x,x)!=x: x=par[x]
    return x
for x,y,_ in rel['parecidas_feed']:
    par.setdefault(x,x); par.setdefault(y,y); par[raiz(x)]=raiz(y)
import collections
g=collections.defaultdict(list)
for x in par: g[raiz(x)].append(x)
rel['grupos_3mais']=[sorted(v) for v in g.values() if len(v)>2 and not all(i.startswith('M') for i in v if i!='M01')]
def num(i): return int(''.join(ch for ch in i if ch.isdigit()))
rel['vizinhos']=[(x,y,s) for x,y,s in rel['parecidas_feed'] if fam(x.split()[0])==fam(y.split()[0]) and abs(num(x.split()[0])-num(y.split()[0]))==1 and not x.startswith('M')]
json.dump(rel,open('/home/claude/refazer/qa/rel.json','w'),ensure_ascii=False,indent=1)
print('grupos 3+ (fora a série de marcas):');[print('  ',len(v),v) for v in rel['grupos_3mais']]
print('vizinhos iguais:',rel['vizinhos'])
print('dentro do carrossel:',rel['parecidas_carrossel'])
print('preto>18%:',rel['preto'])
print('celulares',len(cards),'| parecidas no feed',len(rel['parecidas_feed']),'| dentro do carrossel',len(rel['parecidas_carrossel']),'| preto>18%',len(rel['preto']),'| grupos 3+',len(rel['grupos_3mais']),'| vizinhos',len(rel['vizinhos']))
