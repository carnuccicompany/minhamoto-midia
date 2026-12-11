"""Troca a tela planejada de UM card no final/_plano.json, com trava de arquivo e checagem na hora.
uso: python3 plano_set.py <ID> <card> <tipo>        ex.: python3 plano_set.py DV29 5 03-manutencao
     python3 plano_set.py <ID> <card> --sem-celular
     python3 plano_set.py <ID> <card> --checar <tipo>   (só diz se pode, sem gravar)
<tipo> = nome do banco (ver qa/clusters_banco.json; 'rol:<pagina>@<y>' = janela de rolagem já pronta em
/tmp/telas-titan/rol-<pagina>-<y>.png). A checagem é a mesma do checar2 (máx. 2 carrosséis por tela parecida,
série de marcas conta 1, vizinhos 0, nada parecido no mesmo carrossel, sem defeito de mockup)."""
import sys, os, json, re, glob, fcntl
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import checar2 as C
F = '/home/claude/refazer/final'; PL = F + '/_plano.json'; P = '/tmp/banco_prev'
fam = lambda i: 'DV' if i.startswith('DV') else i[0]
num = lambda i: int(re.sub(r'\D', '', i))
uni = lambda i: 'MARCAS' if i.startswith('M') else i
_cache = {}


def assin(p):
    if p not in _cache:
        im = Image.open(p); _cache[p] = (C.assinaturas(im), im)
    return _cache[p]


def pode(plano, ID, key, prev):
    (vi, vt), im = assin(prev)
    if C.defeitos(im): return False, f'tela com defeito: {C.defeitos(im)}'
    cv = dict(vi=vi, vt=vt); unid = {}
    outros = [(i, k, s) for i, d in plano.items() for k, c in d.items() for s in c.get('previa', [])]
    outros += [(re.match(r'(M\d\d)', os.path.basename(p)).group(1), 'x', p) for p in glob.glob(F + '/_telas/M*.png') if not os.path.basename(p).startswith('M01')]
    for i, k, s in outros:
        if i == ID and k == key: continue
        if not os.path.exists(s): continue
        try: (yi, yt), _ = assin(s)
        except Exception: continue
        si = float(vi @ yi); st = float(vt @ yt) if vt is not None and yt is not None else si
        if i == ID:
            if si >= C.LIM_CAR or st >= C.LIM_TOPO: return False, f'parecida com {i} c{k} no mesmo carrossel'
            continue
        if si >= C.LIM_INT or st >= C.LIM_TOPO:
            if fam(i) == fam(ID) and abs(num(i) - num(ID)) == 1 and not i.startswith('M'):
                return False, f'igual ao vizinho {i} c{k}'
            unid.setdefault(uni(i), f'{i} c{k}')
    if len(unid) >= 2: return False, f'já usada em {list(unid.values())}'
    return True, 'ok'


def main():
    ID, key = sys.argv[1], sys.argv[2]
    with open(PL + '.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        plano = json.load(open(PL))
        if key not in plano.get(ID, {}): sys.exit(f'{ID} c{key} não está no plano')
        if sys.argv[3] == '--sem-celular':
            if any(v['acao'] == 'sem_celular' for k, v in plano[ID].items() if k != key):
                sys.exit('NÃO: já tem 1 card sem celular neste carrossel')
            plano[ID][key].update(acao='sem_celular', previa=[]); plano[ID][key].pop('tipo', None)
            json.dump(plano, open(PL, 'w'), ensure_ascii=False, indent=1); print('ok: sem celular'); return
        so_checar = sys.argv[3] == '--checar'
        tipo = sys.argv[4] if so_checar else sys.argv[3]
        prev = f'{P}/{tipo}.png'
        if not os.path.exists(prev): sys.exit(f'tipo desconhecido: {tipo}')
        ok, msg = pode(plano, ID, key, prev)
        if not ok: sys.exit('NÃO: ' + msg)
        if so_checar: print('pode'); return
        c = plano[ID][key]
        arq = (f"rol-{tipo[4:].split('@')[0]}-{tipo[4:].split('@')[1]}.png" if tipo.startswith('rol:') else tipo + '.png')
        c.update(acao='trocar' if c.get('acao') != 'manter' or tipo != c.get('tipo') else 'manter', tipo=tipo, arquivo=arq, previa=[prev])
        json.dump(plano, open(PL, 'w'), ensure_ascii=False, indent=1); print('ok:', ID, key, '→', tipo)


if __name__ == '__main__':
    main()
