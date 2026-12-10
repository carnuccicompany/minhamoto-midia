#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 5 · "Quiz do MinhaMoto" (Reels/TikTok orgânico, molde de SÉRIE) · auditório 2D feito do zero.

    python estilo_5.py G1            -> pecas/ESTILOS-MM-Leo/R1-5 - Quiz do km - G1.mp4 (+ folha.jpg e recortes.jpg)
    python estilo_5.py G2
    python estilo_5.py G1 --quadros  -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/estilo_5/G1/)

COMO FAZER UM EPISÓDIO NOVO (série de 20 a 30 quizzes)
  1. Escreva as 7 falas no voz.py (mesma estrutura: 0 gancho "Quiz do MinhaMoto! Valendo: …", 1 moto + pergunta + "Pausa o
     vídeo e escolhe", 2 "3… 2… 1…", 3 vereditos das duas erradas, 4 "A resposta certa…", 5 o app, 6 CTA) e gere a voz.
  2. Troque SÓ o bloco EP logo abaixo (número, moto/km, pergunta, opções, letra certa, vereditos, itens da resposta, linha de
     explicação, telas do app e as palavras da fala que disparam cada entrada). Confira os fatos no plano de manutenção do app.
  3. Rode `--quadros`, depois o render. Os asserts travam se a legenda não bater com a fala, se texto vazar da área etc.

Cenário: placa fixa "Quiz do MinhaMoto" (logo MM + "#1") no alto, telão com moldura de lâmpadas (a pergunta e as opções),
painel do programa à esquerda (luzes A B C e relógio da contagem), apresentador de capacete à direita (sem rosto, sem pele),
refletores varrendo, plateia de costas. O app aparece só como tela REAL dentro do celular do mm.py.
Regra de texto: um texto por vez. Quando o telão carrega a fala (pergunta, pausa, vereditos, "Comenta a letra"), a legenda
falada sai; a legenda volta no gancho e na prova com o app. "MinhaMoto" sempre em azul claro; limão nas palavras-chave.
"""
import os, sys, math, re, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import mm, voz, som
from mm import (W, H, FPS, AZUL, AZUL_ESC, AZUL_CLARO, NAVY, NAVY2, PRETO, LIMAO, BRANCO, ALERTA,
                clamp, ease, ease_io, mola, lerp, prog, novo, cola, cola_centro, texto, larg, fonte)

N = 5
NOME = voz.ROTEIROS[N]["nome"]

# =====================================================================================================================
# EPISÓDIO: o único bloco que muda de um quiz para o outro.
# "gatilho" = palavra (ou trecho) da fala que dispara a entrada na tela; (trecho, ocorrência) quando a palavra se repete.
# =====================================================================================================================
EP = dict(
    numero=1,                                                     # selo "#1" ao lado do título do programa
    # fala 0 (gancho): palavras que viram o título da abertura e o carimbo; o resto vira legenda (blocos à mão, "|")
    abertura="Quiz do MinhaMoto!", carimbo="Valendo:",
    legenda_gancho="se você acertar essa,|você entende de moto.", destaque_gancho="moto",
    # fala 1: moto do quiz, hodômetro e pergunta
    moto="CG 160", km=15000, gat_km=("com", "km"),
    contexto="Uma CG 160 com 15 mil km.",                         # linha pequena acima da pergunta
    pergunta=("O que já devia", "ter sido trocado?"), gat_pergunta=("O que", "ter"),
    gat_opcoes="trocado",                                         # A, B e C entram a partir desta palavra
    pausa="Pausa o vídeo e escolhe", gat_pausa="Pausa",
    # opções (cada item da lista = uma linha no telão; as três saem no mesmo corpo)
    opcoes=dict(A=["Só o óleo"], B=["Óleo e vela"], C=["Óleo, vela", "e filtro de combustível"]),
    certa="C",
    # fala 3: as duas erradas, na ordem em que são faladas: letra, gatilho da citação, gatilho do veredito, texto, reação
    # do apresentador ("nao" = balança a cabeça; "quase" = gesto de quase)
    vereditos=[("A", ("a", 1), ("sua", 0), "Sua moto agradece pouco", "nao"),
               ("B", ("B", 0), ("Faltou", 0), "Faltou coisa", "quase")],
    # fala 4: o que a resposta certa tem, item a item; o destaque leva o selo e a linha de explicação
    itens=("Óleo do motor", "Vela de ignição", "Filtro de combustível"), item_destaque=2,
    selo_destaque="Quase ninguém lembra", gat_selo="quase",
    explicacao="Troca aos 12.000 km",                             # conferido no plano da CG 160 dentro do app
    # fala 5: prova com o app (telas oficiais 1.0.2). Pontos em px da captura 1179×2556.
    tela_plano="03-manutencao", tela_aviso="32-chegando-a-hora",
    ponto_modelo=(501, 548),                                      # fim de "CG 160 Titan · 2022" (seta em "modelo")
    ponto_toque=(606, 1247),                                      # ampulheta "chegando a hora" (toque em "km")
    caixa_aviso=(248, 762, 932, 1186),                            # balão "Chegando a hora" (anel por fora em "avisa")
    gat_app=dict(modelo="modelo", toque="km", anel="avisa"),
    legenda_app="O MinhaMoto|monta esse plano|pro seu modelo|e seu km,|e avisa|antes de vencer.",
    destaque_app="plano|antes|vencer",
    # fala 6: a 1ª frase vai pro telão; o CTA (mm.cta) entra no gatilho
    comenta=("Comenta a letra", "que você chutou"), destaque_comenta="letra", gat_cta="baixa",
)
# =====================================================================================================================

TMP = os.path.normpath(os.path.join(mm.AGENCIA, "..", "..", "_tmp", "estilo_5"))
QUENTE = (255, 214, 150)            # luz dos refletores e das lâmpadas
GELO = (176, 208, 250)              # texto de apoio no telão
CONT = (6, 18, 42)                  # contorno dos desenhos
MARCA = "minhamoto"

# ---------- geometria do palco (tudo que importa entre y 300–1500, x 90–990; o quiz inteiro em y 432–1500 = vive no 1:1) ----------
CX = W // 2
PLACA = (150, 306, 930, 414)        # placa do programa (some no 1:1, aceito)
TE = (96, 432, 984, 1088)           # telão: moldura
TI = (120, 456, 960, 1064)          # telão: tela
LEG_Y = 474                         # legenda no gancho (no alto do telão) e no app (acima do celular)
LIN_X0, LIN_W, LIN_H = 160, 760, 108
LIN_Y = (628, 744, 860)             # topo de cada opção
TOPO_C = 486                        # topo da certa quando vira cabeçalho da resposta
FAIXA_Y = 1016                      # faixa de recado do telão (pausa, vereditos)
PAINEL = (128, 1170, 600, 1446)     # painel do programa (luzes A B C + relógio)
PAREDE, PISO = 1300, 1500           # fundo do palco / borda da frente
AP_X, AP_Y, AP_X_APP = 786, 1492, 826
AP_ESC = 1.08                       # escala do boneco no quadro (pés em AP_Y; AP_X_APP = ao lado do celular)
REFLETORES = (120, 215, 445, 635, 865, 960)
PH_W, PH_TOP, PH_BIG, PH_CX0 = 440, 566, 924, 385


# ---------- ajudas de desenho ----------
def aa(w, h, fn, S=2):
    """Desenha em S× e reduz (sem serrilhado). fn(draw, S)."""
    lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); fn(ImageDraw.Draw(lay), S)
    return lay.resize((w, h), Image.LANCZOS)

def grad_ret(w, h, r, c1, c2, borda=None, esp=0, S=2):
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
    return aa(tam, tam, lambda d, S: (d.ellipse((0, 0, tam * S - 1, tam * S - 1), fill=ALERTA + (255,), outline=CONT + (255,), width=4 * S),
                                      d.line((tam * 0.33 * S, tam * 0.33 * S, tam * 0.67 * S, tam * 0.67 * S), fill=BRANCO + (255,), width=int(tam * 0.1 * S)),
                                      d.line((tam * 0.67 * S, tam * 0.33 * S, tam * 0.33 * S, tam * 0.67 * S), fill=BRANCO + (255,), width=int(tam * 0.1 * S))))

@functools.lru_cache(maxsize=8)
def simbolo(larg_px):
    im = Image.open(os.path.join(mm.ASSETS, "simbolo-branco.png")).convert("RGBA")
    return im.resize((larg_px, int(im.height * larg_px / im.width)), Image.LANCZOS)

def _limpa(w): return re.sub(r"[^\wÀ-ÿ]", "", w).lower()
_IGUAIS = {"pause": "pausa", "baixe": "baixa"}          # o whisper ouviu assim; a legenda segue o texto do voz.py
def _mesma(a, b): a, b = _limpa(a), _limpa(b); return _IGUAIS.get(a, a) == _IGUAIS.get(b, b)


# ---------- cenário fixo (uma vez, em cache) ----------
def _perimetro(x0, y0, x1, y1, nh, nv):
    pts = [(lerp(x0, x1, i / (nh - 1)), y0) for i in range(nh)]
    pts += [(x1, lerp(y0, y1, (i + 1) / (nv + 1))) for i in range(nv)]
    pts += [(lerp(x1, x0, i / (nh - 1)), y1) for i in range(nh)]
    pts += [(x0, lerp(y1, y0, (i + 1) / (nv + 1))) for i in range(nv)]
    return pts

LAMP_TELAO = _perimetro(TE[0] + 13, TE[1] + 12, TE[2] - 13, TE[3] - 12, 18, 12)
LAMP_PLACA = _perimetro(PLACA[0] + 12, PLACA[1] + 11, PLACA[2] - 12, PLACA[3] - 11, 20, 2)
LAMP_RIBALTA = [(60 + i * 64, 1514) for i in range(16)]

@functools.lru_cache(maxsize=1)
def fundo():
    yy = np.arange(H, dtype=float)[:, None, None]; xx = np.arange(W, dtype=float)[None, :]
    c_topo, c_meio, c_base = np.array([2, 8, 22.]), np.array([8, 40, 92.]), np.array([5, 24, 56.])
    k1 = np.clip(yy / 900, 0, 1); k2 = np.clip((yy - 900) / 400, 0, 1)
    arr = c_topo * (1 - k1) + c_meio * k1; arr = arr * (1 - k2) + c_base * k2
    arr = np.repeat(arr, W, axis=1)
    arr *= (1 + 0.13 * np.sin(xx / 41.0) + 0.06 * np.sin(xx / 15.0 + 1.3))[:, :, None]          # dobras da cortina
    Y, X = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((X - CX) / 720.) ** 2 + ((Y - 760) / 860.) ** 2), 0, 1)[:, :, None] ** 2
    arr += g * np.array([14, 62, 150.]) * 0.75                                                    # clarão atrás do telão
    kp = np.clip((yy - PAREDE) / (PISO - PAREDE), 0, 1)                                           # piso do palco (brilhante)
    piso = np.repeat(np.array([10, 34, 76.]) * (1 - kp) + np.array([6, 22, 54.]) * kp, W, axis=1)
    for i in range(-8, 9):                                                                        # tábuas em perspectiva
        x0 = CX + i * 70; x1 = CX + i * 150
        xa = x0 + (x1 - x0) * kp[:, 0, 0]
        m = (np.abs(X - xa[:, None]) < 1.2) & (Y >= PAREDE) & (Y < PISO)
        piso[m] *= 0.78
    gp = np.clip(1 - np.sqrt(((X - CX) / 560.) ** 2 + ((Y - 1330) / 140.) ** 2), 0, 1)[:, :, None] ** 2
    piso += gp * np.array([20, 84, 190.]) * 0.5                                                   # reflexo do telão no piso
    fosso = np.repeat(np.array([3, 10, 26.]) * (1 - np.clip((yy - PISO) / 400, 0, 1)) + np.array([1, 4, 12.]) * np.clip((yy - PISO) / 400, 0, 1), W, axis=1)
    arr[PAREDE:PISO] = piso[PAREDE:PISO]; arr[PISO:] = fosso[PISO:]
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")

    def raios(d, S):
        for i in range(24):
            a0 = math.radians(i * 15 - 3.2); a1 = math.radians(i * 15 + 3.2); R = 1500
            d.polygon([(CX * S, 760 * S), ((CX + math.cos(a0) * R) * S, (760 + math.sin(a0) * R) * S),
                       ((CX + math.cos(a1) * R) * S, (760 + math.sin(a1) * R) * S)], fill=(120, 175, 255, 20))
    img.alpha_composite(aa(W, PAREDE, raios, 1).filter(ImageFilter.GaussianBlur(5)))

    def estrutura(d, S):
        esc, cl = (16, 26, 46, 255), (58, 84, 124, 255)
        for y in (70, 128):
            d.rounded_rectangle((-10 * S, y * S, (W + 10) * S, (y + 12) * S), 4 * S, fill=esc)
            d.line((0, y * S + S, W * S, y * S + S), fill=cl, width=2 * S)
        for i in range(-1, 19):
            x = i * 60
            d.line((x * S, 128 * S, (x + 30) * S, 82 * S), fill=esc, width=5 * S)
            d.line(((x + 30) * S, 82 * S, (x + 60) * S, 128 * S), fill=esc, width=5 * S)
        for x in REFLETORES:
            d.line((x * S, 138 * S, x * S, 156 * S), fill=esc, width=8 * S)
            d.polygon([((x - 22) * S, 152 * S), ((x + 22) * S, 152 * S), ((x + 33) * S, 204 * S), ((x - 33) * S, 204 * S)], fill=(20, 30, 52, 255))
            d.line(((x - 31) * S, 203 * S, (x + 31) * S, 203 * S), fill=cl, width=3 * S)
        d.line((0, PAREDE * S, W * S, PAREDE * S), fill=(82, 169, 254, 70), width=2 * S)            # rodapé da parede
        d.line((0, PISO * S, W * S, PISO * S), fill=(82, 169, 254, 150), width=3 * S)               # borda do palco
        d.rectangle((0, (PISO + 2) * S, W * S, (PISO + 26) * S), fill=(4, 12, 30, 255))
        for (x, y) in LAMP_RIBALTA:
            d.ellipse(((x - 6) * S, (y - 6) * S, (x + 6) * S, (y + 6) * S), fill=(96, 76, 46, 255), outline=(20, 20, 24, 255), width=S)
    img.alpha_composite(aa(W, H, estrutura))
    return img

@functools.lru_cache(maxsize=1)
def telao_base():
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
    tela = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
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
def mascara_ti():
    tw, th = TI[2] - TI[0], TI[3] - TI[1]
    m = Image.new("L", (tw, th), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, th - 1), 22, fill=255); return m

@functools.lru_cache(maxsize=1)
def telao_vidro():
    tw, th = TI[2] - TI[0], TI[3] - TI[1]
    def f(d, S):
        d.polygon([(0, 0), (tw * 0.62 * S, 0), (tw * 0.12 * S, th * S), (0, th * S)], fill=(255, 255, 255, 10))
        d.polygon([(tw * 0.70 * S, 0), (tw * 0.78 * S, 0), (tw * 0.28 * S, th * S), (tw * 0.20 * S, th * S)], fill=(255, 255, 255, 7))
    lay = aa(tw, th, f, 1); lay.putalpha(ImageChops.multiply(lay.getchannel("A"), mascara_ti())); return lay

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


# ---------- placa do programa: logo MM + "Quiz do MinhaMoto" + selo do episódio ----------
@functools.lru_cache(maxsize=1)
def titulo_placa():
    s = simbolo(78); t = linha("Quiz do MinhaMoto", 800, 50, BRANCO, "MinhaMoto", AZUL_CLARO)
    p = mm._pilula(f"#{EP['numero']}", 800, 32, LIMAO, NAVY, (16, 4), None, "", AZUL, None)
    gap = 18; w = s.width + gap + t.width + gap + p.width; h = max(s.height, t.height, p.height)
    lay = novo(tam=(w, h)); lay.alpha_composite(s, (0, (h - s.height) // 2)); lay.alpha_composite(t, (s.width + gap, (h - t.height) // 2 - 2))
    lay.alpha_composite(p, (w - p.width, (h - p.height) // 2)); return lay

@functools.lru_cache(maxsize=1)
def titulo_grande():
    s = simbolo(210); t1 = glifo("Quiz do", 800, 88, BRANCO); t2 = glifo("MinhaMoto", 800, 116, AZUL_CLARO)
    w = max(s.width, t1.width, t2.width); h = s.height + 26 + t1.height + 22 + t2.height
    lay = novo(tam=(w, h)); y = 0
    for im, gap in ((s, 26), (t1, 22), (t2, 0)): lay.alpha_composite(im, ((w - im.width) // 2, y)); y += im.height + gap
    return lay

@functools.lru_cache(maxsize=1)
def placa_base():
    w, h = PLACA[2] - PLACA[0], PLACA[3] - PLACA[1]
    lay = grad_ret(w, h, 34, (14, 40, 92), (4, 14, 38), borda=AZUL_CLARO, esp=3)
    def soq(d, S):
        for (x, y) in LAMP_PLACA:
            x, y = x - PLACA[0], y - PLACA[1]; d.ellipse(((x - 5) * S, (y - 5) * S, (x + 5) * S, (y + 5) * S), fill=(104, 82, 50, 255))
    lay.alpha_composite(aa(w, h, soq)); return lay

def placa(img, t):
    """Placa fixa no alto durante o programa. Nasce em T.t_voa (o título grande voa do telão até ela)."""
    if t >= T.t_cta: return
    p = prog(t, T.t_voa + 0.18, 0.3)
    if p <= 0: return
    k = 0.86 + 0.14 * mola(p); a = clamp(p * 3)
    cy = (PLACA[1] + PLACA[3]) / 2
    cola_centro(img, placa_base(), CX, cy, a, k, sombra=(16, 0.5, 8))
    tl = titulo_placa(); assert tl.width <= mm.TX1 - mm.TX0 - 20
    cola_centro(img, tl, CX, cy, a, k)
    if 0 <= t - T.t_voa - 0.18 < 0.5:                                               # brilho que passa pela placa
        q = (t - T.t_voa - 0.18) / 0.5; mm.brilho(img, lerp(PLACA[0], PLACA[2], q), cy, 120, BRANCO, 0.5 * math.sin(q * math.pi))
    acende(img, LAMP_PLACA, [f * a for f in lamp_forcas(t + 0.15, len(LAMP_PLACA), 2, 6.0)], 14)


# ---------- luz em movimento (1/4 da resolução, somada por cima) ----------
QW, QH = W // 4, H // 4

@functools.lru_cache(maxsize=1)
def _mascaras_luz():
    yy = np.linspace(0, H, QH)
    topo = np.clip(1.0 - (yy - 190) / 1750, 0.12, 1.0); base = np.clip((yy - 250) / 1100, 0.0, 1.0)
    def rgb(v):
        l = Image.fromarray((np.repeat(v[:, None], QW, 1) * 255).astype(np.uint8), "L"); return Image.merge("RGB", (l, l, l))
    m = Image.new("L", (QW, QH), 255); d = ImageDraw.Draw(m)
    d.rectangle((TE[0] / 4, TE[1] / 4, TE[2] / 4, TE[3] / 4), fill=56); d.rectangle((PLACA[0] / 4, PLACA[1] / 4, PLACA[2] / 4, PLACA[3] / 4), fill=70)
    d.rectangle((PAINEL[0] / 4, PAINEL[1] / 4, PAINEL[2] / 4, PAINEL[3] / 4), fill=110)
    m = m.filter(ImageFilter.GaussianBlur(2))
    return rgb(topo), rgb(base), Image.merge("RGB", (m, m, m))

def _feixe(d, ox, oy, ang, comp, abre, cor, a):
    dx, dy = math.sin(ang), math.cos(ang); nx, ny = dy, -dx; w0 = 7
    for k, al in ((1.0, a), (0.45, int(a * 0.8))):
        w1 = comp * math.tan(abre * k)
        pts = [(ox - nx * w0, oy - ny * w0), (ox + nx * w0, oy + ny * w0),
               (ox + dx * comp + nx * w1, oy + dy * comp + ny * w1), (ox + dx * comp - nx * w1, oy + dy * comp - ny * w1)]
        d.polygon([(x / 4, y / 4) for x, y in pts], fill=tuple(cor) + (al,))

def angulos(t):
    bases = (0.36, 0.58, 0.20, -0.20, -0.58, -0.36); out = []
    for i, b in enumerate(bases):
        out.append(b + 0.30 * math.sin(t * (1.05 + 0.17 * i) + i * 1.9) + 0.07 * math.sin(t * 2.6 + i))
    return out

def liga(t, i):
    """Abertura: os refletores acendem um a um (G1)."""
    if T.g != "G1": return 1.0
    return clamp((t - 0.05 * [2, 1, 0, 0, 1, 2][i] * 2.2) / 0.05)

def luzes(img, t, forca=1.0):
    if forca <= 0.01: return img
    topo = Image.new("RGB", (QW, QH), (0, 0, 0)); d = ImageDraw.Draw(topo, "RGBA")
    for i, (x, a) in enumerate(zip(REFLETORES, angulos(t))):
        f = liga(t, i)
        if f > 0: _feixe(d, x, 206, a, 1750, 0.085, QUENTE, int((74 if i not in (2, 3) else 52) * forca * f))
    base = Image.new("RGB", (QW, QH), (0, 0, 0)); d = ImageDraw.Draw(base, "RGBA")
    for i, (x, s) in enumerate(((30, 1), (1050, -1))):
        a = math.pi - s * (0.50 + 0.26 * math.sin(t * 0.9 + i * 2.4))
        _feixe(d, x, 1500, a, 1500, 0.07, AZUL_CLARO, int(66 * forca * liga(t, 2 + i)))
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
            if q > 0.62: d.pieslice(((x - rr * 1.12) * S, (y - rr * 1.2) * S, (x + rr * 1.12) * S, (y + rr * 0.9) * S), 180, 360, fill=c)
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

def poe_plateia(img, t, palmas=0.0, afunda=0.0):
    for i, (seed, r, y, n, cor, aro) in enumerate(((3, 42, 1650, 8, (4, 12, 28), (26, 56, 104)), (8, 60, 1810, 6, (1, 5, 13), (16, 38, 76)))):
        corpos, b0, b1 = fila(seed, r, y, n, cor, aro)
        dy = 5 * math.sin(t * 6.5 + i * 1.7) + afunda * (16 + 8 * i)
        if palmas > 0.01:
            for j, b in enumerate((b0, b1)):
                sobe = (1 - palmas) * 190 + 9 * math.sin(t * 21 + j * 2.1 + i)
                cola(img, b, 0, 1380 + dy + sobe)
        cola(img, corpos, 0, 1380 + dy)


# =====================================================================================================================
# APRESENTADOR: capacete com viseira escura fechada (sem rosto), luvas, manga comprida, paletó azul da marca, microfone.
# Desenhado por quadro a partir de uma pose (ângulos dos braços, forma das mãos, cabeça, pulo), em 2× e reduzido.
# Ângulos dos braços: 0 = pendurado pra baixo; 90 = horizontal pra fora; 180 = pra cima (cada braço pro seu lado da tela).
# =====================================================================================================================
CASCO, CASCO_SOMBRA, VISOR = (238, 243, 250), (186, 202, 228), (6, 10, 24)
CALCA, SAPATO, LUVA, LUVA_LUZ = (12, 32, 72), (16, 18, 26), (30, 34, 46), (84, 92, 114)
L1, L2, GROSS, OMB_X, OMB_Y, CAB_Y = 62, 58, 30, 50, -254, -318
AP_LW, AP_LH, AP_OX, AP_OY = 400, 560, 200, 520          # camada (1×) e origem (pés) dentro dela

@functools.lru_cache(maxsize=1)
def capacete():
    """Capacete fechado: casco claro com faixa azul, viseira escura com reflexo (nenhum rosto). Camada 2×."""
    S = 2; w, h = 140, 146; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    casco = (6 * S, 4 * S, (w - 6) * S, (h - 4) * S)
    m = Image.new("L", lay.size, 0); ImageDraw.Draw(m).ellipse(casco, fill=255)
    pint = Image.new("RGBA", lay.size, (0, 0, 0, 0)); dp = ImageDraw.Draw(pint)
    dp.ellipse(casco, fill=CASCO + (255,))
    dp.ellipse((-20 * S, 70 * S, (w + 20) * S, (h + 70) * S), fill=CASCO_SOMBRA + (255,))          # sombra embaixo
    dp.ellipse((-10 * S, 88 * S, (w + 10) * S, (h + 90) * S), fill=CASCO + (255,))
    dp.rectangle((60 * S, 0, 80 * S, 60 * S), fill=AZUL + (255,))                                  # faixa azul
    dp.rectangle((54 * S, 0, 57 * S, 60 * S), fill=AZUL_CLARO + (255,)); dp.rectangle((83 * S, 0, 86 * S, 60 * S), fill=AZUL_CLARO + (255,))
    pint.putalpha(ImageChops.multiply(pint.getchannel("A"), m)); lay.alpha_composite(pint)
    d.ellipse(casco, outline=CONT + (255,), width=3 * S)
    vis = (14 * S, 50 * S, (w - 14) * S, 94 * S)
    d.rounded_rectangle(vis, 21 * S, fill=VISOR + (255,), outline=CONT + (255,), width=3 * S)
    gl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    dg.polygon([(32 * S, 54 * S), (58 * S, 54 * S), (42 * S, 90 * S), (18 * S, 90 * S)], fill=(255, 255, 255, 62))
    dg.polygon([(64 * S, 54 * S), (72 * S, 54 * S), (56 * S, 90 * S), (48 * S, 90 * S)], fill=(255, 255, 255, 30))
    dg.line((30 * S, 86 * S, 110 * S, 86 * S), fill=AZUL_CLARO + (130,), width=2 * S)
    mv = Image.new("L", lay.size, 0); ImageDraw.Draw(mv).rounded_rectangle((17 * S, 53 * S, (w - 17) * S, 91 * S), 18 * S, fill=255)
    gl.putalpha(ImageChops.multiply(gl.getchannel("A"), mv)); lay.alpha_composite(gl)
    for i in range(3):                                                                              # respiro do queixo
        x = 58 + i * 12; d.rounded_rectangle((x * S, 110 * S, (x + 6) * S, 124 * S), 3 * S, fill=(120, 132, 156, 255))
    return lay

@functools.lru_cache(maxsize=1)
def logo_peito(): return simbolo(26)

def _mao(d, S, P, wr, u, ts, forma, esc):
    """Luva no pulso wr, dedos em leque na direção u (separados, pra contagem ler). ts = lado do polegar (+1/-1)."""
    v = (-u[1], u[0])
    def Q(a, b): return (wr[0] + (u[0] * a + v[0] * b) * esc, wr[1] + (u[1] * a + v[1] * b) * esc)
    def rot(f):
        c, s_ = math.cos(math.radians(f)), math.sin(math.radians(f)); return (u[0] * c + v[0] * s_, u[1] * c + v[1] * s_)
    c0 = Q(15, 0); pecas = [("c", c0, 16)]
    leque = (ts * 21, ts * 7, -ts * 7, -ts * 21); comp = (24, 26, 24, 19)
    ext = dict(aberta=(1, 1, 1, 1), relax=(1, 1, 1, 1), aponta=(1, 0, 0, 0), n1=(1, 0, 0, 0), n2=(1, 1, 0, 0), n3=(1, 1, 1, 0),
               pinca=(1, 0, 0, 0)).get(forma, (0, 0, 0, 0))
    abre = 1.5 if forma == "aberta" else (0.45 if forma == "relax" else 1.0)
    for f, cp, e in zip(leque, comp, ext):
        if forma == "aponta" and e: f, cp = 0, 30
        if forma == "pinca" and e: f = ts * 35
        dv = rot(f * abre); b0 = (c0[0] + dv[0] * 11 * esc, c0[1] + dv[1] * 11 * esc)
        L = (cp if e else 6) * esc
        pecas.append(("l", b0, (b0[0] + dv[0] * L, b0[1] + dv[1] * L), 8.5))
    if forma in ("aberta", "pinca"):
        dv = rot(ts * (62 if forma == "aberta" else 60)); b0 = Q(9, ts * 11); L = 19 * esc
        pecas.append(("l", b0, (b0[0] + dv[0] * L, b0[1] + dv[1] * L), 9))
    else: pecas.append(("l", Q(10, ts * 12), Q(19, ts * 3), 9))
    for passo, cor, extra in ((0, CONT, 2.4), (1, LUVA, 0)):
        for p in pecas:
            if p[0] == "c":
                (x, y), r = p[1], (p[2] * esc + extra)
                d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=cor + (255,))
            else:
                (x0, y0), (x1, y1), w_ = p[1], p[2], p[3] * esc + 2 * extra
                d.line((x0 * S, y0 * S, x1 * S, y1 * S), fill=cor + (255,), width=max(1, int(w_ * S)))
                for (x, y) in ((x0, y0), (x1, y1)): d.ellipse(((x - w_ / 2) * S, (y - w_ / 2) * S, (x + w_ / 2) * S, (y + w_ / 2) * S), fill=cor + (255,))
    (x, y) = Q(12, -ts * 5); d.arc(((x - 8 * esc) * S, (y - 8 * esc) * S, (x + 8 * esc) * S, (y + 8 * esc) * S), 200, 320, fill=LUVA_LUZ + (255,), width=2 * S)

def _microfone(d, S, centro, ang, esc=1.0):
    m = (math.sin(math.radians(ang)), -math.cos(math.radians(ang)))
    def at(k): return (centro[0] + m[0] * k * esc, centro[1] + m[1] * k * esc)
    a, b = at(-12), at(28)
    for cor, w_ in ((CONT, 15), ((48, 52, 64), 10)): d.line((a[0] * S, a[1] * S, b[0] * S, b[1] * S), fill=cor + (255,), width=int(w_ * esc * S))
    c0, c1 = at(22), at(30)
    for cor, w_ in ((CONT, 19), (AZUL, 14)): d.line((c0[0] * S, c0[1] * S, c1[0] * S, c1[1] * S), fill=cor + (255,), width=int(w_ * esc * S))
    return at(41)

def _bola_mic(d, S, c, esc=1.0):
    r = 14 * esc; x, y = c
    d.ellipse(((x - r - 2.5) * S, (y - r - 2.5) * S, (x + r + 2.5) * S, (y + r + 2.5) * S), fill=CONT + (255,))
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(156, 164, 180, 255))
    for k in (-0.5, 0, 0.5):
        d.line(((x - r * 0.9) * S, (y + k * r) * S, (x + r * 0.9) * S, (y + k * r) * S), fill=(108, 116, 134, 255), width=S)
        d.line(((x + k * r) * S, (y - r * 0.9) * S, (x + k * r) * S, (y + r * 0.9) * S), fill=(108, 116, 134, 255), width=S)
    d.ellipse(((x - r * 0.55) * S, (y - r * 0.7) * S, (x - r * 0.1) * S, (y - r * 0.25) * S), fill=(230, 236, 246, 255))

def desenha_apresentador(p):
    """Camada RGBA (AP_LW×AP_LH, pés em AP_OX/AP_OY) da pose p."""
    S = 2; lay = Image.new("RGBA", (AP_LW * S, AP_LH * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    oy = -p["pula"]; resp = p.get("resp", 0.0); ag = p.get("agacha", 0.0)
    def P(x, y): return (AP_OX + x, AP_OY + y + oy)
    def pp(pts): return [(P(x, y)[0] * S, P(x, y)[1] * S) for x, y in pts]
    def lin(a, b, w_, cor, out=True):
        (x0, y0), (x1, y1) = P(*a), P(*b)
        for c, ww in (((CONT, w_ + 6),) if out else ()) + ((cor, w_),):
            d.line((x0 * S, y0 * S, x1 * S, y1 * S), fill=c + (255,), width=int(ww * S))
            for (x, y) in ((x0, y0), (x1, y1)): d.ellipse(((x - ww / 2) * S, (y - ww / 2) * S, (x + ww / 2) * S, (y + ww / 2) * S), fill=c + (255,))
    # pernas e sapatos
    yq = -150 + ag * 16; fx = 21 + 16 * p.get("abre", 0.0)
    for s in (-1, 1):
        lin((s * 20, yq), (s * fx, -20), 36, CALCA)
        (x, y) = P(s * (fx + 7), -10)
        d.ellipse(((x - 27) * S, (y - 13) * S, (x + 27) * S, (y + 13) * S), fill=CONT + (255,))
        d.ellipse(((x - 24) * S, (y - 10) * S, (x + 24) * S, (y + 10) * S), fill=SAPATO + (255,))
        d.line(((x - 20) * S, (y + 6) * S, (x + 20) * S, (y + 6) * S), fill=(120, 130, 150, 255), width=2 * S)
    # tronco (paletó azul, lapela escura, camisa branca, gravata-borboleta limão, logo MM no peito)
    by = -resp + ag * 16
    tronco = [(-60, -248 + by), (-52, -258 + by), (52, -258 + by), (60, -248 + by), (47, -150 + ag * 16), (-47, -150 + ag * 16)]
    d.polygon(pp(tronco), fill=AZUL + (255,))
    d.polygon(pp([(26, -258 + by), (52, -258 + by), (60, -248 + by), (47, -150 + ag * 16), (24, -150 + ag * 16)]), fill=AZUL_ESC + (255,))
    for s in (-1, 1): d.polygon(pp([(s * 20, -258 + by), (s * 3, -196 + by), (s * 33, -244 + by)]), fill=NAVY2 + (255,))
    d.polygon(pp([(-15, -258 + by), (15, -258 + by), (0, -204 + by)]), fill=(240, 244, 250, 255))
    d.polygon(pp([(-18, -258 + by), (-18, -240 + by), (0, -249 + by)]), fill=LIMAO + (255,))
    d.polygon(pp([(18, -258 + by), (18, -240 + by), (0, -249 + by)]), fill=LIMAO + (255,))
    (x, y) = P(0, -249 + by); d.ellipse(((x - 4.5) * S, (y - 4.5) * S, (x + 4.5) * S, (y + 4.5) * S), fill=(150, 196, 0, 255))
    for yb in (-184, -166):
        (x, y) = P(0, yb + by); d.ellipse(((x - 3.5) * S, (y - 3.5) * S, (x + 3.5) * S, (y + 3.5) * S), fill=NAVY + (255,))
    d.rectangle(tuple(pp([(-47, -158 + ag * 16), (47, -149 + ag * 16)])[0] + pp([(47, -149 + ag * 16)])[0]), fill=NAVY + (255,))
    d.polygon(pp(tronco), outline=CONT + (255,), width=3 * S)
    lg = logo_peito(); (x, y) = P(31, -224 + by)
    lay_lg = lg.resize((lg.width * S, lg.height * S), Image.LANCZOS); lay.alpha_composite(lay_lg, (int((x - lg.width / 2) * S), int((y - lg.height / 2) * S)))
    (x, y) = P(0, -262 + by); d.ellipse(((x - 31) * S, (y - 10) * S, (x + 31) * S, (y + 10) * S), fill=NAVY + (255,), outline=CONT + (255,), width=2 * S)
    # capacete
    cap = capacete(); g = p.get("cab", 0.0)
    if abs(g) > 0.2: cap = cap.rotate(g, resample=Image.BICUBIC, expand=True)
    (x, y) = P(p.get("cab_dx", 0.0), CAB_Y + by + p.get("aceno_cab", 0.0))
    lay.alpha_composite(cap, (int(x * S - cap.width / 2), int(y * S - cap.height / 2)))
    # braços (por cima do corpo), mãos e microfone
    for lado, sgn, ts in (("e", -1, 1), ("d", 1, -1)):
        t1, t2 = math.radians(p[lado + "1"]), math.radians(p[lado + "2"])
        sh = (sgn * OMB_X, OMB_Y + by); el = (sh[0] + sgn * math.sin(t1) * L1, sh[1] + math.cos(t1) * L1)
        u = (sgn * math.sin(t2), math.cos(t2)); wr = (el[0] + u[0] * L2, el[1] + u[1] * L2)
        lin(sh, el, GROSS, AZUL); lin(el, wr, GROSS - 2, AZUL)
        lin((wr[0] - u[0] * 9, wr[1] - u[1] * 9), (wr[0] - u[0] * 3, wr[1] - u[1] * 3), GROSS, AZUL_ESC, out=False)
        forma = p["m" + lado]; esc = p.get("esc_" + lado, 1.0) * (1.2 if forma == "mic" else 1.42); wrp = P(*wr)
        if forma == "mic":
            centro = (wrp[0] + u[0] * 14 * esc, wrp[1] + u[1] * 14 * esc)
            bola = _microfone(d, S, centro, p.get("mic_ang", 0.0))
            _mao(d, S, P, wrp, u, ts, "mic", esc); _bola_mic(d, S, bola)
        else:
            _mao(d, S, P, wrp, u, ts, forma, esc)
    return lay.resize((AP_LW, AP_LH), Image.LANCZOS)

# --- poses (cada uma é função do tempo local u desde o seu início) ---
BASE = dict(e1=16, e2=8, me="relax", d1=12, d2=-125, md="mic", mic_ang=-6, cab=0.0, cab_dx=0.0, pula=0.0, abre=0.0, agacha=0.0,
            esc_e=1.0, esc_d=1.0, aceno_cab=0.0)

def _pose(nome, u, kw):
    p = dict(BASE)
    if nome == "acena":    p.update(e1=138, e2=162 + 22 * math.sin(u * 11), me="aberta", cab=-6)
    elif nome == "apresenta": p.update(e1=112, e2=124, me="aberta", cab=-4)
    elif nome == "fala":   p.update(e1=46 + 8 * math.sin(u * 3.2), e2=104 + 10 * math.sin(u * 3.2 + 1), me="aberta")
    elif nome == "aponta": a = kw.get("ang", 140); p.update(e1=a - 8, e2=a + 4, me="aponta", cab=-5)
    elif nome == "pensa":  p.update(e1=34, e2=-148, me="punho", cab=9)
    elif nome == "pausa":  p.update(e1=64, e2=156, me="aberta", cab=-4)
    elif nome == "conta":  p.update(e1=128, e2=172, me=kw["mao"], cab=-6, esc_e=1.12 + 0.35 * (1 - ease(clamp(u / 0.25))))
    elif nome == "nao":    p.update(e1=58, e2=160 + 18 * math.sin(u * 15), me="aponta", cab_dx=7 * math.sin(u * 13), cab=7 * math.sin(u * 13))
    elif nome == "quase":  p.update(e1=80, e2=146 + 7 * math.sin(u * 8), me="pinca", cab=11, esc_e=1.15)
    elif nome == "comemora":
        pulos = 30 * abs(math.sin(math.pi * u / 0.5)) if u < 1.0 else 0.0
        p.update(e1=146 + 6 * math.sin(u * 14), e2=172, me="punho", d1=140 - 6 * math.sin(u * 14), d2=-174, md="mic", mic_ang=-4,
                 pula=pulos, abre=1.0 if u < 1.0 else 0.4, agacha=0.4 * max(0, math.cos(math.pi * u / 0.5)) if u < 1.0 else 0.0)
    elif nome == "aponta_cel": p.update(e1=100, e2=110, me="aponta", cab=-8)
    if nome not in ("comemora",):
        p["d2"] += 3 * math.sin(u * 2.1)                         # microfone vivo
    return p

def pose_ap(t):
    ks = T.poses; i = max(0, sum(1 for k in ks if k[0] <= t) - 1)
    t0, nome, kw = ks[i]; cur = _pose(nome, t - t0, kw)
    if i > 0 and t - t0 < 0.2:
        tp, np_, kp = ks[i - 1]; prev = _pose(np_, t - tp, kp); k = ease_io((t - t0) / 0.2)
        out = {}
        for key, v in cur.items():
            if isinstance(v, str): out[key] = v if k > 0.5 else prev[key]
            else: out[key] = lerp(prev[key], v, k)
        cur = out
    # vivo: respira, e a cabeça acompanha a fala
    cur["resp"] = 2 * math.sin(t * 2.6)
    falando = any(w["t0"] <= t < w["t1"] for w in T.tp["palavras"])
    cur["aceno_cab"] = (2.5 * math.sin(t * 19) if falando else 0.0)
    return cur

def ap_estado(t):
    """(x dos pés, alpha, escala) do apresentador; None = fora de cena. No app ele fica nítido sobre o palco desfocado."""
    if t >= T.t_cta: return None
    if T.tp0 - 0.12 <= t < T.k0:
        if t >= T.t_ap_sai + 0.3: return None
        q = ease_io(prog(t, T.tp0 - 0.12, 0.35)); s = ease_io(prog(t, T.t_ap_sai, 0.3))
        return lerp(AP_X, AP_X_APP, q), 1 - s, 1.0 - 0.15 * s
    if t >= T.k0:
        p = prog(t, T.k0, 0.4); return AP_X, clamp(p * 4), 0.7 + 0.3 * mola(p)
    p = prog(t, 0.0, 0.45) if T.g == "G1" else 1.0
    return AP_X, clamp(p * 4 + 0.6), 0.8 + 0.2 * mola(p)

def apresentador(img, t):
    e = ap_estado(t)
    if not e or e[1] <= 0.01: return
    x, a, k = e; k *= AP_ESC
    mm.brilho(img, x, AP_Y - 190, 260, AZUL_CLARO, 0.22 * a)                       # luz de acompanhamento
    ImageDraw.Draw(img, "RGBA").ellipse((x - 110, AP_Y - 16, x + 110, AP_Y + 12), fill=(0, 0, 0, int(90 * a)))
    lay = desenha_apresentador(pose_ap(t))
    if abs(k - 1) > 0.003: lay = mm.escala(lay, k)
    cola(img, lay, x - AP_OX * k, AP_Y - AP_OY * k, a)

def caixa_apresentador(t):
    """Caixa real (pixels opacos) do apresentador no quadro, pra provar que ele fica inteiro na área."""
    e = ap_estado(t)
    if not e or e[1] <= 0.01: return None
    x, a, k = e; k *= AP_ESC; b = desenha_apresentador(pose_ap(t)).getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    if not b: return None
    return (x - AP_OX * k + b[0] * k, AP_Y - AP_OY * k + b[1] * k, x - AP_OX * k + b[2] * k, AP_Y - AP_OY * k + b[3] * k)


# ---------- peças do telão ----------
@functools.lru_cache(maxsize=None)
def peca_letra(letra, tam, estado):
    if estado == "certa": c1, c2, cb, ct = (220, 255, 84), (176, 232, 0), BRANCO, NAVY
    elif estado == "apagada": c1, c2, cb, ct = (26, 44, 80), (13, 26, 52), (54, 76, 114), (104, 124, 158)
    else: c1, c2, cb, ct = AZUL_CLARO, AZUL_ESC, BRANCO, BRANCO
    lay = grad_ret(tam, tam, int(tam * 0.27), c1, c2, borda=cb, esp=max(3, tam // 34))
    g = glifo(letra, 800, int(tam * 0.66), ct); lay.alpha_composite(g, ((tam - g.width) // 2, (tam - g.height) // 2))
    return lay

OPCOES = EP["opcoes"]; CERTA = EP["certa"]
ERRADAS = [v[0] for v in EP["vereditos"]]
assert sorted(ERRADAS + [CERTA]) == ["A", "B", "C"]
if EP["numero"] == 1 and N == 5:                                    # episódio 1 = roteiro aprovado do voz.py
    for l in "ABC": assert " ".join(OPCOES[l]) == voz.QUIZ[l], l
    assert CERTA == voz.QUIZ["certa"]
OP_TX = 112; OP_TW = LIN_W - OP_TX - 26
OP_TAM = corpo_que_cabe([l for ls in OPCOES.values() for l in ls], 700, 42, OP_TW)                 # as três no MESMO corpo

@functools.lru_cache(maxsize=None)
def linha_opcao(letra, estado):
    w, h = LIN_W, LIN_H
    if estado == "certa": lay = grad_ret(w, h, 38, (46, 132, 250), (0, 90, 214), borda=LIMAO, esp=5)
    elif estado == "apagada": lay = grad_ret(w, h, 38, (10, 26, 56), (6, 18, 42), borda=(38, 58, 94), esp=2)
    else: lay = grad_ret(w, h, 38, (22, 80, 176), (12, 54, 134), borda=AZUL_CLARO, esp=3)
    lay.alpha_composite(peca_letra(letra, 76, estado), (18, (h - 76) // 2))
    if estado == "apagada": lay.alpha_composite(xis(44), (18 + 76 - 32, (h - 76) // 2 + 76 - 32))
    ls = OPCOES[letra]; cor = (118, 136, 166) if estado == "apagada" else BRANCO
    tam = OP_TAM; passo = int(tam * 1.16); alt = linha("Ag", 700, tam, cor).height
    y0 = (h - (passo * (len(ls) - 1) + alt)) // 2
    for i, l in enumerate(ls):
        assert larg(l, 700, tam) <= OP_TW, l
        lay.alpha_composite(linha(l, 700, tam, cor), (OP_TX - 4, y0 + i * passo))
    return lay

@functools.lru_cache(maxsize=1)
def selo_certa():
    return mm._pilula("Resposta certa", 700, 28, LIMAO, NAVY, (22, 6), None, "", AZUL, None)

ITENS = EP["itens"]; DEST = EP["item_destaque"]
ITEM_H = tuple(196 if i == DEST else 78 for i in range(len(ITENS)))
ITEM_Y = tuple(602 + sum(ITEM_H[:i]) + 8 * i for i in range(len(ITENS)))
assert ITEM_Y[-1] + ITEM_H[-1] <= FAIXA_Y - 36
IT_TX = 110
IT_TAM = min(50, corpo_que_cabe(list(ITENS), 700, 56, LIN_W - IT_TX - 30))

@functools.lru_cache(maxsize=None)
def item_telao(i, com_selo):
    """Item da resposta: nome grande. O destaque leva o selo (em "quase") e a linha de explicação."""
    w, h = LIN_W, ITEM_H[i]; destaque = i == DEST
    if destaque: lay = grad_ret(w, h, 38, (30, 96, 204), (14, 62, 150), borda=LIMAO, esp=4)
    else:
        lay = novo(tam=(w, h)); lay.alpha_composite(aa(w, 4, lambda d, S: d.rounded_rectangle((IT_TX * S, 0, (w - 24) * S, 3 * S), 2 * S, fill=(120, 170, 240, 90))), (0, h - 6))
    cf = LIMAO if destaque else AZUL_CLARO
    ok = aa(60, 60, lambda d, S: (d.ellipse((0, 0, 60 * S - 1, 60 * S - 1), fill=cf + (255,)),
                                  d.line((17 * S, 31 * S, 26 * S, 40 * S, 43 * S, 21 * S), fill=NAVY + (255,), width=7 * S, joint="curve")))
    alt = linha("Ag", 700, IT_TAM, BRANCO).height
    if destaque:
        if com_selo:
            p = mm._pilula(EP["selo_destaque"], 700, 28, LIMAO, NAVY, (22, 6), None, "", AZUL, None); lay.alpha_composite(p, (IT_TX - 2, 16))
        y = 58; lay.alpha_composite(linha(ITENS[i], 700, IT_TAM, BRANCO), (IT_TX - 4, y))
        ex = linha(EP["explicacao"], 500, 34, GELO); ye = y + alt - 10; assert ye + ex.height <= h - 6
        lay.alpha_composite(ex, (IT_TX - 4, ye))
        lay.alpha_composite(ok, (30, y + alt // 2 - 30))
    else:
        y = (h - alt) // 2 - 2; lay.alpha_composite(linha(ITENS[i], 700, IT_TAM, BRANCO), (IT_TX - 4, y)); lay.alpha_composite(ok, (30, y + alt // 2 - 30))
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
    """Hodômetro de tambor girando até v (até 99.999)."""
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
    """Gancho G2: relógio correndo."""
    if alpha <= 0.01: return
    n = 2 * r + 60; frac = clamp(resta / total); esp = 18
    def f(d, S):
        c = n * S / 2
        d.ellipse((c - r * S, c - r * S, c + r * S, c + r * S), fill=(5, 22, 60, 255), outline=(40, 84, 160, 255), width=esp * S)
        d.arc((c - r * S, c - r * S, c + r * S, c + r * S), -90, -90 + 360 * frac, fill=AZUL_CLARO + (255,), width=esp * S)
        a = math.radians(-90 + 360 * frac); mx, my = c + math.cos(a) * r * S, c + math.sin(a) * r * S
        d.ellipse((mx - 20 * S, my - 20 * S, mx + 20 * S, my + 20 * S), fill=QUENTE + (255,), outline=BRANCO + (255,), width=4 * S)
    cola(img, aa(n, n, f), cx - n / 2, cy - n / 2, alpha)
    seg = max(0.0, resta); a_, b_ = int(seg), int(seg * 10) % 10
    cola_centro(img, glifo(str(a_), 800, 150, BRANCO), cx - 74, cy, alpha); cola_centro(img, glifo(",", 800, 150, BRANCO), cx, cy + 54, alpha)
    cola_centro(img, glifo(str(b_), 800, 150, GELO), cx + 74, cy, alpha)


# ---------- linha do tempo (tudo vem do tempo da fala) ----------
class Tempo: pass

def _blocos_mao(pal, frases, rotulo):
    """Blocos de legenda à mão: cada frase (separada por |) tem que bater, palavra a palavra, com a fala."""
    out, k = [], 0
    for frase in frases.split("|"):
        ws = frase.split(); b = pal[k:k + len(ws)]; k += len(ws)
        assert len(b) == len(ws) and all(_mesma(p["w"], w) for p, w in zip(b, ws)), (rotulo, frase, [p["w"] for p in b])
        assert len(ws) >= 2, f"palavra sozinha na legenda: {frase}"
        assert ws[-1].lower().strip(",.") not in mm.NAO_TERMINA or ws[-1][-1] in ".,?!:", f"bloco termina em artigo/preposição: {frase}"
        out.append([dict(p, w=w) for p, w in zip(b, ws)])
    assert k == len(pal), f"{rotulo}: a legenda não cobre a fala inteira ({k} de {len(pal)} palavras)"
    return out

def linha_do_tempo(g):
    tp = voz.tempos(N, g); T = Tempo(); T.tp, T.g = tp, g
    pt = lambda s, f, o=0: voz.palavra_t(tp, s, fala=f, ocorrencia=o)
    pal = tp["palavras"]
    T.h0, T.h1 = voz.fala_t(tp, 0); T.q0, T.q1 = voz.fala_t(tp, 1)
    f0 = [p for p in pal if p["fala"] == 0]
    if g == "G1":
        # fala 0 = título (abertura) + carimbo + legenda; as três juntas cobrem a fala inteira
        na, nc = len(EP["abertura"].split()), len(EP["carimbo"].split())
        assert all(_mesma(p["w"], w) for p, w in zip(f0, EP["abertura"].split() + EP["carimbo"].split())), [p["w"] for p in f0]
        T.t_voa = f0[na]["t0"]                                             # "Valendo": o título voa pra placa
        T.t_carimbo = f0[na]["t0"]
        T.leg_gancho = _blocos_mao(f0[na + nc:], EP["legenda_gancho"], "gancho")
        T.t_fim_carimbo = T.leg_gancho[0][0]["t0"] - 0.05
    else:
        T.t_voa = -1.0; T.t_carimbo = T.t_fim_carimbo = -1.0
        T.leg_gancho = _blocos_mao(f0, "Tem 3 segundos.|Sua moto|depende disso.", "gancho G2")
    T.dest_gancho = set(EP["destaque_gancho"].split("|")) if g == "G1" else {"3", "segundos"}
    T.t_sai_gancho = T.q0 - 0.08
    T.t_od0, T.t_od1 = pt(EP["gat_km"][0], 1) - 0.1, pt(EP["gat_km"][1], 1) + 0.25
    T.t_q, T.t_q2 = pt(EP["gat_pergunta"][0], 1) - 0.06, pt(EP["gat_pergunta"][1], 1) - 0.04
    T.t_op = [pt(EP["gat_opcoes"], 1) + 0.3 * i for i in range(3)]
    T.t_pausa = max(pt(EP["gat_pausa"], 1), T.t_op[2] + 0.15)
    T.c0, T.c1 = voz.fala_t(tp, 2); T.n = [pt("3", 2), pt("2", 2), pt("1", 2)]; T.t_buz = T.c1 + 0.08
    T.t_rel0, T.t_rel1 = max(T.n[0] - 0.2, T.t_pausa + 0.6), T.t_buz + 0.45
    T.ver = {}
    for letra, cit, off, frase, reacao in EP["vereditos"]:
        T.ver[letra] = (pt(cit[0], 3, cit[1]), pt(off[0], 3, off[1]), frase, reacao)
    (a_c, a_o, _, _), (b_c, b_o, _, _) = T.ver[ERRADAS[0]], T.ver[ERRADAS[1]]
    T.r0, T.r1 = voz.fala_t(tp, 4)
    T.t_m = T.r0 + 0.2                                                    # a certa sobe e vira cabeçalho
    T.t_it = [T.t_m + 0.34, T.t_m + 0.34, T.t_m + 0.55]
    T.t_selo = max(pt(EP["gat_selo"], 4) - 0.06, T.t_it[2] + 0.3)
    T.p0, T.p1 = voz.fala_t(tp, 5); T.tp0 = max(pt("MinhaMoto", 5), T.t_it[2] + 2.4)   # celular entra
    ga = EP["gat_app"]
    T.t_zB = pt(ga["modelo"], 5) - 0.3                                    # celular inteiro (≥ 1,3 s) e depois o zoom
    T.t_ap_sai = T.t_zB - 0.1
    T.t_seta = max(pt(ga["modelo"], 5), T.t_zB + 0.45)
    T.t_toque = max(pt(ga["toque"], 5), T.t_seta + 0.45); T.t_troca = T.t_toque + 0.14
    T.t_anel = max(pt(ga["anel"], 5), T.t_troca + 0.5)
    T.k0 = voz.fala_t(tp, 6)[0]                                           # "Comenta a letra…" no telão
    T.t_cel_sai = T.k0 - 0.05
    T.t_cta = pt(EP["gat_cta"], 6) - 0.1                                  # mm.cta entra em "E baixa o app…"
    T.dur = round(max(tp["dur"], T.t_cta + mm.CTA_DUR + 0.1, voz.fala_t(tp, 6)[1] + 1.0), 2)
    T.leg_app = _blocos_mao([p for p in pal if p["fala"] == 5], EP["legenda_app"], "app")
    T.dest_app = set(EP["destaque_app"].split("|"))
    T.leg_tam = 74                                                        # um corpo só pra todos os blocos
    while max(larg(" ".join(p["w"] for p in b), 800, T.leg_tam) for b in T.leg_gancho + T.leg_app) > mm.TX1 - mm.TX0 - 10: T.leg_tam -= 1
    # apresentador: (início, pose, parâmetros)
    ang_op = (150, 143, 136)
    ps = [(0.0, "acena", {})] if g == "G1" else [(0.0, "pausa", {})]
    if g == "G1":
        ps += [(T.t_voa, "apresenta", {}), (T.leg_gancho[0][0]["t0"], "fala", {}), (T.leg_gancho[-1][0]["t0"], "aponta", dict(ang=146))]
    ps += [(T.q0 - 0.05, "aponta", dict(ang=146)), (T.t_q - 0.05, "pensa", {})]
    ps += [(T.t_op[i], "aponta", dict(ang=ang_op[i])) for i in range(3)]
    ps += [(T.t_pausa, "pausa", {}), (T.n[0] - 0.06, "conta", dict(mao="n3")), (T.n[1] - 0.06, "conta", dict(mao="n2")),
           (T.n[2] - 0.06, "conta", dict(mao="n1")), (T.t_buz, "apresenta", {})]
    lin_i = {l: i for i, l in enumerate("ABC")}
    for letra in ERRADAS:
        cit, off, _, reacao = T.ver[letra]
        ps += [(cit - 0.1, "aponta", dict(ang=(128, 124, 120)[lin_i[letra]])), (off, reacao, {})]   # baixo: a faixa do veredito está no ar
    ps += [(T.r0, "comemora", {}), (T.r0 + 1.25, "aponta", dict(ang=146)), (T.t_selo - 0.1, "aponta", dict(ang=134)),
           (T.tp0 - 0.12, "aponta_cel", {}), (T.k0, "aponta", dict(ang=142)), (pt("chutou", 6) + 0.1, "acena", {})]
    T.poses = sorted(ps, key=lambda x: x[0])
    ordem = [0, T.t_voa if g == "G1" else 0, T.t_sai_gancho, T.t_od0, T.t_q, T.t_q2, T.t_op[0], T.t_op[2], T.t_pausa, T.t_rel0, T.n[0], T.t_buz,
             a_c, a_o, b_c, b_o, T.r0, T.t_m, T.t_it[0], T.t_it[2], T.t_selo, T.tp0, T.t_ap_sai, T.t_zB, T.t_seta, T.t_toque, T.t_troca,
             T.t_anel, T.t_cel_sai, T.k0, T.t_cta, T.dur]
    assert all(a <= b for a, b in zip(ordem, ordem[1:])), ordem
    assert T.t_zB - T.tp0 >= 1.2, "o celular tem que aparecer inteiro antes do zoom"
    assert T.t_cel_sai - T.t_troca >= 1.5, "a tela do aviso tem que ficar limpa ≥ 1,5 s"
    assert T.dur - T.t_cta >= 3.5 and T.dur <= 36.5, (T.t_cta, T.dur)
    return T

T = None


# ---------- o telão, fase a fase ----------
def lamp_forcas(t, n, passo=3, vel=7.0):
    """Lâmpadas correndo; piscam todas juntas na abertura, nos aplausos, no tique e na buzina."""
    if T.g == "G1" and t < 0.35: return [1.0 if i < n * t / 0.35 else 0.0 for i in range(n)]
    festa = (T.g == "G1" and t < 1.8) or (T.r0 <= t < T.r0 + 1.7)
    tiq = any(0 <= t - x < 0.13 for x in T.n)
    buz = T.t_buz <= t < T.t_buz + 0.55
    if tiq: return [1.0] * n
    if buz: return [1.0 if int(t * 14) % 2 == 0 else 0.0] * n
    if festa: return [1.0 if (i + int(t * 7)) % 2 == 0 else 0.4 for i in range(n)]
    f = int(t * vel)
    return [1.0 if (i - f) % passo == 0 else (0.5 if (i - f) % passo == 1 else 0.0) for i in range(n)]

def pecas_abc(img, t, t0, cy, tam=176, ordem=(2, 0, 1), vel=0.36):
    dt = t - t0; vez = ordem[int(max(0, dt) / vel) % 3]
    for i, (l, x) in enumerate(zip("ABC", (300, 540, 780))):
        p = prog(dt, 0.07 * i, 0.3)
        if p <= 0: continue
        k = (0.6 + 0.4 * mola(p)) * (1.07 if i == vez else 1.0); dy = -12 * abs(math.sin(dt * 3.3 + i * 0.9))
        if i == vez: mm.brilho(img, x, cy + dy, 200, AZUL_CLARO, 0.6)
        cola_centro(img, peca_letra(l, tam, "normal"), x, cy + dy, clamp(p * 4), k, graus=3 * math.sin(dt * 2.7 + i * 2))

def abertura(img, t):
    """Vinheta (G1): o título 'Quiz do MinhaMoto' cai no telão com brilho; em 'Valendo' ele voa pra placa e o carimbo entra."""
    if T.g != "G1" or t >= T.t_voa + 0.45: return
    tg = titulo_grande(); cy0 = 760
    if t < T.t_voa:
        cai = ease(prog(t, -0.16, 0.5)); y = lerp(cy0 - 260, cy0, cai) - 14 * math.sin(clamp((t - 0.34) / 0.3) * math.pi) * (t > 0.34)
        k = 1.0 + 0.04 * math.sin(t * 5)
        mm.brilho(img, CX, y, 430, AZUL_CLARO, 0.35 + 0.25 * math.exp(-max(0, t - 0.34) * 3))
        cola_centro(img, tg, CX, y, 1.0, k)
        for i in range(10):                                                   # brilhos girando em volta
            a = t * 1.6 + i * 2 * math.pi / 10; rx, ry = 380, 300
            f = 0.5 + 0.5 * math.sin(t * 7 + i * 1.3)
            mm.brilho(img, CX + math.cos(a) * rx, cy0 + math.sin(a) * ry, 26 + 18 * f, BRANCO, 0.75 * f)
        mm.particulas(img, CX, cy0, t - 0.34, n=22, raio=420, seed=3, dur=0.7, tam=11)
    else:
        q = ease_io(prog(t, T.t_voa, 0.4)); cy1 = (PLACA[1] + PLACA[3]) / 2
        k = lerp(1.0, titulo_placa().height / tg.height * 1.6, q)
        cola_centro(img, tg, CX, lerp(cy0, cy1, q), 1 - clamp((q - 0.55) / 0.45), k)

def carimbo(img, t):
    if not (T.t_carimbo <= t < T.t_fim_carimbo): return
    p = prog(t, T.t_carimbo + 0.08, 0.3); k = 1.5 - 0.5 * mola(p)
    s = EP["carimbo"].rstrip(":") + "!"
    mm.brilho(img, CX, 660, 300, AZUL, 0.5 * clamp(p * 3))
    cola_centro(img, glifo(s, 800, 120, BRANCO), CX, 660, clamp(p * 4), k, graus=-4)

def tela_gancho_g1(img, t):
    """Depois do carimbo: '?' + A B C pulando (a legenda falada fica no alto do telão)."""
    if t >= T.t_carimbo + 0.1: pecas_abc(img, t, T.t_carimbo + 0.1, 905)
    if t >= T.t_fim_carimbo:
        p = prog(t, T.t_fim_carimbo, 0.3)
        cola_centro(img, glifo("?", 800, 200, BRANCO), CX, 690 - 6 * math.sin(t * 4.2), clamp(p * 4), 0.7 + 0.3 * mola(p), graus=7 * math.sin(t * 2.3))

def tela_gancho_g2(img, t):
    fim = T.t_sai_gancho; cronometro(img, CX, 800, 220, 3.0 * (1 - t / fim), 3.0)

def tela_moto(img, t):
    """'Uma CG 160 com 15 mil km': modelo + hodômetro girando. Quando a pergunta entra, desce e encolhe; sai antes da A."""
    sai = prog(t, T.t_op[0] - 0.2, 0.16)
    if t < T.t_sai_gancho or sai >= 1: return
    desce = ease_io(prog(t, T.t_q - 0.3, 0.3)); p = prog(t, T.t_sai_gancho, 0.4)
    k = (0.8 + 0.2 * ease(p)) * (1 - 0.2 * desce) * (1 - 0.12 * sai); a = (1 - sai) * clamp(p * 4)
    cola_centro(img, glifo(EP["moto"], 800, 140, BRANCO), CX, lerp(660, 740, desce) + sai * 30, a, k)
    v = EP["km"] * ease_io(prog(t, T.t_od0, T.t_od1 - T.t_od0))
    cola_centro(img, hodometro(v), CX, lerp(850, 880, desce) + sai * 30, a, k * 0.86)

def bloco_pergunta(img, t):
    sai = prog(t, T.t_m, 0.14)
    if sai >= 1: return
    a = 1 - sai; dy = -22 * sai
    for s, y, t0, peso, tam, cor in ((EP["contexto"], 462, T.t_op[0], 600, 28, (150, 200, 255)),
                                     (EP["pergunta"][0], 494, T.t_q, 700, 46, BRANCO), (EP["pergunta"][1], 546, T.t_q2, 700, 46, BRANCO)):
        e = ease(prog(t, t0, 0.22))
        if e > 0:
            assert larg(s, peso, tam) <= mm.TX1 - mm.TX0, s
            texto(img, s, CX, y + (1 - e) * 16 + dy, peso, tam, cor, a * e, sombra=False)

def recado(img, s, t, t0, t1, icone=None, tam=46):
    if not (t0 <= t < t1): return
    e = ease(prog(t, t0, 0.2)); tam = corpo_que_cabe([s], 700, tam, 640); wt = larg(s, 700, tam); wi = (icone.width + 18) if icone else 0
    x = CX - (wt + wi) / 2; y = FAIXA_Y - (tam * 1.5 + 8) / 2 + (1 - e) * 20
    if icone: cola(img, icone, x, FAIXA_Y - icone.height / 2 + (1 - e) * 20, e)
    texto(img, s, x + wi, y, 700, tam, BRANCO, e, ancora="l", sombra=False)

@functools.lru_cache(maxsize=1)
def _pausa_icone():
    return aa(48, 48, lambda d, S: (d.rounded_rectangle((8 * S, 5 * S, 19 * S, 43 * S), 5 * S, fill=LIMAO + (255,)),
                                    d.rounded_rectangle((29 * S, 5 * S, 40 * S, 43 * S), 5 * S, fill=LIMAO + (255,))))

def varredura(img, t, t0, dur=0.3):
    """Transição de LED: uma faixa de luz varre o telão enquanto o conteúdo troca."""
    q = (t - t0) / dur
    if not (0 <= q < 1): return
    tw, th = TI[2] - TI[0], TI[3] - TI[1]; x = lerp(-120, tw + 120, ease_io(q))
    lay = aa(tw, th, lambda d, S: d.polygon([((x - 60) * S, 0), ((x + 60) * S, 0), ((x + 10) * S, th * S), ((x - 110) * S, th * S)], fill=(200, 230, 255, 120)), 1)
    lay = lay.filter(ImageFilter.GaussianBlur(14)); lay.putalpha(ImageChops.multiply(lay.getchannel("A"), mascara_ti()))
    img.alpha_composite(lay, (TI[0], TI[1]))

def telao(img, t):
    base, pad = telao_base(); img.alpha_composite(base, (TE[0] - pad, TE[1] - pad))
    if t < T.t_sai_gancho:
        if T.g == "G1": abertura(img, t); carimbo(img, t); tela_gancho_g1(img, t)
        else: tela_gancho_g2(img, t)
    tela_moto(img, t)
    bloco_pergunta(img, t)
    recado(img, EP["pausa"], t, T.t_pausa, T.t_rel0, _pausa_icone())
    (a_c, a_o, a_txt, _), (b_c, b_o, b_txt, _) = T.ver[ERRADAS[0]], T.ver[ERRADAS[1]]
    recado(img, a_txt, t, a_o, b_c, xis(54))
    recado(img, b_txt, t, b_o, T.r0, xis(54))
    # opções
    vis = t < T.tp0 - 0.05
    foco = next((l for l in ERRADAS if T.ver[l][0] <= t < T.ver[l][1] + 0.25), None)
    for i, l in enumerate("ABC"):
        p = prog(t, T.t_op[i], 0.4)
        if p <= 0 or not vis: continue
        cy = LIN_Y[i] + LIN_H / 2 + (1 - ease(p)) * 26; k = 0.95 + 0.05 * ease(p); al = clamp(p * 4); dx = 0.0; estado = "normal"
        if l != CERTA:
            cit, off = T.ver[l][0], T.ver[l][1]
            sai = prog(t, T.t_m, 0.16)
            if sai >= 1: continue
            if t >= off: estado = "apagada"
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
            elif t > b_o + 0.5: k *= 1 + 0.01 * math.sin((t - b_o) * 8)
        cola_centro(img, linha_opcao(l, estado), CX + dx, cy, al, k)
        if estado == "certa":
            ps = prog(t, T.t_m + 0.3, 0.3)
            if ps > 0:
                s = selo_certa(); cola_centro(img, s, LIN_X0 + LIN_W - 40 - s.width / 2, cy - LIN_H / 2, clamp(ps * 4), 0.7 + 0.3 * mola(ps))
    # itens da resposta, um a um
    for i in range(len(ITENS)):
        p = prog(t, T.t_it[min(i, 2)], 0.4)
        if p <= 0 or not vis: continue
        k = 0.95 + 0.05 * ease(p); com_selo = i == DEST and t >= T.t_selo
        if i == DEST and com_selo: k *= 1 + 0.05 * (1 - ease(prog(t, T.t_selo, 0.3))) + 0.01 * math.sin((t - T.t_selo) * 6)
        cola_centro(img, item_telao(i, com_selo), CX, ITEM_Y[i] + ITEM_H[i] / 2 + (1 - ease(p)) * 26, clamp(p * 4), k)
        if i == DEST and 0 <= t - T.t_selo < 0.6: mm.particulas(img, LIN_X0 + 200, ITEM_Y[i] + 34, t - T.t_selo, n=14, raio=150, seed=9, dur=0.6)
    # "Comenta a letra que você chutou": a fala do CTA vira texto de cena no telão, com as letras
    if T.k0 <= t < T.t_cta:
        for s, y, t0 in ((EP["comenta"][0], 486, T.k0 + 0.05), (EP["comenta"][1], 560, T.k0 + 0.22)):
            e = ease(prog(t, t0, 0.22))
            if e > 0: texto(img, s, CX, y + (1 - e) * 18, 700, 62, BRANCO, e, EP["destaque_comenta"], LIMAO, sombra=False)
        pecas_abc(img, t, T.k0 + 0.15, 850, ordem=(0, 1, 2), vel=0.3)
    varredura(img, t, T.t_sai_gancho - 0.12); varredura(img, t, T.k0 - 0.05)
    img.alpha_composite(telao_vidro(), (TI[0], TI[1]))
    acende(img, LAMP_TELAO, lamp_forcas(t, len(LAMP_TELAO)), 24)
    acende(img, LAMP_RIBALTA, lamp_forcas(t + 0.3, len(LAMP_RIBALTA), 2, 4.0), 18)


# ---------- painel do programa (à esquerda do apresentador): luzes A B C, relógio; na contagem, relógio grande ----------
@functools.lru_cache(maxsize=1)
def painel_base():
    w, h = PAINEL[2] - PAINEL[0], PAINEL[3] - PAINEL[1]
    lay = novo(tam=(w, h + 50))
    lay.alpha_composite(aa(w, 50, lambda d, S: d.polygon([(w * 0.3 * S, 0), (w * 0.7 * S, 0), (w * 0.78 * S, 48 * S), (w * 0.22 * S, 48 * S)],
                                                         fill=(10, 24, 54, 255), outline=(52, 100, 182, 255))), (0, h))
    lay.alpha_composite(grad_ret(w, h, 34, (16, 42, 92), (5, 16, 40), borda=(70, 130, 220), esp=3), (0, 0))
    lay.alpha_composite(aa(w, 6, lambda d, S: d.rounded_rectangle((40 * S, 0, (w - 40) * S, 4 * S), 2 * S, fill=AZUL_CLARO + (150,))), (0, 18))
    return lay

@functools.lru_cache(maxsize=None)
def painel_luz(letra, estado):
    c, ct = {"neutra": ((22, 80, 176), BRANCO), "apagada": (ALERTA, BRANCO), "certa": (LIMAO, NAVY), "espera": ((16, 40, 84), (120, 140, 176))}[estado]
    n = 84; lay = aa(n, n, lambda d, S: d.ellipse((0, 0, n * S - 1, n * S - 1), fill=tuple(c) + (255,), outline=(150, 190, 250, 255), width=3 * S))
    g = glifo(letra, 800, 46, ct); lay.alpha_composite(g, ((n - g.width) // 2, (n - g.height) // 2)); return lay

@functools.lru_cache(maxsize=1)
def _visor_painel():
    return grad_ret(300, 104, 22, (2, 10, 28), (6, 24, 58), borda=(58, 106, 186), esp=3)

def painel(img, t):
    x0, y0, x1, y1 = PAINEL; cxp = (x0 + x1) / 2; cola(img, painel_base(), x0, y0)
    conta = T.t_rel0 <= t < T.t_rel1
    kc = ease(prog(t, T.t_rel0, 0.25)) * (1 - ease(prog(t, T.t_rel1 - 0.2, 0.2)))
    if kc < 0.98:
        a = 1 - kc
        for i, l in enumerate("ABC"):
            if t < T.t_op[i] or t >= T.t_cta: e = "espera"
            elif l in T.ver and t >= T.ver[l][1]: e = "apagada"
            elif l == CERTA and t >= T.r0: e = "certa"
            else: e = "neutra"
            k = 1.0
            for x in (T.t_op[i], T.ver[l][1] if l in T.ver else T.r0):
                if 0 <= t - x < 0.3: k = 1 + 0.3 * math.sin((t - x) / 0.3 * math.pi)
            if e == "espera" and T.g == "G1" and t < T.t_sai_gancho:                # abertura: as luzes correm
                if int(t * 6) % 3 == i: e = "neutra"
            if e == "certa": mm.brilho(img, cxp - 120 + i * 120, 1234, 90, LIMAO, 0.5 + 0.2 * math.sin(t * 8))
            cola_centro(img, painel_luz(l, e), cxp - 120 + i * 120, 1234, a, k)
        cola_centro(img, _visor_painel(), cxp, 1356, a)
        if T.g == "G2" and t < T.t_sai_gancho: seg = min(3, int(3.0 * (1 - t / T.t_sai_gancho)) + 1)
        elif T.t_pausa <= t < T.t_buz: seg = 3
        else: seg = None
        if seg: cola_centro(img, glifo(f"0:0{seg}", 700, 60, BRANCO), cxp, 1356, a)
        else:
            for j in range(7):
                f = (int(t * 6) - j) % 7; mm.disco(img, cxp - 90 + j * 30, 1356, 6, AZUL_CLARO, a * (0.9 if f == 0 else 0.45 if f == 1 else 0.16))
    if kc > 0.02:                                                                   # contagem: relógio grande no painel
        if t < T.t_buz:
            i = max(0, sum(1 for x in T.n if t >= x) - 1); fr = clamp(1 - (t - T.n[0]) / max(0.01, T.t_buz - T.n[0]))
            relogio(img, cxp, 1306, 116, 3 - i, fr, (t - T.n[i]) / 0.28 if t >= T.n[0] else 1.0, kc, 0.7 + 0.3 * kc)
        else:
            q = (t - T.t_buz) / (T.t_rel1 - T.t_buz); tr = 10 * math.sin((t - T.t_buz) * 70) * (1 - q)
            relogio(img, cxp + tr, 1306, 116, 1, 0.0, 1.0, kc, 0.7 + 0.3 * kc)


# ---------- confete e brilho (a certa acende) ----------
def confete(img, t):
    dt = t - T.r0
    if not (0 <= dt < 2.4): return
    rng = np.random.default_rng(21); d = ImageDraw.Draw(img, "RGBA"); cores = (AZUL_CLARO, BRANCO, AZUL, LIMAO, AZUL_CLARO)
    a = int(255 * clamp((2.4 - dt) / 0.6))
    for i in range(70):
        lado = -1 if i % 2 else 1; x0 = CX + lado * rng.uniform(380, 470); vx = -lado * rng.uniform(40, 260); vy = -rng.uniform(900, 1500)
        ph = rng.uniform(0, 6.28); w = rng.uniform(7, 13); tt = dt - rng.uniform(0, 0.25)
        if tt < 0: continue
        x = x0 + vx * tt + 26 * math.sin(tt * 4 + ph); y = PISO - 30 + vy * tt + 1100 * tt * tt
        if y > H: continue
        ang = ph + tt * 7; c = cores[i % 5]
        dx, dy = math.cos(ang) * w, math.sin(ang) * w; ex, ey = -math.sin(ang) * w * 0.42 * math.cos(tt * 9 + ph), math.cos(ang) * w * 0.42
        d.polygon([(x - dx - ex, y - dy - ey), (x + dx - ex, y + dy - ey), (x + dx + ex, y + dy + ey), (x - dx + ex, y - dy + ey)], fill=c + (a,))


# ---------- palco inteiro ----------
def palmas_forca(t):
    f = 0.0
    if T.g == "G1": f = max(f, ease(prog(t, 0.3, 0.25)) * (1 - ease_io(prog(t, 1.6, 0.45))))
    f = max(f, ease(prog(t, T.r0 + 0.05, 0.25)) * (1 - ease_io(prog(t, T.r0 + 1.6, 0.45))))
    f = max(f, ease(prog(t, T.k0 + 0.1, 0.25)) * (1 - ease_io(prog(t, T.t_cta - 0.2, 0.3))) * 0.8)
    return f

def afunda_forca(t):
    f = 0.0
    for l in ERRADAS:
        o = T.ver[l][1]; f = max(f, ease(prog(t, o, 0.2)) * (1 - ease_io(prog(t, o + 0.9, 0.5))))
    return f

def palco(t, com_apresentador=True):
    img = fundo().copy()
    for i, x in enumerate(REFLETORES):
        f = liga(t, i); mm.brilho(img, x, 207, 58, QUENTE, 0.95 * f); mm.disco(img, x, 205, 9, (255, 248, 230), 0.25 + 0.7 * f)
    placa(img, t); telao(img, t); painel(img, t)
    if com_apresentador: apresentador(img, t)
    poe_plateia(img, t, palmas_forca(t), afunda_forca(t))
    confete(img, t)
    forca = 1 + 0.5 * max(0, 1 - abs(t - T.r0 - 0.15) / 0.5) + (0.45 * max(0, 1 - abs(t - 0.4) / 0.5) if T.g == "G1" else 0)
    img = luzes(img, t, forca)
    flash = 0.0
    if 0 <= t - T.t_buz < 0.25: flash = 60 * (1 - (t - T.t_buz) / 0.25)
    if 0 <= t - T.r0 < 0.3: flash = max(flash, 95 * (1 - (t - T.r0) / 0.3))
    if T.g == "G1" and 0.3 <= t < 0.6: flash = max(flash, 80 * (1 - (t - 0.3) / 0.3))
    if flash > 0: img.alpha_composite(novo((255, 240, 214, int(flash))))
    return img


# ---------- celular com a tela real ----------
def _sem_abas(nome):
    """Tela sem a ilha de abas por cima do conteúdo (ERROS 15 e 16).
    03: página de rolagem/ parada no topo, com o topo da captura.
    32: a captura vale até acima da ilha; embaixo entra a mesma página de rolagem/ da Manutenção (mesmo layout, mesma posição)."""
    rol = mm._rolagem("03-manutencao").crop((0, 0, mm.TELA_W, mm.TELA_H))
    if nome == "03-manutencao":
        im = rol.copy(); im.paste(mm._tela(nome).crop((0, 0, mm.TELA_W, mm.CAB_H)), (0, 0)); return im
    corte = 2150
    im = rol.copy(); im.paste(mm._tela(nome).crop((0, 0, mm.TELA_W, corte)), (0, 0)); return im

@functools.lru_cache(maxsize=1)
def _confere_32():
    """A faixa logo acima do corte tem que ser igual nas duas (senão a emenda apareceria)."""
    a = np.asarray(mm._tela("32-chegando-a-hora").crop((0, 1950, mm.TELA_W, 2150)), float)
    b = np.asarray(mm._rolagem("03-manutencao").crop((0, 1950, mm.TELA_W, 2150)), float)
    return float(np.abs(a - b).mean())

@functools.lru_cache(maxsize=4)
def cel(nome): return mm.celular(_sem_abas(nome), PH_BIG)

@functools.lru_cache(maxsize=1)
def cel_entrada(): return mm.celular(_sem_abas(EP["tela_plano"]), PH_W)

@functools.lru_cache(maxsize=1)
def cel_sombra():
    f = PH_BIG / PH_W; return mm.sombra_de(cel(EP["tela_plano"]), int(34 * f), 0.6, int(26 * f))

_B = int(PH_BIG * 0.026); _TW = PH_BIG - 2 * _B
Z_B = 2.1
def zoom_celular(t): return 1 + (Z_B - 1) * ease_io(prog(t, T.t_zB, 0.6))
def cx_celular(t): return lerp(PH_CX0, CX, ease_io(prog(t, T.t_zB, 0.6)))

def tela_xy(sx, sy, z, cx):
    """Ponto da captura (px da tela 1179×2556) → quadro, com o celular preso pelo topo em PH_TOP e zoom z."""
    k = PH_W * z / PH_BIG; s = _TW / mm.TELA_W
    return cx - PH_BIG * k / 2 + (_B + sx * s) * k, PH_TOP + (_B + sy * s) * k

@functools.lru_cache(maxsize=1)
def seta():
    return aa(50, 34, lambda d, S: d.polygon([(2 * S, 17 * S), (24 * S, 2 * S), (24 * S, 11 * S), (48 * S, 11 * S), (48 * S, 23 * S), (24 * S, 23 * S), (24 * S, 32 * S)],
                                             fill=LIMAO + (255,), outline=CONT + (255,), width=S), 3)

ABAS_Y = 2180
def cena_celular(img, t):
    te = t - T.tp0
    if te < 0: return
    sai = ease_io(prog(t, T.t_cel_sai, 0.26))
    if sai >= 0.999: return
    z = zoom_celular(t); k = PH_W * z / PH_BIG; cx = cx_celular(t)
    aviso = t >= T.t_troca                                                    # corte seco no toque
    lay = cel(EP["tela_aviso"]) if aviso else cel(EP["tela_plano"])
    e = mm.entrada_celular(te); hh = lay.height * k; cy = PH_TOP + hh / 2 + e["dy"] + sai * 260; al = e["alpha"] * (1 - sai)
    if e["ang_y"] >= 0.3:
        mm.poe_celular(img, cel_entrada(), cx, cy, al, e["k"], e["ang_y"])
    else:
        kk = k * e["k"]; sh, pad, dy = cel_sombra(); w, h = lay.width * kk, lay.height * kk
        shp = sh.resize((max(1, int(sh.width * kk)), max(1, int(sh.height * kk))), Image.BILINEAR)
        cola(img, shp, cx - w / 2 - pad * kk, cy - h / 2 - pad * kk + dy * kk, al)
        cola_centro(img, lay, cx, cy, al, kk)
    if sai > 0.01: return
    # "seu modelo": seta limão ao lado de "CG 160 Titan · 2022" (nasce no tamanho final, 16 px de folga)
    if T.t_seta <= t < T.t_toque:
        a = ease(prog(t, T.t_seta, 0.18)) * (1 - prog(t, T.t_toque - 0.12, 0.12))
        sx, sy = EP["ponto_modelo"]; x0, y0 = tela_xy(sx + 34, sy, z, cx)
        assert x0 - tela_xy(sx, sy, z, cx)[0] >= 14
        cola(img, seta(), x0 + 3 + 3 * math.sin(t * 7), y0 - seta().height / 2, a)
    x, y = tela_xy(*EP["ponto_toque"], z, cx); mm.toque(img, x, y, t - T.t_toque)
    # "avisa antes de vencer": anel em volta do balão, por fora (nasce no tamanho final; não encosta no texto)
    if t >= T.t_anel:
        a = ease(prog(t, T.t_anel, 0.2)); cxa = EP["caixa_aviso"]
        x0, y0 = tela_xy(cxa[0], cxa[1], z, cx); x1, y1 = tela_xy(cxa[2], cxa[3], z, cx)
        x0, y0, x1, y1 = x0 - 10, y0 - 10, x1 + 10, y1 + 10
        cola(img, anel(int(x1 - x0), int(y1 - y0), 34, LIMAO, 5), x0, y0, a * (0.85 + 0.15 * math.sin((t - T.t_anel) * 9)))


# ---------- cortina (transição pro CTA e fundo dele) ----------
@functools.lru_cache(maxsize=1)
def cortina_meia():
    w = W // 2 + 60; xx = np.arange(w, dtype=float)[None, :]; yy = np.arange(H, dtype=float)[:, None]
    dobra = 0.5 + 0.5 * np.sin(xx / 34.0) * (0.85 + 0.15 * np.sin(yy / 300.0))
    base = np.array([10, 52, 140.]) * (1 - dobra[..., None]) + np.array([36, 110, 230.]) * dobra[..., None]
    base *= (0.55 + 0.45 * np.clip(1 - yy / H, 0, 1))[..., None] + 0.2
    arr = np.dstack([base.clip(0, 255), np.full((H, w), 255.)]).astype(np.uint8)
    lay = Image.fromarray(arr, "RGBA"); d = ImageDraw.Draw(lay)
    for y in range(0, 120, 4): d.line((0, y, w, y), fill=(4, 18, 52, 255 - y * 2))
    return lay

@functools.lru_cache(maxsize=1)
def cortina_espelho(): return cortina_meia().transpose(Image.FLIP_LEFT_RIGHT)

def cortina(img, t):
    p = ease_io(prog(t, T.t_cta - 0.32, 0.34))
    if p <= 0: return
    c = cortina_meia(); sw = 6 * math.sin(t * 1.7)
    xe = lerp(-c.width, -60, p) + sw; xd = lerp(W, W // 2, p) - sw
    cola(img, c, xe, 0); cola(img, cortina_espelho(), xd, 0)
    if p >= 1:
        cola(img, novo((1, 6, 18, 150)), 0, 0)


# ---------- legenda falada (blocos à mão; "MinhaMoto" azul claro, palavras-chave em limão) ----------
def legenda(img, t, blocos, dest, fim_fase):
    for i, b in enumerate(blocos):
        fim = min(blocos[i + 1][0]["t0"] - 0.04 if i + 1 < len(blocos) else 1e9, b[-1]["t1"] + 0.45, fim_fase)
        if not (b[0]["t0"] - 0.04 <= t < fim): continue
        tam = T.leg_tam; x = W / 2 - larg(" ".join(p["w"] for p in b), 800, tam) / 2
        for p in b:
            dt = t - (p["t0"] - 0.04); lw = larg(p["w"], 800, tam)
            if dt >= 0:
                lp = _limpa(p["w"]); cor = AZUL_CLARO if lp == MARCA else (LIMAO if lp in dest else BRANCO)
                k = 0.86 + 0.14 * mola(clamp(dt / 0.22))
                texto(img, p["w"], x + lw / 2, LEG_Y + (1 - k) * tam * 0.5, 800, tam, cor, clamp(dt / 0.07), "", LIMAO, "m", True, k, 5)
            x += larg(p["w"] + " ", 800, tam)
        return


# ---------- quadro ----------
def desfoca(img, kb):
    f = 1 + 7 * kb; p = img.resize((max(1, int(W / f)), max(1, int(H / f))), Image.BILINEAR)
    if kb > 0.3: p = p.filter(ImageFilter.GaussianBlur(1.6 * kb))
    return p.resize((W, H), Image.BICUBIC)

def desenha(t):
    k_app = ease_io(prog(t, T.tp0, 0.35)) * (1 - ease_io(prog(t, T.t_cel_sai, 0.3)))
    no_app = T.tp0 - 0.12 <= t < T.k0
    img = palco(t, com_apresentador=not no_app)
    if k_app > 0.02:
        img = desfoca(img, k_app); img.alpha_composite(novo((1, 6, 18, int(118 * k_app))))
        placa(img, t)                                                              # a placa do programa segue nítida no alto
    if no_app: apresentador(img, t)
    if T.tp0 <= t < T.k0 + 0.3: cena_celular(img, t)
    cortina(img, t)
    if t >= T.t_cta:
        # "MinhaMoto" em azul claro também no título do CTA (regra de 10/12): o mm.py pinta esse destaque com mm.LIMAO,
        # então troca só durante a chamada (o cartão "7 dias grátis" já fica em cache em limão).
        tl = t - T.t_cta
        for i in range(10):                                                        # o CTA não congela: brilhos subindo nas laterais
            f = (tl * (0.16 + 0.04 * (i % 3)) + i * 0.137) % 1.0
            xb = (40 + (i * 37) % 70) if i % 2 else (970 + (i * 37) % 70)
            mm.disco(img, xb + 12 * math.sin(tl * 1.3 + i), 1880 - 1500 * f, 5 + (i % 3) * 3, (90, 160, 250), 0.7 * math.sin(math.pi * f))
        mm._cartao_oferta(); limao = mm.LIMAO
        try:
            mm.LIMAO = AZUL_CLARO; mm.cta(img, tl, oferta=True, fundo=False)
        finally:
            mm.LIMAO = limao
    if t < T.t_sai_gancho:
        legenda(img, t, T.leg_gancho, T.dest_gancho, T.t_sai_gancho)
    elif T.tp0 <= t < T.k0:
        legenda(img, t, T.leg_app, T.dest_app, T.t_cel_sai)
    return img


# ---------- som (efeitos novos gerados aqui; som.py intocado) ----------
SR = som.SR
def sfx_fanfarra():
    out = np.zeros(int(1.5 * SR))
    def metal(notas, dur, g):
        n = int(dur * SR); tt = np.arange(n) / SR; x = np.zeros(n)
        for m in notas:
            for dt in (-0.08, 0.08): x += 2 * ((som.hz(m) * 2 ** (dt / 12) * tt) % 1) - 1
        cut = 900 + 3500 * np.exp(-tt * 5)
        y = np.zeros(n); blocos = 24; passo = n // blocos
        for i in range(0, n, passo):
            j = min(n, i + passo); y[i:j] = som.lp(x[i:j], float(cut[i]))
        return y * som.env(n, 0.012, 0.5, 0.65, 0.08) * g / len(notas)
    som.por(out, metal([67, 71, 74], 0.16, 0.5), 0.0); som.por(out, metal([67, 71, 74], 0.16, 0.5), 0.17)
    som.por(out, metal([72, 76, 79, 84], 1.1, 0.6), 0.34)
    som.por(out, som.grave() * 0.7, 0.34)
    return np.tanh(out * 1.4) * 0.7

def sfx_liga():
    n = int(0.12 * SR); tt = np.arange(n) / SR
    return (som.lp(np.random.default_rng(1).standard_normal(n), 400) * np.exp(-tt * 40) * 0.9 + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 30) * 0.6) * 0.6

def sfx_brilho():
    out = np.zeros(int(0.9 * SR)); tt = np.arange(int(0.35 * SR)) / SR
    for i, m in enumerate((84, 88, 91, 96, 100, 103)): som.por(out, np.sin(2 * np.pi * som.hz(m) * tt) * np.exp(-tt * 12) * 0.16, i * 0.045)
    return out

def _vozes(dur, vogal, f0s, glide, seed):
    rng = np.random.default_rng(seed); n = int(dur * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for f0 in f0s:
        f = f0 * (1 + glide * (tt / dur)) * (1 + 0.01 * np.sin(2 * np.pi * rng.uniform(4, 6) * tt))
        x += (2 * ((np.cumsum(f) / SR + rng.uniform(0, 1)) % 1) - 1) * rng.uniform(0.6, 1.0)
    f1, f2 = vogal
    y = som.bp(x, f1 * 0.8, f1 * 1.25) + 0.6 * som.bp(x, f2 * 0.85, f2 * 1.2)
    y += som.bp(np.random.default_rng(seed + 1).standard_normal(n), 300, 2500) * 0.25 * len(f0s) ** 0.5
    return y / (np.abs(y).max() + 1e-9)

def sfx_ohh():
    """Plateia fazendo 'ôôô' (decepção): vozes com 'o', tom caindo."""
    rng = np.random.default_rng(5); f0s = list(rng.uniform(150, 290, 16))
    y = _vozes(1.1, (460, 820), f0s, -0.22, 5); n = len(y)
    return y * som.env(n, 0.12, 0.6, 0.55, 0.3) * 0.5

def sfx_vibra():
    """Plateia vibrando ('êê!') + palmas."""
    rng = np.random.default_rng(8); f0s = list(rng.uniform(190, 360, 18))
    y = _vozes(1.6, (560, 1900), f0s, 0.10, 8); n = len(y)
    y = y * som.env(n, 0.06, 1.2, 0.5, 0.4) * 0.42
    som.por(y, som.palmas(1.6, 13) * 0.9, 0.05); return y

def sfx_rufar(dur):
    n = int(dur * SR); out = np.zeros(n); rng = np.random.default_rng(4); t = 0.0
    while t < dur - 0.03:
        m = int(0.04 * SR); c = som.bp(rng.standard_normal(m), 1400, 6000) * np.exp(-np.arange(m) / SR * 70)
        som.por(out, c, t, 0.25 + 0.6 * (t / dur)); t += 1 / 26
    return out * 0.7

def sfx_cortina():
    n = int(0.45 * SR); x = som.lp(np.random.default_rng(6).standard_normal(n), 900)
    return x * np.sin(np.linspace(0, np.pi, n)) ** 1.5 * 0.5

def audio(saida):
    ev = []
    if T.g == "G1":
        ev += [(0.0, sfx_fanfarra(), -3)] + [(0.05 * k * 2.2, sfx_liga(), -10) for k in range(3)]
        ev += [(0.32, sfx_brilho(), -8), (0.34, sfx_vibra(), -10), (T.t_voa, "whoosh", -10), (T.t_carimbo + 0.08, "pop", -3),
               (T.t_carimbo + 0.1, "grave", -12), (T.t_fim_carimbo, "pop", -9)]
    else:
        ev += [(0.0, "clique", -4)] + [(float(x), "tique", -6) for x in np.arange(0.0, T.t_sai_gancho - 0.1, 0.5)]
    ev += [(T.t_sai_gancho - 0.12, "whoosh", -10), (T.t_od1 - 0.1, "clique", -8), (T.t_q - 0.2, "whoosh", -13)]
    ev += [(x, "pop", -5) for x in T.t_op] + [(T.t_pausa, "bip", -10)]
    ev += [(x, "tique", -1) for x in T.n] + [(T.t_buz, "buzina", -4)]
    for l in ERRADAS:
        o = T.ver[l][1]; ev += [(o, "whoosh_desce", -8), (o + 0.05, sfx_ohh(), -9 if l == ERRADAS[0] else -11)]
    b_o = T.ver[ERRADAS[1]][1]; rr0 = b_o + 0.55
    if T.r0 - rr0 > 0.25: ev += [(rr0, sfx_rufar(T.r0 - rr0), -9)]
    ev += [(T.r0, "acerto", -2), (T.r0 + 0.05, sfx_vibra(), -5), (T.r0 + 0.02, sfx_brilho(), -9), (T.t_m, "whoosh", -13)]
    ev += [(T.t_it[0], "pop", -7), (T.t_it[2], "pop", -4), (T.t_selo, sfx_brilho(), -10)]
    ev += [(T.tp0, "whoosh", -9), (T.t_zB, "whoosh", -14), (T.t_toque, "clique", -5), (T.t_troca + 0.05, "notificacao", -4), (T.t_anel, "bip", -13)]
    ev += [(T.k0, "pop", -6), (T.k0 + 0.1, "palmas", -11), (T.t_cta - 0.32, sfx_cortina(), -8), (T.t_cta + 1.95, "clique", -5)]
    sem = [(T.t_rel0, T.t_buz + 0.45)]
    if T.r0 - rr0 > 0.25: sem.append((rr0, T.r0))
    tr = som.trilha(T.dur, estilo="auditorio", calmo=[(T.tp0, T.k0)], sem_batida=sem, impactos=[T.r0] + ([0.34] if T.g == "G1" else []),
                    subidas=[(T.t_rel0 - 0.3, T.t_buz)])
    return som.mixar(saida, T.dur, voz=T.tp.get("audio"), trilha_=tr, sfx=ev)


# ---------- provas ----------
def confere_area():
    """Apresentador inteiro dentro de x 90–990 / y 300–1500 em todos os quadros (passo de 0,1 s)."""
    pior = None
    for i in range(int(T.dur * 10)):
        t = i / 10; b = caixa_apresentador(t)
        if b and (mm.fora_da_area(b) or b[2] > 928): pior = (t, b); break          # 928: fora da coluna de ícones do Reels
        recado = (T.t_pausa <= t < T.t_rel0) or any(T.ver[l][1] <= t < T.r0 for l in ERRADAS)
        if b and b[1] < (FAIXA_Y + 44 if recado else ITEM_Y[-1] + ITEM_H[-1] + 6) and b[0] < LIN_X0 + LIN_W: pior = (t, b, "cobre texto do telão"); break
    assert pior is None, f"apresentador fora da área: {pior}"
    assert _confere_32() < 6, f"emenda da tela 32 com a rolagem/ diferente demais ({_confere_32():.1f})"

def momentos():
    v0, v1 = ERRADAS
    return [("1o quadro", 0.0), ("abertura", 0.4), ("titulo", 1.0), ("valendo", T.t_voa + 0.35), ("gancho", T.h0 + 3.6),
            ("moto do quiz", T.t_od1 + 0.2), ("pergunta", T.t_q2 + 0.3), ("pausa", T.t_pausa + 0.6),
            ("conta 3", T.n[0] + 0.15), ("conta 2", T.n[1] + 0.15), ("conta 1", T.n[2] + 0.15), ("buzina", T.t_buz + 0.1),
            ("A nao", T.ver[v0][1] + 0.5), ("B quase", T.ver[v1][1] + 0.45), ("C comemora", T.r0 + 0.3), ("C pulo", T.r0 + 0.75),
            ("itens", T.t_it[2] + 0.6), ("selo", T.t_selo + 0.5), ("celular entra", T.tp0 + 0.3), ("celular inteiro", T.tp0 + 0.9),
            ("app modelo", T.t_seta + 0.3), ("app aviso", T.t_troca + 0.4), ("app anel", T.t_anel + 0.4),
            ("comenta", T.k0 + 1.0), ("tchau", T.t_cta - 0.15), ("cta entra", T.t_cta + 0.2), ("cta", T.t_cta + 3.2)]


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
        print(f"duração {T.dur:.2f} s · CTA {T.t_cta:.2f}")
        return
    confere_area()
    os.makedirs(voz.PECAS, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    wav = audio(os.path.join(TMP, f"audio-{g}.wav"))
    mm.render(base + ".mp4", T.dur, desenha, audio=wav)
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3, colunas=10)
    chave = [("1º quadro", 0.0), ("abertura", 1.0), ("quiz", T.t_pausa + 0.6), ("apresentador", T.r0 + 0.75), ("celular inteiro", T.tp0 + 0.9),
             ("app: aviso", T.t_anel + 0.4), ("comenta", T.k0 + 1.0), ("CTA", T.t_cta + 3.2)]
    mm.folha_recortes([desenha(t) for _, t in chave], base + " - recortes.jpg", rotulos=[r for r, _ in chave])
    print(f"{base}.mp4  {T.dur:.2f} s  ({'voz real' if T.tp['real'] else 'tempo estimado, sem voz'})")


if __name__ == "__main__":
    main()
