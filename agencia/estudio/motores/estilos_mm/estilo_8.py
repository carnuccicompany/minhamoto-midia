#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 8 "Carteirinha": produto premium em estúdio, SEM VOZ (texto + trilha original + efeitos).

    python estilo_8.py G1            -> MP4 + folha + recortes em agencia/estudio/pecas/ESTILOS-MM-Leo/
    python estilo_8.py G2
    python estilo_8.py G1 --quadros  -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/p8/quadros_G1/)

O tempo vem do COMPASSO da trilha "premium" (84 BPM): cada corte, troca de tela e entrada de texto cai numa batida.
Tudo é desenhado por desenha(t). O celular é o mockup único do mm.py (mm.celular com a tela real inteira), projetado em 3D
por uma homografia (mesma convenção do mm.perspectiva) direto no quadro, pra servir tanto ao aparelho inteiro quanto ao macro.
"""
import sys, os, math, functools, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import mm, som, voz

W, H = mm.W, mm.H
N = 8
ROT = voz.ROTEIROS[N]
EST = "premium"
BEAT = 60 / som.bpm(EST)
def B(n): return som.tempo_forte(EST, n * BEAT)          # tempo da batida n

# ---------- roteiro no compasso (batidas) ----------
T4, T6, T8, T10 = B(4), B(6), B(8), B(10)                 # Apelido. Placa. Km. Situação.
T12, T18, T20 = B(12), B(18), B(20)                       # já fez (histórico) · vai precisar (revisão da vez) · a lista do plano
T22, T24, T26, T28 = B(22), B(24), B(26), B(28)           # Moto bem cuidada · vale mais. · luz · luz
T_CTA = B(30)
DUR = B(36)                                               # 25,7 s; CTA = 6 batidas (4,29 s)
assert DUR - T_CTA >= mm.CTA_DUR

# ---------- celular: fontes em vários tamanhos (o mesmo mockup do mm.py) ----------
PAD = 6
MIPS = (450, 660, 960, 1300)

def _geo(L):
    borda = max(8, int(L * 0.026)); tw = L - 2 * borda; th = int(tw * mm.TELA_H / mm.TELA_W)
    return borda, tw, th, th + 2 * borda

@functools.lru_cache(maxsize=20)
def fonte_cel(nome, L):
    lay = mm.celular(mm.tela(nome, 1), L)                 # rolagem/ com topo fixo: sem a ilha de abas por cima (ERROS 16)
    out = Image.new("RGBA", (lay.width + 2 * PAD, lay.height + 2 * PAD), (0, 0, 0, 0)); out.paste(lay, (PAD, PAD)); return out

@functools.lru_cache(maxsize=3)
def cel_rolando(nome, rolar, L):
    """Mesmo celular, com a página rolada (troca só a tela dentro do mockup já montado)."""
    base = fonte_cel(nome, L).copy(); borda, tw, th, _ = _geo(L); r = int(L * 0.135) - borda
    t = mm.tela(nome, max(1, rolar)).resize((tw, th), Image.LANCZOS).convert("RGBA"); t.putalpha(mm._mascara_tela(tw, th, r))
    base.paste(t, (PAD + borda, PAD + borda), t); return base

_B, _TW, _TH, _HH = _geo(960)
def foco_tela(sx, sy):
    """Ponto da captura (px de 1179x2556) -> posição normalizada no aparelho."""
    return (_B + sx * _TW / mm.TELA_W) / 960, (_B + sy * _TH / mm.TELA_H) / _HH
def larg_para(s): return s * mm.TELA_W * 960 / _TW        # largura do aparelho pra tela na escala s
RAZ = _HH / 960                                          # altura/largura do aparelho

def _homografia(dst, src):
    A, Bv = [], []
    for (xd, yd), (xs, ys) in zip(dst, src):
        A.append([xd, yd, 1, 0, 0, 0, -xs * xd, -xs * yd]); Bv.append(xs)
        A.append([0, 0, 0, xd, yd, 1, -ys * xd, -ys * yd]); Bv.append(ys)
    return tuple(np.linalg.solve(np.array(A, float), np.array(Bv, float)))

def projeta(e):
    """Aparelho em 3D. e = estado (Wd, fx, fy, cx, cy, ang). Devolve (face RGBA recortada, (x, y), cantos, tira lateral)."""
    Wd, a = e["Wd"], math.radians(e["ang"]); Hd = Wd * RAZ; ca, sa = math.cos(a), math.sin(a); f = 2.6 * Wd
    u0, u1, v0, v1 = -e["fx"] * Wd, (1 - e["fx"]) * Wd, -e["fy"] * Hd, (1 - e["fy"]) * Hd
    def P(u, v, z=0.0):
        x3 = u * ca - z * sa; z3 = u * sa + z * ca; k = f / (f + z3); return (e["cx"] + x3 * k, e["cy"] + v * k)
    pts = [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]
    # lateral do aparelho (ele tem espessura): aparece do lado que vem pra frente
    tira = None
    if abs(e["ang"]) > 1.0:
        un = u0 if e["ang"] > 0 else u1; T = 0.075 * Wd; ins = 0.05 * Wd
        tira = [P(un, v0 + ins), P(un, v1 - ins), P(un, v1 - ins, T), P(un, v0 + ins, T)]
    face = None; pos = (0, 0); corpo = []; leva = None
    if abs(ca) > 0.03:
        x0 = max(0, int(math.floor(min(p[0] for p in pts))) - 3); x1 = min(W, int(math.ceil(max(p[0] for p in pts))) + 3)
        y0 = max(0, int(math.floor(min(p[1] for p in pts))) - 3); y1 = min(H, int(math.ceil(max(p[1] for p in pts))) + 3)
        if x1 > x0 and y1 > y0:
            L = next((m for m in MIPS if m >= Wd * 0.96), MIPS[-1])
            src = cel_rolando(e["nome"], e["rolar"], L) if e["rolar"] > 1 else fonte_cel(e["nome"], L)
            w, h = src.width - 2 * PAD, src.height - 2 * PAD
            coef = _homografia([(p[0] - x0, p[1] - y0) for p in pts], [(PAD, PAD), (PAD + w, PAD), (PAD + w, PAD + h), (PAD, PAD + h)])
            face = src.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, coef, Image.BICUBIC); pos = (x0, y0)
            def leva(cam, _d=[(p[0] - x0, p[1] - y0) for p in pts], _t=(x1 - x0, y1 - y0)):
                wq, hq = cam.width - 2 * PAD, cam.height - 2 * PAD
                return cam.transform(_t, Image.PERSPECTIVE, _homografia(_d, [(PAD, PAD), (PAD + wq, PAD), (PAD + wq, PAD + hq), (PAD, PAD + hq)]), Image.BILINEAR)
            if tira and Wd < 1100:                         # espessura: a mesma silhueta, recuada em z, em metal escuro
                Lc = next((m for m in MIPS if m >= Wd * 0.96), MIPS[-1]); al = _silhueta(Lc); wc, hc = al.width - 2 * PAD, al.height - 2 * PAD
                for i, cor in ((3, (30, 34, 43)), (2, (44, 49, 61)), (1, (62, 69, 84))):
                    z = 0.075 * Wd * i / 3; pz = [P(u0, v0, z), P(u1, v0, z), P(u1, v1, z), P(u0, v1, z)]
                    a0 = max(0, int(min(q[0] for q in pz)) - 3); a1 = min(W, int(max(q[0] for q in pz)) + 4)
                    b0 = max(0, int(min(q[1] for q in pz)) - 3); b1 = min(H, int(max(q[1] for q in pz)) + 4)
                    if a1 <= a0 or b1 <= b0: continue
                    cf = _homografia([(q[0] - a0, q[1] - b0) for q in pz], [(PAD, PAD), (PAD + wc, PAD), (PAD + wc, PAD + hc), (PAD, PAD + hc)])
                    lay = Image.new("RGBA", (a1 - a0, b1 - b0), cor + (0,)); lay.putalpha(al.transform(lay.size, Image.PERSPECTIVE, cf, Image.BILINEAR))
                    corpo.append((lay, (a0, b0)))
    return face, pos, pts, tira, corpo, leva

@functools.lru_cache(maxsize=8)
def _silhueta(L): return fonte_cel("14-carteirinha", L).getchannel("A")

def desenha_tira(img, tira, alpha):
    xs = [p[0] for p in tira]; ys = [p[1] for p in tira]
    x0, y0 = int(min(xs)) - 2, int(min(ys)) - 2; w, h = int(max(xs)) - x0 + 3, int(max(ys)) - y0 + 3
    if w <= 0 or h <= 0 or x0 > W or y0 > H or x0 + w < 0: return
    S = 3; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    q = [((x - x0) * S, (y - y0) * S) for x, y in tira]
    d.polygon(q, fill=(30, 34, 44, 255))
    m = [((q[0][0] + q[3][0]) / 2, (q[0][1] + q[3][1]) / 2), ((q[1][0] + q[2][0]) / 2, (q[1][1] + q[2][1]) / 2)]
    larg_t = abs(q[3][0] - q[0][0])
    d.line(m, fill=(96, 108, 132, 255), width=max(S, int(larg_t * 0.22)))                # brilho no meio do metal
    d.line([q[0], q[1]], fill=(132, 146, 172, 255), width=max(S, int(larg_t * 0.07)))    # quina da frente
    mm.cola(img, lay.resize((w, h), Image.LANCZOS), x0, y0, alpha)

# ---------- fundo de estúdio (calculado em 1/4 e ampliado; ruído fino contra faixas no degradê) ----------
QW, QH = W // 4, H // 4
_yy, _xx = np.mgrid[0:QH, 0:QW].astype(np.float32) * 4 + 2
_g = (_yy / H)[:, :, None]
_BASE = np.array([1, 5, 13], np.float32) * (1 - _g) + np.array([3, 12, 30], np.float32) * _g
_VIG = (1 - 0.86 * np.clip(np.abs((_xx - W / 2) / (W * 0.62)) ** 2.2, 0, 1))[:, :, None]
_rng = np.random.default_rng(8)
_RUIDO = Image.fromarray((128 + _rng.normal(0, 1.6, (H, W, 3))).clip(120, 136).astype(np.uint8), "RGB")
C_HALO = np.array([13, 56, 150], np.float32); C_FEIXE = np.array([40, 96, 196], np.float32); C_PISO = np.array([12, 44, 116], np.float32)

def fundo(hx, hy, hr, hi, feixe_p, feixe_i, piso_y):
    d2 = ((_xx - hx) / hr) ** 2 + ((_yy - hy) / (hr * 1.3)) ** 2
    arr = _BASE + np.exp(-d2 * 2.1)[:, :, None] * C_HALO * hi
    u = (_xx * 0.94 + _yy * 0.34 - feixe_p) / 210.0                                  # luz de estúdio que varre (diagonal)
    arr = arr + (np.exp(-u * u) * (0.35 + 0.65 * np.exp(-((_yy - hy) / 900.0) ** 2)))[:, :, None] * C_FEIXE * feixe_i
    arr = arr * _VIG
    if piso_y < H + 200:                                                             # superfície: linha do horizonte + luz no piso
        fx = np.exp(-((_xx - hx) / 560.0) ** 2)
        abaixo = np.clip((_yy - piso_y) / 60.0, 0, 1)
        prof = np.clip((_yy - piso_y) / max(60.0, H - piso_y), 0, 1)
        arr = arr * (1 - 0.35 * abaixo[:, :, None]) + (abaixo * np.exp(-prof * 2.6) * fx)[:, :, None] * C_PISO * 0.9
        arr = arr + (np.exp(-((_yy - piso_y) / 9.0) ** 2) * fx)[:, :, None] * np.array([40, 92, 190], np.float32) * 0.55
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").resize((W, H), Image.BICUBIC)
    return ImageChops.add(im, _RUIDO, 1, -128).convert("RGBA")

@functools.lru_cache(maxsize=8)
def _grad_v(w, h):                                         # máscara do reflexo: forte perto do aparelho, some logo
    g = (np.linspace(1, 0, h) ** 1.8 * 255).astype(np.uint8)[:, None]; return Image.fromarray(np.repeat(g, w, 1), "L")

@functools.lru_cache(maxsize=2)
def _sombra_piso():
    lay = Image.new("L", (900, 160), 0); ImageDraw.Draw(lay).ellipse((130, 50, 770, 110), fill=255)
    lay = lay.filter(ImageFilter.GaussianBlur(26)); out = Image.new("RGBA", lay.size, (0, 0, 0, 0)); out.putalpha(lay); return out

def luz_no_aparelho(face, pos, e, t, macro):
    """Luz por cima do aparelho (só soma luz; não apaga nem escurece o print, fora o surgir da escuridão do 1º segundo)."""
    A = face.getchannel("A"); w, h = face.size
    # brilho especular: faixa diagonal suave que atravessa a tela
    ps = e["cx"] + (0.9 * e["Wd"] + 500) * math.sin(0.85 * t + e["fase"]) + e["ang"] * e["Wd"] * 0.02
    qx = (np.arange(0, w, 4, dtype=np.float32) + pos[0])[None, :]; qy = (np.arange(0, h, 4, dtype=np.float32) + pos[1])[:, None]
    larg_f = 90 + 0.22 * min(e["Wd"], 1100)
    faixa = np.exp(-(((qx + 0.36 * qy - ps - 0.36 * e["cy"]) / larg_f) ** 2)) * (0.10 if macro else 0.17) * e["esp"]
    fx = Image.fromarray((faixa * 255).clip(0, 255).astype(np.uint8), "L").resize((w, h), Image.BILINEAR)
    luz = Image.new("RGBA", (w, h), (225, 238, 255, 0)); luz.putalpha(ImageChops.multiply(fx, A)); face.alpha_composite(luz)
    if not macro:                                          # contraluz na borda (lado de onde vem a luz)
        dx = 3 if ps < e["cx"] else -3
        rim = ImageChops.subtract(A, ImageChops.offset(A, dx, 2)).filter(ImageFilter.GaussianBlur(0.8))
        rl = Image.new("RGBA", (w, h), (150, 196, 255, 0)); rl.putalpha(rim.point(lambda v: int(v * 0.85))); face.alpha_composite(rl)
    if e["lit"] < 0.995:
        esc = Image.new("RGBA", (w, h), (0, 2, 8, 0)); esc.putalpha(A.point(lambda v: int(v * (1 - e["lit"])))); face.alpha_composite(esc)
    return face

# ---------- câmera / estado do aparelho ----------
def _st(Wd, foco, cx, cy): return dict(Wd=float(Wd), fx=foco[0], fy=foco[1], cx=float(cx), cy=float(cy))
def _mist(a, b, k):
    return dict(Wd=a["Wd"] * (b["Wd"] / a["Wd"]) ** k, fx=mm.lerp(a["fx"], b["fx"], k), fy=mm.lerp(a["fy"], b["fy"], k),
                cx=mm.lerp(a["cx"], b["cx"], k), cy=mm.lerp(a["cy"], b["cy"], k))

HERO_W, HERO_PISO = 476, 1489                 # aparelho inteiro, em pé na superfície, dentro de y 300-1500
FECHO_W = 428                                 # no fecho o texto tem 2 linhas: o aparelho inteiro fica um pouco menor
MACRO_W, MACRO_TOPO = 900, 522                # macro do APARELHO: moldura inteira na largura, topo logo abaixo do texto
R_CART = 265                                  # carteirinha rolada: o cartão sobe pra baixo do cabeçalho do app e fica todo na área
GIROS = ((T12, 1), (T18, -1), (T22, 1))       # troca de tela com giro 3D, de quina exatamente na batida
# anel de destaque (desenhado por fora, em px da página da carteirinha): o trecho que cada palavra nomeia
ANEIS = ((T4, T6, "seta", (545, 804, 690)),            # "Minha Titan" (apelido): seta ao lado, longe de qualquer texto
         (T6, T8, "anel", (597, 961, 1079, 1179)),     # Placa BRA2E19 (o anel acompanha a borda do campo)
         (T8, T10, "anel", (98, 961, 584, 1179)),      # km atual 29.800 km
         (T10, T12, "seta", (406, 1527, 551)))         # só a linha "Situação geral" (nada no item vencido)

def _chaves(t, pontos, d=0.7):
    """Valor que muda em cada batida (transição suave de d segundos começando na batida)."""
    v = pontos[0][1]
    for tb, alvo in pontos[1:]:
        v = mm.lerp(v, alvo, mm.ease_io(mm.prog(t, tb, d)))
    return v

def estado(t, g):
    # --- gancho: o aparelho já vem em movimento e não para até o corte ---
    tau = t + 0.30
    if g == "G1":                                                     # surge da escuridão e segue girando devagar
        ang = -48 + 60 * mm.clamp(tau / 3.3) ** 0.85; lit = 0.42 + 0.58 * mm.ease(tau / 1.1)
    else:                                                             # gira na luz de um lado pro outro, sem frear
        ang = 40 * math.cos(2 * math.pi * tau / 3.3) * (1 - 0.3 * mm.prog(tau, 0, 3.2)); lit = 0.7 + 0.3 * mm.ease(tau / 0.7)
    sc = 0.80 + 0.20 * mm.ease(tau / 1.5) + 0.0
    wd = HERO_W * sc * (1 - 0.035 * abs(ang) / 14 * mm.prog(tau, 1.2, 0.6)); topo = HERO_PISO - wd * RAZ; fy = 1.0
    # --- macro do aparelho (b4 a b22): empurrão lento contínuo, recomeça em cada troca de tela ---
    seg = T4 if t < T12 else T12 if t < T18 else T18
    fim = T12 if t < T12 else T18 if t < T18 else T22
    km = mm.ease_io(mm.prog(t, T4 - 0.35, 0.62))
    if km > 0:
        wm = MACRO_W * (1 + 0.045 * mm.prog(t, seg, fim - seg))
        wd = wd * (wm / wd) ** km; topo = mm.lerp(topo, MACRO_TOPO, km); fy = 1 - km
    # giro lento contínuo no macro: vira pro lado do trecho nomeado em cada batida
    ang_m = _chaves(t, [(0, -7), (T4, -7), (T6, 8), (T8, -8), (T10, 3), (T12 + 0.45, 7), (T18 + 0.45, -7)]) \
        + (-12 * mm.prog(t, T12 + 0.45, T18 - T12 - 0.45) if T12 <= t < T18 else 0) + (12 * mm.prog(t, T18 + 0.45, T22 - T18 - 0.45) if t >= T18 else 0) \
        + 1.6 * math.sin(1.7 * t)
    ang = mm.lerp(ang, ang_m, mm.ease_io(mm.prog(t, T4 - 0.35, 0.7)))
    e = _st(wd, (0.5, fy), 540, topo + fy * wd * RAZ)      # pivô desce do topo pra base: em pé na superfície quando está inteiro
    for tb, s in GIROS:
        if tb - 0.30 <= t < tb: ang = ang * (1 - mm.prog(t, tb - 0.30, 0.3)) + s * 90 * mm.prog(t, tb - 0.30, 0.30) ** 2
        elif tb <= t < tb + 0.45:
            q = mm.ease(mm.prog(t, tb, 0.45)); ang = ang * q - s * 90 * (1 - q)
    # --- tela real e rolagem ---
    if t < T12: nome, rolar = "14-carteirinha", 1 + int(round((R_CART - 1) * km))
    elif t < T18:
        p = mm.prog(t, T12 + 0.30, T18 - T12 - 0.55); nome, rolar = "06-historico", 1 + int(round(2260 * (0.55 * mm.ease_io(p) + 0.45 * p)))
    elif t < T22: nome, rolar = "03-manutencao", 330 + int(round(790 * mm.ease_io(mm.prog(t, T20 - 0.05, 1.15))))
    else: nome, rolar = "03-manutencao", 1120
    alpha = 1.0 if t < T22 else 0.0                                   # no fecho o celular sai de quina (a cena é da moto, sem print)
    # brilho especular: uma varrida em cada compasso (mais forte nas batidas do fecho)
    esp = 1.0
    e.update(nome=nome, rolar=rolar, ang=ang, lit=lit if t < 2.5 else 1.0, alpha=alpha, fase=0.4 if g == "G1" else 2.2, esp=esp)
    return e

@functools.lru_cache(maxsize=8)
def _marca(tipo, geo):
    """Destaque fino em limão, no tamanho do aparelho (mip 960), desenhado em 2x, já no tamanho final. Fica por fora do print."""
    L = 960; borda, tw, th, hh = _geo(L); k = tw / mm.TELA_W; S = 2
    m = Image.new("L", ((L + 2 * PAD) * S, (hh + 2 * PAD) * S), 0); d = ImageDraw.Draw(m)
    X = lambda x: (PAD + borda + x * k) * S; Y = lambda y: (PAD + borda + (y - R_CART) * k) * S
    if tipo == "anel":
        d.rounded_rectangle((X(geo[0]), Y(geo[1]), X(geo[2]), Y(geo[3])), int(52 * k * S), outline=255, width=5 * S)
    else:                                                  # seta apontando pra esquerda, pro texto
        x0, y, x1 = geo; e = 6 * S; c = 30 * k * S
        d.line((X(x0), Y(y), X(x1), Y(y)), fill=255, width=e)
        d.line((X(x0) + c, Y(y) - c, X(x0), Y(y), X(x0) + c, Y(y) + c), fill=255, width=e, joint="curve")
        for px, py in ((X(x1), Y(y)), (X(x0), Y(y)), (X(x0) + c, Y(y) - c), (X(x0) + c, Y(y) + c)):
            d.ellipse((px - e / 2, py - e / 2, px + e / 2, py + e / 2), fill=255)
    m = m.resize((L + 2 * PAD, hh + 2 * PAD), Image.LANCZOS)
    return ImageChops.lighter(m, m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.5)))

def aneis(img, t, leva, pos, alpha):
    if leva is None: return
    for t0, t1, tipo, geo in ANEIS:
        if not (t0 <= t < t1): continue
        a = mm.ease(mm.prog(t, t0 + 0.26, 0.28)) * (1 - mm.prog(t, t1 - 0.14, 0.14)) * alpha
        if a <= 0.01: continue
        m = leva(_marca(tipo, geo)); lay = Image.new("RGBA", m.size, mm.LIMAO + (0,)); lay.putalpha(m.point(lambda v: int(v * a)))
        mm.cola(img, lay, pos[0], pos[1])

# ---------- fecho: a moto em silhueta no estúdio (feita do zero; sem tela do app, sem marca, sem placa) ----------
MOTO_L = 1000
@functools.lru_cache(maxsize=1)
def _moto():
    """Moto de trabalho (naked 160) de perfil. Unidades lógicas 800x460 (as rodas tocam o chão em y 458), desenhada em 3x."""
    S = 3 * MOTO_L / 800; Wc, Hc = int(800 * S), int(460 * S)
    corpo = Image.new("L", (Wc, Hc), 0); d = ImageDraw.Draw(corpo)
    P = lambda pts: [(x * S, y * S) for x, y in pts]
    def lin(dr, pts, esp, fill=255):
        dr.line(P(pts), fill=fill, width=int(esp * S), joint="curve")
        for x, y in (pts[0], pts[-1]): dr.ellipse(((x - esp / 2) * S, (y - esp / 2) * S, (x + esp / 2) * S, (y + esp / 2) * S), fill=fill)
    def circ(dr, cx, cy, r, fill=255, esp=None):
        b = ((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S)
        if esp: dr.ellipse(b, outline=fill, width=int(esp * S))
        else: dr.ellipse(b, fill=fill)
    RT, RD, R = (172, 372), (628, 372), 86
    # carenagens e mecânica (depois arredondadas de uma vez)
    lin(d, [RD, (566, 208)], 15); lin(d, [(566, 208), (552, 172)], 20)                         # garfo e mesa
    d.polygon(P([(552, 150), (588, 146), (616, 172), (606, 206), (580, 216), (556, 208)]), fill=255)   # farol
    d.polygon(P([(546, 130), (576, 124), (590, 148), (554, 152)]), fill=255)                   # painel
    lin(d, [(552, 150), (528, 132), (500, 128)], 9); lin(d, [(500, 128), (482, 129)], 13)      # guidão e manopla
    lin(d, [(522, 132), (508, 98)], 5); d.ellipse(P([(486, 80), (526, 104)]), fill=255)        # retrovisor
    d.polygon(P([(350, 218), (368, 190), (414, 166), (484, 160), (530, 174), (550, 204), (532, 232), (470, 246), (368, 246)]), fill=255)  # tanque
    d.polygon(P([(204, 214), (252, 204), (300, 214), (350, 214), (376, 244), (300, 252), (216, 246)]), fill=255)   # banco
    d.polygon(P([(84, 166), (112, 176), (160, 190), (214, 208), (224, 246), (176, 238), (128, 214), (98, 190)]), fill=255)   # rabeta
    lin(d, [(146, 188), (196, 194), (238, 200)], 5)                                            # alça do garupa
    d.polygon(P([(300, 250), (378, 246), (372, 300), (318, 304)]), fill=255)                   # tampa lateral
    lin(d, [(540, 210), (492, 330), (470, 384)], 11); lin(d, [(372, 246), (340, 330)], 11)     # quadro
    d.polygon(P([(356, 300), (392, 262), (452, 250), (488, 268), (496, 330), (478, 384), (366, 390), (340, 352)]), fill=255)   # motor
    lin(d, [(470, 300), (500, 350), (478, 396), (400, 404), (330, 398)], 12)                   # curva do escapamento
    d.polygon(P([(332, 386), (340, 410), (210, 392), (122, 352), (116, 326), (204, 356)]), fill=255)   # ponteira
    lin(d, [(352, 362), RT], 13); lin(d, [(262, 250), (214, 338)], 10)                         # balança e amortecedor
    lin(d, [(106, 212), (74, 258)], 8)                                                         # suporte traseiro
    lin(d, [(380, 392), (404, 398)], 8)                                                        # pedaleira
    r = int(2.2 * S) | 1
    corpo = corpo.filter(ImageFilter.GaussianBlur(r)).point(lambda v: 255 if v > 118 else 0).filter(ImageFilter.GaussianBlur(S / 3))
    d = ImageDraw.Draw(corpo)
    for cx, cy in (RT, RD):                                                                    # rodas de liga, nítidas
        circ(d, cx, cy, R, esp=24); circ(d, cx, cy, R - 30, esp=5); circ(d, cx, cy, 15)
        for i in range(5):
            a = math.radians(i * 72 + (12 if cx < 400 else 40))
            lin(d, [(cx + 12 * math.cos(a), cy + 12 * math.sin(a)), (cx + (R - 30) * math.cos(a), cy + (R - 30) * math.sin(a))], 7)
    circ(d, RD[0], RD[1], 36, esp=5); circ(d, RT[0], RT[1], 30, esp=5)                         # disco e coroa
    d.arc(((RD[0] - 98) * S, (RD[1] - 98) * S, (RD[0] + 98) * S, (RD[1] + 98) * S), 215, 318, fill=255, width=int(11 * S))   # paralamas
    d.arc(((RT[0] - 100) * S, (RT[1] - 100) * S, (RT[0] + 100) * S, (RT[1] + 100) * S), 198, 262, fill=255, width=int(9 * S))
    det = Image.new("L", (Wc, Hc), 0); dd = ImageDraw.Draw(det)                               # vincos (leem na luz)
    lin(dd, [(372, 246), (470, 246), (530, 232)], 3); lin(dd, [(216, 246), (300, 252), (376, 244)], 3); lin(dd, [(420, 172), (486, 168)], 3)
    for i in range(5): lin(dd, [(398 + i * 11, 260 + i * 2), (452 + i * 8, 252 + i * 3)], 2)
    circ(dd, 410, 350, 26, esp=3); lin(dd, [(204, 356), (318, 392)], 3)
    f = (MOTO_L, int(460 * MOTO_L / 800))
    a = corpo.resize(f, Image.LANCZOS); dt = ImageChops.multiply(det, corpo).resize(f, Image.LANCZOS)
    def contraluz(dx, dy):                                 # filete de luz na borda virada pra luz
        return ImageChops.subtract(a, ImageChops.offset(a, dx, dy)).filter(ImageFilter.GaussianBlur(1.1))
    return a, dt, contraluz(4, 3), contraluz(-4, 3), contraluz(0, 5)
FAROL = (602 / 800, 180 / 460)                             # posição do farol na camada

@functools.lru_cache(maxsize=1)
def _selo():
    """Selo discreto em limão (roseta com visto), desenhado em 3x."""
    n, S = 132, 3; lay = Image.new("RGBA", (n * S, n * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = n * S / 2
    pts = []
    for i in range(240):
        a = 2 * math.pi * i / 240; r = (50 + 4.2 * math.cos(12 * a)) * S; pts.append((c + r * math.cos(a), c + r * math.sin(a)))
    d.polygon(pts, fill=(198, 255, 0, 34)); d.line(pts + pts[:2], fill=mm.LIMAO + (255,), width=int(3.4 * S), joint="curve")
    d.line([(c - 20 * S, c + 1 * S), (c - 6 * S, c + 15 * S), (c + 22 * S, c - 15 * S)], fill=mm.LIMAO + (255,), width=int(7 * S), joint="curve")
    for x, y in ((c - 20 * S, c + 1 * S), (c + 22 * S, c - 15 * S)): d.ellipse((x - 3.5 * S, y - 3.5 * S, x + 3.5 * S, y + 3.5 * S), fill=mm.LIMAO + (255,))
    return lay.resize((n, n), Image.LANCZOS)

_PO = np.random.default_rng(21).uniform(0, 1, (46, 5))   # poeira na luz: x, y, tamanho, velocidade, fase
CHAO_M = 1212
def geo_moto(t):
    """Câmera do fecho: chega devagar e orbita de leve, sem parar. Devolve (largura, ângulo, opacidade)."""
    p = mm.prog(t, T22 - 0.12, T_CTA - T22 + 0.12)
    return 890 + 96 * p ** 0.9, -9 + 18 * p, mm.ease(mm.prog(t, T22 - 0.12, 0.42)) * (1 - mm.prog(t, T_CTA, 0.3))

def quad_moto(t):
    larg, ang, _ = geo_moto(t); a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); hh = larg * 460 / 800; f = 2.6 * larg
    def P(u, v):
        k = f / (f + u * sa); return (540 + 0.021 * larg + u * ca * k, CHAO_M + v * k)
    return [P(-larg / 2, -hh), P(larg / 2, -hh), P(larg / 2, 0), P(-larg / 2, 0)]

def cena_moto(img, t):
    larg, ang, alfa = geo_moto(t)
    if alfa <= 0.003: return
    A, det, c_esq, c_dir, c_cima = _moto(); tl = t - T22; w, h = A.size
    # luz: varre de um lado pro outro uma vez por compasso; o filete da borda acompanha o lado da luz
    fase = (tl / (2 * BEAT)) % 1.0; px = -0.25 + 1.5 * fase; lado = mm.clamp(px)
    lay = Image.new("RGBA", (w, h), (4, 7, 14, 0)); lay.putalpha(A)
    xs = (np.arange(0, w, 4, dtype=np.float32)[None, :] + 0.45 * np.arange(0, h, 4, dtype=np.float32)[:, None]) / w
    faixa = np.exp(-((xs - px - 0.1) / 0.16) ** 2)
    fx = Image.fromarray((faixa * 150).astype(np.uint8), "L").resize((w, h), Image.BILINEAR)
    br = Image.new("RGBA", (w, h), (64, 118, 214, 0)); br.putalpha(ImageChops.multiply(fx, A)); lay.alpha_composite(br)        # brilho na pintura
    vi = Image.new("RGBA", (w, h), (120, 170, 250, 0)); vi.putalpha(ImageChops.multiply(det, fx.point(lambda v: min(255, 40 + v)))); lay.alpha_composite(vi)
    for cl, k in ((c_esq, 1 - lado), (c_dir, lado), (c_cima, 0.3)):
        if k > 0.02:
            r = Image.new("RGBA", (w, h), (150, 198, 255, 0)); r.putalpha(cl.point(lambda v, k=k: int(v * k))); lay.alpha_composite(r)
    # câmera: homografia (órbita leve) direto no quadro
    q = quad_moto(t); x0 = max(0, int(min(p[0] for p in q)) - 3); x1 = min(W, int(max(p[0] for p in q)) + 4)
    y0 = max(0, int(min(p[1] for p in q)) - 3); y1 = min(H, int(max(p[1] for p in q)) + 4)
    coef = _homografia([(p[0] - x0, p[1] - y0) for p in q], [(0, 0), (w, 0), (w, h), (0, h)])
    cam = lay.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, coef, Image.BICUBIC)
    hr = min(cam.height, 300)                                                              # reflexo no chão
    ref = cam.crop((0, cam.height - 3 - hr, cam.width, cam.height - 3)).transpose(Image.FLIP_TOP_BOTTOM)
    ref.putalpha(ImageChops.multiply(ref.getchannel("A"), _grad_v(ref.width, hr)).point(lambda v: int(v * 0.5)))
    mm.cola(img, ref.filter(ImageFilter.GaussianBlur(2.4)), x0, CHAO_M - 1, alfa)
    sp = _sombra_piso().resize((int(larg * 1.1), 110), Image.BILINEAR); mm.cola(img, sp, 540 - sp.width / 2, CHAO_M - 55, 0.85 * alfa)
    mm.cola(img, cam, x0, y0, alfa)
    kf = mm.ease(mm.prog(t, T24, 0.5))                                                     # o farol acende em "vale mais."
    if kf > 0:
        fxp = q[0][0] + (q[1][0] - q[0][0]) * FAROL[0]; fyp = q[0][1] + (q[3][1] - q[0][1]) * FAROL[1]
        pul = 0.82 + 0.18 * math.sin(tl * 5.2)
        mm.brilho(img, fxp + 10, fyp, 150, (120, 180, 255), 0.55 * kf * pul * alfa); mm.brilho(img, fxp + 6, fyp, 44, (235, 244, 255), 0.95 * kf * alfa)
    for x, y, tm, v, fz in _PO:                                                            # poeira flutuando na luz
        xx = (x * 1180 + tl * (10 + 26 * v)) % 1180 - 50; yy = 640 + y * 620 - tl * (6 + 14 * fz) % 80 + 12 * math.sin(tl * 1.3 + fz * 6.3)
        lum = math.exp(-((xx / W - px + 0.1 - 0.45 * (yy - 700) / 1000) / 0.22) ** 2)
        mm.disco(img, xx, yy, 1.6 + 2.6 * tm, (170, 205, 255), (0.10 + 0.55 * lum) * alfa)
    ts = t - T24 - 0.12                                                                     # selo limão surge em "vale mais."
    if ts >= 0:
        ks = 0.6 + 0.4 * mm.mola(mm.clamp(ts / 0.55)); a_s = mm.clamp(ts / 0.12) * (1 - mm.prog(t, T_CTA - 0.05, 0.25))
        gir = -10 * (1 - mm.ease(ts / 0.6)) + 2.5 * math.sin(ts * 1.6)
        mm.brilho(img, 540, 598, 120, mm.LIMAO, 0.10 * a_s * (0.7 + 0.3 * math.sin(ts * 3)))
        mm.cola_centro(img, _selo(), 540, 598, a_s, ks, gir)
        mm.particulas(img, 540, 598, ts, cores=(mm.LIMAO, mm.BRANCO, mm.AZUL_CLARO), n=12, raio=118, seed=3, dur=0.6, tam=6)

# ---------- texto ----------
@functools.lru_cache(maxsize=256)
def _txt(s, peso, tam, destaque):
    lay = mm._linha(s, peso, int(tam), mm.BRANCO, destaque, mm.LIMAO, 0); return lay, lay.getbbox()

def linha(img, s, y_topo, tam, peso=800, destaque="", t=0.0, t_in=0.0, t_out=1e9, por_palavra=False, registro=None):
    """Linha centralizada pelo desenho real das letras; entra subindo (palavra a palavra se por_palavra) e sai antes do próximo texto."""
    lay, bb = _txt(s, peso, tam, destaque)
    sai = 1 - mm.prog(t, t_out - 0.16, 0.16)
    if sai <= 0 or t < t_in - 0.01: return
    x = W / 2 - (bb[0] + bb[2]) / 2; y = y_topo - 4
    if registro is not None: registro.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
    if not por_palavra:
        a = mm.ease(mm.prog(t, t_in, 0.34)); mm.cola(img, lay, x, y + (1 - a) * 34 - (1 - sai) * 14, a * sai); return
    xp = 4.0
    for i, pal in enumerate(s.split(" ")):
        w = mm.larg(pal + " ", peso, tam); a = mm.ease(mm.prog(t, t_in + 0.09 * i, 0.34))
        rec = lay.crop((max(0, int(xp) - 3), 0, min(lay.width, int(xp + w) - 3), lay.height))
        mm.cola(img, rec, x + max(0, int(xp) - 3), y + (1 - a) * 34 - (1 - sai) * 14, a * sai); xp += w

@functools.lru_cache(maxsize=8)
def _palavra(s, tam):
    """Palavra da lista ("Apelido.") em branco com o ponto em limão."""
    f = mm.fonte(800, tam); asc, desc = f.getmetrics(); base = s.rstrip("."); wb = mm.larg(base, 800, tam); w = int(mm.larg(s, 800, tam)) + 10
    lay = mm.novo(tam=(w, asc + desc + 8)); d = ImageDraw.Draw(lay)
    d.text((4, 4), base, font=f, fill=mm.BRANCO); d.text((4 + wb, 4), ".", font=f, fill=mm.LIMAO); return lay, lay.getbbox()

def palavra_macro(img, s, t, t_in, t_out, registro=None):
    """Uma palavra por batida, grande, sobre o fundo de estúdio, acima do aparelho (nunca em cima do print)."""
    if not (t_in <= t < t_out): return
    tam = 124; lay, bb = _palavra(s, tam)
    a = mm.clamp((t - t_in) / 0.10) * (1 - mm.prog(t, t_out - 0.10, 0.10)); k = 0.88 + 0.12 * mm.mola(mm.prog(t, t_in, 0.42))
    cx, cy = W / 2, 388; l2 = mm.escala(lay, k)
    x = cx - (bb[0] + bb[2]) / 2 * k; y = cy - (bb[1] + bb[3]) / 2 * k
    mm.cola(img, l2, x, y, a)
    if registro is not None: registro.append((cx - (bb[2] - bb[0]) / 2, cy - (bb[3] - bb[1]) / 2, cx + (bb[2] - bb[0]) / 2, cy + (bb[3] - bb[1]) / 2))

TAM_G = mm.cabe(ROT["G1"], 800, 96, 800, 1)[0]; TAM_G2 = mm.cabe(ROT["G2"], 800, 96, 800, 1)[0]; TAM_G = min(TAM_G, TAM_G2)
TAM_F = 80; Y1 = 300; Y2 = Y1 + int(TAM_F * 1.17)
PALAVRAS = ROT["corpo"][0].split()                                    # Apelido. Placa. Km. Situação.
F1, F2 = [f.strip() + "." for f in ROT["corpo"][1].split(".") if f.strip()]      # Tudo que ela já fez. / Tudo que ela vai precisar.
assert F1.startswith("Tudo que ela ") and F2.startswith("Tudo que ela ")
F_FINAL = ROT["corpo"][2]                                             # Moto bem cuidada vale mais.

def textos(img, t, g, reg=None):
    linha(img, ROT[g], Y1 + 6, TAM_G, 800, "RG?" if g == "G1" else "sua", t, -0.42, T4 - 0.3, por_palavra=True, registro=reg)
    for i, tb in enumerate((T4, T6, T8, T10)):
        palavra_macro(img, PALAVRAS[i], t, tb, (T6, T8, T10, T12)[i], reg)
    # "Tudo que ela" fica; a 2ª linha troca na batida: "já fez." -> "vai precisar."
    linha(img, "Tudo que ela", Y1, TAM_F, 800, "", t, T12, T22, registro=reg)
    linha(img, F1[len("Tudo que ela "):], Y2, TAM_F, 800, "fez", t, T12 + 0.12, T18, registro=reg)
    linha(img, F2[len("Tudo que ela "):], Y2, TAM_F, 800, "precisar", t, T18, T22, registro=reg)
    linha(img, "Moto bem cuidada", Y1, TAM_F, 800, "", t, T22, T_CTA, registro=reg)
    linha(img, "vale mais.", Y2, TAM_F, 800, "mais", t, T24, T_CTA, registro=reg)
assert F_FINAL == "Moto bem cuidada vale mais."

# ---------- quadro ----------
@functools.lru_cache(maxsize=1)
def _masc_botao():
    m = Image.new("L", (640, 128), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 639, 127), 64, fill=255); return m

def cta_vivo(img, tl):
    """mm.cta com câmera chegando devagar e um brilho passando no botão: o fim do CTA não congela."""
    lay = mm.novo(); mm.cta(lay, tl, fundo=False)
    if tl > 2.5:                                                      # brilho que atravessa o botão (y 1140) depois do toque
        for t0 in (2.75, 3.65):
            q = (tl - t0) / 0.7
            if 0 <= q <= 1:
                xs = np.arange(640, dtype=np.float32)[None, :] + 0.5 * np.arange(128, dtype=np.float32)[:, None]
                f = np.exp(-((xs - (-120 + 900 * q)) / 70.0) ** 2) * 90
                br = Image.new("RGBA", (640, 128), (255, 255, 255, 0)); br.putalpha(ImageChops.multiply(Image.fromarray(f.astype(np.uint8), "L"), _masc_botao()))
                lay.alpha_composite(br, (W // 2 - 320, 1140 - 64))
    z = 1 + 0.028 * mm.ease_io(tl / (DUR - T_CTA))
    w2, h2 = int(W * z), int(H * z); lay = lay.resize((w2, h2), Image.BILINEAR)
    x = (w2 - W) // 2; y = int(900 * z - 900); img.alpha_composite(lay.crop((x, y, x + W, y + H)))

def desenha(t, g, info=None):
    e = estado(t, g); face, pos, pts, tira, corpo, leva = projeta(e)
    y_base = max(p[1] for p in pts); y_topo = min(p[1] for p in pts); cx_ap = sum(p[0] for p in pts) / 4
    k_cta = mm.ease_io(mm.prog(t, T_CTA - 0.1, 0.5)); k_m = mm.ease_io(mm.prog(t, T22 - 0.2, 0.5))
    piso_y = mm.lerp(mm.lerp(y_base - 0.30 * e["Wd"], CHAO_M - 104, k_m), 1640, k_cta)
    feixe = -500 + ((t * 420 + (0 if g == "G1" else 900)) % 2700)
    cy_halo = min((y_topo + y_base) / 2 - 0.12 * e["Wd"], y_topo + 620)
    img = fundo(mm.lerp(cx_ap, 540, max(k_cta, k_m)), mm.lerp(mm.lerp(cy_halo, 900, k_m), 520, k_cta), mm.lerp(mm.lerp(min(0.9 * e["Wd"] + 330, 900), 760, k_m), 620, k_cta),
                mm.lerp(0.95, 0.75, k_cta), feixe, 0.34, piso_y)
    cena_moto(img, t)
    if e["alpha"] > 0:
        if face is not None: face = luz_no_aparelho(face, pos, e, t, False)
        if y_base < 1880 and face is not None:                        # reflexo na superfície + sombra de contato
            hr = min(face.height, 430, H - int(y_base))
            if hr > 8:
                ref = face.crop((0, face.height - hr, face.width, face.height)).transpose(Image.FLIP_TOP_BOTTOM)
                ref.putalpha(ImageChops.multiply(ref.getchannel("A"), _grad_v(ref.width, hr)).point(lambda v: int(v * 0.42)))
                mm.cola(img, ref.filter(ImageFilter.GaussianBlur(2.2)), pos[0], y_base + 3, e["alpha"])
            sp = _sombra_piso(); kx = e["Wd"] / 640 * abs(math.cos(math.radians(e["ang"]))) * 0.9 + 0.12
            sp = sp.resize((max(8, int(sp.width * kx)), max(4, int(sp.height * e["Wd"] / 560))), Image.BILINEAR)
            mm.cola(img, sp, cx_ap - sp.width / 2, y_base - sp.height / 2 + 4, 0.8 * e["alpha"])
        if face is None and tira: desenha_tira(img, tira, e["alpha"])          # de quina: só a lateral
        for lay, pc in corpo: mm.cola(img, lay, pc[0], pc[1], e["alpha"])
        if face is not None:
            mm.cola(img, face, pos[0], pos[1], e["alpha"]); aneis(img, t, leva, pos, e["alpha"])
    reg = [] if info is not None else None
    textos(img, t, g, reg)
    if t >= T_CTA: cta_vivo(img, t - T_CTA)
    if info is not None: info.update(pts=pts, textos=reg, e=e, moto=quad_moto(t))
    return img

# ---------- som ----------
def audio(g, pasta):
    tr = som.trilha(DUR, estilo=EST, calmo=[(T4, T12)], sem_batida=[(B(21), T22)], impactos=[0.0, T4, T12, T22, T_CTA],
                    subidas=[(T20, T22)], seed=8)
    sfx = [(0.02, "whoosh", -15), (T4 - 0.20, "whoosh", -13), (T4, "pop", -15), (T6, "pop", -15), (T8, "pop", -15), (T10, "pop", -15),
           (T12 - 0.22, "whoosh_desce", -13), (T18 - 0.22, "whoosh", -14), (T20, "pagina", -16), (T22 - 0.24, "whoosh", -12), (T24, "pop", -13), (T24 + 0.12, "acerto", -17),
           (T26 + 0.1, "whoosh_desce", -20), (T28 + 0.1, "whoosh", -20),
           (T_CTA - 0.22, "whoosh_desce", -13), (T_CTA + 0.02, "pop", -13), (T_CTA + 1.95, "clique", -9), (T_CTA + 2.8, "whoosh", -22)]
    return som.mixar(os.path.join(pasta, f"R1-8-{g}.wav"), DUR, voz=None, trilha_=tr, sfx=sfx)   # sem voz, de propósito

# ---------- checagens de área (regra de 08/12) ----------
def confere(g):
    """Sem renderizar o vídeo: aparelho inteiro dentro da área quando é apresentado inteiro (gancho e fecho), macro com a moldura
    visível dos dois lados e o topo abaixo do texto, e todo texto dentro de x 140-940, y 300-1500 sem encostar no aparelho."""
    erros = []
    for i in range(int(DUR * mm.FPS)):
        t = i / mm.FPS; e = estado(t, g)
        if abs(math.cos(math.radians(e["ang"]))) < 0.03: continue
        pts = projeta(e)[2]; cx = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
        if t < T4 - 0.3 and mm.fora_da_area(cx): erros.append((round(t, 2), "aparelho inteiro", [round(v) for v in cx]))
        if T22 <= t < T_CTA:
            qm = quad_moto(t); lx = lambda fr: min(qm[0][0], qm[3][0]) + (max(qm[1][0], qm[2][0]) - min(qm[0][0], qm[3][0])) * fr
            cm = (lx(0.06), min(p[1] for p in qm) + 0.16 * (qm[3][1] - qm[0][1]), lx(0.90), max(p[1] for p in qm))     # só o desenho da moto
            if mm.fora_da_area(cm) or cm[1] < 690: erros.append((round(t, 2), "moto", [round(v) for v in cm]))
        if T4 + 0.5 <= t < T22 - 0.3 and (cx[0] < 20 or cx[2] > W - 20 or cx[1] < 500): erros.append((round(t, 2), "macro", [round(v) for v in cx]))
        if i % 10 == 0:
            info = {}; desenha(t, g, info)
            for tx in info["textos"]:
                if mm.fora_da_area(tx, texto_=True): erros.append((round(t, 2), "texto", [round(v) for v in tx]))
                if tx[3] > cx[1] - 12 and T4 <= t < T22 - 0.05: erros.append((round(t, 2), "texto encosta no aparelho", [round(v) for v in tx], round(cx[1])))
    return erros

# ---------- saída ----------
RAIZ_TMP = r"C:\Users\repal\estudio-mm\_tmp\p8"
PECAS = voz.PECAS
CHAVES = [0.0, 0.5, 1.2, 2.0, 2.7, T4, T4 + 0.9, T6 + 0.9, T8 + 0.9, T10 + 0.9, T12 - 0.1, T12, T12 + 0.2, T12 + 1.4, T12 + 3.2, T18 - 0.15,
          T18 + 1.0, T20 + 1.2, T22 - 0.1, T22 + 0.2, T22 + 1.1, T24 + 0.6, T26 + 0.6, T28 + 0.6, T_CTA + 0.12, T_CTA + 1.0, T_CTA + 2.1, T_CTA + 3.1, DUR - 0.1]

if __name__ == "__main__":
    g = next((a for a in sys.argv[1:] if a in ("G1", "G2")), "G1")
    os.makedirs(RAIZ_TMP, exist_ok=True); os.makedirs(PECAS, exist_ok=True)
    base = os.path.join(PECAS, f"R1-{N} - {ROT['nome']} - {g}")
    if "--confere" in sys.argv:
        er = confere(g); print("fora da área:", er if er else "nada"); sys.exit(1 if er else 0)
    if "--quadros" in sys.argv:
        pq = os.path.join(RAIZ_TMP, f"quadros_{g}")
        for f in (os.listdir(pq) if os.path.isdir(pq) else []):
            if f.startswith("q_") and f.endswith(".png"): os.remove(os.path.join(pq, f))
        t0 = time.time(); ps = mm.render(None, DUR, lambda t: desenha(t, g), so_quadros=CHAVES, pasta_quadros=os.path.join(RAIZ_TMP, f"quadros_{g}"))
        print(f"{len(ps)} quadros em {time.time() - t0:.1f} s ->", os.path.dirname(ps[0])); sys.exit(0)
    wav = audio(g, RAIZ_TMP); t0 = time.time()
    mm.render(base + ".mp4", DUR, lambda t: desenha(t, g), audio=wav)
    n = int(round(DUR * mm.FPS)); print(f"{g}: {DUR:.2f} s, {n} quadros, {(time.time() - t0) / n:.2f} s/quadro")
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3)
    mm.folha_recortes([desenha(t, g) for t in (0.0, 1.7, T6 + 0.9, T12 + 2.2, T18 + 1.0, T24 + 1.2, T_CTA + 3.3)], base + " - recortes.jpg",
                      ["1º quadro", "gancho", "prova: carteirinha", "prova: histórico", "prova: manutenção", "fecho", "CTA"])
    print(base + ".mp4")
