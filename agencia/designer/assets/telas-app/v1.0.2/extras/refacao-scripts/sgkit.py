# Kit comum dos Curtos AIDA (S) e Temas gerais (G). Base: /home/claude/refazer/edit/kit.py (pilotos aprovados).
import sys, os
sys.path.insert(0, '/home/claude/refazer/edit')
import numpy as np
from PIL import Image, ImageDraw
from kit import *            # phone_bbox, put_screen, warp_screen, recolor, recolor_claro, coons, azul_minhamoto...
import kit as _kit
_kit.T = '/tmp/telas-titan'   # rodada 2: só telas da Titan (oficiais v1.0.2)
sys.path.insert(0,'/home/claude/refazer/final/_scripts')
from fimlimpo import fim_limpo as _fl
_FL='/tmp/telas-titan/fl-sg'; os.makedirs(_FL,exist_ok=True)
def _limpa(nome):
    # regra 1 (REVISAO3): fim de tela limpo, sem linha cortada com o indicador em cima
    if os.path.basename(nome).startswith(('rol-','bk-','fixo-')): return nome
    src=f'/tmp/telas-titan/{nome}'
    r=_fl(Image.open(src),0.2)
    if r is None: return nome
    k=nome.replace('/','__'); r.save(f'{_FL}/{k}'); return 'fl-sg/'+k
_put0=put_screen; _warp0=warp_screen
def put_screen(im, tela, *a, **kw): return _put0(im, _limpa(tela), *a, **kw)
def warp_screen(im, tela, *a, **kw): return _warp0(im, _limpa(tela), *a, **kw)
def SA(nome):
    """Tela oficial sem a ilha de abas quando existir."""
    return f'sem-abas/{nome}' if os.path.exists(f'/tmp/telas-titan/sem-abas/{nome}') else nome
import asyncio
from playwright.async_api import async_playwright
FON = '/tmp/mmm/agencia/designer/assets/fontes'


async def _render(html, w, h, out):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': w, 'height': h})
        ff = ''.join(f"@font-face{{font-family:I;src:url('file://{FON}/inter-latin-{wt}-normal.woff2');font-weight:{wt}}}" for wt in (400, 600, 700, 800, 900))
        f = f'/home/claude/refazer/final/_rev/r_{os.getpid()}.html'
        open(f, 'w').write(f"<html><head><meta charset='utf-8'><style>{ff}html,body{{margin:0;background:transparent}}</style></head><body>{html}</body></html>")
        await pg.goto('file://' + f)
        await pg.wait_for_timeout(250)
        await pg.screenshot(path=out, omit_background=True)
        await b.close()


def run(*a):
    asyncio.run(_render(*a))

ORIG = '/tmp/mmm/carrosseis'
FINAL = '/home/claude/refazer/final'
LIMA_T = (201, 240, 61)
OV = f'/home/claude/refazer/final/_rev/ov_{os.getpid()}.png'


def load(cid, n):
    return Image.open(f'{ORIG}/{cid}/{n:02d}.jpg').convert('RGB')


def save(im, cid, n):
    os.makedirs(f'{FINAL}/{cid}', exist_ok=True)
    im.save(f'{FINAL}/{cid}/{n:02d}.jpg', quality=93)


def acc_claro(im, zones, traco=30):
    """Fundo escuro: linhas de destaque azul-claras viram limão (só as letras)."""
    for z in zones:
        im = recolor_claro(im, z, traco=traco)
    return im


def mask_azul_claro_fundo(im, box):
    """Máscara do texto azul sobre fundo claro (pra achar as palavras)."""
    a = np.asarray(im.convert('RGB')).astype(int)
    x0, y0, x1, y1 = box
    R = a[y0:y1, x0:x1]
    r, g, b = R[..., 0], R[..., 1], R[..., 2]
    L = (r * 299 + g * 587 + b * 114) // 1000
    return (b - r > 60) & (L < 190) & (b > 100)


