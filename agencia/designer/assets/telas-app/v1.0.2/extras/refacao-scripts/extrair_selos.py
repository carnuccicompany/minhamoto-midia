# Recorta o selo da marca (card 1 do carrossel original) com fundo transparente
import cv2, numpy as np, sys
from PIL import Image
OUT='/home/claude/refazer/final/_scripts/marcas_assets'
for cid in sys.argv[1:]:
    im=np.array(Image.open(f'/tmp/mmm/carrosseis/{cid}/01.jpg').convert('RGB'))
    x0,y0,x1,y1=260,470,820,1030
    c=im[y0:y1,x0:x1].astype(int)
    r,g,b=c[...,0],c[...,1],c[...,2]
    lum=(r+g+b)/3
    # selo = branco/claro (miolo do selo é claro)
    claro=(lum>200).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(claro)
    k=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
    m=(lab==k).astype(np.uint8)*255
    # preencher buracos (logo dentro do selo)
    cnts,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cnt=max(cnts,key=cv2.contourArea)
    full=np.zeros_like(m); cv2.drawContours(full,[cnt],-1,255,-1)
    full=cv2.GaussianBlur(full,(5,5),0)
    x,y,w,h=cv2.boundingRect(cnt)
    rgba=np.dstack([c.astype(np.uint8),full])[y:y+h,x:x+w]
    Image.fromarray(rgba,'RGBA').save(f'{OUT}/{cid}.png'); print(cid,w,h)
