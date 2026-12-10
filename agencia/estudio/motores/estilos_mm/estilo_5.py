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

Estética FIXA da série (regra do Léo, 10/12; fica fora do EP): vinheta "Quiz do MinhaMoto" no alto (moto do logo em cima,
título embaixo, vidro escuro com borda azul, brilho que passa), telão com borda de LED (a pergunta, as opções e a contagem
3-2-1), embaixo dele um palco de verdade (piso brilhante com reflexo, plataforma redonda iluminada, luz de chão, refletores,
plateia de costas) e o apresentador no centro: capacete de viseira fechada, jaqueta com o logo MinhaMoto no peito, luvas,
manga comprida (sem rosto, sem pele), luz de recorte dos refletores e reflexo no piso. O app aparece só como tela REAL dentro do celular do mm.py.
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
    numero=1,                                                     # número do episódio (não aparece na tela)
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
    gat_app=dict(modelo="modelo", toque=("e", 0), anel="avisa"),  # toque cedo: o aviso fica ≥ 2,4 s pra ler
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
PLACA = (250, 306, 830, 440)        # vinheta do programa no alto (moto em cima, título embaixo; some no 1:1, aceito)
# O telão é desenhado nas coordenadas "de projeto" abaixo (TE/TI, LIN_Y, FAIXA_Y…) numa camada própria e depois reduzido
# (K_T) e encaixado logo abaixo da vinheta: sobra palco embaixo para o apresentador.
TE = (96, 432, 984, 1088)           # telão: moldura (coordenadas de projeto)
TI = (120, 456, 960, 1064)          # telão: tela
K_T, TE_Y = 0.92, 454               # escala do telão e topo da moldura no quadro
def tq(x, y): return CX + (x - CX) * K_T, TE_Y + (y - TE[1]) * K_T          # projeto -> quadro
TEQ = (*tq(TE[0], TE[1]), *tq(TE[2], TE[3]))                                # moldura no quadro (≈ 132, 454, 948, 1058)
CANV = (0, 250, W, 1190)            # trecho do projeto que vai pra camada do telão
LEG_Y, LEG_Y_GANCHO = 474, 488      # legenda no app (acima do celular) e no gancho (no alto do telão), no quadro
LIN_X0, LIN_W, LIN_H = 160, 760, 108
LIN_Y = (628, 744, 860)             # topo de cada opção
TOPO_C = 486                        # topo da certa quando vira cabeçalho da resposta
FAIXA_Y = 1016                      # faixa de recado do telão (pausa, vereditos, contagem)
PAREDE, PISO = 1168, 1536           # fundo do palco (rodapé de LED) / borda da frente (ribalta, fora da área)
PLAT = (540, 1484, 252, 34)         # plataforma redonda iluminada: centro e raios (o apresentador pisa no centro)
AP_X, AP_Y, AP_X_APP = 540, 1482, 822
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

LAMP_TELAO = _perimetro(TE[0] + 12, TE[1] + 12, TE[2] - 12, TE[3] - 12, 30, 20)     # LEDs da borda do telão (projeto)
LAMP_RIBALTA = [(60 + i * 64, PISO + 12) for i in range(16)]                      # ribalta (quadro, fora da área)
LAMP_PLAT = [(PLAT[0] + PLAT[2] * 0.985 * math.cos(a), PLAT[1] + 12 + PLAT[3] * math.sin(a))
             for a in np.linspace(math.radians(8), math.radians(172), 19)]        # LEDs da frente da plataforma

def _cilindro(d, S, cx, cy, rx, ry, h, topo, face, aro=None, esp=2):
    d.ellipse(((cx - rx) * S, (cy + h - ry) * S, (cx + rx) * S, (cy + h + ry) * S), fill=face)
    d.rectangle(((cx - rx) * S, cy * S, (cx + rx) * S, (cy + h) * S), fill=face)
    d.ellipse(((cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S), fill=topo)
    if aro: d.arc(((cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S), 0, 180, fill=aro, width=esp * S)

@functools.lru_cache(maxsize=1)
def fundo():
    yy = np.arange(H, dtype=float)[:, None, None]; xx = np.arange(W, dtype=float)[None, :]
    c_topo, c_meio, c_base = np.array([2, 8, 22.]), np.array([8, 40, 92.]), np.array([5, 24, 56.])
    k1 = np.clip(yy / 900, 0, 1); k2 = np.clip((yy - 900) / 300, 0, 1)
    arr = c_topo * (1 - k1) + c_meio * k1; arr = arr * (1 - k2) + c_base * k2
    arr = np.repeat(arr, W, axis=1)
    arr *= (1 + 0.13 * np.sin(xx / 41.0) + 0.06 * np.sin(xx / 15.0 + 1.3))[:, :, None]          # dobras da cortina
    Y, X = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((X - CX) / 720.) ** 2 + ((Y - 760) / 820.) ** 2), 0, 1)[:, :, None] ** 2
    arr += g * np.array([14, 62, 150.]) * 0.75                                                    # clarão atrás do telão
    # piso do palco: escuro e brilhante, tábuas em perspectiva, reflexo do telão e poça de luz da plataforma
    kp = np.clip((yy - PAREDE) / (PISO - PAREDE), 0, 1)
    piso = np.repeat(np.array([12, 40, 88.]) * (1 - kp) + np.array([4, 14, 38.]) * kp, W, axis=1)
    for i in range(-10, 11):
        x0 = CX + i * 56; x1 = CX + i * 132
        xa = x0 + (x1 - x0) * kp[:, 0, 0]
        m = (np.abs(X - xa[:, None]) < 1.1) & (Y >= PAREDE) & (Y < PISO)
        piso[m] *= 0.72
    for yl in (1206, 1262, 1336, 1428):                                                           # juntas horizontais
        piso[yl:yl + 2] *= 0.8
    rt = np.clip(1 - np.sqrt(((X - CX) / 470.) ** 2 + ((Y - PAREDE - 40) / 120.) ** 2), 0, 1)[:, :, None] ** 1.6
    piso += rt * np.array([26, 92, 200.]) * 0.55                                                  # reflexo do telão
    for xr in (TEQ[0] + 40, TEQ[2] - 40):                                                         # reflexo das bordas de LED
        st = np.clip(1 - np.abs(X - xr) / 16., 0, 1) * np.clip(1 - (Y - PAREDE) / 230., 0, 1)
        piso += (st * (Y >= PAREDE))[:, :, None] * np.array([60, 120, 220.]) * 0.35
    gp = np.clip(1 - np.sqrt(((X - PLAT[0]) / 430.) ** 2 + ((Y - PLAT[1]) / 120.) ** 2), 0, 1)[:, :, None] ** 2
    piso += gp * np.array([30, 90, 190.]) * 0.45                                                  # poça de luz da plataforma
    fosso = np.repeat(np.array([3, 10, 26.]) * (1 - np.clip((yy - PISO) / 400, 0, 1)) + np.array([1, 4, 12.]) * np.clip((yy - PISO) / 400, 0, 1), W, axis=1)
    arr[PAREDE:PISO] = piso[PAREDE:PISO]; arr[PISO:] = fosso[PISO:]
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")

    def raios(d, S):
        for i in range(24):
            a0 = math.radians(i * 15 - 3.2); a1 = math.radians(i * 15 + 3.2); R = 1500
            d.polygon([(CX * S, 760 * S), ((CX + math.cos(a0) * R) * S, (760 + math.sin(a0) * R) * S),
                       ((CX + math.cos(a1) * R) * S, (760 + math.sin(a1) * R) * S)], fill=(120, 175, 255, 18))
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
        # rodapé do fundo do palco: degrau escuro com fita de LED
        d.rectangle((0, (PAREDE - 26) * S, W * S, PAREDE * S), fill=(5, 14, 34, 255))
        d.line((0, (PAREDE - 26) * S, W * S, (PAREDE - 26) * S), fill=(60, 110, 190, 160), width=2 * S)
        d.line((0, PAREDE * S, W * S, PAREDE * S), fill=(110, 185, 255, 230), width=3 * S)
        # luz de chão nas duas pontas da frente (de onde saem os fachos azuis)
        for x, s in ((70, 1), (1010, -1)):
            d.polygon([((x - 30) * S, (PISO - 6) * S), ((x + 30) * S, (PISO - 6) * S), ((x + 20 + 10 * s) * S, (PISO - 46) * S),
                       ((x - 20 + 10 * s) * S, (PISO - 46) * S)], fill=(18, 26, 44, 255), outline=(70, 96, 140, 255))
        # borda da frente e plataforma redonda (degrau largo + plataforma)
        d.line((0, PISO * S, W * S, PISO * S), fill=(82, 169, 254, 140), width=3 * S)
        d.rectangle((0, (PISO + 2) * S, W * S, (PISO + 26) * S), fill=(4, 12, 30, 255))
        cx, cy, rx, ry = PLAT
        _cilindro(d, S, cx, cy + 26, rx + 54, ry + 8, 22, (10, 30, 70, 255), (4, 12, 30, 255), (70, 130, 220, 200), 2)
        _cilindro(d, S, cx, cy, rx, ry, 24, (16, 48, 104, 255), (6, 18, 44, 255), (150, 210, 255, 255), 3)
        for (x, y) in LAMP_RIBALTA:
            d.ellipse(((x - 6) * S, (y - 6) * S, (x + 6) * S, (y + 6) * S), fill=(40, 70, 120, 255), outline=(20, 20, 24, 255), width=S)
    img.alpha_composite(aa(W, H, estrutura))
    # tampo da plataforma: brilho no centro (polido) e anel interno
    cx, cy, rx, ry = PLAT
    tampo = aa(2 * rx, 2 * ry, lambda d, S: (d.ellipse((0, 0, 2 * rx * S - 1, 2 * ry * S - 1), fill=(60, 130, 230, 70)),
                                             d.ellipse((rx * 0.18 * S, ry * 0.18 * S, rx * 1.82 * S, ry * 1.82 * S), outline=(120, 190, 255, 90), width=2 * S)))
    img.alpha_composite(tampo.filter(ImageFilter.GaussianBlur(2)), (cx - rx, cy - ry))
    return img

