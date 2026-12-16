import numpy as np, subprocess, sys
sys.path.insert(0,'.')
SR=16000
def ld(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def env(a):
    h=160; n=len(a)//h; e=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1)); return np.log(e+1e-4)
nar=env(ld("voz/narr.wav"))  # 100 fps
INI=[0.0,6.69,15.08,27.01,34.38,42.27,49.24,55.31]
exec(open("montar_ep2.py",encoding="utf8").read().split("def base")[0].split("SEG =")[1].join(["SEG =",""])) if False else None
src=open("montar_ep2.py",encoding="utf8").read(); i=src.index("SEG = {"); j=src.index("}\n",i)+1; SEG=eval(src[i+6:j])
for c in range(1,8):
    cl=env(ld(f"raw/s{c}.mp4"))
    # build mapping narr-local time -> clip time from SEG
    m=[]; t=0
    for s in SEG[c]:
        if s[0]=="rev": a,b=s[1],s[2]; d=b-a; m.append((t,t+d,None)); t+=d; continue
        a,b,v=s; d=(b-a)/v; m.append((t,t+d,(a,v))); t+=d
    out=[]
    for w0 in np.arange(0,INI[c]-INI[c-1]-0.8,0.5):
        seg=next((x for x in m if x[0]<=w0<x[1]),None)
        if not seg or seg[2] is None: continue
        exp=seg[2][0]+(w0-seg[0])*seg[2][1]
        q=nar[int((INI[c-1]+w0)*100):int((INI[c-1]+w0+0.8)*100)]
        if q.std()<0.3: continue
        best=None
        for lag in range(-40,41):
            k=int(exp*100)+lag
            if k<0 or k+len(q)>len(cl): continue
            r=np.corrcoef(q,cl[k:k+len(q)])[0,1]
            if best is None or r>best[0]: best=(r,lag)
        if best: out.append(f"{w0:.1f}:{best[1]*10:+d}ms({best[0]:.2f})")
    print("s%d"%c," ".join(out))