def palavras(im, box, mask=None, gap=8):
    """Lista de (x0,x1) das palavras dentro da caixa, pela projeção das colunas."""
    m = mask_azul_claro_fundo(im, box) if mask is None else mask
    col = m.sum(0) > 0
    xs = []
    i = 0
    n = len(col)
    while i < n:
        if col[i]:
            j = i
            while j < n and col[j]:
                j += 1
            xs.append([i, j])
            i = j
        else:
            i += 1
    # junta letras separadas por pouco espaço (mesma palavra)
    out = []
    for s, e in xs:
        if out and s - out[-1][1] < gap:
            out[-1][1] = e
        else:
            out.append([s, e])
    rows = m.any(1)
    ys = np.where(rows)[0]
    y0 = box[1] + (ys.min() if len(ys) else 0)
    y1 = box[1] + (ys.max() if len(ys) else box[3] - box[1])
    return [(box[0] + s, box[0] + e) for s, e in out], y0, y1


def alvo_traco(im, box, n=None, minw=200, mask=None):
    """Escolhe a(s) última(s) palavra(s) da linha pra levar o traço."""
    ws, y0, y1 = palavras(im, box, mask)
    if not ws:
        return None
    if n is None:
        k = 1
        while k < len(ws) and ws[-1][1] - ws[-k][0] < minw:
            k += 1
    else:
        k = min(n, len(ws))
    return ws[-k][0], ws[-1][1], y0, y1


def traco(im, x0, x1, ytop, em, cor=LIMA_T):
    """Traço curvo limão desenhado à mão EMBAIXO da palavra (igual ao DV05). Nada de marca-texto."""
    S = 4
    w = (x1 - x0) * 1.04
    h = em * 0.30
    X0 = x0 - (x1 - x0) * 0.02
    W, H = im.size
    lay = Image.new('L', (W * S, H * S), 0)
    d = ImageDraw.Draw(lay)
    # curva do SVG do DV05: M3 14 C 50 4, 120 3, 197 9 (viewBox 200x20)
    P = [(3, 14), (50, 4), (120, 3), (197, 9)]
    pts = []
    for t in np.linspace(0, 1, 160):
        x = (1 - t) ** 3 * P[0][0] + 3 * (1 - t) ** 2 * t * P[1][0] + 3 * (1 - t) * t ** 2 * P[2][0] + t ** 3 * P[3][0]
        y = (1 - t) ** 3 * P[0][1] + 3 * (1 - t) ** 2 * t * P[1][1] + 3 * (1 - t) * t ** 2 * P[2][1] + t ** 3 * P[3][1]
        pts.append(((X0 + x / 200 * w) * S, (ytop + y / 20 * h) * S))
    sw = max(3, h * 7 / 20)
    d.line(pts, fill=255, width=int(sw * S), joint='curve')
    r = sw * S / 2
    for px, py in (pts[0], pts[-1]):
        d.ellipse([px - r, py - r, px + r, py + r], fill=255)
    lay = lay.resize((W, H), Image.LANCZOS)
    col = Image.new('RGB', (W, H), cor)
    out = im.copy()
    out.paste(col, (0, 0), lay)
    return out


def traco_em(im, box, n=None, minw=200, mask=None, cor=LIMA_T, desce=0.0, escuro=False):
    if escuro:
        a = np.asarray(im.convert('L')).astype(int)[box[1]:box[3], box[0]:box[2]]
        mask = a < 120
    t = alvo_traco(im, box, n, minw, mask)
    if t is None:
        print('  !! sem palavra pra traço em', box)
        return im
    x0, x1, y0, y1 = t
    em = (y1 - y0) / 0.78          # altura do glifo ~ 0.78em (com descendente)
    ytop = y1 + em * (0.02 + desce)
    return traco(im, x0, x1, ytop, em, cor)


