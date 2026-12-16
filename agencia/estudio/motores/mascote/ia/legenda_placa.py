"""Legenda oficial do Papo de Garagem (Placa): relevo de placa, palavra-chave limão, "o" vira porca que entra girando.
Uso: legenda_placa.py teste | final"""
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import montar_papo_ia as M
F32=np.float32; W,H,T0,FPS=M.W,M.H,M.T0,M.FPS
Y0,Y1=1200,1720; RH=Y1-Y0
LIM,BR,AZ=M.LIMAO,(248,250,253),M.CLARO
TAM=dict(risco=68,neon=68,placa=70); PESO=dict(risco=700,neon=600,placa=700)
# uma palavra-chave por frase (fica verde-limão quando é falada e continua até a frase sair)
CHAVES=["barbeiro","mesmo","óleo","Clássico","diferente","esportivo","Anota","quilômetro","tempo","primeiro","boa","","mostra","troca","chute","hora","avisa","Confia","guardado","paguei","documentos","Tudo","custa","vinte conto","lanche","fácil","ama","moscando","bravinho","roda","empurra","fora"]
assert len(CHAVES)==len(M.BLOCOS)
for _i,_b in enumerate(M.BLOCOS):
    _n=0
    for _j,_w in enumerate(_b):
        if _w=="/" or _w[0][0]=="~": continue
        _t=_w[0].lstrip("*"); _k=_t.strip(".,!?:") in CHAVES[_i].split(); _n+=_k; _b[_j]=(("*" if _k else "")+_t,)+tuple(_w[1:])
    assert _n==len(CHAVES[_i].split()),(_i,CHAVES[_i])
FOLGA=7
def larg(t,f): return f.getlength(t)
def prep(est):
    tam,S=TAM[est],2; f=M.fonte(PESO[est],tam*S); esp=tam*.27; out=[]
    for bl in M.BLOCOS:
        ls=[[]]
        for w in bl:
            if w=="/": ls.append([])
            else: ls[-1].append(w)
        lh=tam*1.24; base0=M.YC-lh*(len(ls)-1)/2+tam*.33; ps=[]
        for i,l in enumerate(ls):
            ws=[larg(w[0].strip("*~"),f)/S+(FOLGA if w[0][0]=="*" and "o" in w[0] else 0) for w in l]; tot=sum(ws)+esp*(len(l)-1); x=540-tot/2
            assert tot<=900,(est,l,tot)
            for (t,a,b),wd in zip(l,ws):
                ps.append(dict(t=t.strip("*~"),imp=t[0]=="*",az=t[0]=="~",a=a,b=b,x=x,y=base0+i*lh,w=wd)); x+=wd+esp
        out.append(dict(p=ps,a=ps[0]["a"],b=ps[-1]["b"]))
    for i,b in enumerate(out): b["fim"]=min(out[i+1]["a"]-.06,b["b"]+.9) if i+1<len(out) else b["b"]+.25
    for b in out:
        for p in b["p"]: glifo(p,est,tam,S,f)
    return out
PAD=40
def glifo(p,est,tam,S,f):
    w,h=int(p["w"])+2*PAD,int(tam*1.5)+2*PAD; m=Image.new("L",(w*S,h*S)); d=ImageDraw.Draw(m); by=(PAD+tam*1.05)*S; t=p["t"]; p["porca"]=None
    k=t.rfind("o") if (est=="placa" and p["imp"]) else -1
    if k>=0:
        d.text((PAD*S,by),t[:k],font=f,fill=255,anchor="ls"); x1=PAD*S+larg(t[:k],f); x2=PAD*S+larg(t[:k+1],f)+FOLGA*S
        d.text((x2,by),t[k+1:],font=f,fill=255,anchor="ls"); p["porca"]=((x1+x2)/2/S,(by/S)-tam*.272)
    else: d.text((PAD*S,by),t,font=f,fill=255,anchor="ls")
    p["m"]=m.resize((w,h),Image.LANCZOS); p["by"]=PAD+tam*1.05
