from jkit import *
C='J02'
im=L(C,1); im=recolor_claro(im,(60,300,690,460)); salvar(azul_minhamoto(im),C,1)
im=L(C,2); im=recolor_claro(im,(70,190,1015,305)); im=coons(im,70,545,780,738)
ov=texto('<div style="font-family:I;font-weight:700;font-size:213px;letter-spacing:-9px;line-height:1;color:#fff;white-space:nowrap">29.800</div>',760,240)
bb=ov.getbbox(); im=im.convert('RGBA'); im.alpha_composite(ov.crop(bb),(89,563)); im=im.convert('RGB')
d=ImageDraw.Draw(im); d.rounded_rectangle((88,955,350,961),radius=3,fill=(201,240,61)); d.ellipse((339,947,361,969),fill=(214,246,110)); salvar(azul_minhamoto(im),C,2)
im=L(C,3); im,bb=tela(im,'der-j/fixo-j02-saude.png'); uso(C,3,'02-saude','rolagem y=590 fixa: odômetro, 89% e Sistemas (Motor/Freios)'); salvar(acabamento(im,[pad(bb)]),C,3)
im=L(C,4); im,bb=tela(im,'r4-lista-acompanhar.png'); uso(C,4,'r4-lista-acompanhar'); im=recolor_claro(im,(70,495,525,590)); salvar(azul_minhamoto(im),C,4)
im=L(C,5); im,bb=tela(im,'fixo-fa-21-item-atrasado.png'); uso(C,5,'21-item-atrasado','folha, fundo sem cor'); im=recolor_claro(im,(90,220,995,318)); salvar(azul_minhamoto(im),C,5)
