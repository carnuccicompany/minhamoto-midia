import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import label
f,out,t0,t1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
W,H=720,1280;fps=8
p=subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-to",str(t1),"-i",f,"-vf",f"fps={fps}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
fr=np.frombuffer(p,np.uint8).reshape(-1,H,W,3)
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-to",str(t1),"-i",f,"-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout,np.float32)
tiles=[]
for i,im in enumerate(fr):
    a=im.astype(np.int16); r,g,b=a[...,0],a[...,1],a[...,2]
    lime=(g>150)&(r>110)&(b<110)&(g>r); lime[800:]=False
    lab,n=label(lime[::2,::2]); sz=np.bincount(lab.ravel());sz[0]=0;k=sz.argmax()
    ys,xs=np.nonzero(lab==k); cy,cx=int(np.median(ys))*2,int(np.median(xs))*2
    c=Image.fromarray(im).crop((cx-110,cy-40,cx+110,cy+150)).resize((165,143))
    d=ImageDraw.Draw(c); s=int(i/fps*8000); e=np.sqrt(np.mean(x[s:s+1000]**2)) if s<len(x) else 0
    d.rectangle((0,135,int(min(1,e*8)*165),143),fill=(255,60,60)); d.text((3,3),f"{t0+i/fps:.2f}",fill=(255,255,255))
    tiles.append(c)
cols=8;rows=(len(tiles)+cols-1)//cols
S=Image.new("RGB",(cols*165,rows*143))
for i,t in enumerate(tiles): S.paste(t,((i%cols)*165,(i//cols)*143))
S.save(out)