def texto(im, patch, html, pos, wh=(900, 200)):
    """Apaga o texto antigo (Coons) e escreve o novo em Inter."""
    im = coons(im, *patch)
    run(html, wh[0], wh[1], OV)
    ov = Image.open(OV).convert('RGBA')
    im = im.convert('RGBA')
    im.alpha_composite(ov, pos)
    return im.convert('RGB')


def tela_frontal(im, tela, box=None, **kw):
    return put_screen(im, tela, phone_bbox(im, box), **kw)


def tela_angulo(im, tela, quad, folga=2, rad=45):
    """Celular em ângulo: tela real no quadrilátero da tela antiga (TL,TR,BR,BL), com 2 px de folga."""
    cx = sum(p[0] for p in quad) / 4
    cy = sum(p[1] for p in quad) / 4
    q = [(x + folga * np.sign(x - cx), y + folga * np.sign(y - cy)) for x, y in quad]
    return warp_screen(im, tela, q, rad=rad)


def ponto(im, xy, r=7, cor=LIMA_T):
    S = 4
    W, H = im.size
    lay = Image.new('L', (W * S, H * S), 0)
    x, y = xy
    ImageDraw.Draw(lay).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    lay = lay.resize((W, H), Image.LANCZOS)
    out = im.copy()
    out.paste(Image.new('RGB', (W, H), cor), (0, 0), lay)
    return out


BASE_S = (60, 1350, 350, 1405)   # barrinha de progresso embaixo


def curto(cid, specs):
    """specs: {n: dict(zonas=[...], quad=[...], tela='...', extra=fn)}"""
    for n, sp in specs.items():
        im = load(cid, n)
        if sp.get('quad'):
            im = tela_angulo(im, sp['tela'], sp['quad'])
        if sp.get('extra'):
            im = sp['extra'](im)
        im = acc_claro(im, sp.get('zonas', []) + ([BASE_S] if sp.get('base') else []))
        im = azul_minhamoto(im)
        if sp.get('depois'):
            im = sp['depois'](im)
        save(im, cid, n)
        print(cid, n, 'ok')


def _ink(path):
    a = np.asarray(Image.open(path).convert('RGBA'))[..., 3]
    ys, xs = np.where(a > 60)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def _render_txt(txt, size, weight, ls_em, color):
    html = (f'<div style="position:absolute;left:20px;top:20px;font-family:I;font-weight:{weight};'
            f'font-size:{size}px;letter-spacing:{ls_em}em;white-space:nowrap;line-height:1.25;color:{color}">{txt}</div>')
    w = int(size * len(txt) * 0.75) + 80
    h = int(size * 1.6) + 40
    run(html, w, h, OV)
    return OV


def tinta(im, region, lim=60):
    """bbox e cor do texto antigo dentro da região (texto escuro ou claro sobre fundo liso)."""
    a = np.asarray(im.convert('RGB')).astype(float)
    x0, y0, x1, y1 = region
    R = a[y0:y1, x0:x1]
    edge = np.concatenate([R[0], R[-1], R[:, 0], R[:, -1]])
    bg = np.median(edge, axis=0)
    d = np.abs(R - bg).sum(2)
    m = d > lim
    ys, xs = np.where(m)
    bb = (x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1)
    forte = d > np.percentile(d[m], 70)
    cor = np.median(R[forte], axis=0)
    return bb, tuple(int(c) for c in cor)


