#!/usr/bin/env python3
"""Tintas, papéis, letras e superfícies do quadro Raiz. Tudo procedural (numpy + PIL), com fontes já instaladas no Windows."""
import math, functools, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter as gf, map_coordinates, distance_transform_edt as edt, zoom
F32 = np.float32; FN = "C:/Windows/Fonts/"
AZUL, AZUL_ESC, AZUL_CLARO, NAVY = (40, 122, 245), (0, 95, 222), (82, 169, 254), (5, 31, 67)     # mm.py
LIMAO, BRANCO, PAPEL, TINTA = (201, 240, 61), (244, 248, 255), (222, 229, 238), (9, 20, 46)
ASSETS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "designer", "assets"))
def c01(c): return np.array(c, F32) / 255
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


# ---------- ruído ----------
def ruido(h, w, esc, seed=0, oit=4, ganho=.5, ax=1.0, ay=1.0):
    """Ruído fractal 0..1 (média .5); esc = tamanho da maior mancha em px."""
    g = np.random.default_rng(seed); out = np.zeros((h, w), F32); a = 1; s = 0
    for o in range(oit):
        ex, ey = max(1.2, esc * ax / 2 ** o), max(1.2, esc * ay / 2 ** o); nh, nw = int(h / ey) + 4, int(w / ex) + 4
        z = g.standard_normal((nh, nw)).astype(F32); yy = np.linspace(1 + g.random(), 1 + g.random() * .5 + h / ey, h); xx = np.linspace(1 + g.random(), 1 + g.random() * .5 + w / ex, w)
        im = Image.fromarray(z).transform((w, h), Image.AFFINE, ((xx[-1] - xx[0]) / w, 0, xx[0], 0, (yy[-1] - yy[0]) / h, yy[0]), Image.BICUBIC)
        out += a * np.asarray(im); s += a * a; a *= ganho
    return np.clip(.5 + out / (2.6 * math.sqrt(s)), 0, 1)


# ---------- letras ----------
@functools.lru_cache(maxsize=None)
def fonte(nome, tam, peso=None, larg=None):
    f = ImageFont.truetype(FN + nome, int(tam))
    if nome.startswith("bahn"): f.set_variation_by_axes([peso or 700, larg or 75])
    return f
IMPACTO, HATTEN, DIN, FORTE, MISTRAL, COOPER, BERN, MAQ = "impact.ttf", "HATTEN.TTF", "bahnschrift.ttf", "FORTE.TTF", "MISTRAL.TTF", "COOPBL.TTF", "BERNHC.TTF", "LTYPEB.TTF"
PONTES = set("oóõôbdpqgaeãáàâéêO0689RBDPQA4")

