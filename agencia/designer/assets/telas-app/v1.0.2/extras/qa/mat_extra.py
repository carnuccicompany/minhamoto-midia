import sys
sys.argv=[sys.argv[0]]
src=open('/home/claude/refazer/qa/materializar_rol.py').read().split("gs=json.load")[0]
exec(src)
from PIL import Image
import sys as S
for nm in S.stdin.read().split():
    pg,y=nm[4:].split('@'); im=janela(pg,int(y))
    f=f'rol-{pg}-{y}.png'; im.save(f'{T}/{f}'); im.save(f'{T}/sem-abas/{f}')
    w=300; im.resize((w,round(2556*w/1179)),Image.LANCZOS).save(f'/tmp/banco_prev/{nm}.png')
    print('ok',nm)