def reescreve(im, region, velho, novo, weight=800, ls_em='auto', alinha='esq', vert='topo', cor=None, lim=60):
    """Troca um texto de uma linha mantendo tamanho, peso, cor e posição (Inter)."""
    bb, c = tinta(im, region, lim)
    cor = cor or 'rgb(%d,%d,%d)' % c
    # tamanho pela altura da tinta; espaçamento resolvido pra bater a largura do texto antigo
    p = _render_txt(velho, 100, weight, 0, cor)
    vx0, vy0, vx1, vy1 = _ink(p)
    size = 100 * (bb[3] - bb[1]) / (vy1 - vy0)
    w0 = (vx1 - vx0) * size / 100
    ls_em = ((bb[2] - bb[0]) - w0) / (max(1, len(velho) - 1) * size) if ls_em == 'auto' else ls_em
    p = _render_txt(novo, size, weight, ls_em, cor)
    nx0, ny0, nx1, ny1 = _ink(p)
    ov = Image.open(p).convert('RGBA').crop((nx0, ny0, nx1, ny1))
    if alinha == 'esq':
        X = bb[0]
    elif alinha == 'centro':
        X = int((bb[0] + bb[2]) / 2 - ov.width / 2)
    else:
        X = bb[2] - ov.width
    if vert == 'topo':
        Y = bb[1]
    else:
        Y = bb[3] - ov.height
    pad = 6
    im = coons(im, bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)
    im = im.convert('RGBA')
    im.alpha_composite(ov, (int(X), int(Y)))
    print(f'   reescreve "{velho}" -> "{novo}" size={size:.1f} cor={cor}')
    return im.convert('RGB')


def tema(cid, specs):
    """Temas gerais. specs: {n: dict(zonas=[...] (fundo escuro), tela='..', textos=[(região, velho, novo, kw)],
       tracos=[(caixa, kw)], extra=fn)}"""
    for n, sp in specs.items():
        im = load(cid, n)
        bb = None
        if sp.get('tela'):
            bb = sp['bbox'] if sp.get('bbox') else phone_bbox(im, sp.get('caixa_cel'))
            im = put_screen(im, sp['tela'], bb)
        for reg, v, nv, kw in sp.get('textos', []):
            im = reescreve(im, reg, v, nv, **kw)
        if sp.get('extra'):
            im = sp['extra'](im)
        im = acc_claro(im, sp.get('zonas', []))
        im = azul_minhamoto(im)
        for cx, kw in sp.get('tracos', []):
            im = traco_em(im, cx, **kw)
        save(im, cid, n)
        print(cid, n, 'ok')


def branco_para_lima(im, box, cor=LIMA_T):
    """Fundo escuro: linha branca de destaque vira limão (letras), fundo intacto."""
    from scipy import ndimage as ndi
    a = np.asarray(im).astype(float)
    x0, y0, x1, y1 = box
    R = a[y0:y1, x0:x1]
    fundo = np.stack([ndi.grey_opening(R[..., c], size=(30, 30)) for c in range(3)], -1)
    fundo = np.stack([ndi.uniform_filter(fundo[..., c], 9) for c in range(3)], -1)
    L = R @ np.array([.299, .587, .114])
    Lf = fundo @ np.array([.299, .587, .114])
    al = np.clip((L - Lf) / np.maximum(250 - Lf, 1) * 1.35, 0, 1)[..., None]
    alvo = fundo * (1 - al) + np.array(cor, float) * al
    a[y0:y1, x0:x1] = R * (1 - al) + alvo * al
    return Image.fromarray(a.clip(0, 255).astype('uint8'))


def lcd(im, patch, txt, x0, y_base, h, w, ang=5.0, cor=(235, 245, 255)):
    """Troca o número do painel (foto): apaga com Coons e escreve fino, levemente inclinado, com brilho."""
    from PIL import ImageFilter
    im = coons(im, *patch)
    run(f'<div style="position:absolute;left:20px;top:20px;font-family:I;font-weight:400;font-size:200px;line-height:1;color:rgb{cor}">{txt}</div>', 900, 300, OV)
    ov = Image.open(OV).convert('RGBA')
    ov = ov.crop(_ink(OV))
    ov = ov.resize((w, h), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
    glow = ov.filter(ImageFilter.GaussianBlur(3))
    a = np.asarray(glow).copy(); a[..., 3] = (a[..., 3] * 0.5).astype('uint8'); glow = Image.fromarray(a)
    im = im.convert('RGBA')
    pos = (x0, y_base - ov.height)
    im.alpha_composite(glow, pos); im.alpha_composite(ov, pos)
    return im.convert('RGB')
