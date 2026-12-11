#!/bin/bash
# M01 (Honda) com as telas oficiais da Titan (mesmas do GitHub v1.0.2, versão sem a ilha de abas)
set -e
S=/tmp/telas-titan/sem-abas; B=/tmp/telas-titan/m01; mkdir -p $B/der
for n in 01-garagem 03-manutencao 06-historico 07-documentos 02-saude; do cp $S/$n.png $B/; done
python3 - <<PY
from PIL import Image, ImageDraw
# Saúde: página real rolada até a 1ª fileira de Sistemas (sem preto vazio embaixo; fim num vão limpo)
top=Image.open("$S/02-saude.png").convert("RGB"); r=Image.open("/tmp/telas-titan/rolagem/02-saude.png").convert("RGB")
W,H=top.size; im=Image.new("RGB",(W,H)); im.paste(top.crop((0,0,W,333)),(0,0)); s0=580
im.paste(r.crop((0,s0,W,s0+H-333)),(0,333)); d=ImageDraw.Draw(im)
d.rounded_rectangle((W//2-205,H-36,W//2+205,H-22),radius=7,fill=(255,255,255))
im.save("$B/der/02-saude-limpo.png"); print("saude ok")
PY
# regra 1 (REVISAO3): fim de tela limpo nas telas cheias
for n in 01-garagem 03-manutencao 06-historico 07-documentos; do python3 /home/claude/refazer/final/_scripts/fimlimpo.py $S/$n.png $B/$n.png 0.2 || cp $S/$n.png $B/$n.png; done
cd /home/claude/refazer/m01v2 && python3 gerar.py $B
mkdir -p /home/claude/refazer/final/M01 && cp out/0*.jpg /home/claude/refazer/final/M01/
