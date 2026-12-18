# uso: fala2.py cena ini audio "texto certo" saida
import sys,os,re,subprocess,unicodedata,numpy as np
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ)
s,a,aud,txt,out=int(sys.argv[1]),int(sys.argv[2]),os.path.abspath(sys.argv[3]),sys.argv[4],os.path.abspath(sys.argv[5])
os.chdir(AQ)
if not os.path.exists('banco.npz'): subprocess.run([sys.executable,'banco.py'],check=True)  # gera o banco na primeira vez (~10 min)
from PIL import Image
from banco import *
LISO=os.environ.get('LISO','1')=='1'  # padrão desde 18/12: rosto liso
if LISO: from liso import liso
if LISO and not os.path.exists('banco_liso.npz'):  # gera o banco de bocas liso na primeira vez
    _Z=dict(np.load('banco.npz')); _Z['P']=np.array([liso(q) for q in _Z['P']]); np.savez('banco_liso.npz',**_Z)
if LISO: os.environ.setdefault('BANCO','banco_liso.npz')
Z=np.load(os.environ.get('BANCO','banco.npz')); ok=Z['ER']<27; P=Z['P'][ok].astype(np.float32); ID=Z['ID'][ok]; AU=Z['AU'][ok]; N=len(P)
# forma de cada boca do banco
lim=(P[...,1]>105)&(P[...,2]<P[...,1]*.62)&(P[...,0]>P[...,1]*.55)
area=lim.mean(0)>.25; area[:112]=0; area[180:]=0; area[:,:45]=0; area[:,155:]=0
mb=~lim&area; AR=mb.sum((1,2)).astype(float); col=mb.any(1); LG=np.array([np.ptp(np.nonzero(c)[0]) if c.any() else 0 for c in col]).astype(float)
dente=((P.min(-1)>115)&area).sum((1,2)).astype(float)
AR/=np.percentile(AR,95); LG/=np.percentile(LG,95); dente/=np.percentile(dente,95)
# alvo por letra: (abertura, largura)
V_={'a':(.95,.95),'e':(.55,.8),'i':(.35,.85),'o':(.38,.32),'u':(.2,.25),'M':(0.02,.5),'F':(.12,.55),'L':(.3,.65),'S':(.25,.75),'K':(.35,.6),'_':(.06,.75)}
def letras(p):
    p=p.lower().replace('qu','k').replace('ão','au').replace('lh','l').replace('nh','n').replace('ch','s'); p=unicodedata.normalize('NFD',p); r=[]
    for c in p:
        if c in 'aeiou': r.append((c,2.))
        elif c in 'mbp': r.append(('M',1.2))
        elif c in 'fv': r.append(('F',1.1))
        elif c in 'tdnlr': r.append(('L',.8))
        elif c in 'szxcj': r.append(('S',1.))
        elif c in 'gkq': r.append(('K',.8))
    if len(r)>1 and r[-1][0]=='o': r[-1]=('u',1.4)
    if len(r)>1 and r[-1][0]=='e': r[-1]=('i',1.4)
    return r or [('L',1.)]
o=subprocess.run([sys.executable,'-X','utf8','-W','ignore',os.path.join(AQ,'ouvir.py'),aud],capture_output=True,text=True,encoding='utf-8').stdout
W_=[(float(x),float(y)) for x,y in re.findall(r'\[([\d.]+)-([\d.]+)\]',o)]; ps=re.findall(r'[\wÀ-ÿ]+',txt); assert len(W_)==len(ps),(len(W_),len(ps),o)
x=som(aud); n=min(int(np.ceil((W_[-1][1]+.45)*24)),int(len(x)/16000*24)); 
ren=lambda t:np.sqrt(np.mean(x[max(0,int((t-.03)*16000)):int((t+.03)*16000)+1]**2)+1e-9)
pk=np.percentile([ren(i/48) for i in range(n*2)],95); lab=['_']*n; alvo=np.zeros((n,2))
fino=['_']*(n*4)
for (t0,t1),p in zip(W_,ps):
    l=letras(p); tt=np.cumsum([0]+[q for _,q in l]); tt=t0+(t1-t0)*tt/tt[-1]
    for (c,_),u,v in zip(l,tt,tt[1:]):
        for k in range(int(u*96),min(n*4,max(int(u*96)+1,int(v*96)))): fino[k]=c
lead=3  # boca adianta ~30 ms
for i in range(n):
    js=[min(n*4-1,max(0,i*4+d+lead)) for d in range(-1,5)]; cs=[fino[j] for j in js]; e=min(1,ren((i+.5)/24)/pk)
    v=[]
    for c in cs:
        ab,lg=V_[c]; 
        if c in 'aeou': ab*=.55+.55*e
        v.append((ab,lg))
    v=np.mean(v,0); 
    if cs.count('M')>=2: v=np.array(V_['M']); 
    alvo[i]=v; lab[i]=max(set(cs),key=cs.count)
