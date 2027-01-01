#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 7 · "Leve isso pra oficina" · ORÇAMENTO DE OFICINA (papel térmico + tipografia cinética).

python estilo_7.py G2            -> MP4 + folha + recortes em agencia/estudio/pecas/ESTILOS-MM-Leo/
python estilo_7.py G2 --quadros  -> só quadros-chave em PNG (_tmp/estilo_7/quadros_G2/)

Rodada 2 (12/12): narração nova de 35 s, cupom crível (óleo + 3 itens a mais), a moto dela na garagem e
mini-tour do app (garagem, manutenção, lista, histórico). Backup da rodada 1 em _tmp/estilo_7/estilo_7_r1.py.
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

PAUSAS = {"G2": {}}       # rodada 2: narração nova, sem respiros extras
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
    """Impressora sem marca, acabamento premium: corpo grafite acetinado, chanfro iluminado, painel do lábio,
    grade discreta, fenda com luz interna. Desenhada em 2x."""
    S = 2; w, h = larg * S, alt * S; lip = 120 * S; r = 46 * S
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, -90 * S, w - 1, h - 1), r, fill=255)
    g = np.linspace(0, 1, h)[:, None]
    tom = np.array((17, 21, 30)) * (1 - g[..., None]) + np.array((40, 46, 60)) * g[..., None]
    arr = np.repeat(tom, w, axis=1).astype(np.float32)
    # painel do lábio (um degrau mais claro, com gradiente próprio)
    gl = np.linspace(0, 1, lip)[:, None]
    arr[h - lip:, :, :] = (np.array((52, 59, 76)) * (1 - gl[..., None]) + np.array((33, 38, 50)) * gl[..., None])
    xx = np.linspace(-1, 1, w)[None, :, None]
    arr *= (1 - 0.10 * xx ** 2)                                                     # leve volume lateral
    yy, xg = np.mgrid[0:h, 0:w]
    sheen = np.exp(-(((xg - w * 0.3) + (yy - h) * 0.5) / (w * 0.13)) ** 2) * 22   # reflexo diagonal
    arr += sheen[..., None]
    lay = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA"); lay.putalpha(m); d = ImageDraw.Draw(lay)
    d.line((r, h - lip, w - r, h - lip), fill=(92, 102, 124, 255), width=2 * S)            # aresta do degrau (chanfro com luz)
    d.line((r, h - lip + 2 * S, w - r, h - lip + 2 * S), fill=(12, 14, 20, 255), width=S)
    for i in range(6):                                                                    # grade discreta
        x0 = 54 * S + i * 22 * S; d.rounded_rectangle((x0, h - lip + 30 * S, x0 + 12 * S, h - lip + 58 * S), 6 * S, fill=(18, 21, 29, 255))
    # fenda com luz interna fria
    d.rounded_rectangle((30 * S, h - 34 * S, w - 30 * S, h - 14 * S), 10 * S, fill=(4, 5, 9, 255))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
    dg.rounded_rectangle((60 * S, h - 27 * S, w - 60 * S, h - 21 * S), 3 * S, fill=(120, 180, 255, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(5 * S)); lay.alpha_composite(glow)
    d.line((34 * S, h - 37 * S, w - 34 * S, h - 37 * S), fill=(110, 120, 144, 255), width=S)  # fio de luz na borda da fenda
    # chanfro: contorno claro fino só embaixo (luz de cima pega na quina)
    cont = Image.new("L", (w, h), 0); ImageDraw.Draw(cont).rounded_rectangle((0, -90 * S, w - 1, h - 1), r, outline=255, width=3 * S)
    cont = Image.fromarray((np.asarray(cont, np.float32) * np.clip((yy / h - 0.55) / 0.45, 0, 1) * 0.45).astype(np.uint8))
    hl = Image.new("RGBA", (w, h), (150, 165, 195, 0)); hl.putalpha(cont); lay.alpha_composite(hl)
    lay = lay.resize((larg, alt), Image.LANCZOS)
    sh, pad, dy = mm.sombra_de(lay, 28, 0.75, 22)
    out = Image.new("RGBA", (larg + 2 * pad, alt + 2 * pad), (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(lay, (pad, pad))
    return out, pad

def poe_impressora(img, cx, slot_y, t, larg=700, alt=560, led=0.0, tremor=0.0, luz=0.0):
    lay, pad = impressora(larg, alt)
    jx = tremor * (math.sin(t * 91) + 0.6 * math.sin(t * 57)); jy = tremor * 0.5 * math.sin(t * 77)
    x = cx - larg / 2 - pad + jx; y = slot_y - (alt - 22) - pad + jy
    mm.cola(img, lay, x, y)
    if luz > 0:                                                    # a luz da fenda vaza no papel quando imprime
        mm.brilho(img, cx + jx, slot_y + 10 + jy, larg * 0.32, (120, 180, 255), 0.22 * luz)
    if led > 0:                                                    # led limão (detalhe) aceso enquanto imprime
        lx, ly = cx + larg / 2 - 52 + jx, slot_y - 72 + jy
        mm.brilho(img, lx, ly, 26, mm.LIMAO, 0.45 * led); mm.disco(img, lx, ly, 5, mm.LIMAO, led)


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
    """Tira de papel com as linhas na ordem de impressão: o cabeçalho fica no alto e cada linha nova aparece embaixo (leitura natural).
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
        s.serra = serra                                                   # serrilhado na ponta que vai descendo (aplicado no recorte)
        s.img = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), alfa]), "RGBA")
        s.furo = None
        sh, pad, dy = mm.sombra_de(s.img, 16, 0.6, 14); s.sombra = (sh, pad, dy)

    def top(s, k): return s.cum[k]                                    # rodada 2: lê de cima pra baixo (cabeçalho no alto)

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
        y_img0 = 0
        src = s.furo if (furado and s.furo is not None) else s.img
        lay = src.crop((0, 0, s.larg, vis))
        if s.serra and vis == L:                                          # ponta serrilhada embaixo
            a = np.asarray(lay.getchannel("A")).copy(); dente = 16; prof = 9
            for x in range(s.larg):
                f = abs(((x % dente) / dente) - 0.5) * 2; a[max(0, vis - int(prof * (1 - f)) - 1):, x] = 0
            lay.putalpha(Image.fromarray(a))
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
        y0, h = s.pos[rid]; return slot_y + y0


def item(txt, preco, rid=None):
    d = dict(kind="item", txt=txt, preco=preco, h=92)
    if rid: d["id"] = rid
    return d

# 11/12 (Léo): situação crível. Foi trocar o óleo e saiu com mais 3 itens "de brinde", sem saber se precisava.
ITENS_CHEIO = [("Troca de óleo", "R$ 60,00", "oleo"), ("Filtro de ar", "R$ 70,00", "x1"), ("Kit relação", "R$ 180,00", "x2"),
               ("Limpeza de bico", "R$ 90,00", "x3")]
TOTAL_CHEIO = "R$ 400,00"            # 60 + 70 + 180 + 90 (o fluido de freio, que precisava, ficou de fora)

@functools.lru_cache(maxsize=None)
def cupom_cheio():
    rows = [dict(kind="margem", h=34), dict(kind="titulo", txt="Orçamento", dir="nº 0427", h=96),
            dict(kind="sub", txt="Serviços e peças", h=52), dict(kind="sep", h=34)]
    rows += [item(a, b, c) for a, b, c in ITENS_CHEIO]
    rows += [dict(kind="sep", h=30), dict(kind="total", h=112, din=True, id="total"), item("Fluido de freio", "R$ 40,00", "fluido"),
             dict(kind="margem", h=46)]
    c = Cupom(rows, 620, 38, seed=5); c.fura("fluido"); return c

@functools.lru_cache(maxsize=None)
def cupom_gancho():
    """Rodada 3: orçamento em branco do gancho (o 'sem saber' em papel)."""
    rows = [dict(kind="margem", h=26), dict(kind="titulo", txt="Orçamento", dir="nº 0426", h=80),
            dict(kind="sub", txt="Serviços e peças", h=44), dict(kind="sep", h=28)]
    rows += [dict(kind="item", txt="Serviço ?", preco="R$ ?", h=66, id=f"g{i}") for i in (1, 2, 3)]
    rows += [dict(kind="sep", h=28), dict(kind="item", txt="Total", preco="R$ ?", h=80), dict(kind="margem", h=30)]
    return Cupom(rows, 520, 34, seed=4)

ITENS_LIMPO = [("Troca de óleo", "60,00"), ("Vela de ignição", "30,00"), ("Fluido de freio", "40,00")]
TOTAL_LIMPO = "R$ 130,00"

@functools.lru_cache(maxsize=None)
def cupom_limpo():
    rows = [dict(kind="margem", h=20), dict(kind="titulo", txt="Orçamento", dir="nº 0428", h=76),
            dict(kind="sub", txt="Itens da lista do app · R$", h=44), dict(kind="sep", h=28)]
    rows += [dict(kind="item", txt=a, preco=b, h=58) for a, b in ITENS_LIMPO]
    rows += [dict(kind="sep", h=28), dict(kind="total", h=84, din=True, id="total"), dict(kind="check", h=104, din=True, id="check"),
             dict(kind="margem", h=30)]
    return Cupom(rows, 370, 24, seed=9)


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
    # celular: largura, centro x, topo, rolagem (px da captura), giro 3D. A legenda fica EM CIMA nas cenas do app
    # (y 470) e o aparelho começa em y 560: nenhuma tarja passa por cima do print.
    ZI = dict(larg=400, cx=540, topo=560, rolar=1, ang=0.0)
    ZG = dict(larg=1040, cx=540, topo=560, rolar=900, ang=0.0)       # garagem: cartão "Minha Titan · Titan · 2022"
    ZM0 = dict(larg=860, cx=540, topo=560, rolar=1, ang=0.0)          # manutenção/lista no topo (modelo e ano no cabeçalho)
    ZM1 = dict(larg=860, cx=540, topo=560, rolar=1440, ang=0.0)       # manutenção: Trocar / Lubrificar / Inspecionar
    ZL1 = dict(larg=860, cx=540, topo=560, rolar=1170, ang=0.0)       # lista: óleo, vela, fluido
    ZH1 = dict(larg=860, cx=540, topo=560, rolar=1250, ang=0.0)       # histórico rolado: registros por mês
    Z3 = dict(larg=360, cx=318, topo=478, rolar=1, ang=20.0)          # mostrando a tela pro mecânico
    Z3F = dict(larg=360, cx=-260, topo=478, rolar=1, ang=20.0)        # sai pela esquerda (entra a comparação 400 → 130)
    ZS = dict(larg=760, cx=540, topo=560, rolar=1, ang=0.0)           # Saúde inteira: km da moto + medidor 89%
    ZS2 = dict(larg=780, cx=540, topo=552, rolar=1, ang=0.0)          # aproxima devagar (nunca parado)

    def __init__(s, g):
        s.g = g; s.v = v = VARS.get(g, VAR_F41); tp = voz.tempos(g, "G1") if g in VARS else voz.tempos(N, g); s.tp = tp
        P = lambda tr, f=None, o=0: voz.palavra_t(tp, tr, f, o)
        s.P = P; s.F = [voz.fala_t(tp, i) for i in range(9)]
        pal = tp["palavras"]
        # ---- gancho (rodada 3): impressora já imprimindo forte no 1º quadro, cupom em branco com "?", frase grande
        w0 = [p for p in pal if p["fala"] == 0]; T = lambda i: w0[i]["t0"] - 0.04
        ks, i = [], 0                                                     # 5 linhas do gancho (A1, A2 | B1, B2, B3); B3 pode ser vazia
        for txt in v["gancho"]:
            n = len(txt.split()) if txt else 0; ks.append((txt, [T(i + k) for k in range(n)])); i += n
        ks[0][1][0] = -0.3
        s.kA1, s.kA2, s.kB1, s.kB2, s.kB3 = ks
        s.t_fase = s.kB1[1][0] + 0.04 - 0.08                              # 1ª linha B: troca de frase + carimbo "?"
        s.t_exato = s.kB2[1][0]; s.t_gfim = w0[-1]["t0"]
        s.t_sai_gancho = s.F[1][0] - 0.12
        s.t_gtear = s.F[1][0] - 0.36                                      # o cupom em branco é arrancado
        cg = cupom_gancho(); s.cg = cg
        s.Lg = [(0.0, 120.0), (0.5, 250.0), (1.1, float(cg.Ltot))]
        s.Lgx, s.Lgy = np.array([a for a, _ in s.Lg]), np.array([b for _, b in s.Lg])
        # ---- cupom cheio: óleo + 3 itens a mais; total; o fluido de freio entra e cai; total pisca vermelho
        c = cupom_cheio(); s.cup = c; ix = {r.get("id"): k for k, r in enumerate(c.rows)}
        s.t_cab = s.F[1][0] - 0.22
        L = [(0.0, 0.0)]
        L.append((s.t_cab, 14.0)); L.append((s.t_cab + 0.45, float(c.cum[ix["oleo"]])))
        def linha(t0, k, d=0.24):
            L.append((t0, float(c.cum[k]))); L.append((t0 + d, float(c.cum[k] + c.rows[k]["h"])))
        s.t_oleo_p = P("trocar", 1) - 0.02; linha(s.t_oleo_p, ix["oleo"])
        s.t_x = [P("mais", 1) - 0.06, P("três", 1) - 0.02, P("itens", 1) - 0.02]
        linha(s.t_x[0], ix["x1"]); linha(s.t_x[1], ix["x2"]); linha(s.t_x[2], ix["x3"])
        s.t_tot = P("nota,", 1) - 0.06; linha(s.t_tot, ix["x3"] + 1, 0.08); linha(s.t_tot + 0.08, ix["total"], 0.26)
        s.t_duvida = [P("sem", 1), P("saber", 1), P("precisava.", 1)]  # os "?" pulsam na dúvida
        s.t_fluido = P("precisava", 2) - 0.2; linha(s.t_fluido, ix["fluido"], 0.26); linha(s.t_fluido + 0.26, ix["fluido"] + 1, 0.1)
        s.t_corta = s.t_fluido + 0.42
        s.t_levanta = P("mesmo", 2) - 0.02
        s.t_cai = P("vezes", 2) - 0.1
        s.t_verm = P("trás.", 2) - 0.08                                   # o total fica vermelho e pisca
        s.L = L; s.Lx, s.Ly = np.array([a for a, _ in L]), np.array([b for _, b in L])
        s.t_rasga = s.F[3][0] - 0.32
        # ---- app: marca + celular entram JUNTOS (sem vazio depois do rasgo)
        s.t_marca = P("No", 3) - 0.1
        s.k_no = ("No app", [P("No", 3) - 0.04, P("app", 3) - 0.04])
        s.k_mm = ("MinhaMoto", [P("MinhaMoto", 3) - 0.06])
        s.t_cel = s.t_marca + 0.06
        s.t_sai_marca = P("você", 3) - 0.32                               # a marca sai antes da legenda de cima entrar
        s.t_zg = P("moto:", 3) + 0.05                                     # aproxima no cartão da moto
        s.t_sau = s.F[4][0] - 0.12                                        # Saúde: medidor 89% e km da moto
        s.t_man = P("quais", 4) - 0.12                                    # troca para Manutenção
        s.t_m1 = P("componentes", 4) + 0.25
        s.t_m0 = P("quando", 4) - 0.42
        s.t_lis = s.F[5][0] - 0.12                                        # troca para Lista para revisão
        s.t_l1 = P("qual", 5) - 0.5
        s.t_his = s.F[6][0] - 0.08                                        # troca para Histórico
        s.t_h1 = P("histórico", 6) - 0.2
        s.t_mostra = s.F[7][0] - 0.1                                      # celular vai pro lado e vira
        s.t_gasta = P("não", 7) - 0.1                                     # celular sai; entra o orçamento antigo (R$ 400) riscado
        s.t_risca2 = P("gasta", 7) + 0.05
        s.t_chip = P("evita", 7) - 0.06                                   # 400 → 130
        s.t_selo = P("trocando", 7) - 0.06                                # selo "Na hora certa"
        s.trocas = [(s.t_cel, "01-garagem"), (s.t_sau, "02-saude"), (s.t_man, "03-manutencao"), (s.t_lis, "10-lista-revisao"),
                    (s.t_his, "06-historico"), (s.t_mostra, "10-lista-revisao")]
        s.movs = [(s.t_zg, 0.6, s.ZG), (s.t_sau, 0.55, s.ZS), (s.t_sau + 0.6, 3.0, s.ZS2), (s.t_man, 0.55, s.ZM0),
                  (s.t_m1, 0.55, s.ZM1), (s.t_m0, 0.5, s.ZM0),
                  (s.t_lis, 0.4, s.ZM0), (s.t_l1, 0.5, s.ZL1), (s.t_his, 0.4, s.ZM0), (s.t_h1, 1.9, s.ZH1), (s.t_mostra, 0.65, s.Z3),
                  (s.t_gasta - 0.3, 0.5, s.Z3F)]
        # destaques (página do app em px da captura): anel por fora do texto, ou sublinhado por baixo; nascem no tamanho final
        s.dest = [
            ("01-garagem", "anel", (88, 1774, 418, 1912), P("modelo,", 3) - 0.06, P("ano.", 3) - 0.08),
            ("01-garagem", "sub", (225, 1908, 324, 1908), P("ano.", 3) - 0.06, s.t_sau),
            ("02-saude", "anel", (420, 1180, 774, 1374), P("saúde", 4) - 0.06, P("quilometragem", 4) + 0.3),
            ("02-saude", "anel", (728, 628, 1100, 728), P("quilometragem", 4) - 0.02, s.t_man),
            ("03-manutencao", "anel", (54, 1869, 578, 2129), P("troca,", 4) - 0.04, s.t_m0),
            ("03-manutencao", "anel", (603, 1869, 1127, 2129), P("lubrificação", 4) - 0.04, s.t_m0),
            ("03-manutencao", "anel", (54, 2442, 1124, 2702), P("revisão,", 4) - 0.04, s.t_m0),
            ("03-manutencao", "anel", (80, 934, 772, 1134), P("fazer", 4) - 0.1, s.t_lis),
            ("10-lista-revisao", "sub", (99, 580, 500, 580), P("da", 5) - 0.04, s.t_l1),
            ("10-lista-revisao", "anel", (78, 1550, 1103, 1772), P("óleo,", 5) - 0.05, s.t_his),
            ("10-lista-revisao", "anel", (78, 2004, 1103, 2226), P("vela,", 5) - 0.05, s.t_his),
            ("10-lista-revisao", "anel", (78, 2260, 1103, 2480), P("fluido.", 5) - 0.05, s.t_his),
        ]
        # ---- cena final: impressora 2 + cupom limpo
        s.t_imp2 = s.t_mostra + 0.1
        s.t_print2 = P("chega", 7) - 0.3
        # ---- CTA: entra junto com "Baixe"
        s.t_baixe = s.F[8][0]
        s.t_cta = s.t_baixe - 0.36
        s.t_sai5 = s.t_cta - 0.22
        s.t_leve = P(v["cta_ancora"], 8)
        s.t_nota = max(s.t_leve - s.t_cta, 2.4)
        s.dur = round(max(s.t_cta + mm.CTA_DUR, s.F[8][1] + FIM_CTA), 3)
        cl = cupom_limpo(); s.cl = cl; LL = [(0.0, 0.0), (s.t_print2, 0.0)]; tt = s.t_print2
        for k, r in enumerate(cl.rows):
            d = 0.07 if r["kind"] in ("margem", "sep") else (0.2 if r["kind"] in ("total", "check") else 0.16)
            tt += d; LL.append((tt, float(cl.cum[k] + r["h"])))
            if r.get("id") == "total": s.t_total2 = tt - d
            if r.get("id") == "check": s.t_check = tt
        s.L2 = LL; s.L2x, s.L2y = np.array([a for a, _ in LL]), np.array([b for _, b in LL])
        s.legenda_blocos(); s.sons()

    def Lc(s, t): return float(np.interp(t, s.Lx, s.Ly))

    # ---------- legenda ----------
    def legenda_blocos(s):
        tp = s.tp
        cortes, dest = s.v["cortes"], s.v["dest"]
        _cortes_f41 = {1: ["Você vai pra trocar o óleo…", "e sai com mais três itens", "na nota, sem saber", "se precisava."],
                  2: ["E o que precisava", "mesmo às vezes", "fica pra trás."],
                  3: [None, "você cadastra a sua moto:", "o seu modelo,", "o seu ano."],
                  4: ["Ele mostra a saúde", "da sua moto", "e, pela quilometragem", "dela, quais", "componentes precisam",
                      "de troca, lubrificação", "ou revisão,", "*e quando fazer cada um."],
                  5: ["Tem as peças certas", "da sua moto:", "qual óleo,", "qual vela,", "qual fluido."],
                  6: ["E guarda o histórico", "de tudo que foi feito."],
                  7: ["Na oficina, você", "já chega sabendo", "o que trocar:", "não gasta à toa", "e evita prejuízo,",
                      "#trocando sempre na hora certa."]}
        _dest_f41 = {1: "óleo|três|itens", 2: "precisava|trás", 3: "moto|modelo|ano", 4: "saúde|quilometragem|troca|lubrificação|revisão|quando",
                5: "óleo|vela|fluido", 6: "histórico", 7: "sabendo|trocar|toa|prejuízo"}
        if cortes is None: cortes, dest = _cortes_f41, _dest_f41
        s.blocos = []
        for f, lista in cortes.items():
            pal = [p for p in tp["palavras"] if p["fala"] == f]; i = 0
            for c in lista:
                if c is None:                                            # "No app MinhaMoto," é o texto cinético
                    assert " ".join(p["w"] for p in pal[:3]) == "No app MinhaMoto,"; i = 3; continue
                if c.startswith("#"):                                    # dito pelo selo "Na hora certa" (sem legenda junto)
                    c = c[1:]; n = len(c.split()); assert " ".join(p["w"] for p in pal[i:i + n]) == c, c; i += n; continue
                pron = c.startswith("*"); c = c.lstrip("*")              # "cada um": 'um' é pronome aqui, não artigo
                n = len(c.split()); b = pal[i:i + n]
                assert " ".join(p["w"] for p in b) == c, (c, [p["w"] for p in b])
                assert pron or c.split()[-1].lower().strip(",.:?…") not in mm.NAO_TERMINA, c
                assert n >= 2, c
                s.blocos.append(dict(txt=c, ini=b[0]["t0"] - 0.05, fim=b[-1]["t1"] + 0.3, dest=dest[f], f=f)); i += n
            assert i == len(pal), (f, i, len(pal))
        w0 = " ".join(p["w"] for p in tp["palavras"] if p["fala"] == 0)
        assert w0 == " ".join(k[0] for k in (s.kA1, s.kA2, s.kB1, s.kB2, s.kB3) if k[0]), w0
        for i, b in enumerate(s.blocos[:-1]):
            if s.blocos[i + 1]["ini"] - b["fim"] < 0.7: b["fim"] = s.blocos[i + 1]["ini"]
        for b in s.blocos:
            if b["f"] == 2 and b["fim"] > s.t_marca: b["fim"] = s.t_marca
            b["alto"] = 3 <= b["f"] <= 6                                  # cenas do app: legenda em cima
            if b["f"] == 7 and b["fim"] > s.t_selo - 0.15: b["fim"] = s.t_selo - 0.15         # o selo "Na hora certa" entra sozinho
        s.blocos[-1]["fim"] = min(s.blocos[-1]["fim"] + 0.2, s.t_cta)
        for b in s.blocos:
            if b["f"] == 7: b["fim"] = min(b["fim"], s.t_selo - 0.15)                 # nem o último bloco passa do selo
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
        sf = [(0.0, termica(1.15, 2, 1.3), -9), (0.0, "soco", -9), (0.02, "whoosh", -16)]   # 1º quadro: impressora a toda + impacto
        sf += [(s.t_fase, "soco", -8), (s.t_fase + 0.02, "pop", -11), (s.t_exato, "tique", -10), (s.t_fase - 0.2, "whoosh", -17)]
        sf += [(s.t_gtear, rasgo(), -8), (s.t_gtear + 0.04, "whoosh_desce", -15)]
        sf.append((s.t_cab, termica(0.45, 7), -12)); sf.append((s.t_oleo_p, termica(0.24, 8), -12))
        for i, a in enumerate(s.t_x): sf.append((a, termica(0.24, 10 + i), -12)); sf.append((a + 0.26, "pop", -16))
        sf.append((s.t_tot, termica(0.34, 20), -12))
        for i, a in enumerate(s.t_duvida): sf.append((a, "tique", -15))
        sf.append((s.t_fluido, termica(0.36, 30), -12)); sf.append((s.t_corta, som.risco(0.3, 8), -12)); sf.append((s.t_levanta, "pop", -14))
        sf.append((s.t_cai, "whoosh_desce", -12)); sf.append((s.t_verm, "alerta", -14))
        sf.append((s.t_rasga, rasgo(), -6)); sf.append((s.t_rasga + 0.05, "whoosh_desce", -14))
        sf.append((s.t_marca, "pop", -10)); sf.append((s.t_cel + 0.2, "pop", -13))
        for t0, d, _ in s.movs[:-1]: sf.append((t0, "whoosh" if d < 1 else "whoosh_desce", -18))
        for tela, kind, box, t0, t1 in s.dest: sf.append((t0, "tique", -13))
        for t0, _ in s.trocas[1:-1]: sf.append((t0, "clique", -12))
        sf.append((s.t_mostra, "whoosh", -15)); sf.append((s.t_imp2, "whoosh_desce", -17))
        for k in range(1, len(s.L2) - 1):
            a, b = s.L2[k][0], s.L2[k + 1][0]
            if b - a > 0.1: sf.append((a, termica(b - a, 60 + k), -14))
        sf.append((s.t_check, "acerto", -11))
        sf += [(s.t_gasta, "whoosh", -15), (s.t_risca2, som.risco(0.26, 6), -9), (s.t_chip, "pop", -11), (s.t_selo, carimbo(), -7),
               (s.t_selo + 0.05, "acerto", -14)]
        sf.append((s.t_sai5, "whoosh", -15)); sf.append((s.t_cta + 0.02, "pop", -10)); sf.append((s.t_cta + 0.78, "pop", -13))
        sf.append((s.t_cta + 1.95, "clique", -7))
        s.sfx = sf

    # ---------- celular ----------
    def tela_em(s, t):
        idx = 0
        for i, (tt, _) in enumerate(s.trocas):
            if t >= tt: idx = i
        return s.trocas[idx][1], (s.trocas[idx - 1][1] if idx > 0 else None), s.trocas[idx][0]

    def estado(s, t):
        st = dict(s.ZI)
        for t0, d, alvo in s.movs:
            if t < t0: break
            e = ease_io(prog(t, t0, d)); st = {k: lerp(st[k], alvo[k], e) for k in st}
        if t >= s.t_mostra:                                              # gira pro lado do mecânico e volta a respirar
            st["ang"] = 20 * ease_io(prog(t, s.t_mostra, 0.65)) - 4 * math.sin(max(0, t - s.t_mostra - 0.65) * 1.6) * prog(t, s.t_mostra + 0.65, 0.4)
        st["larg"] = int(round(st["larg"] / 2) * 2); st["topo"] += 2.0 * math.sin(t * 1.6)
        nome, ant, t_sw = s.tela_em(t)
        if t < s.t_zg + 0.6:                                             # garagem inteira: aproxima devagar (nunca parado)
            st["larg"] += int(12 * prog(t, s.t_cel + 0.6, 1.0) * (1 - ease_io(prog(t, s.t_zg, 0.6)))) // 2 * 2
        st["tela"] = nome
        return st

    def rolar_de(s, nome, t):
        """Rolagem da tela 'nome' no instante t (pra tela que está saindo no cross-fade)."""
        return s.estado(t)["rolar"]

    @staticmethod
    def _geo(st):
        larg = st["larg"]; borda = max(8, int(larg * 0.026)); tw = larg - 2 * borda; e = tw / mm.TELA_W
        h = int(tw * mm.TELA_H / mm.TELA_W) + 2 * borda
        return larg, borda, e, h, st["cx"], st["topo"] + h / 2

    def ancora(s, st, px, py):
        larg, borda, e, h, cx, cy = s._geo(st)
        return (cx - larg / 2 + borda + px * e, cy - h / 2 + borda + (py - st["rolar"]) * e)

    _cache = {}
    def _cel(s, tela, rolar, larg):
        k = (tela, int(rolar), int(larg))
        if k not in s._cache:
            if len(s._cache) > 6: s._cache.clear()
            s._cache[k] = mm.celular(mm.tela(tela, max(1, int(rolar))), largura=int(larg))
        return s._cache[k]

    def _poe(s, img, lay, st, alpha, dy_extra, te):
        larg, borda, e, h, cx, cy = s._geo(st); cy += dy_extra
        if te < 0.6:                                                     # entrada: gira e assenta no lugar (sem subir de baixo)
            p = ease(te / 0.6); k = 0.88 + 0.12 * mm.mola(clamp(te / 0.75))
            mm.poe_celular(img, lay, cx, cy + 30 * (1 - p), alpha * clamp(te / 0.2), min(k, 1.0), 24 * (1 - p))
        elif larg <= 600:
            mm.poe_celular(img, lay, cx, cy, alpha, 1.0, st["ang"])
        else:                                                            # zoom: só o trecho visível
            x0 = int(round(cx - larg / 2)); y0 = int(round(cy - h / 2))
            ax0, ay0 = max(0, -x0 - 150), 0; ax1, ay1 = min(lay.width, W - x0 + 150), min(lay.height, H - y0 + 150)
            rec = lay.crop((ax0, ay0, ax1, ay1)); sh, pad, dy = mm.sombra_de(rec, 30, 0.55, 22)
            mm.cola(img, sh, x0 + ax0 - pad, y0 + ay0 - pad + dy, alpha); mm.cola(img, rec, x0 + ax0, y0 + ay0, alpha)

    def poe_fone(s, img, t, alpha=1.0, dy_extra=0.0):
        te = t - s.t_cel
        if te < 0: return
        st = s.estado(t); nome, ant, t_sw = s.tela_em(t)
        f = prog(t, t_sw, 0.28) if ant else 1.0
        if f < 1:                                                        # troca de tela dentro do mesmo aparelho (cross-fade)
            st_a = dict(st); st_a["rolar"] = s.estado(t_sw - 0.01)["rolar"]
            s._poe(img, s._cel(ant, st_a["rolar"], st["larg"]), st, alpha, dy_extra, te)
            lay_n = s._cel(nome, st["rolar"], st["larg"])
            larg, borda, e, h, cx, cy = s._geo(st)
            if st["larg"] > 600 or abs(st["ang"]) < 0.3:
                tmp = mm.novo(); s._poe(tmp, lay_n, st, 1.0, dy_extra, te); mm.cola(img, tmp, 0, 0, alpha * ease_io(f))
            else:
                s._poe(img, lay_n, st, alpha * ease_io(f), dy_extra, te)
        else:
            s._poe(img, s._cel(nome, st["rolar"], st["larg"]), st, alpha, dy_extra, te)
        for tela, kind, box, t0, t1 in s.dest:                           # destaques
            if tela != nome or not (t0 <= t < t1 + 0.2): continue
            a = clamp((t - t0) / 0.14) * (1 - clamp((t - t1) / 0.2)) * alpha
            if a <= 0: continue
            x0, y0 = s.ancora(st, box[0], box[1]); x1, y1 = s.ancora(st, box[2], box[3])
            if kind == "anel": anel(img, x0, y0 + dy_extra, x1, y1 + dy_extra, a)
            else:
                p = ease(prog(t, t0, 0.25)); mm.ret(img, x0, y0 + dy_extra, x0 + max(10, (x1 - x0) * p), y0 + 7 + dy_extra, 4, mm.LIMAO, a)

    # ---------- quadro ----------
    def desenha(s, t):
        img = bancada().copy()
        c = s.cup
        if t < s.t_sai_gancho + 0.4: s.gancho(img, t)                  # atrás do papel que desce
        # ================= impressora 1: cupom em branco (gancho) e depois o cupom cheio =================
        if t < s.t_rasga + 1.0:
            L = s.Lc(t)
            imprimindo = any(a <= t <= a + 0.26 for a in [s.t_oleo_p, s.t_tot, s.t_fluido] + s.t_x) or (s.t_cab <= t <= s.t_cab + 0.45)
            gimp = t < 1.15
            tremor = 3.2 if gimp else (1.4 if imprimindo else 0.0)
            if s.t_fase <= t < s.t_fase + 0.3: tremor = max(tremor, 4.0 * (1 - (t - s.t_fase) / 0.3))
            sway = 3.0 * math.sin(t * 1.7) * clamp(L / 500)
            x0 = W / 2 - c.larg / 2 + sway
            if t < s.t_gtear + 1.2: s.cupom_gancho_quadro(img, t)
            if t < s.t_rasga:
                c.desenha(img, x0, SLOT_Y, L, furado=t >= s.t_corta + 0.25)
                if t >= s.t_cai + 0.15: s.furo_vazio(img, t, x0, L)
                s.overlays_cheio(img, t, x0, L)
            else:
                q = t - s.t_rasga; dy = 2600 * q * q + 60 * q; gr = -7 * ease(q / 0.6)
                y0f, hf = c.pos["fluido"]
                c.desenha(img, x0 + 40 * q, SLOT_Y + 8, L, furado=True, dy=dy, graus=gr, rasgado=True,
                          extra=[(_furo(c.peca.width, c.peca.height), c.peca_x, y0f + 3), (_total_cheio("verm"), 0, c.pos["total"][0])])
            yimp = SLOT_Y - 700 * ease_io(prog(t, s.t_rasga + 0.08, 0.5))
            luz = 1.8 * (1 - 0.35 * prog(t, 0.9, 0.4)) if t < s.t_gtear else (1.0 if imprimindo else 0.0)
            poe_impressora(img, W / 2, yimp, t, led=1.0 if (imprimindo or t < s.t_gtear) else (0.35 if t < s.t_rasga else 0.0), tremor=tremor,
                           luz=luz)
            s.peca_cai(img, t, x0, L)
        # ================= app =================
        if s.t_marca <= t < s.t_sai_marca + 0.4: s.marca(img, t)
        if s.t_cel <= t < min(s.t_cta + 0.2, s.t_gasta + 0.3):
            sai = prog(t, s.t_sai5, 0.36); s.poe_fone(img, t, 1 - ease(sai), 260 * ease_io(sai))
        if s.t_imp2 <= t < s.t_cta + 0.2: s.cena_limpa(img, t)
        if s.t_gasta <= t < s.t_cta + 0.2: s.fecho(img, t)
        s.legenda(img, t)
        if t >= s.t_cta - 0.12: s.cta(img, t)
        if t < s.t_sai_gancho + 0.5:                                     # câmera: push-in leve + tranco nos impactos
            z = 1 + 0.055 * ease_io(prog(t, 0, 3.9)) * (1 - ease_io(prog(t, s.t_sai_gancho - 0.15, 0.5)))
            amp = 0.0
            for ti, f in ((0.0, 9.0), (s.t_fase, 11.0)):
                if t >= ti: amp += f * math.exp(-(t - ti) * 9)
            img = mm.camera(img, z, W / 2, 860, (amp * math.sin(t * 73), amp * math.cos(t * 59)))
        return img

    def cupom_gancho_quadro(s, img, t):
        """Cupom em branco saindo rápido no 1º quadro; carimbo "?" grande em "sem saber"; arrancado antes do "Você vai"."""
        cg = s.cg; Lg = float(np.interp(t, s.Lgx, s.Lgy)); x0 = W / 2 - cg.larg / 2 + 2.5 * math.sin(t * 2.1)
        y_i0, _ = cg.pos["g1"]; y_i1 = sum(cg.pos["g3"]); yc_img = (y_i0 + y_i1) / 2
        if t < s.t_gtear:
            cg.desenha(img, x0, SLOT_Y, Lg)
            if t >= s.t_fase:
                p = prog(t, s.t_fase, 0.32); k = 1.7 - 0.7 * ease(p)
                te = t - s.t_exato
                if 0 <= te < 0.4: k *= 1 + 0.16 * math.sin(te / 0.4 * math.pi)
                k *= 1 + 0.03 * math.sin(t * 6)
                mm.brilho(img, W / 2, SLOT_Y + yc_img, 190, mm.AZUL, 0.35 * ease(p))
                mm.cola_centro(img, _duvida(150), W / 2, SLOT_Y + yc_img, clamp(p / 0.12), k, -8, sombra=(16, 0.5, 10))
        else:
            q = t - s.t_gtear; dy = 2600 * q * q + 50 * q; gr = 8 * ease(q / 0.6)
            cg.desenha(img, x0 - 50 * q, SLOT_Y + 8, cg.Ltot, dy=dy, graus=gr, rasgado=True,
                       extra=[(_duvida_rot(150), cg.larg / 2 - _duvida_rot(150).width / 2, yc_img - _duvida_rot(150).height / 2)])

    def fecho(s, img, t):
        """'não gasta à toa': o orçamento antigo (R$ 400) entra riscado à esquerda; 400 → 130; selo 'Na hora certa'."""
        sai = prog(t, s.t_sai5, 0.36); a_sai = 1 - ease(sai); ds = 260 * ease_io(sai)
        p = ease(prog(t, s.t_gasta, 0.45)); pk = round(clamp((t - s.t_risca2) / 0.3) * 10) / 10
        mini = _mini_cheio(pk)
        mm.cola_centro(img, mini, 300 - 440 * (1 - p), 590 + mini.height / 2 + ds, a_sai * clamp((t - s.t_gasta) / 0.12), 1.0,
                       4 * (1 - p) + 3, sombra=(18, 0.55, 14))
        if t >= s.t_chip:
            pc = prog(t, s.t_chip, 0.4); k = 0.85 + 0.15 * mm.mola(pc)
            mm.cola_centro(img, _chip_400_130(), W / 2, 1196 + ds, a_sai * clamp(pc / 0.15), k, sombra=(16, 0.5, 8))
        if t >= s.t_selo:
            ps = prog(t, s.t_selo, 0.3); k = 1.5 - 0.5 * ease(ps)
            mm.cola_centro(img, _selo_hora(), W / 2, 1298 + ds, a_sai * clamp(ps / 0.1), k * (1 + 0.02 * math.sin(t * 5)), -3,
                           sombra=(18, 0.55, 10))

    def furo_vazio(s, img, t, x0, L):
        c = s.cup; y = c.y_tela("fluido", SLOT_Y, L) + 3; xa = x0 + c.peca_x
        mm.cola(img, _furo(c.peca.width, c.peca.height), xa, y, clamp((t - s.t_cai - 0.15) / 0.25))

    def overlays_cheio(s, img, t, x0, L):
        c = s.cup
        if t >= s.t_tot + 0.08:                                          # total: neutro; vermelho piscando quando o fluido fica pra trás
            y = c.y_tela("total", SLOT_Y, L)
            hv = int(min(112, SLOT_Y + L - 10 - y))
            if hv > 0:
                modo = "neutro" if t < s.t_verm else ("verm" if int((t - s.t_verm) * 7) % 2 == 0 or t < s.t_verm + 0.15 else "apag")
                mm.cola(img, _total_cheio(modo).crop((0, 0, 620, hv)), x0, y)
        for i, (rid, t0) in enumerate(zip(("x1", "x2", "x3"), s.t_x)):      # "?" de dúvida nos itens a mais
            if t < t0 + 0.26: continue
            y = c.y_tela(rid, SLOT_Y, L) + 46
            if y < SLOT_Y + 20: continue
            k = 0.5 + 0.5 * mm.mola(prog(t, t0 + 0.26, 0.4))
            td = t - s.t_duvida[i]
            if 0 <= td < 0.45: k *= 1 + 0.22 * math.sin(td / 0.45 * math.pi)
            mm.cola_centro(img, _duvida(46), x0 + c.larg + 34, y, clamp((t - t0 - 0.26) / 0.1), k, sombra=(8, 0.5, 4))

    def peca_cai(s, img, t, x0, L):
        c = s.cup
        if t < s.t_corta: return
        Lp = min(L, s.Lc(s.t_cai)) if t >= s.t_cai else L
        y = c.y_tela("fluido", SLOT_Y, Lp) + 3
        px = x0 + c.peca_x; peca = c.peca
        if t < s.t_levanta + 0.3:
            recorte(img, px - 7, y - 7, px + peca.width + 7, y + peca.height + 7, prog(t, s.t_corta, 0.3), 1 - prog(t, s.t_levanta + 0.1, 0.2))
        lv = ease(prog(t, s.t_levanta, 0.28)); k = 1 + 0.07 * lv
        if t < s.t_cai:
            mm.cola_centro(img, peca, px + peca.width / 2, y + peca.height / 2 - 10 * lv, 1.0, k, 0.0,
                           sombra=(int(10 + 10 * lv), 0.35 + 0.25 * lv, int(6 + 14 * lv)))
        else:
            q = t - s.t_cai
            if q > 1.6: return
            dx = -620 * ease_io(min(1, q / 0.55)) - 120 * q; dy = 1500 * max(0, q - 0.25) ** 2; gr = 32 * ease(q / 1.0)
            mm.cola_centro(img, peca, px + peca.width / 2 + dx, y + peca.height / 2 - 10 + dy, 1.0, k, gr, sombra=(20, 0.55, 22))

    def gancho(s, img, t):
        """Frase grande em duas batidas: 'Nunca mais / chegue na oficina' -> 'sem saber / exatamente / o que precisa fazer.'"""
        sai = ease_io(prog(t, s.t_sai_gancho, 0.35)); a = 1 - sai; dy = 120 * sai - 24 * ease_io(prog(t, 0, 4.0))
        if a <= 0: return
        fA = ease_io(prog(t, s.t_fase - 0.06, 0.24))
        if fA < 1:
            tm1 = mm.cabe(s.kA1[0], 800, 134, 740, 1)[0]; tm2 = mm.cabe(s.kA2[0], 700, 84, 740, 1)[0]
            kin(img, s.kA1[0], W / 2, 1000 + dy - 90 * fA, 800, tm1, s.kA1[1], t, alpha=a * (1 - fA))
            kin(img, s.kA2[0], W / 2, 1170 + dy - 90 * fA, 700, tm2, s.kA2[1], t, cor=(206, 218, 238), dest=s.v["gancho_dest"], alpha=a * (1 - fA))
        if t >= s.t_fase - 0.1:
            tb1 = mm.cabe(s.kB1[0], 800, 140, 740, 1)[0]; tb2 = mm.cabe(s.kB2[0], 800, 126, 740, 1)[0]
            yb = (990, 1146, 1318) if s.kB3[0] else (1040, 1210, 0)       # sem 3ª linha: as duas descem pro centro
            mm.brilho(img, W / 2, 1130 + dy, 420, mm.LIMAO, 0.10 * a * ease(prog(t, s.t_fase, 0.4)))
            kin(img, s.kB1[0], W / 2, yb[0] + dy, 800, tb1, s.kB1[1], t, cor=mm.LIMAO, alpha=a)
            kin(img, s.kB2[0], W / 2, yb[1] + dy, 800, tb2, s.kB2[1], t, cor=mm.LIMAO, alpha=a)
            if s.kB3[0]:
                tb3 = mm.cabe(s.kB3[0], 700, 72, 740, 1)[0]; kin(img, s.kB3[0], W / 2, yb[2] + dy, 700, tb3, s.kB3[1], t, alpha=a)

    def marca(s, img, t):
        """'No app MinhaMoto': ícone + nome no alto, ENTRANDO JUNTO com o celular (sem tela vazia depois do rasgo)."""
        sai = ease_io(prog(t, s.t_sai_marca, 0.28)); a = 1 - sai; dy = -60 * sai
        if a <= 0: return
        p = prog(t, s.t_marca, 0.5); k = (0.6 + 0.4 * mm.mola(p))
        mm.cola_centro(img, _icone(150), 232, 420 + dy, a * clamp(p / 0.2), k, sombra=(22, 0.6, 14))
        kin(img, s.k_no[0], 610, 330 + dy, 600, 48, s.k_no[1], t, cor=(196, 210, 234), alpha=a)
        kin(img, s.k_mm[0], 610, 392 + dy, 800, 96, s.k_mm[1], t, cor=mm.AZUL_CLARO, alpha=a)

    def cena_limpa(s, img, t):
        """Impressora 2 desce à direita e imprime o cupom curto: só o que precisa; total azul e check limão."""
        cl = s.cl; sai = prog(t, s.t_sai5, 0.36); a_sai = 1 - ease(sai); dsai = 260 * ease_io(sai)
        cx = 778; slot = 506 - 760 * (1 - ease(prog(t, s.t_imp2, 0.45)))
        L = float(np.interp(t, s.L2x, s.L2y))
        x0 = cx - cl.larg / 2 + 2.0 * math.sin(t * 1.9) * clamp(L / 400)
        imp = s.t_print2 <= t <= s.L2[-1][0]
        if L > 0:
            tmp = mm.novo(); cl.desenha(tmp, x0, slot, L)
            if t >= s.t_total2:
                y = cl.y_tela("total", slot, L)
                hv = int(min(84, slot + L - 10 - y))
                if hv > 0: mm.cola(tmp, _total_limpo().crop((0, 0, 370, hv)), x0, y)
            if t >= s.t_check:
                y = cl.y_tela("check", slot, L) + 52; pk = mm.mola(prog(t, s.t_check, 0.45))
                if y > slot + 30: mm.cola_centro(tmp, _check(66), x0 + cl.larg / 2, y, clamp((t - s.t_check) / 0.1), 0.5 + 0.5 * pk)
            mm.cola(img, tmp, 0, dsai, a_sai)
        poe_impressora(img, cx, slot + dsai, t, 420, 620, led=(1.0 if imp else 0.3) * a_sai, tremor=1.2 if imp else 0.0, luz=a_sai if imp else 0.0)

    def cta(s, img, t):
        tc = t - s.t_cta
        ov = mm.novo((3, 8, 18, int(255 * 0.82 * ease(prog(t, s.t_cta - 0.12, 0.4))))); img.alpha_composite(ov)
        if tc < 0: return
        pul = 0.5 + 0.5 * math.sin(tc * 5.0); kb = prog(tc, 2.3, 0.5)
        if kb > 0: mm.brilho(img, W / 2, 1140, 440 + 70 * pul, mm.AZUL_CLARO, (0.16 + 0.42 * pul) * kb)
        rng = np.random.default_rng(5)
        for i in range(34):
            x0, y0, v, f = rng.uniform(100, 980), rng.uniform(0, 1), rng.uniform(60, 120), rng.uniform(0, 6.28)
            y = 1620 - ((y0 * 620 + tc * v) % 620); a = 0.75 * math.sin(math.pi * ((1620 - y) / 620)) * prog(tc, 0.4, 0.6)
            if (1040 < y < 1370 and 150 < x0 < 930) or (1350 < y < 1460 and 280 < x0 < 800): continue
            mm.disco(img, x0 + 14 * math.sin(tc * 1.3 + f), y, 3 + (i % 4), mm.AZUL_CLARO if i % 4 else mm.LIMAO, a)
        ag = prog(tc, 1.0, 0.5)
        for i, (dx, dy) in enumerate(((-300, 380), (300, 400), (-370, 580), (370, 580), (-210, 300), (225, 310), (-440, 930), (440, 930))):
            f = (tc * 0.8 + i * 0.29) % 1.0; kk = math.sin(math.pi * f) * ag
            if kk > 0.03:
                mm.brilho(img, W / 2 + dx, dy - 34 * f, 50 * kk + 8, mm.AZUL_CLARO, 0.85 * kk); mm.disco(img, W / 2 + dx, dy - 34 * f, 3 + 5 * kk, mm.BRANCO, kk)
        mm._cartao_oferta(); limao = mm.LIMAO
        try:
            mm.LIMAO = mm.AZUL_CLARO; mm.cta(img, tc, fundo=False)
        finally:
            mm.LIMAO = limao
        pn = prog(tc, s.t_nota, 0.5)
        if pn > 0:
            mm.texto(img, s.v["cta_nota"], W / 2, 1236 + 14 * (1 - ease(pn)), 600, 40, (214, 226, 246), ease(pn), s.v["cta_nota_dest"], mm.LIMAO)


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
def _total_cheio(modo="neutro"):
    w, h = 620, 112; S = 2
    m = Image.new("L", (w * S, h * S), 0); tinta(m, 40 * S, 30 * S, "Total", 700, 44 * S, 1.2 * S)
    mv = Image.new("L", (w * S, h * S), 0); tinta(mv, w * S - 40 * S, 22 * S, TOTAL_CHEIO, 800, 54 * S, 1.2 * S, "r")
    m = m.resize((w, h), Image.LANCZOS); mv = mv.resize((w, h), Image.LANCZOS)
    lay = Image.new("RGBA", (w, h), TINTA + (0,)); lay.putalpha(m)
    cor = TINTA if modo == "neutro" else VERMELHO
    v = Image.new("RGBA", (w, h), cor + (0,)); v.putalpha(mv if modo != "apag" else Image.eval(mv, lambda x: int(x * 0.25)))
    lay.alpha_composite(v); return lay

@functools.lru_cache(maxsize=None)
def _duvida(d):
    """Selinho de dúvida '?' ao lado dos itens que entraram 'de brinde'."""
    S = 4; lay = Image.new("RGBA", (d * S, d * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    dr.ellipse((0, 0, d * S - 1, d * S - 1), fill=mm.AZUL + (255,))
    f = mm.fonte(800, int(d * 0.62 * S)); tw = dr.textlength("?", font=f)
    dr.text(((d * S - tw) / 2, d * S * 0.12), "?", font=f, fill=(255, 255, 255, 255))
    return lay.resize((d, d), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _duvida_rot(d):
    return _duvida(d).rotate(-8, resample=Image.BICUBIC, expand=True)

@functools.lru_cache(maxsize=None)
def _mini_cheio(pk):
    """Orçamento antigo (R$ 400) em miniatura, com o total sendo riscado (pk 0..1)."""
    c = cupom_cheio(); im = c.furo.copy()
    im.alpha_composite(_total_cheio("verm"), (0, c.pos["total"][0]))
    im.alpha_composite(_furo(c.peca.width, c.peca.height), (c.peca_x, c.pos["fluido"][0] + 3))
    if pk > 0:
        d = ImageDraw.Draw(im); y = c.pos["total"][0] + 62
        d.rounded_rectangle((300, y - 7, 300 + (c.larg - 330) * pk, y + 7), 7, fill=mm.AZUL + (255,))
    im = Image.alpha_composite(Image.new("RGBA", im.size, (0, 0, 0, 0)), im)
    return im.resize((int(im.width * 0.6), int(im.height * 0.6)), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _chip_400_130():
    tam = 44; a, b = "R$ 400", "R$ 130"; wa, wb = mm.larg(a, 800, tam), mm.larg(b, 800, tam); seta = 70
    w = int(wa + wb + seta + 90); h = 84; lay = mm.novo(tam=(w, h)); mm.ret(lay, 0, 0, w, h, 42, (10, 22, 46), 1.0, borda=(80, 110, 160), esp=2)
    x = 36; mm.texto(lay, a, x + wa / 2, h / 2 - tam * 0.8, 800, tam, mm.ALERTA, 0.85, "", mm.LIMAO, "m", False)
    mm.ret(lay, x - 4, h / 2 - 3, x + wa + 4, h / 2 + 4, 3, mm.BRANCO, 0.9)
    x += wa + 14; d = ImageDraw.Draw(lay); y = h / 2
    d.line((x, y, x + seta - 28, y), fill=mm.BRANCO + (255,), width=5)
    d.polygon([(x + seta - 30, y - 12), (x + seta - 12, y), (x + seta - 30, y + 12)], fill=mm.BRANCO + (255,))
    x += seta; mm.texto(lay, b, x + wb / 2, h / 2 - tam * 0.8, 800, tam, mm.LIMAO, 1.0, "", mm.LIMAO, "m", False)
    return lay

@functools.lru_cache(maxsize=None)
def _selo_hora():
    """Selo limão 'Na hora certa' com relógio."""
    tam = 46; txt = "Na hora certa"; tw = mm.larg(txt, 800, tam); w, h = int(tw + 150), 92; S = 2
    lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 46 * S, fill=mm.LIMAO + (255,))
    cx, cy, r = 56 * S, h * S / 2, 24 * S
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=mm.NAVY + (255,), width=5 * S)
    d.line((cx, cy, cx, cy - 14 * S), fill=mm.NAVY + (255,), width=5 * S); d.line((cx, cy, cx + 11 * S, cy + 5 * S), fill=mm.NAVY + (255,), width=5 * S)
    d.text((96 * S, h * S / 2 - tam * S * 0.68), txt, font=mm.fonte(800, tam * S), fill=mm.NAVY + (255,))
    return lay.resize((w, h), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def _total_limpo():
    w, h = 370, 84; S = 2; m = Image.new("L", (w * S, h * S), 0)
    tinta(m, 26 * S, 24 * S, "Total", 700, 32 * S, 1.2 * S)
    mv = Image.new("L", (w * S, h * S), 0); tinta(mv, w * S - 26 * S, 18 * S, TOTAL_LIMPO, 800, 40 * S, 1.2 * S, "r")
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
    base = os.path.join(voz.PECAS, f"{g} - {VARS[g]['nome']}") if g in VARS else os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    return base + ".mp4", base + " - folha.jpg", base + " - recortes.jpg"

def tempos_chave(pc):
    P = pc.P
    return dict(primeiro=0.0, nunca=0.6, sem_saber=pc.t_fase + 0.35, exatamente=pc.t_exato + 0.35, gancho_fim=pc.t_gfim + 0.2,
                rasgo_g=pc.t_gtear + 0.15, oleo_cupom=pc.t_oleo_p + 0.5,
                tres_itens=pc.t_tot + 0.5, duvida=pc.t_duvida[2] + 0.2, esquecido=pc.t_cai + 0.35, total=pc.t_verm + 0.2,
                rasgo=pc.t_rasga + 0.18, marca=P("MinhaMoto", 3) + 0.3, garagem=pc.t_cel + 0.9, modelo=P("modelo,", 3) + 0.3,
                ano=P("ano.", 3) + 0.35, saude=P("saúde", 4) + 0.4, km=P("quilometragem", 4) + 0.5, manut=pc.t_man + 0.6,
                troca=P("troca,", 4) + 0.3, revisao=P("revisão,", 4) + 0.3,
                quando=P("fazer", 4) + 0.4, lista=P("da", 5) + 0.4, oleo=P("óleo,", 5) + 0.3, vela=P("vela,", 5) + 0.3,
                fluido=P("fluido.", 5) + 0.3, historico=pc.t_h1 + 1.0, mostra=pc.t_mostra + 0.9, limpo=pc.t_check + 0.2,
                gasta=pc.t_risca2 + 0.4, chip=pc.t_chip + 0.5, selo=pc.t_selo + 0.6,
                baixe=pc.t_baixe + 0.05, cta=pc.t_cta + 3.0, fim=pc.dur - 0.05)

def audio(pc):
    os.makedirs(TMP, exist_ok=True); wav = os.path.join(TMP, f"audio_{pc.g}.wav")
    tr = som.trilha(pc.dur, estilo="k6", calmo=[(pc.t_rasga + 0.3, pc.t_cel + 1.2)],
                    impactos=[0.0, pc.t_fase, pc.t_rasga, pc.t_cta], subidas=[(pc.t_cta - 1.0, pc.t_cta)], seed=7)
    som.mixar(wav, pc.dur, voz=pc.tp.get("audio"), trilha_=tr, sfx=[(max(0.0, t), n, db) for t, n, db in pc.sfx if t < pc.dur - 0.05])
    return wav

def confere(pc):
    """Travas de formato: texto em x 140–940 / y 300–1500; cupons, celular e destaques dentro da área."""
    for b in pc.blocos:
        cy = LEG_ALTO if b["alto"] else LEG_CY; w = mm.larg(b["txt"], 800, pc.leg_tam)
        assert not mm.fora_da_area((W / 2 - w / 2, cy - 48, W / 2 + w / 2, cy + 48), True), b
    assert 610 - mm.larg("MinhaMoto", 800, 96) / 2 >= 232 + 80 and 610 + mm.larg("MinhaMoto", 800, 96) / 2 <= mm.TX1   # marca ao lado do ícone
    for k, p, m in ((pc.kA1, 800, 134), (pc.kA2, 700, 84), (pc.kB1, 800, 140), (pc.kB2, 800, 126), (pc.kB3, 700, 72)):
        if not k[0]: continue
        assert mm.larg(k[0], p, mm.cabe(k[0], p, m, 740, 1)[0]) <= 740, k
    assert W / 2 - 310 + 40 >= mm.TX0 and W / 2 + 310 - 40 <= mm.TX1
    assert W / 2 + 310 + 34 + 23 <= mm.TX1                                   # selinho "?"
    assert 778 - 185 + 26 >= mm.TX0 and 778 + 185 - 26 <= mm.TX1 and 778 + 210 <= mm.SEG[2]
    assert SLOT_Y + cupom_cheio().Ltot < LEG_CY - 48                          # o cupom cheio nunca encosta na legenda
    for z in (pc.ZI, pc.Z3):
        larg, borda, e, h, cx, cy = pc._geo(dict(z)); assert not mm.fora_da_area((cx - larg / 2, cy - h / 2, cx + larg / 2, cy + h / 2)), z
        assert cy - h / 2 > LEG_ALTO + 48 or z is pc.Z3
    for tela, kind, box, t0, t1 in pc.dest:                                   # destaque visível, dentro da área, fora do cabeçalho fixo
        st = pc.estado(t0 + 0.05); assert st["tela"] == tela, (tela, st["tela"], t0)
        x0, y0 = pc.ancora(st, box[0], box[1]); x1, y1 = pc.ancora(st, box[2], box[3])
        topo_lista = pc.ancora(st, 0, st["rolar"] + mm.CAB_H)[1]
        assert not mm.fora_da_area((x0 - 8, y0 - 8, x1 + 8, y1 + 8)) and y0 > topo_lista, (tela, box, (x0, y0, x1, y1), topo_lista)
    for a, b, c in ITENS_CHEIO + [("Fluido de freio", "R$ 40,00", "")]:
        assert _larg_tr(a, 500, 38, 1.4) + _larg_tr(b, 600, 38, 1.4) + 30 <= 620 - 80, a
    for a, b in ITENS_LIMPO: assert _larg_tr(a, 500, 24, 1.4) + _larg_tr(b, 600, 24, 1.4) + 30 <= 370 - 52, a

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
    mm.folha_recortes([pc.desenha(ch[k]) for k in ("primeiro", "sem_saber", "tres_itens", "modelo", "saude", "troca", "oleo", "chip", "selo", "cta")],
                      rec_jpg, rotulos=["1º quadro", "gancho: sem saber", "+3 itens na nota", "a moto dele: modelo", "saúde 89%", "manutenção",
                                        "peças certas", "400 → 130", "na hora certa", "CTA"])
    print(mp4); print(folha_jpg); print(rec_jpg)

# F4-1 (aprovado em 14/12): o texto do gancho, da legenda e do CTA que o motor usava fixo.
VAR_F41 = dict(nome=NOME, gancho=["Nunca mais", "chegue na oficina", "sem saber", "exatamente", "o que precisa fazer."], gancho_dest="oficina",
               cta_ancora="leve", cta_nota="Leve a lista na próxima revisão", cta_nota_dest="lista", cortes=None, dest=None)
from variacoes_f4 import VARIACOES as VARS      # F4-2, F4-3...

if __name__ == "__main__":
    main()
