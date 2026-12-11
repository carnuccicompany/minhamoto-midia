"""Grava final/_uso/DVnn.json (DV01–DV15) lendo os scripts dvNN.py (o último argumento de imagem de cada card)."""
import re, json, ast, sys
sys.path.insert(0, '.')
import dvlib_t as L
REG = {n: (f, y) for n, f, y in L.CROPLIST}
def uso(ID):
    src = open(f'dv{ID[2:]}.py').read()
    corpo = src[src.index('gerar('):]
    out = []
    card = 0
    for m in re.finditer(r"^\s*(\w+)\((.*)\),?\s*$", corpo, re.M):
        fn, args = m.group(1), m.group(2)
        if fn == 'gerar': continue
        card += 1
        imgs = re.findall(r"'((?:c:[\w-]+)|(?:[\w-]+\.png))'", args)
        if not imgs: continue
        im = imgs[-1]
        if im.startswith('c:'):
            k = im[2:]; f, y = REG[k]
            out.append({'card': card, 'tela': f, 'variante': f'rolagem y={y} ({k})', 'chave': k})
        else:
            out.append({'card': card, 'tela': im[:-4], 'variante': 'tela inteira', 'chave': im[:-4]})
    return out
for i in range(1, 16):
    ID = f'DV{i:02d}'
    json.dump(uso(ID), open(f'/home/claude/refazer/final/_uso/{ID}.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
