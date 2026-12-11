#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 7 · "Leve isso pra oficina" · ORÇAMENTO DE OFICINA (papel térmico + tipografia cinética).

python estilo_7.py G2            -> MP4 + folha + recortes em agencia/estudio/pecas/ESTILOS-MM-Leo/
python estilo_7.py G2 --quadros  -> só quadros-chave em PNG (_tmp/estilo_7/quadros_G2/)

Refeita do zero em 11/12 (a versão HQ foi reprovada pelo Léo; backup em _tmp/estilo_7/estilo_7_hq_reprovado.py).
Bancada escura (azul-marinho quase preto, textura sutil, luz de cima, vinheta); o herói é um cupom de papel térmico
branco-gelo que IMPRIME saindo de uma impressora no alto do quadro, linha a linha, com som de impressora sintetizado aqui.
O app só entra como tela real dentro do celular do mm.py. Toda cena é amarrada ao tempo da fala (voz.palavra_t).
"""
import sys, os, math, functools, copy
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import mm, voz, som
from mm import W, H, clamp, ease, ease_io, lerp, prog

N = 7
NOME = "Leve isso pra oficina"
TMP = os.path.normpath(os.path.join(mm.AQUI, "..", "..", "..", "..", "..", "_tmp", "estilo_7"))

PAPEL = (247, 245, 239)              # branco-gelo do papel térmico
TINTA = (46, 50, 62)                 # impressão térmica (grafite azulado)
VERMELHO = mm.ALERTA                 # só no total que estoura
LEG_CY = 1425                        # centro da faixa da legenda (dentro do 1:1 e da área do feed)
LEG_ALTO = 470                       # durante o zoom na lista a legenda sobe (nunca tarja por cima do print)
SLOT_Y = 470                         # boca da impressora (o papel sai daqui pra baixo)

# respiros (11/12): depois do gancho, no total vermelho, antes do "Você mostra", antes do "Baixe"
PAUSAS = {"G2": {0: 0.4, 2: 0.5, 3: 0.3, 4: 0.4}}
FIM_CTA = 1.05


# =====================================================================================================================
# fundo: bancada escura
# =====================================================================================================================
@functools.lru_cache(maxsize=None)
def bancada():
    rng = np.random.default_rng(71)
    yy = np.linspace(0, 1, H)[:, None, None]
    arr = np.array((10, 17, 33))[None, None, :] * (1 - yy) + np.array((3, 7, 15))[None, None, :] * yy
    arr = np.repeat(arr, W, axis=1).astype(np.float32)
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (0.95 * W)) ** 2 + ((y - 260) / (1.15 * W)) ** 2)
    k = np.clip(1 - d, 0, 1)[:, :, None] ** 2.2
    arr = arr * (1 - k * 0.6) + np.array((30, 56, 104))[None, None, :] * k * 0.6        # luz suave de cima
    g = rng.standard_normal((H, W)).astype(np.float32)                                   # grão + veio escovado sutil
    veio = np.asarray(Image.fromarray(((rng.random((H // 4, W // 4)) * 255)).astype(np.uint8)).resize((W, H), Image.BICUBIC)
                      .filter(ImageFilter.GaussianBlur((18, 1))), np.float32) / 255 - 0.5
    arr += (g * 2.2 + veio * 7)[:, :, None]
    v = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H * 0.45) / (H * 0.6)) ** 2)
    arr *= np.clip(1.12 - 0.55 * v ** 2, 0.35, 1)[:, :, None]                               # vinheta
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")


# =====================================================================================================================
# impressora (sem marca): corpo grafite saindo do topo, lábio com a fenda do papel e um led
# =====================================================================================================================
@functools.lru_cache(maxsize=None)
def impressora(larg=700, alt=560):
    S = 2; w, h = larg * S, alt * S
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, -80 * S, w - 1, h - 1), 44 * S, fill=255)
    g = np.linspace(0, 1, h)[:, None]
    tom = (np.array((18, 22, 31)) * (1 - g[..., None]) + np.array((46, 52, 66)) * g[..., None])        # mais claro embaixo
    lay = Image.fromarray(np.repeat(tom, w, axis=1).astype(np.uint8), "RGB").convert("RGBA"); lay.putalpha(m)
    d = ImageDraw.Draw(lay)
    d.line((40 * S, h - 92 * S, w - 40 * S, h - 92 * S), fill=(72, 80, 98, 255), width=2 * S)         # aresta do lábio
    d.rounded_rectangle((26 * S, h - 30 * S, w - 26 * S, h - 14 * S), 8 * S, fill=(3, 4, 7, 255))      # fenda
    d.line((30 * S, h - 33 * S, w - 30 * S, h - 33 * S), fill=(92, 100, 120, 255), width=S)           # brilho da borda da fenda
    lay = lay.resize((larg, alt), Image.LANCZOS)
    yy, xx = np.mgrid[0:alt, 0:larg]                                          # reflexo diagonal suave (acabamento acetinado)
    sheen = np.exp(-(((xx - larg * 0.28) + (yy - alt) * 0.55) / (larg * 0.16)) ** 2) * 26
    arr = np.asarray(lay, np.float32); arr[..., :3] = np.clip(arr[..., :3] + sheen[..., None], 0, 255)
    lay = Image.fromarray(arr.astype(np.uint8), "RGBA")
    sh, pad, dy = mm.sombra_de(lay, 26, 0.7, 20)
    out = Image.new("RGBA", (larg + 2 * pad, alt + 2 * pad), (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(lay, (pad, pad))
    return out, pad

def poe_impressora(img, cx, slot_y, t, larg=700, alt=560, led=0.0, tremor=0.0):
    lay, pad = impressora(larg, alt)
    jx = tremor * (math.sin(t * 91) + 0.6 * math.sin(t * 57)); jy = tremor * 0.5 * math.sin(t * 77)
    x = cx - larg / 2 - pad + jx; y = slot_y - (alt - 22) - pad + jy
    mm.cola(img, lay, x, y)
    if led > 0:                                                    # led limão (detalhe) aceso enquanto imprime
        lx, ly = cx + larg / 2 - 64 + jx, slot_y - 58 + jy
        mm.brilho(img, lx, ly, 30, mm.LIMAO, 0.45 * led); mm.disco(img, lx, ly, 6, mm.LIMAO, led)


# =====================================================================================================================
# cupom térmico
# =====================================================================================================================
@functools.lru_cache(maxsize=None)
def _grao_papel(w, h, seed=3):
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((h, w)).astype(np.float32) * 2.6
    fibra = np.asarray(Image.fromarray((rng.random((max(2, h // 3), max(2, w // 3))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
                       .filter(ImageFilter.GaussianBlur((1, 6))), np.float32) / 255 - 0.5
    return g + fibra * 5

def _larg_tr(s, peso, tam, track):
    f = mm.fonte(peso, tam); return sum(f.getlength(c) for c in s) + track * max(0, len(s) - 1)

def tinta(mask, x, y, s, peso, tam, track=1.6, ancora="l"):
    """Escreve no canal de tinta (L) com espaçamento entre letras (cara de cupom), em Poppins."""
    f = mm.fonte(peso, tam); w = _larg_tr(s, peso, tam, track); d = ImageDraw.Draw(mask)
    x = x if ancora == "l" else (x - w if ancora == "r" else x - w / 2)
    for c in s:
        d.text((x, y), c, font=f, fill=255); x += f.getlength(c) + track
    return w

class Cupom:
    """Tira de papel com as linhas na ordem de impressão: a 1ª linha impressa sai primeiro e fica mais embaixo.
    rows = [dict(h, kind, ...)]. Linhas 'din' ficam em branco na tira e são desenhadas por quadro (total, check)."""
    def __init__(s, rows, larg, tam=36, serra=True, seed=5):
        s.rows = rows; s.larg = larg; s.tam = tam
        s.cum = []; c = 0
        for r in rows: s.cum.append(c); c += r["h"]
        s.Ltot = c; w, h = larg, c
        S = 2; m = Image.new("L", (w * S, h * S), 0)                      # tinta em 2x (sem serrilhado)
        s.pos = {}
        for k, r in enumerate(rows):
            y0 = s.top(k); s.pos[r.get("id") or k] = (y0, r["h"])
            if r.get("din"): continue
            s._linha(m, r, y0 * S, S)
        m = m.resize((w, h), Image.LANCZOS)
        g = _grao_papel(w, h, seed)
        a = np.asarray(m, np.float32) * np.clip(0.9 + g / 40, 0.7, 1.0)
        xx = np.linspace(-1, 1, w)[None, :]
        curva = 1 - 0.075 * xx ** 2 - 0.025 * (xx + 1) + 0.02 * np.exp(-((xx + 0.45) / 0.18) ** 2)     # curvatura + brilho
        base = (np.array(PAPEL, np.float32)[None, None, :] * curva[..., None] + g[..., None]).clip(0, 255)
        tin = np.array(TINTA, np.float32)[None, None, :]
        rgb = base * (1 - a[..., None] / 255) + tin * (a[..., None] / 255)
        alfa = np.full((h, w), 255, np.uint8)
        if serra:                                                         # serrilhado na ponta (a ponta que sai primeiro)
            dente = 16; prof = 9
            for x in range(w):
                f = abs(((x % dente) / dente) - 0.5) * 2
                alfa[h - int(prof * (1 - f)) - 1:, x] = 0
        s.img = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), alfa]), "RGBA")
        s.furo = None
        sh, pad, dy = mm.sombra_de(s.img, 16, 0.6, 14); s.sombra = (sh, pad, dy)

    def top(s, k): return s.Ltot - s.cum[k] - s.rows[k]["h"]

    def _linha(s, m, r, y0, S):
        k = r["kind"]; w = s.larg * S; mg = (40 if s.larg > 450 else 26) * S; tam = s.tam
        if k == "titulo":
            tinta(m, mg, y0 + r["h"] * S * 0.2, r["txt"], 700, int(tam * 1.2 * S), 1.2 * S)
            tinta(m, w - mg, y0 + r["h"] * S * 0.2 + tam * 0.36 * S, r["dir"], 500, int(tam * 0.78 * S), 1.6 * S, "r")
        elif k == "sub":
            mk = Image.new("L", m.size, 0); tinta(mk, mg, y0 + 4 * S, r["txt"], 500, int(tam * 0.78 * S), 1.8 * S)
            m.paste(Image.eval(mk, lambda v: int(v * 0.6)), (0, 0), mk)
        elif k == "sep":
            d = ImageDraw.Draw(m); yy = y0 + r["h"] * S / 2; x = mg
            while x < w - mg: d.line((x, yy, min(x + 12 * S, w - mg), yy), fill=190, width=2 * S); x += 20 * S
        elif k == "item":
            yy = y0 + (r["h"] * S - tam * 1.4 * S) / 2
            a = tinta(m, mg, yy, r["txt"], 500, int(tam * S), 1.4 * S)
            b = tinta(m, w - mg, yy, r["preco"], 600, int(tam * S), 1.4 * S, "r")
            d = ImageDraw.Draw(m); x = mg + a + 16 * S; yd = yy + tam * 1.02 * S
            while x < w - mg - b - 16 * S:
                d.ellipse((x - 1.7 * S, yd - 1.7 * S, x + 1.7 * S, yd + 1.7 * S), fill=110); x += 12 * S

    def fura(s, rid, inset=16):
        """Variante da tira com o recorte da linha rid e o pedaço recortado (que cai)."""
        y0, h = s.pos[rid]; im = s.img.copy(); a = np.asarray(im.getchannel("A")).copy()
        a[y0 + 3:y0 + h - 3, inset:s.larg - inset] = 0; im.putalpha(Image.fromarray(a))
        s.peca = s.img.crop((inset, y0 + 3, s.larg - inset, y0 + h - 3)); s.furo = im; s.peca_x = inset
        s.sombra_furo = mm.sombra_de(im, 16, 0.6, 14)[0]

    def desenha(s, img, x0, slot_y, L, furado=False, dy=0.0, graus=0.0, rasgado=False, extra=()):
        """Mostra os L px de papel que já saíram da fenda em slot_y (a tira desce)."""
        L = int(round(min(L, s.Ltot)))
        if L <= 0: return
        vis = L if graus else int(min(L, H - slot_y - dy + 60))
        if vis <= 0: return
        y_img0 = s.Ltot - L
        src = s.furo if (furado and s.furo is not None) else s.img
        lay = src.crop((0, y_img0, s.larg, y_img0 + vis))
        shs = s.sombra_furo if (furado and s.furo is not None) else s.sombra[0]
        sh = shs.crop((0, y_img0, shs.width, y_img0 + vis + 2 * s.sombra[1]))
        for camada, xe, ye in extra:                                      # coisas presas ao papel (giram junto)
            lay.alpha_composite(camada, (int(xe), int(ye - y_img0))) if 0 <= ye - y_img0 < lay.height else None
        if rasgado:                                                       # borda rasgada no alto
            a = np.asarray(lay.getchannel("A")).copy(); rng = np.random.default_rng(13)
            prof = (np.abs(np.cumsum(rng.standard_normal(s.larg))) % 9 + 3).astype(int)
            for x in range(s.larg): a[:prof[x], x] = 0
            lay.putalpha(Image.fromarray(a))
        if graus:
            lay = lay.rotate(graus, resample=Image.BICUBIC, expand=True); sh = sh.rotate(graus, resample=Image.BICUBIC, expand=True)
            cx = x0 + s.larg / 2; cy = slot_y + dy + vis / 2
            mm.cola(img, sh, cx - sh.width / 2, cy - sh.height / 2 + s.sombra[2], 0.9)
            mm.cola(img, lay, cx - lay.width / 2, cy - lay.height / 2)
            return
        mm.cola(img, sh, x0 - s.sombra[1], slot_y + dy - s.sombra[1] + s.sombra[2], 0.9)
        mm.cola(img, lay, x0, slot_y + dy)

    def y_tela(s, rid, slot_y, L):
        """y na tela do topo da linha rid quando L px já saíram."""
        y0, h = s.pos[rid]; return slot_y + L - s.Ltot + y0


def item(txt, preco, rid=None):
    d = dict(kind="item", txt=txt, preco=preco, h=92)
    if rid: d["id"] = rid
    return d

ITENS_CHEIO = [("Item avulso", "R$ 50,00"), ("Mais um item", "R$ 60,00"), ("Aproveitando…", "R$ 70,00"), ("Troca isso", "R$ 80,00"),
               ("Troca aquilo", "R$ 90,00"), ("Item avulso", "R$ 100,00"), ("Mais um item", "R$ 110,00"), ("Aproveitando…", "R$ 120,00"),
               ("Troca isso", "R$ 130,00"), ("Troca aquilo", "R$ 140,00"), ("Item avulso", "R$ 150,00"), ("Aproveitando…", "R$ 160,00")]
TOTAL_CHEIO = "R$ 1.430,00"          # soma de tudo menos o fluido de freio (que ficou pra trás): 50..160 + 170

@functools.lru_cache(maxsize=None)
def cupom_cheio():
    rows = [dict(kind="margem", h=34), dict(kind="titulo", txt="Orçamento", dir="nº 0427", h=96),
            dict(kind="sub", txt="Serviços e peças", h=52), dict(kind="sep", h=34)]
    rows += [item(a, b) for a, b in ITENS_CHEIO]
    rows += [item("Fluido de freio", "R$ 40,00", "fluido"), item("Mais um item", "R$ 170,00"),
             dict(kind="sep", h=30), dict(kind="total", h=112, din=True, id="total"), dict(kind="margem", h=46)]
    c = Cupom(rows, 620, 38, seed=5); c.fura("fluido"); return c

ITENS_LIMPO = [("Óleo 10W-30", "45,00"), ("Filtro de ar", "35,00"), ("Vela de ignição", "30,00"), ("Fluido de freio", "40,00")]

@functools.lru_cache(maxsize=None)
def cupom_limpo():
    rows = [dict(kind="margem", h=20), dict(kind="carimbo", h=118, din=True, id="carimbo"), dict(kind="titulo", txt="Orçamento", dir="nº 0428", h=76),
            dict(kind="sub", txt="Itens da lista do app · R$", h=44), dict(kind="sep", h=28)]
    rows += [dict(kind="item", txt=a, preco=b, h=58) for a, b in ITENS_LIMPO]
    rows += [dict(kind="sep", h=28), dict(kind="total", h=84, din=True, id="total"), dict(kind="check", h=104, din=True, id="check"),
             dict(kind="margem", h=30)]
    return Cupom(rows, 370, 24, seed=9)


# =====================================================================================================================
# texto cinético e legenda
# =====================================================================================================================
def kin(img, txt, cx, y, peso, tam, tempos, t, cor=mm.BRANCO, dest="", cor_d=mm.AZUL_CLARO, alpha=1.0):
    """Linha cinética: cada palavra sobe de uma máscara (a linha de base) quando é falada. tempos = início de cada palavra."""
    pal = txt.split(" "); wtot = mm.larg(txt, peso, tam); x = cx - wtot / 2; caixa = (x, y, x + wtot, y + tam * 1.3)
    alvo = set(dest.split("|")) if dest else set()
    for w, tw in zip(pal, tempos):
        dt = t - tw
        if dt >= 0 and alpha > 0:
            c = cor_d if w.strip(",.:;!?…“”\"") in alvo else cor
            lay = mm._linha(w, peso, int(tam), tuple(c), "", tuple(c), 0)
            p = ease(clamp(dt / 0.3)); off = int((1 - p) * lay.height * 0.85)
            if off < lay.height - 1:
                part = lay.crop((0, 0, lay.width, lay.height - off))
                sh, pad, dyy = mm.sombra_de(part, 12, 0.5, 6); a = alpha * clamp(dt / 0.12)
                mm.cola(img, sh, x - 4 - pad, y + off - pad + dyy, a); mm.cola(img, part, x - 4, y + off, a)
        x += mm.larg(w + " ", peso, tam)
    return caixa

LEG_TAM = 56
@functools.lru_cache(maxsize=64)
def _pilula_leg(w):
    h = 96; S = 2; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 30 * S, fill=(6, 22, 52, 238), outline=(82, 169, 254, 70), width=2 * S)
    return lay.resize((w, h), Image.LANCZOS)


# =====================================================================================================================
# peça
# =====================================================================================================================
def com_pausas(tp, pausas):
    """Cópia dos tempos com silêncio depois de cada fala listada {fala: s}; guarda os cortes pra montar a voz."""
    tp = copy.deepcopy(tp); cortes = []
    for f in sorted(pausas):
        fim = tp["falas"][f]["t1"]; prox = tp["falas"][f + 1]["t0"]
        cortes.append((round(fim + min(0.12, max(0.0, prox - fim) / 2), 3), pausas[f]))
    tp["pausas"] = cortes
    desl = lambda fala: sum(p for f, p in pausas.items() if fala > f)
    for x in tp["palavras"]: d = desl(x["fala"]); x["t0"] = round(x["t0"] + d, 3); x["t1"] = round(x["t1"] + d, 3)
    for i, x in enumerate(tp["falas"]): d = desl(i); x["t0"] = round(x["t0"] + d, 3); x["t1"] = round(x["t1"] + d, 3)
    return tp


class Peca:
    # celular: (largura, centro x, topo, rolagem da página em px da captura, giro 3D)
    ZI = dict(larg=420, cx=540, topo=446, rolar=1, ang=0.0)
    Z1 = dict(larg=1000, cx=540, topo=532, rolar=1120, ang=0.0)          # lista: óleo e vela no meio da área (legenda em cima)
    Z2 = dict(larg=360, cx=540, topo=446, rolar=1, ang=0.0)              # inteiro de novo: "Lista para revisão · CG 160 Titan · 2022"
    Z3 = dict(larg=360, cx=318, topo=478, rolar=1, ang=20.0)             # mostrando a tela (virado pro lado do cupom novo)
    Z4 = dict(larg=360, cx=318, topo=478, rolar=1, ang=0.0)

    def __init__(s, g):
        s.g = g; tp = voz.tempos(N, g)
        if g in PAUSAS and tp.get("real"): tp = com_pausas(tp, PAUSAS[g])
        s.tp = tp
        P = lambda tr, f=None, o=0: voz.palavra_t(tp, tr, f, o)
        s.P = P; s.F = [voz.fala_t(tp, i) for i in range(6)]
        pal = tp["palavras"]
        # ---- gancho (cinético): "Nunca chegue / na oficina falando: / [dá uma olhada geral.]"
        w0 = [p for p in pal if p["fala"] == 0]
        s.k1 = ("Nunca chegue", [-0.25, w0[1]["t0"] - 0.04])               # no 1º quadro "Nunca" já está subindo
        s.k2 = ("na oficina falando:", [w0[2]["t0"] - 0.04, w0[3]["t0"] - 0.04, w0[4]["t0"] - 0.04])
        s.k3 = ("dá uma olhada geral.", [w0[5]["t0"] - 0.04, w0[6]["t0"] - 0.04, w0[7]["t0"] - 0.04, w0[8]["t0"] - 0.04])
        s.t_risca = w0[8]["t1"] + 0.04                                   # a fala é riscada logo depois de "geral."
        s.t_sai_gancho = s.F[1][0] - 0.12
        # ---- cupom cheio: imprime durante a fala 1, para no "e o que precisava", o fluido cai, o total sai e pisca
        c = cupom_cheio(); s.cup = c
        s.t_cab = t_cab = s.F[1][0] - 0.34; t_it0 = t_cab + 0.5; t_it1 = s.F[1][1] - 0.08
        n_it = len(ITENS_CHEIO) + 2
        L = [(0.0, 0.0), (1.2, 0.0)]
        for i in range(10):                                              # o papel espia na fenda durante o gancho
            tt = 1.3 + i * 0.22
            if tt < t_cab - 0.05: L.append((tt, 5.0 + 7 * (i % 2) + i * 0.8))
        L.append((t_cab, 14.0)); L.append((t_cab + 0.46, float(c.cum[4])))
        s.t_linhas = []
        for i in range(n_it):
            e0 = (i / n_it) ** 0.82; e1 = ((i + 1) / n_it) ** 0.82
            a = lerp(t_it0, t_it1, e0); b = lerp(t_it0, t_it1, e1)
            L.append((a + (b - a) * 0.15, float(c.cum[4 + i]))); L.append((b, float(c.cum[4 + i + 1]))); s.t_linhas.append(a)
        s.t_corta = P("o", 2) - 0.08                                    # "e o que precisava": a linha do fluido é recortada
        s.t_levanta = P("precisava", 2) - 0.1
        s.t_cai = P("vezes", 2) - 0.12
        s.t_total = P("trás.", 2) - 0.02
        L.append((s.t_total, L[-1][1])); L.append((s.t_total + 0.32, float(c.Ltot)))
        s.L = L; s.Lx, s.Ly = np.array([a for a, _ in L]), np.array([b for _, b in L])
        s.t_rasga = s.F[3][0] - 0.44                                    # o cupom é arrancado no respiro
        # ---- app
        s.t_marca = P("No", 3) - 0.08
        s.k_no = ("No app", [P("No", 3) - 0.04, P("app", 3) - 0.04])
        s.k_mm = ("MinhaMoto", [P("MinhaMoto", 3) - 0.06])
        s.t_cel = P("você", 3) - 0.22
        s.t_zoom = P("o que trocar,", 3) - 0.34
        s.t_oleo = P("óleo", 3) - 0.05
        s.t_vela = P("vela", 3) - 0.05
        s.t_volta = P("direto", 3) - 0.12
        s.t_selo = P("do seu modelo.", 3) - 0.06
        s.t_mostra = s.F[4][0] - 0.2
        s.t_imp2 = s.t_mostra + 0.05
        s.t_print2 = P("paga", 4) - 0.32
        s.t_flip = P("sai", 4) - 0.18
        s.t_carimbo = P("sabendo", 4) + 0.02
        # ---- CTA: entra junto com "Baixe" (o título "Baixe agora o MinhaMoto" aparece enquanto "Baixe" é dito)
        s.t_baixe = s.F[5][0]
        s.t_cta = s.t_baixe - 0.36
        s.t_sai5 = s.t_cta - 0.22
        try: s.t_leve = P("leve", 5)
        except KeyError: s.t_leve = s.t_cta + 1.5
        s.t_nota = max(s.t_leve - s.t_cta, 2.4)                         # depois que a mão do toque sai
        s.dur = round(max(s.t_cta + mm.CTA_DUR, s.F[5][1] + FIM_CTA), 3)
        # cupom limpo: impressão linha a linha
        cl = cupom_limpo(); s.cl = cl; LL = [(0.0, 0.0), (s.t_print2, 0.0)]; tt = s.t_print2
        for k, r in enumerate(cl.rows):
            d = 0.07 if r["kind"] in ("margem", "sep") else (0.2 if r["kind"] in ("total", "check") else 0.15)
            tt += d; LL.append((tt, float(cl.cum[k] + r["h"])))
            if r.get("id") == "total": s.t_total2 = tt - d
            if r.get("id") == "check": s.t_check = tt
        s.L2 = LL; s.L2x, s.L2y = np.array([a for a, _ in LL]), np.array([b for _, b in LL])
        s.legenda_blocos()
        s.sons()

    def Lc(s, t): return float(np.interp(t, s.Lx, s.Ly))

    # ---------- legenda ----------
    def legenda_blocos(s):
        tp = s.tp
        cortes = {1: ["Aí o orçamento", "vem cheio:", "aproveita e troca isso,", "troca aquilo…"],
                  2: ["e o que precisava", "mesmo às vezes", "fica pra trás."],
                  3: [None, "você chega", "com a lista pronta:", "o que trocar,", "qual óleo,", "qual vela,", "direto do manual", "#do seu modelo."],
                  4: ["Você mostra a tela,", "paga só o que precisa", "e sai sabendo", "o que foi feito."]}
        dest = {1: "cheio", 2: "precisava|trás", 3: "lista|óleo|vela|manual", 4: "precisa|feito"}
        s.blocos = []
        for f, lista in cortes.items():
            pal = [p for p in tp["palavras"] if p["fala"] == f]; i = 0
            for c in lista:
                if c is None:                                            # "No app MinhaMoto," é o texto cinético (sem legenda)
                    assert " ".join(p["w"] for p in pal[:3]) == "No app MinhaMoto,"; i = 3; continue
                if c.startswith("#"):                                    # dito no selo "Do manual do seu modelo" (sem legenda junto)
                    c = c[1:]; n = len(c.split()); assert " ".join(p["w"] for p in pal[i:i + n]) == c, c; i += n; continue
                n = len(c.split()); b = pal[i:i + n]
                assert " ".join(p["w"] for p in b) == c, (c, [p["w"] for p in b])
                assert c.split()[-1].lower().strip(",.:?…") not in mm.NAO_TERMINA, c
                assert n >= 2, c                                         # nenhuma palavra sozinha
                s.blocos.append(dict(txt=c, ini=b[0]["t0"] - 0.05, fim=b[-1]["t1"] + 0.3, dest=dest[f], f=f)); i += n
            assert i == len(pal), (f, i, len(pal))
        # gancho: as palavras do cinético batem com a fala
        w0 = " ".join(p["w"] for p in tp["palavras"] if p["fala"] == 0)
        assert w0 == f"{s.k1[0]} {s.k2[0]} {s.k3[0]}", w0
        for i, b in enumerate(s.blocos[:-1]):
            if s.blocos[i + 1]["ini"] - b["fim"] < 0.7: b["fim"] = s.blocos[i + 1]["ini"]
        for b in s.blocos:                                               # a legenda da fala 2 sai quando a marca entra
            if b["f"] == 2 and b["fim"] > s.t_marca: b["fim"] = s.t_marca
        s.blocos[-1]["fim"] = min(s.blocos[-1]["fim"] + 0.2, s.t_cta)
        for b in s.blocos:
            if b["txt"] == "com a lista pronta:": b["fim"] = min(b["fim"], s.t_zoom + 0.12)
            if b["txt"] == "direto do manual": b["fim"] = s.t_selo
            b["alto"] = s.t_zoom <= b["ini"] < s.t_volta
        s.leg_tam = LEG_TAM
        while max(mm.larg(b["txt"], 800, s.leg_tam) for b in s.blocos) > 700: s.leg_tam -= 2

    def legenda(s, img, t):
        for b in s.blocos:
            if not (b["ini"] <= t < b["fim"]): continue
            emenda_a = any(abs(o["fim"] - b["ini"]) < 1e-6 and o["alto"] == b["alto"] for o in s.blocos)
            emenda_d = any(abs(o["ini"] - b["fim"]) < 1e-6 and o["alto"] == b["alto"] for o in s.blocos)
            cy = LEG_ALTO if b["alto"] else LEG_CY
            a = min(1.0 if emenda_a else clamp((t - b["ini"]) / 0.1), 1.0 if emenda_d else clamp((b["fim"] - t) / 0.12))
            tm = s.leg_tam; wt = mm.larg(b["txt"], 800, tm)
            pl = _pilula_leg(int(wt + 64)); mm.cola_centro(img, pl, W / 2, cy, a, sombra=(16, 0.45, 8))
            x = W / 2 - wt / 2; alvo = set(b["dest"].split("|")); dt = t - b["ini"]
            for w in b["txt"].split(" "):
                lw = mm.larg(w, 800, tm); limpo = w.strip(",.:;!?…")
                cor = mm.AZUL_CLARO if limpo == "MinhaMoto" else (mm.LIMAO if limpo in alvo else mm.BRANCO)
                k = 0.9 + 0.1 * mm.mola(clamp(dt / 0.24))
                mm.texto(img, w, W / 2 + (x + lw / 2 - W / 2) * k, cy - tm * 0.8 * k, 800, tm, cor, a, "", mm.LIMAO, "m", False, k)
                x += mm.larg(w + " ", 800, tm)
            return

    # ---------- som ----------
    def sons(s):
        sf = []
        for i, tt in enumerate((1.3, 1.95, 2.55)): sf.append((tt, termica(0.16 + 0.03 * i, 1 + i, 0.5), -19 + 2 * i))
        for i, a in enumerate(s.t_linhas): sf.append((a, termica(0.16, 10 + i), -13))
        sf.append((s.t_cab, termica(0.45, 7), -12))
        sf.append((s.t_risca, som.risco(0.24, 4), -6)); sf.append((s.t_risca + 0.02, "soco", -16))
        sf.append((s.t_corta, som.risco(0.3, 8), -12)); sf.append((s.t_levanta, "pop", -14))
        sf.append((s.t_cai, "whoosh_desce", -12))
        sf.append((s.t_total, termica(0.32, 40, 1.1), -11)); sf.append((s.t_total + 0.36, "alerta", -15))
        sf.append((s.t_rasga, rasgo(), -6)); sf.append((s.t_rasga + 0.05, "whoosh_desce", -14))
        sf.append((s.t_marca, "pop", -10)); sf.append((s.t_cel + 0.4, "pop", -13)); sf.append((s.t_zoom, "whoosh", -16))
        sf.append((s.t_oleo, "tique", -12)); sf.append((s.t_vela, "tique", -12)); sf.append((s.t_volta, "whoosh_desce", -17))
        sf.append((s.t_selo + 0.1, "pop", -12)); sf.append((s.t_mostra, "whoosh", -15)); sf.append((s.t_imp2, "whoosh_desce", -17))
        for k in range(1, len(s.L2) - 1):
            a, b = s.L2[k][0], s.L2[k + 1][0]
            if b - a > 0.1: sf.append((a, termica(b - a, 60 + k), -14))
        sf.append((s.t_check, "acerto", -11)); sf.append((s.t_flip, "whoosh", -16))
        sf.append((s.t_carimbo, carimbo(), -7))
        sf.append((s.t_sai5, "whoosh", -15)); sf.append((s.t_cta + 0.02, "pop", -10)); sf.append((s.t_cta + 0.78, "pop", -13))
        sf.append((s.t_cta + 1.95, "clique", -7))
        s.sfx = sf

    # ---------- celular ----------
    def estado(s, t):
        def mist(a, b, e): return {k: lerp(a[k], b[k], e) for k in a}
        if t < s.t_zoom: st = dict(s.ZI)
        elif t < s.t_volta: st = mist(s.ZI, s.Z1, ease_io(prog(t, s.t_zoom, 0.7)))
        elif t < s.t_mostra: st = mist(s.Z1, s.Z2, ease_io(prog(t, s.t_volta, 0.7)))
        elif t < s.t_flip: st = mist(s.Z2, s.Z3, ease_io(prog(t, s.t_mostra, 0.65)))
        else:
            e = prog(t, s.t_flip, 0.6); st = dict(s.Z4)
            st["ang"] = lerp(20, 88, ease_io(e / 0.45)) if e < 0.45 else lerp(-88, 0, ease(min(1, (e - 0.45) / 0.55)))
        if s.t_volta + 0.7 <= t < s.t_mostra:                           # parado não: aproxima devagar
            st["larg"] += 10 * prog(t, s.t_volta + 0.7, s.t_mostra - s.t_volta - 0.7)
        st["larg"] = int(round(st["larg"] / 2) * 2); st["topo"] += 2.0 * math.sin(t * 1.6)
        st["tela"] = "06-historico" if (t >= s.t_flip and prog(t, s.t_flip, 0.6) >= 0.45) else "10-lista-revisao"
        return st

    @staticmethod
    def _geo(st):
        larg = st["larg"]; borda = max(8, int(larg * 0.026)); tw = larg - 2 * borda; e = tw / mm.TELA_W
        h = int(tw * mm.TELA_H / mm.TELA_W) + 2 * borda
        return larg, borda, e, h, st["cx"], st["topo"] + h / 2

    def ancora(s, t, px, py):
        st = s.estado(t); larg, borda, e, h, cx, cy = s._geo(st)
        return (cx - larg / 2 + borda + px * e, cy - h / 2 + borda + (py - st["rolar"]) * e)

    _cache = (None, None)
    def _cel(s, tela, rolar, larg):
        k = (tela, int(rolar), int(larg))
        if s._cache[0] != k: s._cache = (k, mm.celular(mm.tela(tela, max(1, int(rolar))), largura=int(larg)))
        return s._cache[1]

    def poe_fone(s, img, t, alpha=1.0, dy_extra=0.0):
        te = t - s.t_cel
        if te < 0: return
        st = s.estado(t); larg, borda, e, h, cx, cy = s._geo(st); cy += dy_extra
        lay = s._cel(st["tela"], st["rolar"], larg)
        if te < 1.0:
            en = mm.entrada_celular(te); mm.poe_celular(img, lay, cx, cy + en["dy"], en["alpha"] * alpha, min(en["k"], 1.0), en["ang_y"])
        elif larg <= 600:
            mm.poe_celular(img, lay, cx, cy, alpha, 1.0, st["ang"])
        else:                                                           # zoom: só o trecho visível
            x0 = int(round(cx - larg / 2)); y0 = int(round(cy - h / 2))
            ax0, ay0 = max(0, -x0 - 150), 0; ax1, ay1 = min(lay.width, W - x0 + 150), min(lay.height, H - y0 + 150)
            rec = lay.crop((ax0, ay0, ax1, ay1)); sh, pad, dy = mm.sombra_de(rec, 30, 0.55, 22)
            mm.cola(img, sh, x0 + ax0 - pad, y0 + ay0 - pad + dy, alpha); mm.cola(img, rec, x0 + ax0, y0 + ay0, alpha)

    def aneis(s, img, t):
        """Destaque por fora do texto do print (nasce no tamanho final): linha do óleo e linha da vela."""
        for t0, (y0, y1) in ((s.t_oleo, (1550, 1772)), (s.t_vela, (2004, 2226))):
            a = clamp((t - t0) / 0.14) * (1 - clamp((t - s.t_volta) / 0.2))
            if t0 == s.t_oleo and t >= s.t_vela: a *= 1 - 0.5 * clamp((t - s.t_vela) / 0.3)
            if a <= 0: continue
            xa, ya = s.ancora(t, 76, y0); xb, yb = s.ancora(t, 1103, y1)
            anel(img, xa, ya, xb, yb, a)

    # ---------- quadro ----------
    def desenha(s, t):
        img = bancada().copy()
        c = s.cup
        # ================= gancho cinético (atrás do papel que desce) =================
        if t < s.t_sai_gancho + 0.4:
            s.gancho(img, t)
        # ================= impressora 1 + cupom cheio (0 → rasgo) =================
        if t < s.t_rasga + 1.0:
            L = s.Lc(t)
            imprimindo = any(a <= t <= a + 0.2 for a in s.t_linhas) or (s.t_cab <= t <= s.t_cab + 0.5) or (s.t_total <= t <= s.t_total + 0.34)
            tremor = 0.0
            if 1.2 <= t < s.t_cab: tremor = 0.8 + 2.4 * prog(t, 1.2, 1.9)       # treme cada vez mais no gancho
            if imprimindo: tremor = max(tremor, 1.4)
            sway = 3.0 * math.sin(t * 1.7) * clamp(L / 700)
            x0 = W / 2 - c.larg / 2 + sway
            if t < s.t_rasga:
                c.desenha(img, x0, SLOT_Y, L, furado=t >= s.t_corta + 0.25)
                if t >= s.t_cai + 0.15: s.furo_vazio(img, t, x0, L)
                s.overlays_cheio(img, t, x0, L)
            else:                                                       # arrancado: cai girando
                q = t - s.t_rasga; dy = 2600 * q * q + 60 * q; gr = -7 * ease(q / 0.6)
                y0f, hf = c.pos["fluido"]
                c.desenha(img, x0 + 40 * q, SLOT_Y + 8, L, furado=True, dy=dy, graus=gr, rasgado=True,
                          extra=[(_furo(c.peca.width, c.peca.height), c.peca_x, y0f + 3), (_total_cheio(True), 0, c.pos["total"][0])])
            yimp = SLOT_Y - 700 * ease_io(prog(t, s.t_rasga + 0.08, 0.5))
            poe_impressora(img, W / 2, yimp, t, led=1.0 if imprimindo else (0.35 if t < s.t_rasga else 0.0), tremor=tremor)
            s.peca_cai(img, t, x0, L)
        # ================= app =================
        if s.t_marca <= t < s.t_cel + 0.7:
            s.marca(img, t)
        if s.t_cel <= t < s.t_cta + 0.2:
            sai = prog(t, s.t_sai5, 0.36)
            s.poe_fone(img, t, 1 - ease(sai), 260 * ease_io(sai))
            if t < s.t_volta + 0.3: s.aneis(img, t)
            s.selo(img, t)
        if s.t_imp2 <= t < s.t_cta + 0.2:
            s.cena_limpa(img, t)
        # ================= legenda =================
        s.legenda(img, t)
        # ================= CTA =================
        if t >= s.t_cta - 0.12:
            s.cta(img, t)
        d = t - s.t_carimbo                                             # a bancada sente o carimbo
        if 0 <= d < 0.18:
            k = 1 - d / 0.18; img = mm.camera(img, 1.012, tremor=(8 * k * math.sin(d * 90), 6 * k * math.cos(d * 70)))
        return img

    def furo_vazio(s, img, t, x0, L):
        """O buraco que o fluido de freio deixou: contorno tracejado e 'não incluído'."""
        c = s.cup; y = c.y_tela("fluido", SLOT_Y, L) + 3; h = c.peca.height; xa = x0 + c.peca_x; xb = xa + c.peca.width
        a = clamp((t - s.t_cai - 0.15) / 0.25)
        lay = _furo(int(xb - xa), int(h)); mm.cola(img, lay, xa, y, a)

    def overlays_cheio(s, img, t, x0, L):
        c = s.cup
        if t >= s.t_total:                                              # total que estoura, piscando em vermelho
            y = c.y_tela("total", SLOT_Y, L)
            if y + 112 > SLOT_Y:
                aceso = t < s.t_total + 0.3 or int((t - s.t_total) * 7) % 2 == 0
                lay = _total_cheio(aceso)
                if y < SLOT_Y: lay = lay.crop((0, int(SLOT_Y - y), lay.width, lay.height))
                mm.cola(img, lay, x0, max(y, SLOT_Y))

    def peca_cai(s, img, t, x0, L):
        c = s.cup
        if t < s.t_corta: return
        Lp = min(L, s.Lc(s.t_cai)) if t >= s.t_cai else L
        y = c.y_tela("fluido", SLOT_Y, Lp) + 3
        px = x0 + c.peca_x; peca = c.peca
        if t < s.t_levanta + 0.3:                                      # tracejado do recorte em volta da linha (limão, detalhe)
            recorte(img, px - 7, y - 7, px + peca.width + 7, y + peca.height + 7, prog(t, s.t_corta, 0.3), 1 - prog(t, s.t_levanta + 0.1, 0.2))
        lv = ease(prog(t, s.t_levanta, 0.28)); k = 1 + 0.07 * lv
        if t < s.t_cai:
            mm.cola_centro(img, peca, px + peca.width / 2, y + peca.height / 2 - 10 * lv, 1.0, k, 0.0, sombra=(int(10 + 10 * lv), 0.35 + 0.25 * lv, int(6 + 14 * lv)))
        else:
            q = t - s.t_cai
            if q > 1.6: return
            dx = -620 * ease_io(min(1, q / 0.55)) - 120 * q; dy = 1500 * max(0, q - 0.25) ** 2; gr = 32 * ease(q / 1.0)
            mm.cola_centro(img, peca, px + peca.width / 2 + dx, y + peca.height / 2 - 10 + dy, 1.0, k, gr, sombra=(20, 0.55, 22))

    def gancho(s, img, t):
        sai = ease_io(prog(t, s.t_sai_gancho, 0.38)); a = 1 - sai; dy = 140 * sai - 34 * ease_io(prog(t, 0.6, 3.2))
        if a <= 0: return
        kin(img, s.k1[0], W / 2, 680 + dy, 800, 104, s.k1[1], t, alpha=a)
        tam2 = mm.cabe(s.k2[0], 700, 76, 780, 1)[0]
        kin(img, s.k2[0], W / 2, 822 + dy, 700, tam2, s.k2[1], t, cor=(206, 218, 238), dest="oficina", alpha=a)
        t0 = s.k3[1][0]                                                 # a fala entre aspas num cartão de vidro, depois riscada
        if t < t0 - 0.1: return
        fala = "“" + s.k3[0] + "”"
        tam3 = mm.cabe(fala, 700, 70, 700, 1)[0]; wt = mm.larg(fala, 700, tam3)
        bw, bh = wt + 110, tam3 * 1.3 + 70; cx, cy = W / 2, 1100 + dy
        shake = 0.0
        if t > s.t_risca + 0.22:
            q = t - s.t_risca - 0.22; shake = 18 * math.sin(q * 34) * math.exp(-q * 6) if q < 0.7 else 0.0
        pa = ease(prog(t, t0 - 0.1, 0.3)); kk = 0.9 + 0.1 * mm.mola(prog(t, t0 - 0.1, 0.45))
        mm.cola_centro(img, _cartao_fala(int(bw), int(bh)), cx + shake, cy, a * pa, kk, sombra=(22, 0.5, 14))
        risc = ease(prog(t, s.t_risca, 0.22)); dim = 1 - 0.5 * risc
        kin(img, fala, cx + shake, cy - tam3 * 0.7, 700, tam3, s.k3[1], t, alpha=a * dim)
        mm.ret(img, cx - bw / 2 * kk + 26 + shake, cy - 30, cx - bw / 2 * kk + 33 + shake, cy + 30, 4, mm.LIMAO, a * pa)   # filete limão (detalhe)
        if risc > 0:                                                    # o risco atravessa a fala
            x0 = cx - wt / 2 - 18 + shake; x1 = x0 + (wt + 36) * risc
            mm.ret(img, x0, cy - 6, max(x1, x0 + 16), cy + 10, 8, mm.AZUL, a)

    def marca(s, img, t):
        """'No app MinhaMoto': ícone oficial + 'MinhaMoto' em azul claro (fica claro que é um app)."""
        sai = ease_io(prog(t, s.t_cel - 0.12, 0.3)); a = 1 - sai; dy = -160 * sai
        p = prog(t, s.t_marca, 0.5); k = (0.6 + 0.4 * mm.mola(p)) * (1 - 0.25 * sai)
        mm.cola_centro(img, _icone(210), W / 2, 760 + dy, a * clamp(p / 0.2), k, sombra=(26, 0.6, 18))
        kin(img, s.k_no[0], W / 2, 900 + dy, 600, 56, s.k_no[1], t, cor=(196, 210, 234), alpha=a)
        kin(img, s.k_mm[0], W / 2, 968 + dy, 800, 124, s.k_mm[1], t, cor=mm.AZUL_CLARO, alpha=a)

    def selo(s, img, t):
        if t < s.t_selo: return
        a = clamp((t - s.t_selo) / 0.12) * (1 - ease(prog(t, s.t_mostra, 0.25)))
        if a <= 0: return
        k = 0.7 + 0.3 * mm.mola(prog(t, s.t_selo, 0.5))
        mm.pilula(img, "Do manual do seu modelo", W / 2, 1296, 700, 28, mm.LIMAO, mm.NAVY, a, k, -2.0, pad=(24, 10))

    def cena_limpa(s, img, t):
        """Impressora 2 desce à direita e imprime o cupom curto, só com os itens da lista; total azul, check, carimbo."""
        cl = s.cl; sai = prog(t, s.t_sai5, 0.36); a_sai = 1 - ease(sai); dsai = 260 * ease_io(sai)
        cx = 778; slot = 506 - 760 * (1 - ease(prog(t, s.t_imp2, 0.45)))
        L = float(np.interp(t, s.L2x, s.L2y))
        x0 = cx - cl.larg / 2 + 2.0 * math.sin(t * 1.9) * clamp(L / 400)
        if L > 0:
            tmp = mm.novo(); cl.desenha(tmp, x0, slot, L)
            if t >= s.t_total2:
                y = cl.y_tela("total", slot, L)
                if y + 84 > slot: mm.cola(tmp, _total_limpo().crop((0, max(0, int(slot - y)), 370, 84)), x0, max(y, slot))
            if t >= s.t_check:
                y = cl.y_tela("check", slot, L) + 52; pk = mm.mola(prog(t, s.t_check, 0.45))
                if y > slot + 30: mm.cola_centro(tmp, _check(66), x0 + cl.larg / 2, y, clamp((t - s.t_check) / 0.1), 0.5 + 0.5 * pk)
            if t >= s.t_carimbo:
                y = cl.y_tela("carimbo", slot, L) + 56; pc = prog(t, s.t_carimbo, 0.22)
                mm.cola_centro(tmp, _carimbo_img(), x0 + cl.larg / 2, y, clamp(pc / 0.4), 1.5 - 0.5 * ease(pc), -9.0)
            mm.cola(img, tmp, 0, dsai, a_sai)
        poe_impressora(img, cx, slot + dsai, t, 420, 620, led=(1.0 if s.t_print2 <= t <= s.L2[-1][0] + 0.1 else 0.3) * a_sai,
                       tremor=1.2 if s.t_print2 <= t <= s.L2[-1][0] else 0.0)

    def cta(s, img, t):
        tc = t - s.t_cta
        ov = mm.novo((3, 8, 18, int(255 * 0.82 * ease(prog(t, s.t_cta - 0.12, 0.4))))); img.alpha_composite(ov)
        if tc < 0: return
        pul = 0.5 + 0.5 * math.sin(tc * 5.0); kb = prog(tc, 2.3, 0.5)
        if kb > 0: mm.brilho(img, W / 2, 1140, 440 + 70 * pul, mm.AZUL_CLARO, (0.16 + 0.42 * pul) * kb)
        rng = np.random.default_rng(5)                                  # partículas subindo (fora dos textos)
        for i in range(34):
            x0, y0, v, f = rng.uniform(100, 980), rng.uniform(0, 1), rng.uniform(60, 120), rng.uniform(0, 6.28)
            y = 1620 - ((y0 * 620 + tc * v) % 620); a = 0.75 * math.sin(math.pi * ((1620 - y) / 620)) * prog(tc, 0.4, 0.6)
            if (1040 < y < 1370 and 150 < x0 < 930) or (1350 < y < 1460 and 280 < x0 < 800): continue
            mm.disco(img, x0 + 14 * math.sin(tc * 1.3 + f), y, 3 + (i % 4), mm.AZUL_CLARO if i % 4 else mm.LIMAO, a)
        ag = prog(tc, 1.0, 0.5)                                         # metade de cima também viva: brilhos em volta do logo
        for i, (dx, dy) in enumerate(((-300, 380), (300, 400), (-370, 580), (370, 580), (-210, 300), (225, 310), (-440, 930), (440, 930))):
            f = (tc * 0.8 + i * 0.29) % 1.0; kk = math.sin(math.pi * f) * ag
            if kk > 0.03:
                mm.brilho(img, W / 2 + dx, dy - 34 * f, 50 * kk + 8, mm.AZUL_CLARO, 0.85 * kk); mm.disco(img, W / 2 + dx, dy - 34 * f, 3 + 5 * kk, mm.BRANCO, kk)
        mm._cartao_oferta(); limao = mm.LIMAO
        try:
            mm.LIMAO = mm.AZUL_CLARO; mm.cta(img, tc, fundo=False)      # "MinhaMoto" azul claro no título (truque do estilo_2)
        finally:
            mm.LIMAO = limao
        pn = prog(tc, s.t_nota, 0.5)                                    # "Leve a lista na próxima revisão" (fala do CTA), pequeno
        if pn > 0:
            mm.texto(img, "Leve a lista na próxima revisão", W / 2, 1236 + 14 * (1 - ease(pn)), 600, 40, (214, 226, 246), ease(pn), "lista", mm.LIMAO)


# =====================================================================================================================
# peças gráficas pequenas (cache)
# =====================================================================================================================
@functools.lru_cache(maxsize=None)
def _furo(w, h):
    S = 2; lay = Image.new("RGBA", (w * S, h * S), (16, 30, 58, 150)); d = ImageDraw.Draw(lay)
    x = 6 * S
    for yy in (4 * S, h * S - 4 * S):
        x = 6 * S
        while x < w * S - 6 * S: d.line((x, yy, min(x + 12 * S, w * S - 6 * S), yy), fill=(150, 162, 186, 200), width=2 * S); x += 20 * S
    f = mm.fonte(600, 30 * S); txt = "não incluído"; tw = d.textlength(txt, font=f)
    d.text(((w * S - tw) / 2, h * S / 2 - 30 * S * 0.72), txt, font=f, fill=(176, 190, 214, 255))
    return lay.resize((w, h), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _cartao_fala(w, h):
    S = 2; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 40 * S, fill=(20, 40, 78, 225), outline=(120, 170, 240, 90), width=2 * S)
    return lay.resize((w, h), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _icone(lado):
    return Image.open(os.path.join(mm.ASSETS, "icon.png")).convert("RGBA").resize((lado, lado), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _total_cheio(aceso=True):
    w, h = 620, 112; S = 2
    m = Image.new("L", (w * S, h * S), 0); tinta(m, 40 * S, 30 * S, "Total", 700, 44 * S, 1.2 * S)
    mv = Image.new("L", (w * S, h * S), 0); tinta(mv, w * S - 40 * S, 22 * S, TOTAL_CHEIO, 800, 54 * S, 1.2 * S, "r")
    m = m.resize((w, h), Image.LANCZOS); mv = mv.resize((w, h), Image.LANCZOS)
    lay = Image.new("RGBA", (w, h), TINTA + (0,)); lay.putalpha(m)
    v = Image.new("RGBA", (w, h), VERMELHO + (0,)); v.putalpha(mv if aceso else Image.eval(mv, lambda x: int(x * 0.25)))
    lay.alpha_composite(v); return lay

@functools.lru_cache(maxsize=None)
def _total_limpo():
    w, h = 370, 84; S = 2; m = Image.new("L", (w * S, h * S), 0)
    tinta(m, 26 * S, 24 * S, "Total", 700, 32 * S, 1.2 * S)
    mv = Image.new("L", (w * S, h * S), 0); tinta(mv, w * S - 26 * S, 18 * S, "R$ 150,00", 800, 40 * S, 1.2 * S, "r")
    m = m.resize((w, h), Image.LANCZOS); mv = mv.resize((w, h), Image.LANCZOS)
    lay = Image.new("RGBA", (w, h), TINTA + (0,)); lay.putalpha(m)
    v = Image.new("RGBA", (w, h), mm.AZUL_ESC + (0,)); v.putalpha(mv); lay.alpha_composite(v); return lay

@functools.lru_cache(maxsize=None)
def _check(d):
    S = 4; lay = Image.new("RGBA", (d * S, d * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    dr.ellipse((0, 0, d * S - 1, d * S - 1), fill=mm.LIMAO + (255,))
    dr.line([(d * S * 0.28, d * S * 0.52), (d * S * 0.44, d * S * 0.68), (d * S * 0.73, d * S * 0.36)], fill=mm.NAVY + (255,), width=int(d * S * 0.11), joint="curve")
    return lay.resize((d, d), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _carimbo_img():
    """Carimbo 'Registrado' em tinta azul (com falhas de tinta)."""
    tam = 34; txt = "Registrado"; tw = mm.larg(txt, 800, tam); w, h = int(tw + 100), 82; S = 2
    m = Image.new("L", (w * S, h * S), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((3 * S, 3 * S, w * S - 3 * S, h * S - 3 * S), 18 * S, outline=255, width=5 * S)
    cx0 = 30 * S; cy0 = h * S / 2
    d.line([(cx0, cy0), (cx0 + 10 * S, cy0 + 11 * S), (cx0 + 30 * S, cy0 - 12 * S)], fill=255, width=6 * S, joint="curve")
    d.text((64 * S, h * S / 2 - tam * S * 0.66), txt, font=mm.fonte(800, tam * S), fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    rng = np.random.default_rng(17); g = np.asarray(Image.fromarray((rng.random((h // 2, w // 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    a = np.asarray(m, np.float32) * np.clip(0.55 + g * 0.7, 0, 0.92)
    lay = Image.new("RGBA", (w, h), mm.AZUL_ESC + (0,)); lay.putalpha(Image.fromarray(a.astype(np.uint8))); return lay

def anel(img, x0, y0, x1, y1, a, cor=mm.LIMAO, esp=6, raio=30):
    lay = _anel(int(x1 - x0) + 40, int(y1 - y0) + 40, esp, raio, cor); mm.cola(img, lay, x0 - 20, y0 - 20, a)

@functools.lru_cache(maxsize=32)
def _anel(w, h, esp, raio, cor):
    S = 2; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((20 * S, 20 * S, (w - 20) * S, (h - 20) * S), raio * S, outline=cor + (255,), width=esp * S)
    glow = lay.filter(ImageFilter.GaussianBlur(9 * S)); out = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    out.alpha_composite(glow); out.alpha_composite(lay)
    return out.resize((w, h), Image.LANCZOS)

def recorte(img, x0, y0, x1, y1, p, a):
    """Tracejado limão contornando a linha que vai ser recortada (cresce em volta)."""
    if a <= 0 or p <= 0: return
    w, h = x1 - x0, y1 - y0; per = 2 * (w + h); lay = mm.novo(tam=(int(w) + 10, int(h) + 10)); d = ImageDraw.Draw(lay)
    def ponto(u):
        u = u % per
        if u < w: return 5 + u, 5
        u -= w
        if u < h: return 5 + w, 5 + u
        u -= h
        if u < w: return 5 + w - u, 5 + h
        u -= w; return 5, 5 + h - u
    u = 0.0
    while u < per * p:
        pts = [ponto(u + v) for v in np.linspace(0, 12, 5)]; d.line(pts, fill=mm.LIMAO + (255,), width=4); u += 22
    mm.cola(img, lay, x0 - 5, y0 - 5, a)


# =====================================================================================================================
# som próprio (impressora térmica, rasgo, carimbo): sintetizado aqui
# =====================================================================================================================
def termica(dur, seed=1, forca=1.0):
    n = int(dur * som.SR); t = np.arange(n) / som.SR; rng = np.random.default_rng(seed)
    f = 410 + 30 * np.sin(2 * np.pi * 3 * t) + rng.uniform(-20, 20)
    zum = np.sign(np.sin(2 * np.pi * np.cumsum(f) / som.SR))
    passo = (np.sin(2 * np.pi * 52 * t) > 0.2).astype(float)            # o motor de passo "picota"
    x = som.bp(zum, 700, 4200) * (0.45 + 0.55 * passo) * 0.5 + som.bp(rng.standard_normal(n), 2600, 8000) * 0.35 * (0.5 + 0.5 * passo)
    e = np.minimum(1, t / 0.012) * np.minimum(1, (dur - t) / 0.03)
    return x * e * 0.32 * forca

def rasgo():
    n = int(0.42 * som.SR); t = np.arange(n) / som.SR; rng = np.random.default_rng(23)
    x = som.bp(rng.standard_normal(n), 1300, 7000)
    crack = np.zeros(n); idx = rng.integers(0, n, 140); crack[idx] = rng.uniform(0.5, 1.5, 140)
    crack = np.convolve(crack, np.exp(-np.arange(200) / 30), "same")
    env = np.sin(np.pi * np.clip(t / 0.42, 0, 1)) ** 0.6
    return (x * (0.4 + 0.6 * np.clip(crack, 0, 1.5)) * env) * 0.45

def carimbo():
    x = np.zeros(int(0.4 * som.SR)); som.por(x, som.soco(), 0.0, 0.9); som.por(x, som.clique(), 0.0, 0.6); return x


# =====================================================================================================================
# saída
# =====================================================================================================================
def caminhos(g):
    base = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    return base + ".mp4", base + " - folha.jpg", base + " - recortes.jpg"

def tempos_chave(pc):
    P = pc.P
    return dict(primeiro=0.0, gancho=P("geral.", 0) + 0.1, riscado=pc.t_risca + 0.45, estoura=pc.F[1][1] - 0.05,
                esquecido=pc.t_cai + 0.3, total=pc.t_total + 0.45, rasgo=pc.t_rasga + 0.18, marca=P("MinhaMoto", 3) + 0.35,
                celular=pc.t_cel + 0.95, oleo=pc.t_oleo + 0.4, vela=pc.t_vela + 0.4, selo=pc.t_selo + 0.6,
                mostra=pc.t_mostra + 0.8, limpo=pc.t_check + 0.3, registrado=pc.t_carimbo + 0.6,
                baixe=pc.t_baixe + 0.05, cta=pc.t_cta + 3.0, fim=pc.dur - 0.05)

def voz_com_pausas(mp3, cortes, saida):
    import subprocess, soundfile as sf
    os.makedirs(os.path.dirname(saida), exist_ok=True); bruto = saida.replace(".wav", "_orig.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(som.SR), bruto], check=True)
    x, sr = sf.read(bruto); partes = []; ini = 0; f = int(0.012 * sr)
    for corte, pausa in sorted(cortes):
        k = int(corte * sr); a = x[ini:k].copy(); a[-f:] *= np.linspace(1, 0, f)
        if ini > 0: a[:f] *= np.linspace(0, 1, f)
        partes += [a, np.zeros(int(pausa * sr))]; ini = k
    b = x[ini:].copy(); b[:f] *= np.linspace(0, 1, f); partes.append(b)
    sf.write(saida, np.concatenate(partes), sr); return saida

def audio(pc):
    os.makedirs(TMP, exist_ok=True); wav = os.path.join(TMP, f"audio_{pc.g}.wav")
    tr = som.trilha(pc.dur, estilo="k6", calmo=[(0, pc.F[1][0] - 0.3), (pc.t_rasga + 0.3, pc.t_cel + 1.5)],
                    impactos=[pc.t_rasga, pc.t_cta], subidas=[(pc.t_cta - 1.0, pc.t_cta)], seed=7)
    vz = pc.tp.get("audio")
    if vz and pc.tp.get("pausas"): vz = voz_com_pausas(vz, pc.tp["pausas"], os.path.join(TMP, f"voz_{pc.g}_pausas.wav"))
    som.mixar(wav, pc.dur, voz=vz, trilha_=tr, sfx=[(max(0.0, t), n, db) for t, n, db in pc.sfx if t < pc.dur - 0.05])
    return wav

def confere(pc):
    """Travas de formato: texto em x 140–940 / y 300–1500; cupons e celular dentro da área."""
    for b in pc.blocos:
        w = mm.larg(b["txt"], 800, pc.leg_tam); assert not mm.fora_da_area((W / 2 - w / 2, LEG_CY - 48, W / 2 + w / 2, LEG_CY + 48), True), b
    assert mm.larg(pc.k1[0], 800, 104) <= 800 and mm.larg("MinhaMoto", 800, 124) <= 800
    assert W / 2 - 310 + 40 >= mm.TX0 and W / 2 + 310 - 40 <= mm.TX1          # texto do cupom cheio
    assert 778 - 185 + 26 >= mm.TX0 and 778 + 185 - 26 <= mm.TX1             # texto do cupom limpo
    assert 778 + 210 <= mm.SEG[2]                                             # impressora 2
    assert mm.larg("Leve a lista na próxima revisão", 600, 40) <= 800
    assert mm.larg("Do manual do seu modelo", 700, 28) + 60 <= 800
    assert LEG_ALTO - 48 >= mm.SEG[1]
    for z in (pc.ZI, pc.Z2, pc.Z3):                                           # celular inteiro na área quando apresentado
        larg, borda, e, h, cx, cy = pc._geo(dict(z)); assert not mm.fora_da_area((cx - larg / 2, cy - h / 2, cx + larg / 2, cy + h / 2)), z
    for a, b in ITENS_LIMPO: assert _larg_tr(a, 500, 24, 1.4) + _larg_tr(b, 600, 24, 1.4) + 30 <= 370 - 52, a
    for a, b in ITENS_CHEIO + [("Fluido de freio", "R$ 40,00")]: assert _larg_tr(a, 500, 38, 1.4) + _larg_tr(b, 600, 38, 1.4) + 30 <= 620 - 80, a

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; g = args[0] if args else "G2"
    pc = Peca(g); confere(pc); mp4, folha_jpg, rec_jpg = caminhos(g); ch = tempos_chave(pc)
    print(f"R1-{N} {g}: {pc.dur:.2f} s ({'voz real' if pc.tp['real'] else 'tempo estimado'})")
    if "--quadros" in sys.argv:
        extra = [float(a.split("=")[1]) for a in sys.argv if a.startswith("--t=")]
        ts = sorted(set([round(v, 2) for v in ch.values()] + extra)) if "--so" not in sys.argv else extra
        for p in mm.render(None, pc.dur, pc.desenha, so_quadros=ts, pasta_quadros=os.path.join(TMP, f"quadros_{g}")): print(p)
        return
    os.makedirs(voz.PECAS, exist_ok=True); wav = audio(pc)
    mm.render(mp4, pc.dur, pc.desenha, audio=wav)
    mm.folha_quadros(mp4, folha_jpg, fps=3, colunas=10, larg_q=216)
    mm.folha_recortes([pc.desenha(ch[k]) for k in ("primeiro", "gancho", "estoura", "oleo", "limpo", "cta")], rec_jpg,
                      rotulos=["1º quadro", "gancho", "orçamento cheio", "prova: lista do app", "cupom limpo", "CTA"])
    print(mp4); print(folha_jpg); print(rec_jpg)

if __name__ == "__main__":
    main()
