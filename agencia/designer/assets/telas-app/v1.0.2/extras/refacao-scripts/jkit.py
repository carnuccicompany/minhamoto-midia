"""Motor da família Junto com a chave (J). Rodada 2 (10/12): telas oficiais da Titan em /tmp/telas-titan (GitHub v1.0.2 + extras do mesmo gerador)."""
import sys, os
sys.path.insert(0,'/home/claude/refazer/edit')
from kit import *
import kit, json
T='/tmp/telas-titan'; kit.T=T
DER=T+'/der-j'; os.makedirs(DER,exist_ok=True)
_USO={}
from scipy import ndimage as ndi
ORIG='/tmp/mmm/carrosseis'; OUT='/home/claude/refazer/final'
def L(cid,n): return Image.open(f'{ORIG}/{cid}/{n:02d}.jpg').convert('RGB')
def lum(a): return a@np.array([.299,.587,.114])
def escuro(im): return lum(np.asarray(im.crop((0,0,im.width,120))).astype(float)).mean()<110
def _linhas(m, minh=38, minw=60, maxh=150):
    m0=m; m=ndi.binary_dilation(m,structure=np.ones((9,41)))
    lab,k=ndi.label(m); out=[]
    for sl in ndi.find_objects(lab):
        y0,y1=sl[0].start,sl[0].stop; x0,x1=sl[1].start,sl[1].stop
        dens=m0[sl].mean()
        if minh<=(y1-y0)<=maxh and (x1-x0)>=minw and 0.08<dens<0.5: out.append((x0+20,y0+4,x1-20,y1-4))
    return sorted(out,key=lambda b:b[1])
def _excl(m, boxes):
    for (x0,y0,x1,y1) in boxes: m[max(0,y0):y1,max(0,x0):x1]=False
    return m
def linhas_destaque_escuro(im, excl=(), ymax=None):
    a=np.asarray(im).astype(float); l=lum(a)
    bg=ndi.grey_opening(l,size=(31,31))
    mx=a.max(2); mn=a.min(2); sat=(mx-mn)/np.maximum(mx,1)
    m=(a[...,2]>a[...,0]+20)&(sat>0.2)&(l>110)&(l-bg>45)
    m[int(ymax or 600):]=False
    m=_excl(m,excl); m=ndi.binary_opening(m,iterations=1)
    return _linhas(m)
def linhas_destaque_claro(im, excl=(), ymax=None):
    a=np.asarray(im).astype(float); l=lum(a)
    mx=a.max(2); mn=a.min(2); sat=(mx-mn)/np.maximum(mx,1)
    m=(a[...,2]>a[...,0]+60)&(sat>0.45)&(l>55)&(l<175)
    m[int(ymax or 600):]=False
    m=_excl(m,excl); m=ndi.binary_opening(m,iterations=1)
    return _linhas(m)