E=((AR[None]-alvo[:,:1])/.22)**2+.6*((LG[None]-alvo[:,1:])/.25)**2
fe=np.array([l=='M' for l in lab]); E[fe]+=6*(AR[None]>.16)
mu,sd=AU.mean((0,1)),AU.std((0,1)); F=mel(x,n); E+=.12*((((F-mu)/sd)[:,None]-((AU-mu)/sd)[None])**2).mean((-1,-2))
V=le(f'cenas/s{s}.mp4')[a:a+n]; n=min(n,len(V)); E=E[:n]; R=np.load(f'r{s}.npy')[a:a+n]
A0=ini(np.load('r7.npy')[91]); T=cinza(amostra(le('cenas/s7.mp4')[91],A0))
AB=np.array([lk(cinza(V[i]),T,ini(R[i]),M)[0] for i in range(n)]); AB=np.array([AB[max(0,i-1):i+2].mean(0) for i in range(n)])
can=np.array([amostra(V[i],AB[i]) for i in range(n)])
pose=((P[None][:,:,172:210:4,25:175:6]-can[:,None][:,:,172:210:4,25:175:6])**2).mean((-1,-2,-3)); E+=.8*pose/np.median(pose); rd=np.array([l in 'ou' for l in lab])[:n]; E[rd]+=2.5*np.clip(LG[None]-.5,0,None)/.25
f=P[:,118:176:4,45:155:5].reshape(N,-1)/255; C=((f[:,None]-f[None])**2).mean(-1); Tr=C/np.median(C)*.8+.22
for k in range(N-1):
    if ID[k,0]==ID[k+1,0] and ID[k+1,1]-ID[k,1]==1: Tr[k,k+1]=0
Tr[np.arange(N),np.arange(N)]=.05
c=E[0].copy(); bk=[]
for t in range(1,n): q=c[:,None]+Tr; j=q.argmin(0); bk.append(j); c=q[j,np.arange(N)]+E[t]
k=[c.argmin()]
for j in bk[::-1]: k.append(j[k[-1]])
k=np.array(k[::-1]); print('abertura alvo x obtida',np.corrcoef(alvo[:n,0],AR[k])[0,1].round(2),'largura',np.corrcoef(alvo[:n,1],LG[k])[0,1].round(2),'M fechados',(AR[k][fe[:n]]<.2).mean().round(2),fe[:n].sum())
m=np.zeros((CH,CW),np.float32); m[104:182,27:173]=1; m[:115,76:126]=0; m[((xx-100)/86.)**2+((yy-140)/50.)**2>1]=0; m=gaussian_filter(m,3)
anel=np.zeros((CH,CW),bool); anel[84:104,30:170]=1
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","720x1280","-r","24","-i","-","-i",aud,"-c:v","libx264","-crf","14","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-t",str(n/24),out],stdin=subprocess.PIPE)
Y,X=np.mgrid[0:1280,0:720].astype(np.float32); folha=[]
from PIL import ImageDraw
for t in range(n):
    q=P[k[t]]
    q=np.clip(q+np.median((can[t]-q)[anel],0),0,255)
    A=AB[t]; I=np.linalg.inv(np.array([[A[0],A[1],A[2]],[A[3],A[4],A[5]],[0,0,1]])); u=I[0,0]*X+I[0,1]*Y+I[0,2]; v=I[1,0]*X+I[1,1]*Y+I[1,2]
    al=map_coordinates(m,[v,u],order=1,mode='constant')[...,None]; r=np.stack([map_coordinates(q[...,c_],[v,u],order=1,mode='nearest') for c_ in range(3)],-1)
    fr=V[t]*(1-al)+r*al
    if LISO:  # alisa a pele do próprio quadro (some covinha e pinta), sem trocar olho nem boca
        cl=liso(can[t].astype(np.uint8)).astype(np.float32); dm=gaussian_filter((np.abs(cl-can[t]).max(-1)>1.5).astype(np.float32),2)
        w2=map_coordinates(dm,[v,u],order=1,mode='constant')[...,None]*(1-al); r2=np.stack([map_coordinates(cl[...,c_],[v,u],order=1,mode='nearest') for c_ in range(3)],-1)
        fr=fr*(1-w2)+r2*w2
    fr=np.clip(fr,0,255).astype(np.uint8); p.stdin.write(fr.tobytes())
    if t%2==0: x0,y0,x1,y1=R[t][:4]; z=Image.fromarray(fr).crop((x0-10,y0+20,x1+10,y1+35)).resize((200,170)); ImageDraw.Draw(z).text((5,3),f'{t/24:.2f} {lab[t]}',fill='black'); folha.append(z)
p.stdin.close(); p.wait()
S=Image.new('RGB',(12*200,((len(folha)+11)//12)*170))
for i,z in enumerate(folha): S.paste(z,(i%12*200,i//12*170))
S.save(out[:-4]+'.png')