@functools.lru_cache(maxsize=1)
def brilho_plataforma():
    """Fita de LED da frente da plataforma, borrada (camada que pulsa por cima do cenário)."""
    cx, cy, rx, ry = PLAT; pad = 30
    lay = aa(2 * (rx + pad), 2 * (ry + pad) + 30, lambda d, S: d.arc((pad * S, (pad + 4) * S, (pad + 2 * rx) * S, (pad + 4 + 2 * ry) * S), 0, 180,
                                                                   fill=(120, 200, 255, 255), width=8 * S))
    return lay.filter(ImageFilter.GaussianBlur(9)), cx - rx - pad, cy - ry - pad

@functools.lru_cache(maxsize=1)
def telao_base():
    """Telão (coordenadas de projeto): moldura de metal escuro fina, fio azul por dentro, tela de LED. Sem lâmpadas."""
    w, h = TE[2] - TE[0], TE[3] - TE[1]
    lay = grad_ret(w, h, 46, (34, 48, 76), (8, 14, 30), borda=(70, 110, 180), esp=2)
    sh, pad, dy = mm.sombra_de(lay, 26, 0.65, 18)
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
    ox, oy = pad + TI[0] - TE[0], pad + TI[1] - TE[1]
    out.alpha_composite(tela, (ox, oy))
    out.alpha_composite(aa(tw + 8, th + 8, lambda d, S: d.rounded_rectangle((S, S, (tw + 7) * S, (th + 7) * S), 26 * S, outline=(120, 190, 255, 210), width=2 * S)),
                        (ox - 4, oy - 4))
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
def lampada(r, forca, cor=(150, 205, 255)):
    """Ponto de LED: núcleo branco, brilho azul (nada de lâmpada amarela)."""
    n = 2 * r; y, x = np.ogrid[-r:r, -r:r]; d = np.sqrt(x * x + y * y) / r
    a = np.clip(1 - d, 0, 1) ** 2.2 * 200 * forca; nucleo = np.clip((0.26 - d) / 0.08, 0, 1)
    rgb = np.zeros((n, n, 3)); rgb[:] = cor; rgb = rgb * (1 - nucleo[:, :, None]) + np.array([240, 248, 255.]) * nucleo[:, :, None]
    al = np.maximum(a, nucleo * 255 * min(1, forca + 0.2))
    return Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8), "RGBA")

def acende(img, pts, forcas, r):
    for (x, y), f in zip(pts, forcas):
        if f > 0.05:
            sp = lampada(r, 1.0 if f > 0.75 else 0.45); img.alpha_composite(sp, (int(x - r), int(y - r)))


# ---------- vinheta do programa: moto do logo em cima, "Quiz do MinhaMoto" embaixo (sem número de episódio) ----------
def _espacado(s, peso, tam, cor_por_letra, esp):
    """Linha com espaçamento entre letras (tracking), medida letra a letra na Poppins."""
    f = fonte(peso, tam); asc, desc = f.getmetrics()
    w = int(sum(larg(c, peso, tam) for c in s) + esp * (len(s) - 1)) + 8
    lay = novo(tam=(w, asc + desc + 8)); d = ImageDraw.Draw(lay); x = 4
    for i, c in enumerate(s):
        d.text((x, 4), c, font=f, fill=tuple(cor_por_letra(i)) + (255,)); x += larg(c, peso, tam) + esp
    b = lay.getbbox(); return lay.crop((b[0], b[1], b[2], b[3]))

TITULO = "Quiz do MinhaMoto"; _I_MARCA = TITULO.index("MinhaMoto")
def _cor_titulo(i): return AZUL_CLARO if i >= _I_MARCA else BRANCO

