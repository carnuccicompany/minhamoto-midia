# S02 = piloto aprovado (edit/s02.py), só gravando em final/S02.
from sgkit import *
sx,sy=1086/1080,1448/1350
def B(x0,y0,x1,y1): return (int(x0*sx),int(y0*sy),int(x1*sx),int(y1*sy))
acc={1:(80,268,640,362),2:(80,264,630,356),3:(80,254,650,352),4:(80,268,760,362)}
for n in range(1,5):
    im=load('S02',n)
    if n==3:
        im=warp_screen(im,'der-sg/manut-tempo-limpo.png',[(607,268),(970,262),(962,1084),(592,1080)],rad=45)
        im=texto(im,(88,430,590,612),'<div style="font-family:I;font-weight:400;font-size:38px;letter-spacing:0.3px;line-height:42.5px;color:rgba(255,255,255,.94)">No app MinhaMoto,<br>veja a parte Por tempo<br>e registre quando os<br>serviços foram feitos.</div>',(95,436),(520,190))
    im=recolor_claro(im,B(*acc[n]),traco=30)
    im=recolor(im,B(80,360,175,400))
    im=recolor(im,B(85,1272,350,1306))
    im=azul_minhamoto(im); save(im,'S02',n)