def letra(s, nome=IMPACTO, tam=200, track=0.0, sx=1.0, sy=1.0, estencil=0.0, treme=0.0, seed=0, peso=None, larg=None, base=False):
    """Máscara 0..1 recortada na tinta. estencil = largura da ponte (fração do corpo). base=True devolve também a linha de base."""
    f = fonte(nome, tam, peso, larg); asc, desc = f.getmetrics(); pad = int(tam * .15); g = np.random.default_rng(seed)
    w = int(f.getlength(s) + track * tam * len(s)) + 2 * pad; im = Image.new("L", (w, asc + desc + 2 * pad)); x = pad
    for i, ch in enumerate(s):
        lay = Image.new("L", im.size); d = ImageDraw.Draw(lay); d.text((x, pad), ch, font=f, fill=255); bb = lay.getbbox()
        if estencil and bb and ch in PONTES:
            c = (bb[0] + bb[2]) / 2 + (.02 * tam if ch in "RPBb" else 0); e = estencil * tam / 2; d.rectangle((c - e, 0, c + e, im.height), fill=0)
        if treme and bb: lay = lay.rotate(g.uniform(-treme, treme), Image.BICUBIC, center=((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2), translate=(0, g.uniform(-treme, treme) * tam * .006))
        im = Image.fromarray(np.maximum(np.asarray(im), np.asarray(lay))); x += f.getlength(s[i:i + 2]) - (f.getlength(s[i + 1]) if i + 1 < len(s) else 0) + track * tam
    if sx != 1 or sy != 1: im = im.resize((int(im.width * sx), int(im.height * sy)), Image.LANCZOS)
    bb = im.getbbox(); a = np.asarray(im.crop(bb), F32) / 255
    return (a, (pad + asc) * sy - bb[1]) if base else a

def letra_larg(s, largura, nome=IMPACTO, sy=1.0, **k):
    """Letra ajustada para ter exatamente `largura` px de tinta."""
    t = 200; a = letra(s, nome, t, sy=sy, **k); t = t * largura / a.shape[1]; return letra(s, nome, t, sy=sy, **k)

def gira(a, ang, expand=True):
    if abs(ang) < .02: return a
    if a.ndim == 2: return np.asarray(Image.fromarray(a.astype(F32)).rotate(ang, Image.BICUBIC, expand=expand), F32)
    return np.dstack([gira(a[..., i], ang, expand) for i in range(a.shape[2])])

def poe(dst, a, cx, cy, modo="max"):
    """Coloca a (máscara) em dst centrada em (cx, cy)."""
    h, w = a.shape[:2]; x, y = int(round(cx - w / 2)), int(round(cy - h / 2)); x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return dst
    s = a[y0 - y:y1 - y, x0 - x:x1 - x]; d = dst[y0:y1, x0:x1]
    dst[y0:y1, x0:x1] = np.maximum(d, s) if modo == "max" else s; return dst

def logo(alt):
    """Símbolo oficial (guidão para a direita), como máscara."""
    im = Image.open(f"{ASSETS}/simbolo-branco.png").convert("RGBA"); a = im.getchannel("A"); bb = a.getbbox(); a = a.crop(bb); return np.asarray(a.resize((int(a.width * alt / a.height), int(alt)), Image.LANCZOS), F32) / 255

def marca(alt, nome=DIN, gap=.35):
    """Símbolo + MinhaMoto, numa máscara só."""
    s = logo(alt * 1.15); t = letra("MinhaMoto", nome, alt * 1.25, peso=700, larg=88); h = max(s.shape[0], t.shape[0]) + 4; w = s.shape[1] + int(alt * gap) + t.shape[1]; out = np.zeros((h, w), F32)
    poe(out, s, s.shape[1] / 2, h / 2); poe(out, t, w - t.shape[1] / 2, h / 2); return out

def suja(m, seed=0, k=.5, esc=26):
    """Falhas de tinta/carimbo."""
    h, w = m.shape; n = ruido(h, w, esc, seed, 5, .75); return m * np.clip(1 - k * .55 * sm(.60, .80, n) * 1.6, 0, 1)

def spray(m, S=1.5, seed=0, forca=1.0):
    """Estêncil com jato: borda mole, névoa em volta, falha e respingo."""
    h, w = m.shape; g = np.random.default_rng(seed); p = int(40 * S); m = np.pad(m, p); h, w = m.shape
    dentro = gf(m, 1.1 * S); nev = gf(m, 9 * S) * .34 * (ruido(h, w, 3 * S, seed + 3, 2) > .5) + gf(m, 16 * S) * .12
    pontos = (g.random((h, w)) < .0011) * g.uniform(.4, 1, (h, w)); pontos = np.clip(gf(pontos.astype(F32), 1.0 * S) * 12 * S, 0, 1) * (gf(m, 22 * S) > .05)
    cob = .93 + .07 * ruido(h, w, 60 * S, seed + 1, 4); cob = cob - .16 * sm(.66, .82, ruido(h, w, 9 * S, seed + 2, 3, .8))
    return np.clip(np.maximum(dentro * cob, np.maximum(nev * forca, pontos * .8)), 0, 1), p

def raizes(h, w, sementes, S=1.0, seed=0, desce=1.0, gros=13, livre=None):
    """Raízes que nascem em (x, y) e se ramificam para baixo. Devolve máscara."""
    g = np.random.default_rng(seed); im = Image.new("L", (w * 2, h * 2)); d = ImageDraw.Draw(im)
    def ramo(x, y, a, r, n, fim=None):
        fim = fim or h * g.uniform(.45, .97)
        comp = int(g.uniform(34, 60) * (1 + r / 8)); v = g.uniform(-.02, .02)
        for i in range(comp):
            if r < .8 * S: return
            if y > fim or x > w - 4 or (livre and not livre(x, y)): r *= .80
            a += v + g.normal(0, .085); v = v * .93 + g.normal(0, .010); a += (math.pi / 2 - a) * .030 * desce
            nx, ny = x + math.cos(a) * 5.5 * S, y + math.sin(a) * 5.5 * S; d.line((x * 2, y * 2, nx * 2, ny * 2), fill=255, width=max(1, int(r * 4))); d.ellipse((nx * 2 - r * 2, ny * 2 - r * 2, nx * 2 + r * 2, ny * 2 + r * 2), fill=255); x, y = nx, ny; r *= .988
            if n < 4 and g.random() < .060: ramo(x, y, a + g.choice([-1, 1]) * g.uniform(.45, 1.0), r * g.uniform(.45, .68), n + 1)
        for s in (-1, 1): ramo(x, y, a + s * g.uniform(.2, .55), r * .74, n + 1)
    for x, y, r in sementes: ramo(x, y, math.pi / 2 + g.uniform(-.25, .25), r * S, 0)
    return np.asarray(im.resize((w, h), Image.LANCZOS), F32) / 255


# ---------- tela: superfície com cor, luz própria, altura e material ----------
class Tela:
    """Região do quadro (px) desenhada com S px de textura por px de quadro."""
    def __init__(s, x0, y0, x1, y1, S=1.5, cor=(90, 100, 120), rug=.7):
        s.x0, s.y0, s.x1, s.y1, s.S = x0, y0, x1, y1, S; s.w, s.h = int((x1 - x0) * S), int((y1 - y0) * S)
        s.rgb = np.ones((s.h, s.w, 3), F32) * c01(cor); s.em = np.zeros((s.h, s.w), F32); s.alt = np.zeros((s.h, s.w), F32); s.rug = np.full((s.h, s.w), rug, F32); s.met = np.zeros((s.h, s.w), F32); s.ret = np.zeros((s.h, s.w), F32)
    def p(s, x, y): return (x - s.x0) * s.S, (y - s.y0) * s.S
    def vazio(s): return np.zeros((s.h, s.w), F32)
    def r(s, esc, seed, oit=4, g=.5, ax=1, ay=1): return ruido(s.h, s.w, esc * s.S, seed, oit, g, ax, ay)
    def mascara(s, a, cx, cy, ang=0):
        """máscara pequena (já em px de textura) -> máscara do tamanho da tela"""
        return poe(s.vazio(), gira(a, ang), *s.p(cx, cy))
    def pinta(s, m, cor=None, rug=None, alt=0.0, em=None, ret=None, met=None):
        k = m[..., None]
        if cor is not None: s.rgb = s.rgb * (1 - k) + (c01(cor) if not isinstance(cor, np.ndarray) else cor) * k
        if rug is not None: s.rug = s.rug * (1 - m) + rug * m
        if em is not None: s.em = s.em * (1 - m) + em * m
        if ret is not None: s.ret = s.ret * (1 - m) + ret * m
        if met is not None: s.met = s.met * (1 - m) + met * m
        s.alt = s.alt + m * alt
    def ambiente(s, raio=14, k=.5, esc=1.0):
        """Sujeira/oclusão nos cantos do relevo."""
        d = gf(s.alt, raio * s.S) - s.alt; s.rgb = s.rgb * np.clip(1 - k * np.clip(d * 1000 / (raio * .35) * esc, 0, 1.2), .1, 1)[..., None]
    def lambe(s, arte, cx, cy, ang=0, seed=0, grosso=.0016, ruga=1.0, rasgo=None, cantos=(0, 0, 0, 0), rug=.62, sujo=.35):
        """Cola um cartaz (H, W, 3 em 0..1) na superfície: papel fino que segue o relevo, com ruga, bolha, borda branca rasgada e canto solto.
        rasgo = máscara 0..1 do que SOBROU do papel. cantos = levantado em sup-esq, sup-dir, inf-dir, inf-esq."""
        h, w = arte.shape[:2]; S = s.S; g = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:h, 0:w].astype(F32); borda = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy))
        n = (ruido(h, w, 46 * S, seed, 5, .62) - .5) * 9 * S; forma = np.clip(borda + n * .35 - 1.5 * S, 0, 1)
        dist = borda + n * .35
        if rasgo is not None: rr = rasgo[:h, :w]; dr = (edt(rr > .5) + n * .4); forma = forma * np.clip(dr - 1, 0, 1) * (rr > .5); dist = np.minimum(dist, dr)
        fibra = sm(5.5 * S, 2.0 * S, dist + (ruido(h, w, 7 * S, seed + 9, 3) - .5) * 7 * S) if rasgo is not None else sm(1.6 * S, .4 * S, dist) * .6
        q = ruido(h, w, 150 * S, seed + 1, 3, .5); q2 = ruido(h, w, 70 * S, seed + 2, 4, .55, 1, 2.2); cri = np.exp(-np.abs(q - .5) * 60) * .8 + np.exp(-np.abs(q2 - .52) * 46) * .55          # vincos finos
        bol = np.clip(ruido(h, w, 120 * S, seed + 4, 2) - .56, 0, 1) * 5; alt = grosso + (cri * .0021 + bol * .0022) * ruga
        col = arte * (1 - fibra[..., None]) + c01((206, 214, 226)) * fibra[..., None]; col = col * (1 - .20 * np.clip(cri, 0, 1) * ruga)[..., None]
        col = col * (1 - sujo * sm(.50, .80, ruido(h, w, 190 * S, seed + 5, 5, .62)))[..., None]; pe = ruido(h, w, 24 * S, seed + 6, 2, .5, .35, 9); col = col * (.93 + .14 * pe)[..., None]
        lev = np.zeros((h, w), F32)
        for k, (px, py) in zip(cantos, ((0, 0), (w, 0), (w, h), (0, h))):
            if k: d = np.abs(xx - px) + np.abs(yy - py) * g.uniform(.7, 1.2); R = k * 170 * S; lev += np.clip(1 - d / R, 0, 1) ** 2 * .055 * k
        alt = alt + lev; rg = rug - .20 * sm(.55, .72, ruido(h, w, 90 * S, seed + 7, 4)) ; X = s.p(cx, cy)
        M = poe(s.vazio(), gira(forma, ang), *X); C = np.dstack([poe(s.vazio(), gira(col[..., c] , ang), *X, "poe") for c in range(3)]); A = poe(s.vazio(), gira(alt, ang), *X, "poe"); G = poe(s.vazio(), gira(rg, ang), *X, "poe"); Lv = poe(s.vazio(), gira(lev, ang), *X, "poe")
        k = np.clip(M, 0, 1); base = gf(s.alt, 2.2 * S); mole = gf(s.alt, 7 * S); seg = base * .45 + mole * .55 + .0006; s.rgb = s.rgb * (1 - k[..., None]) + C * k[..., None]
        s.rgb = s.rgb * (1 - .55 * np.clip(gf(k, 5 * S) - k, 0, 1) * 1.6)[..., None]; s.alt = np.where(k > .5, np.maximum(seg, s.alt * .0) + A, s.alt); s.rug = s.rug * (1 - k) + G * k; s.ret *= 1 - k; s.em *= 1 - k; s.met *= 1 - k
        return k

def papel(w, h, cor=PAPEL, seed=0):
    w, h = int(w), int(h); n = ruido(h, w, 5, seed, 3, .8); m = ruido(h, w, 240, seed + 1, 4); return (c01(cor) * (.94 + .09 * n + .07 * (m - .5))[..., None]).astype(F32)
def tinge(a, m, cor, k=1.0): m = np.clip(m * k, 0, 1)[..., None]; a[:] = a * (1 - m) + (c01(cor) if not isinstance(cor, np.ndarray) else cor) * m; return a
def em(a, m, cx, cy, cor, k=1.0, ang=0, seed=None, falha=.0):
    """imprime máscara m dentro do papel a, centrada em (cx, cy)"""
    z = np.zeros(a.shape[:2], F32); mm = gira(m, ang)
    if falha: mm = suja(mm, seed or 0, falha)
    return tinge(a, poe(z, mm, cx, cy), cor, k)