def blur(m,r): return m.filter(ImageFilter.GaussianBlur(r))
def cola(R,m,x,y,cor,al):
    a=np.asarray(m,F32)/255*al; x,y=round(x),round(y)-Y0; h,w=a.shape
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,RH)
    if x0>=x1 or y0>=y1 or al<=0: return
    A=a[y0-y:y1-y,x0-x:x1-x,None]; C=np.asarray(cor,F32)
    if C.ndim==3: C=C[y0-y:y1-y]
    R[y0:y1,x0:x1]=R[y0:y1,x0:x1]*(1-A)+C*A
def sombra(R,m,x,y,al):
    cola(R,m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2)),x,y+1,(4,12,34),.75*al)
    cola(R,blur(m.filter(ImageFilter.MaxFilter(5)),9),x,y+5,(2,8,24),.85*al)
def traco(wd,u,tam):
    """pincelada: engrossa no meio e afina na ponta, com leve curva"""
    S=3; w,h=int(wd)+40,34; m=Image.new("L",(w*S,h*S)); d=ImageDraw.Draw(m); n=400
    for i in range(int(n*u)+1):
        q=i/n; x=14+(w-28)*q; y=17-5*math.sin(q*math.pi*.95)+3*q; r=.9+3.9*math.sin(math.pi*q**.62)**.8
        d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=255)
    return m.resize((w,h),Image.LANCZOS)
def _hex(c,r,ang): return [(c+r*math.cos(ang+i*math.pi/3),c+r*math.sin(ang+i*math.pi/3)) for i in range(6)]
def porca(R,cx,cy,tam,ang,al):
    S=4; r=tam*.345; n=int(r*2+20); c=n*S/2; rs=r*S
    def mk(*ops):
        m=Image.new("L",(n*S,n*S)); d=ImageDraw.Draw(m)
        for k,q,v in ops:
            if k=="h": d.polygon(_hex(c,q*rs,ang),fill=v)
            else: d.ellipse((c-q*rs,c-q*rs,c+q*rs,c+q*rs),fill=v)
        return m.resize((n,n),Image.LANCZOS)
    x,y=cx-n/2,cy-n/2; corpo=mk(("h",1,255),("c",.45,0))
    cola(R,mk(("h",1.13,255)),x,y+2,(6,16,40),.8*al)                 # contorno que separa das letras
    for k in range(5,0,-1): cola(R,corpo,x,y+k,(78,104,16),al)
    cola(R,corpo,x,y,(188,228,44),al)                                # faces da porca
    cola(R,mk(("c",.83,255),("c",.45,0)),x,y,(226,255,112),al)       # chanfro redondo mais claro
    cola(R,mk(("c",.56,255),("c",.45,0)),x,y,(120,156,26),al)        # borda da rosca
