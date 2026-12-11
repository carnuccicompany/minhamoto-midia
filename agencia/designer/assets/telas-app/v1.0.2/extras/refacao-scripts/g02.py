# G02 = piloto aprovado (edit/g02.py), com o marca-texto do card 3 trocado pelo traço curvo limão embaixo do km.
from sgkit import *
im=load('G02',1); im=recolor_claro(im,(55,122,915,198)); im=recolor_claro(im,(45,320,975,458),traco=40); im=azul_minhamoto(im); save(im,'G02',1)
im=load('G02',2); im=recolor_claro(im,(55,252,865,388),traco=40); im=azul_minhamoto(im); save(im,'G02',2)
im=load('G02',3); im=put_screen(im,SA('06b-historico-corrente.png'),phone_bbox(im))
im=coons(im,40,486,515,698)
run("""<div style="position:absolute;left:0;top:0;font-family:I;line-height:1">
<div style="font-weight:800;font-size:62px;letter-spacing:-3.4px;white-space:nowrap;color:rgb(18,47,74)">24 de outubro.</div>
<div style="font-weight:800;font-size:84px;letter-spacing:-5px;white-space:nowrap;color:rgb(24,94,134);margin-top:14px">28.900 km.</div></div>""",520,220,OV)
ov=Image.open(OV).convert('RGBA'); im=im.convert('RGBA'); im.alpha_composite(ov,(54,488)); im=im.convert('RGB')
im=azul_minhamoto(im); im=traco_em(im,(52,570,520,660),n=2); save(im,'G02',3)
im=load('G02',4); im=recolor_claro(im,(105,688,980,772)); im=azul_minhamoto(im); save(im,'G02',4)
print('G02 ok')
