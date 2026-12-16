import sys,subprocess,numpy as np,scipy.io.wavfile as w
src,dst,maxp=sys.argv[1],sys.argv[2],float(sys.argv[3])
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32)
sr=48000;h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)])
db=20*np.log10(e+1e-9);sil=db<-42
out=[];i=0;n=len(sil);mapa=[]
segs=[];j=0
while j<n:
  k=j
  while k<n and sil[k]==sil[j]: k+=1
  segs.append((sil[j],j,k)); j=k
t_out=0
for s,a,b in segs:
  A,B=a*h,b*h
  if s and (b-a)*h/sr>maxp:
    keep=int(maxp*sr); half=keep//2
    out.append(x[A:A+half]); out.append(x[B-(keep-half):B])
    mapa.append((A/sr,B/sr,t_out,t_out+keep/sr)); t_out+=keep/sr
  else:
    out.append(x[A:B]); mapa.append((A/sr,B/sr,t_out,t_out+(B-A)/sr)); t_out+=(B-A)/sr
y=np.concatenate(out); w.write(dst,sr,(y*32767).clip(-32768,32767).astype(np.int16)); print(round(len(x)/sr,2),'->',round(len(y)/sr,2))
