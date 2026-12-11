"""Família Educacional (E01–E10), rodada 2 (10/12): telas oficiais da Titan (GitHub v1.0.2 + extras
do mesmo gerador, 26/11), sem ilha de abas quando existe versão sem-abas, nenhuma tela repetida
no carrossel e cada tela/variante 1x no feed da família. Barra limão sob o título e detalhe limão
no topo dos cards (padrão aprovado do E01). Sem grifo.
Uso: python3 educacional.py [E01 E02 ...]"""
import sys, os, json, numpy as np
sys.path.insert(0,'/home/claude/refazer/edit')
import kit
from kit import put_screen, bar
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0,'/home/claude/refazer/final/_scripts')
from fimlimpo import fim_limpo
def snap(r,y,alcance=260):
    # regra 2 (REVISAO3): o pedaço rolado começa num vão limpo, nunca no meio de um bloco
    a=np.asarray(r.crop((40,max(0,y-alcance),1139,min(r.height,y+alcance)))).max(axis=(1,2))<10
    base=max(0,y-alcance); melhor=None
    i=0
    while i<len(a):
        if a[i]:
            j=i
            while j<len(a) and a[j]: j+=1
            if j-i>=10:
                c=base+(i+j)//2
                if melhor is None or abs(c-y)<abs(melhor-y): melhor=c
            i=j
        else: i+=1
    return melhor if melhor is not None else y
SRC='/tmp/mmm/carrosseis'; OUT='/home/claude/refazer/final'
TT='/tmp/telas-titan'; COMP=TT+'/_ed'; os.makedirs(COMP,exist_ok=True); kit.T=COMP
HDR=358; H=2556
def tela(spec):
    """'nome' = tela (prefere sem-abas/); 'rol:nome@y' = cabeçalho real + página rolada a partir de y."""
    key=spec.replace(':','_').replace('@','_')+'.png'; out=f'{COMP}/{key}'
    if spec.startswith('rol:'):
        nome,y=spec[4:].split('@'); y=int(y)
        r=Image.open(f'{TT}/rolagem/{nome}.png').convert('RGB'); y=snap(r,y)
        c=Image.new('RGB',(1179,H),(0,0,0)); c.paste(r.crop((0,0,1179,HDR)),(0,0))
        corpo=r.crop((0,y,1179,min(r.height,y+H-HDR))); c.paste(corpo,(0,HDR))
        d=ImageDraw.Draw(c); d.line([(0,HDR),(1179,HDR)],fill=(28,28,30),width=2)
        d.rounded_rectangle([589-201,H-39,589+201,H-24],radius=8,fill=(255,255,255))
        f=fim_limpo(c,0.2); c=f if f is not None else c
        c.save(out)
    else:
        p=f'{TT}/sem-abas/{spec}.png'
        if not os.path.exists(p): p=f'{TT}/{spec}.png'
        c=Image.open(p).convert('RGB')
        if not spec.startswith(('rol-','bk-','fixo-')):
            f=fim_limpo(c,0.2); c=f if f is not None else c
        c.save(out)
    return key
# card (1-based) -> tela. Variantes 'rol:' são recortes da página inteira oficial (rolagem/).
TELAS={
 'E01':{1:'fixo-fa-34-item-inspecionar',3:'rol-03-manutencao-2100',4:'fixo-resumo-mes-1100-limpo'},
 'E02':{1:'fixo-conheca-transm7',3:'fixo-e37-registrar-corrente-ff',4:'06b-historico-corrente'},
 'E03':{1:'rol-10-lista-revisao-1100',3:'fixo-q-reg-limpar-ff',4:'fixo-r9-b-ajustar'},
 'E04':{1:'11-cuidados',4:'r4-hist-ed2',5:'fixo-h7-2100'},
 'E05':{1:'rol:11-cuidados@10780',3:'fixo-e37-registrar-corrente-ff',4:'fixo-h7-5600'},
 'E06':{1:'dv-conheca-motor',4:'fixo-r9-reg-folga-ff',5:'dv-tempo-oleo'},
 'E07':{1:'rol:11-cuidados@1730',4:'rol-10-lista-revisao-1100',5:'08-moto-especificacoes'},
 'E08':{1:'fixo-r8-manut-cat',3:'dv-tempo-oleo',4:'rol:02-saude@3330'},
 'E09':{1:'fixo-fa-21-item-atrasado',3:'ed-inspecionar-aberto',4:'09-resumo-mes'},
 'E10':{1:'fixo-r9-lista-motor',3:'r4-hist-ed5',4:'fixo-h7-1100'},
}
def ink(a):
    lum=a@np.array([.299,.587,.114]); mx=a.max(2); mn=a.min(2); sat=(mx-mn)/np.maximum(mx,1)
    blue=(sat>0.45)&(a[...,2]>a[...,0]+60)
    return (lum<120)|blue, blue