def traco(im, box, cor=(201,240,61), esp=None):
    """Traço curvo limão desenhado embaixo da linha (padrão aprovado 10/12, igual DV05)."""
    x0,y0,x1,y1=box; h=y1-y0; esp=esp or max(9,int(h*0.16)); w=x1-x0
    xa=x0-int(w*0.02); xb=x1+int(w*0.02); yb=y1+int(h*0.10)
    S=4; W_=(xb-xa+2*esp)*S; H_=(int(h*0.5)+2*esp)*S
    lay=Image.new('L',(W_,H_),0); d=ImageDraw.Draw(lay)
    pts=[]
    for t in np.linspace(0,1,120):
        # bezier: começa mais baixo à esquerda, sobe no meio, termina um pouco mais alto
        p0=(0,0.75);p1=(0.25,0.2);p2=(0.6,0.05);p3=(1,0.45)
        x=(1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t**2*p2[0]+t**3*p3[0]
        y=(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t**2*p2[1]+t**3*p3[1]
        pts.append(((esp+x*(xb-xa))*S,(esp+y*h*0.30)*S))
    d.line(pts,fill=255,width=esp*S,joint='curve')
    for p in (pts[0],pts[-1]): d.ellipse((p[0]-esp*S/2,p[1]-esp*S/2,p[0]+esp*S/2,p[1]+esp*S/2),fill=255)
    lay=lay.resize((W_//S,H_//S),Image.LANCZOS)
    im=im.copy(); im.paste(Image.new('RGB',lay.size,cor),(xa-esp,yb-esp),lay); return im
sys.path.insert(0,'/home/claude/refazer/final/_scripts')
from fimlimpo import fim_limpo as _fl
FL=T+'/fl-j'; os.makedirs(FL,exist_ok=True)
def _resolve0(nome):
    if nome.startswith('der-j/'): return nome
    return 'sem-abas/'+nome if os.path.exists(f'{T}/sem-abas/{nome}') else nome
def resolve(nome):
    # regra 1 (REVISAO3): fim de tela limpo (corta num vão e redesenha o indicador)
    r=_resolve0(nome); src=f'{T}/{r}'
    if '/fixo-' in r or os.path.basename(r).startswith(('rol-','bk-','fixo-')): return r   # já vem com fim limpo
    out=_fl(Image.open(src),0.2)
    if out is None: return r
    k=r.replace('/','__'); out.save(f'{FL}/{k}'); return 'fl-j/'+k
def _snap(r,y,alcance=260):
    a=np.asarray(r.crop((40,max(0,y-alcance),1139,min(r.height,y+alcance)))).max(axis=(1,2))<10
    base=max(0,y-alcance); best=None; i=0
    while i<len(a):
        if a[i]:
            j=i
            while j<len(a) and a[j]: j+=1
            if j-i>=10:
                c=base+(i+j)//2
                if best is None or abs(c-y)<abs(best-y): best=c
            i=j
        else: i+=1
    return best if best is not None else y
def tela(im, nome, box=None, **kw):
    bb=phone_bbox(im,box); return put_screen(im,resolve(nome),bb,**kw), bb
def deriv(rol, y, nome, H0=360):
    """Variante de rolagem: cabeçalho real do app + conteúdo a partir de y + indicador de início."""
    r=Image.open(f'{T}/rolagem/{rol}').convert('RGB'); y=_snap(r,y); out=Image.new('RGB',(1179,2556),(0,0,0))
    out.paste(r.crop((0,0,1179,H0)),(0,0)); c=r.crop((0,y,1179,min(r.height,y+2556-H0))); out.paste(c,(0,H0))
    d=ImageDraw.Draw(out); d.rounded_rectangle((589-201,2524,589+201,2539),radius=8,fill=(255,255,255))
    f=_fl(out,0.2); out=f if f is not None else out
    out.save(f'{DER}/{nome}'); return 'der-j/'+nome
def uso(C,n,tela_,var='inteira'):
    _USO.setdefault(C,[]).append({'card':n,'tela':tela_.replace('.png',''),'variante':var})
    os.makedirs(OUT+'/_uso',exist_ok=True); json.dump(_USO[C],open(f'{OUT}/_uso/{C}.json','w'),ensure_ascii=False,indent=0)
def acabamento(im, excl=(), ymax=None, traco_claro=True, logo=False):
    """Escuro: linhas azuis claras do título viram limão. Claro: traço limão embaixo da última linha azul do título."""
    ex=list(excl)
    if logo: ex.append((300,40,780,140))
    if escuro(im):
        for b in linhas_destaque_escuro(im,ex,ymax):
            im=recolor_claro(im,(max(0,b[0]-10),max(0,b[1]-10),min(im.width,b[2]+10),min(im.height,b[3]+10)))
    elif traco_claro:
        ls=linhas_destaque_claro(im,ex,ymax)
        if ls:
            hm=max(b[3]-b[1] for b in ls); ls=[b for b in ls if b[3]-b[1]>=0.75*hm]
            im=traco_livre(im,ls[-1])
    return azul_minhamoto(im)
def pad(b,p=24): return (b[0]-p,b[1]-p,b[2]+p,b[3]+p)
def texto(html,w,h):
    from txt import run
    f=f'/tmp/_ov_{os.getpid()}.png'; run(html,w,h,f); return Image.open(f).convert('RGBA')
def salvar(im,cid,n):
    os.makedirs(f'{OUT}/{cid}',exist_ok=True); im.save(f'{OUT}/{cid}/{n:02d}.jpg',quality=93)

FON='/tmp/mmm/agencia/designer/assets/fontes'
def render_txt(txt,size,weight,color,ls=0):
    from playwright.sync_api import sync_playwright
    faces=''.join(f"@font-face{{font-family:I;src:url('file://{FON}/inter-latin-{w}-normal.woff2');font-weight:{w}}}" for w in (400,600,700,800,900))
    f=f'/tmp/_t_{os.getpid()}.html'
    open(f,'w').write(f"<html><head><meta charset='utf-8'><style>{faces}html,body{{margin:0;background:transparent}}div{{font-family:I;font-weight:{weight};font-size:{size}px;letter-spacing:{ls}em;color:{color};white-space:nowrap;line-height:1.3;padding:20px;display:inline-block}}</style></head><body><div>{txt}</div></body></html>")
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=b.new_page(viewport={'width':2400,'height':int(size*2+80)}); pg.goto('file://'+f); pg.wait_for_timeout(250)
        o=f'/tmp/_t_{os.getpid()}.png'; pg.screenshot(path=o,omit_background=True); b.close()
    im=Image.open(o).convert('RGBA'); return im.crop(im.getbbox())
def _mask_texto(im,box,thr=40):
    a=np.asarray(im).astype(float); x0,y0,x1,y1=box; R=a[y0:y1,x0:x1]; l=lum(R)
    edge=np.concatenate([l[0],l[-1],l[:,0],l[:,-1]]); bg=np.median(edge)
    m=np.abs(l-bg)>thr; return m, R
def trocar_texto(im, box, velho, novo, weight=700, cor=None, ls=0, thr=40, metodo='inpaint'):
    """Apaga o texto que está na caixa e escreve o novo no mesmo lugar, mesmo tamanho (pela largura do texto velho)."""
    import cv2
    m,R=_mask_texto(im,box,thr); ys,xs=np.where(m)
    x0,y0=box[0],box[1]; tb=(x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1)
    if cor is None:
        px=R[m]; l=lum(px); sel=px[l>=np.percentile(l,80)] if l.mean()>lum(np.median(R.reshape(-1,3),0)[None])[0] else px[l<=np.percentile(l,20)]
        cor='rgb(%d,%d,%d)'%tuple(np.median(sel,0).astype(int))
    ref=render_txt(velho,100,weight,cor,ls); s=100*(tb[2]-tb[0])/ref.width
    # apaga
    a=np.asarray(im).copy(); M=np.zeros(a.shape[:2],np.uint8)
    M[tb[1]-6:tb[3]+6,tb[0]-6:tb[2]+6]=255
    if metodo=='coons': im=coons(im,tb[0]-8,tb[1]-8,tb[2]+8,tb[3]+8)
    else: im=Image.fromarray(cv2.inpaint(a,M,9,cv2.INPAINT_TELEA))
    nv=render_txt(novo,s,weight,cor,ls)
    # alinhar topo: o topo do glifo maiúsculo/número do novo com o do velho
    rv=render_txt(velho,s,weight,cor,ls)
    dy=0
    im=im.convert('RGBA'); im.alpha_composite(nv,(tb[0],tb[1]+dy)); return im.convert('RGB'), tb, s

def recorte_tela(nome, box, largura, rad=44, borda=(255,255,255,46)):
    """Pedaço real da tela (box nas coordenadas da captura 1179x2556), escalado e com cantos arredondados."""
    t=Image.open(f'{T}/{nome}').convert('RGB').crop(box)
    h=int(t.height*largura/t.width); t=t.resize((largura,h),Image.LANCZOS)
    S=4; m=Image.new('L',(largura*S,h*S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,largura*S-1,h*S-1),radius=rad*S,fill=255)
    m=m.resize((largura,h),Image.LANCZOS)
    out=Image.new('RGBA',(largura,h),(0,0,0,0)); out.paste(t,(0,0),m)
    if borda:
        bl=Image.new('L',(largura*S,h*S),0); ImageDraw.Draw(bl).rounded_rectangle((0,0,largura*S-1,h*S-1),radius=rad*S,outline=255,width=3*S)
        bl=bl.resize((largura,h),Image.LANCZOS); ov=Image.new('RGBA',(largura,h),borda[:3]+(0,)); ov.putalpha(bl.point(lambda v:v*borda[3]//255))
        out.alpha_composite(ov)
    return out
def sombra(im, peca, pos, blur=30, alpha=90):
    im=im.convert('RGBA'); a=peca.split()[3]
    sh=Image.new('RGBA',im.size,(0,0,0,0)); s=Image.new('RGBA',peca.size,(4,12,40,alpha)); s.putalpha(a.point(lambda v:v*alpha//255))
    sh.paste(s,(pos[0],pos[1]+14),s); sh=sh.filter(ImageFilter.GaussianBlur(blur)); im.alpha_composite(sh); im.alpha_composite(peca,pos); return im.convert('RGB')

def traco_livre(im, box):
    """Traço embaixo da linha, respeitando o espaço livre até o texto de baixo."""
    x0,y0,x1,y1=box; h=y1-y0
    a=np.asarray(im).astype(float); l=lum(a)
    col=l[y1+2:y1+int(h*1.6), x0:x1]
    bg=np.median(l[y1+2:y1+int(h*1.6), max(0,x0-40):x0]) if x0>40 else np.median(col)
    tem=(np.abs(col-bg)>45).any(1)
    gap=int(np.argmax(tem)) if tem.any() else int(h*1.6)
    # o "y1" detectado pode incluir descendentes; o traço fica no meio do vão livre
    esp=max(6,min(int(h*0.16),int(gap*0.34)))
    if gap<16: return im
    yb=y1+2+max(1,(gap-esp)//2)-int(h*0.06)
    return traco(im,(x0,y0,x1,y0+h),esp=esp) if False else _traco_em(im,x0,x1,yb,esp,h)
def _traco_em(im,x0,x1,ymid,esp,h,cor=(201,240,61)):
    w=x1-x0; xa=x0-int(w*0.02); xb=x1+int(w*0.02); amp=max(4,min(int(h*0.18),esp*2))
    S=4; W_=(xb-xa+2*esp)*S; H_=(amp+2*esp)*S
    lay=Image.new('L',(W_,H_),0); d=ImageDraw.Draw(lay); pts=[]
    for t in np.linspace(0,1,140):
        p=[(0,0.9),(0.25,0.15),(0.6,0.0),(1,0.55)]
        x=sum(c*q[0] for c,q in zip([(1-t)**3,3*(1-t)**2*t,3*(1-t)*t**2,t**3],p))
        y=sum(c*q[1] for c,q in zip([(1-t)**3,3*(1-t)**2*t,3*(1-t)*t**2,t**3],p))
        pts.append(((esp+x*(xb-xa))*S,(esp+y*amp)*S))
    d.line(pts,fill=255,width=esp*S,joint='curve')
    for p in (pts[0],pts[-1]): d.ellipse((p[0]-esp*S/2,p[1]-esp*S/2,p[0]+esp*S/2,p[1]+esp*S/2),fill=255)
    lay=lay.resize((W_//S,H_//S),Image.LANCZOS)
    im=im.copy(); im.paste(Image.new('RGB',lay.size,cor),(xa-esp,ymid-esp-amp//2),lay); return im
