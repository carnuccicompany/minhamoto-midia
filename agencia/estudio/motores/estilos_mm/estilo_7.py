#!/usr/bin/env python3
"""R1-7 · "Leve isso pra oficina" · estilo HQ / gibi (lote ESTILOS-MM-Leo).

    python estilo_7.py G1            -> MP4 + folha + recortes em agencia/estudio/pecas/ESTILOS-MM-Leo/
    python estilo_7.py G2
    python estilo_7.py G1 --quadros  -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/p7/quadros_G1)
    python estilo_7.py --pecas       -> salva os desenhos soltos (conferência do traço)

Tudo desenhado do zero (PIL em 2x e reduzido), em cache; por quadro só se transforma e compõe.
Toda cena é amarrada ao tempo da fala (voz.fala_t / voz.palavra_t).
Regra de leitura: toda fala aparece escrita no recordatório (legenda); o único balão com texto é a própria fala do gancho G2
(nesse instante a legenda dá lugar a ele). Os outros balões são só desenho.
Área: tudo o que importa entre y 430 e 1490 (cabe também no recorte 1:1) e x 90-990; texto x 140-940.
"""
import os, sys, math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import mm, voz, som
from mm import (W, H, FPS, AZUL, AZUL_ESC, AZUL_CLARO, NAVY, NAVY2, PRETO, LIMAO, BRANCO, ALERTA,
                clamp, ease, ease_io, mola, lerp, prog, mix)

N, NOME = 7, "Leve isso pra oficina"
TMP = os.path.normpath(os.path.join(mm.AGENCIA, "..", "..", "_tmp", "p7"))
SAIDA = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - %s")

# ---------- paleta da peça ----------
INK = (14, 18, 30)                      # nanquim
PAPEL, PAPEL_ESC = (250, 240, 212), (236, 220, 180)     # amarelo-papel de gibi
PELE, PELE_S = (226, 164, 118), (188, 124, 86)
MAC, MAC_S = AZUL, AZUL_ESC             # macacão do mecânico
JAQ, JAQ_S = (26, 52, 108), (12, 28, 66)   # jaqueta do motociclista
ACO, ACO_S = (208, 216, 228), (150, 162, 184)
ESCURO = (30, 36, 54)
MADEIRA, MADEIRA_S = (222, 184, 128), (184, 140, 90)
CEU = (206, 228, 255)                   # fundo claro (tinta do azul-claro)
PAREDE, PAREDE_S = (247, 228, 176), (232, 200, 132)     # parede da oficina no tom do papel
CHAO, CHAO_S = (204, 214, 232), (160, 176, 206)
S = 2                                    # desenho em 2x


# =====================================================================================
#  ferramentas de desenho (vetor em 2x, contorno de nanquim, sombra em bloco)
# =====================================================================================
def spline(pts, n=8, fechado=True):
    P = np.array(pts, float); m = len(P); out = []
    for i in (range(m) if fechado else range(m - 1)):
        if fechado: p0, p1, p2, p3 = P[(i - 1) % m], P[i], P[(i + 1) % m], P[(i + 2) % m]
        else: p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, m - 1)]
        for j in range(n):
            t = j / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    if not fechado: out.append(P[-1])
    return [tuple(p) for p in out]

def arco(cx, cy, r, a0, a1, n=24, ry=None):
    ry = r if ry is None else ry
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def roda_pts(pts, graus, cx=0, cy=0):
    a = math.radians(graus); c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


class Des:
    """Prancheta em 2x. Coordenadas lógicas * k + (ox, oy)."""
    def __init__(s, w, h, k=1.0, ox=0.0, oy=0.0, fundo=(0, 0, 0, 0)):
        s.w, s.h, s.k, s.ox, s.oy = int(w), int(h), k, ox, oy
        s.im = Image.new("RGBA", (s.w * S, s.h * S), fundo); s.d = ImageDraw.Draw(s.im)
    def P(s, pts): return [((x * s.k + s.ox) * S, (y * s.k + s.oy) * S) for x, y in pts]
    def L(s, v): return max(1, int(round(v * s.k * S)))
    def _masc(s, q):
        m = Image.new("L", s.im.size, 0); ImageDraw.Draw(m).polygon(q, fill=255); return m
    def forma(s, pts, cor, lw=6, suave=False, sombra=None, cor_s=None, ink=INK, n=8):
        if suave: pts = spline(pts, n)
        q = s.P(pts); s.d.polygon(q, fill=tuple(cor) + (255,))
        if sombra:
            dx, dy = sombra; m1 = s._masc(q); m2 = s._masc([(x - dx * s.k * S, y - dy * s.k * S) for x, y in q])
            s.im.paste(tuple(cor_s) + (255,), (0, 0), ImageChops.subtract(m1, m2))
        if lw: s.d.line(q + q[:2], fill=tuple(ink) + (255,), width=s.L(lw), joint="curve")
        return pts
    def recorte(s, forma_pts, regiao_pts, cor):
        """pinta a região só por dentro da forma (listra, sombra interna)."""
        m = ImageChops.multiply(s._masc(s.P(forma_pts)), s._masc(s.P(regiao_pts))); s.im.paste(tuple(cor) + (255,), (0, 0), m)
    def contorno(s, pts, lw=6, ink=INK):
        q = s.P(pts); s.d.line(q + q[:2], fill=tuple(ink) + (255,), width=s.L(lw), joint="curve")
    def linha(s, pts, lw=6, cor=INK, suave=False, n=8):
        if suave: pts = spline(pts, n, fechado=False)
        q = s.P(pts); w = s.L(lw); s.d.line(q, fill=tuple(cor) + (255,), width=w, joint="curve")
        for x, y in (q[0], q[-1]): s.d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=tuple(cor) + (255,))
    def membro(s, pts, larg, cor, lw=6, ink=INK, suave=False):
        """braço/tubo: traço grosso com contorno e pontas redondas."""
        if suave: pts = spline(pts, 8, fechado=False)
        q = s.P(pts)
        for w, c in ((s.L(larg + 2 * lw), ink), (s.L(larg), cor)):
            if w <= 0: continue
            s.d.line(q, fill=tuple(c) + (255,), width=w, joint="curve")
            for x, y in q: s.d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=tuple(c) + (255,))
    def elipse(s, cx, cy, rx, ry, cor, lw=6, ink=INK):
        (x0, y0), (x1, y1) = s.P([(cx - rx, cy - ry), (cx + rx, cy + ry)])
        s.d.ellipse((x0, y0, x1, y1), fill=(tuple(cor) + (255,)) if cor is not None else None, outline=(tuple(ink) + (255,)) if lw else None, width=s.L(lw) if lw else 0)
    def ret(s, x0, y0, x1, y1, r, cor, lw=6, ink=INK):
        (a, b), (c, d) = s.P([(x0, y0), (x1, y1)])
        s.d.rounded_rectangle((a, b, c, d), s.L(r) if r else 0, fill=tuple(cor) + (255,), outline=(tuple(ink) + (255,)) if lw else None, width=s.L(lw) if lw else 0)
    def furo(s, cx, cy, r):
        (x0, y0), (x1, y1) = s.P([(cx - r, cy - r), (cx + r, cy + r)]); s.d.ellipse((x0, y0, x1, y1), fill=(0, 0, 0, 0))
    def cola(s, img, x, y):
        """cola uma imagem já pronta (tamanho lógico img.size, na escala 1) na posição lógica."""
        w, h = int(img.width * s.k * S), int(img.height * s.k * S)
        s.im.alpha_composite(img.resize((w, h), Image.LANCZOS), (int((x * s.k + s.ox) * S), int((y * s.k + s.oy) * S)))
    def out(s): return s.im.resize((s.w, s.h), Image.LANCZOS)


def adesivo(masc, cor, lw=7, sombra=(8, 9), ink=INK):
    """De uma máscara L (em 2x) faz forma chapada com contorno de nanquim e sombra em bloco. Devolve RGBA em 2x."""
    pad = (lw + max(sombra)) * S + 4
    m = Image.new("L", (masc.width + 2 * pad, masc.height + 2 * pad), 0); m.paste(masc, (pad, pad))
    gord = m.filter(ImageFilter.MaxFilter(2 * lw * S + 1))
    out = Image.new("RGBA", m.size, (0, 0, 0, 0))
    if sombra: out.paste(tuple(ink) + (255,), (sombra[0] * S, sombra[1] * S), gord)
    out.paste(tuple(ink) + (255,), (0, 0), gord); out.paste(tuple(cor) + (255,), (0, 0), m)
    return out, pad