def legenda(fr,tn,est,LEG):
    b=next((b for b in LEG if b["a"]-.08<=tn<b["fim"]+.06),None)
    if b is None: return fr
    tam=TAM[est]; R=fr[Y0:Y1].astype(F32); sai=1-M.es((tn-b["fim"])/.06) if tn>b["fim"] else 1.
    itens=[]
    for p in b["p"]:
        u=(tn-p["a"]+.04)/.16; itens.append((p,u,p["x"]-PAD,p["y"]-p["by"]))
    if est=="risco":
        for p,u,x,y in itens:
            if u>0: sombra(R,p["m"],x,y+16*(1-M.eo(u)),M.eo(u)*sai)
        for p,u,x,y in itens:
            if p["imp"]:
                v=M.eo((tn-p["a"]-.08)/.28)
                if v>0: t=traco(p["w"],v,tam); cola(R,t,p["x"]-20,p["y"]+tam*.15-4,(4,12,34),.5*sai); cola(R,t,p["x"]-20,p["y"]+tam*.15-7,LIM,sai)
        for p,u,x,y in itens:
            if u>0: cola(R,p["m"],x,y+16*(1-M.eo(u)),AZ if p["az"] else BR,M.eo(u)*sai)
    elif est=="neon":
        ent=M.es((tn-b["a"]+.08)/.10)*sai
        for p,u,x,y in itens: sombra(R,p["m"],x,y,ent)
        for p,u,x,y in itens:
            cola(R,p["m"],x,y,(104,124,168),ent)               # letreiro apagado
            q=tn-p["a"]+.03
            if q>0:
                on=.95 if q<.035 else (.35 if q<.07 else 1.)   # piscada de neon ao acender
                cor=LIM if p["imp"] else (AZ if p["az"] else BR); gl=LIM if p["imp"] else (45,125,255)
                forte=1+.5*max(0,1-q/.35); g=blur(p["m"].filter(ImageFilter.MaxFilter(3)),11)
                gg=np.asarray(g,F32)/255*(.5 if p["imp"] else .85)*forte*on*sai; gx,gy=round(x),round(y)-Y0; h,w=gg.shape
                x0,y0,x1,y1=max(gx,0),max(gy,0),min(gx+w,W),min(gy+h,RH)
                R[y0:y1,x0:x1]+=gg[y0-gy:y1-gy,x0-gx:x1-gx,None]*np.array(gl,F32)
                cola(R,p["m"],x,y,cor,on*sai)
    else:
        for p,u,x,y in itens:
            if u<=0: continue
            al=min(1,u*2)*sai; dy=-14*(1-M.back(u,2.2)); m=p["m"]; sombra(R,m,x,y+dy+4,al)
            for k in range(5,0,-1): cola(R,m,x,y+dy+k,(74,98,18) if p["imp"] else (30,62,138) if not p["az"] else (16,66,140),al)
            h=m.height; g=np.clip((np.arange(h)-(p["by"]-tam*.74))/(tam*.74),0,1)[:,None,None]
            top,bot=((220,255,96),(182,224,42)) if p["imp"] else ((255,255,255),(190,206,234)) if not p["az"] else ((128,194,255),(62,148,245))
            cola(R,m,x,y+dy,np.array(top,F32)*(1-g)+np.array(bot,F32)*g,al)
            if p["porca"]:
                porca(R,x+p["porca"][0],y+dy+p["porca"][1],tam,math.pi/6+(1-M.eo((tn-p["a"])/.45))*math.pi*1.5,al)
    o=fr.copy(); o[Y0:Y1]=np.clip(R+.5,0,255).astype(np.uint8); return o
def main(modo):
    L=prep("placa"); M.prepara=lambda: L; M.legenda=lambda fr,tn: legenda(fr,tn,"placa",L)
    if modo=="teste":
        dec=subprocess.Popen(["ffmpeg","-nostdin","-v","quiet","-i","tmp/base.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
        qs=[.60,.67,.74,.80,.87,.94,1.0,1.1, 6.4,10.4,13.9,36.95,42.9,44.8,28.5,33.0]; th=[]
        for i in range(round(46*FPS)):
            raw=dec.stdout.read(720*1280*3); tn=i/FPS-T0
            if any(abs(tn-q)<=.5/FPS+1e-6 for q in qs) and (not th or tn-ult>.05):
                ult=tn; o=legenda(M.celular(M.camera(np.frombuffer(raw,np.uint8).reshape(1280,720,3),tn),tn),tn,"placa",L); th.append(Image.fromarray(o))
        dec.stdout.close(); dec.kill()
        S=Image.new("RGB",(2400,4*250))
        for k,im in enumerate(th[:16]): S.paste(im.crop((140,1260,940,1590)).resize((600,248)),((k%4)*600,(k//4)*250))
        S.save("tmp/placa_teste.png"); th[3].crop((300,1280,900,1600)).resize((1200,640)).save("tmp/placa_zoom.png"); return
    a="tmp/Papo de Garagem 01 v4 - com musica.mp4"; b="tmp/Papo de Garagem 01 v4 - sem musica.mp4"
    M.main(a,"musica/trilha.wav"); M.som("tmp/som_v4.wav")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",a,"-i","tmp/som_v4.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",b],check=True)
if __name__=="__main__": main(sys.argv[1])
