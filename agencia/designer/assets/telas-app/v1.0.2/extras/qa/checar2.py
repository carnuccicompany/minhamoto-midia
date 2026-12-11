"""QA v2 dos carrosséis: compara as telas EXATAS que entraram nos celulares (final/_telas, gravadas pelas libs).
Regras (FASE5.md):
- grupo de telas parecidas (inteira >= 0.92 ou topo 1/3 >= 0.95): no máximo 2 no feed
  (a série de marcas M01–M11 conta como 1 uso);
- carrosséis vizinhos da mesma família: 0 em comum;
- dentro do carrossel: 0 pares >= 0.85 (inteira ou topo);
- defeitos: duplo indicador de início, preto vazio > 15% na base, borrão colorido colado no topo.
uso: python3 checar2.py [pasta]   (padrão final/_telas) — grava qa/rel2.json
     MODO=plano python3 checar2.py  → valida final/_plano.json usando as imagens do banco"""
import os, sys, json, glob, re, itertools, collections
import numpy as np
from PIL import Image

D = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/refazer/final/_telas'
LIM_INT, LIM_TOPO, LIM_CAR = 0.92, 0.95, 0.85


def _v(a):
    a = a.astype(float).ravel(); a -= a.mean(); n = np.linalg.norm(a)
    return a / n if n else a


