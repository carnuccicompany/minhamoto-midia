# alinha o rosto de todos os quadros de frente num molde unico e guarda a boca + som
import numpy as np, subprocess, sys
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
from rosto import le
CW,CH=200,220
def som(f):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
def mel(x,n,fps=24,nm=26,win=640):
    f=np.linspace(0,8000,win//2+1); m=np.linspace(0,2595*np.log10(1+7600/700),nm+2); h=700*(10**(m/2595)-1)
    B=np.array([np.clip(np.minimum((f-h[i])/(h[i+1]-h[i]),(h[i+2]-f)/(h[i+2]-h[i+1])),0,None) for i in range(nm)])
    x=np.pad(x,(win,win*4)); o=[]
    for i in range(n*2):
        c=int(i/(2*fps)*16000)+win; s=x[c-win//2:c+win//2]
        if len(s)<win: s=np.pad(s,(0,win-len(s)))
        o.append(np.log(B@np.abs(np.fft.rfft(s*np.hanning(win)))**2+1e-5))
    o=np.array(o); e=o.mean(1); from scipy.fft import dct
    c=dct(o,axis=1,norm='ortho')[:,:13]; return c.reshape(n,2,13)
def amostra(im,A,w=CW,h=CH):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=A[0]*xx+A[1]*yy+A[2]; Y=A[3]*xx+A[4]*yy+A[5]
    if im.ndim==2: return map_coordinates(im,[Y,X],order=1,mode='nearest')
    return np.stack([map_coordinates(im[...,k].astype(np.float32),[Y,X],order=1,mode='nearest') for k in range(3)],-1)
def cinza(im): return gaussian_filter(im.astype(np.float32)@np.array([.3,.6,.1],np.float32),1.2)
yy,xx=np.mgrid[0:CH,0:CW]
def lk(g,T,A,M,it=25):
    gy,gx=np.gradient(T); P=np.stack([gx*xx,gx*yy,gx,gy*xx,gy*yy,gy],-1); w=M[...,None]
    Hi=np.linalg.inv((P*w).reshape(-1,6).T@P.reshape(-1,6)+np.diag([1e2,1e2,1e-2,1e2,1e2,1e-2]))
    for _ in range(it):
        I=amostra(g,A); s=(M*I).sum()/M.sum()-(M*T).sum()/M.sum(); E=(I-s-T)*M
        d=Hi@(P.reshape(-1,6).T@E.ravel())
        # composicao inversa
        D=np.array([[1+d[0],d[1],d[2]],[d[3],1+d[4],d[5]],[0,0,1]]); Q=np.array([[A[0],A[1],A[2]],[A[3],A[4],A[5]],[0,0,1]])@np.linalg.inv(D)
        A=Q[:2].ravel()
        if np.abs(d[[2,5]]).max()<.01: break
    I=amostra(g,A); s=((I-T)*M).sum()/M.sum(); return A,np.sqrt((((I-s-T)**2)*M).sum()/M.sum())
def ini(r):
    x0,y0,x1,y1=r[:4]; e=(x1-x0)/170.; return np.array([e,0,x0-15*e,0,e,y0-15*e])
# mascara de alinhamento: nariz, bochechas de cima, protetor do queixo; sem olhos nem boca
M=np.zeros((CH,CW),np.float32); M[92:122,70:130]=2; M[168:212,25:175]=1; M[95:120,20:180]=np.maximum(M[95:120,20:180],.5)
M=gaussian_filter(M,3)
FX={1:[(8,72),(148,169)],2:[(108,217)],3:[(40,66),(148,200)],4:[(146,193)],5:[(134,150),(162,193)],6:[(2,72)],7:[(38,169)]}
if __name__=='__main__':
    V={s:le(f'cenas/s{s}.mp4') for s in FX}; R={s:np.load(f'r{s}.npy') for s in FX}
    A0=ini(R[7][91]); T=cinza(amostra(V[7][91],A0))
    P,AA,ID,ER,AU=[],[],[],[],[]
    for s in FX:
        mf=mel(som(f'cenas/s{s}.mp4'),len(V[s]))
        for a,b in FX[s]:
            for i in range(a,min(b,len(V[s]))):
                g=cinza(V[s][i]); A,e=lk(g,T,ini(R[s][i]),M)
                P.append(amostra(V[s][i],A).astype(np.uint8)); AA.append(A); ID.append((s,i)); ER.append(e); AU.append(mf[i])
        print(s,len(P),np.percentile(ER,[5,50,95]),flush=True)
    np.savez('banco.npz',P=P,A=AA,ID=ID,ER=ER,AU=AU)
    S=Image.new('RGB',(12*200,6*220))
    for j,k in enumerate(np.linspace(0,len(P)-1,72).astype(int)): S.paste(Image.fromarray(P[k]),(j%12*200,j//12*220))
    S.save('banco.png')