def blocks(r,off=0):
    out=[];s=None
    for i,v in enumerate(list(r)+[False]):
        if v and s is None: s=i
        if not v and s is not None: out.append((s+off,i+off)); s=None
    return out
def fone(im):
    a=np.asarray(im.convert('L'))<22
    a=ndimage.binary_opening(a,iterations=2); lab,k=ndimage.label(a)
    if not k: return None
    s=ndimage.sum(a,lab,range(1,k+1)); i=int(np.argmax(s))+1
    if s[i-1]<60000: return None
    ys,xs=np.where(lab==i); return xs.min(),ys.min(),xs.max(),ys.max()
def titulo(a, ylim):
    dk,_=ink(a[40:ylim,60:1020]); bl=[b for b in blocks(dk.sum(1)>3,40) if b[1]-b[0]>=20]
    tit=[]
    for b in bl:
        if b[1]-b[0]>=45 and (not tit or b[0]-tit[-1][1]<60): tit.append(b)
        elif tit: break
    nxt=[b for b in bl if tit and b[0]>tit[-1][1]]
    return tit, (nxt[0][0] if nxt else None)
def cabecalhos(a, x0, x1, y0, y1):
    _,bl=ink(a[y0:y1,x0:x1]); rows=blocks(bl.sum(1)>3,y0)
    res=[]
    for r0,r1 in rows:
        if r1-r0<14: continue
        dk,_=ink(a[r0:r1,x0:x1]); cols=np.where(dk.sum(0)>0)[0]
        res.append((r0,r1,x0+cols.min(),x0+cols.max()))
    return res
def fazer(cid):
    os.makedirs(f'{OUT}/{cid}',exist_ok=True); os.makedirs(f'{OUT}/_uso',exist_ok=True)
    fs=sorted(f for f in os.listdir(f'{SRC}/{cid}') if f.endswith('.jpg'))
    log=[]; uso=[]
    for n,f in enumerate(fs,1):
        im=Image.open(f'{SRC}/{cid}/{f}').convert('RGB'); a=np.asarray(im).astype(float)
        fb=fone(im)
        tit,nxt=titulo(a, fb[1] if fb else 700)
        if n in TELAS[cid]:
            assert fb, f'{cid}/{f} sem celular'
            sp=TELAS[cid][n]; im=put_screen(im,tela(sp),fb)
            nome,var=(sp[4:].split('@')[0],'rolagem@'+sp.split('@')[1]) if sp.startswith('rol:') else (sp,'tela')
            uso.append({'card':n,'tela':nome,'variante':var})
        tb=tit[-1][1]
        y=tb+(min(37,(nxt-tb-12)//2) if nxt and nxt-tb<90 else 37)
        im=bar(im,(470,y,610,y+12))
        tipo='hero'
        if fb and (fb[0]+fb[2])/2<450:
            tipo='fone'
            for r0,r1,c0,c1 in cabecalhos(a, fb[2]+30, 1040, fb[1], fb[3]):
                im=bar(im,(c0,r0-40,c0+72,r0-30))
        elif not fb:
            tipo='texto'
            for r0,r1,c0,c1 in cabecalhos(a, 60, 1020, tb+60, 1300):
                cx=(c0+c1)//2; im=bar(im,(cx-36,r0-44,cx+36,r0-34))
        im.save(f'{OUT}/{cid}/{f}',quality=93)
        log.append(f'{f}:{tipo}')
    json.dump(uso,open(f'{OUT}/_uso/{cid}.json','w'),ensure_ascii=False)
    print(cid,' '.join(log))
if __name__=='__main__':
    for c in (sys.argv[1:] or sorted(TELAS)): fazer(c)
