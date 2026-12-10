#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 5 · "Quiz do km" · programa de auditório desenhado do zero em 2D.

    python estilo_5.py G1            -> pecas/ESTILOS-MM-Leo/R1-5 - Quiz do km - G1.mp4 (+ folha.jpg e recortes.jpg)
    python estilo_5.py G2
    python estilo_5.py G1 --quadros  -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/estilo5/G1/)

Palco: treliça com refletores que varrem, telão grande com moldura de lâmpadas (o nome do programa fica no cabeçalho do
telão, dentro da área), placar embaixo do telão, ribalta e plateia de costas. O telão responde o quiz (gráfico do programa);
o celular, com tela REAL, prova que o app monta o plano e avisa antes de vencer. Tudo amarrado ao tempo da fala.
Regra de texto: enquanto o telão tem texto, a legenda falada não aparece; o telão carrega as palavras da fala, grandes
(pergunta, "Pausa o vídeo e escolhe", os veredictos da A e da B, "Resposta certa", "Comenta a letra que você chutou").
Trocas de texto são corte/deslize: nunca dois textos no mesmo lugar.
"""
import os, sys, math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import mm, voz, som
from mm import (W, H, FPS, AZUL, AZUL_ESC, AZUL_CLARO, NAVY, NAVY2, PRETO, LIMAO, BRANCO, ALERTA,
                clamp, ease, ease_io, mola, lerp, prog, novo, cola, cola_centro, texto, larg, fonte)

N = 5
NOME = voz.ROTEIROS[N]["nome"]
TMP = os.path.normpath(os.path.join(mm.AGENCIA, "..", "..", "_tmp", "estilo5"))
QUENTE = (255, 214, 150)            # luz dos refletores e das lâmpadas
GELO = (176, 208, 250)              # texto de apoio no telão
LEG_Y = 432                         # legenda falada (gancho: no alto do telão; app: acima do celular). Sobrevive ao 4:5 e 1:1

# ---------- geometria do palco ----------
TE = (96, 300, 984, 1350)           # telão: moldura
TI = (122, 324, 958, 1326)          # telão: tela (conteúdo entre y 432 e 1292; cabeçalho com o nome do programa em 336–412)
CX = W // 2
LIN_X0, LIN_W, LIN_H = 160, 760, 150
LIN_Y = (640, 804, 968)             # topo de cada opção
TOPO_C = 440                        # topo da C quando vira cabeçalho da resposta
FAIXA_Y = 1208                      # faixa de recado do telão (pausa, contagem, veredictos)
PLACAR = (150, 1358, 930, 1418)
REFLETORES = (120, 215, 445, 635, 865, 960)
PH_W, PH_TOP, PH_BIG = 440, 566, 924


# ---------- ajudas de desenho ----------
def aa(w, h, fn, S=2):
    """Desenha em S× e reduz (sem serrilhado). fn(draw, S)."""
    lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); fn(ImageDraw.Draw(lay), S)
    return lay.resize((w, h), Image.LANCZOS)

def grad_ret(w, h, r, c1, c2, borda=None, esp=0, S=2):
    """Retângulo arredondado com degradê vertical e borda, sem serrilhado."""
    g = np.linspace(0, 1, h * S)[:, None, None]
    arr = np.array(c1, float)[None, None, :] * (1 - g) + np.array(c2, float)[None, None, :] * g
    im = Image.fromarray(np.repeat(arr, w * S, axis=1).astype(np.uint8), "RGB").convert("RGBA")
    m = Image.new("L", (w * S, h * S), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=255)
    im.putalpha(m)
    if borda:
        ImageDraw.Draw(im).rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, outline=tuple(borda) + (255,), width=esp * S)
    return im.resize((w, h), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def glifo(s, peso, tam, cor):
    """Texto recortado na caixa real da letra (pra centralizar de verdade)."""
    f = fonte(peso, tam); b = mm._med.textbbox((0, 0), s, font=f)
    lay = novo(tam=(b[2] - b[0] + 8, b[3] - b[1] + 8))
    ImageDraw.Draw(lay).text((4 - b[0], 4 - b[1]), s, font=f, fill=tuple(cor) + (255,)); return lay

def linha(s, peso, tam, cor, destaque="", cor_destaque=LIMAO):
    return mm._linha(s, peso, int(tam), tuple(cor), destaque, tuple(cor_destaque), 0)

def corpo_que_cabe(linhas, peso, tam, largura, minimo=30):
    while tam > minimo and max(larg(l, peso, tam) for l in linhas) > largura: tam -= 1
    return tam

@functools.lru_cache(maxsize=256)
def anel(w, h, r, cor, esp):
    return aa(w, h, lambda d, S: d.rounded_rectangle((esp * S // 2, esp * S // 2, w * S - 1 - esp * S // 2, h * S - 1 - esp * S // 2),
                                                     r * S, outline=tuple(cor) + (255,), width=esp * S), 3)

@functools.lru_cache(maxsize=4)
def xis(tam=56):
    """X do 'errado' (o único vermelho da peça)."""
    return aa(tam, tam, lambda d, S: (d.ellipse((0, 0, tam * S - 1, tam * S - 1), fill=ALERTA + (255,), outline=(6, 18, 42, 255), width=4 * S),
                                      d.line((tam * 0.33 * S, tam * 0.33 * S, tam * 0.67 * S, tam * 0.67 * S), fill=BRANCO + (255,), width=int(tam * 0.1 * S)),
                                      d.line((tam * 0.67 * S, tam * 0.33 * S, tam * 0.33 * S, tam * 0.67 * S), fill=BRANCO + (255,), width=int(tam * 0.1 * S))))


# ---------- cenário fixo (uma vez, em cache) ----------
def _perimetro(x0, y0, x1, y1, nh, nv):
    """Pontos no sentido horário ao redor de um retângulo (nh em cima/embaixo, nv em cada lado, sem repetir cantos)."""
    pts = [(lerp(x0, x1, i / (nh - 1)), y0) for i in range(nh)]
    pts += [(x1, lerp(y0, y1, (i + 1) / (nv + 1))) for i in range(nv)]
    pts += [(lerp(x1, x0, i / (nh - 1)), y1) for i in range(nh)]
    pts += [(x0, lerp(y1, y0, (i + 1) / (nv + 1))) for i in range(nv)]
    return pts

LAMP_TELAO = _perimetro(TE[0] + 13, TE[1] + 12, TE[2] - 13, TE[3] - 12, 18, 20)
LAMP_RIBALTA = [(60 + i * 64, 1450) for i in range(16)]
PISO = 1426

@functools.lru_cache(maxsize=1)
def fundo():
    yy = np.arange(H, dtype=float)[:, None, None]; xx = np.arange(W, dtype=float)[None, :]
    c_topo, c_meio, c_base = np.array([2, 8, 22.]), np.array([8, 40, 92.]), np.array([4, 20, 48.])
    k1 = np.clip(yy / 900, 0, 1); k2 = np.clip((yy - 900) / 520, 0, 1)
    arr = c_topo * (1 - k1) + c_meio * k1; arr = arr * (1 - k2) + c_base * k2
    arr = np.repeat(arr, W, axis=1)
    arr *= (1 + 0.13 * np.sin(xx / 41.0) + 0.06 * np.sin(xx / 15.0 + 1.3))[:, :, None]          # dobras da cortina
    Y, X = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((X - CX) / 720.) ** 2 + ((Y - 830) / 900.) ** 2), 0, 1)[:, :, None] ** 2
    arr += g * np.array([14, 62, 150.]) * 0.75                                                    # clarão atrás do telão
    kp = np.clip((yy - PISO) / (H - PISO), 0, 1)                                                  # piso do palco (brilhante)
    piso = np.repeat(np.array([7, 26, 58.]) * (1 - kp) + np.array([1, 5, 14.]) * kp, W, axis=1)
    gp = np.clip(1 - np.sqrt(((X - CX) / 560.) ** 2 + ((Y - 1462) / 170.) ** 2), 0, 1)[:, :, None] ** 2
    piso += gp * np.array([20, 84, 190.]) * 0.6                                                   # reflexo do telão no piso
    arr[PISO:] = piso[PISO:]
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")

    def raios(d, S):                                                                              # raios atrás do telão
        for i in range(24):
            a0 = math.radians(i * 15 - 3.2); a1 = math.radians(i * 15 + 3.2); R = 1500
            d.polygon([(CX * S, 830 * S), ((CX + math.cos(a0) * R) * S, (830 + math.sin(a0) * R) * S),
                       ((CX + math.cos(a1) * R) * S, (830 + math.sin(a1) * R) * S)], fill=(120, 175, 255, 20))
    img.alpha_composite(aa(W, PISO, raios, 1).filter(ImageFilter.GaussianBlur(5)))

    def estrutura(d, S):
        esc, cl = (16, 26, 46, 255), (58, 84, 124, 255)
        for y in (70, 128):                                                                       # treliça
            d.rounded_rectangle((-10 * S, y * S, (W + 10) * S, (y + 12) * S), 4 * S, fill=esc)
            d.line((0, y * S + S, W * S, y * S + S), fill=cl, width=2 * S)
        for i in range(-1, 19):
            x = i * 60
            d.line((x * S, 128 * S, (x + 30) * S, 82 * S), fill=esc, width=5 * S)
            d.line(((x + 30) * S, 82 * S, (x + 60) * S, 128 * S), fill=esc, width=5 * S)
        for x in REFLETORES:                                                                      # refletores
            d.line((x * S, 138 * S, x * S, 156 * S), fill=esc, width=8 * S)
            d.polygon([((x - 22) * S, 152 * S), ((x + 22) * S, 152 * S), ((x + 33) * S, 204 * S), ((x - 33) * S, 204 * S)], fill=(20, 30, 52, 255))
            d.line(((x - 31) * S, 203 * S, (x + 31) * S, 203 * S), fill=cl, width=3 * S)
            d.line(((x - 20) * S, 153 * S, (x - 30) * S, 200 * S), fill=(40, 60, 94, 255), width=2 * S)
        d.line((0, PISO * S, W * S, PISO * S), fill=(82, 169, 254, 120), width=3 * S)             # borda do palco
        d.line((0, (PISO + 5) * S, W * S, (PISO + 5) * S), fill=(0, 0, 0, 90), width=4 * S)
        for (x, y) in LAMP_RIBALTA:                                                               # ribalta
            d.ellipse(((x - 6) * S, (y - 6) * S, (x + 6) * S, (y + 6) * S), fill=(96, 76, 46, 255), outline=(20, 20, 24, 255), width=S)
    img.alpha_composite(aa(W, H, estrutura))
    return img

@functools.lru_cache(maxsize=2)
def telao_base(titulo=True):
    """Moldura + tela vazia do telão, com o nome do programa no cabeçalho (dentro da área: y 336–412)."""
    w, h = TE[2] - TE[0], TE[3] - TE[1]
    lay = grad_ret(w, h, 46, (20, 44, 92), (8, 20, 46), borda=(58, 106, 186), esp=3)
    sh, pad, dy = mm.sombra_de(lay, 26, 0.6, 18)
    out = novo(tam=(w + 2 * pad, h + 2 * pad)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(lay, (pad, pad))
    tw, th = TI[2] - TI[0], TI[3] - TI[1]
    yy = np.linspace(0, 1, th)[:, None, None]
    arr = np.array([11, 54, 128.])[None, None, :] * (1 - yy) + np.array([4, 24, 68.])[None, None, :] * yy
    arr = np.repeat(arr, tw, axis=1)
    Y, X = np.mgrid[0:th, 0:tw]
    g = np.clip(1 - np.sqrt(((X - tw / 2) / (tw * 0.75)) ** 2 + ((Y - th * 0.45) / (th * 0.7)) ** 2), 0, 1)[:, :, None] ** 2
    arr += g * np.array([30, 96, 200.]) * 0.42
    arr[(Y % 6 == 0)] *= 0.93; arr[(X % 6 == 0)] *= 0.95                                          # trama de LED
    arr[:96] *= 0.72                                                                              # faixa do cabeçalho
    tela = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(tela); d.line((0, 96, tw, 96), fill=(82, 169, 254, 255), width=2)
    if titulo:
        nome = linha("Quiz do km", 800, 44, BRANCO, "km", LIMAO); tela.alpha_composite(nome, ((tw - nome.width) // 2, 336 - TI[1]))
        assert 336 + nome.height <= 420
    m = Image.new("L", (tw * 2, th * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tw * 2 - 1, th * 2 - 1), 44, fill=255)
    tela.putalpha(m.resize((tw, th), Image.LANCZOS))
    out.alpha_composite(tela, (pad + TI[0] - TE[0], pad + TI[1] - TE[1]))
    def soquetes(d, S):
        for (x, y) in LAMP_TELAO:
            x, y = x - TE[0] + pad, y - TE[1] + pad
            d.ellipse(((x - 8) * S, (y - 8) * S, (x + 8) * S, (y + 8) * S), fill=(104, 82, 50, 255), outline=(22, 22, 26, 255), width=2 * S)
    out.alpha_composite(aa(out.width, out.height, soquetes))
    return out, pad

@functools.lru_cache(maxsize=1)
def telao_vidro():
    """Reflexo do vidro por cima do conteúdo do telão."""
    tw, th = TI[2] - TI[0], TI[3] - TI[1]
    def f(d, S):
        d.polygon([(0, 0), (tw * 0.62 * S, 0), (tw * 0.12 * S, th * S), (0, th * S)], fill=(255, 255, 255, 10))
        d.polygon([(tw * 0.70 * S, 0), (tw * 0.78 * S, 0), (tw * 0.28 * S, th * S), (tw * 0.20 * S, th * S)], fill=(255, 255, 255, 7))
    lay = aa(tw, th, f, 1)
    m = Image.new("L", (tw, th), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, th - 1), 22, fill=255)
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), m)); return lay

@functools.lru_cache(maxsize=8)
def lampada(r, forca):
    n = 2 * r; y, x = np.ogrid[-r:r, -r:r]; d = np.sqrt(x * x + y * y) / r
    a = np.clip(1 - d, 0, 1) ** 2 * 190 * forca; nucleo = np.clip((0.34 - d) / 0.08, 0, 1)
    rgb = np.zeros((n, n, 3)); rgb[:] = QUENTE; rgb = rgb * (1 - nucleo[:, :, None]) + np.array([255, 250, 236.]) * nucleo[:, :, None]
    al = np.maximum(a, nucleo * 255 * min(1, forca + 0.2))
    return Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8), "RGBA")

def acende(img, pts, forcas, r):
    for (x, y), f in zip(pts, forcas):
        if f > 0.05:
            sp = lampada(r, 1.0 if f > 0.75 else 0.5); img.alpha_composite(sp, (int(x - r), int(y - r)))


# ---------- luz em movimento (1/4 da resolução, somada por cima) ----------
QW, QH = W // 4, H // 4

@functools.lru_cache(maxsize=1)
def _mascaras_luz():
    yy = np.linspace(0, H, QH)
    topo = np.clip(1.0 - (yy - 190) / 1750, 0.12, 1.0); base = np.clip((yy - 250) / 1100, 0.0, 1.0)
    def rgb(v):
        l = Image.fromarray((np.repeat(v[:, None], QW, 1) * 255).astype(np.uint8), "L"); return Image.merge("RGB", (l, l, l))
    m = Image.new("L", (QW, QH), 255); d = ImageDraw.Draw(m)
    d.rectangle((TE[0] / 4, TE[1] / 4, TE[2] / 4, TE[3] / 4), fill=56); d.rectangle((PLACAR[0] / 4, PLACAR[1] / 4, PLACAR[2] / 4, PLACAR[3] / 4), fill=90)
    m = m.filter(ImageFilter.GaussianBlur(2))
    return rgb(topo), rgb(base), Image.merge("RGB", (m, m, m))

def _feixe(d, ox, oy, ang, comp, abre, cor, a):
    """ang a partir da vertical pra baixo (+ = pra direita)."""
    dx, dy = math.sin(ang), math.cos(ang); nx, ny = dy, -dx; w0 = 7
    for k, al in ((1.0, a), (0.45, int(a * 0.8))):
        w1 = comp * math.tan(abre * k)
        pts = [(ox - nx * w0, oy - ny * w0), (ox + nx * w0, oy + ny * w0),
               (ox + dx * comp + nx * w1, oy + dy * comp + ny * w1), (ox + dx * comp - nx * w1, oy + dy * comp - ny * w1)]
        d.polygon([(x / 4, y / 4) for x, y in pts], fill=tuple(cor) + (al,))

def angulos(t):
    """Ângulo de cada refletor de cima (varredura contínua, nunca parada)."""
    bases = (0.36, 0.58, 0.20, -0.20, -0.58, -0.36); out = []
    for i, b in enumerate(bases):
        out.append(b + 0.30 * math.sin(t * (1.05 + 0.17 * i) + i * 1.9) + 0.07 * math.sin(t * 2.6 + i))
    return out

def luzes(img, t, forca=1.0):
    if forca <= 0.01: return img
    topo = Image.new("RGB", (QW, QH), (0, 0, 0)); d = ImageDraw.Draw(topo, "RGBA")
    for i, (x, a) in enumerate(zip(REFLETORES, angulos(t))):
        _feixe(d, x, 206, a, 1750, 0.085, QUENTE, int((74 if i not in (2, 3) else 52) * forca))
    base = Image.new("RGB", (QW, QH), (0, 0, 0)); d = ImageDraw.Draw(base, "RGBA")
    for i, (x, s) in enumerate(((30, 1), (1050, -1))):
        a = math.pi - s * (0.50 + 0.26 * math.sin(t * 0.9 + i * 2.4))
        _feixe(d, x, 1440, a, 1500, 0.07, AZUL_CLARO, int(66 * forca))
    m_topo, m_base, m_telao = _mascaras_luz()
    luz = ImageChops.add(ImageChops.multiply(topo, m_topo), ImageChops.multiply(base, m_base))
    luz = ImageChops.multiply(luz.filter(ImageFilter.GaussianBlur(2.2)), m_telao).resize((W, H), Image.BICUBIC)
    return ImageChops.screen(img.convert("RGB"), luz).convert("RGBA")


# ---------- plateia de costas (silhuetas, sem rosto) ----------
@functools.lru_cache(maxsize=4)
def fila(seed, r, y_cab, n, cor, aro):
    rng = np.random.default_rng(seed); passo = (W + 2 * r) / n
    gente = [(-r + i * passo + rng.uniform(-0.18, 0.18) * passo, y_cab + rng.uniform(-14, 14), r * rng.uniform(0.9, 1.1), rng.random()) for i in range(n + 1)]
    def corpos(d, S, c, dy):
        for x, y, rr, q in gente:
            y += dy
            d.ellipse(((x - rr) * S, (y - rr * 1.08) * S, (x + rr) * S, (y + rr * 1.08) * S), fill=c)
            if q > 0.62: d.pieslice(((x - rr * 1.12) * S, (y - rr * 1.2) * S, (x + rr * 1.12) * S, (y + rr * 0.9) * S), 180, 360, fill=c)   # boné/capacete
            d.rounded_rectangle(((x - rr * 2.0) * S, (y + rr * 1.02) * S, (x + rr * 2.0) * S, (H + 60) * S), rr * 0.95 * S, fill=c)
    def bracos(d, S, c, dy, par):
        for i, (x, y, rr, q) in enumerate(gente):
            if i % 2 != par or q < 0.2: continue
            y += dy
            for s in (-1, 1):
                d.line(((x + s * rr * 1.5) * S, (y + rr * 1.6) * S, (x + s * rr * 0.85) * S, (y - rr * 1.9) * S), fill=c, width=int(rr * 0.56 * S))
                d.ellipse(((x + s * rr * 0.85 - rr * 0.42) * S, (y - rr * 2.3) * S, (x + s * rr * 0.85 + rr * 0.42) * S, (y - rr * 1.46) * S), fill=c)
    def monta(fn, *a):
        return aa(W, H - 1380, lambda d, S: (fn(d, S, aro + (255,), -1380, *a), fn(d, S, cor + (255,), -1380 + 5, *a)))
    return monta(corpos), monta(bracos, 0), monta(bracos, 1)

def poe_plateia(img, t, palmas=0.0):
    for i, (seed, r, y, n, cor, aro) in enumerate(((3, 42, 1640, 8, (4, 12, 28), (26, 56, 104)), (8, 60, 1800, 6, (1, 5, 13), (16, 38, 76)))):
        corpos, b0, b1 = fila(seed, r, y, n, cor, aro)
        dy = 5 * math.sin(t * 6.5 + i * 1.7)
        if palmas > 0.01:
            for j, b in enumerate((b0, b1)):
                sobe = (1 - palmas) * 190 + 9 * math.sin(t * 21 + j * 2.1 + i)
                cola(img, b, 0, 1380 + dy + sobe)
        cola(img, corpos, 0, 1380 + dy)


# ---------- peças do telão ----------
@functools.lru_cache(maxsize=None)
def peca_letra(letra, tam, estado):
    if estado == "certa": c1, c2, cb, ct = (220, 255, 84), (176, 232, 0), BRANCO, NAVY
    elif estado == "apagada": c1, c2, cb, ct = (26, 44, 80), (13, 26, 52), (54, 76, 114), (104, 124, 158)
    else: c1, c2, cb, ct = AZUL_CLARO, AZUL_ESC, BRANCO, BRANCO
    lay = grad_ret(tam, tam, int(tam * 0.27), c1, c2, borda=cb, esp=max(3, tam // 34))
    g = glifo(letra, 800, int(tam * 0.66), ct); lay.alpha_composite(g, ((tam - g.width) // 2, (tam - g.height) // 2))
    return lay

VEREDITO = dict(A="Sua moto agradece pouco", B="Faltou coisa")
OPCAO_LINHAS = dict(A=[voz.QUIZ["A"]], B=[voz.QUIZ["B"]], C=["Óleo, vela", "e filtro de combustível"])
assert " ".join(OPCAO_LINHAS["C"]) == voz.QUIZ["C"]
OP_TX, OP_TW = 150, LIN_W - 150 - 28
OP_TAM = corpo_que_cabe([l for ls in OPCAO_LINHAS.values() for l in ls], 700, 48, OP_TW)      # as três no MESMO corpo

@functools.lru_cache(maxsize=None)
def linha_opcao(letra, estado):
    w, h = LIN_W, LIN_H
    if estado == "certa": lay = grad_ret(w, h, 40, (46, 132, 250), (0, 90, 214), borda=LIMAO, esp=5)
    elif estado == "apagada": lay = grad_ret(w, h, 40, (10, 26, 56), (6, 18, 42), borda=(38, 58, 94), esp=2)
    else: lay = grad_ret(w, h, 40, (22, 80, 176), (12, 54, 134), borda=AZUL_CLARO, esp=3)
    lay.alpha_composite(peca_letra(letra, 106, estado), (22, 22))
    ls = OPCAO_LINHAS[letra]; cor = (118, 136, 166) if estado == "apagada" else BRANCO
    if estado == "apagada": lay.alpha_composite(xis(52), (22 + 106 - 36, 22 + 106 - 36))
    if estado == "certa":
        lay.alpha_composite(linha("Resposta certa", 700, 30, LIMAO), (OP_TX - 4, 6))
        tam = min(OP_TAM, 38)
        for i, l in enumerate(ls): lay.alpha_composite(linha(l, 700, tam, BRANCO), (OP_TX - 4, 42 + i * 46))
    else:
        tam = OP_TAM; passo = int(tam * 1.18)
        y0 = (h - (passo * (len(ls) - 1) + int(tam * 1.5) + 8)) // 2
        for i, l in enumerate(ls):
            assert larg(l, 700, tam) <= OP_TW, l
            lay.alpha_composite(linha(l, 700, tam, cor), (OP_TX - 4, y0 + i * passo))
    return lay

ITENS = ("Óleo do motor", "Vela de ignição", "Filtro de combustível")
ITEM_Y = (628, 786, 962); ITEM_H = (146, 146, 250)
IT_TX = 124
IT_TAM = corpo_que_cabe(list(ITENS), 700, 58, LIN_W - IT_TX - 30)                              # os três nomes no mesmo corpo

@functools.lru_cache(maxsize=None)
def item_telao(i):
    """Item da resposta: nome grande. Só o destaque (filtro de combustível) leva etiqueta e a linha do km."""
    w, h = LIN_W, ITEM_H[i]; destaque = i == 2
    if destaque: lay = grad_ret(w, h, 40, (30, 96, 204), (14, 62, 150), borda=LIMAO, esp=4)
    else:
        lay = novo(tam=(w, h)); lay.alpha_composite(aa(w, 4, lambda d, S: d.rounded_rectangle((IT_TX * S, 0, (w - 24) * S, 3 * S), 2 * S, fill=(120, 170, 240, 90))), (0, h - 6))
    cf = LIMAO if destaque else AZUL_CLARO
    ok = aa(64, 64, lambda d, S: (d.ellipse((0, 0, 64 * S - 1, 64 * S - 1), fill=cf + (255,)),
                                  d.line((18 * S, 33 * S, 28 * S, 43 * S, 46 * S, 22 * S), fill=NAVY + (255,), width=7 * S, joint="curve")))
    alt = int(IT_TAM * 1.5) + 8
    if destaque:
        p = mm._pilula("Quase ninguém lembra", 700, 30, LIMAO, NAVY, (24, 8), None, "", AZUL, None); lay.alpha_composite(p, (IT_TX - 2, 24))
        y = 94; lay.alpha_composite(linha(ITENS[i], 700, IT_TAM, BRANCO), (IT_TX - 4, y))
        lay.alpha_composite(linha("Troca aos 12.000 km", 500, 36, GELO), (IT_TX - 4, y + alt - 12))
        lay.alpha_composite(ok, (34, y + alt // 2 - 32))
    else:
        y = (h - alt) // 2 - 4; lay.alpha_composite(linha(ITENS[i], 700, IT_TAM, BRANCO), (IT_TX - 4, y)); lay.alpha_composite(ok, (34, y + alt // 2 - 32))
    return lay

@functools.lru_cache(maxsize=None)
def _roda_digitos(cw, ch, tam):
    lay = novo(tam=(cw, ch * 11))
    for i in range(11):
        g = glifo(str(i % 10), 800, tam, BRANCO); lay.alpha_composite(g, ((cw - g.width) // 2, i * ch + (ch - g.height) // 2))
    return lay

@functools.lru_cache(maxsize=1)
def _caixa_digito(cw, ch):
    cx = grad_ret(cw, ch, 16, (3, 14, 36), (8, 30, 72), borda=(58, 106, 186), esp=3)
    luz = aa(cw, ch, lambda d, S: d.rectangle((0, 0, cw * S, ch * S * 0.5), fill=(255, 255, 255, 14)), 1)
    luz.putalpha(ImageChops.multiply(luz.getchannel("A"), cx.getchannel("A"))); return cx, luz

def hodometro(v):
    """Hodômetro de tambor girando até v (0 a 15.000). Camada própria, centralizável."""
    cw, ch, gap = 96, 132, 10; km = glifo("km", 700, 64, AZUL_CLARO); pt = glifo(".", 800, 96, BRANCO)
    wt = 5 * cw + 5 * gap + pt.width + 18 + km.width; lay = novo(tam=(wt, ch)); x = 0
    caixa, luz = _caixa_digito(cw, ch); roda = _roda_digitos(cw, ch, 96); m = caixa.getchannel("A")
    for i, k in enumerate((4, 3, 2, 1, 0)):
        xx = v / 10 ** k; d = math.floor(xx); f = xx - d
        off = (xx % 10) if k == 0 else (d % 10) + clamp((f - 0.9) * 10)
        lay.alpha_composite(caixa, (x, 0))
        tira = roda.crop((0, int(off * ch), cw, int(off * ch) + ch)); tira.putalpha(ImageChops.multiply(tira.getchannel("A"), m))
        lay.alpha_composite(tira, (x, 0)); lay.alpha_composite(luz, (x, 0)); x += cw + gap
        if i == 1: lay.alpha_composite(pt, (x - 2, ch - pt.height - 6)); x += pt.width + gap - 4
    lay.alpha_composite(km, (x + 8, ch - km.height - 14))
    return lay

def relogio(img, cx, cy, r, digito, frac, pulso, alpha=1.0, k=1.0):
    """Contagem falada (3, 2, 1): disco + anel que esvazia + número que salta a cada tique."""
    if alpha <= 0.01: return
    n = 2 * r + 24; esp = max(8, r // 8)
    def f(d, S):
        c = n * S / 2
        d.ellipse((c - r * S, c - r * S, c + r * S, c + r * S), fill=(5, 22, 60, 255), outline=(40, 84, 160, 255), width=esp * S)
        if frac > 0.002:
            d.arc((c - r * S, c - r * S, c + r * S, c + r * S), -90, -90 + 360 * frac, fill=AZUL_CLARO + (255,), width=esp * S)
    cola_centro(img, aa(n, n, f), cx, cy, alpha, k)
    g = glifo(str(digito), 800, int(r * 1.26), BRANCO)
    cola_centro(img, g, cx, cy, alpha, k * (1 + 0.42 * (1 - ease(pulso)) if pulso < 1 else 1.0))

def cronometro(img, cx, cy, r, resta, total, alpha=1.0):
    """Gancho G2: relógio CORRENDO (ponteiro varrendo + anel esvaziando + segundos com décimo), não o 3-2-1 falado."""
    if alpha <= 0.01: return
    n = 2 * r + 60; frac = clamp(resta / total); esp = 20
    def f(d, S):
        c = n * S / 2
        d.ellipse((c - r * S, c - r * S, c + r * S, c + r * S), fill=(5, 22, 60, 255), outline=(40, 84, 160, 255), width=esp * S)
        d.arc((c - r * S, c - r * S, c + r * S, c + r * S), -90, -90 + 360 * frac, fill=AZUL_CLARO + (255,), width=esp * S)
        for i in range(60):
            a = math.radians(i * 6 - 90); r0 = (r - 34) * S; r1 = (r - (58 if i % 5 == 0 else 46)) * S
            d.line((c + math.cos(a) * r0, c + math.sin(a) * r0, c + math.cos(a) * r1, c + math.sin(a) * r1),
                   fill=(BRANCO if i % 5 == 0 else (120, 160, 220)) + (255,), width=(5 if i % 5 == 0 else 3) * S)
        a = math.radians(-90 + 360 * frac)                                                         # marcador correndo no anel
        mx, my = c + math.cos(a) * r * S, c + math.sin(a) * r * S
        d.ellipse((mx - 22 * S, my - 22 * S, mx + 22 * S, my + 22 * S), fill=QUENTE + (255,), outline=BRANCO + (255,), width=4 * S)
    cola(img, aa(n, n, f), cx - n / 2, cy - n / 2, alpha)
    seg = max(0.0, resta); a_, b_ = int(seg), int(seg * 10) % 10                                     # "2,4" com casas fixas (não treme)
    y = cy
    cola_centro(img, glifo(str(a_), 800, 190, BRANCO), cx - 92, y, alpha); cola_centro(img, glifo(",", 800, 190, BRANCO), cx, y + 68, alpha)
    cola_centro(img, glifo(str(b_), 800, 190, GELO), cx + 92, y, alpha)


# ---------- linha do tempo (tudo vem do tempo da fala) ----------
class Tempo: pass

def _blocos(pal, contagem):
    """Blocos de legenda montados à mão (sem palavra sozinha): contagem = nº de palavras de cada bloco."""
    assert sum(contagem) == len(pal), (contagem, len(pal)); out, i = [], 0
    for c in contagem: out.append(pal[i:i + c]); i += c
    return out

def _corpo_legenda(blocos, tam=78):
    """Um corpo só pra todos os blocos (o maior em que o bloco mais comprido cabe)."""
    while tam > 44 and max(larg(" ".join(p["w"] for p in b), 800, tam) for b in blocos) > (mm.TX1 - mm.TX0): tam -= 2
    return tam

def linha_do_tempo(g):
    tp = voz.tempos(N, g); T = Tempo(); T.tp, T.g = tp, g
    pt = lambda s, f, o=0: voz.palavra_t(tp, s, fala=f, ocorrencia=o)
    T.h0, T.h1 = voz.fala_t(tp, 0); T.q0, T.q1 = voz.fala_t(tp, 1)
    T.t_sai_gancho = T.q0 - 0.08                                          # corte: gancho sai, a moto do quiz entra
    T.t_od0, T.t_od1 = pt("com", 1) - 0.1, pt("km", 1) + 0.25            # hodômetro gira até 15.000
    T.t_q, T.t_q2 = pt("O que", 1) - 0.06, pt("ter", 1) - 0.04           # pergunta, linha a linha
    T.t_op = [pt("trocado", 1), pt("trocado", 1) + 0.3, pt("trocado", 1) + 0.6]
    T.t_pausa = max(pt("Pausa", 1), T.t_op[2] + 0.15)
    T.c0, T.c1 = voz.fala_t(tp, 2); T.n = [pt("3", 2), pt("2", 2), pt("1", 2)]; T.t_buz = T.c1 + 0.08
    T.t_rel0, T.t_rel1 = max(T.n[0] - 0.2, T.t_pausa + 0.6), T.t_buz + 0.45
    T.tA_cit, T.tA_off = pt("a", 3, 1), pt("sua", 3)
    T.tB_cit, T.tB_off = pt("B", 3), pt("Faltou", 3)
    T.r0, T.r1 = voz.fala_t(tp, 4)
    T.t_m = T.r0 + 0.2                                                    # a C sobe e vira cabeçalho já em "A resposta certa"
    T.t_it = [T.t_m + 0.34, T.t_m + 0.34, T.t_m + 0.55]                   # óleo e vela juntos; o filtro logo depois (≥ 2,2 s de tela)
    T.p0, T.p1 = voz.fala_t(tp, 5); T.tp0 = max(pt("MinhaMoto", 5), T.t_it[2] + 2.4)   # celular entra
    T.t_zA = max(pt("monta", 5), T.tp0 + 0.8)
    T.t_modelo, T.t_km = pt("modelo", 5), pt("km", 5)
    T.t_zB = pt("avisa", 5) - 0.42                                        # o zoom chega antes do toque
    T.t_toque = pt("avisa", 5) + 0.02; T.t_troca = T.t_toque + 0.16
    T.k0 = voz.fala_t(tp, 6)[0]                                           # "Comenta a letra que você chutou" (no telão)
    T.t_cta = pt("baixa", 6) - 0.1                                        # mm.cta entra em "E baixa o app…"
    T.dur = round(max(tp["dur"], T.t_cta + mm.CTA_DUR + 0.1, voz.fala_t(tp, 6)[1] + 1.0), 2)
    pal = tp["palavras"]
    T.leg_gancho = _blocos([p for p in pal if p["fala"] == 0], (1, 4, 4) if g == "G1" else (3, 4))
    T.leg_app = _blocos([p for p in pal if p["fala"] == 5], (3, 2, 3, 3, 2, 3))
    T.leg_tam_g, T.leg_tam_a = _corpo_legenda(T.leg_gancho), _corpo_legenda(T.leg_app)
    ordem = [0, T.t_sai_gancho, T.t_od0, T.t_q, T.t_q2, T.t_op[0], T.t_op[2], T.t_pausa, T.t_rel0, T.n[0], T.t_buz, T.tA_cit, T.tA_off,
             T.tB_cit, T.tB_off, T.r0, T.t_m, T.t_it[0], T.t_it[1], T.t_it[2], T.tp0, T.t_zA, T.t_modelo, T.t_km, T.t_zB + 0.3, T.t_toque,
             T.t_troca, T.k0, T.t_cta, T.dur]
    assert all(a <= b for a, b in zip(ordem, ordem[1:])), ordem
    return T

T = None


# ---------- o telão, fase a fase ----------
def lamp_forcas(t, n, passo=3, vel=7.0):
    """Lâmpadas correndo; piscam todas juntas nos aplausos, no tique e na buzina."""
    festa = (T.g == "G1" and t < 1.8) or (T.r0 <= t < T.r0 + 1.7)
    tiq = any(0 <= t - x < 0.13 for x in T.n)
    buz = T.t_buz <= t < T.t_buz + 0.55
    if tiq: return [1.0] * n
    if buz: return [1.0 if int(t * 14) % 2 == 0 else 0.0] * n
    if festa: return [1.0 if (i + int(t * 7)) % 2 == 0 else 0.4 for i in range(n)]
    f = int(t * vel)
    return [1.0 if (i - f) % passo == 0 else (0.5 if (i - f) % passo == 1 else 0.0) for i in range(n)]

def pecas_abc(img, t, t0, cy, ordem=(2, 0, 1), vel=0.36):
    """A, B, C em peças grandes; uma acende de cada vez (começa pela C)."""
    dt = t - t0; vez = ordem[int(dt / vel) % 3]
    for i, (l, x) in enumerate(zip("ABC", (286, 540, 794))):
        p = prog(dt, 0.05 * i, 0.3); k = (1 + 0.06 * (1 - ease(p))) * (1.07 if i == vez else 1.0); dy = -14 * abs(math.sin(dt * 3.3 + i * 0.9))
        if i == vez: mm.brilho(img, x, cy + dy, 240, AZUL_CLARO, 0.62)
        cola_centro(img, peca_letra(l, 214, "normal"), x, cy + dy, 1.0, k, graus=3 * math.sin(dt * 2.7 + i * 2))

def tela_gancho_g1(img, t):
    """A, B, C + interrogação: o elemento mais forte, aceso desde o 1º quadro (a legenda falada fica no alto do telão)."""
    g = glifo("?", 800, 230, BRANCO); cola_centro(img, g, CX, 716 - 6 * math.sin(t * 4.2), 1.0, 1 + 0.1 * (1 - ease(prog(t, 0, 0.35))), graus=7 * math.sin(t * 2.3))
    pecas_abc(img, t, 0.0, 990)

def tela_gancho_g2(img, t):
    fim = T.t_sai_gancho; cronometro(img, CX, 900, 258, 3.0 * (1 - t / fim), 3.0)

def tela_moto(img, t):
    """'Uma CG 160 com 15 mil km': modelo + hodômetro girando até 15.000. Quando a pergunta entra no alto, o bloco desce
    e encolhe (telão nunca vazio); sai um instante antes de a opção A entrar (nada por cima de nada)."""
    sai = prog(t, T.t_op[0] - 0.2, 0.16)
    if t < T.t_sai_gancho or sai >= 1: return
    desce = ease_io(prog(t, T.t_q - 0.3, 0.3)); p = prog(t, T.t_sai_gancho, 0.4)
    k = (0.8 + 0.2 * ease(p)) * (1 - 0.2 * desce) * (1 - 0.12 * sai); a = 1 - sai
    cola_centro(img, glifo("CG 160", 800, 150, BRANCO), CX, lerp(760, 880, desce) + sai * 30, a, k)
    v = 15000 * ease_io(prog(t, T.t_od0, T.t_od1 - T.t_od0))
    cola_centro(img, hodometro(v), CX, lerp(1000, 1080, desce) + sai * 30, a, k)

def bloco_pergunta(img, t):
    sai = prog(t, T.t_m, 0.14)
    if sai >= 1: return
    a = 1 - sai; dy = -22 * sai
    for s, y, t0, peso, tam, cor in (("Uma CG 160 com 15 mil km.", 438, T.t_op[0], 600, 34, (150, 200, 255)),
                                     ("O que já devia", 484, T.t_q, 700, 52, BRANCO), ("ter sido trocado?", 546, T.t_q2, 700, 52, BRANCO)):
        e = ease(prog(t, t0, 0.22))
        if e > 0: texto(img, s, CX, y + (1 - e) * 16 + dy, peso, tam, cor, a * e, sombra=False)

def recado(img, s, t, t0, t1, icone=None, tam=52):
    """Recado grande na faixa do telão (a fala, em branco). Entra deslizando; sai em corte quando o próximo chega."""
    if not (t0 <= t < t1): return
    e = ease(prog(t, t0, 0.2)); tam = corpo_que_cabe([s], 700, tam, 660); wt = larg(s, 700, tam); wi = (icone.width + 20) if icone else 0
    x = CX - (wt + wi) / 2; y = FAIXA_Y - (tam * 1.5 + 8) / 2 + (1 - e) * 22
    if icone: cola(img, icone, x, FAIXA_Y - icone.height / 2 + (1 - e) * 22, e)
    texto(img, s, x + wi, y, 700, tam, BRANCO, e, ancora="l", sombra=False)

@functools.lru_cache(maxsize=1)
def _pausa_icone():
    return aa(52, 52, lambda d, S: (d.rounded_rectangle((9 * S, 6 * S, 21 * S, 46 * S), 5 * S, fill=LIMAO + (255,)),
                                    d.rounded_rectangle((31 * S, 6 * S, 43 * S, 46 * S), 5 * S, fill=LIMAO + (255,))))

def telao(img, t):
    base, pad = telao_base(t < T.t_cta); img.alpha_composite(base, (TE[0] - pad, TE[1] - pad))
    # 1) gancho (corte seco pra moto do quiz)
    if t < T.t_sai_gancho: (tela_gancho_g1 if T.g == "G1" else tela_gancho_g2)(img, t)
    # 2) a moto do quiz
    tela_moto(img, t)
    # 3) pergunta no alto
    bloco_pergunta(img, t)
    # 4) faixa de recado: pausa → contagem → veredictos (um de cada vez, em corte)
    recado(img, "Pausa o vídeo e escolhe", t, T.t_pausa, T.t_rel0, _pausa_icone())
    if T.t_rel0 <= t < T.t_rel1:
        kk = 0.7 + 0.3 * ease(prog(t, T.t_rel0, 0.2))
        if t < T.t_buz:
            i = max(0, sum(1 for x in T.n if t >= x) - 1); fr = clamp(1 - (t - T.n[0]) / max(0.01, T.t_buz - T.n[0]))
            relogio(img, CX, FAIXA_Y, 76, 3 - i, fr, (t - T.n[i]) / 0.28, 1.0, kk)
        else:                                                             # buzina: o 1 treme e some (não existe "0" falado)
            q = (t - T.t_buz) / (T.t_rel1 - T.t_buz); tr = 10 * math.sin((t - T.t_buz) * 70) * (1 - q)
            relogio(img, CX + tr, FAIXA_Y, 76, 1, 0.0, 1.0, 1.0, 1 - 0.5 * ease_io(clamp((q - 0.6) / 0.4)))
    recado(img, VEREDITO["A"], t, T.tA_off, T.tB_cit, xis(60))
    recado(img, VEREDITO["B"], t, T.tB_off, T.r0, xis(60))
    # 5) opções
    a_fim = 1.0 if t < T.tp0 - 0.05 else 0.0                              # corte: o telão esvazia quando o celular entra
    foco = "A" if T.tA_cit <= t < T.tA_off + 0.25 else "B" if T.tB_cit <= t < T.tB_off + 0.25 else None
    for i, l in enumerate("ABC"):
        p = prog(t, T.t_op[i], 0.4)
        if p <= 0 or a_fim <= 0: continue
        cy = LIN_Y[i] + LIN_H / 2 + (1 - ease(p)) * 26; k = 0.95 + 0.05 * ease(p); al = clamp(p * 4); dx = 0.0; estado = "normal"
        if l in "AB":
            cit, off = (T.tA_cit, T.tA_off) if l == "A" else (T.tB_cit, T.tB_off)
            sai = prog(t, T.t_m, 0.16)
            if sai >= 1: continue
            if t >= off: estado = "apagada"                               # corte seco (mesmo texto no mesmo lugar, só apaga)
            if cit <= t < off: k *= 1 + 0.03 * math.sin(clamp((t - cit) / 0.4) * math.pi) + 0.01 * math.sin((t - cit) * 9)
            if 0 <= t - off < 0.3: dx = 8 * math.sin((t - off) * 60) * (1 - (t - off) / 0.3)
            al *= 1 - sai; k *= 1 - 0.06 * sai
            if foco and foco != l and estado == "normal": al *= 0.62
        else:
            if foco: al *= 0.62
            if t >= T.r0:
                estado = "certa"; q = prog(t, T.r0, 0.4); k *= 1 + 0.035 * math.sin(q * math.pi)
                sob = ease_io(prog(t, T.t_m + 0.08, 0.26)); cy = lerp(cy, TOPO_C + LIN_H / 2, sob)
                mm.brilho(img, CX, cy, 420, AZUL_CLARO, (0.34 + 0.12 * math.sin(t * 5)) * clamp((t - T.r0) / 0.15))
            elif t > T.tB_off + 0.5: k *= 1 + 0.01 * math.sin((t - T.tB_off) * 8)       # suspense: só sobrou a C
        cola_centro(img, linha_opcao(l, estado), CX + dx, cy, al, k)
    # 6) os três itens da resposta, um a um (nomes grandes)
    for i in range(3):
        p = prog(t, T.t_it[i], 0.4)
        if p <= 0 or a_fim <= 0: continue
        k = 0.95 + 0.05 * ease(p)
        if i == 2: k *= 1 + 0.012 * math.sin(max(0, t - T.t_it[2] - 0.4) * 6)
        cola_centro(img, item_telao(i), CX, ITEM_Y[i] + ITEM_H[i] / 2 + (1 - ease(p)) * 26, clamp(p * 4), k)
    # 7) "Comenta a letra que você chutou": a fala do CTA vira texto de cena no telão, com as letras
    if T.k0 <= t < T.t_cta:                                               # sai em corte quando o CTA entra
        for s, y, t0 in (("Comenta a letra", 452, T.k0), ("que você chutou", 532, T.k0 + 0.18)):
            e = ease(prog(t, t0, 0.22))
            if e > 0: texto(img, s, CX, y + (1 - e) * 18, 700, 64, BRANCO, e, "letra", LIMAO, sombra=False)
        pecas_abc(img, t, T.k0 + 0.1, 900, ordem=(0, 1, 2), vel=0.3)
    img.alpha_composite(telao_vidro(), (TI[0], TI[1]))
    acende(img, LAMP_TELAO, lamp_forcas(t, len(LAMP_TELAO)), 26)
    acende(img, LAMP_RIBALTA, lamp_forcas(t + 0.3, len(LAMP_RIBALTA), 2, 4.0), 18)


# ---------- placar (embaixo do telão): luzes A B C e relógio ----------
@functools.lru_cache(maxsize=1)
def placar_base():
    w, h = PLACAR[2] - PLACAR[0], PLACAR[3] - PLACAR[1]
    return grad_ret(w, h, 30, (8, 24, 56), (4, 14, 36), borda=(52, 100, 182), esp=2)

@functools.lru_cache(maxsize=None)
def placar_luz(letra, estado):
    c, ct = {"neutra": ((22, 80, 176), BRANCO), "apagada": (ALERTA, BRANCO), "certa": (LIMAO, NAVY), "espera": ((16, 40, 84), (120, 140, 176))}[estado]
    lay = aa(40, 40, lambda d, S: d.ellipse((0, 0, 40 * S - 1, 40 * S - 1), fill=tuple(c) + (255,), outline=(4, 14, 36, 255), width=2 * S))
    g = glifo(letra, 800, 22, ct); lay.alpha_composite(g, ((40 - g.width) // 2, (40 - g.height) // 2)); return lay

@functools.lru_cache(maxsize=1)
def _tracos():
    return aa(74, 8, lambda d, S: [d.rounded_rectangle((j * 26 * S, 0, (j * 26 + 20) * S, 7 * S), 3 * S, fill=(110, 134, 176, 255)) for j in range(3)] and None)

def placar(img, t):
    x0, y0, x1, y1 = PLACAR; cy = (y0 + y1) / 2; cola(img, placar_base(), x0, y0)
    for i, l in enumerate("ABC"):
        if t < T.t_op[i] or t >= T.t_cta: e = "espera"
        elif l == "A" and t >= T.tA_off: e = "apagada"
        elif l == "B" and t >= T.tB_off: e = "apagada"
        elif l == "C" and t >= T.r0: e = "certa"
        else: e = "neutra"
        k = 1.0
        for x in (T.t_op[i], T.tA_off if l == "A" else T.tB_off if l == "B" else T.r0):
            if 0 <= t - x < 0.3: k = 1 + 0.35 * math.sin((t - x) / 0.3 * math.pi)
        cola_centro(img, placar_luz(l, e), x0 + 44 + i * 48, cy, 1.0, k)
    if T.g == "G2" and t < T.t_sai_gancho: seg = min(3, int(3.0 * (1 - t / T.t_sai_gancho)) + 1)
    elif t < T.n[0]: seg = 3
    elif t < T.t_buz: seg = 3 - max(0, sum(1 for x in T.n if t >= x) - 1)
    else: seg = None
    if seg: cola_centro(img, glifo(f"0:0{seg}", 700, 32, BRANCO), x1 - 70, cy)
    else: cola_centro(img, _tracos(), x1 - 70, cy)
    mx = (x0 + 176 + x1 - 128) / 2
    for j in range(9):                                                    # pontinhos correndo (placar vivo)
        f = (int(t * 6) - j) % 9; mm.disco(img, mx - 120 + j * 30, cy, 5, AZUL_CLARO, 0.9 if f == 0 else 0.45 if f == 1 else 0.16)


# ---------- confete discreto nos tons da marca ----------
def confete(img, t):
    dt = t - T.r0
    if not (0 <= dt < 2.3): return
    rng = np.random.default_rng(21); d = ImageDraw.Draw(img, "RGBA"); cores = (AZUL_CLARO, BRANCO, AZUL, AZUL_CLARO, LIMAO)
    a = int(255 * clamp((2.3 - dt) / 0.6))
    for i in range(40):
        x0 = rng.uniform(20, 90) if i % 2 else rng.uniform(990, 1060)      # pelas laterais, fora do telão
        v = rng.uniform(360, 640); ph = rng.uniform(0, 6.28); w = rng.uniform(8, 15); atr = rng.uniform(0, 0.35)
        tt = dt - atr
        if tt < 0: continue
        x = x0 + 22 * math.sin(tt * 3 + ph); y = 260 + v * tt + 60 * tt * tt; ang = ph + tt * 6; c = cores[i % 5]
        dx, dy = math.cos(ang) * w, math.sin(ang) * w; ex, ey = -math.sin(ang) * w * 0.42 * math.cos(tt * 9 + ph), math.cos(ang) * w * 0.42
        d.polygon([(x - dx - ex, y - dy - ey), (x + dx - ex, y + dy - ey), (x + dx + ex, y + dy + ey), (x - dx + ex, y - dy + ey)], fill=c + (a,))


# ---------- palco inteiro ----------
def palmas_forca(t):
    f = 0.0
    if T.g == "G1": f = max(f, 1 - ease_io(prog(t, 1.5, 0.45)))
    f = max(f, ease(prog(t, T.r0 + 0.05, 0.25)) * (1 - ease_io(prog(t, T.r0 + 1.5, 0.45))))
    f = max(f, ease(prog(t, T.k0 + 0.1, 0.25)) * (1 - ease_io(prog(t, T.t_cta - 0.2, 0.3))) * 0.8)
    return f

def palco(t):
    img = fundo().copy()
    for x in REFLETORES: mm.brilho(img, x, 207, 58, QUENTE, 0.95); mm.disco(img, x, 205, 9, (255, 248, 230), 0.95)
    telao(img, t); placar(img, t)
    poe_plateia(img, t, palmas_forca(t))
    confete(img, t)
    forca = 1 + 0.5 * max(0, 1 - abs(t - T.r0 - 0.15) / 0.5) + (0.45 * max(0, 1 - t / 0.5) if T.g == "G1" else 0)
    img = luzes(img, t, forca)
    if 0 <= t - T.t_buz < 0.25: img.alpha_composite(novo((255, 240, 214, int(60 * (1 - (t - T.t_buz) / 0.25)))))
    return img


# ---------- celular com a tela real ----------
def _tela_sem_abas(nome):
    """Página de rolagem/ (sem a ilha de abas por cima do conteúdo), parada no topo, com o topo da captura (ERROS 15 e 16)."""
    im = mm._rolagem(nome).crop((0, 0, mm.TELA_W, mm.TELA_H)); im.paste(mm._tela(nome).crop((0, 0, mm.TELA_W, mm.CAB_H)), (0, 0)); return im

@functools.lru_cache(maxsize=4)
def cel(nome):
    return mm.celular(_tela_sem_abas(nome) if nome == "03-manutencao" else mm.tela(nome), PH_BIG)

@functools.lru_cache(maxsize=1)
def cel_entrada(): return mm.celular(_tela_sem_abas("03-manutencao"), PH_W)

@functools.lru_cache(maxsize=1)
def cel_sombra():
    """Mesma sombra do mm.poe_celular (desfoque 34, força 0,6, 26 px abaixo) na escala da camada grande."""
    f = PH_BIG / PH_W; return mm.sombra_de(cel("03-manutencao"), int(34 * f), 0.6, int(26 * f))

_B = int(PH_BIG * 0.026); _TW = PH_BIG - 2 * _B
def tela_xy(sx, sy, z):
    """Ponto da captura (px da tela 1179×2556) → quadro, com o celular preso pelo topo em PH_TOP e zoom z."""
    k = PH_W * z / PH_BIG; s = _TW / mm.TELA_W
    return CX - PH_BIG * k / 2 + (_B + sx * s) * k, PH_TOP + (_B + sy * s) * k

def anel_tela(img, caixa, z, t0, t1, t):
    """Anel em volta de um trecho da tela real, desenhado por fora (não altera o print)."""
    if not (t0 <= t < t1): return
    a = ease(prog(t, t0, 0.2))
    x0, y0 = tela_xy(caixa[0], caixa[1], z); x1, y1 = tela_xy(caixa[2], caixa[3], z)
    e = (1 - ease(prog(t, t0, 0.3))) * 14; x0, y0, x1, y1 = x0 - e, y0 - e, x1 + e, y1 + e
    w, h = int(x1 - x0), int(y1 - y0); cola(img, anel(w, h, min(h // 2, 26), LIMAO, 5), x0, y0, a)

@functools.lru_cache(maxsize=1)
def seta():
    """Seta limão apontando pra esquerda (pro texto da tela), com contorno escuro."""
    return aa(50, 34, lambda d, S: d.polygon([(2 * S, 17 * S), (24 * S, 2 * S), (24 * S, 11 * S), (48 * S, 11 * S), (48 * S, 23 * S), (24 * S, 23 * S), (24 * S, 32 * S)],
                                             fill=LIMAO + (255,), outline=(6, 18, 42, 255), width=S), 3)

Z_A, Z_B = 1.38, 2.1
ABAS_Y = 2180                       # topo da ilha de abas na captura estática (tela 32)
def zoom_celular(t):
    return 1 + (Z_A - 1) * ease_io(prog(t, T.t_zA, 0.7)) + (Z_B - Z_A) * ease_io(prog(t, T.t_zB, 0.42))

def cena_celular(img, t):
    te = t - T.tp0
    if te < 0: return
    sai = ease_io(prog(t, T.k0 - 0.32, 0.26))
    if sai >= 0.999: return
    z = zoom_celular(t); k = PH_W * z / PH_BIG
    tela32 = t >= T.t_troca                                               # corte seco no toque (sem fantasma)
    if tela32: assert tela_xy(0, ABAS_Y, z)[1] > H, "a ilha de abas da tela 32 entraria em quadro"
    lay = cel("32-chegando-a-hora") if tela32 else cel("03-manutencao")
    e = mm.entrada_celular(te); hh = lay.height * k; cy = PH_TOP + hh / 2 + e["dy"] + sai * 260; al = e["alpha"] * (1 - sai)
    if e["ang_y"] >= 0.3:
        mm.poe_celular(img, cel_entrada(), CX, cy, al, e["k"], e["ang_y"])
    else:
        kk = k * e["k"]; sh, pad, dy = cel_sombra(); w, h = lay.width * kk, lay.height * kk
        shp = sh.resize((max(1, int(sh.width * kk)), max(1, int(sh.height * kk))), Image.BILINEAR)
        cola(img, shp, CX - w / 2 - pad * kk, cy - h / 2 - pad * kk + dy * kk, al)
        cola_centro(img, lay, CX, cy, al, kk)
    if sai > 0.01: return
    # "seu modelo" e "seu km": seta limão ao lado do texto (nasce no tamanho final, só aparece e desliza de uma linha pra outra).
    # Um anel não cabe: entre "Manutenção", o modelo e a pílula do km sobram só 12–14 px, e ele encostaria nos vizinhos.
    if T.t_modelo <= t < T.t_zB + 0.1:
        q = ease_io(prog(t, T.t_km - 0.12, 0.24)); a = ease(prog(t, T.t_modelo, 0.18)) * (1 - prog(t, T.t_zB - 0.05, 0.15))
        x0, y0 = tela_xy(501 + 34, 548, z); x1, y1 = tela_xy(357 + 34, 606, z)   # 34 px da captura = 16 px de folga no quadro
        assert x0 - tela_xy(501, 548, z)[0] >= 14 and x1 - tela_xy(357, 606, z)[0] >= 14
        cola(img, seta(), lerp(x0, x1, q) + 3 + 3 * math.sin(t * 7), lerp(y0, y1, q) - seta().height / 2, a)
    x, y = tela_xy(606, 1247, z); mm.toque(img, x, y, t - T.t_toque)       # toca na ampulheta "chegando a hora"


# ---------- quadro ----------
def desfoca(img, kb):
    """Desfoque progressivo (sem imagem dupla): reduz e amplia."""
    f = 1 + 7 * kb; p = img.resize((max(1, int(W / f)), max(1, int(H / f))), Image.BILINEAR)
    if kb > 0.3: p = p.filter(ImageFilter.GaussianBlur(1.6 * kb))
    return p.resize((W, H), Image.BICUBIC)

def desenha(t):
    k_app = ease_io(prog(t, T.tp0, 0.35)) * (1 - ease_io(prog(t, T.k0 - 0.32, 0.3))); k_cta = ease_io(prog(t, T.t_cta - 0.1, 0.35))
    kb = max(k_app, k_cta)
    img = palco(t)
    if kb > 0.02:
        img = desfoca(img, kb); img.alpha_composite(novo((1, 6, 18, int(118 * kb + 80 * k_cta))))
    if T.tp0 <= t < T.k0 - 0.04: cena_celular(img, t)
    if t >= T.t_cta: mm.cta(img, t - T.t_cta, oferta=True, fundo=False)
    # legenda falada: só quando o telão não está com texto (gancho e prova com o app)
    if t < T.t_sai_gancho:
        mm.legenda(img, t, T.leg_gancho, y=LEG_Y, tam=T.leg_tam_g, destaque="moto" if T.g == "G1" else "3|segundos")
    elif T.tp0 <= t < T.k0 - 0.3:
        mm.legenda(img, t, T.leg_app, y=LEG_Y, tam=T.leg_tam_a, destaque="plano|antes|vencer")
    return img


# ---------- som ----------
def audio(saida):
    ev = []
    if T.g == "G1": ev += [(0.0, "clique", -3), (0.0, "grave", -8), (0.05, "palmas", -6)]
    else: ev += [(0.0, "clique", -4)] + [(float(x), "tique", -6) for x in np.arange(0.0, T.t_sai_gancho - 0.1, 0.5)]
    ev += [(T.t_sai_gancho, "whoosh", -10), (T.t_od1 - 0.1, "clique", -8), (T.t_q - 0.2, "whoosh", -13)]
    ev += [(x, "pop", -5) for x in T.t_op] + [(T.t_pausa, "bip", -10)]
    ev += [(x, "tique", -1) for x in T.n] + [(T.t_buz, "buzina", -4)]
    ev += [(T.tA_off, "whoosh_desce", -7), (T.tB_off, "whoosh_desce", -7)]
    ev += [(T.r0, "acerto", -2), (T.r0 + 0.12, "palmas", -8), (T.t_m, "whoosh", -13)] + [(T.t_it[0], "pop", -7)] + [(T.t_it[2], "pop", -4)]
    ev += [(T.tp0, "whoosh", -9), (T.t_toque, "clique", -5), (T.t_troca + 0.05, "notificacao", -4)]
    ev += [(T.k0, "pop", -6), (T.k0 + 0.1, "palmas", -11), (T.t_cta - 0.12, "whoosh", -9), (T.t_cta + 1.95, "clique", -5)]
    tr = som.trilha(T.dur, estilo="auditorio", calmo=[(T.tp0, T.k0)], sem_batida=[(T.t_rel0, T.t_buz + 0.45)],
                    impactos=[T.r0], subidas=[(T.t_rel0 - 0.3, T.t_buz)])
    return som.mixar(saida, T.dur, voz=T.tp.get("audio"), trilha_=tr, sfx=ev)


def momentos():
    """Quadros-chave pra revisão: (rótulo, tempo)."""
    return [("1o quadro", 0.0), ("gancho", T.h0 + 1.5), ("moto do quiz", T.t_od1 + 0.2), ("pergunta", T.t_q2 + 0.3), ("pausa", T.t_pausa + 0.6),
            ("contagem", T.n[1] + 0.1), ("buzina", T.t_buz + 0.1), ("A apagada", T.tA_off + 0.6), ("B apagada", T.tB_off + 0.6), ("C certa", T.r0 + 0.2),
            ("C sobe", T.t_m + 0.3), ("itens", T.t_it[2] + 0.8), ("celular entra", T.tp0 + 0.3), ("celular inteiro", T.tp0 + 0.78), ("app plano", T.t_km + 0.25),
            ("app avisa", T.t_troca + 0.6), ("comenta", T.k0 + 1.2), ("cta entra", T.t_cta + 0.2), ("cta", T.t_cta + 3.2)]


def main():
    global T
    g = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("G1", "G2") else "G1"
    T = linha_do_tempo(g)
    base = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    if "--quadros" in sys.argv:
        pasta = os.path.join(TMP, g); os.makedirs(pasta, exist_ok=True)
        for f in os.listdir(pasta):
            if f.endswith(".png"): os.remove(os.path.join(pasta, f))
        import time
        for i, (rot, t) in enumerate(momentos()):
            t0 = time.time(); im = desenha(t); dt = time.time() - t0
            p = os.path.join(pasta, f"{i:02d}_{t:05.2f}_{rot.replace(' ', '-')}.png"); im.convert("RGB").save(p); print(f"{p}  ({dt:.2f} s)")
        return
    os.makedirs(voz.PECAS, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    wav = audio(os.path.join(TMP, f"audio-{g}.wav"))
    mm.render(base + ".mp4", T.dur, desenha, audio=wav)
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3, colunas=10)
    chave = [("1º quadro", 0.0), ("gancho", T.h0 + 1.5), ("quiz", T.t_pausa + 0.6), ("celular inteiro", T.tp0 + 0.78), ("app: plano", T.t_km + 0.25),
             ("app: avisa", T.t_troca + 0.6), ("comenta", T.k0 + 1.2), ("CTA", T.t_cta + 3.2)]
    mm.folha_recortes([desenha(t) for _, t in chave], base + " - recortes.jpg", rotulos=[r for r, _ in chave])
    print(f"{base}.mp4  {T.dur:.2f} s  ({'voz real' if T.tp['real'] else 'tempo estimado, sem voz'})")


if __name__ == "__main__":
    main()
