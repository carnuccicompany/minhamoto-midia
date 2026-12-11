from jkit import *
from jkit import _mask_texto
C='J04'
KM=deriv('03-manutencao.png',1700,'j04-manut-por-km.png')
S={3:('r4-lista-acompanhar.png','r4-lista-acompanhar','inteira (Lista para revisão: só acompanhar)'),4:('fixo-q-item-linha-lt.png','q-item-linha','inteira'),6:('13-conheca-moto.png','13-conheca-moto','inteira')}
for n in (1,2,3,4,6):
    im=L(C,n); ex=[]
    if n in S: im,bb=tela(im,S[n][0]); ex=[pad(bb)]; uso(C,n,S[n][1],S[n][2])
    salvar(acabamento(im,ex,logo=(n==6)),C,n)
im=L(C,5)
lab_box=(300,1140,780,1205)
m,R=_mask_texto(im,lab_box,25); cor_lab=np.median(R[m][lum(R[m])<np.percentile(lum(R[m]),25)],0).astype(int)
im=coons(im,60,455,1020,1215)
pc=recorte_tela('32-chegando-a-hora.png',(50,704,1130,1606),912,rad=46); uso(C,5,'32-chegando-a-hora','recorte do card Chegando a hora')
im=sombra(im,pc,(84,458))
lab=render_txt('Exemplo no MinhaMoto',33,600,'rgb(%d,%d,%d)'%tuple(cor_lab))
im=im.convert('RGBA'); im.alpha_composite(lab,((1080-lab.width)//2,458+pc.height+40)); im=im.convert('RGB')
salvar(acabamento(im,[(60,440,1020,1350)]),C,5)