@functools.lru_cache(maxsize=1)
def titulo_placa():
    """Conteúdo da vinheta: moto do logo + filetes que somem nas pontas, título espaçado embaixo."""
    s = simbolo(92); t = _espacado(TITULO, 700, 40, _cor_titulo, 2.2)
    gap = 16; w = max(t.width, s.width + 2 * 120); h = s.height + gap + t.height
    lay = novo(tam=(w, h)); lay.alpha_composite(s, ((w - s.width) // 2, 0))
    fil = s.height // 2 + 2
    for lado in (-1, 1):
        n = 110; ln = np.zeros((3, n, 4), np.uint8); ln[..., :3] = AZUL_CLARO
        a = np.linspace(1, 0, n) if lado > 0 else np.linspace(0, 1, n); ln[..., 3] = (a * 210).astype(np.uint8)[None, :]
        im = Image.fromarray(ln, "RGBA"); x = (w + s.width) // 2 + 12 if lado > 0 else (w - s.width) // 2 - 12 - n
        lay.alpha_composite(im, (x, fil - 1))
        disco_ = aa(8, 8, lambda d, S: d.ellipse((0, 0, 8 * S - 1, 8 * S - 1), fill=AZUL_CLARO + (255,)))
        lay.alpha_composite(disco_, ((w + s.width) // 2 + 2 if lado > 0 else (w - s.width) // 2 - 10, fil - 4))
    lay.alpha_composite(t, ((w - t.width) // 2, s.height + gap)); return lay

@functools.lru_cache(maxsize=1)
def titulo_grande():
    s = simbolo(210); t1 = glifo("Quiz do", 800, 88, BRANCO); t2 = glifo("MinhaMoto", 800, 116, AZUL_CLARO)
    w = max(s.width, t1.width, t2.width); h = s.height + 26 + t1.height + 22 + t2.height
    lay = novo(tam=(w, h)); y = 0
    for im, gap in ((s, 26), (t1, 22), (t2, 0)): lay.alpha_composite(im, ((w - im.width) // 2, y)); y += im.height + gap
    return lay

@functools.lru_cache(maxsize=1)
def placa_base():
    """Vidro escuro com gradiente, fio de luz no alto, borda fina azul que acende em cima e apaga embaixo, halo suave."""
    w, h = PLACA[2] - PLACA[0], PLACA[3] - PLACA[1]; r = 34; pad = 26
    out = novo(tam=(w + 2 * pad, h + 2 * pad))
    halo = aa(w + 2 * pad, h + 2 * pad, lambda d, S: d.rounded_rectangle((pad * S, pad * S, (pad + w) * S, (pad + h) * S), r * S, outline=AZUL_CLARO + (255,), width=6 * S))
    halo = halo.filter(ImageFilter.GaussianBlur(11)); halo.putalpha(halo.getchannel("A").point(lambda v: int(v * 0.55)))
    out.alpha_composite(halo)
    vid = grad_ret(w, h, r, (22, 54, 118), (4, 12, 34)); vid.putalpha(vid.getchannel("A").point(lambda v: int(v * 0.94)))
    out.alpha_composite(vid, (pad, pad))
    borda = aa(w, h, lambda d, S: d.rounded_rectangle((S, S, (w - 1) * S, (h - 1) * S), r * S, outline=(140, 200, 255, 255), width=2 * S))
    ga = np.linspace(1.0, 0.35, h)[:, None]; ba = np.asarray(borda.getchannel("A"), float) * ga
    borda.putalpha(Image.fromarray(ba.astype(np.uint8))); out.alpha_composite(borda, (pad, pad))
    fio = aa(w, 6, lambda d, S: d.line((r * S, 3 * S, (w - r) * S, 3 * S), fill=(255, 255, 255, 70), width=S))
    out.alpha_composite(fio, (pad, pad + 4))
    return out, pad

@functools.lru_cache(maxsize=1)
def mascara_placa():
    w, h = PLACA[2] - PLACA[0], PLACA[3] - PLACA[1]
    return aa(w, h, lambda d, S: d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 34 * S, fill=(255, 255, 255, 255))).getchannel("A")

def reflexo_placa(img, q, forca):
    """Faixa de brilho diagonal que atravessa o vidro da vinheta (q de 0 a 1)."""
    w, h = PLACA[2] - PLACA[0], PLACA[3] - PLACA[1]; x = lerp(-140, w + 140, q)
    lay = aa(w, h, lambda d, S: d.polygon([((x - 30) * S, 0), ((x + 40) * S, 0), ((x - 20) * S, h * S), ((x - 90) * S, h * S)],
                                          fill=(255, 255, 255, int(70 * forca))), 1).filter(ImageFilter.GaussianBlur(6))
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), mascara_placa())); img.alpha_composite(lay, (PLACA[0], PLACA[1]))

def placa(img, t):
    """Vinheta fixa no alto durante o programa. Nasce em T.t_voa (o título grande voa do telão até ela)."""
    if t >= T.t_cta: return
    t0 = T.t_voa + 0.18 if T.g == "G1" else 0.0
    p = prog(t, t0, 0.35) if T.g == "G1" else 1.0
    if p <= 0: return
    k = 0.9 + 0.1 * mola(p); a = clamp(p * 3)
    cy = (PLACA[1] + PLACA[3]) / 2; base, pad = placa_base()
    halo = 0.85 + 0.15 * math.sin(t * 1.9)                                          # o halo azul respira devagar
    cola_centro(img, base, CX, cy, a * halo, k)
    tl = titulo_placa(); assert tl.width <= PLACA[2] - PLACA[0] - 40 and tl.height <= PLACA[3] - PLACA[1] - 16
    cola_centro(img, tl, CX, cy + 1, a, k)
    # reflexo que passa: logo que a vinheta nasce e depois a cada 4,5 s
    for c0 in [t0 + 0.1] + [t0 + 4.5 * i for i in range(1, 9)]:
        if 0 <= t - c0 < 0.8 and p >= 1: reflexo_placa(img, ease_io((t - c0) / 0.8), math.sin((t - c0) / 0.8 * math.pi))
        elif 0 <= t - c0 < 0.8: reflexo_placa(img, ease_io((t - c0) / 0.8), a * math.sin((t - c0) / 0.8 * math.pi))

# ---------- luz em movimento (1/4 da resolução, somada por cima) ----------
QW, QH = W // 4, H // 4

@functools.lru_cache(maxsize=1)
def _mascaras_luz():
    yy = np.linspace(0, H, QH)
    topo = np.clip(1.0 - (yy - 190) / 1750, 0.12, 1.0); base = np.clip((yy - 250) / 1100, 0.0, 1.0)
    def rgb(v):
        l = Image.fromarray((np.repeat(v[:, None], QW, 1) * 255).astype(np.uint8), "L"); return Image.merge("RGB", (l, l, l))
    m = Image.new("L", (QW, QH), 255); d = ImageDraw.Draw(m)
    d.rectangle(tuple(v / 4 for v in TEQ), fill=56); d.rectangle((PLACA[0] / 4, PLACA[1] / 4, PLACA[2] / 4, PLACA[3] / 4), fill=60)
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
    for i, (x, s) in enumerate(((76, 1), (1004, -1))):                             # luz de chão (fachos azuis subindo)
        a = math.pi - s * (0.50 + 0.26 * math.sin(t * 0.9 + i * 2.4))
        _feixe(d, x, PISO - 40, a, 1500, 0.07, AZUL_CLARO, int(66 * forca * liga(t, 2 + i)))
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
# APRESENTADOR: capacete com viseira escura fechada (sem rosto), luvas, manga comprida, jaqueta azul com o logo MinhaMoto
# no peito, tênis, microfone. Desenhado por quadro a partir de uma pose, em 2× e reduzido; depois leva luz de recorte
# (fria à esquerda, quente à direita), sombra lateral, sombra no chão e reflexo no piso.
# Ângulos dos braços: 0 = pendurado pra baixo; 90 = horizontal pra fora; 180 = pra cima (cada braço pro seu lado da tela).
# =====================================================================================================================
CASCO, CASCO_SOMBRA = (242, 246, 252), (176, 192, 220)
CALCA, CALCA_LUZ, SAPATO = (20, 42, 90), (64, 100, 168), (22, 24, 34)
LUVA, LUVA_LUZ = (38, 42, 56), (104, 114, 140)
JAQ, JAQ_SOMBRA, JAQ_LUZ = AZUL, AZUL_ESC, (120, 182, 255)
HIP_Y, SH_Y, OMB_X, CAB_Y = -152, -286, 62, -352
L1, L2, GROSS = 64, 60, 32
AP_LW, AP_LH, AP_OX, AP_OY = 540, 620, 270, 580          # camada (1×) e origem (pés) dentro dela

@functools.lru_cache(maxsize=1)
def capacete():
    """Capacete fechado: casco claro com sombra, faixa azul, viseira escura em degradê (nenhum rosto). Camada 2× + máscara da viseira."""
    S = 2; w, h = 128, 134; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    casco = (5 * S, 4 * S, (w - 5) * S, (h - 3) * S)
    m = Image.new("L", lay.size, 0); ImageDraw.Draw(m).ellipse(casco, fill=255)
    pint = Image.new("RGBA", lay.size, (0, 0, 0, 0)); dp = ImageDraw.Draw(pint)
    dp.ellipse(casco, fill=CASCO + (255,))
    dp.ellipse((50 * S, 6 * S, (w + 60) * S, (h + 40) * S), fill=CASCO_SOMBRA + (255,))            # lado na sombra
    dp.ellipse((42 * S, 0, (w + 40) * S, (h - 10) * S), fill=CASCO + (255,))
    dp.ellipse((-30 * S, 96 * S, (w + 30) * S, (h + 80) * S), fill=CASCO_SOMBRA + (255,))          # queixo
    dp.rectangle((57 * S, 0, 71 * S, 54 * S), fill=AZUL + (255,))                                  # faixa azul
    dp.rectangle((51 * S, 0, 54 * S, 54 * S), fill=AZUL_CLARO + (255,)); dp.rectangle((74 * S, 0, 77 * S, 54 * S), fill=AZUL_CLARO + (255,))
    dp.ellipse((20 * S, 14 * S, 46 * S, 30 * S), fill=(255, 255, 255, 255))                        # brilho do casco
    pint.putalpha(ImageChops.multiply(pint.getchannel("A"), m)); lay.alpha_composite(pint)
    d = ImageDraw.Draw(lay); d.ellipse(casco, outline=CONT + (255,), width=3 * S)
    vis = (12 * S, 50 * S, (w - 12) * S, 96 * S)
    d.rounded_rectangle(vis, 22 * S, fill=CONT + (255,))
    mv = Image.new("L", lay.size, 0); ImageDraw.Draw(mv).rounded_rectangle((15 * S, 53 * S, (w - 15) * S, 93 * S), 19 * S, fill=255)
    gy = np.linspace(0, 1, h * S)[:, None, None]
    grad = (np.array([28, 44, 84.]) * (1 - gy) + np.array([4, 6, 16.]) * gy).repeat(w * S, axis=1)
    gimg = Image.fromarray(grad.astype(np.uint8), "RGB").convert("RGBA"); gimg.putalpha(mv); lay.alpha_composite(gimg)
    gl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    dg.polygon([(28 * S, 55 * S), (52 * S, 55 * S), (38 * S, 92 * S), (16 * S, 92 * S)], fill=(255, 255, 255, 54))
    dg.line((26 * S, 88 * S, 104 * S, 88 * S), fill=AZUL_CLARO + (150,), width=2 * S)
    gl.putalpha(ImageChops.multiply(gl.getchannel("A"), mv)); lay.alpha_composite(gl)
    d.rounded_rectangle((12 * S, 50 * S, (w - 12) * S, 96 * S), 22 * S, outline=CONT + (255,), width=3 * S)
    for i in range(3):                                                                              # respiro do queixo
        x = 54 + i * 8; d.rounded_rectangle((x * S, 108 * S, (x + 4) * S, 120 * S), 2 * S, fill=(120, 134, 160, 255))
    return lay, mv

def capacete_vivo(t):
    """Capacete + reflexo dos refletores correndo pela viseira."""
    base, mv = capacete(); lay = base.copy(); S = 2
    q = (t * 0.45) % 1.0; x = lerp(-10, 140, q)
    gl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    dg.polygon([(x * S, 53 * S), ((x + 9) * S, 53 * S), ((x - 6) * S, 93 * S), ((x - 15) * S, 93 * S)], fill=(255, 255, 255, 70))
    for k, (dx, dy) in enumerate(((84, 64), (96, 68))):                                            # dois pontinhos de luz quente
        f = 0.6 + 0.4 * math.sin(t * 3 + k)
        dg.ellipse(((dx - 3) * S, (dy - 2) * S, (dx + 3) * S, (dy + 2) * S), fill=QUENTE + (int(200 * f),))
    gl.putalpha(ImageChops.multiply(gl.getchannel("A"), mv)); lay.alpha_composite(gl)
    return lay

@functools.lru_cache(maxsize=1)
def logo_peito(): return simbolo(66)

def _mao(d, S, P, wr, u, ts, forma, esc):
    """Luva no pulso wr, dedos na direção u. ts = lado do polegar (+1/-1).
    Os dedos nascem lado a lado (indicador junto do polegar, na borda da mão): com um dedo só esticado ele fica na borda,
    com o polegar aparecendo — lê como "1"/apontar, nunca como dedo do meio. Dedos dobrados viram nós visíveis."""
    v = (-u[1], u[0])
    def Q(a, b): return (wr[0] + (u[0] * a + v[0] * b) * esc, wr[1] + (u[1] * a + v[1] * b) * esc)
    def rot(f):
        c, s_ = math.cos(math.radians(f)), math.sin(math.radians(f)); return (u[0] * c + v[0] * s_, u[1] * c + v[1] * s_)
    pecas = [("c", Q(15, 0), 16)]
    lado = (ts * 9.5, ts * 3.2, -ts * 3.2, -ts * 9.5); leque = (ts * 12, ts * 4, -ts * 4, -ts * 12); comp = (25, 27, 25, 20)
    ext = dict(aberta=(1, 1, 1, 1), relax=(1, 1, 1, 1), aponta=(1, 0, 0, 0), n1=(1, 0, 0, 0), n2=(1, 1, 0, 0), n3=(1, 1, 1, 0),
               pinca=(1, 0, 0, 0)).get(forma, (0, 0, 0, 0))
    abre = 1.9 if forma == "aberta" else (0.5 if forma == "relax" else 1.0)
    for i, (b, f, cp, e) in enumerate(zip(lado, leque, comp, ext)):
        if forma in ("aponta", "n1") and e: f, cp = ts * 3, 31
        b0 = Q(25, b)
        if forma == "pinca" and e:                                                  # indicador em gancho, ponta quase no polegar
            m1, m2 = Q(41, ts * 11), Q(47, ts * 23)
            pecas += [("l", b0, m1, 8.6), ("l", m1, m2, 8.2)]
        elif e:
            dv = rot(f * abre); L = cp * esc
            pecas.append(("l", b0, (b0[0] + dv[0] * L, b0[1] + dv[1] * L), 8.6))
        else:
            pecas.append(("c", Q(27, b * 0.95), 5.6))                                   # nó do dedo dobrado
    if forma == "pinca":                                                                # polegar subindo até quase tocar (o "quase")
        pecas.append(("l", Q(11, ts * 14), Q(26, ts * 26), 9)); pecas.append(("l", Q(26, ts * 26), Q(37, ts * 28), 8.6))
    elif forma in ("aberta", "relax"):
        dv = rot(ts * (62 if forma == "aberta" else 40)); b0 = Q(10, ts * 12); L = 19 * esc
        pecas.append(("l", b0, (b0[0] + dv[0] * L, b0[1] + dv[1] * L), 9))
    elif forma == "aponta":                                                             # polegar curto pro lado (na contagem ele fica dobrado)
        dv = rot(ts * 30); b0 = Q(12, ts * 12); L = 8 * esc
        pecas.append(("l", b0, (b0[0] + dv[0] * L, b0[1] + dv[1] * L), 9))
    else: pecas.append(("l", Q(10, ts * 12), Q(21, ts * 5), 9))
    for passo, cor, extra in ((0, CONT, 2.6), (1, LUVA, 0)):
        for p in pecas:
            if p[0] == "c":
                (x, y), r = p[1], (p[2] * esc + extra)
                d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=cor + (255,))
            else:
                (x0, y0), (x1, y1), w_ = p[1], p[2], p[3] * esc + 2 * extra
                d.line((x0 * S, y0 * S, x1 * S, y1 * S), fill=cor + (255,), width=max(1, int(w_ * S)))
                for (x, y) in ((x0, y0), (x1, y1)): d.ellipse(((x - w_ / 2) * S, (y - w_ / 2) * S, (x + w_ / 2) * S, (y + w_ / 2) * S), fill=cor + (255,))
    for p in pecas[1:]:                                                             # luz nos dedos (legível no escuro)
        if p[0] == "c":
            (x, y), r = p[1], p[2] * esc
            d.arc(((x - r * 0.7) * S, (y - r * 0.7) * S, (x + r * 0.7) * S, (y + r * 0.7) * S), 200, 300, fill=LUVA_LUZ + (255,), width=max(1, int(1.2 * esc * S)))
            continue
        (x0, y0), (x1, y1) = p[1], p[2]; ln = math.hypot(x1 - x0, y1 - y0)
        if ln > 9 * esc:
            nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln; o = 2.2 * esc * (1 if nx < 0 else -1)
            d.line(((x0 + nx * o) * S, (y0 + ny * o) * S, (x1 + nx * o) * S, (y1 + ny * o) * S), fill=LUVA_LUZ + (255,), width=max(1, int(1.6 * esc * S)))

def _microfone(d, S, centro, ang, esc=1.0):
    m = (math.sin(math.radians(ang)), -math.cos(math.radians(ang)))
    def at(k): return (centro[0] + m[0] * k * esc, centro[1] + m[1] * k * esc)
    a, b = at(-14), at(26)
    for cor, w_ in ((CONT, 16), ((30, 32, 40), 11)): d.line((a[0] * S, a[1] * S, b[0] * S, b[1] * S), fill=cor + (255,), width=int(w_ * esc * S))
    nx, ny = -m[1], m[0]; a2, b2 = (a[0] - nx * 2.5 * esc, a[1] - ny * 2.5 * esc), (b[0] - nx * 2.5 * esc, b[1] - ny * 2.5 * esc)
    d.line((a2[0] * S, a2[1] * S, b2[0] * S, b2[1] * S), fill=(96, 102, 120, 255), width=max(1, int(2 * esc * S)))     # brilho do cabo
    c0, c1 = at(16), at(22)
    for cor, w_ in ((CONT, 19), (AZUL, 14)): d.line((c0[0] * S, c0[1] * S, c1[0] * S, c1[1] * S), fill=cor + (255,), width=int(w_ * esc * S))
    c0, c1 = at(26), at(31)
    for cor, w_ in ((CONT, 21), ((196, 204, 220), 16)): d.line((c0[0] * S, c0[1] * S, c1[0] * S, c1[1] * S), fill=cor + (255,), width=int(w_ * esc * S))
    return at(43)

def _bola_mic(d, S, c, esc=1.0):
    r = 14 * esc; x, y = c
    d.ellipse(((x - r - 2.5) * S, (y - r - 2.5) * S, (x + r + 2.5) * S, (y + r + 2.5) * S), fill=CONT + (255,))
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(146, 154, 172, 255))
    d.ellipse(((x - r * 0.85) * S, (y - r * 0.95) * S, (x + r * 0.7) * S, (y + r * 0.6) * S), fill=(176, 184, 200, 255))
    for k in (-0.5, 0, 0.5):
        d.line(((x - r * 0.9) * S, (y + k * r) * S, (x + r * 0.9) * S, (y + k * r) * S), fill=(104, 112, 132, 255), width=S)
        d.line(((x + k * r) * S, (y - r * 0.9) * S, (x + k * r) * S, (y + r * 0.9) * S), fill=(104, 112, 132, 255), width=S)
    d.ellipse(((x - r * 0.6) * S, (y - r * 0.72) * S, (x - r * 0.12) * S, (y - r * 0.3) * S), fill=(240, 244, 252, 255))

@functools.lru_cache(maxsize=1)
def _luz_lateral():
    """Fator de sombra (luz principal vinda da esquerda) e deslocamentos das luzes de recorte, na camada 2×."""
    S = 2; xs = (np.arange(AP_LW * S) - AP_OX * S) / S
    f = 1 - 0.30 * np.clip((xs + 6) / 90.0, 0, 1) ** 1.3
    return f.astype(np.float32)[None, :, None]

def _recorte(lay):
    """Luz de recorte dos refletores: borda fria à esquerda/em cima, quente à direita; o lado direito do corpo fica na sombra."""
    arr = np.asarray(lay).astype(np.float32); A = arr[..., 3] / 255.0
    rgb = arr[..., :3] * _luz_lateral()
    fria = A * (1 - np.roll(np.roll(A, 9, axis=1), 6, axis=0))
    quente = A * (1 - np.roll(np.roll(A, -8, axis=1), 5, axis=0))
    rgb += (np.array([186, 226, 255], np.float32) - rgb) * (fria * 0.9)[..., None]
    rgb += (np.array(QUENTE, np.float32) - rgb) * (quente * 0.6)[..., None]
    arr[..., :3] = rgb.clip(0, 255); return Image.fromarray(arr.astype(np.uint8), "RGBA")

def desenha_apresentador(p, t=0.0):
    """Camada RGBA (AP_LW×AP_LH, pés em AP_OX/AP_OY) da pose p."""
    S = 2; lay = Image.new("RGBA", (AP_LW * S, AP_LH * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    oy = -p["pula"]; resp = p.get("resp", 0.0); ag = p.get("agacha", 0.0) * 16
    def P(x, y): return (AP_OX + x, AP_OY + y + oy)
    def pp(pts): return [(P(x, y)[0] * S, P(x, y)[1] * S) for x, y in pts]
    def lin(a, b, w_, cor, out=True, luz=None):
        (x0, y0), (x1, y1) = P(*a), P(*b)
        for c, ww in (((CONT, w_ + 6),) if out else ()) + ((cor, w_),):
            d.line((x0 * S, y0 * S, x1 * S, y1 * S), fill=c + (255,), width=int(ww * S))
            for (x, y) in ((x0, y0), (x1, y1)): d.ellipse(((x - ww / 2) * S, (y - ww / 2) * S, (x + ww / 2) * S, (y + ww / 2) * S), fill=c + (255,))
        if luz:                                                                     # fio de luz no lado de cima/esquerda
            ln = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln
            if nx + ny > 0: nx, ny = -nx, -ny
            o = w_ * 0.28; k0, k1 = 0.12, 0.88
            d.line(((x0 + (x1 - x0) * k0 + nx * o) * S, (y0 + (y1 - y0) * k0 + ny * o) * S,
                    (x0 + (x1 - x0) * k1 + nx * o) * S, (y0 + (y1 - y0) * k1 + ny * o) * S), fill=luz + (255,), width=int(w_ * 0.18 * S))
    # pernas e tênis
    yq = HIP_Y + ag; fx = 27 + 18 * p.get("abre", 0.0)
    for s in (-1, 1):
        lin((s * 25, yq), (s * (fx - 1), -24), 44, CALCA, luz=CALCA_LUZ if s < 0 else None)
        (kx, ky) = P(s * (fx + 24) / 2, (yq - 24) / 2 + 6)                           # vinco do joelho
        d.arc(((kx - 9) * S, (ky - 4) * S, (kx + 9) * S, (ky + 4) * S), 200, 340, fill=(8, 22, 54, 255), width=2 * S)
        (x, y) = P(s * (fx + 6), -11)
        x += s * 4
        d.rounded_rectangle(((x - 33) * S, (y - 15) * S, (x + 33) * S, (y + 12) * S), 13 * S, fill=CONT + (255,))
        d.rounded_rectangle(((x - 30) * S, (y - 12) * S, (x + 30) * S, (y + 7) * S), 11 * S, fill=SAPATO + (255,))
        d.rounded_rectangle(((x - 31) * S, (y + 4) * S, (x + 31) * S, (y + 10) * S), 3 * S, fill=(214, 222, 236, 255))
        d.line(((x - 8 * s - 6) * S, (y - 6) * S, (x - 8 * s + 6) * S, (y - 6) * S), fill=AZUL_CLARO + (255,), width=2 * S)
    # tronco: jaqueta azul (gola canelada com fio limão, barra escura, costuras), logo MinhaMoto grande no peito
    by = -resp + ag
    tronco = [(-55, HIP_Y + ag), (-58, -214 + by), (-66, -262 + by), (-60, -289 + by), (-34, -303 + by), (34, -303 + by),
              (60, -289 + by), (66, -262 + by), (58, -214 + by), (55, HIP_Y + ag)]
    d.polygon(pp(tronco), fill=JAQ + (255,), outline=CONT + (255,), width=3 * S)
    d.polygon(pp([(-55, HIP_Y + ag), (55, HIP_Y + ag), (57, HIP_Y - 16 + ag), (-57, HIP_Y - 16 + ag)]), fill=JAQ_SOMBRA + (255,))
    for xr in range(-48, 50, 8):
        d.line(tuple(pp([(xr, HIP_Y - 14 + ag)])[0] + pp([(xr, HIP_Y - 2 + ag)])[0]), fill=(0, 70, 170, 255), width=S)
    for s in (-1, 1):
        d.line(tuple(pp([(s * 30, -300 + by)])[0] + pp([(s * 50, -232 + by)])[0]), fill=(18, 96, 210, 255), width=2 * S)
    d.polygon(pp(tronco), outline=CONT + (255,), width=3 * S)
    lg = logo_peito(); (x, y) = P(0, -236 + by)
    lay.alpha_composite(lg.resize((lg.width * S, lg.height * S), Image.LANCZOS), (int((x - lg.width / 2) * S), int((y - lg.height / 2) * S)))
    (x, y) = P(0, -301 + by)
    d.ellipse(((x - 33) * S, (y - 11) * S, (x + 33) * S, (y + 11) * S), fill=NAVY + (255,), outline=CONT + (255,), width=2 * S)
    d.arc(((x - 29) * S, (y - 8) * S, (x + 29) * S, (y + 8) * S), 10, 170, fill=LIMAO + (255,), width=2 * S)
    # capacete
    cap = capacete_vivo(t); g = p.get("cab", 0.0)
    if abs(g) > 0.2: cap = cap.rotate(g, resample=Image.BICUBIC, expand=True)
    (x, y) = P(p.get("cab_dx", 0.0), CAB_Y + by + p.get("aceno_cab", 0.0))
    lay.alpha_composite(cap, (int(x * S - cap.width / 2), int(y * S - cap.height / 2)))
    # braços (por cima do corpo): ombro, braço, cotovelo, antebraço, punho com faixa azul clara, luva e microfone
    for lado, sgn, ts in (("e", -1, 1), ("d", 1, -1)):
        t1, t2 = math.radians(p[lado + "1"]), math.radians(p[lado + "2"])
        sh = (sgn * OMB_X, SH_Y + by); el = (sh[0] + sgn * math.sin(t1) * L1, sh[1] + math.cos(t1) * L1)
        u = (sgn * math.sin(t2), math.cos(t2)); wr = (el[0] + u[0] * L2, el[1] + u[1] * L2)
        lin(sh, el, GROSS + 2, JAQ, luz=JAQ_LUZ); lin(el, wr, GROSS - 2, JAQ, luz=JAQ_LUZ)
        lin((wr[0] - u[0] * 12, wr[1] - u[1] * 12), (wr[0] - u[0] * 2, wr[1] - u[1] * 2), GROSS, JAQ_SOMBRA, out=False)
        a0, a1 = (wr[0] - u[0] * 9, wr[1] - u[1] * 9), (wr[0] - u[0] * 6, wr[1] - u[1] * 6)
        vx, vy = -u[1], u[0]; (xa, ya), (xb, yb) = P(a0[0] + vx * 13, a0[1] + vy * 13), P(a0[0] - vx * 13, a0[1] - vy * 13)
        d.line((xa * S, ya * S, xb * S, yb * S), fill=AZUL_CLARO + (255,), width=3 * S)
        forma = p["m" + lado]; esc = p.get("esc_" + lado, 1.0) * (1.25 if forma == "mic" else 1.5); wrp = P(*wr)
        if forma == "mic":
            centro = (wrp[0] + u[0] * 14 * esc, wrp[1] + u[1] * 14 * esc)
            bola = _microfone(d, S, centro, p.get("mic_ang", 0.0))
            _mao(d, S, P, wrp, u, ts, "mic", esc); _bola_mic(d, S, bola)
        else:
            _mao(d, S, P, wrp, u, ts, forma, esc)
    return _recorte(lay).resize((AP_LW, AP_LH), Image.LANCZOS)

# --- poses (cada uma é função do tempo local u desde o seu início) ---
BASE = dict(e1=14, e2=6, me="relax", d1=14, d2=-128, md="mic", mic_ang=-6, cab=0.0, cab_dx=0.0, pula=0.0, abre=0.0, agacha=0.0,
            esc_e=1.0, esc_d=1.0, aceno_cab=0.0)

def _pose(nome, u, kw):
    p = dict(BASE)
    if nome == "acena":    p.update(e1=130, e2=164 + 20 * math.sin(u * 10), me="aberta", cab=-6, esc_e=1.1)
    elif nome == "apresenta": p.update(e1=104, e2=118, me="aberta", cab=-4, esc_e=1.1)
    elif nome == "fala":   p.update(e1=44 + 8 * math.sin(u * 3.2), e2=100 + 10 * math.sin(u * 3.2 + 1), me="aberta")
    elif nome == "aponta": a = kw.get("ang", 140); p.update(e1=a - 8, e2=a + 4, me="aponta", cab=-6, esc_e=1.12)
    elif nome == "pensa":  p.update(e1=34, e2=-150, me="punho", cab=10, cab_dx=-3)
    elif nome == "pausa":  p.update(e1=66, e2=158, me="aberta", cab=-4, esc_e=1.15)
    elif nome == "conta":  p.update(e1=100, e2=172, me=kw["mao"], cab=-7, esc_e=1.18 + 0.3 * (1 - ease(clamp(u / 0.25))))
    elif nome == "nao":    p.update(e1=58, e2=160 + 18 * math.sin(u * 15), me="aponta", cab_dx=8 * math.sin(u * 13), cab=8 * math.sin(u * 13), esc_e=1.12)
    elif nome == "quase":  # "quase!": pinça grande perto do capacete, mão balançando (mais ou menos), corpo inclinado
        p.update(e1=64, e2=138 + 10 * math.sin(u * 9), me="pinca", cab=13, cab_dx=-6, esc_e=1.32, agacha=0.35)
    elif nome == "comemora":
        pulos = 17 * abs(math.sin(math.pi * u / 0.5)) if u < 1.0 else 0.0
        p.update(e1=144 + 5 * math.sin(u * 14), e2=170, me="punho", d1=138 - 6 * math.sin(u * 14), d2=-174, md="mic", mic_ang=-4,
                 pula=pulos, abre=1.0 if u < 1.0 else 0.4, agacha=0.5 * max(0, math.cos(math.pi * u / 0.5)) if u < 1.0 else 0.0)
    elif nome == "aponta_cel": p.update(e1=96, e2=104, me="aponta", cab=-8, esc_e=1.1)
    if nome not in ("comemora",):
        p["d2"] += 3 * math.sin(u * 2.1)                         # microfone vivo
    return p

TRANS = 0.3                                                       # duração da troca de pose (com easing)
def pose_ap(t):
    ks = T.poses; i = max(0, sum(1 for k in ks if k[0] <= t) - 1)
    t0, nome, kw = ks[i]; cur = _pose(nome, t - t0, kw)
    if i > 0 and t - t0 < TRANS:
        tp, np_, kp = ks[i - 1]; prev = _pose(np_, t - tp, kp); k = ease_io(ease_io((t - t0) / TRANS))
        out = {}
        for key, v in cur.items():
            if isinstance(v, str): out[key] = v if k > 0.5 else prev[key]
            else: out[key] = lerp(prev[key], v, k)
        cur = out
    # vivo: respira, transfere o peso e a cabeça acompanha a fala
    cur["resp"] = 2.4 * math.sin(t * 2.4)
    cur["agacha"] = cur.get("agacha", 0.0) + 0.12 * (0.5 + 0.5 * math.sin(t * 2.4 + 1.2))
    falando = any(w["t0"] <= t < w["t1"] for w in T.tp["palavras"])
    cur["aceno_cab"] = (2.2 * math.sin(t * 17) if falando else 0.0)
    return cur

def balanco(t):
    """Balanço contínuo do corpo (peso de um pé pro outro): deslocamento x e inclinação em graus."""
    return 3.0 * math.sin(t * 1.25), 1.1 * math.sin(t * 1.25 + 0.6)

def ap_estado(t):
    """(x dos pés, alpha, escala) do apresentador; None = fora de cena. No app ele fica nítido sobre o palco desfocado."""
    if t >= T.t_cta: return None
    if T.tp0 - 0.12 <= t < T.k0:
        if t >= T.t_ap_sai + 0.3: return None
        q = ease_io(prog(t, T.tp0 - 0.12, 0.45)); s = ease_io(prog(t, T.t_ap_sai, 0.3))
        return lerp(AP_X, AP_X_APP, q), 1 - s, 1.0 - 0.15 * s
    if t >= T.k0:
        p = prog(t, T.k0, 0.4); return AP_X, clamp(p * 4), 0.7 + 0.3 * mola(p)
    p = prog(t, 0.0, 0.45) if T.g == "G1" else 1.0
    return AP_X, clamp(p * 4 + 0.6), 0.8 + 0.2 * mola(p)

def camada_ap(t):
    """(camada final, x, y do canto) do apresentador no quadro, ou None."""
    e = ap_estado(t)
    if not e or e[1] <= 0.01: return None
    x, a, k = e; k *= AP_ESC; bx, ang = balanco(t)
    lay = desenha_apresentador(pose_ap(t), t)
    if abs(ang) > 0.05: lay = lay.rotate(ang, resample=Image.BICUBIC, center=(AP_OX, AP_OY))
    if abs(k - 1) > 0.003: lay = mm.escala(lay, k)
    return lay, x + bx - AP_OX * k, AP_Y - AP_OY * k, a, x + bx

@functools.lru_cache(maxsize=1)
def _sombra_pes():
    return aa(300, 60, lambda d, S: d.ellipse((30 * S, 18 * S, 270 * S, 44 * S), fill=(0, 4, 14, 200)), 1).filter(ImageFilter.GaussianBlur(7))

def apresentador(img, t, ja=None):
    c = ja or camada_ap(t)
    if not c: return
    lay, x0, y0, a, xp = c
    mm.brilho(img, xp, AP_Y - 220, 300, AZUL_CLARO, 0.2 * a)                       # luz de acompanhamento atrás dele
    cola(img, _sombra_pes(), xp - 150, AP_Y - 32, a)
    # reflexo no piso polido (invertido, achatado, some pra baixo)
    rf = lay.transpose(Image.FLIP_TOP_BOTTOM); hh = max(1, int(rf.height * 0.5)); rf = rf.resize((rf.width, hh), Image.BILINEAR)
    pe = int(AP_Y - y0); topo_rf = max(0, int((rf.height * 2 - pe) * 0.5))
    rf = rf.crop((0, topo_rf, rf.width, rf.height))
    fade = np.clip(1 - np.arange(rf.height) / 150.0, 0, 1) ** 1.5 * 0.2 * a
    al = (np.asarray(rf.getchannel("A"), np.float32) * fade[:, None]).astype(np.uint8); rf.putalpha(Image.fromarray(al))
    cola(img, rf, x0, AP_Y + 2)
    cola(img, lay, x0, y0, a)

def mascara_apresentador(t):
    """Máscara (pixels opacos) e canto do apresentador no quadro, pra provar que ele fica inteiro na área e não cobre texto."""
    c = camada_ap(t)
    if not c: return None
    lay, x0, y0, a, _ = c
    return lay.getchannel("A").point(lambda v: 255 if v > 40 else 0), x0, y0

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
    T.t_od0, T.t_od1 = T.t_sai_gancho + 0.2, pt(EP["gat_km"][1], 1) + 0.25       # o hodômetro já entra girando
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
    def pg(g, f): return pt(g[0], f, g[1]) if isinstance(g, tuple) else pt(g, f)
    tm = pg(ga["modelo"], 5)
    T.t_zB = min(tm - 0.3, max(T.tp0 + 1.25, tm - 0.6))                 # celular inteiro (≥ 1,25 s) e depois o zoom
    T.t_ap_sai = T.t_zB - 0.1
    T.t_seta = max(tm, T.t_zB + 0.45)
    T.t_toque = max(pg(ga["toque"], 5), T.t_seta + 0.45); T.t_troca = T.t_toque + 0.14
    T.t_anel = max(pg(ga["anel"], 5), T.t_troca + 0.5)
    T.k0 = voz.fala_t(tp, 6)[0]                                           # "Comenta a letra…" no telão
    T.t_cel_sai = T.k0 + 0.25                                             # o aviso fica mais tempo pra ler
    T.t_cta = pt(EP["gat_cta"], 6) - 0.1                                  # mm.cta entra em "E baixa o app…"
    T.dur = round(max(tp["dur"], T.t_cta + mm.CTA_DUR + 0.1, voz.fala_t(tp, 6)[1] + 1.0), 2)
    T.leg_app = _blocos_mao([p for p in pal if p["fala"] == 5], EP["legenda_app"], "app")
    T.dest_app = set(EP["destaque_app"].split("|"))
    T.leg_tam = 74                                                        # um corpo só pra todos os blocos
    while max(larg(" ".join(p["w"] for p in b), 800, T.leg_tam) for b in T.leg_gancho + T.leg_app) > mm.TX1 - mm.TX0 - 10: T.leg_tam -= 1
    # apresentador: (início, pose, parâmetros)
    ang_op = (150, 140, 118)                                             # a C (mais baixa) já com o braço baixo: a faixa da pausa entra logo depois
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
        ps += [(cit - 0.1, "aponta", dict(ang=(114, 110, 106)[lin_i[letra]])), (off, reacao, {})]   # baixo: a faixa do veredito está no ar
    ps += [(T.r0, "comemora", {}), (T.r0 + 1.25, "aponta", dict(ang=146)), (T.t_selo - 0.1, "aponta", dict(ang=134)),
           (T.tp0 - 0.12, "aponta_cel", {}), (T.k0, "aponta", dict(ang=142)), (pt("chutou", 6) + 0.1, "acena", {})]
    T.poses = sorted(ps, key=lambda x: x[0])
    ordem = [0, T.t_voa if g == "G1" else 0, T.t_sai_gancho, T.t_od0, T.t_q, T.t_q2, T.t_op[0], T.t_op[2], T.t_pausa, T.t_rel0, T.n[0], T.t_buz,
             a_c, a_o, b_c, b_o, T.r0, T.t_m, T.t_it[0], T.t_it[2], T.t_selo, T.tp0, T.t_ap_sai, T.t_zB, T.t_seta, T.t_toque, T.t_troca,
             T.t_anel, T.k0, T.t_cel_sai, T.t_cta, T.dur]
    assert all(a <= b for a, b in zip(ordem, ordem[1:])), ordem
    assert T.t_zB - T.tp0 >= 1.2, "o celular tem que aparecer inteiro antes do zoom"
    assert T.t_cel_sai - T.t_troca >= 2.3, "a tela do aviso tem que ficar limpa ≥ 2,3 s (tempo de ler o \"faltam\")"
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
        q = ease_io(prog(t, T.t_voa, 0.4)); cy1 = TE[1] + ((PLACA[1] + PLACA[3]) / 2 - TE_Y) / K_T   # centro da vinheta (projeto)
        k = lerp(1.0, simbolo(92).width / simbolo(210).width / K_T, q)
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
        for s, y, t0 in ((EP["comenta"][0], 486, T.t_cel_sai + 0.2), (EP["comenta"][1], 560, T.t_cel_sai + 0.36)):
            e = ease(prog(t, t0, 0.22))
            if e > 0: texto(img, s, CX, y + (1 - e) * 18, 700, 62, BRANCO, e, EP["destaque_comenta"], LIMAO, sombra=False)
        pecas_abc(img, t, T.t_cel_sai + 0.3, 850, ordem=(0, 1, 2), vel=0.3)
    contagem(img, t)
    varredura(img, t, T.t_sai_gancho - 0.12); varredura(img, t, T.k0 + 0.22)
    img.alpha_composite(telao_vidro(), (TI[0], TI[1]))
    acende(img, LAMP_TELAO, lamp_forcas(t, len(LAMP_TELAO)), 11)


@functools.lru_cache(maxsize=1)
def _disco_conta():
    return aa(380, 380, lambda d, S: d.ellipse((0, 0, 380 * S - 1, 380 * S - 1), fill=(4, 18, 50, 215), outline=AZUL_CLARO + (255,), width=6 * S))

# ---------- contagem 3-2-1 no telão (sem pódio): o número salta grande no meio e encolhe pro relógio da faixa de baixo ----------
def contagem(img, t):
    """Coordenadas de projeto (dentro da camada do telão)."""
    if not (T.t_rel0 <= t < T.t_rel1): return
    kc = ease(prog(t, T.t_rel0, 0.25)) * (1 - ease(prog(t, T.t_rel1 - 0.2, 0.2)))
    cy = FAIXA_Y - 6                                                               # relógio um pouco acima: o capacete fica livre
    if t < T.t_buz:
        i = max(0, sum(1 for x in T.n if t >= x) - 1); fr = clamp(1 - (t - T.n[0]) / max(0.01, T.t_buz - T.n[0]))
        dig = 3 - i if t >= T.n[0] else 3
        relogio(img, CX, cy, 38, dig, fr, (t - T.n[i]) / 0.28 if t >= T.n[0] else 1.0, kc, 0.7 + 0.3 * kc)
        # número grande: salta no centro do telão a cada tique e desce encolhendo até o relógio
        if t >= T.n[0]:
            dt = t - T.n[i]
            if dt < 0.5:
                q = ease_io(clamp((dt - 0.22) / 0.28)); a = clamp(dt / 0.06) * (1 - q)
                k = (0.6 + 0.4 * mola(clamp(dt / 0.22))) * lerp(1.0, 0.25, q)
                y = lerp(800, cy, q)
                mm.brilho(img, CX, y, int(260 * k) + 20, AZUL, 0.55 * a)
                cola_centro(img, _disco_conta(), CX, y, a, k)
                cola_centro(img, glifo(str(dig), 800, 250, BRANCO), CX, y + 4 * k, a, k)
    else:
        q = (t - T.t_buz) / (T.t_rel1 - T.t_buz); tr = 10 * math.sin((t - T.t_buz) * 70) * (1 - q)
        relogio(img, CX + tr, cy, 38, 1, 0.0, 1.0, kc, 0.7 + 0.3 * kc)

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
        x = x0 + vx * tt + 26 * math.sin(tt * 4 + ph); y = AP_Y + vy * tt + 1100 * tt * tt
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

def poe_telao(img, t):
    """Telão desenhado em coordenadas de projeto numa camada do tamanho do quadro, reduzido (K_T) e encaixado sob a vinheta."""
    cv = novo(); telao(cv, t)
    cv = cv.crop(CANV); w, h = cv.size
    cv = cv.resize((round(w * K_T), round(h * K_T)), Image.BICUBIC)
    x0, y0 = tq(CANV[0], CANV[1]); cola(img, cv, x0, y0)

def palco(t, com_apresentador=True):
    img = fundo().copy()
    for i, x in enumerate(REFLETORES):
        f = liga(t, i); mm.brilho(img, x, 207, 58, QUENTE, 0.95 * f); mm.disco(img, x, 205, 9, (255, 248, 230), 0.25 + 0.7 * f)
    gl, gx, gy = brilho_plataforma()                                                # fita de LED da plataforma respira
    festa = palmas_forca(t)
    cola(img, gl, gx, gy, 0.55 + 0.25 * math.sin(t * 2.2) + 0.2 * festa)
    mm.brilho(img, PLAT[0], PLAT[1] - 6, 260, AZUL_CLARO, 0.16 + 0.1 * festa)       # poça de luz em cima da plataforma
    acende(img, LAMP_PLAT, lamp_forcas(t + 0.6, len(LAMP_PLAT), 3, 5.0), 11)
    acende(img, LAMP_RIBALTA, lamp_forcas(t + 0.3, len(LAMP_RIBALTA), 2, 4.0), 16)
    placa(img, t); poe_telao(img, t)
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
def legenda(img, t, blocos, dest, fim_fase, y_leg=LEG_Y):
    for i, b in enumerate(blocos):
        fim = min(blocos[i + 1][0]["t0"] - 0.04 if i + 1 < len(blocos) else 1e9, b[-1]["t1"] + 0.45, fim_fase)
        if not (b[0]["t0"] - 0.04 <= t < fim): continue
        tam = T.leg_tam; x = W / 2 - larg(" ".join(p["w"] for p in b), 800, tam) / 2
        for p in b:
            dt = t - (p["t0"] - 0.04); lw = larg(p["w"], 800, tam)
            if dt >= 0:
                lp = _limpa(p["w"]); cor = AZUL_CLARO if lp == MARCA else (LIMAO if lp in dest else BRANCO)
                k = 0.86 + 0.14 * mola(clamp(dt / 0.22))
                texto(img, p["w"], x + lw / 2, y_leg + (1 - k) * tam * 0.5, 800, tam, cor, clamp(dt / 0.07), "", LIMAO, "m", True, k, 5)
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
    if T.tp0 <= t < T.t_cel_sai + 0.3: cena_celular(img, t)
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
        legenda(img, t, T.leg_gancho, T.dest_gancho, T.t_sai_gancho, LEG_Y_GANCHO)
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
def caixas_texto_telao(t):
    """Caixas (no quadro) do texto do telão que o apresentador não pode cobrir no tempo t."""
    cx = [(*tq(LIN_X0, TI[1]), *tq(LIN_X0 + LIN_W, 972))]                          # pergunta, opções, itens, "Comenta"
    faixa = (T.t_pausa <= t < T.t_rel0) or any(T.ver[l][1] <= t < T.r0 for l in ERRADAS)
    if faixa: cx.append((*tq(CX - 360, FAIXA_Y - 34), *tq(CX + 360, FAIXA_Y + 33)))   # caixa da letra (corpo 46)
    if T.t_rel0 <= t < T.t_rel1: cx.append((*tq(CX - 46, FAIXA_Y - 52), *tq(CX + 46, FAIXA_Y + 40)))
    return cx

def confere_area():
    """Apresentador inteiro dentro de x 90–990 / y 300–1500 (e fora da coluna do Reels, x ≤ 928) em todos os quadros
    (passo de 1/15 s) e sem cobrir texto do telão (pixel a pixel)."""
    pior = None
    for i in range(int(T.dur * 15)):
        t = i / 15; r = mascara_apresentador(t)
        if not r: continue
        m, x0, y0 = r; b = m.getbbox()
        if not b: continue
        bb = (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3])
        if mm.fora_da_area(bb) or bb[2] > 928: pior = (round(t, 2), bb); break
        if T.tp0 - 0.12 <= t < T.k0: continue                                         # no app o telão está desfocado atrás
        for c in caixas_texto_telao(t):
            sx0, sy0 = max(0, int(c[0] - x0)), max(0, int(c[1] - y0)); sx1, sy1 = min(m.width, int(c[2] - x0)), min(m.height, int(c[3] - y0))
            if sx1 > sx0 and sy1 > sy0 and m.crop((sx0, sy0, sx1, sy1)).getbbox():
                pior = (round(t, 2), bb, "cobre texto do telão", c); break
        if pior: break
    assert pior is None, f"apresentador fora da área: {pior}"
    assert _confere_32() < 6, f"emenda da tela 32 com a rolagem/ diferente demais ({_confere_32():.1f})"

def momentos():
    v0, v1 = ERRADAS
    return [("1o quadro", 0.0), ("abertura", 0.4), ("titulo", 1.0), ("valendo", T.t_voa + 0.35), ("gancho", T.h0 + 3.6),
            ("hodometro gira", T.t_od0 + 1.0), ("moto do quiz", T.t_od1 + 0.2), ("pergunta", T.t_q2 + 0.3), ("pausa", T.t_pausa + 0.6), ("conta pop", T.n[0] + 0.1),
            ("conta 3", T.n[0] + 0.15), ("conta 2", T.n[1] + 0.15), ("conta 1", T.n[2] + 0.15), ("buzina", T.t_buz + 0.1),
            ("A nao", T.ver[v0][1] + 0.5), ("B quase", T.ver[v1][1] + 0.45), ("C comemora", T.r0 + 0.3), ("C pulo", T.r0 + 0.75),
            ("itens", T.t_it[2] + 0.6), ("selo", T.t_selo + 0.5), ("celular entra", T.tp0 + 0.3), ("celular inteiro", T.tp0 + 0.9),
            ("app zoom", T.t_zB + 0.3), ("app modelo", T.t_seta + 0.3), ("app aviso", T.t_troca + 0.4), ("app anel", T.t_anel + 0.4),
            ("celular sai", T.t_cel_sai + 0.12),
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
