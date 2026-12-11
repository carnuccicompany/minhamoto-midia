#!/bin/bash
# Gera as telas REAIS do app pra uma marca: telas_marca.sh <chave> <bike_id> "<apelido>"
# Saída: /tmp/telas-marca/<chave>/*.png (+ der/02-saude-limpo.png)
set -e
K=$1; ID=$2; AP=$3; B=/tmp/telas-marca/$K
rm -rf $B/_gerador; mkdir -p $B; cp -r /tmp/telas-102/_gerador $B/_gerador
cd $B/_gerador
sed -i "s#/tmp/telas-work-102#/tmp/telas-work-$K#g; s#/tmp/telas-102#$B#g; s#honda-cg-160__fan__2022#$ID#g" capturar.py semente.ts mock_supabase.py folhas.json titan-fixtures.ts
sed -i "s#apelido: \"CG 160 Fan\"#apelido: \"$AP\"#" titan-fixtures.ts
# Cenário da marca: serviços do plano DESTA moto feitos até 29.800 km (Saúde 85–95%, sem pilha de pendentes)
(cd /tmp/app-102 && bun /home/claude/refazer/final/_scripts/cenario_marca.ts $ID $B/cenario.json) | tee $B/cenario.log
sed -i "1i import CEN from \"$B/cenario.json\";" titan-fixtures.ts
sed -i "s#itens: itensTitan(opts.o, opts.atrasado),#itens: (CEN as any).itens,#; s#\[\`marcos:\${m}\`\]: marcosTitan(o, atrasado),#[\`marcos:\${m}\`]: (CEN as any).marcos,#" titan-fixtures.ts
grep -q "(CEN as any).itens" titan-fixtures.ts && grep -q "(CEN as any).marcos" titan-fixtures.ts || { echo "PATCH DO CENARIO FALHOU"; exit 1; }
curl -s -o /dev/null http://127.0.0.1:5176/ || (cd /tmp/app-102 && (nohup npx vite --host 127.0.0.1 --port 5176 --strictPort > /tmp/vite.log 2>&1 &) ; sleep 8)
SEM_ABAS=1 python3 capturar.py 01-garagem 02-saude 03-manutencao 06-historico 07-documentos > $B/log.txt 2>&1
python3 - <<PY
from PIL import Image, ImageDraw
im=Image.open("$B/02-saude.png").convert("RGB"); W,H=im.size
import numpy as np
a=np.asarray(im).astype(int).mean(axis=(1,2))
cut=2120
for y in range(1950,2400):
    if (a[y:y+30]<3).all(): cut=y+40; break
im.paste((0,0,0),(0,cut,W,H)); d=ImageDraw.Draw(im)
d.rounded_rectangle((W//2-205,H-36,W//2+205,H-22),radius=7,fill=(255,255,255))
import os; os.makedirs("$B/der",exist_ok=True); im.save("$B/der/02-saude-limpo.png")
PY
ls $B
