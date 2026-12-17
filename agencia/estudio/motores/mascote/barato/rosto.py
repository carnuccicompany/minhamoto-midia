# acha o rosto (verde) em cada quadro das cenas e guarda recortes
import subprocess,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import label
W,H=720,1280
def le(f):
    p=subprocess.run(["ffmpeg","-v","error","-i",f,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,H,W,3)
def rosto(im):
    a=im[::2,::2].astype(np.int16); r,g,b=a[...,0],a[...,1],a[...,2]
    m=(g>110)&(b<g*.55)&(r>g*.55)&(r<g*1.02); m[450:]=0
    l,n=label(m); s=np.bincount(l.ravel()); s[0]=0; k=s.argmax(); y,x=np.nonzero(l==k)
    return x.min()*2,y.min()*2,x.max()*2,y.max()*2,s[k]
if __name__=='__main__':
    T=[]
    for s in range(1,8):
        v=le(f'cenas/s{s}.mp4'); R=np.array([rosto(i) for i in v]); np.save(f'r{s}.npy',R)
        print(s,len(v),'larg',np.percentile(R[:,2]-R[:,0],[5,50,95]),'alt',np.percentile(R[:,3]-R[:,1],[5,50,95]),'cx',np.percentile((R[:,0]+R[:,2])/2,[5,50,95]))
        for i in np.linspace(0,len(v)-1,12).astype(int):
            x0,y0,x1,y1,_=R[i]; c=Image.fromarray(v[i]).crop((x0-15,y0-15,x1+15,y1+45)).resize((200,240)); ImageDraw.Draw(c).text((4,4),f's{s} {i}',fill='white'); T.append(c)
    S=Image.new('RGB',(2400,7*240))
    for i,t in enumerate(T): S.paste(t,(i%12*200,i//12*240))
    S.save('rostos.png')