def assinaturas(im):
    im = im.convert('L')
    w, h = im.size
    inteira = _v(np.asarray(im.resize((24, 48), Image.BILINEAR)))
    y0 = int(h * 0.06)  # ignora a barra de status (9:41 igual em todas)
    tp = im.crop((0, y0, w, max(y0 + 1, h // 3)))
    topo = _v(np.asarray(tp.resize((24, 16), Image.BILINEAR)))
    # topo borrado (folha aberta sobre a página): o topo não identifica a tela, usa a metade de baixo
    a = np.asarray(tp).astype(float)
    nitidez = float(np.abs(np.diff(a, axis=1)).mean() + np.abs(np.diff(a, axis=0)).mean())
    if nitidez < 3.0:
        topo = None  # folha sobre fundo borrado: compara só a tela inteira
    return inteira, topo


def defeitos(im):
    """preto vazio na base (fração), duplo indicador, borrão colorido no topo."""
    rgb = np.asarray(im.convert('RGB')).astype(int); H, W, _ = rgb.shape
    g = rgb.mean(2)
    out = []
    # preto vazio contínuo terminando perto da base (ignora os últimos 4% = indicador)
    lin = (g < 14).mean(1) > 0.985
    fim = int(H * 0.965); run = 0; best = 0
    for y in range(fim - 1, -1, -1):
        if lin[y]: run += 1
        else:
            if y < fim - 1 and run: best = max(best, run)
            if run and y + run >= fim - int(H * 0.06): best = max(best, run)
            run = 0
    pb = best / H
    if pb > 0.15: out.append(f'preto {pb:.0%}')
    # indicador de início: barra branca clara, larga ~35% da tela, fina, centralizada
    cand = []
    for y in range(int(H * 0.5), H):
        row = g[y]; br = row > 200
        xs = np.where(br)[0]
        if len(xs) and 0.25 * W < len(xs) < 0.45 * W and abs((xs.min() + xs.max()) / 2 - W / 2) < W * 0.04 and (xs.max() - xs.min()) < 0.5 * W and len(xs) >= 0.92 * (xs.max() - xs.min() + 1):
            # vizinhança acima escura ou mesma barra
            cand.append(y)
    blocos = []
    for y in cand:
        if blocos and y - blocos[-1][-1] <= 2: blocos[-1].append(y)
        else: blocos.append([y])
    blocos = [b for b in blocos if len(b) <= max(3, H * 0.012)]
    if len(blocos) >= 2: out.append(f'{len(blocos)} indicadores')
    # borrão colorido colado no topo (0–6%): saturação alta e média em boa parte da faixa
    f = rgb[:max(2, int(H * 0.06))].astype(float) / 255
    mx, mn = f.max(2), f.min(2); sat = (mx - mn) / (mx + 1e-6)
    if ((sat > 0.45) & (mx > 0.25)).mean() > 0.18: out.append('borrão no topo')
    return out


def carregar(D):
    itens = []
    for p in sorted(glob.glob(os.path.join(D, '*.png'))):
        m = re.match(r'([A-Z]{1,2}\d\d)-(\d\d)(?:-(\d+))?\.png$', os.path.basename(p))
        if not m: continue
        im = Image.open(p)
        i, t = assinaturas(im)
        itens.append(dict(id=m.group(1), card=int(m.group(2)), k=int(m.group(3) or 0), arq=p, vi=i, vt=t, im=im))
    return itens


def fam(i): return 'DV' if i.startswith('DV') else i[0]
def num(i): return int(re.sub(r'\D', '', i))
def marca(i): return i.startswith('M')
def rot(x): return f"{x['id']} c{x['card']}" + (f"-{x['k']}" if x['k'] else '')


def analisar(itens, com_defeitos=True):
    rel = dict(grupos_3mais=[], vizinhos=[], dentro=[], defeitos=[])
    par = {}
    def raiz(a):
        while par.get(a, a) != a: a = par[a]
        return a
    for a, b in itertools.combinations(range(len(itens)), 2):
        A, B = itens[a], itens[b]
        si = float(A['vi'] @ B['vi']); st = float(A['vt'] @ B['vt']) if (A['vt'] is not None and B['vt'] is not None) else si
        if A['id'] == B['id']:
            if si >= LIM_CAR or st >= LIM_TOPO:
                rel['dentro'].append((rot(A), rot(B), round(si, 3), round(st, 3)))
            continue
        if si >= LIM_INT or st >= LIM_TOPO:
            if marca(A['id']) and marca(B['id']):
                continue  # série de marcas: mesmo template por marca, conta como 1
            par.setdefault(a, a); par.setdefault(b, b); par[raiz(a)] = raiz(b)
            if fam(A['id']) == fam(B['id']) and abs(num(A['id']) - num(B['id'])) == 1:
                rel['vizinhos'].append((rot(A), rot(B), round(si, 3), round(st, 3)))
    g = collections.defaultdict(list)
    for a in par: g[raiz(a)].append(a)
    for v in g.values():
        ids = [itens[a]['id'] for a in v]
        usos = len({i for i in ids if not marca(i)}) + (1 if any(marca(i) for i in ids) else 0)
        # uso = carrossel distinto (dois cards do mesmo carrossel já viram erro 'dentro')
        if usos > 2:
            rel['grupos_3mais'].append(sorted(rot(itens[a]) for a in v))
    if com_defeitos:
        for x in itens:
            if marca(x['id']) and x['id'] != 'M01': continue
            d = defeitos(x['im'])
            if d: rel['defeitos'].append((rot(x), d))
    return rel


def imprime(rel, n):
    print('grupos com 3+ usos no feed:')
    for v in sorted(rel['grupos_3mais'], key=len, reverse=True): print('  ', len(v), v)
    print('vizinhos com tela em comum:', rel['vizinhos'])
    print('parecidas dentro do carrossel:', rel['dentro'])
    print('defeitos:', rel['defeitos'])
    print(f"telas {n} | grupos 3+ {len(rel['grupos_3mais'])} | vizinhos {len(rel['vizinhos'])} | "
          f"dentro {len(rel['dentro'])} | defeitos {len(rel['defeitos'])}")


if __name__ == '__main__':
    if os.environ.get('MODO') == 'plano':
        # valida o plano: cada card → imagem do banco/recorte que vai entrar
        plano = json.load(open('/home/claude/refazer/final/_plano.json'))
        itens = []
        for ID, cards in plano.items():
            for card, c in cards.items():
                cn, _, kk = card.partition('-')
                for src in c.get('previa', []):
                    im = Image.open(src); i, t = assinaturas(im)
                    itens.append(dict(id=ID, card=int(cn), k=int(kk or 0), arq=src, vi=i, vt=t, im=im))
        # série de marcas M02–M11 entra como está (conta como 1 com o M01)
        for p in sorted(glob.glob('/home/claude/refazer/final/_telas/M*.png')):
            m = re.match(r'(M\d\d)-(\d\d)(?:-(\d+))?\.png$', os.path.basename(p))
            if m and m.group(1) != 'M01':
                im = Image.open(p); i, t = assinaturas(im)
                itens.append(dict(id=m.group(1), card=int(m.group(2)), k=int(m.group(3) or 0), arq=p, vi=i, vt=t, im=im))
        rel = analisar(itens, com_defeitos=True)
        json.dump(rel, open('/home/claude/refazer/qa/rel2_plano.json', 'w'), ensure_ascii=False, indent=1)
        imprime(rel, len(itens))
    else:
        itens = carregar(D)
        rel = analisar(itens)
        json.dump(rel, open('/home/claude/refazer/qa/rel2.json', 'w'), ensure_ascii=False, indent=1)
        imprime(rel, len(itens))
