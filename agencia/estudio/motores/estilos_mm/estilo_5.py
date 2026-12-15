#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 5 · "Quiz do MinhaMoto" (Reels/TikTok ORGÂNICO, SÉRIE) · auditório 2D feito do zero.
Episódio com 3 PERGUNTAS de temas variados, placar com título por acertos e fecho de INTERAÇÃO (comentar, marcar, seguir).
Não é anúncio: nada de "Baixe", preço ou mm.cta.

    python estilo_5.py G1               -> pecas/ESTILOS-MM-Leo/R1-5 - Quiz 01 - G1.mp4 (+ folha.jpg e recortes.jpg)
    python estilo_5.py G1 --quadros     -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/estilo_5/G1/)
    python estilo_5.py G1 --sintetico   -> usa o tempo SINTÉTICO (_tmp/estilo_5/sintetico-R1-5-G1.json) e nenhuma voz
                                           (só pra montar antes de a narração existir; gera o JSON se faltar)

COMO FAZER UM EPISÓDIO NOVO (série de 20 a 30 quizzes)
  1. No voz.py, ROTEIROS[5] (ou um número novo): 12 falas sempre na MESMA estrutura
        0 gancho ("Quiz do MinhaMoto! Três perguntas. Conta quantas você acerta.")
        1 pergunta 1 ("Primeira. <pergunta> A: … B: … C: …")   2 "3… 2… 1…"   3 revelação 1 (+ explicação)
        4 pergunta 2                                            5 "3… 2… 1…"   6 revelação 2 (+ prova do app, opcional)
        7 pergunta 3 ("Última, a mais difícil. …")              8 "3… 2… 1…"   9 revelação 3
       10 placar ("Zero: … Uma: … Duas: … Acertou as três? …")  11 interação ("Comenta… marca… Segue o MinhaMoto…")
     Gere a voz (ElevenLabs, Gabriel) e rode `python alinhar.py 5 G1` (grava voz/R1-5-G1.json com o tempo de cada palavra).
  2. Troque SÓ o bloco EP logo abaixo: para cada pergunta, tema, linhas da pergunta (com a palavra que dispara cada linha),
     opções (cada item da lista = uma linha no telão), letra certa, linhas da explicação + gatilho, "ponto" opcional, e a tela
     do app opcional (tela real v1.0.2, rolagem, anel/seta em px da captura, legenda em blocos à mão). Placar: 4 títulos com
     os gatilhos. Interação: textos do telão e gatilhos. Fatos: só o que está na fala, conferidos.
  3. Rode `--quadros` e olhe; depois o render. Os asserts travam se a legenda não bater com a fala, se o telão estourar a
     altura, se o apresentador cobrir texto ou sair da área etc. Todo tempo de tela vem das palavras faladas: trocou a voz,
     tudo se reencaixa sozinho.