@functools.lru_cache(maxsize=64)
def reticula(w, h, cor, passo=16, modo="diag", forca=1.0, inv=False, cx=0.5, cy=0.5, ang=45.0, alfa=255):
    """Retícula de pontos (halftone): o tamanho do ponto cresce conforme o modo (diag, baixo, cima, radial, bordas)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    if modo == "diag": I = (x / w + y / h) / 2
    elif modo == "baixo": I = y / h
    elif modo == "cima": I = 1 - y / h
    elif modo == "radial": I = np.sqrt(((x - cx * w) / (0.75 * w)) ** 2 + ((y - cy * h) / (0.75 * w)) ** 2)
    elif modo == "bordas": I = np.abs(x / w - 0.5) * 2
    else: I = np.ones_like(x)
    I = np.clip(I, 0, 1)
    if inv: I = 1 - I
    I = np.clip(I * forca, 0, 1)
    a = math.radians(ang); xr = x * math.cos(a) + y * math.sin(a); yr = -x * math.sin(a) + y * math.cos(a)
    u = (xr % passo) - passo / 2; v = (yr % passo) - passo / 2; dist = np.sqrt(u * u + v * v)
    r = passo * 0.66 * np.sqrt(I)
    al = np.clip((r - dist) * 1.4 + 0.5, 0, 1) * (I > 0.03)
    lay = Image.new("RGBA", (w, h), tuple(cor) + (0,)); lay.putalpha(Image.fromarray((al * alfa).astype(np.uint8))); return lay

@functools.lru_cache(maxsize=64)
def raios(w, h, cx, cy, cor, n=44, r0=0.34, seed=1, alfa=255, gros=1.0):
    """Linhas de ação: cunhas que vêm da borda e apontam pro foco."""
    rng = np.random.default_rng(seed); im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = math.hypot(w, h); base = min(w, h)
    for i in range(n):
        a = 2 * math.pi * (i + rng.uniform(-0.35, 0.35)) / n; da = rng.uniform(0.006, 0.022) * gros
        ri = base * r0 * rng.uniform(0.9, 1.7)
        pts = [(cx + R * math.cos(a - da), cy + R * math.sin(a - da)), (cx + R * math.cos(a + da), cy + R * math.sin(a + da)), (cx + ri * math.cos(a), cy + ri * math.sin(a))]
        d.polygon([(x * S, y * S) for x, y in pts], fill=tuple(cor) + (alfa,))
    return im.resize((w, h), Image.LANCZOS)

@functools.lru_cache(maxsize=16)
def explosao(r, cor, pontas=14, seed=3, lw=7, fundo=0.62):
    """Estrela de impacto (fundo de onomatopeia / batida)."""
    rng = np.random.default_rng(seed); n = pontas * 2; pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; rr = r * (rng.uniform(0.86, 1.0) if i % 2 == 0 else fundo * rng.uniform(0.9, 1.1))
        pts.append((r + 20 + rr * math.cos(a), r + 20 + rr * math.sin(a)))
    D = Des(2 * r + 40, 2 * r + 40); D.forma([(x + 8, y + 9) for x, y in pts], INK, 0); D.forma(pts, cor, lw); return D.out()


# ---------- letras (Poppins 800, de leve inclinada) ----------
def _texto_masc(linhas, tam, entre=1.12, inclina=0.13, peso=800):
    """Máscara L em 2x do texto centralizado, inclinado de leve. Devolve (masc, larg lógica, alt lógica)."""
    f = mm.fonte(peso, tam * S); asc, desc = f.getmetrics()
    lw_ = [f.getlength(l) for l in linhas]; wt = int(max(lw_)) + 8; passo = int(tam * S * entre); ht = passo * (len(linhas) - 1) + asc + desc
    m = Image.new("L", (wt, ht), 0); d = ImageDraw.Draw(m)
    for i, l in enumerate(linhas): d.text(((wt - lw_[i]) / 2, i * passo), l, font=f, fill=255)
    if inclina:
        ex = int(ht * inclina) + 2
        m2 = Image.new("L", (wt + ex, ht), 0); m2.paste(m, (ex, 0))
        m = m2.transform(m2.size, Image.AFFINE, (1, inclina, 0, 0, 1, 0), Image.BICUBIC)
    bb = m.getbbox(); m = m.crop(bb)
    return m

@functools.lru_cache(maxsize=32)
def balao(linhas, tam=58, rabo=(0.3, 1.0, 60, 120), cor=BRANCO, cor_txt=INK, grito=False):
    """Balão de fala com rabicho. rabo = (posição na borda de baixo/cima 0-1, lado +1 baixo / -1 cima, desvio x da ponta, comprimento).
    Devolve (camada RGBA lógica, âncora = ponta do rabicho, caixa do texto na camada)."""
    tm = _texto_masc(list(linhas), tam); tw, th = tm.width / S, tm.height / S
    A, B = tw / 2 * 1.12 + 38, th / 2 * 1.22 + 34
    px, lado, dx, comp = rabo; pad = 30
    wl, hl = int(2 * A + 2 * pad + abs(dx)), int(2 * B + 2 * pad + comp)
    cx = pad + A + (abs(dx) if dx < 0 and False else 0); cy = pad + B + (comp if lado < 0 else 0)
    m = Image.new("L", (wl * S, hl * S), 0); d = ImageDraw.Draw(m)
    if grito:
        rng = np.random.default_rng(7); n = 26; pts = []
        for i in range(n):
            a = 2 * math.pi * i / n; k = 1.16 if i % 2 == 0 else 0.93
            pts.append(((cx + A * k * math.cos(a) * rng.uniform(0.97, 1.03)) * S, (cy + B * k * math.sin(a) * rng.uniform(0.97, 1.03)) * S))
        d.polygon(pts, fill=255)
    else:
        e = 2.7; pts = []
        for i in range(120):
            a = 2 * math.pi * i / 120; c, s_ = math.cos(a), math.sin(a)
            pts.append(((cx + A * math.copysign(abs(c) ** (2 / e), c)) * S, (cy + B * math.copysign(abs(s_) ** (2 / e), s_)) * S))
        d.polygon(pts, fill=255)
    bx = cx - A + 2 * A * px; by = cy + lado * (B - 16); tip = (bx + dx, cy + lado * (B + comp))
    d.polygon([((bx - 30) * S, by * S), ((bx + 30) * S, by * S), (tip[0] * S, tip[1] * S)], fill=255)
    ad, p2 = adesivo(m, cor, 6, (7, 8))
    ox = int(p2 + cx * S - tm.width / 2); oy = int(p2 + cy * S - tm.height / 2)
    ad.paste(tuple(cor_txt) + (255,), (ox, oy), tm)
    lay = ad.resize((ad.width // S, ad.height // S), Image.LANCZOS)
    anc = (p2 / S + tip[0], p2 / S + tip[1]); caixa = (ox / S, oy / S, ox / S + tw, oy / S + th)
    return lay, anc, caixa

@functools.lru_cache(maxsize=32)
def letreiro(txt, tam, cor, graus=0.0, lw=6):
    """Onomatopeia desenhada: letra chapada, contorno de nanquim, sombra em bloco."""
    tm = _texto_masc([txt], tam, inclina=0.2); ad, _ = adesivo(tm, cor, lw, (6, 7))
    lay = ad.resize((ad.width // S, ad.height // S), Image.LANCZOS)
    return lay.rotate(graus, resample=Image.BICUBIC, expand=True) if graus else lay


# =====================================================================================
#  personagens e objetos (desenhados uma vez)
# =====================================================================================
def _chave_boca(D, x0, y0, x1, y1, larg=26):
    """chave de boca do ponto 0 (cabo) ao ponto 1 (boca)."""
    ang = math.atan2(y1 - y0, x1 - x0); ux, uy = math.cos(ang), math.sin(ang); nx, ny = -uy, ux
    D.membro([(x0, y0), (x1 - ux * 30, y1 - uy * 30)], larg, ACO)
    r = larg * 1.25; cab = arco(x1, y1, r, math.degrees(ang) + 38, math.degrees(ang) + 322, 20)
    boca = [(x1 + ux * r * 0.2 + nx * r * 0.42, y1 + uy * r * 0.2 + ny * r * 0.42), (x1 + ux * r * 0.2 - nx * r * 0.42, y1 + uy * r * 0.2 - ny * r * 0.42)]
    D.forma(cab + [boca[1], boca[0]], ACO, 6, sombra=(5, 5), cor_s=ACO_S)

LUVA, LUVA_S = (242, 198, 92), (204, 154, 56)      # luva de couro (tom do papel)
PANO, PANO_S = (214, 232, 255), (160, 196, 246)    # bandana

def _luva_punho(D, x0, y0, x1, y1, larg=66):
    """punho da luva (faixa) no fim do antebraço."""
    D.membro([(x0, y0), (x1, y1)], larg, LUVA_S)

@functools.lru_cache(maxsize=16)
def mecanico(pose="pergunta", k=1.0, parte="tudo"):
    """Mecânico de macacão, boné de aba baixa, óculos de proteção e bandana: nenhum trecho de rosto ou pele aparece.
    Mãos de luva com dedos. Busto 640x840. Braço ativo do lado direito de quem vê."""
    D = Des(640 * k, 840 * k, k)
    if parte != "braco":
        # braço de trás (mão na cintura), manga comprida
        D.membro([(108, 470), (176, 590)], 60, MAC)
        D.membro([(176, 352), (104, 468)], 84, MAC)
        _luva_punho(D, 150, 548, 160, 566, 62)
        # tronco
        tr = [(236, 304), (384, 304), (468, 334), (502, 420), (492, 620), (486, 860), (156, 860), (150, 620), (138, 420), (172, 334)]
        tr = D.forma(tr, MAC, 7, suave=True, sombra=(-26, 0), cor_s=MAC_S)
        D.forma([(266, 300), (354, 300), (310, 372)], BRANCO, 5)                                   # camiseta
        D.forma([(240, 300), (268, 296), (312, 372), (286, 404), (228, 336)], MAC_S, 6)            # gola
        D.forma([(380, 300), (352, 296), (308, 372), (334, 404), (392, 336)], MAC_S, 6)
        D.linha([(310, 392), (310, 838)], 5)
        for yy in (470, 560, 650, 740): D.elipse(310, yy, 6, 6, ACO, 3)
        D.ret(356, 440, 446, 536, 8, MAC, 5); D.linha([(356, 468), (446, 468)], 4)                  # bolso
        D.forma([(374, 440), (380, 408), (396, 424), (410, 402), (426, 440)], LIMAO, 5)            # pano (detalhe limão)
        D.ret(188, 446, 262, 480, 6, BRANCO, 4)                                                    # etiqueta em branco (sem marca)
        # mão na cintura: luva com dedos
        D.forma([(150, 562), (188, 552), (216, 572), (220, 612), (196, 634), (160, 626), (144, 598)], LUVA, 6, suave=True, sombra=(-8, 0), cor_s=LUVA_S)
        for i in range(3): D.linha([(176 + i * 4, 578 + i * 15), (214 + i * 2, 584 + i * 14)], 4)
        D.membro([(160, 566), (182, 548)], 18, LUVA, 5)                                            # polegar
        # cabeça toda coberta: bandana (rosto e pescoço), óculos de proteção, abafador, boné
        D.forma([(262, 268), (356, 272), (350, 330), (310, 366), (270, 332)], PANO, 6, sombra=(-12, 0), cor_s=PANO_S)   # ponta da bandana cobre o pescoço
        cab = [(240, 206), (250, 150), (310, 126), (372, 150), (386, 206), (378, 262), (342, 298), (300, 302), (258, 282)]
        cab = D.forma(cab, PANO, 7, suave=True)
        D.recorte(cab, [(220, 256), (300, 262), (400, 250), (400, 320), (220, 320)], PANO_S)       # sombra da bandana
        D.recorte(cab, [(220, 140), (400, 140), (400, 262), (300, 270), (220, 262)], (18, 30, 60)) # lente inteiriça dos óculos (escura)
        D.recorte(cab, [(318, 200), (350, 200), (326, 280), (294, 280)], (58, 98, 170))            # reflexo
        D.recorte(cab, [(364, 200), (376, 200), (352, 280), (340, 280)], (58, 98, 170))
        D.contorno(cab, 7)
        D.linha([(246, 264), (300, 270), (384, 258)], 6)                                           # borda de baixo dos óculos
        D.linha([(268, 284), (300, 290)], 4); D.linha([(330, 290), (366, 280)], 4)                 # dobras da bandana
        D.elipse(240, 226, 20, 27, ESCURO, 6); D.elipse(240, 226, 9, 13, ACO, 3)                   # abafador de ouvido
        cop = [(230, 200), (232, 144), (274, 100), (340, 94), (390, 128), (398, 200), (316, 190)]
        cop = D.forma(cop, MAC_S, 7, suave=True)
        D.recorte(cop, [(300, 80), (420, 80), (420, 215), (300, 215)], BRANCO); D.contorno(cop, 7)   # frente branca do boné
        D.linha([(300, 98), (298, 192)], 4)
        D.elipse(318, 94, 9, 6, LIMAO, 4)
        D.forma([(252, 196), (330, 184), (424, 198), (466, 228), (440, 246), (340, 228), (250, 220)], MAC_S, 7, suave=True, sombra=(0, -10), cor_s=(0, 62, 150))
    if parte == "corpo": return D.out()
    # braço ativo (manga comprida, luva)
    if pose == "pergunta":
        D.membro([(552, 470), (572, 350)], 60, MAC)
        D.membro([(462, 356), (550, 468)], 86, MAC)
        _luva_punho(D, 569, 372, 572, 354)
        _chave_boca(D, 546, 396, 604, 176)
        D.forma([(540, 300), (566, 282), (604, 296), (612, 334), (588, 362), (552, 356), (536, 330)], LUVA, 6, suave=True, sombra=(-8, 0), cor_s=LUVA_S)
        for i in range(4): D.membro([(566 + i * 2, 294 + i * 17), (602 + i * 2, 290 + i * 17)], 13, LUVA, 4)   # dedos em volta do cabo
        D.membro([(548, 318), (572, 300)], 16, LUVA, 4)                                        # polegar
    elif pose == "joinha":
        D.membro([(566, 462), (552, 352)], 60, MAC)
        D.membro([(462, 356), (562, 464)], 86, MAC)
        _luva_punho(D, 556, 384, 554, 368)
        D.ret(500, 280, 584, 366, 20, LUVA, 6)                                                 # palma
        D.membro([(524, 296), (514, 236), (518, 212)], 30, LUVA, 6)                            # polegar pra cima
        D.linha([(506, 232), (526, 230)], 4)                                                   # dobra do polegar
        for i in range(4): D.membro([(544, 292 + i * 21), (590, 292 + i * 21)], 15, LUVA, 5)   # quatro dedos fechados
    return D.out()

@functools.lru_cache(maxsize=16)
def motociclista(pose="fala", k=1.0, parte="tudo"):
    """Motociclista de capacete fechado e viseira escura (sem rosto). Busto 640x840."""
    D = Des(640 * k, 840 * k, k)
    if parte != "braco":
        D.membro([(168, 366), (128, 520), (150, 720)], 84, JAQ)                                    # braço de trás
        tr = [(232, 322), (388, 322), (478, 352), (508, 440), (496, 640), (490, 860), (152, 860), (146, 640), (132, 440), (162, 352)]
        tr = D.forma(tr, JAQ, 7, suave=True, sombra=(-26, 0), cor_s=JAQ_S)
        D.recorte(tr, [(100, 452), (540, 452), (540, 520), (100, 520)], AZUL_CLARO)
        D.recorte(tr, [(100, 530), (540, 530), (540, 544), (100, 544)], BRANCO)
        D.contorno(tr, 7)
        D.linha([(310, 340), (310, 838)], 5)
        D.ret(262, 300, 358, 350, 16, JAQ_S, 6)                                                    # gola alta
        # capacete
        cap = [(160, 196), (178, 104), (250, 50), (332, 40), (412, 70), (458, 150), (464, 232), (440, 300), (378, 338), (280, 340), (200, 312), (166, 254)]
        cap = D.forma(cap, (246, 248, 252), 7, suave=True, sombra=(-20, -14), cor_s=(196, 208, 232))
        D.recorte(cap, [(226, 20), (300, 20), (312, 150), (236, 160)], AZUL)                       # faixa
        D.recorte(cap, [(312, 20), (326, 20), (340, 150), (326, 150)], AZUL_ESC)
        D.contorno(cap, 7)
        vis = [(236, 166), (300, 146), (400, 150), (454, 180), (458, 238), (420, 264), (300, 266), (234, 240)]
        vis = D.forma(vis, (18, 30, 60), 7, suave=True)
        D.recorte(vis, [(318, 130), (368, 130), (322, 280), (272, 280)], (58, 98, 170))            # reflexo
        D.recorte(vis, [(384, 130), (402, 130), (356, 280), (338, 280)], (58, 98, 170))
        D.contorno(vis, 7)
        D.elipse(240, 204, 14, 14, ACO, 5)
        for i in range(3): D.linha([(340 + i * 26, 296), (352 + i * 26, 314)], 5)                   # respiros
    if parte == "corpo": return D.out()
    G = (36, 42, 60)
    if pose == "fala":
        D.membro([(462, 372), (556, 478), (584, 356)], 80, JAQ)
        D.forma([(548, 330), (556, 268), (590, 246), (624, 262), (630, 330), (606, 368), (566, 366)], G, 6, suave=True)
        D.membro([(552, 318), (532, 290)], 22, G)
        for i in range(3): D.linha([(572 + i * 17, 262 + (i % 2) * 4), (574 + i * 16, 300)], 4, (90, 100, 124))
        D.ret(552, 352, 622, 380, 8, AZUL, 5)
    elif pose == "confuso":
        D.membro([(462, 372), (584, 346), (500, 150)], 78, JAQ)
        D.forma([(440, 120), (462, 84), (506, 80), (534, 110), (528, 152), (492, 172), (452, 160)], G, 6, suave=True)
        for i in range(3): D.linha([(462 + i * 18, 100), (458 + i * 18, 132)], 4, (90, 100, 124))
        D.ret(486, 160, 546, 186, 8, AZUL, 5)
    elif pose == "confiante":
        D.membro([(462, 372), (548, 540), (456, 668)], 80, JAQ)
        if True:
            cel = mm.celular(mm.tela("10-lista-revisao", 1), 320); D.cola(cel.resize((160, int(cel.height / 2)), Image.LANCZOS), 352, 348)
        D.forma([(404, 636), (444, 620), (486, 634), (496, 680), (470, 714), (424, 714), (400, 682)], G, 6, suave=True)
        for i in range(4): D.membro([(506, 590 + i * 26), (520, 592 + i * 26)], 20, G, 5)       # dedos na lateral do celular
        D.membro([(354, 656), (344, 630)], 22, G, 5)                                           # polegar
    return D.out()

@functools.lru_cache(maxsize=8)
def moto(k=1.0, cavalete=True):
    """Moto de trabalho estilo CG, de lado, sem marca. 900x560 lógico; chão em y 545."""
    D = Des(900 * k, 560 * k, k)
    R, F, r = (176, 424), (736, 424), 116
    if cavalete:
        D.membro([(440, 420), (410, 540)], 12, ESCURO, 5); D.membro([(470, 420), (492, 540)], 12, ESCURO, 5); D.linha([(396, 542), (506, 542)], 10)
    D.membro(arco(R[0], R[1], r + 20, 196, 318, 16), 14, ESCURO, 5)                             # paralama traseiro
    for c in (R, F):
        D.elipse(c[0], c[1], r, r, (26, 30, 44), 0); D.elipse(c[0], c[1], r - 30, r - 30, ACO, 5); D.furo(c[0], c[1], r - 44)
        for i in range(14):
            a = math.radians(i * 360 / 14 + 8); D.linha([(c[0] + 20 * math.cos(a), c[1] + 20 * math.sin(a)), (c[0] + (r - 42) * math.cos(a), c[1] + (r - 42) * math.sin(a))], 3, (70, 80, 104))
        D.elipse(c[0], c[1], r - 44, r - 44, None, 5)
    D.elipse(F[0], F[1], 46, 46, ACO, 5); D.elipse(F[0], F[1], 30, 30, ACO_S, 4); D.elipse(F[0], F[1], 12, 12, ESCURO, 0)      # disco
    D.elipse(R[0], R[1], 36, 36, ACO_S, 5); D.elipse(R[0], R[1], 12, 12, ESCURO, 0)                                           # tambor
    D.membro([(R[0], R[1]), (430, 404)], 16, ESCURO, 5)                                        # balança
    D.membro([(222, 400), (290, 258)], 16, ACO, 5)                                             # amortecedor
    for i in range(5): D.linha([(232 + i * 11, 380 - i * 23), (252 + i * 11, 388 - i * 23)], 4)
    D.membro([(574, 300), (600, 344), (584, 420), (430, 434)], 16, ACO, 5, suave=True)         # curva do escape
    D.membro([(440, 432), (200, 392)], 44, ACO, 6); D.membro([(206, 393), (196, 391)], 44, ACO_S, 6)
    D.ret(296, 398, 400, 412, 5, ACO_S, 4)
    D.linha([(622, 226), (592, 330)], 14); D.linha([(300, 240), (440, 268)], 12)               # quadro
    D.ret(432, 316, 582, 434, 16, (150, 160, 182), 6)                                          # motor
    D.forma([(488, 328), (564, 320), (578, 262), (508, 268)], (178, 188, 206), 6)              # cilindro
    for i in range(3): D.linha([(498 + i * 3, 316 - i * 16), (566 + i * 3, 308 - i * 16)], 4)
    D.ret(500, 250, 584, 270, 6, (150, 160, 182), 5)
    D.membro([(580, 288), (604, 282)], 9, (244, 244, 240), 4); D.linha([(606, 280), (616, 256)], 5)    # vela e cabo
    D.elipse(506, 380, 40, 40, (196, 204, 220), 6); D.elipse(506, 380, 19, 19, (150, 160, 182), 4)
    D.linha([(524, 436), (566, 440)], 10); D.linha([(450, 428), (420, 444)], 7)
    D.membro([(F[0], F[1]), (652, 172)], 16, ACO, 5); D.membro([(676, 240), (652, 172)], 20, ESCURO, 5)                       # garfo
    D.membro(arco(F[0], F[1], r + 18, 214, 318, 16), 14, AZUL, 5)                               # paralama dianteiro
    D.forma([(640, 150), (672, 138), (700, 150), (694, 166), (648, 168)], ESCURO, 5)           # painel
    D.elipse(676, 194, 36, 36, (244, 246, 250), 6); D.elipse(680, 194, 22, 22, (214, 224, 240), 4)                            # farol
    D.linha([(648, 216), (622, 222)], 6); D.elipse(616, 222, 9, 8, PAPEL, 4)                    # pisca
    D.membro([(650, 168), (614, 122), (576, 120)], 11, ESCURO, 4); D.membro([(586, 120), (570, 120)], 15, (60, 66, 84), 4)
    D.linha([(606, 122), (592, 74)], 6); D.elipse(578, 66, 22, 14, ESCURO, 5)                   # retrovisor
    tq = [(430, 240), (444, 180), (500, 152), (582, 152), (630, 178), (636, 216), (602, 242), (520, 252)]
    tq = D.forma(tq, AZUL, 7, suave=True, sombra=(-10, -16), cor_s=AZUL_ESC)
    D.recorte(tq, [(410, 206), (650, 198), (650, 214), (410, 222)], BRANCO); D.contorno(tq, 7)
    D.ret(516, 144, 548, 156, 5, ACO, 4)
    D.forma([(238, 216), (262, 196), (360, 202), (440, 216), (448, 242), (360, 252), (256, 248)], ESCURO, 7, suave=True)        # banco
    D.linha([(272, 212), (420, 226)], 4, (84, 92, 116))
    D.forma([(402, 252), (474, 258), (456, 322), (400, 304)], AZUL_ESC, 6)                     # tampa lateral
    D.forma([(196, 232), (250, 224), (264, 252), (208, 264)], AZUL, 6)                         # rabeta
    D.ret(180, 236, 198, 260, 4, (232, 236, 244), 4)                                           # lanterna (neutra)
    D.linha([(198, 214), (262, 198)], 7, ACO_S)
    D.forma(roda_pts([(146, 268), (192, 268), (192, 298), (146, 298)], -12, 170, 284), BRANCO, 4)                             # placa em branco
    return D.out()


# ---------- cenário: parede da oficina, painel de ferramentas, bancada ----------
def _ferramentas(D, x, y, cor=ESCURO):
    """silhuetas penduradas (chave, chave de fenda, martelo)."""
    D.membro([(x, y), (x, y + 96)], 12, cor, 0); D.elipse(x, y - 6, 18, 18, cor, 0); D.furo(x, y - 14, 8)
    D.membro([(x + 56, y + 36), (x + 56, y + 100)], 6, cor, 0); D.membro([(x + 56, y - 14), (x + 56, y + 30)], 18, cor, 0)
    D.membro([(x + 116, y - 4), (x + 116, y + 100)], 10, cor, 0); D.ret(x + 92, y - 22, x + 146, y + 8, 6, cor, 0)
    D.membro([(x + 180, y + 4), (x + 180, y + 96)], 12, cor, 0); D.elipse(x + 180, y + 100, 16, 16, cor, 0); D.furo(x + 180, y + 108, 7)

@functools.lru_cache(maxsize=4)
def fundo_oficina(w, h, variante=0):
    D = Des(w, h, fundo=PAREDE + (255,))
    D.im.alpha_composite(reticula(w * S, h * S, PAREDE_S, 26, "baixo", 0.6))
    px = 470 if variante == 0 else 40
    D.ret(px, 34, px + 390, 300, 10, (255, 250, 236), 7)                                             # painel de ferramentas
    for i in range(7):
        for j in range(5): D.elipse(px + 30 + i * 55, 62 + j * 52, 3, 3, (206, 196, 170), 0)
    _ferramentas(D, px + 60, 90); _ferramentas(D, px + 160, 190, (60, 70, 96))
    D.ret(-10, h - 300, w + 10, h + 10, 0, CHAO, 0)                                            # chão
    D.linha([(-10, h - 300), (w + 10, h - 300)], 7)
    D.im.alpha_composite(reticula(w * S, 300 * S, CHAO_S, 22, "baixo", 0.6), (0, (h - 300) * S))
    return D.out()

@functools.lru_cache(maxsize=2)
def lampada():
    D = Des(220, 230)
    D.linha([(110, 0), (110, 120)], 6)
    D.forma([(110, 104), (150, 122), (190, 186), (30, 186), (70, 122)], AZUL_ESC, 7, suave=False)
    D.elipse(110, 192, 30, 20, (255, 244, 200), 6)
    return D.out()

@functools.lru_cache(maxsize=2)
def luz_lampada():
    w, h = 620, 700; D = Des(w, h)
    D.forma([(280, 0), (340, 0), (600, 700), (20, 700)], (255, 246, 206), 0)
    im = D.out(); a = im.getchannel("A").point(lambda v: int(v * 0.34)); im.putalpha(a)
    ret_ = reticula(w, h, (255, 252, 232), 18, "cima", 0.6); m = ImageChops.multiply(ret_.getchannel("A"), D.out().getchannel("A")); ret_.putalpha(m)
    im.alpha_composite(ret_); return im

@functools.lru_cache(maxsize=2)
def bancada(w=900, h=300):
    """bancada de madeira com caixa de ferramentas, almotolia e pano. A camada tem 100 px de folga em cima (tampo em y 144)."""
    D = Des(w, h + 100, oy=100)
    D.forma([(-10, 44), (w + 10, 44), (w + 10, 100), (-10, 100)], MADEIRA, 7)
    D.forma([(-10, 100), (w + 10, 100), (w + 10, h + 10), (-10, h + 10)], MADEIRA_S, 7)
    D.im.alpha_composite(reticula(w * S, (h - 100) * S, (150, 108, 66), 22, "baixo", 0.6), (0, 203 * S))
    for x in (120, 430, 700): D.linha([(x, 70), (x + 90, 70)], 4, MADEIRA_S)
    D.linha([(-10, 100), (w + 10, 100)], 7)
    D.ret(676, -60, 744, -20, 12, ESCURO, 6); D.ret(690, -46, 730, -24, 6, CEU, 0)              # alça
    D.ret(600, -26, 820, 50, 10, AZUL_ESC, 7); D.ret(600, -26, 820, 2, 8, NAVY2, 6); D.ret(696, 4, 724, 22, 4, ACO, 4)
    D.linha([(128, -34), (128, -58), (176, -84)], 7)
    D.forma([(96, 48), (96, -14), (116, -34), (140, -34), (160, -14), (160, 48)], ACO, 6, sombra=(-12, 0), cor_s=ACO_S)
    D.ret(104, 2, 152, 26, 4, AZUL, 4)
    D.forma([(250, 50), (262, 18), (300, 26), (330, 10), (368, 30), (384, 50)], LIMAO, 6)
    return D.out()

@functools.lru_cache(maxsize=2)
def vela_grande(k=1.0):
    """vela de ignição (de pé), 120x300."""
    D = Des(120 * k, 300 * k, k)
    D.ret(50, 4, 70, 40, 4, ACO, 5); D.ret(42, 36, 78, 130, 8, (244, 244, 240), 6)
    for i in range(4): D.linha([(42, 56 + i * 18), (78, 56 + i * 18)], 4)
    D.forma([(30, 130), (90, 130), (96, 150), (90, 170), (30, 170), (24, 150)], ACO, 6)
    D.ret(40, 170, 80, 250, 4, ACO_S, 6)
    for i in range(5): D.linha([(40, 184 + i * 13), (80, 190 + i * 13)], 3)
    D.linha([(60, 250), (60, 272)], 8); D.linha([(60, 284), (84, 284), (84, 252)], 6)
    return D.out()

@functools.lru_cache(maxsize=4)
def caixa_peca(i=0):
    """caixa de papelão de peça, sem marca; i muda o desenho da tampa."""
    D = Des(250, 170); cor = (226, 190, 132); cs = (190, 148, 96)
    D.forma([(10, 40), (240, 40), (240, 160), (10, 160)], cor, 7, sombra=(-30, 0), cor_s=cs)
    D.forma([(10, 40), (36, 10), (226, 10), (240, 40)], (240, 210, 156), 7)
    D.linha([(125, 10), (125, 70)], 5); D.ret(100, 60, 150, 84, 4, PAPEL, 4)
    if i == 0: D.elipse(70, 116, 26, 26, None, 6); D.elipse(70, 116, 9, 9, INK, 0)
    elif i == 1: D.ret(44, 96, 96, 140, 8, cs, 5); D.linha([(54, 104), (54, 132)], 4); D.linha([(70, 104), (70, 132)], 4); D.linha([(86, 104), (86, 132)], 4)
    else: D.forma([(46, 138), (70, 92), (94, 138)], cs, 5)
    return D.out()

@functools.lru_cache(maxsize=2)
def nota_fita(comp=980, larg=270):
    """Nota comprida, sem valores: só linhas rabiscadas."""
    D = Des(larg + 30, comp + 30); rng = np.random.default_rng(4)
    zig = [(10 + i * (larg / 12), comp + (10 if i % 2 else -6)) for i in range(13)]
    pts = [(10, 0), (10 + larg, 0)] + zig[::-1]
    D.forma([(x + 9, y + 9) for x, y in pts], INK, 0); D.forma(pts, (255, 254, 248), 6)
    D.linha([(40, 46), (150, 46)], 12, INK); D.linha([(40, 78), (210, 78)], 5, (150, 156, 170))
    y = 128
    while y < comp - 60:
        a = rng.uniform(70, 130); D.linha([(40, y), (40 + a, y)], 8, (92, 100, 122)); D.linha([(larg - 62, y), (larg - 22, y)], 8, (170, 176, 190))
        y += 38
        if rng.random() < 0.22: D.linha([(40, y - 14), (larg - 22, y - 14)], 3, (200, 204, 214)); y += 14
    return D.out()

@functools.lru_cache(maxsize=4)
def alerta_tri(tam=150):
    D = Des(tam + 30, tam + 30); t = tam
    pts = [(t / 2 + 10, 10), (t + 6, t - 6), (14, t - 6)]
    D.forma([(x + 8, y + 9) for x, y in pts], INK, 8); D.forma(pts, ALERTA, 8)
    D.membro([(t / 2 + 10, t * 0.38), (t / 2 + 10, t * 0.62)], t * 0.09, BRANCO, 0); D.elipse(t / 2 + 10, t * 0.79, t * 0.06, t * 0.06, BRANCO, 0)
    return D.out()

@functools.lru_cache(maxsize=4)
def gota(tam=60):
    D = Des(tam, int(tam * 1.5)); t = tam
    D.forma([(t / 2, 4), (t * 0.86, t * 0.86), (t * 0.74, t * 1.3), (t / 2, t * 1.42), (t * 0.26, t * 1.3), (t * 0.14, t * 0.86)], (214, 236, 255), 5, suave=True, sombra=(-8, 0), cor_s=AZUL_CLARO)
    return D.out()

@functools.lru_cache(maxsize=4)
def carimbo_nao(r=170):
    """risco de alerta: círculo cortado, vermelho (alerta), com contorno de nanquim."""
    n = 2 * r + 60; m = Image.new("L", (n * S, n * S), 0); d = ImageDraw.Draw(m); c = n * S / 2
    d.ellipse((c - r * S, c - r * S, c + r * S, c + r * S), fill=255); d.ellipse((c - (r - 34) * S, c - (r - 34) * S, c + (r - 34) * S, c + (r - 34) * S), fill=0)
    a = math.radians(45); dx, dy = math.cos(a) * (r - 14) * S, math.sin(a) * (r - 14) * S
    d.line([(c - dx, c - dy), (c + dx, c + dy)], fill=255, width=34 * S)
    ad, _ = adesivo(m, ALERTA, 6, (7, 8)); return ad.resize((ad.width // S, ad.height // S), Image.LANCZOS)

@functools.lru_cache(maxsize=4)
def estrelinha(r=26, cor=LIMAO):
    D = Des(2 * r + 16, 2 * r + 16); c = r + 8
    pts = [(c + (r if i % 2 == 0 else r * 0.36) * math.cos(math.pi * i / 4 - math.pi / 2), c + (r if i % 2 == 0 else r * 0.36) * math.sin(math.pi * i / 4 - math.pi / 2)) for i in range(8)]
    D.forma(pts, cor, 5); return D.out()


@functools.lru_cache(maxsize=8)
def anel(w, h, cor=LIMAO, lw=8, raio=26):
    """anel desenhado por fora do trecho da tela (o miolo w x h fica livre: nada do print é coberto)."""
    m = lw + 8; D = Des(w + 2 * m + 20, h + 2 * m + 20); o = 10
    D.d.rounded_rectangle((o * S, o * S, (o + w + 2 * m) * S, (o + h + 2 * m) * S), (raio + m) * S, outline=INK + (255,), width=m * S)
    D.d.rounded_rectangle(((o + 4) * S, (o + 4) * S, (o + w + 2 * m - 4) * S, (o + h + 2 * m - 4) * S), (raio + m - 4) * S, outline=tuple(cor) + (255,), width=lw * S)
    return D.out()

@functools.lru_cache(maxsize=4)
def anel_alerta(r=80):
    D = Des(2 * r + 40, 2 * r + 40); c = r + 20
    D.elipse(c, c, r + 4, r + 4, None, 17); D.elipse(c, c, r, r, None, 9, ALERTA); return D.out()

@functools.lru_cache(maxsize=8)
def espelho(quem, pose, k):
    return (mecanico if quem == "mec" else motociclista)(pose, k).transpose(Image.FLIP_LEFT_RIGHT)


PIVO = {("mec", "pergunta"): (462, 356), ("mec", "joinha"): (462, 356), ("mot", "fala"): (462, 372), ("mot", "confuso"): (584, 346)}

@functools.lru_cache(maxsize=32)
def _parte(quem, pose, k, parte):
    return (mecanico if quem == "mec" else motociclista)(pose, k, parte)

@functools.lru_cache(maxsize=32)
def _braco(quem, pose, k):
    """recorte do braço ativo com folga pra girar: (camada, origem na prancha do boneco)."""
    br = _parte(quem, pose, k, "braco"); bb = br.getbbox(); f = int(70 * k)
    cx = (max(0, bb[0] - f), max(0, bb[1] - f), min(br.width, bb[2] + f), min(br.height, bb[3] + f))
    return br.crop(cx), (cx[0], cx[1])

def boneco(im, quem, pose, k, x, y, ang=0.0, flip=False):
    """cola o boneco com o braço ativo girado `ang` graus em torno do ombro/cotovelo (movimento interno do quadro)."""
    piv = PIVO.get((quem, pose))
    if piv is None: lay = _parte(quem, pose, k, "tudo")
    else:
        br, (ox, oy) = _braco(quem, pose, k)
        if abs(ang) >= 0.05: br = br.rotate(ang, resample=Image.BICUBIC, center=(piv[0] * k - ox, piv[1] * k - oy))
        lay = _parte(quem, pose, k, "corpo").copy(); lay.alpha_composite(br, (ox, oy))
    if flip: lay = lay.transpose(Image.FLIP_LEFT_RIGHT)
    mm.cola(im, lay, x, y)


# =====================================================================================
#  página de gibi: papel, tiras de cenário, requadros, balões, recordatório (legenda)
# =====================================================================================
PX0, PY0, PW, PH = 90, 320, 900, 1170          # requadro cheio (a mancha da página)
BORDA, CALHA, SOMBRA = 9, 12, (10, 12)
CX_LEG, Y_LEG = 540, 530                       # recordatório centrado aqui: 1 linha y 472-588, 2 linhas y 438-622 (cabe no 1:1)

def emoldura(arte, calha=False):
    """requadro: borda preta grossa, calha branca (nos quadros sobrepostos) e sombra em bloco."""
    w, h = arte.size; g = CALHA if calha else 0
    out = Image.new("RGBA", (w + 2 * g + SOMBRA[0], h + 2 * g + SOMBRA[1]), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rectangle((SOMBRA[0], SOMBRA[1], out.width - 1, out.height - 1), fill=INK + (255,))
    if g: d.rectangle((0, 0, w + 2 * g - 1, h + 2 * g - 1), fill=(255, 253, 246, 255))
    out.paste(arte, (g, g)); d.rectangle((g, g, g + w - 1, g + h - 1), outline=INK + (255,), width=BORDA)
    return out

def poe_quadro(pg, arte, x0, y0, tl, ang=0.0, calha=False, sentido=1, esc=1.0):
    """o quadro entra com impacto: vem grande e girado, bate, amassa de leve e assenta."""
    if tl < 0: return
    lay = emoldura(arte, calha); p = ease(tl / 0.24)
    k = (1 + 0.42 * (1 - p) - 0.03 * math.sin(clamp((tl - 0.2) / 0.22) * math.pi)) * esc
    g = ang + sentido * 6 * (1 - p)
    mm.cola_centro(pg, lay, x0 + arte.width / 2 + SOMBRA[0] / 2, y0 + arte.height / 2 + SOMBRA[1] / 2, clamp(tl / 0.06), k, g)

def poe_balao(pg, bal, ponta, tl, sai=-1.0, vivo=0.0):
    """balão estoura a partir da ponta do rabicho; em `sai` >= 0 ele some em corte (2 quadros maiorzinho e pronto)."""
    lay, anc, _ = bal
    if tl < 0 or sai >= 0.066: return
    k = mola(prog(tl, 0, 0.36)) if tl < 0.36 else 1.0 + 0.012 * math.sin(tl * 5.5) * vivo
    if sai >= 0: k *= 1.07
    if k < 0.03: return
    mm.cola(pg, mm.escala(lay, k) if abs(k - 1) > 0.002 else lay, ponta[0] - anc[0] * k, ponta[1] - anc[1] * k)

def caixa_balao(bal, ponta):
    lay, anc, cx = bal; ox, oy = ponta[0] - anc[0], ponta[1] - anc[1]
    return (ox + cx[0], oy + cx[1], ox + cx[2], oy + cx[3])

@functools.lru_cache(maxsize=1)
def pagina_base():
    im = Image.new("RGBA", (W, H), PAPEL + (255,)); im.alpha_composite(reticula(W, H, PAPEL_ESC, 18, "diag", 0.6))
    rng = np.random.default_rng(11)
    for y0, y1, tipo in ((52, 284, 0), (1526, 1868, 1)):
        w, h = PW, y1 - y0
        D = Des(w, h, fundo=(AZUL_ESC if tipo == 0 else PAREDE) + (255,))
        if tipo == 0:
            D.im.alpha_composite(reticula(w * S, h * S, AZUL_CLARO, 26, "bordas", 0.75))
            for i in range(16):
                y = rng.uniform(14, h - 14); x = rng.uniform(-80, w - 160); l = rng.uniform(140, 460)
                D.linha([(x, y), (x + l, y)], float(rng.choice([4, 6, 10])), BRANCO if i % 3 else INK)
        else:
            D.im.alpha_composite(reticula(w * S, h * S, PAREDE_S, 26, "cima", 0.7))
            for i in range(4): _ferramentas(D, 44 + i * 208, 70 + (i % 2) * 130, NAVY2 if i % 2 else ESCURO)
        im.alpha_composite(emoldura(D.out()), (PX0, y0))
    return im

LEG_W, LEG_TXT, LEG_TAM, LEG_PASSO = 824, 770, 60, 70      # tarja x 128-952 (+ sombra até 961); mesmo corpo em todos os blocos
LEG_ALT = {1: 116, 2: 184}                                 # altura da tarja com 1 e com 2 linhas

@functools.lru_cache(maxsize=4)
def recordatorio(h=116):
    w = LEG_W; D = Des(w + 14, h + 14)
    D.ret(9, 10, w + 9, h + 10, 0, INK, 0); D.ret(0, 0, w, h, 0, NAVY, 7)
    D.forma([(3, 3), (40, 3), (3, 40)], LIMAO, 5)                       # cantinho limão (detalhe)
    return D.out()

@functools.lru_cache(maxsize=64)
def linhas_legenda(frase):
    """1 linha se couber; senão 2 linhas equilibradas, a de cima nunca termina em artigo/preposição."""
    if mm.larg(frase, 800, LEG_TAM) <= LEG_TXT: return (frase,)
    ws = frase.split(); ops = []
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:]); la, lb = mm.larg(a, 800, LEG_TAM), mm.larg(b, 800, LEG_TAM)
        if la <= LEG_TXT and lb <= LEG_TXT: ops.append((abs(la - lb) + (400 if ws[i - 1].lower().strip(",.:") in mm.NAO_TERMINA else 0), a, b))
    assert ops, frase; _, a, b = min(ops); return (a, b)

def poe_legenda(img, t):
    """Recordatório com a fala do momento. A tarja só existe enquanto há um bloco na tela: nunca vazia, nunca com fala velha.
    O bloco entra inteiro (dá pra ler sem som), sempre no mesmo corpo (os longos em duas linhas); a palavra falada dá um pulinho."""
    for b in C.LEG:
        if not (b["ini"] <= t < b["fim"]): continue
        te, ts = t - b["ini"], b["fim"] - t
        k = 0.9 + 0.1 * mola(prog(te, 0, 0.3)) if (b["novo"] and te < 0.3) else 1.0
        al = (clamp(te / 0.07) if b["novo"] else 1.0) * (clamp(ts / 0.07) if b["some"] else 1.0)
        ls = linhas_legenda(" ".join(p["w"] for p in b["pal"])); h = LEG_ALT[len(ls)]
        mm.cola_centro(img, recordatorio(h), CX_LEG + 7, Y_LEG + 7, al, k)
        i = 0; y = Y_LEG - (len(ls) * LEG_PASSO) / 2 - 16
        for l in ls:
            x = W / 2 - mm.larg(l, 800, LEG_TAM) / 2
            for _ in l.split():
                p = b["pal"][i]; i += 1
                dt = t - (p["t0"] - 0.04); pulo = 7 * math.sin(math.pi * dt / 0.24) if 0 <= dt < 0.24 else 0.0
                lw = mm.larg(p["w"], 800, LEG_TAM)
                mm.texto(img, p["w"], x + lw / 2, y - pulo, 800, LEG_TAM, BRANCO, al, DESTAQUE, LIMAO, "m", True, 1.0, 5)
                x += mm.larg(p["w"] + " ", 800, LEG_TAM)
            y += LEG_PASSO
        return


# =====================================================================================
#  artes dos quadros (compostas por quadro a partir das camadas em cache)
# =====================================================================================
def _raios_piscando(im, tl, cx, cy, cor, forca, n=40, r0=0.42, fps=7):
    if forca <= 0.01: return
    mm.cola(im, raios(im.width, im.height, cx, cy, cor, n, r0, 1 + int(tl * fps) % 3), 0, 0, forca)

def _empurra(im, tl, forca=0.06, dur=3.2):
    """a câmera chega devagar (movimento contínuo dentro do quadro)."""
    k = 1 + forca * ease_io(prog(tl, 0.25, dur))
    if k < 1.002: return im
    g = im.resize((int(im.width * k), int(im.height * k)), Image.BILINEAR); x = (g.width - im.width) // 2; y = int((g.height - im.height) * 0.42)
    return g.crop((x, y, x + im.width, y + im.height))

def arte_H1(tl):
    """Gancho G1: o mecânico (parceiro) na oficina, moto no cavalete, bancada."""
    w, h = PW, PH; im = fundo_oficina(w, h, 0).copy(); osc = math.sin(tl * 1.9)
    pisca = 0.3 if (int(tl * 12) % 31) in (9, 11) else 1.0                     # piscada da lâmpada
    bal = 12 * math.sin(tl * 2.1)                                              # a lâmpada balança
    mm.cola(im, luz_lampada(), 240 - 310 + bal * 2.2, 196, 0.95 * pisca)
    _raios_piscando(im, tl, 330, 430, BRANCO, 0.5 * (1 - prog(tl, 0.3, 0.9)) + 0.5, fps=9)
    mm.cola(im, lampada(), 130 + bal, 0)
    mm.cola(im, moto(0.55), 404 + 9 * osc, 598)
    boneco(im, "mec", "pergunta", 1.0, 22 - 8 * osc, 250 + 6 * math.sin(tl * 3.1), 2.5 * math.sin(tl * 5.2))
    mm.cola(im, bancada(), 0 + 5 * osc, 770)
    return _empurra(im, tl)

def arte_H2(tl):
    """Gancho G2: o motociclista chega com a moto e solta a frase."""
    w, h = PW, PH; im = fundo_oficina(w, h, 0).copy(); osc = math.sin(tl * 1.9)
    _raios_piscando(im, tl, 480, 540, BRANCO, 0.5 * (1 - prog(tl, 0.3, 0.9)) + 0.5, fps=9)
    boneco(im, "mot", "fala", 1.0, 168 - 8 * osc, 334 + 6 * math.sin(tl * 3.1), 7 * math.sin(tl * 4.6))
    mm.cola(im, moto(1.3, False), -170 + 9 * osc, 612)
    return _empurra(im, tl)

@functools.lru_cache(maxsize=2)
def _base_A():
    w, h = 860, 550; im = Image.new("RGBA", (w, h), AZUL + (255,))
    im.alpha_composite(reticula(w, h, AZUL_ESC, 20, "radial", 1.0, cx=0.68, cy=0.36)); return im

def arte_A(tl, com_balao):
    """Quadro do motociclista sem saber o que pedir: suor e interrogação."""
    im = _base_A().copy()
    _raios_piscando(im, tl, 584, 200, AZUL_ESC, 0.9, 34, 0.5, 6)
    boneco(im, "mot", "confuso", 0.82, 336 + 2.5 * math.sin(tl * 21), 46, 3.5 * math.sin(tl * 15))
    g = gota(46); g2 = gota(34)
    for i, (gg, x0, y0, dx, dy) in enumerate(((g, 470, 150, -10, 130), (g2, 446, 96, -46, 70), (g2, 716, 250, 30, 90))):
        ph = (tl * 0.85 + i * 0.37) % 1
        mm.cola(im, gg, x0 + dx * ph, y0 + dy * ph * ph, math.sin(math.pi * ph) ** 0.6)
    marcas = [(86, 70, 190, -12, 0.3), (268, 30, 120, 9, 0.5), (746, 214, 124, 12, 0.7)]
    for x, y, tam, gr, t0 in marcas:
        if tl >= t0:
            k = mola(prog(tl, t0, 0.4)) if tl < t0 + 0.4 else 1.0; lay = letreiro("?", tam, BRANCO, gr)
            mm.cola_centro(im, lay, x + lay.width / 2, y + lay.height / 2 + 5 * math.sin(tl * 3 + x), 1.0, k)
    return im

@functools.lru_cache(maxsize=1)
def _base_B():
    w, h = PW, PH; D = Des(w, h, fundo=CEU + (255,))
    D.im.alpha_composite(reticula(w * S, h * S, AZUL_CLARO, 26, "diag", 0.7))
    D.forma([(-10, 1086), (w + 10, 1086), (w + 10, h + 10), (-10, h + 10)], MADEIRA_S, 7)
    D.forma([(-10, 1040), (w + 10, 1040), (w + 10, 1090), (-10, 1090)], MADEIRA, 7)
    return D.out()

@functools.lru_cache(maxsize=1)
def _maquina():
    """impressora da nota (só a boca aparece debaixo do recordatório)."""
    D = Des(380, 150); D.ret(8, 8, 372, 142, 18, ESCURO, 7); D.ret(40, 104, 340, 124, 6, INK, 0); D.elipse(330, 50, 10, 10, LIMAO, 4)
    return D.out()

def arte_B(tl):
    """'Você paga pelo que não precisava': a nota comprida (sem valores) e a pilha de peças."""
    im = _base_B().copy(); nota = nota_fita()
    L = lerp(330, 950, ease_io(prog(tl, 0.2, 2.4))); corte = int(980 - L)
    mm.cola(im, nota.crop((0, corte, nota.width, nota.height)), 112 + 3 * math.sin(tl * 2.6), 296)
    mm.cola(im, _maquina(), 72, 184)
    boneco(im, "mot", "confuso", 0.95, 300 + 2.5 * math.sin(tl * 21), 304, 3.5 * math.sin(tl * 15), True)
    g = gota(44)
    for i, (x0, y0, dx, dy) in enumerate(((742, 420, 16, 120), (770, 370, 44, 60))):
        ph = (tl * 0.85 + i * 0.4) % 1; mm.cola(im, g, x0 + dx * ph, y0 + dy * ph * ph, math.sin(math.pi * ph) ** 0.6)
    for i, (x, y, t0) in enumerate(((566, 884, 0.45), (628, 734, 0.9), (584, 584, 1.35))):
        if tl >= t0:
            p = prog(tl, t0, 0.28); am = 1 - 0.06 * math.sin(clamp((tl - t0 - 0.24) / 0.2) * math.pi)
            cx_ = caixa_peca(i); cx_ = cx_ if am > 0.995 else cx_.resize((cx_.width, int(cx_.height * am)), Image.BICUBIC)
            mm.cola(im, cx_, x, y - 620 * (1 - p) ** 2 + (caixa_peca(i).height - cx_.height))
    return im

@functools.lru_cache(maxsize=1)
def _base_C():
    w, h = 860, 520; im = Image.new("RGBA", (w, h), NAVY2 + (255,))
    im.alpha_composite(reticula(w, h, AZUL, 20, "radial", 1.0, cx=0.55, cy=0.54))
    m = moto(1.9, False); mm.cola(im, m, 470 - int(592 * 1.9), 280 - int(285 * 1.9)); return im

def arte_C(tl):
    """'Ou esquece o que precisava': a vela esquecida na moto, com o alerta."""
    im = _base_C().copy()
    _raios_piscando(im, tl, 470, 280, INK, 0.28, 30, 0.62, 6)
    if tl >= 0.25:
        k = (mola(prog(tl, 0.25, 0.4)) if tl < 0.65 else 1.0) * (1 + 0.07 * math.sin(tl * 7.5))
        an = anel_alerta(84); mm.cola_centro(im, an, 470, 280, 1.0, k)
    if tl >= 0.45:
        k = mola(prog(tl, 0.45, 0.45)) if tl < 0.9 else 1.0; tri = alerta_tri(170)
        mm.cola_centro(im, tri, 676, 150, 1.0, k, 6 * math.sin(tl * 5.2))
    return im


# ---------- o quadro do app: celular real (mm.celular) com a tela real inteira ----------
# Página do app em dois requadros: em cima a tira do recordatório (a legenda nunca cobre a tela do app),
# embaixo o quadro do celular. O aparelho entra inteiro (y 638-1464) e só depois a câmera chega perto.
TIRA_H = 328                                   # tira de cima: y 320-648
APP_Y0, APP_H = 668, 822                       # quadro do app: y 668-1490
L0 = 366                                       # celular inteiro: y ~690-1466
LZ = 836
FOCO = dict(inteiro=(L0, 1278.0, 410.0), tri=(LZ, 1017.0, 415.0), manual=(LZ, 570.0, 410.0))   # (largura, y da tela em foco, y no quadro)
ANEIS = dict(oleo=(74, 556, 1104, 776), fluido=(74, 1268, 1104, 1484), vela=(74, 1008, 1104, 1228), manual=(36, 412, 1010, 728))
ROLA = 1000        # rolagem da Lista para revisão em que óleo, vela e fluido ficam juntos na tela (px da captura)
T_FOCO = 0.55

@functools.lru_cache(maxsize=6)
def _cel(nome, rolar, larg):
    return mm.celular(mm.tela(nome, rolar), larg)

@functools.lru_cache(maxsize=1)
def _base_APP():
    w, h = PW, APP_H; yy = np.linspace(0, 1, h)[:, None, None]
    arr = np.array(AZUL_ESC)[None, None, :] * (1 - yy) + np.array(NAVY)[None, None, :] * yy
    im = Image.fromarray(np.repeat(arr, w, axis=1).astype(np.uint8), "RGB").convert("RGBA")
    im.alpha_composite(reticula(w, h, AZUL, 22, "radial", 1.0, cx=0.5, cy=0.5)); return im

@functools.lru_cache(maxsize=1)
def _base_TIRA():
    w, h = PW, TIRA_H; D = Des(w, h, fundo=AZUL_ESC + (255,)); rng = np.random.default_rng(5)
    D.im.alpha_composite(reticula(w * S, h * S, AZUL_CLARO, 24, "bordas", 0.8))
    for i in range(9):
        y = rng.uniform(14, 100); x = rng.uniform(-60, w - 200); D.linha([(x, y), (x + rng.uniform(140, 420), y)], float(rng.choice([4, 6, 9])), BRANCO if i % 3 else INK)
    return D.out()

def arte_TIRA(tl):
    im = _base_TIRA().copy(); _raios_piscando(im, tl, 450, 210, AZUL_CLARO, 0.45, 36, 0.9, 7)
    for j, (x, y, r) in enumerate(((66, 58, 22), (838, 62, 26), (760, 34, 14))):
        mm.cola_centro(im, estrelinha(r), x, y, 1.0, 0.75 + 0.25 * math.sin(tl * 6 + j * 2), tl * 50 + j * 30)
    return im

def _seq_foco(c):
    return [(-99.0, "inteiro"), (c.T_zoom, "tri"), (c.T_man - 0.04, "manual")]

def estado_cel(c, t):
    """(largura, y da tela em foco, y do quadro onde ele fica), interpolado entre os focos."""
    seq = _seq_foco(c); i = max(j for j, (t0, _) in enumerate(seq) if t >= t0)
    a = FOCO[seq[i - 1][1]] if i > 0 else FOCO["inteiro"]; b = FOCO[seq[i][1]]
    p = ease_io((t - seq[i][0]) / T_FOCO) if i > 0 else 1.0
    L, ys, yt = (lerp(x, y, p) for x, y in zip(a, b))
    der = 60 * ease_io(prog(t, c.T_troc, c.T_man - c.T_troc))          # a câmera desce devagar pela lista
    if seq[i][1] == "tri": ys += der
    elif seq[i][1] == "manual": ys += der * (1 - p)
    return (L, ys, yt), seq, i, p

def geo_cel(L, ys, yt):
    L = int(round(L)); bd = max(8, int(L * 0.026)); s = (L - 2 * bd) / mm.TELA_W
    return L, bd, s, PW / 2 - L / 2, yt - (bd + ys * s)

def aneis_tempo(c):
    """cada destaque acende no começo da palavra-chave (um tico antes) e fica até o próximo: nenhum dura menos de ~0,8 s."""
    return [("oleo", max(c.T_zoom + 0.34, c.T_troc - 0.14)), ("fluido", c.T_flu - 0.14), ("vela", c.T_vela - 0.14)]

def arte_APP(t):
    c = C; tl = t - (c.T_P3 + 0.17); im = _base_APP().copy()
    _raios_piscando(im, tl, 450, 410, AZUL_CLARO, 0.34, 44, 0.5, 6)
    te = t - c.T_cel
    if te < 0: return im
    (L, ys, yt), seq, i, p = estado_cel(c, t); nome = seq[i][1]
    if i == 0: L += 6 * ease_io(prog(te, 0.8, 2.2)); yt += 3 * math.sin(te * 1.7)       # respira enquanto apresenta
    if nome == "manual": L += 18 * ease_io(prog(t, c.T_man + 0.4, 2.6))                 # empurrão lento no fim
    Lf = L; L, bd, s, x0, y0 = geo_cel(L, ys, yt)
    rol = int(round(1 + (ROLA - 1) * ease_io(prog(t, c.T_zoom - 0.2, 0.5))))
    tm = t - (c.T_man - 0.04)
    if tm < 0: cel = _cel("10-lista-revisao", rol, L)
    elif tm < 0.34:                                                                      # a tela troca empurrando (como no app)
        q = ease_io(tm / 0.34); dx = int(mm.TELA_W * q)
        tela = Image.new("RGB", (mm.TELA_W, mm.TELA_H)); tela.paste(mm.tela("10-lista-revisao", rol), (-dx, 0)); tela.paste(mm.tela("13-conheca-moto", 1), (mm.TELA_W - dx, 0))
        cel = mm.celular(tela, L)
    else: cel = _cel("13-conheca-moto", 1, L)
    e = mm.entrada_celular(te)
    if te < 1.0:
        cel = mm.escala(mm.perspectiva(cel, e["ang_y"]), e["k"]) if te < 0.95 else cel
        x0 = PW / 2 - cel.width / 2; y0 = y0 + (L * 2.107 - cel.height) / 2 + e["dy"]
    sm = Image.new("RGBA", cel.size, INK + (255,)); sm.putalpha(cel.getchannel("A"))    # sombra em bloco
    mm.cola(im, sm, x0 + 13, y0 + 15, e["alpha"]); mm.cola(im, cel, x0, y0, e["alpha"])
    c.caixa_cel = (PX0 + x0, APP_Y0 + y0, PX0 + x0 + cel.width, APP_Y0 + y0 + cel.height)
    sf = (LZ - 2 * int(LZ * 0.026)) / mm.TELA_W
    def poe_anel(chave, t_on, cor, pulsa):
        ax0, ay0, ax1, ay1 = ANEIS[chave]; an = anel(int((ax1 - ax0) * sf), int((ay1 - ay0) * sf), cor)
        k = (1 + (0.012 * math.sin((t - t_on) * 7) * clamp((t - t_on - 0.15) / 0.2) if pulsa else 0)) * (Lf / LZ)
        mm.cola_centro(im, an, x0 + bd + (ax0 + ax1) / 2 * s, y0 + bd + (ay0 + ay1) / 2 * s, clamp((t - t_on) / 0.1), k)
    if nome == "tri":                                                                    # anel por fora do item que a fala cita
        at = [(k_, t_) for k_, t_ in aneis_tempo(c) if t >= t_]
        for j, (k_, t_) in enumerate(at): poe_anel(k_, t_, LIMAO if j == len(at) - 1 else BRANCO, j == len(at) - 1)
    elif nome == "manual":
        if t >= c.T_man + 0.26: poe_anel("manual", c.T_man + 0.26, LIMAO, True)
    elif te > 0.95 and c.T_anel_lista <= t < c.T_zoom - 0.2:                            # "a lista pronta": anel no título real
        ax0, ay0, ax1, ay1 = 36, 418, 730, 596; s0 = (L0 - 2 * max(8, int(L0 * 0.026))) / mm.TELA_W; tq = t - c.T_anel_lista
        an = anel(int((ax1 - ax0) * s0), int((ay1 - ay0) * s0), lw=6, raio=16)
        k = (1 + 0.014 * math.sin(tq * 6) * clamp((tq - 0.15) / 0.2)) * (Lf / L0)
        mm.cola_centro(im, an, x0 + bd + (ax0 + ax1) / 2 * s, y0 + bd + (ay0 + ay1) / 2 * s, clamp(tq / 0.1), k)
    return im

def arte_F(tl, tb, tg=-1.0):
    """Quadro final: mecânico fazendo joinha, motociclista confiante com a lista no celular."""
    w, h = PW, PH; im = fundo_oficina(w, h, 0).copy(); osc = math.sin(tl * 1.9)
    pisca = 0.3 if (int(tl * 12) % 31) in (9, 11) else 1.0; bal = 12 * math.sin(tl * 2.1)
    mm.cola(im, luz_lampada(), 240 - 310 + bal * 2.2, 196, 0.95 * pisca)
    _raios_piscando(im, tl, 470, 620, BRANCO, 0.4 * (1 - prog(tl, 0.3, 0.9)) + 0.45, fps=9)
    mm.cola(im, lampada(), 130 + bal, 0)
    sobe = -26 * (1 - ease(prog(tl, 0.25, 0.4))) + 5 * math.sin(tl * 6.5) * clamp((tl - 0.7) / 0.3)
    boneco(im, "mec", "joinha", 0.92, 372 + 6 * osc, 404 + 5 * math.sin(tl * 3.1 + 1), sobe, True)
    mm.cola(im, _parte("mot", "confiante", 0.92, "corpo" if tg >= 0.1 else "tudo"), -44 - 6 * osc, 424 + 5 * math.sin(tl * 3.1))
    if tb >= 0:                                                                          # brilho do joinha (só desenho)
        for j, (x, y, r, t0) in enumerate(((452, 520, 30, 0.0), (530, 640, 20, 0.12), (404, 596, 18, 0.22), (560, 536, 24, 0.3))):
            if tb >= t0:
                k = (mola(prog(tb, t0, 0.35)) if tb < t0 + 0.35 else 1.0) * (0.8 + 0.2 * math.sin(tb * 9 + j * 2))
                mm.cola_centro(im, estrelinha(r), x, y, 1.0, k, tb * 40 + j * 30)
    return _empurra(im, tl, 0.04, 2.6)

G_W, G_H, G_Y = 860, 410, 1040

@functools.lru_cache(maxsize=1)
def _base_G():
    w, h = G_W, G_H; D = Des(w, h, fundo=AZUL + (255,))
    D.im.alpha_composite(reticula(w * S, h * S, AZUL_ESC, 20, "radial", 1.0, cx=0.3, cy=0.45))
    D.ret(-10, h - 40, w + 10, h + 10, 0, CHAO, 0); D.linha([(-10, h - 40), (w + 10, h - 40)], 7)
    return D.out()

def arte_G(tl):
    """'Leve a lista na próxima revisão': a moto chega e o celular (tela real, inteiro) vem junto."""
    im = _base_G().copy()
    _raios_piscando(im, tl, 706, 200, AZUL_ESC, 0.9, 34, 0.5, 7)
    xm = lerp(-520, 60, ease(prog(tl, 0.12, 0.55))) + 7 * math.sin(tl * 2.4)
    d = ImageDraw.Draw(im)
    for j in range(5):                                                                   # riscos de velocidade atrás da moto
        ph = (tl * 1.7 + j * 0.31) % 1; y = 80 + j * 50; x = xm + 10 - 220 * ph
        d.line((x - 110, y, x, y), fill=BRANCO + (255,), width=6 if j % 2 else 9)
    mm.cola(im, moto(0.6, False), xm - 30, 44 + 2.5 * math.sin(tl * 17))
    if tl >= 0.3:
        cel = _cel("10-lista-revisao", 1, 160); ang = -5 + 3.5 * math.sin(tl * 2.3)
        lay = Image.new("RGBA", (cel.width + 40, cel.height + 40), (0, 0, 0, 0))
        sm = Image.new("RGBA", cel.size, INK + (255,)); sm.putalpha(cel.getchannel("A")); lay.alpha_composite(sm, (28, 30)); lay.alpha_composite(cel, (18, 18))
        k = mola(prog(tl, 0.3, 0.42)) if tl < 0.72 else 1.0
        mm.cola_centro(im, lay, 706, 200 + 4 * math.sin(tl * 3.1), 1.0, k, ang)
        for j, (x, y, r) in enumerate(((590, 70, 22), (816, 110, 18), (592, 320, 16))):
            mm.cola_centro(im, estrelinha(r), x, y, clamp((tl - 0.5 - j * 0.1) / 0.1), 0.75 + 0.25 * math.sin(tl * 8 + j * 2), tl * 50 + j * 30)
    return im


# =====================================================================================
#  páginas
# =====================================================================================
def ponta_em(bal, x0, y0):
    """ponta do rabicho para o balão (parte visível) começar em (x0, y0) da página."""
    bb = bal[0].getbbox(); return (x0 - bb[0] + bal[1][0], y0 - bb[1] + bal[1][1])

ESC_IN = 0.94                                  # insets sobrepostos: recuados pra dentro da moldura do quadro grande
BAL_Q = balao(("?",), 124, (0.8, 1, 50, 46))                         # G1: balão só com o desenho da interrogação
BAL_H2 = balao(("Dá uma olhada", "geral"), 64, (0.62, 1, 16, 70))     # G2: a própria fala do gancho, igual ao roteiro
TIP_Q, TIP_H2 = ponta_em(BAL_Q, 150, 646), ponta_em(BAL_H2, 150, 440)
R_CAR = 84
DESTAQUE = "caro|Nunca|paga|esquece|MinhaMoto|lista|fluido|vela|manual|controle|Baixe"

def pos_carimbo():
    """o risco de 'não' fica no canto de baixo do balão, fora das letras."""
    lay, anc, _ = BAL_H2; bb = lay.getbbox(); cx = caixa_balao(BAL_H2, TIP_H2); ox = TIP_H2[0] - anc[0]
    return (ox + bb[2] - 8, cx[1] + 86 + R_CAR + 14)

def pag1(t):
    c = C; pg = pagina_base().copy(); tl = t + 0.09
    poe_quadro(pg, arte_H1(tl) if c.g == "G1" else arte_H2(tl), PX0, PY0, tl)
    ta = t - c.T_A
    if ta >= 0: poe_quadro(pg, arte_A(ta, False), 110, 900, ta, -1.3, True, -1, ESC_IN)
    if c.g == "G1":
        poe_balao(pg, BAL_Q, (TIP_Q[0], TIP_Q[1] + 7 * math.sin(t * 4.2)), t - c.T_q, vivo=2.5)
        tc = t - c.T_caro
        if tc >= 0 and ta < 0:                                         # "custa caro": estouro de alerta (só desenho)
            k = (mola(prog(tc, 0, 0.4)) if tc < 0.4 else 1.0) * (1 + 0.05 * math.sin(tc * 8.5))
            mm.cola_centro(pg, explosao(88, ALERTA), 880, 872, 1.0, k, 8 * math.sin(tc * 3.3))
            ex = letreiro("!", 108, BRANCO, 6); mm.cola_centro(pg, ex, 880, 866, 1.0, k)
    else:
        sai = t - c.T_sai
        poe_balao(pg, BAL_H2, TIP_H2, t - c.T_balH, sai, vivo=1.0)
        tc = t - c.T_car
        if tc >= 0 and sai < 0.066:
            x, y = pos_carimbo(); k = (1 + 1.7 * (1 - ease(tc / 0.16))) * (1 + 0.035 * math.sin(tc * 8) * clamp((tc - 0.2) / 0.2))
            mm.cola_centro(pg, carimbo_nao(R_CAR), x, y, clamp(tc / 0.05), k, -8 - 14 * (1 - ease(tc / 0.16)))
    return pg

def pag2(t):
    c = C; pg = pagina_base().copy(); tl = t - (c.T_P2 + 0.12)
    if tl >= 0: poe_quadro(pg, arte_B(tl), PX0, PY0, tl)
    tc = t - c.T_C
    if tc >= 0: poe_quadro(pg, arte_C(tc), 110, 930, tc, 1.2, True, 1, ESC_IN)
    return pg

def pag3(t):
    c = C; pg = pagina_base().copy(); tl = t - (c.T_P3 + 0.1)
    if tl >= 0: poe_quadro(pg, arte_TIRA(tl), PX0, PY0, tl)
    if tl >= 0.07: poe_quadro(pg, arte_APP(t), PX0, APP_Y0, tl - 0.07, 0.0, False, -1)
    return pg

def pag4(t):
    c = C; pg = pagina_base().copy(); tl = t - (c.T_P4 + 0.1)
    if tl >= 0: poe_quadro(pg, arte_F(tl, t - c.T_joia, t - c.T_G), PX0, PY0, tl)
    tg = t - c.T_G
    if tg >= 0: poe_quadro(pg, arte_G(tg), 110, G_Y, tg, -1.2, True, -1, ESC_IN)
    return pg

@functools.lru_cache(maxsize=1)
def fundo_cta():
    im = mm.fundo_navy().copy()
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    I = np.maximum(np.clip((np.abs(x / W - 0.5) * 2 - 0.74) / 0.26, 0, 1), np.clip((np.abs(y / H - 0.5) * 2 - 0.70) / 0.30, 0, 1))
    passo = 24; a = math.radians(45); xr = x * math.cos(a) + y * math.sin(a); yr = -x * math.sin(a) + y * math.cos(a)
    u = (xr % passo) - passo / 2; v = (yr % passo) - passo / 2; d = np.sqrt(u * u + v * v)
    al = np.clip((passo * 0.62 * np.sqrt(I) - d) * 1.4 + 0.5, 0, 1) * (I > 0.03)
    lay = Image.new("RGBA", (W, H), AZUL + (0,)); lay.putalpha(Image.fromarray((al * 200).astype(np.uint8))); im.alpha_composite(lay)
    return im

def pag_cta(t):
    c = C; tl = max(0.0, t - c.T_CTA); im = fundo_cta().copy()
    mm.cola(im, raios(W, H, 540, 450, AZUL, 40, 0.62, 1 + int(t * 8) % 3, 255), 0, 0, 0.2 + 0.14 * ease(tl / 0.5) + 0.06 * math.sin(tl * 5))
    mm.cta(im, tl, fundo=False)
    for j, (x, y, r, t0) in enumerate(((176, 372, 28, 0.5), (906, 352, 22, 0.7), (130, 1246, 20, 1.5), (948, 1262, 26, 1.7), (232, 296, 14, 2.2), (852, 1420, 16, 2.4))):
        if tl >= t0:                                                   # estrelinhas de gibi piscando até o último quadro
            k = (mola(prog(tl, t0, 0.35)) if tl < t0 + 0.35 else 1.0) * (0.62 + 0.38 * abs(math.sin(tl * 3.4 + j * 1.3)))
            mm.cola_centro(im, estrelinha(r), x, y + 8 * math.sin(tl * 2.2 + j), 1.0, k, tl * 60 + j * 30)
    return im

VIRA = 0.36
PAGS = (pag1, pag2, pag3, pag4, pag_cta)

def desenha(t):
    c = C; marcos = c.MARCOS; i = sum(t >= m for m in marcos)
    img = PAGS[i](t) if not (i > 0 and t < marcos[i - 1] + VIRA) else None
    if img is None:                                           # virada de página: a nova entra por cima, da direita
        img = PAGS[i - 1](t); nova = PAGS[i](t); x = int(round(W * (1 - ease_io((t - marcos[i - 1]) / VIRA))))
        ImageDraw.Draw(img).rectangle((x - 18, 0, x, H), fill=INK + (255,))
        img.paste(nova.crop((0, 0, W - x, H)), (x, 0))
    poe_legenda(img, t)
    for ti in c.IMPACTOS:                                     # tremor curto na batida de cada quadro
        dt = t - ti
        if 0 <= dt < 0.26:
            amp = 10 * math.exp(-dt * 13); img = ImageChops.offset(img, int(amp * math.sin(dt * 80)), int(amp * 0.7 * math.cos(dt * 67)))
    return img


# =====================================================================================
#  tempo (tudo sai do tempo da fala), som e saída
# =====================================================================================
# blocos da legenda por fala, cortados no sentido da frase (nunca terminam em artigo/preposição)
GRUPOS = {"G1": {0: (5, 2), 1: (4, 3, 2, 4, 2, 3), 2: (5, 4, 3, 2, 2, 3, 3), 3: (3, 3), 4: (2, 4, 3)},
          "G2": {0: (2, 3, 4), 1: (4, 3, 2, 4, 2, 3), 2: (5, 4, 3, 2, 2, 3, 3), 3: (3, 3), 4: (2, 4, 3)}}

def blocos_do_roteiro(pal, g):
    """Todas as falas viram blocos de legenda. Se a contagem de palavras de uma fala não bater com o roteiro
    (texto ajustado), aquela fala cai no agrupamento automático do mm."""
    out = []
    for fala in sorted({p["fala"] for p in pal}):
        ws = [p for p in pal if p["fala"] == fala]; grupos = GRUPOS[g].get(fala)
        if not grupos or sum(grupos) != len(ws): out += mm.blocos_legenda(ws); continue
        i = 0
        for n in grupos: out.append(ws[i:i + n]); i += n
    return out

def monta_legenda(blocos, cortes, pular=()):
    """janela de cada bloco: fica até o bloco seguinte entrar (respiro curto) ou até 0,45 s depois da última palavra;
    `cortes` são instantes em que a tarja tem de sair (balão do gancho, CTA)."""
    leg = []
    vis = [b for b in blocos if id(b) not in pular]
    for i, b in enumerate(vis):
        ini = b[0]["t0"] - 0.05; fim = b[-1]["t1"] + 0.45
        if i + 1 < len(vis) and vis[i + 1][0]["t0"] - 0.05 - b[-1]["t1"] < 0.7: fim = vis[i + 1][0]["t0"] - 0.05
        for x in cortes:
            if ini < x < fim: fim = x
        leg.append(dict(pal=b, ini=max(ini, 0.0), fim=fim))
    for i, b in enumerate(leg):
        b["novo"] = i == 0 or leg[i - 1]["fim"] < b["ini"] - 0.01
        b["some"] = i + 1 == len(leg) or leg[i + 1]["ini"] > b["fim"] + 0.01
    return leg

class Ctx: pass
C = None
ATRASO = {"G1": 0.5, "G2": 0.0}                # a voz entra depois do gancho bater (G1 fecha em 25 s sem esticar o CTA)

def tempos_voz(g):
    """tempos da narração com o atraso da peça aplicado (o áudio é atrasado igual na mixagem)."""
    import copy
    tp = copy.deepcopy(voz.tempos(N, g)); d = ATRASO[g]
    if d:
        for x in tp["palavras"] + tp["falas"]: x["t0"] = round(x["t0"] + d, 3); x["t1"] = round(x["t1"] + d, 3)
    return tp

def audio_voz(c):
    a = c.tp.get("audio"); d = ATRASO[c.g]
    if not a or not d: return a
    out = os.path.join(TMP, f"voz_{c.g}_atrasada.wav")
    import subprocess; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", f"adelay={int(d * 1000)}:all=1", out], check=True)
    return out

def monta(g):
    c = Ctx(); c.g = g; tp = tempos_voz(g); c.tp = tp; f = [voz.fala_t(tp, i) for i in range(5)]
    pt = lambda s, fala: voz.palavra_t(tp, s, fala)
    c.T_A = pt("Quando", 1) - 0.06                                   # quadro "não sabe o que pedir"
    c.T_paga, c.T_esq = pt("você paga", 1), pt("ou esquece", 1)
    c.T_P2 = c.T_paga - 0.2; c.T_C = c.T_esq - 0.06
    c.T_P3 = f[2][0] - 0.2; c.T_cel = c.T_P3 + 0.22
    c.T_troc, c.T_flu, c.T_vela, c.T_man = pt("o que trocar", 2), pt("qual fluido", 2), pt("qual vela", 2), pt("direto do manual", 2)
    c.T_lista = pt("lista", 2); c.T_zoom = c.T_troc - 0.5; c.T_anel_lista = max(c.T_cel + 0.95, c.T_lista - 0.55)
    c.T_P4 = f[3][0] - 0.26; c.T_joia = pt("sem passar", 3) - 0.06
    c.T_G = f[4][0] - 0.06                                           # quadro "leve a lista"
    c.T_CTA = f[4][1] + 0.2; c.dur = round(c.T_CTA + 4.5, 3)        # o cartão vira assim que a fala termina
    c.MARCOS = [c.T_P2, c.T_P3, c.T_P4, c.T_CTA - 0.2]
    blocos = blocos_do_roteiro(tp["palavras"], g); cortes = [c.MARCOS[-1]]; pular = ()
    if g == "G1":
        c.T_q = 0.32; c.T_caro = pt("caro", 0) - 0.04; c.T_balH = c.T_car = c.T_sai = None
    else:
        c.T_balH = pt("dá uma olhada", 0) - 0.06; c.T_car = pt("geral", 0) + 0.1; c.T_sai = c.T_A - 0.1; c.T_q = c.T_caro = None
        pular = tuple(id(b) for b in blocos if b[0]["fala"] == 0 and b[0]["t0"] >= c.T_balH)   # essa parte da fala é o balão
        assert len(pular) == 1 and " ".join(p["w"] for b in blocos if id(b) in pular for p in b).lower().startswith("dá uma olhada geral")
        cortes.append(c.T_balH + 0.02)
    c.LEG = monta_legenda(blocos, cortes, pular)
    bat = 0.17                                               # o quadro bate ~0,17 s depois de começar a entrar
    c.IMPACTOS = [0.09, c.T_A + bat, c.T_P2 + 0.12 + bat, c.T_C + bat, c.T_P3 + 0.1 + bat, c.T_P4 + 0.1 + bat, c.T_G + bat] \
                 + ([c.T_car + 0.14] if c.T_car else [c.T_caro + 0.1])
    c.caixa_cel = None
    return c

def trilha_sonora(c, wav):
    sfx = [(ti - 0.03, "soco", -7) for ti in c.IMPACTOS]
    sfx += [(m - 0.02, "pagina", -6) for m in c.MARCOS]
    sfx += [(c.T_joia, "acerto", -10)]
    sfx += [(c.T_q, "pop", -6), (c.T_caro + 0.05, "alerta", -13)] if c.g == "G1" else [(c.T_balH, "pop", -6), (c.T_sai, "pop", -9)]
    sfx += [(c.T_cel, "whoosh", -10), (c.T_cel + 0.6, "notificacao", -12), (c.T_anel_lista, "pop", -11), (c.T_zoom, "whoosh_desce", -13)]
    sfx += [(tt, "clique", -8) for _, tt in aneis_tempo(c)] + [(c.T_man - 0.04, "whoosh", -14), (c.T_man + 0.26, "clique", -8)]
    sfx += [(c.T_C + 0.45, "alerta", -13), (c.T_G + 0.3, "pop", -9), (c.T_CTA + 1.05, "pop", -9), (c.T_CTA + 1.95, "clique", -6), (c.T_CTA + 0.02, "whoosh", -10)]
    tr = som.trilha(c.dur, estilo="hq", impactos=[c.T_CTA + 0.1], subidas=[(c.T_CTA - 0.9, c.T_CTA + 0.1)])
    return som.mixar(wav, c.dur, voz=audio_voz(c), trilha_=tr, sfx=sfx)

def tempos_chave(c):
    ts = [0.0, 0.2, 0.7, 1.5, 2.2, c.T_A + 0.2, c.T_A + 1.2, c.T_P2 + 0.1, c.T_P2 + 0.2, c.T_P2 + 1.2, c.T_C + 0.1, c.T_C + 1.0, c.T_P3 + 0.2,
          c.T_cel + 0.3, c.T_cel + 1.3, c.T_anel_lista + 0.5, c.T_zoom + 0.25, c.T_troc + 0.4, c.T_flu + 0.4, c.T_vela + 0.4, c.T_man + 0.1, c.T_man + 1.2,
          c.T_P4 + 0.2, c.T_P4 + 1.2, c.T_joia + 0.6, c.T_G + 0.2, c.T_G + 1.4, c.T_CTA - 0.1, c.T_CTA + 1.0, c.T_CTA + 2.1, c.T_CTA + 4.2]
    if c.T_car: ts += [c.T_balH + 0.1, c.T_balH + 0.6, c.T_car + 0.05, c.T_car + 0.5, c.T_sai + 0.03]
    for b in c.LEG: ts += [b["ini"] + 0.02, b["fim"] - 0.02]                # bordas de cada bloco da legenda (tarja nunca vazia)
    return sorted({round(x, 2) for x in ts if 0 <= x < c.dur})

def verifica(c):
    """travas: toda fala escrita na tela, texto em x 140-940, celular inteiro na área e abaixo da tarja, destaques >= 0,7 s."""
    x0, y0, x1, y1 = caixa_balao(BAL_H2, TIP_H2)
    assert x0 >= mm.TX0 and x1 <= mm.TX1 and y0 >= 430 and y1 <= 1500, f"texto do balão fora da área: {(x0, y0, x1, y1)}"
    cx, cy = pos_carimbo(); r = R_CAR + 16
    assert cx + r <= 990 and cx - r >= (x0 + x1) / 2 + mm.larg("geral", 800, 64) / 2 + 24 and cy - r >= y0 + 80, "risco de 'não' em cima das letras ou fora da área"
    # toda palavra falada está em algum bloco da legenda ou no balão do G2
    na_tela = sum(len(b["pal"]) for b in c.LEG) + (4 if c.g == "G2" else 0)
    assert na_tela == len(c.tp["palavras"]), (na_tela, len(c.tp["palavras"]))
    for b in c.LEG:
        assert b["fim"] - b["ini"] >= 0.4, b; assert b["ini"] <= b["pal"][0]["t0"]
    assert CX_LEG - LEG_W / 2 >= PX0 + BORDA + 20 and CX_LEG + LEG_W / 2 + 9 <= PX0 + PW - BORDA - 20 and LEG_TXT <= 800
    for b in c.LEG: linhas_legenda(" ".join(p["w"] for p in b["pal"]))
    arte_APP(c.T_anel_lista + 0.3); cc = c.caixa_cel
    assert not mm.fora_da_area(cc) and cc[1] >= Y_LEG + LEG_ALT[2] / 2 + 10 + 30 and cc[3] <= PY0 + PH - BORDA - 10, f"celular fora da área: {cc}"
    at = aneis_tempo(c) + [("manual", c.T_man - 0.04)]
    for (n0, a), (n1, b) in zip(at, at[1:]): assert b - a >= 0.75, f"destaque {n0} curto: {b - a:.2f} s"
    assert 25.0 <= c.dur <= 35, c.dur  # voz real da peça 7 deu ~20 s (roteiro curto)
    if "--v" in sys.argv:
        for k_, v in sorted(vars(c).items()):
            if k_.startswith("T_") or k_ in ("dur", "MARCOS"): print(k_, v)
        for b in c.LEG: print(f'{b["ini"]:6.2f}-{b["fim"]:6.2f} {"N" if b["novo"] else " "}{"S" if b["some"] else " "} ' + " / ".join(linhas_legenda(" ".join(p["w"] for p in b["pal"]))))
        print("aneis", [(n, round(x, 2)) for n, x in at], "celular", cc, "carimbo", pos_carimbo(), "balao", caixa_balao(BAL_H2, TIP_H2))

def main():
    global C
    g = "G2" if "G2" in sys.argv else "G1"; C = c = monta(g); os.makedirs(TMP, exist_ok=True); verifica(c)
    if "--v" in sys.argv: return
    if "--t" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--t") + 1].split(",")]
        print(mm.render(None, c.dur, desenha, so_quadros=ts, pasta_quadros=os.path.join(TMP, "quadros_" + g))); return
    if "--quadros" in sys.argv:
        import time; t0 = time.time(); ts = tempos_chave(c)
        out = mm.render(None, c.dur, desenha, so_quadros=ts, pasta_quadros=os.path.join(TMP, "quadros_" + g))
        print(f"{len(out)} quadros em {os.path.dirname(out[0])} ({(time.time() - t0) / len(out):.2f} s por quadro)"); return
    os.makedirs(voz.PECAS, exist_ok=True); base = SAIDA % g; mp4 = base + ".mp4"
    wav = trilha_sonora(c, os.path.join(TMP, f"som_{g}.wav"))
    mm.render(mp4, c.dur, desenha, audio=wav)
    mm.folha_quadros(mp4, base + " - folha.jpg", fps=3, colunas=10)
    tg = (c.T_caro + 0.5) if g == "G1" else (c.T_car + 0.5)
    mm.folha_recortes([desenha(x) for x in (0.0, tg, c.T_vela + 0.5, c.T_CTA + 3.4)], base + " - recortes.jpg",
                      rotulos=["1º quadro", "gancho", "prova com o app", "CTA"])
    print(f"{mp4}  ({c.dur:.1f} s, voz {'real' if c.tp['real'] else 'estimada'})")

if __name__ == "__main__":
    if "--pecas" in sys.argv:
        os.makedirs(TMP, exist_ok=True); fol = Image.new("RGB", (2000, 1800), PAPEL)
        for im, x, y in ((mecanico("pergunta"), 0, 0), (mecanico("joinha"), 640, 0), (motociclista("fala"), 1280, 0), (motociclista("confuso"), 0, 840),
                         (motociclista("confiante"), 640, 840), (moto(1.0), 1100, 900), (bancada(), 1100, 1400)): fol.paste(im, (x, y), im)
        fol.save(os.path.join(TMP, "pecas.jpg"), quality=90); print(os.path.join(TMP, "pecas.jpg"))
    else: main()