Estética FIXA da série (regra do Léo, 10/12; fica fora do EP): vinheta de vidro escuro no alto (moto do logo em cima,
"Quiz do MinhaMoto" embaixo, "MinhaMoto" azul claro, sem "#1"); telão com borda de LED azul (pergunta, opções, contagem
3-2-1, placar e interação); embaixo dele um palco de verdade (piso com reflexo, plataforma iluminada, refletores, plateia de
costas), sem pódio ABC; apresentador de capacete com viseira fechada, jaqueta azul com o logo no peito, luvas, sem pele.
Retenção: "Pergunta n/3" + três bolinhas de progresso no telão (a respondida fica limão com a letra certa = o espectador
confere e conta), opções entram quando são faladas, contagem com luz baixa / telão pulsando / tique, revelação com a certa
acendendo e as erradas apagando, giro do telão entre as fases (horizontal e vertical alternados).
Regra de texto: um texto por vez. O telão carrega a fala (sem legenda); a legenda falada só aparece na prova com o app.
"MinhaMoto" sempre azul claro; limão só em detalhe/palavra-chave; nunca caixa alta; texto de tela sem imperativo de "tu".
"""
import os, sys, math, re, json, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import mm, voz, som
from mm import (W, H, FPS, AZUL, AZUL_ESC, AZUL_CLARO, NAVY, NAVY2, PRETO, LIMAO, BRANCO, ALERTA,
                clamp, ease, ease_io, mola, lerp, prog, novo, cola, cola_centro, texto, larg, fonte)

N = 5
NOME = voz.ROTEIROS[N]["nome"]

# =====================================================================================================================
# EPISÓDIO: o único bloco que muda de um quiz para o outro.
# Gatilho = palavra da fala (sem pontuação; maiúsc./minúsc. tanto faz) que dispara a entrada na tela, procurada SÓ dentro
# da fala daquela fase; (palavra, n) = n-ésima ocorrência. Opções: disparam na letra falada ("A:", "B:", "C:").
# =====================================================================================================================
EP = dict(
    numero=1,
    gancho=dict(voa="Três",                                  # título grande voa pra vinheta; entra "3 perguntas"
                conte=("Conta", "Conte quantas você acerta", "acerta")),   # (gatilho, texto do telão, palavra em limão)
    perguntas=[
        dict(tema="grau",
             pergunta=[("Dar grau na rua é", "Dar"), ("infração de que tipo?", "infração")],
             opcoes=dict(A=["Leve"], B=["Média"], C=["Gravíssima"]), certa="C",
             explicacao=dict(linhas=["Multa e suspensão", "da carteira"], gatilho="Multa", destaque="suspensão"),
             ponto=dict(texto="Ponto pra quem marcou a C", gatilho="Ponto")),
        dict(tema="blitz / documento",
             pergunta=[("Na blitz, dá pra mostrar", "Na"), ("o documento da moto no celular?", "documento")],
             opcoes=dict(A=["Não, só impresso"], B=["Sim, o CRLV digital"], C=["Só a nota fiscal"]), certa="B",
             explicacao=dict(linhas=["O CRLV digital", "vale na blitz"], gatilho="CRLV", destaque="vale"),
             # prova do app: tela REAL (v1.0.2) dentro do celular do mm.py; px da captura já rolada (rolar=30, como no estilo_8)
             app=dict(tela="07-documentos", rolar=30, entra=("E", 0),
                      anel=(30, 682, 1149, 974), gat_anel="guardado",          # cartão "CRLV digital" (por fora, 16 px de folga)
                      seta=(504, 512), gat_seta="sua",                          # fim de "CG 160 Titan · 2022" (a sua moto)
                      legenda="E no MinhaMoto|ele fica guardado|junto com a sua moto.", destaque="guardado")),
        dict(tema="pneu", kicker="Última, a mais difícil",
             pergunta=[("Calibrar o pneu:", "Calibrar"), ("qual é o jeito certo?", "qual")],
             opcoes=dict(A=["Depois de rodar,", "com o pneu quente"], B=["Com o pneu frio"], C=["Tanto faz"]), certa="B",
             explicacao=dict(linhas=["Quente, a pressão sobe", "e engana o calibrador"], gatilho="Quente", destaque="engana")),
    ],
    # placar: (número, título, gatilho do número, gatilho do título); o último é a "festa"
    placar=[("0", "Garupa profissional", "Zero", "garupa"), ("1", "Piloto de domingo", "Uma", "piloto"),
            ("2", "Motoqueiro raiz", "Duas", "motoqueiro"), ("3", "Lenda do corredor", "Acertou", "Lenda")],
    # interação (fala 11): (texto do telão, gatilho, palavra em limão); o botão Seguir recebe o toque no gatilho "toque"
    interacao=dict(comenta=("Comente seu título", "Comenta", "título"), marca=("Marque o amigo que ia zerar", "marca", "zerar"),
                   segue="Segue", toque="jogar"),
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
AP_X, AP_Y, AP_X_APP = 540, 1482, 814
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

# ap_estado(t): definido mais abaixo (depende da cena do app do episódio)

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


# =====================================================================================================================
# QUIZ DE 3 PERGUNTAS (miolo novo, 15/12)
# =====================================================================================================================
PERG = EP["perguntas"]; NQ = len(PERG)
assert NQ == 3 and all(sorted(q["opcoes"]) == ["A", "B", "C"] and q["certa"] in "ABC" for q in PERG)
HDR_Y = 503                                  # centro do cabeçalho do telão (projeto)
Q_Y0, OP_GAP, CONT_MAX = 556, 8, 972         # topo da pergunta; nada de texto abaixo de CONT_MAX (o capacete fica livre)
OP_H = {1: 78, 2: 108}
OP_TX = 112; OP_TW = LIN_W - OP_TX - 26
Q_TAM = corpo_que_cabe([l for q in PERG for l, _ in q["pergunta"]], 700, 46, LIN_W)          # um corpo só pras perguntas
OP_TAM = corpo_que_cabe([l for q in PERG for ls in q["opcoes"].values() for l in ls], 700, 42, OP_TW)  # e um pras opções
Q_PASSO = int(Q_TAM * 1.24)
EXP_TAM = corpo_que_cabe([l for q in PERG for l in q["explicacao"]["linhas"]], 700, 50, LIN_W)

def _layout(qi):
    q = PERG[qi]; assert len(q["pergunta"]) <= 2, "pergunta com mais de 2 linhas não cabe no telão"
    y = Q_Y0 + len(q["pergunta"]) * Q_PASSO + 14; out = {}
    for l in "ABC":
        h = OP_H[len(q["opcoes"][l])]; out[l] = (y, h); y += h + OP_GAP
    assert y - OP_GAP <= CONT_MAX, (qi, y)
    return out
LAY = [_layout(i) for i in range(NQ)]
REG = None                                    # quando é lista, o telão anota as caixas de texto (projeto) pra conferência

def reg(caixa):
    if REG is not None and caixa: REG.append(tuple(caixa))
    return caixa

def tx(cv, s, cx, y, peso, tam, cor=BRANCO, a=1.0, dest="", cor_dest=LIMAO, k=1.0):
    if a <= 0.01: return
    assert larg(s, peso, tam) <= LIN_W + 40, s
    reg(texto(cv, s, cx, y, peso, tam, cor, a, dest, cor_dest, "m", False, k))

def cc(cv, lay, cx, cy, a=1.0, k=1.0, graus=0.0, registra=True):
    if a <= 0.01: return
    b = cola_centro(cv, lay, cx, cy, a, k, graus)
    if registra: reg(b)


# ---------- peças do telão ----------
@functools.lru_cache(maxsize=None)
def peca_letra(letra, tam, estado):
    if estado == "certa": c1, c2, cb, ct = (220, 255, 84), (176, 232, 0), BRANCO, NAVY
    elif estado == "apagada": c1, c2, cb, ct = (26, 44, 80), (13, 26, 52), (54, 76, 114), (104, 124, 158)
    else: c1, c2, cb, ct = AZUL_CLARO, AZUL_ESC, BRANCO, BRANCO
    lay = grad_ret(tam, tam, int(tam * 0.27), c1, c2, borda=cb, esp=max(3, tam // 34))
    g = glifo(letra, 800, int(tam * 0.66), ct); lay.alpha_composite(g, ((tam - g.width) // 2, (tam - g.height) // 2))
    return lay

@functools.lru_cache(maxsize=None)
def linha_opcao(qi, letra, estado):
    w, h = LIN_W, LAY[qi][letra][1]
    if estado == "certa": lay = grad_ret(w, h, 34, (46, 132, 250), (0, 90, 214), borda=LIMAO, esp=5)
    elif estado == "apagada": lay = grad_ret(w, h, 34, (10, 26, 56), (6, 18, 42), borda=(38, 58, 94), esp=2)
    else: lay = grad_ret(w, h, 34, (22, 80, 176), (12, 54, 134), borda=AZUL_CLARO, esp=3)
    lay.alpha_composite(peca_letra(letra, 66, estado), (16, (h - 66) // 2))
    if estado == "apagada": lay.alpha_composite(xis(40), (16 + 66 - 28, (h - 66) // 2 + 66 - 28))
    ls = PERG[qi]["opcoes"][letra]; cor = (118, 136, 166) if estado == "apagada" else BRANCO
    passo = int(OP_TAM * 1.18); alt = linha("Ag", 700, OP_TAM, cor).height
    y0 = (h - (passo * (len(ls) - 1) + alt)) // 2
    for i, l in enumerate(ls):
        assert larg(l, 700, OP_TAM) <= OP_TW, l
        lay.alpha_composite(linha(l, 700, OP_TAM, cor), (OP_TX - 6, y0 + i * passo))
    return lay

@functools.lru_cache(maxsize=None)
def chip(s, dest=""):
    return mm._pilula(s, 700, 30, (8, 30, 72), BRANCO, (22, 8), None, dest, AZUL_CLARO, AZUL_CLARO)

@functools.lru_cache(maxsize=None)
def bolinha(estado, txt, r=22):
    n = 2 * r + 4
    if estado == "ok": fill, bor, ct = LIMAO, BRANCO, NAVY
    elif estado == "atual": fill, bor, ct = AZUL, BRANCO, BRANCO
    else: fill, bor, ct = (10, 28, 64), (70, 110, 180), (130, 158, 204)
    lay = aa(n, n, lambda d, S: d.ellipse((2 * S, 2 * S, (n - 2) * S, (n - 2) * S), fill=fill + (255,), outline=bor + (255,), width=3 * S))
    g = glifo(txt, 800, int(r * 1.1), ct); lay.alpha_composite(g, ((n - g.width) // 2, (n - g.height) // 2)); return lay

DOT_X = [LIN_X0 + LIN_W - 24 - 58 * k for k in (2, 1, 0)]

@functools.lru_cache(maxsize=None)
def numero_grande(k):
    a = glifo(str(k + 1), 800, 230, BRANCO); b = glifo(f"/{NQ}", 700, 92, GELO)
    lay = novo(tam=(a.width + 14 + b.width, a.height)); lay.alpha_composite(a, (0, 0)); lay.alpha_composite(b, (a.width + 14, a.height - b.height - 6))
    return lay

@functools.lru_cache(maxsize=None)
def pilula_limao(s, tam=34):
    return mm._pilula(s, 700, tam, LIMAO, NAVY, (26, 10), None, "", NAVY, None)

@functools.lru_cache(maxsize=None)
def pilula_ponto(s, letra):
    p = mm._pilula(s, 700, 34, (8, 30, 72), BRANCO, (26, 12), None, letra, LIMAO, LIMAO)
    b = aa(64, 64, lambda d, S: d.ellipse((0, 0, 64 * S - 1, 64 * S - 1), fill=LIMAO + (255,)))
    g = glifo("+1", 800, 30, NAVY); b.alpha_composite(g, ((64 - g.width) // 2, (64 - g.height) // 2))
    lay = novo(tam=(64 + 14 + p.width, max(64, p.height))); lay.alpha_composite(b, (0, (lay.height - 64) // 2))
    lay.alpha_composite(p, (78, (lay.height - p.height) // 2)); return lay

@functools.lru_cache(maxsize=1)
def _disco_conta():
    return aa(300, 300, lambda d, S: d.ellipse((0, 0, 300 * S - 1, 300 * S - 1), fill=(4, 18, 50, 225), outline=AZUL_CLARO + (255,), width=6 * S))

def relogio(img, cx, cy, r, digito, frac, pulso, alpha=1.0, k=1.0):
    """Relógio pequeno do cabeçalho: disco + anel que esvazia + número que salta a cada tique."""
    if alpha <= 0.01: return
    n = 2 * r + 24; esp = max(6, r // 6)
    def f(d, S):
        c = n * S / 2
        d.ellipse((c - r * S, c - r * S, c + r * S, c + r * S), fill=(5, 22, 60, 255), outline=(40, 84, 160, 255), width=esp * S)
        if frac > 0.002: d.arc((c - r * S, c - r * S, c + r * S, c + r * S), -90, -90 + 360 * frac, fill=LIMAO + (255,), width=esp * S)
    cc(img, aa(n, n, f), cx, cy, alpha, k)
    cc(img, glifo(str(digito), 800, int(r * 1.2), BRANCO), cx, cy, alpha, k * (1 + 0.42 * (1 - ease(pulso)) if pulso < 1 else 1.0))


# ---------- linha do tempo (tudo vem do tempo das palavras) ----------
class Tempo: pass
_SINT = os.path.join(TMP, "sintetico-R1-5-G1.json")

def gera_sintetico(g="G1", ritmo=2.6, pausa=0.35):
    """Tempo SINTÉTICO no formato do alinhar.py: ~2,6 palavras/s, 0,35 s entre falas, '3… 2… 1…' com 1 s por número."""
    pal, fl, t = [], [], 0.2
    for k, f in enumerate(voz.falas(N, g)):
        ws = f.split(); t0 = t; conta = all(re.fullmatch(r"\d…", w) for w in ws)
        for i, w in enumerate(ws):
            d = 0.55 if conta else 1 / ritmo - 0.04
            pal.append(dict(w=w, t0=round(t, 3), t1=round(t + d, 3), fala=k)); t += 1.0 if conta else 1 / ritmo
            if not conta and w[-1] in ".!?:" and i < len(ws) - 1: t += 0.12
        t = pal[-1]["t1"] + pausa
        fl.append(dict(texto=f, t0=t0, t1=pal[-1]["t1"]))
    d = dict(palavras=pal, falas=fl, dur=round(pal[-1]["t1"] + 0.3, 3), voz="sintetico", modelo="-", alinhamento="sintetico")
    os.makedirs(TMP, exist_ok=True); json.dump(d, open(_SINT, "w", encoding="utf-8"), ensure_ascii=False, indent=1); return d

def carrega_tempos(g, sintetico):
    if sintetico:
        d = json.load(open(_SINT, encoding="utf-8")) if os.path.exists(_SINT) else gera_sintetico(g)
        d["audio"], d["real"] = None, False
    else:
        d = voz.tempos(N, g)
    esperado = voz.falas(N, g)
    assert [f["texto"] for f in d["falas"]] == esperado, \
        "o JSON de tempos não é deste roteiro (voz antiga?). Gere a voz nova + alinhar.py, ou rode com --sintetico."
    return d

def linha_do_tempo(g, sintetico=False):
    tp = carrega_tempos(g, sintetico); T = Tempo(); T.tp, T.g = tp, g; pal = tp["palavras"]
    def pt(s, f, o=0):
        if isinstance(s, tuple): s, o = s
        return voz.palavra_t(tp, s, fala=f, ocorrencia=o)
    def letra_t(f, l):
        return next(p["t0"] for p in pal if p["fala"] == f and p["w"] == l + ":")
    ft = lambda i: voz.fala_t(tp, i)
    T.t_cta = 1e9                                                     # (a vinheta fica até o fim: não há CTA de loja)
    # gancho
    T.t_voa = pt(EP["gancho"]["voa"], 0); T.t_tres = T.t_voa + 0.12
    T.t_conte = pt(EP["gancho"]["conte"][0], 0)
    # perguntas
    T.Q = []
    for k, q in enumerate(PERG):
        fq, fc, fr = 1 + 3 * k, 2 + 3 * k, 3 + 3 * k; Q = Tempo(); Q.k = k
        Q.sw = ft(fq)[0] - 0.06                                        # giro do telão (meio do giro)
        Q.t_lin = [pt(gat, fq) - 0.05 for _, gat in q["pergunta"]]; Q.t_q = Q.t_lin[0]
        Q.t_op = {l: letra_t(fq, l) - 0.05 for l in "ABC"}
        Q.n = [pt("3", fc), pt("2", fc), pt("1", fc)]; Q.c1 = ft(fc)[1]
        Q.r0 = ft(fr)[0] - 0.03                                        # revelação na 1ª palavra
        Q.ten0 = Q.n[0] - 0.35                                         # luz baixa
        ex = q["explicacao"]; Q.t_exp = pt(ex["gatilho"], fr) - 0.05; Q.t_sobe = max(Q.r0 + 0.55, Q.t_exp - 0.32); Q.t_exp = max(Q.t_exp, Q.t_sobe + 0.15)
        Q.t_ponto = pt(q["ponto"]["gatilho"], fr) - 0.05 if q.get("ponto") else None
        Q.fim = ft(fr + 1)[0] - 0.06                                   # = giro da fase seguinte
        if q.get("app"):
            ap = q["app"]; A = Tempo(); T.A = A; A.qi = k
            A.tp0 = pt(ap["entra"], fr) - 0.05
            A.t_zB = max(A.tp0 + 1.15, pt(ap["gat_anel"], fr) - 0.2); A.t_ap_sai = A.t_zB - 0.1
            A.t_anel = A.t_zB + 0.62
            A.t_seta = max(pt(ap["gat_seta"], fr), A.t_anel + 0.3)
            A.t_cel_sai = Q.fim + 0.12
            ws = [p for p in pal if p["fala"] == fr and p["t0"] >= A.tp0 - 0.01]
            T.leg_app = _blocos_mao(ws, ap["legenda"], "app"); T.dest_app = set(ap["destaque"].split("|"))
            assert ex and Q.t_exp < A.tp0 - 1.2, "a explicação precisa de tempo no telão antes do celular"
        T.Q.append(Q)
    assert hasattr(T, "A"), "o episódio precisa da prova com o app em uma das perguntas"
    # placar
    P = Tempo(); T.P = P; P.sw = ft(10)[0] - 0.06
    P.t_num = [pt(r[2], 10) - 0.05 for r in EP["placar"]]; P.t_tit = [pt(r[3], 10) - 0.05 for r in EP["placar"]]
    P.lenda = P.t_tit[-1]
    # interação
    C = Tempo(); T.C = C; C.sw = ft(11)[0] - 0.06; it = EP["interacao"]
    C.t_com = pt(it["comenta"][1], 11) - 0.05; C.t_mar = pt(it["marca"][1], 11) - 0.05; C.t_seg = pt(it["segue"], 11) - 0.05
    C.t_toque = max(pt(it["toque"], 11), C.t_seg + 0.7)
    T.dur = round(max(tp["dur"] + 0.2, ft(11)[1] + 3.3), 2)
    T.flips = [(T.Q[0].sw, "x"), (T.Q[1].sw, "y"), (T.Q[2].sw, "x"), (P.sw, "y"), (C.sw, "x")]
    T.leg_tam = 74
    while max(larg(" ".join(p["w"] for p in b), 800, T.leg_tam) for b in T.leg_app) > mm.TX1 - mm.TX0 - 10: T.leg_tam -= 1
    # apresentador: (início, pose, parâmetros)
    ps = [(0.0, "acena", {}), (T.t_voa, "apresenta", {}), (T.t_conte, "fala", {})]
    for k, Q in enumerate(T.Q):
        ps += [(Q.sw, "apresenta", {}), (Q.t_q, "aponta", dict(ang=146))]
        ps += [(Q.t_op[l], "aponta", dict(ang=a)) for l, a in zip("ABC", (148, 138, 126))]
        ps += [(Q.t_op["C"] + 0.75, "pensa", {})]
        ps += [(Q.n[i] - 0.06, "conta", dict(mao=m)) for i, m in enumerate(("n3", "n2", "n1"))]
        ps += [(Q.r0, "comemora", {}), (Q.r0 + 1.15, "aponta", dict(ang=144))]
        if k == T.A.qi: ps += [(T.A.tp0 - 0.12, "aponta_cel", {}), (T.A.t_cel_sai, "apresenta", {})]
    ps += [(P.sw, "apresenta", {})] + [(x, "aponta", dict(ang=a)) for x, a in zip(P.t_num, (146, 140, 134, 128))]
    ps += [(P.lenda, "comemora", {}), (C.sw, "apresenta", {}), (C.t_com, "aponta", dict(ang=146)), (C.t_mar, "aponta", dict(ang=138)),
           (C.t_seg, "aponta", dict(ang=128)), (C.t_toque + 0.4, "acena", {})]
    T.poses = sorted(ps, key=lambda x: x[0])
    ordem = [0, T.t_voa, T.t_conte]
    for Q in T.Q:
        ordem += [Q.sw, Q.t_q] + Q.t_lin + [Q.t_op[l] for l in "ABC"] + Q.n + [Q.r0, Q.t_sobe, Q.t_exp] + ([Q.t_ponto] if Q.t_ponto else [])
        if Q.k == T.A.qi: ordem += [T.A.tp0, T.A.t_zB, T.A.t_anel, T.A.t_seta, T.A.t_cel_sai - 0.12]
    ordem += [P.sw] + [x for ab in zip(P.t_num, P.t_tit) for x in ab] + [C.sw, C.t_com, C.t_mar, C.t_seg, C.t_toque, T.dur]
    assert all(a <= b + 1e-6 for a, b in zip(ordem, ordem[1:])), ordem
    assert T.A.t_zB - T.A.tp0 >= 1.1, "o celular tem que aparecer inteiro antes do zoom"
    assert T.dur - C.sw >= 3.5
    return T

T = None


# ---------- fase do telão ----------
def fase(t):
    """('gancho' | 'q' | 'placar' | 'cta', índice)"""
    if t < T.Q[0].sw: return "gancho", -1
    for k in range(NQ - 1, -1, -1):
        if t >= T.Q[k].sw and t < (T.Q[k + 1].sw if k + 1 < NQ else T.P.sw): return "q", k
    return ("cta", -1) if t >= T.C.sw else ("placar", -1)

def tensao(t):
    """Luz baixa da contagem (0..1)."""
    f = 0.0
    for Q in T.Q: f = max(f, ease(prog(t, Q.ten0, 0.3)) * (1 - ease(prog(t, Q.r0, 0.12))))
    return f

def tiques(): return [x for Q in T.Q for x in Q.n]

def lamp_forcas(t, n, passo=3, vel=7.0):
    """LEDs correndo; piscam juntos nos tiques; festa na abertura, nas revelações e na 'Lenda'."""
    if t < 0.35: return [1.0 if i < n * t / 0.35 else 0.0 for i in range(n)]
    if any(0 <= t - x < 0.14 for x in tiques()): return [1.0] * n
    if tensao(t) > 0.5: return [0.35] * n
    festa = t < 1.6 or any(Q.r0 <= t < Q.r0 + 1.5 for Q in T.Q) or (T.P.lenda <= t < T.P.lenda + 2.2)
    if festa: return [1.0 if (i + int(t * 8)) % 2 == 0 else 0.35 for i in range(n)]
    f = int(t * vel)
    return [1.0 if (i - f) % passo == 0 else (0.5 if (i - f) % passo == 1 else 0.0) for i in range(n)]


# ---------- conteúdo do telão, fase a fase (coordenadas de projeto) ----------
def abertura(cv, t):
    """O título 'Quiz do MinhaMoto' cai no telão com brilho; na palavra 'Três' ele voa pra vinheta."""
    if t >= T.t_voa + 0.45: return
    tg = titulo_grande(); cy0 = 760
    if t < T.t_voa:
        cai = ease(prog(t, -0.16, 0.5)); y = lerp(cy0 - 260, cy0, cai) - 14 * math.sin(clamp((t - 0.34) / 0.3) * math.pi) * (t > 0.34)
        mm.brilho(cv, CX, y, 430, AZUL_CLARO, 0.35 + 0.25 * math.exp(-max(0, t - 0.34) * 3))
        cc(cv, tg, CX, y, 1.0, 1.0 + 0.04 * math.sin(t * 5))
        for i in range(10):
            a = t * 1.6 + i * 2 * math.pi / 10; f = 0.5 + 0.5 * math.sin(t * 7 + i * 1.3)
            mm.brilho(cv, CX + math.cos(a) * 380, cy0 + math.sin(a) * 300, 26 + 18 * f, BRANCO, 0.75 * f)
        mm.particulas(cv, CX, cy0, t - 0.34, n=22, raio=420, seed=3, dur=0.7, tam=11)
    else:
        q = ease_io(prog(t, T.t_voa, 0.4)); cy1 = TE[1] + ((PLACA[1] + PLACA[3]) / 2 - TE_Y) / K_T
        k = lerp(1.0, simbolo(92).width / simbolo(210).width / K_T, q)
        cola_centro(cv, tg, CX, lerp(cy0, cy1, q), 1 - clamp((q - 0.55) / 0.45), k)

def tela_gancho(cv, t):
    abertura(cv, t)
    if t < T.t_tres: return
    p = prog(t, T.t_tres, 0.4); a = clamp(p * 4)
    tres = glifo("3", 800, 190, BRANCO); per = glifo("perguntas", 700, 76, BRANCO)
    wt = tres.width + 22 + per.width; x0 = CX - wt / 2; k = 0.75 + 0.25 * mola(p)
    mm.brilho(cv, CX, 640, 300, AZUL, 0.4 * a)
    cc(cv, tres, x0 + tres.width / 2, 640, a, k); cc(cv, per, x0 + tres.width + 22 + per.width / 2, 640 + 40, a, k)
    for i in range(NQ):                                                               # as 3 bolinhas: uma por pergunta
        pb = prog(t, T.t_tres + 0.15 + 0.1 * i, 0.35)
        cc(cv, bolinha("pend", str(i + 1), 34), CX + (i - 1) * 104, 800 - 8 * math.sin(t * 4 + i), clamp(pb * 4), 0.6 + 0.4 * mola(pb))
    s, dest = EP["gancho"]["conte"][1], EP["gancho"]["conte"][2]
    e = ease(prog(t, T.t_conte, 0.25))
    if e > 0: tx(cv, s, CX, 890 + (1 - e) * 18, 700, 50, BRANCO, e, dest)

def cabecalho(cv, t, k, chip_txt=None, chip_a=1.0):
    """'Pergunta n/3' à esquerda + 3 bolinhas de progresso à direita (a respondida fica limão com a letra certa)."""
    if chip_txt and chip_a > 0.01:
        c = chip(*chip_txt); cc(cv, c, LIN_X0 + c.width / 2, HDR_Y, chip_a, 0.8 + 0.2 * chip_a)
    for i, x in enumerate(DOT_X):
        Q = T.Q[i]
        if t >= Q.r0: est, s = "ok", PERG[i]["certa"]
        elif i == k: est, s = "atual", str(i + 1)
        else: est, s = "pend", str(i + 1)
        kk = 1.0
        if est == "atual": kk = 1 + 0.06 * math.sin(t * 6)
        if est == "ok" and t - Q.r0 < 0.5: kk = 1 + 0.5 * (1 - ease((t - Q.r0) / 0.5))
        cc(cv, bolinha(est, s), x, HDR_Y, 1.0, kk)

def tela_pergunta(cv, t, k):
    _tela_pergunta(cv, t, k)
    Q = T.Q[k]                                                                         # por cima de tudo:
    if Q.n[0] <= t < Q.r0:                                                             # número grande salta e encolhe pro relógio
        i = max(0, sum(1 for x in Q.n if t >= x) - 1); dig = 3 - i; dt = t - Q.n[i]
        if dt < 0.5:
            qd = ease_io(clamp((dt - 0.2) / 0.3)); a = clamp(dt / 0.06) * (1 - qd)
            kd = (0.6 + 0.4 * mola(clamp(dt / 0.2))) * lerp(1.0, 0.2, qd); y = lerp(780, HDR_Y, qd)
            mm.brilho(cv, CX, y, int(240 * kd) + 20, AZUL, 0.55 * a)
            cc(cv, _disco_conta(), CX, y, a, kd); cc(cv, glifo(str(dig), 800, 210, BRANCO), CX, y + 4 * kd, a, kd)

def _tela_pergunta(cv, t, k):
    Q, q = T.Q[k], PERG[k]
    # intertítulo "Pergunta n/3" (+ "Última, a mais difícil")
    sai = ease_io(prog(t, Q.t_q - 0.22, 0.24))
    if sai < 1:
        p = prog(t, Q.sw, 0.45); a = clamp(p * 4) * (1 - sai); kk = (0.7 + 0.3 * mola(p)) * (1 - 0.25 * sai)
        tx(cv, "Pergunta", CX, 600 - 40 * sai, 700, 66, BRANCO, a)
        mm.brilho(cv, CX, 800, 260, AZUL, 0.45 * a)
        cc(cv, numero_grande(k), CX, 800 - 60 * sai, a, kk)
        if q.get("kicker"):
            pk = prog(t, Q.sw + 0.25, 0.35); cc(cv, pilula_limao(q["kicker"]), CX, 950 - 40 * sai, clamp(pk * 4) * (1 - sai), 0.7 + 0.3 * mola(pk))
    cp = ease(prog(t, Q.t_q - 0.08, 0.3))
    cabecalho(cv, t, k, (f"Pergunta {k + 1}/{NQ}", f"{k + 1}/{NQ}"), cp)
    # contagem: relógio no centro do cabeçalho + número grande que salta e encolhe pra ele
    if Q.n[0] - 0.2 <= t < Q.r0 + 0.1:
        kc = ease(prog(t, Q.n[0] - 0.2, 0.2)) * (1 - ease(prog(t, Q.r0 - 0.05, 0.15)))
        i = max(0, sum(1 for x in Q.n if t >= x) - 1); dig = 3 - i if t >= Q.n[0] else 3
        fr = clamp(1 - (t - Q.n[0]) / max(0.01, Q.r0 - Q.n[0]))
        relogio(cv, CX, HDR_Y, 26, dig, fr, (t - Q.n[i]) / 0.28 if t >= Q.n[0] else 1.0, kc, 0.7 + 0.3 * kc)
    # pergunta
    some = ease(prog(t, Q.t_sobe, 0.22))
    for i, (s, _) in enumerate(q["pergunta"]):
        e = ease(prog(t, Q.t_lin[i], 0.22))
        if e > 0 and some < 1: tx(cv, s, CX, Q_Y0 + i * Q_PASSO + (1 - e) * 16 - 20 * some, 700, Q_TAM, BRANCO, e * (1 - some))
    # opções
    for l in "ABC":
        p = prog(t, Q.t_op[l], 0.35)
        if p <= 0: continue
        y, h = LAY[k][l]; cy = y + h / 2 + (1 - ease(p)) * 24; kk = 0.95 + 0.05 * ease(p); al = clamp(p * 4); dx = 0.0; est = "normal"
        if t >= Q.r0:
            if l == q["certa"]:
                est = "certa"; qq = prog(t, Q.r0, 0.4); kk *= 1 + 0.05 * math.sin(qq * math.pi)
                cy = lerp(cy, Q_Y0 + h / 2, ease_io(prog(t, Q.t_sobe, 0.3)))
                mm.brilho(cv, CX, cy, 420, LIMAO, (0.16 + 0.06 * math.sin(t * 5)) * clamp((t - Q.r0) / 0.15))
            else:
                est = "apagada"
                if t - Q.r0 < 0.3: dx = 8 * math.sin((t - Q.r0) * 60) * (1 - (t - Q.r0) / 0.3)
                s2 = ease(prog(t, Q.t_sobe, 0.2)); al *= 1 - s2; kk *= 1 - 0.08 * s2
        elif Q.n[0] - 0.2 <= t:
            kk *= 1 + 0.012 * math.sin(t * 9 + "ABC".index(l))                            # tremidinha da tensão
        cc(cv, linha_opcao(k, l, est), CX + dx, cy, al, kk)
        if est == "certa":
            ps_ = prog(t, Q.r0 + 0.1, 0.3); mm.particulas(cv, LIN_X0 + 60, cy, t - Q.r0, n=16, raio=220, seed=9 + k, dur=0.6)
            ps_ *= 1 - prog(t, Q.t_sobe, 0.15)                                       # o selo sai quando a certa sobe
            if ps_ > 0:
                s = mm._pilula("Certa", 700, 28, LIMAO, NAVY, (22, 6), None, "", AZUL, None)
                cc(cv, s, LIN_X0 + LIN_W - 30 - s.width / 2, cy - h / 2, clamp(ps_ * 4), 0.7 + 0.3 * mola(ps_))
    # explicação (+ ponto)
    ex = q["explicacao"]; hc = LAY[k][q["certa"]][1]; y = Q_Y0 + hc + 36
    for i, s in enumerate(ex["linhas"]):
        e = ease(prog(t, Q.t_exp + 0.12 * i, 0.25))
        if e > 0: tx(cv, s, CX, y + i * EXP_TAM * 1.22 + (1 - e) * 16, 700, EXP_TAM, BRANCO, e, ex["destaque"])
    if Q.t_ponto is not None:
        pp = prog(t, Q.t_ponto, 0.35)
        if pp > 0: cc(cv, pilula_ponto(q["ponto"]["texto"], q["certa"]), CX, y + len(ex["linhas"]) * EXP_TAM * 1.22 + 64, clamp(pp * 4), 0.7 + 0.3 * mola(pp))

@functools.lru_cache(maxsize=None)
def linha_placar(i, com_titulo, festa):
    n, tit = EP["placar"][i][0], EP["placar"][i][1]; w, h = LIN_W, 88; ult = i == len(EP["placar"]) - 1
    if ult and festa: lay = grad_ret(w, h, 34, (46, 132, 250), (0, 90, 214), borda=LIMAO, esp=5)
    else: lay = grad_ret(w, h, 34, (22, 80, 176), (12, 54, 134), borda=AZUL_CLARO, esp=3)
    lay.alpha_composite(peca_letra(n, 66, "certa" if (ult and festa) else "normal"), (16, (h - 66) // 2))
    if com_titulo:
        lay.alpha_composite(linha(tit, 700, PL_TAM, BRANCO), (OP_TX - 6, (h - linha("Ag", 700, PL_TAM, BRANCO).height) // 2))
    else:
        lay.alpha_composite(linha("?", 700, PL_TAM, GELO), (OP_TX - 6, (h - linha("Ag", 700, PL_TAM, BRANCO).height) // 2))
    return lay
PL_TAM = corpo_que_cabe([r[1] for r in EP["placar"]], 700, 46, OP_TW)

def tela_placar(cv, t):
    P = T.P; p = prog(t, P.sw, 0.3)
    cabecalho(cv, t, NQ, ("Seu título", "título"), ease(p))
    for i in range(len(EP["placar"])):
        pn = prog(t, P.t_num[i], 0.35)
        if pn <= 0: continue
        festa = i == len(EP["placar"]) - 1 and t >= P.lenda; y = 566 + i * 100 + 44
        kk = (0.95 + 0.05 * ease(pn)) * (1 + (0.06 * math.sin(prog(t, P.lenda, 0.5) * math.pi) if festa else 0))
        if festa: mm.brilho(cv, CX, y, 460, LIMAO, 0.2 + 0.08 * math.sin(t * 6))
        cc(cv, linha_placar(i, t >= P.t_tit[i], festa), CX, y + (1 - ease(pn)) * 22, clamp(pn * 4), kk)
        if festa: mm.particulas(cv, CX, y, t - P.lenda, n=24, raio=480, seed=31, dur=0.8, tam=11)

@functools.lru_cache(maxsize=None)
def icone(tipo, cor=AZUL_CLARO, n=76):
    def f(d, S):
        c = cor + (255,); e = 5 * S
        if tipo == "comenta":                                                         # balão de fala com rabicho, sem bolinhas
            d.rounded_rectangle((8 * S, 10 * S, 68 * S, 54 * S), 18 * S, outline=c, width=e)
            d.polygon([(22 * S, 50 * S), (36 * S, 52 * S), (18 * S, 68 * S)], fill=c)
            for x in (26, 38, 50): d.line((x * S, 32 * S, (x + 2) * S, 32 * S), fill=c, width=6 * S)
        else:                                                                         # marcar amigo: pessoa + "+"
            d.ellipse((14 * S, 10 * S, 40 * S, 36 * S), outline=c, width=e)
            d.arc((4 * S, 40 * S, 50 * S, 86 * S), 180, 360, fill=c, width=e)
            d.line((54 * S, 30 * S, 72 * S, 30 * S), fill=c, width=e); d.line((63 * S, 21 * S, 63 * S, 39 * S), fill=c, width=e)
    return aa(n, n, f, 3)

@functools.lru_cache(maxsize=None)
def linha_interacao(qual):
    s, _, dest = EP["interacao"][qual]; w, h = LIN_W, 104
    lay = grad_ret(w, h, 34, (16, 54, 128), (8, 34, 92), borda=(70, 130, 220), esp=2)
    ic = icone(qual); lay.alpha_composite(ic, (22, (h - ic.height) // 2))
    tl = linha(s, 700, IT_TAM, BRANCO, dest); lay.alpha_composite(tl, (OP_TX + 6, (h - tl.height) // 2)); return lay
IT_TAM = corpo_que_cabe([EP["interacao"]["comenta"][0], EP["interacao"]["marca"][0]], 700, 46, LIN_W - OP_TX - 40)

@functools.lru_cache(maxsize=None)
def faixa_seguir(seguindo):
    w, h = LIN_W, 150; lay = grad_ret(w, h, 40, (10, 30, 72), (4, 14, 40), borda=AZUL_CLARO, esp=3)
    r = 50; av = aa(2 * r, 2 * r, lambda d, S: d.ellipse((0, 0, 2 * r * S - 1, 2 * r * S - 1), fill=AZUL + (255,), outline=BRANCO + (255,), width=3 * S))
    s = simbolo(70); av.alpha_composite(s, (r - s.width // 2, r - s.height // 2)); lay.alpha_composite(av, (24, (h - 2 * r) // 2))
    nome = linha("MinhaMoto", 800, 46, AZUL_CLARO); lay.alpha_composite(nome, (24 + 2 * r + 20, (h - nome.height) // 2))
    bw, bh = 236, 84
    if seguindo:
        bt = grad_ret(bw, bh, bh // 2, (16, 40, 86), (10, 28, 64), borda=LIMAO, esp=3); tl = linha("Seguindo", 700, 34, LIMAO)
    else:
        bt = grad_ret(bw, bh, bh // 2, AZUL_CLARO, AZUL_ESC, borda=BRANCO, esp=2); tl = linha("Seguir", 800, 38, BRANCO)
    bt.alpha_composite(tl, ((bw - tl.width) // 2, (bh - tl.height) // 2 - 2))
    lay.alpha_composite(bt, (w - bw - 26, (h - bh) // 2)); return lay
SEG_Y = 846                                                                           # centro da faixa "Seguir" (projeto)

def tela_cta(cv, t):
    C = T.C
    for qual, t0, y in (("comenta", C.t_com, 600), ("marca", C.t_mar, 716)):
        p = prog(t, t0, 0.35)
        if p > 0: cc(cv, linha_interacao(qual), CX + (1 - ease(p)) * (-60 if qual == "comenta" else 60), y, clamp(p * 4), 0.95 + 0.05 * ease(p))
    p = prog(t, C.t_seg, 0.4)
    if p > 0:
        seg = t >= C.t_toque + 0.12; kk = 0.9 + 0.1 * mola(p)
        tq = t - C.t_toque
        if 0 <= tq < 0.22: kk *= 1 - 0.03 * math.sin(tq / 0.22 * math.pi)
        kk *= 1 + 0.01 * math.sin(max(0, t - C.t_toque - 0.5) * 4.5)                    # respira até o fim (nunca congela)
        mm.brilho(cv, CX, SEG_Y, 420, AZUL_CLARO, 0.22 + 0.1 * math.sin(t * 3))
        cc(cv, faixa_seguir(seg), CX, SEG_Y + (1 - ease(p)) * 30, clamp(p * 4), kk)
        bx = CX + LIN_W / 2 - 26 - 118
        if tq >= 0:
            mm.toque(cv, bx, SEG_Y, tq); mm.particulas(cv, bx, SEG_Y, tq, n=16, raio=200, seed=5)
        td = t - (C.t_toque - 0.5)
        if 0 <= td < 1.3:                                                             # mão chega, toca e sai pela direita
            if td < 0.5: q = ease(td / 0.5); dx, dy, ad = lerp(-40, 0, q), lerp(130, -26, q), clamp(td / 0.15)
            elif td < 0.8: dx, dy, ad = 0, -26 - 8 * math.sin((td - 0.5) / 0.3 * math.pi), 1.0
            else: q = ease((td - 0.8) / 0.5); dx, dy, ad = lerp(0, -40, q), lerp(-26, 130, q), (1 - q) ** 2
            cola(cv, mm._dedo(110), bx + dx - 26, SEG_Y + dy - 8, ad)
    # brilhos subindo dentro do telão (o fecho nunca fica parado)
    if t >= C.t_seg:
        tl = t - C.t_seg
        for i in range(8):
            f = (tl * (0.22 + 0.05 * (i % 3)) + i * 0.137) % 1.0; xb = LIN_X0 + 30 + (i * 97) % (LIN_W - 60)
            mm.disco(cv, xb + 10 * math.sin(tl * 1.3 + i), 1040 - 560 * f, 4 + (i % 3) * 2, (120, 180, 255), 0.5 * math.sin(math.pi * f))

def varredura(img, t, t0, dur=0.34):
    q = (t - t0) / dur
    if not (0 <= q < 1): return
    tw, th = TI[2] - TI[0], TI[3] - TI[1]; x = lerp(-120, tw + 120, ease_io(q))
    lay = aa(tw, th, lambda d, S: d.polygon([((x - 60) * S, 0), ((x + 60) * S, 0), ((x + 10) * S, th * S), ((x - 110) * S, th * S)], fill=(200, 230, 255, 120)), 1)
    lay = lay.filter(ImageFilter.GaussianBlur(14)); lay.putalpha(ImageChops.multiply(lay.getchannel("A"), mascara_ti()))
    img.alpha_composite(lay, (TI[0], TI[1]))

FLIP = 0.36
def telao(img, t):
    base, pad = telao_base(); img.alpha_composite(base, (TE[0] - pad, TE[1] - pad))
    cv = novo(); fs, k = fase(t)
    if fs == "gancho": tela_gancho(cv, t)
    elif fs == "q": tela_pergunta(cv, t, k)
    elif fs == "placar": tela_placar(cv, t)
    else: tela_cta(cv, t)
    c = cv.crop(TI)
    for tm, eixo in T.flips:                                                          # giro do telão na troca de fase
        q = (t - (tm - FLIP / 2)) / FLIP
        if 0 <= q < 1:
            s = max(0.02, abs(math.cos(math.pi * q))); w, h = c.size
            if eixo == "x": c2 = c.resize((max(1, int(w * s)), h), Image.BILINEAR); pos = ((w - c2.width) // 2, 0)
            else: c2 = c.resize((w, max(1, int(h * s))), Image.BILINEAR); pos = (0, (h - c2.height) // 2)
            c = novo(tam=(w, h)); c.alpha_composite(c2, pos)
    c.putalpha(ImageChops.multiply(c.getchannel("A"), mascara_ti()))
    img.alpha_composite(c, (TI[0], TI[1]))
    for tm, _ in T.flips: varredura(img, t, tm - 0.05)
    img.alpha_composite(telao_vidro(), (TI[0], TI[1]))
    acende(img, LAMP_TELAO, lamp_forcas(t, len(LAMP_TELAO)), 11)

def poe_telao(img, t):
    cv = novo(); telao(cv, t)
    cv = cv.crop(CANV); w, h = cv.size
    cv = cv.resize((round(w * K_T), round(h * K_T)), Image.BICUBIC)
    x0, y0 = tq(CANV[0], CANV[1]); cola(img, cv, x0, y0)


# ---------- confete, plateia, palco ----------
def rajadas():
    return [(Q.r0, 46, 2.0) for Q in T.Q] + [(T.P.lenda, 110, 2.6)]

def confete(img, t):
    d = ImageDraw.Draw(img, "RGBA"); cores = (AZUL_CLARO, BRANCO, AZUL, LIMAO, AZUL_CLARO)
    for j, (t0, n, dur) in enumerate(rajadas()):
        dt = t - t0
        if not (0 <= dt < dur): continue
        rng = np.random.default_rng(21 + j); a = int(255 * clamp((dur - dt) / 0.6))
        for i in range(n):
            lado = -1 if i % 2 else 1; x0 = CX + lado * rng.uniform(380, 470); vx = -lado * rng.uniform(40, 260); vy = -rng.uniform(900, 1500)
            ph = rng.uniform(0, 6.28); w = rng.uniform(7, 13); tt = dt - rng.uniform(0, 0.25)
            if tt < 0: continue
            x = x0 + vx * tt + 26 * math.sin(tt * 4 + ph); y = AP_Y + vy * tt + 1100 * tt * tt
            if y > H: continue
            ang = ph + tt * 7; c = cores[i % 5]
            dx, dy = math.cos(ang) * w, math.sin(ang) * w; ex, ey = -math.sin(ang) * w * 0.42 * math.cos(tt * 9 + ph), math.cos(ang) * w * 0.42
            d.polygon([(x - dx - ex, y - dy - ey), (x + dx - ex, y + dy - ey), (x + dx + ex, y + dy + ey), (x - dx + ex, y - dy + ey)], fill=c + (a,))

def palmas_forca(t):
    f = ease(prog(t, 0.3, 0.25)) * (1 - ease_io(prog(t, 1.6, 0.45)))
    for Q in T.Q: f = max(f, ease(prog(t, Q.r0 + 0.05, 0.25)) * (1 - ease_io(prog(t, Q.r0 + 1.4, 0.45))))
    f = max(f, ease(prog(t, T.P.lenda, 0.25)) * (1 - ease_io(prog(t, T.P.lenda + 2.0, 0.5))))
    f = max(f, 0.7 * ease(prog(t, T.C.t_toque + 0.1, 0.25)) * (1 - ease_io(prog(t, T.C.t_toque + 1.6, 0.4))))
    return f

def ap_estado(t):
    """(x dos pés, alpha, escala) do apresentador; None = fora de cena (no zoom do app)."""
    A = T.A
    if A.tp0 - 0.12 <= t < A.t_cel_sai:
        if t >= A.t_ap_sai + 0.3: return None
        q = ease_io(prog(t, A.tp0 - 0.12, 0.45)); s = ease_io(prog(t, A.t_ap_sai, 0.3))
        return lerp(AP_X, AP_X_APP, q), 1 - s, 1.0 - 0.15 * s
    if A.t_cel_sai <= t < A.t_cel_sai + 0.45:
        p = prog(t, A.t_cel_sai, 0.4); return AP_X, clamp(p * 4), 0.7 + 0.3 * mola(p)
    p = prog(t, 0.0, 0.45)
    return AP_X, clamp(p * 4 + 0.6), 0.8 + 0.2 * mola(p)

@functools.lru_cache(maxsize=1)
def mascara_fora_telao():
    m = Image.new("L", (W, H), 255); ImageDraw.Draw(m).rounded_rectangle(tuple(int(v) for v in TEQ), 40, fill=0)
    return m.filter(ImageFilter.GaussianBlur(18))

def palco(t, com_apresentador=True):
    img = fundo().copy(); ten = tensao(t)
    for i, x in enumerate(REFLETORES):
        f = liga(t, i) * (1 - 0.6 * ten); mm.brilho(img, x, 207, 58, QUENTE, 0.95 * f); mm.disco(img, x, 205, 9, (255, 248, 230), 0.25 + 0.7 * f)
    gl, gx, gy = brilho_plataforma(); festa = palmas_forca(t)
    cola(img, gl, gx, gy, 0.55 + 0.25 * math.sin(t * 2.2) + 0.2 * festa)
    mm.brilho(img, PLAT[0], PLAT[1] - 6, 260, AZUL_CLARO, 0.16 + 0.1 * festa)
    acende(img, LAMP_PLAT, lamp_forcas(t + 0.6, len(LAMP_PLAT), 3, 5.0), 11)
    acende(img, LAMP_RIBALTA, lamp_forcas(t + 0.3, len(LAMP_RIBALTA), 2, 4.0), 16)
    if ten > 0.01:                                                                    # telão pulsa a cada tique
        pul = max([math.exp(-max(0, t - x) * 5) for x in tiques() if t >= x] + [0.25])
        mm.brilho(img, CX, 756, 620, AZUL, ten * (0.35 + 0.5 * pul))
    placa(img, t); poe_telao(img, t)
    if com_apresentador: apresentador(img, t)
    poe_plateia(img, t, palmas_forca(t), 0.0)
    confete(img, t)
    forca = 1 + 0.45 * max(0, 1 - abs(t - 0.4) / 0.5)
    for Q in T.Q: forca += 0.5 * max(0, 1 - abs(t - Q.r0 - 0.15) / 0.5)
    forca += 0.7 * max(0, 1 - abs(t - T.P.lenda - 0.3) / 0.8)
    img = luzes(img, t, forca * (1 - 0.65 * ten))
    if ten > 0.01:                                                                    # luz baixa em volta do telão
        lay = Image.new("RGBA", (W, H), (1, 5, 16, 0)); lay.putalpha(mascara_fora_telao().point(lambda v: int(v * 0.5 * ten)))
        img.alpha_composite(lay)
    flash = 80 * (1 - (t - 0.3) / 0.3) if 0.3 <= t < 0.6 else 0.0
    for Q in T.Q:
        if 0 <= t - Q.r0 < 0.3: flash = max(flash, 95 * (1 - (t - Q.r0) / 0.3))
    if 0 <= t - T.P.lenda < 0.35: flash = max(flash, 110 * (1 - (t - T.P.lenda) / 0.35))
    if flash > 0: img.alpha_composite(novo((255, 240, 214, int(flash))))
    return img


# ---------- celular com a tela real ----------
def _app(): return PERG[T.A.qi]["app"]

@functools.lru_cache(maxsize=2)
def cel(nome, rolar, L): return mm.celular(mm.tela(nome, rolar), L)   # rolagem/ com topo fixo: sem a ilha de abas (ERROS 15/16)

@functools.lru_cache(maxsize=1)
def cel_sombra(nome, rolar):
    f = PH_BIG / PH_W; return mm.sombra_de(cel(nome, rolar, PH_BIG), int(34 * f), 0.6, int(26 * f))

_B = int(PH_BIG * 0.026); _TW = PH_BIG - 2 * _B
Z_B = 2.1
def zoom_celular(t): return 1 + (Z_B - 1) * ease_io(prog(t, T.A.t_zB, 0.6))
def cx_celular(t): return lerp(PH_CX0, CX, ease_io(prog(t, T.A.t_zB, 0.6)))

def tela_xy(sx, sy, z, cx):
    """Ponto da captura (px da tela 1179×2556) → quadro, com o celular preso pelo topo em PH_TOP e zoom z."""
    k = PH_W * z / PH_BIG; s = _TW / mm.TELA_W
    return cx - PH_BIG * k / 2 + (_B + sx * s) * k, PH_TOP + (_B + sy * s) * k

@functools.lru_cache(maxsize=1)
def seta():
    return aa(50, 34, lambda d, S: d.polygon([(2 * S, 17 * S), (24 * S, 2 * S), (24 * S, 11 * S), (48 * S, 11 * S), (48 * S, 23 * S), (24 * S, 23 * S), (24 * S, 32 * S)],
                                             fill=LIMAO + (255,), outline=CONT + (255,), width=S), 3)

def cena_celular(img, t):
    A = T.A; ap = _app(); te = t - A.tp0
    if te < 0: return
    sai = ease_io(prog(t, A.t_cel_sai, 0.26))
    if sai >= 0.999: return
    z = zoom_celular(t); k = PH_W * z / PH_BIG; cx = cx_celular(t)
    lay = cel(ap["tela"], ap["rolar"], PH_BIG)
    e = mm.entrada_celular(te); hh = lay.height * k; cy = PH_TOP + hh / 2 + e["dy"] + sai * 260; al = e["alpha"] * (1 - sai)
    if e["ang_y"] >= 0.3:
        mm.poe_celular(img, cel(ap["tela"], ap["rolar"], PH_W), cx, cy, al, e["k"], e["ang_y"])
    else:
        kk = k * e["k"]; sh, pad, dy = cel_sombra(ap["tela"], ap["rolar"]); w, h = lay.width * kk, lay.height * kk
        shp = sh.resize((max(1, int(sh.width * kk)), max(1, int(sh.height * kk))), Image.BILINEAR)
        cola(img, shp, cx - w / 2 - pad * kk, cy - h / 2 - pad * kk + dy * kk, al)
        cola_centro(img, lay, cx, cy, al, kk)
    if sai > 0.01: return
    if t >= A.t_anel:                                                              # anel por fora do cartão, no tamanho final
        a = ease(prog(t, A.t_anel, 0.2)); b = ap["anel"]
        x0, y0 = tela_xy(b[0], b[1], z, cx); x1, y1 = tela_xy(b[2], b[3], z, cx)
        cola(img, anel(int(x1 - x0), int(y1 - y0), 30, LIMAO, 5), x0, y0, a * (0.85 + 0.15 * math.sin((t - A.t_anel) * 9)))
    if t >= A.t_seta:
        a = ease(prog(t, A.t_seta, 0.18)); sx, sy = ap["seta"]; x0, y0 = tela_xy(sx + 34, sy, z, cx)
        assert x0 - tela_xy(sx, sy, z, cx)[0] >= 14
        cola(img, seta(), x0 + 3 + 3 * math.sin(t * 7), y0 - seta().height / 2, a)


# ---------- legenda falada (só na prova do app; blocos à mão) ----------
def legenda(img, t, blocos, dest, fim_fase, y_leg=LEG_Y):
    for i, b in enumerate(blocos):
        fim = min(blocos[i + 1][0]["t0"] - 0.04 if i + 1 < len(blocos) else 1e9, b[-1]["t1"] + 0.6, fim_fase)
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

def desfoca(img, kb):
    f = 1 + 7 * kb; p = img.resize((max(1, int(W / f)), max(1, int(H / f))), Image.BILINEAR)
    if kb > 0.3: p = p.filter(ImageFilter.GaussianBlur(1.6 * kb))
    return p.resize((W, H), Image.BICUBIC)

def desenha(t):
    A = T.A
    k_app = ease_io(prog(t, A.tp0, 0.35)) * (1 - ease_io(prog(t, A.t_cel_sai, 0.3)))
    no_app = A.tp0 - 0.12 <= t < A.t_cel_sai + 0.45
    img = palco(t, com_apresentador=not no_app)
    if k_app > 0.02:
        img = desfoca(img, k_app); img.alpha_composite(novo((1, 6, 18, int(118 * k_app))))
        placa(img, t)                                                              # a vinheta segue nítida no alto
    if no_app: apresentador(img, t)
    cena_celular(img, t)
    if A.tp0 <= t < A.t_cel_sai: legenda(img, t, T.leg_app, T.dest_app, A.t_cel_sai)
    return img


# ---------- som (efeitos novos gerados aqui; som.py intocado) ----------
SR = som.SR
def sfx_fanfarra():
    out = np.zeros(int(1.5 * SR))
    def metal(notas, dur, g):
        n = int(dur * SR); tt = np.arange(n) / SR; x = np.zeros(n)
        for m in notas:
            for dt in (-0.08, 0.08): x += 2 * ((som.hz(m) * 2 ** (dt / 12) * tt) % 1) - 1
        cut = 900 + 3500 * np.exp(-tt * 5); y = np.zeros(n); passo = n // 24
        for i in range(0, n, passo):
            j = min(n, i + passo); y[i:j] = som.lp(x[i:j], float(cut[i]))
        return y * som.env(n, 0.012, 0.5, 0.65, 0.08) * g / len(notas)
    som.por(out, metal([67, 71, 74], 0.16, 0.5), 0.0); som.por(out, metal([67, 71, 74], 0.16, 0.5), 0.17)
    som.por(out, metal([72, 76, 79, 84], 1.1, 0.6), 0.34); som.por(out, som.grave() * 0.7, 0.34)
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

def sfx_vibra(dur=1.6):
    rng = np.random.default_rng(8); f0s = list(rng.uniform(190, 360, 18))
    y = _vozes(dur, (560, 1900), f0s, 0.10, 8); n = len(y)
    y = y * som.env(n, 0.06, 1.2, 0.5, 0.4) * 0.42
    som.por(y, som.palmas(dur, 13) * 0.9, 0.05); return y

def sfx_giro():
    x = som.whoosh(0.36, True, 7) * 0.9; som.por(x, som.pop() * 0.6, 0.16); return x

def audio(saida):
    ev = [(0.0, sfx_fanfarra(), -3)] + [(0.11 * k, sfx_liga(), -10) for k in range(3)]
    ev += [(0.32, sfx_brilho(), -8), (0.34, sfx_vibra(), -11), (T.t_voa, "whoosh", -10), (T.t_tres, "pop", -5), (T.t_conte, "pop", -9)]
    for i, (tm, eixo) in enumerate(T.flips): ev += [(tm - FLIP / 2, sfx_giro() if eixo == "x" else som.whoosh(0.34, False, 11), -7)]
    sem, sub, imp = [], [], [0.34]
    for k, Q in enumerate(T.Q):
        ev += [(Q.sw + 0.1, "pop", -6), (Q.t_q, "whoosh", -14)] + [(Q.t_op[l], "pop", -5) for l in "ABC"]
        ev += [(x, "tique", 0) for x in Q.n] + [(Q.r0, "acerto", -2), (Q.r0 + 0.03, sfx_vibra(), -6), (Q.r0 + 0.02, sfx_brilho(), -9)]
        ev += [(Q.t_sobe, "whoosh_desce", -12), (Q.t_exp, "pop", -9)]
        if Q.t_ponto: ev += [(Q.t_ponto, "bip", -10)]
        sem.append((Q.ten0, Q.r0)); sub.append((Q.ten0, Q.r0)); imp.append(Q.r0)
    A = T.A; ev += [(A.tp0, "whoosh", -9), (A.t_zB, "whoosh", -14), (A.t_anel, "bip", -12), (A.t_seta, "pop", -12)]
    P = T.P; ev += [(x, "pop", -5) for x in P.t_num] + [(P.lenda, sfx_fanfarra(), -4), (P.lenda + 0.05, sfx_vibra(2.2), -5)]
    imp.append(P.lenda)
    C = T.C; ev += [(C.t_com, "pop", -6), (C.t_mar, "pop", -6), (C.t_seg, "pop", -4), (C.t_toque, "clique", -4),
                    (C.t_toque + 0.12, "notificacao", -5), (C.t_toque + 0.1, "palmas", -12)]
    tr = som.trilha(T.dur, estilo="auditorio", calmo=[(A.tp0, A.t_cel_sai)], sem_batida=sem, impactos=imp, subidas=sub)
    return som.mixar(saida, T.dur, voz=T.tp.get("audio"), trilha_=tr, sfx=ev)


# ---------- provas ----------
def caixas_telao(t):
    """Caixas (no quadro) de tudo o que o telão escreveu no tempo t."""
    global REG
    REG = []
    try:
        cv = novo(); fs, k = fase(t)
        if fs == "gancho": tela_gancho(cv, t)
        elif fs == "q": tela_pergunta(cv, t, k)
        elif fs == "placar": tela_placar(cv, t)
        else: tela_cta(cv, t)
        cx = REG
    finally:
        REG = None
    out = []
    for b in cx:
        x0, y0 = max(b[0], TI[0]), max(b[1], TI[1]); x1, y1 = min(b[2], TI[2]), min(b[3], TI[3])
        if x1 > x0 and y1 > y0: out.append((*tq(x0, y0), *tq(x1, y1)))
    return out

def confere_area(passo=10):
    """Apresentador inteiro em x 90–990 / y 300–1500 (e x ≤ 928, fora da coluna do Reels) e sem cobrir texto do telão."""
    pior = None
    for i in range(int(T.dur * passo)):
        t = i / passo; c = camada_ap(t)
        if not c: continue
        lay, x0, y0, a, _ = c; m = lay.getchannel("A").point(lambda v: 255 if v > 40 else 0); b = m.getbbox()
        if not b: continue
        bb = (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3])
        if mm.fora_da_area(bb) or bb[2] > 928: pior = (round(t, 2), bb); break
        if T.A.tp0 - 0.12 <= t < T.A.t_cel_sai + 0.3: continue                  # no app o telão está desfocado atrás
        for cb in caixas_telao(t):
            sx0, sy0 = max(0, int(cb[0] - x0)), max(0, int(cb[1] - y0)); sx1, sy1 = min(m.width, int(cb[2] - x0)), min(m.height, int(cb[3] - y0))
            if sx1 > sx0 and sy1 > sy0 and m.crop((sx0, sy0, sx1, sy1)).getbbox():
                pior = (round(t, 2), bb, "cobre texto do telão", tuple(int(v) for v in cb)); break
        if pior: break
    assert pior is None, f"apresentador fora da área / cobrindo texto: {pior}"

def momentos():
    m = [("1o quadro", 0.0), ("abertura", 0.5), ("tres perguntas", T.t_conte + 0.6)]
    for k, Q in enumerate(T.Q):
        n = k + 1
        m += [(f"p{n} giro", Q.sw), (f"p{n} intertitulo", Q.sw + 0.45), (f"p{n} pergunta", Q.t_op["C"] + 0.5), (f"p{n} conta 2", Q.n[1] + 0.15),
              (f"p{n} revela", Q.r0 + 0.3), (f"p{n} explica", Q.fim - 0.3)]
        if k == T.A.qi:
            A = T.A; m += [("app entra", A.tp0 + 0.3), ("app inteiro", A.tp0 + 0.95), ("app anel", A.t_anel + 0.3), ("app seta", A.t_seta + 0.3)]
    P, C = T.P, T.C
    m += [("placar 2", P.t_tit[2] + 0.4), ("placar lenda", P.lenda + 0.5), ("lenda festa", P.lenda + 1.2),
          ("comenta", C.t_mar + 0.5), ("seguir", C.t_seg + 0.5), ("seguindo", C.t_toque + 0.6), ("ultimo", T.dur - 1 / FPS)]
    return [(r, round(t, 3)) for r, t in m]


def main():
    global T
    g = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("G1", "G2") else "G1"
    T = linha_do_tempo(g, "--sintetico" in sys.argv)
    base = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    if "--quadros" in sys.argv:
        pasta = os.path.join(TMP, g); os.makedirs(pasta, exist_ok=True)
        for f in os.listdir(pasta):
            if f.endswith(".png"): os.remove(os.path.join(pasta, f))
        import time
        for i, (rot, t) in enumerate(momentos()):
            t0 = time.time(); im = desenha(t); dt = time.time() - t0
            p = os.path.join(pasta, f"{i:02d}_{t:05.2f}_{rot.replace(' ', '-')}.png"); im.convert("RGB").save(p); print(f"{p}  ({dt:.2f} s)")
        print(f"duração {T.dur:.2f} s")
        return
    confere_area()
    os.makedirs(voz.PECAS, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    wav = audio(os.path.join(TMP, f"audio-{g}.wav"))
    mm.render(base + ".mp4", T.dur, desenha, audio=wav)
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3, colunas=12)
    Q = T.Q
    chave = [("1º quadro", 0.0), ("pergunta 1", Q[0].t_op["C"] + 0.5), ("revelação 1", Q[0].r0 + 0.6), ("app", T.A.t_seta + 0.3),
             ("pergunta 3", Q[2].t_op["C"] + 0.5), ("placar", T.P.lenda + 0.8), ("interação", T.dur - 0.5)]
    mm.folha_recortes([desenha(t) for _, t in chave], base + " - recortes.jpg", rotulos=[r for r, _ in chave])
    print(f"{base}.mp4  {T.dur:.2f} s  ({'voz real' if T.tp['real'] else 'tempo sintético, sem voz'})")


if __name__ == "__main__":
    main()
