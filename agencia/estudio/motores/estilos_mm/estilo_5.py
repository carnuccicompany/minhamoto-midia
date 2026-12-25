#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 5 · "Quiz do MinhaMoto" (Reels/TikTok ORGÂNICO, SÉRIE) · auditório 2D feito do zero.
Episódio com 5 PERGUNTAS em rampa de dificuldade (temas variados), placar com título por acertos e fecho de INTERAÇÃO (comentar, marcar, seguir).
Não é anúncio: nada de "Baixe", preço ou mm.cta.

    python estilo_5.py G1               -> pecas/ESTILOS-MM-Leo/R1-5 - Quiz 01 - G1.mp4 (+ folha.jpg e recortes.jpg)
    python estilo_5.py G1 --quadros     -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/estilo_5/G1/)
    python estilo_5.py G1 --sintetico   -> usa o tempo SINTÉTICO (_tmp/estilo_5/sintetico-R1-5-G1.json) e nenhuma voz
                                           (só pra montar antes de a narração existir; gera o JSON se faltar)

COMO FAZER UM EPISÓDIO NOVO (série de 20 a 30 quizzes)
  1. No voz.py, ROTEIROS[5] (ou um número novo): 12 falas sempre na MESMA estrutura
        0 gancho ("Quiz do MinhaMoto! Cinco perguntas, da mais fácil até a mais cabulosa. Conta quantas você acerta.")
        1+3k pergunta k ("Primeira, só pra aquecer. <pergunta> A: … B: … C: …")   2+3k "3… 2… 1…"   3+3k revelação + explicação
        16 prova do app ("Errou alguma? No app MinhaMoto você vê o óleo…, a calibragem…, os documentos e cada revisão…")
        17 placar ("Até uma: … Duas: … Três: … Quatro: … Acertou as cinco? …")  18 interação ("Comenta… marca… Segue o MinhaMoto…")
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
motoqueiros
de capacete, de costas, em quatro fileiras), sem pódio ABC; apresentador de capacete com viseira fechada, jaqueta azul com o logo no peito, luvas, sem pele.
Retenção: "Pergunta n/5" + nível + cinco bolinhas de progresso no telão (a respondida fica limão com a letra certa = o espectador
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
EPN = int(os.environ.get("QUIZ_EP", "1"))                    # QUIZ_EP=2 python estilo_5.py G1 -> episódio 02, que mora no episodios.py
NOME = f"Quiz {EPN:02d}"

# =====================================================================================================================
# EPISÓDIO: o único bloco que muda de um quiz para o outro.
# Gatilho = palavra da fala (sem pontuação; maiúsc./minúsc. tanto faz) que dispara a entrada na tela, procurada SÓ dentro
# da fala daquela fase; (palavra, n) = n-ésima ocorrência. Opções: disparam na letra falada ("A:", "B:", "C:").
# =====================================================================================================================
EP = dict(
    numero=1,
    gancho=dict(voa="Cinco",                                 # título grande voa pra vinheta; entra "5 perguntas"
                rampa=("fácil", "cabulosa"),                 # as bolinhas acendem em rampa de dificuldade entre essas palavras
                conte=("Conta", "Conte quantas você acerta", "acerta")),   # (gatilho, texto do telão, palavra em limão)
    # nível: 1 Fácil, 2 Média, 3 Difícil, 4 Muito difícil (o palco esquenta com ele); reacao = gesto do boneco na revelação
    perguntas=[
        dict(tema="grau", nivel=1, rotulo="Fácil", reacao="joinha",
             pergunta=[("Dar grau na rua é", "Dar"), ("infração de que tipo?", "infração")],
             opcoes=dict(A=["Leve"], B=["Média"], C=["Gravíssima"]), certa="C",
             explicacao=dict(linhas=["Multa e suspensão", "da carteira"], gatilho="Multa", destaque="suspensão")),
        dict(tema="blitz / documento", nivel=1, rotulo="Fácil", reacao="soco_ar",
             pergunta=[("Na blitz, vale o documento", "Na"), ("da moto no celular?", "da")],
             opcoes=dict(A=["Só impresso"], B=["Vale, o CRLV digital"], C=["Só a nota fiscal"]), certa="B",
             explicacao=dict(linhas=["O CRLV digital vale", "igual ao impresso"], gatilho="O CRLV", destaque="igual")),
        dict(tema="freio", nivel=2, rotulo="Média", reacao="danca",
             pergunta=[("Na freada, qual freio", "Na"), ("segura mais a moto?", "segura")],
             opcoes=dict(A=["O dianteiro"], B=["O traseiro"], C=["Os dois igual"]), certa="A",
             explicacao=dict(linhas=["Na freada, o peso da moto", "vai pra frente"], gatilho="Na", destaque="frente")),
        dict(tema="pneu / TWI", nivel=3, rotulo="Difícil", reacao="ih",
             pergunta=[("No pneu, o que a sigla", "No"), ("TWI mostra?", "TWI")],
             opcoes=dict(A=["A pressão máxima"], B=["O ano de fabricação"], C=["O limite de desgaste"]), certa="C",
             explicacao=dict(linhas=["Chegou nessa marca,", "é hora de trocar o pneu"], gatilho="Chegou", destaque="trocar")),
        dict(tema="óleo / JASO", nivel=4, rotulo="Muito difícil", reacao="comemora",
             pergunta=[("Embreagem banhada a óleo", "Embreagem"), ("pede óleo de qual norma?", "pede")],
             opcoes=dict(A=["JASO MB"], B=["JASO MA"], C=["JASO FC"]), certa="B",
             explicacao=dict(linhas=["Com a MB, a embreagem", "pode patinar"], gatilho="Com", destaque="patinar")),
    ],
    app=None,                                                # sem prova do app neste episódio (o MinhaMoto só aparece na chamada final)
    # placar: (número, título, gatilho do número, gatilho do título, gesto do boneco); o último é a "festa"
    placar=[("0 ou 1", "Garupa profissional", "Até", "garupa", "ombros"), ("2", "Piloto de domingo", "Duas", "piloto", "maisoumenos"),
            ("3", "Motoqueiro raiz", "Três", "motoqueiro", "joinha"), ("4", "Mecânico de calçada", "Quatro", "mecânico", "chave"),
            ("5", "Lenda do corredor", "Acertou", "Lenda", "comemora")],
    # interação (fala 18): (linhas do telão, gatilho, palavra em limão); o botão Seguir recebe o toque no gatilho "toque"
    interacao=dict(comenta=(["Comente", "o seu nível"], "Comenta", "nível"),
                   marca=(["Marque o amigo", "que ia zerar"], "marca", "zerar"),
                   segue="Segue", toque="perder"),
)
# =====================================================================================================================
def _falas(g): return voz.falas(N, g)
def _tempos(g): return voz.tempos(N, g)
if EPN > 1:
    import episodios
    EP = episodios.QUIZ[EPN]["EP"]
    def _falas(g): return [episodios.limpa(f) for f in episodios.QUIZ[EPN]["falas"]]
    def _tempos(g):
        j = os.path.join(voz.VOZ, f"R1-{N}-{EPN:02d}-{g}"); d = json.load(open(j + ".json", encoding="utf-8")); d["audio"] = j + ".mp3"; d["real"] = True; return d

TMP = os.path.normpath(os.path.join(mm.AGENCIA, "..", "..", "_tmp", "estilo_5")) + ("" if EPN == 1 else f"_ep{EPN:02d}")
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
PAREDE, PISO = 1126, 1376           # fundo do palco (rodapé de LED) / borda da frente no centro (toda a plateia fica abaixo dela)
def borda_palco(x): return PISO - 26 * ((x - W / 2) / (W / 2)) ** 2                        # frente do palco: arco suave de ponta a ponta
PLAT = (540, 1337, 206, 21)         # plataforma redonda iluminada: centro e raios (o apresentador pisa no centro)
AP_X, AP_Y, AP_X_APP = 540, 1336, 830
AP_K_APP = 0.86                     # no app ele dá um passo pra trás (fica menor) ao lado do celular
AP_ESC = 0.75                       # escala do boneco no quadro (pés em AP_Y; AP_X_APP = ao lado do celular)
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
LAMP_RIBALTA = [(28 + i * 64, borda_palco(28 + i * 64) + 11) for i in range(17)]                      # ribalta (quadro, fora da área)
LAMP_PLAT = [(PLAT[0] + PLAT[2] * 0.985 * math.cos(a), PLAT[1] + 6 + PLAT[3] * math.sin(a))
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
    for yl in (1150, 1186, 1236, 1300):                                                           # juntas horizontais
        piso[yl:yl + 2] *= 0.8
    rt = np.clip(1 - np.sqrt(((X - CX) / 470.) ** 2 + ((Y - PAREDE - 40) / 120.) ** 2), 0, 1)[:, :, None] ** 1.6
    piso += rt * np.array([26, 92, 200.]) * 0.55                                                  # reflexo do telão
    for xr in (TEQ[0] + 40, TEQ[2] - 40):                                                         # reflexo das bordas de LED
        st = np.clip(1 - np.abs(X - xr) / 16., 0, 1) * np.clip(1 - (Y - PAREDE) / 230., 0, 1)
        piso += (st * (Y >= PAREDE))[:, :, None] * np.array([60, 120, 220.]) * 0.35
    gp = np.clip(1 - np.sqrt(((X - PLAT[0]) / 430.) ** 2 + ((Y - PLAT[1]) / 120.) ** 2), 0, 1)[:, :, None] ** 2
    piso += gp * np.array([30, 90, 190.]) * 0.45                                                  # poça de luz da plataforma
    fosso = np.repeat(np.array([3, 10, 26.]) * (1 - np.clip((yy - PISO) / 400, 0, 1)) + np.array([1, 4, 12.]) * np.clip((yy - PISO) / 400, 0, 1), W, axis=1)
    bx = borda_palco(np.arange(W))[None, :]; arr = np.where(((Y >= PAREDE) & (Y < bx))[:, :, None], piso, np.where((Y >= bx)[:, :, None], fosso, arr))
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
        for x, s in ((76, 1), (1004, -1)):
            yb = borda_palco(x); d.polygon([((x - 22) * S, (yb - 4) * S), ((x + 22) * S, (yb - 4) * S), ((x + 15 + 7 * s) * S, (yb - 32) * S), ((x - 15 + 7 * s) * S, (yb - 32) * S)], fill=(18, 26, 44, 255), outline=(70, 96, 140, 255))
        # frente do palco em arco: quina iluminada, testeira escura com ribalta; plataforma redonda baixa em cima
        xs = list(range(-12, W + 13, 12)); cima = [(x * S, borda_palco(x) * S) for x in xs]
        d.polygon(cima + [(x, y + 22 * S) for x, y in reversed(cima)], fill=(7, 20, 48, 255)); d.line(cima, fill=(120, 190, 255, 235), width=3 * S); d.line([(x, y + 22 * S) for x, y in cima], fill=(40, 84, 160, 200), width=2 * S)
        cx, cy, rx, ry = PLAT
        _cilindro(d, S, cx, cy, rx, ry, 10, (16, 48, 104, 255), (6, 18, 44, 255), (150, 210, 255, 255), 3)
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
        _feixe(d, x, borda_palco(x) - 28, a, 1500, 0.07, AZUL_CLARO, int(66 * forca * liga(t, 2 + i)))
    m_topo, m_base, m_telao = _mascaras_luz()
    luz = ImageChops.add(ImageChops.multiply(topo, m_topo), ImageChops.multiply(base, m_base))
    luz = ImageChops.multiply(luz.filter(ImageFilter.GaussianBlur(2.2)), m_telao).resize((W, H), Image.BICUBIC)
    return ImageChops.screen(img.convert("RGB"), luz).convert("RGBA")


# ---------- plateia v8 (Léo, 15/12): a câmera está no meio do público. O palco é largo, com a frente em arco; TODA a plateia fica
# entre a câmera e o palco (abaixo da borda da frente), em 4 fileiras em arco (24 pessoas, número fechado pelo Léo), e cada pessoa olha para o apresentador:
# no meio, de costas retas; quem está à esquerda gira para a direita e quem está à direita gira para a esquerda (mais longe = mais giro).
# O capacete é uma esfera projetada: faixa, viseira, queixeira, orelhas e aba do boné giram juntas. Ninguém cobre o telão nem o
# apresentador da cintura pra cima (confere_area trava). Unidade: capacete = 104 px na escala 1; origem = centro do capacete.
#        (y no centro, escala, distância até o apresentador em px, posições a partir do centro)
FILAS = [(1442, 0.76, 310, (-479, -342, -205, -68, 68, 205, 342, 479)), (1526, 0.96, 400, (-416, -277, -138, 0, 138, 277, 416)),
         (1640, 1.26, 540, (-505, -308, -103, 103, 308, 505)), (1792, 1.74, 740, (-400, 0, 400))]      # 8 + 7 + 6 + 3 = 24: cada fileira nos vãos da outra
ARCO = 26                                                                                  # quanto as pontas sobem (mesmo arco da frente do palco)
#        casco, detalhe, modelo (0 liso, 1 orelhinhas, 2 moicano, 3 boné por cima, 4 óculos com tira), estampa (0 faixa, 1 duas listras, 9 liso), jaqueta
_AZ = [(82, 169, 254), (150, 170, 205), (60, 110, 190), (70, 120, 200), (110, 140, 190), (130, 156, 200), (80, 130, 210), (96, 128, 186)]
_MOD = {1: 2, 6: 1, 10: 4, 13: 3, 16: 1, 19: 2}                  # só um óculos tem tira limão (apagada)
_CL = ((34, 70, 140), (186, 208, 240), (34, 64, 124))
GENTE = [(_AZ[(i * 5) % 8], _CL[i % 3], _MOD.get(i, 0), (9 if _MOD.get(i, 0) in (2, 3) else (0, 1, 0, 0, 1)[i % 5]), (0, 1, 3, 5, 0, 3, 5)[i % 7]) for i in range(24)]
C_JAQ = [((34, 48, 84), (110, 150, 220)), ((26, 84, 176), (190, 220, 255)), ((74, 88, 118), (206, 218, 238)), ((20, 34, 66), (82, 169, 254)),
         ((120, 136, 168), (30, 48, 88)), ((44, 104, 190), (12, 34, 80)), ((46, 56, 78), (198, 255, 0))]
FIO = (0.66, 0.60, 0.52, 0.40)                                             # força do fio de luz por fileira
VEL_POSE = dict(alto=13, festa=8, punho=9)
SUPER = (1.9, 1.6, 1.2, 0.8)                                  # superamostragem por fileira: as da frente são desfocadas, não precisam
ALTURA = (480, 650, 500, 430)                                 # altura útil do sprite por fileira (o resto fica escondido ou fora do quadro)
PX, PY, PLARG, PALT = 170, 190, 340, 440                     # sprite da pessoa em unidades: origem (centro do capacete) e tamanho
def _cor(c, k): return tuple(int(clamp(v * k, 0, 255)) for v in c)

@functools.lru_cache(maxsize=1)
def plateia_lugares():
    rng = np.random.default_rng(12); out = []
    for fi, (y, sc, dist, dxs) in enumerate(FILAS):
        for j, dx in enumerate(dxs):
            i = len(out); c, c2, mod, est, jq = GENTE[i]; x = CX + dx + float(rng.uniform(-5, 5)) * sc
            out.append(dict(id=i, fi=fi, x=x, y=y - ARCO * (dx / 540) ** 2 + float(rng.uniform(-3, 5)) * sc, sc=sc, c=c, c2=c2, modelo=mod, est=est, jaq=jq, giro=math.degrees(math.atan2(CX - x, dist)),
                            lado=1 if i % 2 else -1, ph=float(rng.uniform(0, 6.28)), vel=float(rng.uniform(0.85, 1.2)), atraso=float(rng.uniform(0, 0.5)), placa=-1))
    for n, (i, lado) in enumerate(((0, 1), (9, -1), (2, 1), (7, -1), (13, 1), (5, -1))): out[i].update(placa=n, lado=lado)      # 6 plaquinhas (duas de cada letra)
    return out

# ---- desenho de uma pessoa de costas ----
INCL = math.radians(15)                                                                  # a câmera olha um pouco de cima
def _proj(v, giro):
    """Ponto da cabeça (x direita, y cima, z para trás = para a câmera) -> (x, y na tela em unidades, profundidade). giro > 0 = olha para a direita."""
    x, y, z = v; c, s = math.cos(giro), math.sin(giro); x, z = x * c - z * s, x * s + z * c
    return 52 * x, -55 * (y * math.cos(INCL) - z * math.sin(INCL)), z * math.cos(INCL) + y * math.sin(INCL)
def _esf(a, e, r=1.0): a, e = math.radians(a), math.radians(e); return r * math.cos(e) * math.sin(a), r * math.sin(e), r * math.cos(e) * math.cos(a)      # azimute 0 = nuca, 180 = rosto

@functools.lru_cache(maxsize=70)
def _casco_costas(pid, vira, tom, S):
    """Capacete visto por trás, girado para o apresentador. Camada 200×210 un., centro em (100, 114)."""
    p = plateia_lugares()[pid]; c, c2, modelo, est = p["c"], p["c2"], p["modelo"], p["est"]; ox, oy = 100, 114; g = math.radians(clamp(p["giro"], -58, 58) + 3 * vira); sg = math.sin(g)
    lay = Image.new("RGBA", (int(200 * S), int(210 * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); con = CONT + (255,); lw = max(1, int(2.6 * S)); k2 = c2 + (255,)
    P = lambda v: ((ox + _proj(v, g)[0]) * S, (oy + _proj(v, g)[1]) * S)
    def q(*a): return tuple((v + (ox if i % 2 == 0 else oy)) * S for i, v in enumerate(a))
    def forma(dd, vs, cor, borda=True):
        pts = [P(v) for v in vs]; dd.polygon(pts, fill=cor)
        if borda: dd.line(pts + pts[:2], fill=con, width=lw, joint="curve")
    def malha(a0, a1, e0, e1, cor, na=7.5, ne=10):                                                # pedaço da esfera (só o que a câmera vê)
        A = np.linspace(a0, a1, max(2, int(abs(a1 - a0) / na) + 1)); E_ = np.linspace(e0, e1, max(2, int((e1 - e0) / ne) + 1))
        for i in range(len(A) - 1):
            for j in range(len(E_) - 1):
                v = [_esf(A[i], E_[j]), _esf(A[i + 1], E_[j]), _esf(A[i + 1], E_[j + 1]), _esf(A[i], E_[j + 1])]
                if max(_proj(u, g)[2] for u in v) > 0: dp.polygon([P(u) for u in v], fill=cor)
    def tira(w0, w1, cor, t0=-70, t1=215):                                                        # faixa que vai da nuca à testa, passando pelo alto
        T_ = np.radians(np.arange(t0, t1, 7.5)); f = lambda w, t: (w, math.sin(t) * math.sqrt(1 - w * w), math.cos(t) * math.sqrt(1 - w * w))
        for t, u in zip(T_, T_[1:]):
            v = [f(w0, t), f(w1, t), f(w1, u), f(w0, u)]
            if max(_proj(x, g)[2] for x in v) > -0.02: dp.polygon([P(x) for x in v], fill=cor)
    def moicano(frente):
        for t in range(150, -31, -20):                                                             # da testa (longe) pra nuca (perto)
            r = math.radians(t); b = [(0, math.sin(r + x) * 0.97, math.cos(r + x) * 0.97) for x in (-0.2, 0.2)]; h = 1.36 if 30 <= t <= 130 else 1.22; pt = (0, math.sin(r + 0.1) * h, math.cos(r + 0.1) * h)
            if (_proj(pt, g)[2] > 0.15) != frente: continue
            w = 0.13; forma(d, [(-w, *b[0][1:]), (-w, *b[1][1:]), pt, (w, *b[1][1:]), (w, *b[0][1:])], k2)
    if modelo == 1:                                                                               # orelhinhas
        for s in sorted((-1, 1), key=lambda s: _proj((s, 0, 0), g)[2]): forma(d, [(s * 0.93, 0.30, 0.0), (s * 0.86, 1.42, 0.0), (s * 0.22, 0.95, 0.0)], _cor(c, 0.86) + (255,))
    if modelo == 2: moicano(False)
    if modelo == 3: forma(d, [_esf(a, 14, 1.0) for a in range(130, 231, 10)] + [(math.sin(math.radians(a)) * 0.92, 0.16, math.cos(math.radians(a)) * 1.62) for a in range(225, 134, -10)], _cor(c2, 0.8) + (255,))      # aba do boné, pra frente
    casca = Image.new("L", lay.size, 0); dm = ImageDraw.Draw(casca); dm.ellipse(q(-52, -56, 52, 54), fill=255)
    qx = 42 * sg; dm.ellipse(q(qx - 25, -4, qx + 25, 46), fill=255)                                 # queixeira: aparece do lado pra onde a pessoa olha
    pint = Image.new("RGBA", lay.size, _cor(c, 0.58) + (255,)); dp = ImageDraw.Draw(pint); dp.ellipse(q(-58 + 10 * sg, -84, 58 + 10 * sg, 32), fill=_cor(c, 0.92) + (255,))
    if est == 0: tira(-0.2, 0.2, k2)
    elif est == 1: tira(-0.46, -0.2, k2); tira(0.2, 0.46, k2)
    for a in (-24, 24): malha(a - 8, a + 8, -42, -34, _cor(c, 0.34) + (255,))                         # saídas de ar da nuca
    if modelo == 3: malha(-180, 180, 12, 90, _cor(c2, 0.95) + (255,), 10, 13); malha(-180, 180, 6, 14, AZUL_CLARO + (255,)); malha(-17, 17, 10, 30, _cor(c, 0.7) + (255,))
    malha(82, 278, -22, 36, con, 7.5, 8); malha(88, 272, -16, 30, (26, 52, 104, 255), 7.5, 8); malha(92, 268, 14, 22, (196, 226, 255, 255), 7.5, 8)      # viseira: lateral visível do lado do palco, com reflexo
    if modelo == 4: malha(-92, 92, -8, 14, (18, 28, 54, 255)); malha(-92, 92, -2, 7, LIMAO + (255,)); malha(-13, 13, -11, 17, (18, 28, 54, 255))
    if modelo != 3: hx = 16 * (1 if sg >= 0 else -1); dp.ellipse(q(hx - 13, -48, hx + 13, -36), fill=tuple(min(255, v + 70) for v in c) + (255,))
    pint.putalpha(casca); lay.paste(Image.new("RGBA", lay.size, con), (0, 0), casca.filter(ImageFilter.MaxFilter(2 * max(1, int(1.4 * S)) + 1))); lay.alpha_composite(pint); d = ImageDraw.Draw(lay)
    d.rounded_rectangle(q(-38 + 5 * sg, 46, 38 + 5 * sg, 62), 8 * S, fill=(16, 26, 52, 255), outline=con, width=lw)      # forro do pescoço
    if modelo == 2: moicano(True)
    return lay.rotate(tom, resample=Image.BICUBIC, center=(ox * S, (oy + 52) * S)) if tom else lay

def _braco(pose, s, lado, o):
    """(cotovelo, pulso) do braço do lado s, ou None quando está pra frente do corpo (não se vê de costas). o = oscilação -1..1."""
    forte = s == lado
    if pose == "alto": return (s * 88, 14), (s * (20 + 13 * o), -84)                       # palmas no alto
    if pose == "festa": return (s * 94, 40 - 5 * o), (s * (92 + 7 * o * s), -34 - 10 * o)
    if pose == "punho" and forte: return (s * 90, 32 - 8 * o), (s * 80, -42 - 16 * o)
    if pose == "placa" and forte: return (s * 88, 40), (s * (74 + 3 * o), -30)
    return (s * 64, 150), (s * 56, 200)                                                 # descansando

@functools.lru_cache(maxsize=40)
def plaquinha(letra, S, acesa):
    n = 88; lay = Image.new("RGBA", (int(n * S), int(n * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((2 * S, 2 * S, (n - 2) * S, (n - 2) * S), 17 * S, fill=CONT + (255,))
    d.rounded_rectangle((5 * S, 5 * S, (n - 5) * S, (n - 5) * S), 14 * S, fill=(LIMAO if acesa else (240, 246, 255)) + (255,))
    d.rounded_rectangle((10 * S, 10 * S, (n - 10) * S, (n - 10) * S), 10 * S, outline=(NAVY if acesa else AZUL) + (255,), width=max(1, int(3 * S)))
    d.text((n * S / 2, n * S / 2), letra, font=fonte(800, int(54 * S)), fill=(NAVY if acesa else AZUL_ESC) + (255,), anchor="mm")
    return lay

@functools.lru_cache(maxsize=120)
def _pessoa_sprite(pid, pa, pb, kq, oq, vira, tom, letra, acesa):
    """Pessoa de costas: braços, tronco, capacete. A luz do palco vem de cima e do centro (recorte azul claro)."""
    p = plateia_lugares()[pid]; sc = p["sc"]; S = sc * SUPER[p["fi"]]; PALT = ALTURA[p["fi"]]; k = kq / 5; o = oq / 4; lado = p["lado"]
    lay = Image.new("RGBA", (int(PLARG * S), int(PALT * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); j, j2 = C_JAQ[p["jaq"]]
    sg = math.sin(math.radians(clamp(p["giro"], -58, 58))); cb = math.cos(math.radians(p["giro"] * 0.7))
    def X(x, y): return ((PX + x * cb + sg * 0.16 * max(0, 60 - y)) * S, (PY + y - x * sg * 0.13) * S)      # ombros e braços giram junto com a cabeça
    def pol(pts, cor, lw=0):
        d.polygon([X(*q) for q in pts], fill=cor + (255,))
        if lw: d.line([X(*q) for q in pts + pts[:1]], fill=CONT + (255,), width=max(1, int(lw * S)), joint="curve")
    def lin(a, b, w_, cor):
        (x0, y0), (x1, y1) = X(*a), X(*b); r = w_ * S / 2; d.line((x0, y0, x1, y1), fill=cor + (255,), width=max(1, int(w_ * S)))
        for x, y in ((x0, y0), (x1, y1)): d.ellipse((x - r, y - r, x + r, y + r), fill=cor + (255,))
    for s in (-1, 1):
        a, b = _braco(pa, s, lado, o), _braco(pb, s, lado, o); el = tuple(lerp(u_, v_, k) for u_, v_ in zip(a[0], b[0])); wr = tuple(lerp(u_, v_, k) for u_, v_ in zip(a[1], b[1]))
        ln = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; u = ((wr[0] - el[0]) / ln, (wr[1] - el[1]) / ln); v = (-u[1], u[0]); om = (s * 58, 88); m = (wr[0] + u[0] * 12, wr[1] + u[1] * 12)
        if letra and s == lado and pb == "placa":
            c = (wr[0], wr[1] - 58 * k - 6); lin(m, c, 8, CONT); pl = plaquinha(letra, S * 0.74, acesa).rotate(-4 * s + 5 * o, resample=Image.BICUBIC, expand=True)
            x, y = X(*c); lay.alpha_composite(pl, (int(x - pl.width / 2), max(0, int(y - pl.height / 2))))
        for w_, cor in ((38, CONT), (32, _cor(j, 1.1))): lin(om, el, w_, cor)
        for w_, cor in ((35, CONT), (29, _cor(j, 1.18))): lin(el, wr, w_, cor)
        lin((wr[0] - u[0] * 7, wr[1] - u[1] * 7), wr, 29, j2)                                                  # punho
        aberta = pb in ("alto", "festa")                                                                        # luva: mão aberta (festa, palmas) ou fechada
        if aberta:
            ds = [(q, 30 - abs(q) * 0.5, q * 1.5) for q in (-10, -3.4, 3.4, 10)]
            for w_, cor in ((13, CONT), (9, (70, 80, 108))):
                for q, L, ab in ds: lin((m[0] + v[0] * q, m[1] + v[1] * q), (m[0] + u[0] * L + v[0] * (q + ab * .4), m[1] + u[1] * L + v[1] * (q + ab * .4)), w_, cor)
                lin(m, (m[0] + u[0] * 10 - v[0] * 23 * s, m[1] + u[1] * 10 - v[1] * 23 * s), w_, cor)
        lin(m, m, 34, CONT); lin(m, m, 28, (70, 80, 108)); lin((m[0] - v[0] * 7, m[1] - v[1] * 7), (m[0] + v[0] * 7, m[1] + v[1] * 7), 4, (128, 142, 176))
    pol([(-30, 56), (-56, 66), (-71, 92), (-66, 160), (-66, 460), (66, 460), (66, 160), (71, 92), (56, 66), (30, 56)], j, 5)
    e = pid % 4; xo = -20 * sg                                                                 # detalhe das costas: vai pro lado oposto ao do olhar
    if e == 0: pol([(-67, 112), (67, 112), (66, 130), (-66, 130)], j2)
    elif e == 1: pol([(-34 + xo, 100), (xo, 118), (34 + xo, 100), (34 + xo, 114), (xo, 132), (-34 + xo, 114)], j2)
    elif e == 2: pol([(-7 + xo, 66), (7 + xo, 66), (7 + xo, 460), (-7 + xo, 460)], j2)
    cap = _casco_costas(pid, vira, tom, S); lay.alpha_composite(cap, (int((PX - 100) * S), int((PY - 114) * S)))
    fim = (int(PLARG * sc), int(PALT * sc)); R = min(S, sc)                                   # tom e fio de luz na menor resolução, só na área desenhada
    if S > sc: lay = lay.resize(fim, Image.LANCZOS)
    x0, y0, x1, y1 = lay.getbbox(); x0, y0 = max(0, x0 - 4), max(0, y0 - 4); x1, y1 = min(lay.width, x1 + 4), min(lay.height, y1 + 4)
    arr = np.asarray(lay.crop((x0, y0, x1, y1))).astype(np.float32); A = arr[..., 3] / 255; n = max(2, int(1.7 * R + 0.5)); w = 1 if p["x"] < CX else -1
    cima = A * (1 - np.roll(A, n, axis=0)); cen = A * (1 - np.roll(np.roll(A, -n * w, axis=1), n // 2, axis=0)); rim = np.clip(cima * 0.8 + cen, 0, 1)
    rim = np.asarray(Image.fromarray((rim * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(0.6 * R)), np.float32)[..., None] * (FIO[p["fi"]] / 255) * (A > 0.5)[..., None]
    yy = (np.arange(y0, y1, dtype=np.float32) / (440 * R))[:, None, None]; f = (0.98, 0.93, 0.87, 0.79)[p["fi"]]; rgb = arr[..., :3]
    lim = (rgb[..., 0] > rgb[..., 2] + 50) & (rgb[..., 1] > rgb[..., 2] + 60)
    L = np.clip((rgb @ np.array([0.30, 0.59, 0.11], np.float32))[..., None] * (f - 0.42 * np.clip((yy - 0.42) / 0.4, 0, 1)) / 255 + 0.1 * (1 - f), 0, 1)
    pen = np.array([7, 19, 46], np.float32) + (L ** 0.85) * np.array([40, 74, 128], np.float32)                              # tudo em azul-marinho
    if lim.any(): pen[lim] = np.array([86, 112, 34], np.float32) * (0.35 + 0.75 * L[lim])                                       # limão apagado
    arr[..., :3] = pen + (np.array([120, 178, 238], np.float32) - pen) * rim
    out = Image.new("RGBA", lay.size, (0, 0, 0, 0)); out.paste(Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA"), (x0, y0)); return out if out.size == fim else out.resize(fim, Image.BILINEAR)

# ---- comportamento (cada um no seu tempo) ----
def _letra_de(p, k): return "ABC"[(p["placa"] * 2 + k * 2 + p["placa"] // 3) % 3]        # mistura fixa: não olha a resposta certa

@functools.lru_cache(maxsize=None)
def _trilha(pid):
    """Trilha da pessoa: [(t, pose, letra, acesa, pulo 0..1, animado)], montada uma vez a partir da linha do tempo."""
    p = plateia_lugares()[pid]; at = p["atraso"]; um_braco = False; tem = p["placa"] >= 0
    fest = "punho" if um_braco else ("festa", "alto", "festa", "punho")[(pid * 3) % 4]                 # os do corredor só levantam o braço de fora
    ev = [(-1.0, "senta", "", False, 0.0, False)]
    for k, Q in enumerate(T.Q):
        l = _letra_de(p, k) if tem else ""
        if tem: ev.append((Q.n[0] + 0.25 + 0.75 * ((p["placa"] * 3 + k) % 4), "placa", l, False, 0.0, False))     # sobem aos poucos na contagem
        if tem and l == PERG[k]["certa"]: ev.append((Q.r0 + at * 0.5, "placa", l, True, 0.10, True))
        elif (pid * 7 + k * 4) % 9 < 5: ev.append((Q.r0 + 0.05 + at, "punho" if um_braco or (pid + k) % 2 else "festa", "", False, 0.15, True))                    # só alguns braços
        else: ev.append((Q.r0 + 0.05 + at, "senta", "", False, 0.0, False))
        ev.append((Q.r0 + 1.75 + 2.2 * at, "senta", "", False, 0.0, False))
    ev += [(T.P.lenda + 0.02 + at * 0.7, "punho" if um_braco or p["fi"] == 3 and pid % 2 else ("festa", "alto", "festa", "punho")[pid % 4], "", False, 0.7, True), (T.C.sw + 0.2 + 1.2 * at, "senta", "", False, 0.0, False)]
    return sorted(ev, key=lambda e: e[0])

def _estado(p, t):
    ks = _trilha(p["id"]); i = max(0, sum(1 for e in ks if e[0] <= t) - 1); t0, pose, letra, acesa, pu, fe = ks[i]; ant = ks[i - 1] if i else ks[0]
    k = 1.0 if i == 0 else ease_io(prog(t, t0, 0.26))
    if not letra and ant[2] and k < 0.5: pa, pb, kk, letra, acesa = pose, "placa", 1 - k, ant[2], ant[3]
    else: pa, pb, kk = ant[1], pose, (1.0 if letra and ant[2] == letra else k)
    sn = lambda f, o=0.0: math.sin(t * f * p["vel"] + p["ph"] + o); vel = VEL_POSE.get(pose, (8 if acesa else 2) if pose == "placa" else 0)
    ten = tensao(t); pulo = lerp(ant[4], pu, k)
    dy = -pulo * (16 + 44 * abs(sn(5.6))) + 2.2 * sn(1.7) + 5 * ten * (1 - pulo); dx = 4 * sn(3.1) if fe else 2.6 * sn(0.8)
    tom = 6 * sn(5.6, 1) if fe else 3.2 * sn(0.6); vira = int(round(1.4 * sn(0.43, 2)))                    # balanço leve: o olhar continua no palco
    return dict(pa=pa, pb=pb, kq=int(round(kk * 5)), oq=int(round(sn(vel) * 4)) if vel else 0, vira=vira, tom=int(round(tom / 2)) * 2, letra=letra, acesa=acesa), dx, dy

def _dentro(spr, x, y, tam):
    """(sprite recortado, destino): alpha_composite não aceita destino fora da imagem."""
    x0, y0, x1, y1 = max(0, -x), max(0, -y), min(spr.width, tam[0] - x), min(spr.height, tam[1] - y)
    if x1 <= x0 or y1 <= y0: return Image.new("RGBA", (1, 1)), (0, 0)
    return spr.crop((x0, y0, x1, y1)), (max(0, x), max(0, y))

def _recuo(p, t): return 0.0, 122 * k_fecho(t)                                           # no fecho a câmera recua: a plateia desce e abre a frente do palco pros selos

def luz_plateia(t):
    """Nível de luz da plateia: penumbra sempre; acende um pouco só no 5 de 5; quase apaga no fecho, pros selos."""
    L = T.P.lenda; f = 1 + 0.38 * ease(prog(t, L, 0.3)) * (1 - ease_io(prog(t, T.C.sw - 0.4, 0.8)))
    return f * (1 - 0.72 * k_fecho(t))

# ---- fecho: a câmera recua, a luz da plateia cai e os selos ganham lugar próprio na penumbra da frente do palco ----
FECHO_MODO = "recua"                                                                      # "recua" (escolhida) ou "lado" (ele dá um passo pro lado)
RAIO_Y = 760                                                                               # centro dos raios do fundo
FECHO_Z, FECHO_Y = 0.92, 290                                                              # zoom final e altura que fica parada
SELOS_CX = (316, 1366, 764, 1490)
def k_fecho(t): return ease_io(prog(t, T.C.t_rec, 0.75))

def recua_palco(img, t):
    k = k_fecho(t)
    if k <= 0: return img
    if FECHO_MODO == "recua":                                                             # o palco reduz; as laterais continuam o cenário (raios seguem retos)
        z = lerp(1.0, FECHO_Z, k); a = np.asarray(img.convert("RGB")); y = np.arange(H, dtype=np.float32); ys = np.where(y < FECHO_Y, y, FECHO_Y + (y - FECHO_Y) / z)
        base = Image.fromarray(a).transform((W, H), Image.AFFINE, (1 / z, 0, CX - CX / z, 0, 1, 0), resample=Image.BICUBIC); ar = np.asarray(base).copy()
        xs = CX + (np.arange(W) + 0.5 - CX) / z - 0.5; fora = np.flatnonzero((xs < 1) | (xs > W - 2))
        if len(fora):
            q = (CX - 2) / np.abs(xs[fora] - CX); Y = np.arange(H)[:, None]; parede = (Y > 145) & (Y < PAREDE - 30)
            esp = np.where(xs[fora] < 1, 2 - xs[fora], 2 * (W - 2) - xs[fora])                                          # treliça e piso: espelhados
            sx = np.where(parede, np.where(xs[fora] < CX, 2, W - 3), esp).clip(0, W - 1).astype(int); sy = np.where(parede, RAIO_Y + (Y - RAIO_Y) * q, Y).clip(0, H - 1).astype(int)
            ar[:, fora] = a[sy, sx]
        i = np.clip(ys, 0, H - 2).astype(int); f = np.clip(ys - i, 0, 1)[:, None, None]; img = Image.fromarray((ar[i] * (1 - f) + ar[i + 1] * f).astype(np.uint8)).convert("RGBA")
    g = np.clip((np.arange(H) - 1306) / 46, 0, 1); g = g * g * (3 - 2 * g) * 235 * k                                     # frente do palco escura e limpa
    lay = novo((2, 8, 23, 255)); lay.putalpha(Image.fromarray(np.repeat(g[:, None], W, axis=1).astype(np.uint8), "L")); img.alpha_composite(lay); return img

@functools.lru_cache(maxsize=1)
def _selos_par():
    """Os dois selos do arquivo do designer, cortados no vão entre eles (mesmos pixels): (imagem, x do centro)."""
    s = mm._selos(370); m = int(s.width * 245 / 520); return [(s.crop((0, 0, m, s.height)), CX - s.width / 2 + m / 2), (s.crop((m, 0, s.width, s.height)), CX - s.width / 2 + (m + s.width) / 2)]

def selos_fecho(img, t):
    """Chamada final (Léo, 15/12): "Baixe agora o MinhaMoto" e os selos oficiais, soltos na penumbra; cada selo cresce de leve quando é citado."""
    C = T.C; p = prog(t, C.t_baixa, 0.45)
    if p <= 0: return
    q = ease(p); pulso = [ease(prog(t, x, 0.18)) * (1 - ease_io(prog(t, x + 0.75, 0.45))) for x in C.t_lojas]
    luz = Image.new("L", (W, H), 0); d = ImageDraw.Draw(luz); d.ellipse((CX - 260, 1376, CX + 260, 1500), fill=int(105 * q * (0.9 + 0.1 * math.sin(t * 2.4))))
    for (_, x), f in zip(_selos_par(), pulso):
        if f > 0.01: d.ellipse((x - 120, 1404, x + 120, 1502), fill=int(105 + 130 * f))
    br = Image.new("RGBA", (W, H), (46, 120, 236, 0)); br.putalpha(luz.filter(ImageFilter.GaussianBlur(26))); img.alpha_composite(br)
    a, b = linha("Baixe agora o ", 600, 35, BRANCO), linha("MinhaMoto", 700, 35, AZUL_CLARO); x0 = CX - (larg("Baixe agora o ", 600, 35) + larg("MinhaMoto", 700, 35)) / 2; y = 1392 + 12 * (1 - q)
    cola_centro(img, a, x0 + larg("Baixe agora o ", 600, 35) / 2, y, q); cola_centro(img, b, x0 + larg("Baixe agora o ", 600, 35) + larg("MinhaMoto", 700, 35) / 2, y, q)
    for i, ((s, x), f) in enumerate(zip(_selos_par(), pulso)):
        qi = ease(prog(t, C.t_baixa + 0.10 + 0.10 * i, 0.4)); cola_centro(img, s, x, 1452 + 14 * (1 - qi), qi, 1 + 0.06 * f)

PLACAS_ACESAS = []                                                                       # plaquinhas no quadro (pra não apagarem na luz baixa)
@functools.lru_cache(maxsize=1)
def _piso_plateia():
    """Penumbra do piso do auditório."""
    m = np.repeat((np.clip((np.arange(H) - 1400) / 120, 0, 1) * 235)[:, None], W, axis=1).astype(np.uint8); lay = novo((3, 11, 30, 255)); lay.putalpha(Image.fromarray(m, "L"))
    return lay

def plateia_camada(t, piso=True):
    lay = _piso_plateia().copy() if piso else novo(); PLACAS_ACESAS.clear()
    for fi in range(len(FILAS)):
        gente = [p for p in plateia_lugares() if p["fi"] == fi]; fila = novo()
        for p in gente:
            e, dx, dy = _estado(p, t); sc = p["sc"]; rx, ry = _recuo(p, t); x, y = p["x"] + dx * sc + rx, p["y"] + dy * sc + ry
            fila.alpha_composite(*_dentro(_pessoa_sprite(p["id"], **e), int(round(x - PX * sc)), int(round(y - PY * sc)), lay.size))
            if e["letra"] and e["kq"] >= 3:
                s = p["lado"]; PLACAS_ACESAS.append((x + s * 74 * sc, y - (30 + 64 * e["kq"] / 5) * sc, 34 * sc))
        lay.alpha_composite(fila.filter(ImageFilter.GaussianBlur((0, 0, 0, 2.2)[fi])) if fi > 2 else fila)          # a fileira da frente fica fora de foco
    f = luz_plateia(t)
    if abs(f - 1) > 0.01:
        r, g, b, a = lay.split(); lay = Image.merge("RGBA", [c.point(lambda v: int(min(255, v * f))) for c in (r, g, b)] + [a])
    return lay

def poe_plateia(img, t, palmas=0.0, afunda=0.0): img.alpha_composite(plateia_camada(t))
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

OLHOS_LED = True     # CHAVE: False desliga os "olhos" de LED da viseira (volta aos dois reflexos quentes)
LED = (150, 214, 255)

def _olhos(lay, mv, t, olhos):
    """Dois 'olhos' de LED azul-claro DENTRO da viseira escura (nenhum rosto): piscam, olham, sorriem, ficam atentos, fazem 'ih'."""
    est, ox, oy = olhos or ("normal", 0.0, 0.0); S = 2
    if est in ("normal", "atento") and ((t + 0.37) % 3.4) < 0.11: est = "pisca"
    gl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); d = ImageDraw.Draw(gl); c = LED + (255,)
    for cx0 in (49, 79):
        cx = cx0 + ox * 7; cy = 73 + oy * 5; sl = 1 if cx0 < 64 else -1
        if est == "pisca": d.rounded_rectangle(((cx - 6.5) * S, (cy - 1.4) * S, (cx + 6.5) * S, (cy + 1.4) * S), int(1.4 * S), fill=c)
        elif est == "feliz": d.arc(((cx - 7.5) * S, (cy - 4) * S, (cx + 7.5) * S, (cy + 10) * S), 200, 340, fill=c, width=int(3.4 * S))
        elif est == "atento": d.ellipse(((cx - 6.2) * S, (cy - 8.2) * S, (cx + 6.2) * S, (cy + 8.2) * S), fill=c)
        elif est == "ih":
            d.ellipse(((cx - 4) * S, (cy - 2) * S, (cx + 4) * S, (cy + 6) * S), fill=c)
            d.line(((cx - 6 * sl) * S, (cy - 5) * S, (cx + 5 * sl) * S, (cy - 9.5) * S), fill=c, width=int(2.6 * S))
        else: d.rounded_rectangle(((cx - 5.2) * S, (cy - 7) * S, (cx + 5.2) * S, (cy + 7) * S), int(4.6 * S), fill=c)
    halo = gl.filter(ImageFilter.GaussianBlur(4 * S))
    for camada in (halo, gl):
        camada.putalpha(ImageChops.multiply(camada.getchannel("A"), mv)); lay.alpha_composite(camada)

def capacete_vivo(t, olhos=None):
    """Capacete + olhos de LED + reflexo dos refletores correndo pela viseira."""
    base, mv = capacete(); lay = base.copy(); S = 2
    if OLHOS_LED: _olhos(lay, mv, t, olhos)
    q = (t * 0.45) % 1.0; x = lerp(-10, 140, q)
    gl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    dg.polygon([(x * S, 53 * S), ((x + 9) * S, 53 * S), ((x - 6) * S, 93 * S), ((x - 15) * S, 93 * S)], fill=(255, 255, 255, 60))
    if not OLHOS_LED:
        for k, (dx, dy) in enumerate(((84, 64), (96, 68))):                                        # dois pontinhos de luz quente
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
    ext = dict(aberta=(1, 1, 1, 1), relax=(1, 1, 1, 1), aponta=(1, 0, 0, 0), n1=(1, 0, 0, 0), n2=(1, 1, 0, 0), n3=(1, 1, 1, 0), n4=(1, 1, 1, 1),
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
    elif forma == "joinha":                                                             # punho fechado, polegar pra cima (ao longo do antebraço)
        pecas.append(("l", Q(14, ts * 12), Q(38, ts * 13), 9))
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
    cap = capacete_vivo(t, p.get("olhos")); g = p.get("cab", 0.0)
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
        forma = p["m" + lado]; esc = MAO * p.get("esc_" + lado, 1.0); wrp = P(*wr)           # MESMA luva nos dois braços
        if forma == "mic":
            centro = (wrp[0] + u[0] * 14 * esc, wrp[1] + u[1] * 14 * esc)
            bola = _microfone(d, S, centro, p.get("mic_ang", 0.0))
            _mao(d, S, P, wrp, u, ts, "mic", esc); _bola_mic(d, S, bola)
        elif forma == "chave":                                                       # chave de boca na mão (mecânico de calçada)
            _mao(d, S, P, wrp, u, ts, "punho", esc); v = (-u[1], u[0]); c0 = (wrp[0] + u[0] * 15 * esc, wrp[1] + u[1] * 15 * esc)
            a = (c0[0] - v[0] * ts * 10, c0[1] - v[1] * ts * 10); b = (c0[0] + v[0] * ts * 52, c0[1] + v[1] * ts * 52)
            for cor, w_ in ((CONT, 13), ((170, 180, 198), 8)): d.line((a[0] * S, a[1] * S, b[0] * S, b[1] * S), fill=cor + (255,), width=w_ * S)
            for cor, r in ((CONT, 13), ((170, 180, 198), 10)): d.ellipse(((b[0] - r) * S, (b[1] - r) * S, (b[0] + r) * S, (b[1] + r) * S), fill=cor + (255,))
            e_ = (b[0] + v[0] * ts * 7, b[1] + v[1] * ts * 7); d.ellipse(((e_[0] - 5) * S, (e_[1] - 5) * S, (e_[0] + 5) * S, (e_[1] + 5) * S), fill=(14, 30, 62, 255))
            _mao(d, S, P, wrp, u, ts, "punho", esc)
        else:
            _mao(d, S, P, wrp, u, ts, forma, esc)
    return _recorte(lay).resize((AP_LW, AP_LH), Image.LANCZOS)

# --- poses (cada uma é função do tempo local u desde o seu início) ---
# Proporção (r2): os dois braços têm os mesmos segmentos (L1, L2), a mesma grossura e a MESMA luva (MAO) em todas as poses;
# nenhuma pose aumenta a mão. Se o braço não alcança, o corpo inclina (gira) ou dá um passo (dx).
MAO = 1.06
BASE = dict(e1=14, e2=6, me="relax", d1=14, d2=-128, md="mic", mic_ang=-6, cab=0.0, cab_dx=0.0, pula=0.0, abre=0.0, agacha=0.0,
            esc_e=1.0, esc_d=1.0, aceno_cab=0.0, inclina=0.0, dx=0.0, gira=0.0)

def _pose(nome, u, kw):
    p = dict(BASE); sn = math.sin
    if nome == "acena":    p.update(e1=130, e2=164 + 20 * sn(u * 10), me="aberta", cab=-6)
    elif nome == "entra":  p.update(e1=120, e2=150 + 22 * sn(u * 12), me="aberta", cab=-8, abre=0.5)
    elif nome == "apresenta": p.update(e1=100, e2=116, me="aberta", cab=-4, gira=-2)
    elif nome == "fala":   p.update(e1=44 + 8 * sn(u * 3.2), e2=100 + 10 * sn(u * 3.2 + 1), me="aberta")
    elif nome == "aponta": a = kw.get("ang", 140); p.update(e1=a - 8, e2=a + 4, me="aponta", cab=-6, gira=-2.5)
    elif nome == "pensa":  p.update(e1=34, e2=-150, me="punho", cab=10, cab_dx=-3)
    elif nome == "atento": p.update(e1=30 + 3 * sn(u * 7), e2=-120, me="punho", cab=-3, agacha=0.25)
    elif nome == "conta":  p.update(e1=100, e2=172, me=kw["mao"], cab=-7, esc_e=1.0 + 0.08 * (1 - ease(clamp(u / 0.25))), agacha=0.2)
    elif nome == "ombros": p.update(e1=30, e2=70 + 6 * sn(u * 6), me="aberta", cab=12, cab_dx=-4, agacha=0.15)
    elif nome == "ih":     p.update(e1=40, e2=-160, me="aberta", cab=-12 + 3 * sn(u * 18), cab_dx=4, agacha=0.3)
    elif nome == "maisoumenos": p.update(e1=74, e2=100 + 16 * sn(u * 15), me="aberta", cab=6 * sn(u * 7))
    elif nome == "joinha":
        pul = 10 * max(0.0, sn(math.pi * u / 0.35)) if u < 0.35 else 0.0
        p.update(e1=60, e2=168, me="joinha", cab=-8, pula=pul, gira=-3)
    elif nome == "soco_ar":
        k = abs(sn(u * 8)) if u < 1.3 else 0.3
        p.update(e1=146, e2=176 - 18 * k, me="punho", cab=-8, pula=12 * k if u < 1.3 else 0.0, abre=0.5)
    elif nome == "danca":
        a = sn(u * 9.5) if u < 1.6 else 0.0
        p.update(e1=118 + 26 * a, e2=150 + 24 * a, me="punho", d1=40 - 22 * a, d2=-128, cab=9 * a, dx=13 * a, pula=7 * abs(a), abre=0.5, gira=3 * a)
    elif nome == "chave":  p.update(e1=48, e2=96 + 30 * sn(u * 9), me="chave", cab=8, cab_dx=-3, agacha=0.2)
    elif nome == "comemora":
        pulos = 12 * abs(sn(math.pi * u / 0.5)) if u < 1.0 else 0.0                   # braços em V aberto (não sobem no texto do telão)
        p.update(e1=126 + 5 * sn(u * 14), e2=156, me="punho", d1=122 - 6 * sn(u * 14), d2=-158, md="mic", mic_ang=-4,
                 pula=pulos * kw.get("forca", 1.0), abre=1.0 if u < 1.0 else 0.4, agacha=0.5 * max(0, math.cos(math.pi * u / 0.5)) if u < 1.0 else 0.0)
    elif nome == "aponta_cel": p.update(e1=146, e2=158, me="aponta", cab=-8)                 # aponta pro alto do celular, sem invadir
    elif nome == "apresenta_cel": p.update(e1=140, e2=150 + 4 * sn(u * 2.5), me="aberta", cab=-8)  # palma aberta no alto, ao lado do celular
    if nome not in ("comemora", "danca"):
        p["d2"] += 3 * sn(u * 2.1)                               # microfone vivo
    p["inclina"] = kw.get("inclina", 0.0); p["cab"] += 5 * p["inclina"]; p["agacha"] += 0.4 * p["inclina"]
    return p

# olhos de cada pose na folha de poses
OLHOS_POSE = dict(comemora=("feliz", 0, 0), conta=("atento", 0, 0), ih=("ih", 0.6, -0.2), ombros=("ih", 0, 0), aponta=("normal", -0.6, -1),
                  joinha=("feliz", 0, 0), danca=("feliz", 0, 0), soco_ar=("feliz", 0, 0), atento=("atento", 0, 0), aponta_cel=("normal", -1, 0.2))
POSES_FOLHA = [("atento", 0.3, {}), ("ih", 0.2, {}), ("ombros", 0.2, {}), ("maisoumenos", 0.1, {}), ("joinha", 0.5, {}),
               ("soco_ar", 0.15, {}), ("danca", 0.15, {}), ("chave", 0.1, {}), ("apresenta_cel", 0, {}), ("conta", 0.5, dict(mao="n3", inclina=1.0))]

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
    if t < ENTRADA:                                                    # entrada com personalidade: chega pulando pela direita
        q = t / ENTRADA; cur["dx"] += 250 * (1 - ease(q)); cur["pula"] += 26 * abs(math.sin(math.pi * q * 2)) * (1 - q)
    cur["olhos"] = olhos_em(t)
    return cur

ENTRADA = 0.6
def olhos_em(t):
    """Olhos de LED: trilha (t, estado, dx, dy) montada na linha do tempo; muda com uma piscada rápida."""
    ks = T.olhos; i = max(0, sum(1 for k in ks if k[0] <= t) - 1); t0, est, dx, dy = ks[i]
    if i > 0 and t - t0 < 0.12:
        _, _, px, py = ks[i - 1]; q = (t - t0) / 0.12; dx, dy = lerp(px, dx, q), lerp(py, dy, q)
    return est, dx, dy

def balanco(t):
    """Balanço contínuo do corpo (peso de um pé pro outro): deslocamento x e inclinação em graus."""
    return 3.0 * math.sin(t * 1.25), 1.1 * math.sin(t * 1.25 + 0.6)

# ap_estado(t): definido mais abaixo (depende da cena do app do episódio)

@functools.lru_cache(maxsize=2)
def camada_ap(t):
    """(camada final, x, y do canto) do apresentador no quadro, ou None."""
    e = ap_estado(t)
    if not e or e[1] <= 0.01: return None
    x, a, k = e; k *= AP_ESC; bx, ang = balanco(t)
    p = pose_ap(t); lay = desenha_apresentador(p, t)
    bx += p.get("dx", 0.0); ang += p.get("gira", 0.0)                                  # passo / corpo que gira
    k0 = k; k = k0 * (1 + 0.07 * p.get("inclina", 0.0))                              # inclina pra câmera: cresce a partir da cintura
    if abs(ang) > 0.05: lay = lay.rotate(ang, resample=Image.BICUBIC, center=(AP_OX, AP_OY))
    if abs(k - 1) > 0.003: lay = mm.escala(lay, k)
    py = AP_Y - CINTURA * k0
    return lay, x + bx - AP_OX * k, py - (AP_OY - CINTURA) * k, a, x + bx

CINTURA = 120                                                                         # pivô da inclinação (px acima dos pés)

@functools.lru_cache(maxsize=1)
def _sombra_pes():
    return aa(300, 60, lambda d, S: d.ellipse((30 * S, 18 * S, 270 * S, 44 * S), fill=(0, 4, 14, 200)), 1).filter(ImageFilter.GaussianBlur(7))

def apresentador(img, t, ja=None):
    c = ja or camada_ap(t)
    if not c: return
    lay, x0, y0, a, xp = c
    mm.brilho(img, xp, AP_Y - 220, 300, AZUL_CLARO, 0.2 * a)                       # luz de acompanhamento atrás dele
    cola(img, _sombra_pes().resize((230, 46), Image.BILINEAR), xp - 115, AP_Y - 25, a)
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
# QUIZ DE 5 PERGUNTAS (rodada 2, 15/12)
# =====================================================================================================================
PERG = EP["perguntas"]; NQ = len(PERG)
assert NQ == 5 and all(sorted(q["opcoes"]) == ["A", "B", "C"] and q["certa"] in "ABC" for q in PERG)
HDR_Y = 503                                  # centro do cabeçalho do telão (projeto)
Q_Y0, OP_GAP, CONT_MAX = 562, 10, 1010        # topo da pergunta; nada de texto abaixo de CONT_MAX (o capacete fica livre)
OP_H = {1: 92, 2: 122}                         # (r2: a contagem saiu do telão, o texto cresceu e ocupa o pé do telão)
OP_TX = 112; OP_TW = LIN_W - OP_TX - 26
SELO_W = 128                                   # selo "Certa": DENTRO da barra da certa, encostado à direita (mesmo lugar sempre)
Q_TAMS = [corpo_que_cabe([l for l, _ in q["pergunta"]], 700, 56, LIN_W) for q in PERG]      # corpo da pergunta (o maior que cabe)
OP_TAM = corpo_que_cabe([l for q in PERG for ls in q["opcoes"].values() for l in ls], 700, 46, OP_TW - SELO_W - 24)  # sobra lugar pro selo  # um só pras opções
EXP_TAM = corpo_que_cabe([l for q in PERG for l in q["explicacao"]["linhas"]], 700, 54, LIN_W)

def _layout(qi):
    q = PERG[qi]; assert len(q["pergunta"]) <= 2, "pergunta com mais de 2 linhas não cabe no telão"
    y = Q_Y0 + len(q["pergunta"]) * int(Q_TAMS[qi] * 1.22) + 16; out = {}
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
    lay.alpha_composite(peca_letra(letra, 70, estado), (14, (h - 70) // 2))
    if estado == "apagada": lay.alpha_composite(xis(40), (14 + 70 - 28, (h - 70) // 2 + 70 - 28))
    ls = PERG[qi]["opcoes"][letra]; cor = (118, 136, 166) if estado == "apagada" else BRANCO
    passo = int(OP_TAM * 1.18); alt = linha("Ag", 700, OP_TAM, cor).height
    y0 = (h - (passo * (len(ls) - 1) + alt)) // 2
    for i, l in enumerate(ls):
        assert larg(l, 700, OP_TAM) <= OP_TW, l
        lay.alpha_composite(linha(l, 700, OP_TAM, cor), (OP_TX - 6, y0 + i * passo))
    return lay

@functools.lru_cache(maxsize=1)
def selo_certa(): return mm._pilula("Certa", 700, 26, LIMAO, NAVY, (20, 6), None, "", AZUL, None)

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

DOT_R = 19
DOT_X = [LIN_X0 + LIN_W - 22 - 46 * k for k in range(NQ - 1, -1, -1)]

def _barras(d, S, x0, cy, n, h=22, cor_on=LIMAO, cor_off=(40, 66, 110)):
    for i in range(4):                                                               # 4 barrinhas de sinal: o nível
        hh = h * (0.4 + 0.2 * i); x = x0 + i * 9
        d.rounded_rectangle((x * S, (cy + h / 2 - hh) * S, (x + 6) * S, (cy + h / 2) * S), 2 * S, fill=(cor_on if i < n else cor_off) + (255,))

@functools.lru_cache(maxsize=None)
def pilula_nivel(qi, tam=26):
    """Etiqueta de dificuldade: 4 barrinhas (acesas = nível) + 'Fácil'/'Média'/'Difícil'/'Muito difícil'. Sem vermelho/âmbar."""
    q = PERG[qi]; tl = linha(q["rotulo"], 700, tam, BRANCO); hb = int(tam * 0.8); bw = int(tam * 1.4)
    w = 18 + bw + 10 + tl.width + 20; h = int(tam * 1.7)
    lay = grad_ret(w, h, h // 2, (16, 46, 104), (8, 28, 70), borda=(70, 130, 220), esp=2)
    esc = tam / 28
    def f(d, S):
        for i in range(4):
            hh = hb * (0.4 + 0.2 * i); x = 2 + i * 9 * esc
            d.rounded_rectangle((x * S, (h / 2 + hb / 2 - hh) * S, (x + 6 * esc) * S, (h / 2 + hb / 2) * S), int(2 * S * esc),
                                fill=(LIMAO if i < q["nivel"] else (40, 66, 110)) + (255,))
    lay.alpha_composite(aa(bw + 4, h, f), (16, 0))
    lay.alpha_composite(tl, (18 + bw + 10, (h - tl.height) // 2)); return lay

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
_SINT = os.path.join(TMP, "sintetico-R1-5-G1-r2.json")

def gera_sintetico(g="G1", ritmo=2.7, pausa=0.35):
    """Tempo SINTÉTICO no formato do alinhar.py: ~2,6 palavras/s, 0,35 s entre falas, '3… 2… 1…' com 1 s por número."""
    pal, fl, t = [], [], 0.2
    for k, f in enumerate(_falas(g)):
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
        d = _tempos(g)
    esperado = _falas(g)
    assert [f["texto"] for f in d["falas"]][:1 + 3 * NQ] == esperado[:1 + 3 * NQ] and len(d["falas"]) == 4 + 3 * NQ, \
        "o JSON de tempos não é deste roteiro (gancho + perguntas iguais ao voz.py; depois: nível e lista, comentar e seguir, baixar)."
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
    T.t_rampa = (pt(EP["gancho"]["rampa"][0], 0), pt(EP["gancho"]["rampa"][1], 0))
    T.t_conte = pt(EP["gancho"]["conte"][0], 0)
    # perguntas
    T.Q = []
    for k, q in enumerate(PERG):
        fq, fc, fr = 1 + 3 * k, 2 + 3 * k, 3 + 3 * k; Q = Tempo(); Q.k = k
        Q.sw = ft(fq)[0] - 0.06                                        # giro do telão (meio do giro)
        Q.t_lin = [pt(gat, fq) - 0.05 for _, gat in q["pergunta"]]; Q.t_q = Q.t_lin[0]
        Q.t_op = {l: letra_t(fq, l) - 0.05 for l in "ABC"}
        cont = next((c for c in tp.get("contagens", ()) if c["fala"] == fc), None)      # contagem 5-4-3-2-1: instantes exatos do JSON (voz só no 3, 2, 1)
        Q.n = list(cont["numeros"]) if cont else [pt(x, fc) for x in "321"]; Q.c1 = cont["t1"] if cont else ft(fc)[1]
        Q.r0 = ft(fr)[0] - 0.03                                        # revelação na 1ª palavra
        Q.ten0 = Q.n[0] - 0.35                                         # luz baixa
        ex = q["explicacao"]; Q.t_exp = pt(ex["gatilho"], fr) - 0.05; Q.t_sobe = max(Q.r0 + 0.55, Q.t_exp - 0.32); Q.t_exp = max(Q.t_exp, Q.t_sobe + 0.15)
        Q.t_ponto = None
        Q.fim = ft(fr + 1)[0] - 0.06                                   # = giro da fase seguinte (ou o app, depois da 5ª)
        T.Q.append(Q)
    A = Tempo(); T.A = A; A.t0 = A.tp0 = A.t_zB = A.t_cel_sai = A.t_ap_sai = 1e9; A.telas = []; T.leg_app = []; T.dest_app = set()      # app desligado
    # níveis
    fp = 1 + 3 * NQ; fc_ = fp + 1
    P = Tempo(); T.P = P; P.sw = ft(fp)[0] - 0.06
    P.t_num = [pt(r[2], fp) - 0.05 for r in EP["placar"]]; P.t_tit = [pt(r[3], fp) - 0.05 for r in EP["placar"]]
    P.lenda = P.t_tit[-1]; P.t_conta = pt("conta", fp) - 0.05; P.t_perg = pt("qual", fp) - 0.05; P.t_sai = P.t_num[0] - 0.30      # "Agora conta pra gente: qual é o seu nível?"
    # interação
    C = Tempo(); T.C = C; C.sw = ft(fc_)[0] - 0.06; it = EP["interacao"]
    C.t_com = pt(it["comenta"][1], fc_) - 0.05; C.t_mar = pt(it["marca"][1], fc_) - 0.05; C.t_seg = pt(it["segue"], fc_) - 0.05
    C.t_toque = max(pt(it["toque"], fc_), C.t_seg + 0.7)
    fb = fc_ + 1; tem_b = any(p["fala"] == fb for p in pal)                          # fala 19: "E baixa agora o MinhaMoto, na App Store ou na Play Store!"
    C.t_baixa = pt("baixa", fb) - 0.05 if tem_b else C.t_toque + 0.9; C.t_lojas = (pt("App", fb) - 0.04, pt("Play", fb) - 0.04) if tem_b else (1e9, 1e9)
    C.t_rec = max(C.t_toque + 0.2, C.t_baixa - 0.5)                                  # a câmera recua logo antes do convite
    T.dur = round(ft(fb)[1] + 1.1, 2) if tem_b else round(max(tp["dur"] + 0.2, ft(fc_)[1] + 3.6), 2)
    T.flips = [(Q.sw, "xy"[k % 2]) for k, Q in enumerate(T.Q)] + [(P.sw, "y"), (C.sw, "x")]
    T.leg_tam = 74
    # apresentador: (início, pose, parâmetros) e olhos de LED: (início, estado, dx, dy)
    ps = [(0.0, "entra", {}), (ENTRADA + 0.15, "acena", {}), (T.t_voa, "apresenta", {}), (T.t_conte, "fala", {})]
    ol = [(0.0, "feliz", 0, 0), (ENTRADA + 0.6, "normal", 0, 0), (T.t_voa, "normal", -0.5, -0.8), (T.t_conte, "normal", 0, 0.1)]
    OLHA = {"A": (-0.5, -1.0), "B": (-0.4, -0.75), "C": (-0.3, -0.5)}
    for k, Q in enumerate(T.Q):
        q = PERG[k]; inc = (0.0, 0.0, 0.3, 0.6, 1.0)[k]
        ps += [(Q.sw, "apresenta", {}), (Q.t_q, "aponta", dict(ang=146))]
        ol += [(Q.sw, "normal", 0, 0.1), (Q.t_q, "normal", -0.5, -1.0)]
        ps += [(Q.t_op[l], "aponta", dict(ang=a)) for l, a in zip("ABC", (150, 136, 130))]
        ol += [(Q.t_op[l],) + ("normal",) + OLHA[l] for l in "ABC"]
        ps += [(Q.t_op["C"] + 0.75, "pensa" if k < 3 else "atento", dict(inclina=inc * 0.5))]
        ol += [(Q.t_op["C"] + 0.75, "normal", 0.0, 0.15)]
        ps += [(Q.n[i] - 0.06, "conta", dict(mao=m, inclina=inc)) for i, m in enumerate(("aberta", "n4", "n3", "n2", "n1")[-len(Q.n):])]
        ol += [(Q.n[0] - 0.3, "atento", 0, 0)]
        r = q["reacao"]
        if r == "ih":                                                  # "aqui muita gente cai": ih! e depois o joinha
            ps += [(Q.r0, "ih", {}), (Q.r0 + 0.7, "joinha", {})]; ol += [(Q.r0, "ih", -0.3, -0.6), (Q.r0 + 0.7, "feliz", 0, 0)]
        else:
            ps += [(Q.r0, r, {})]; ol += [(Q.r0, "feliz", 0, 0)]
        ps += [(Q.t_exp - 0.1, "aponta", dict(ang=140))]
        ol += [(Q.r0 + 1.05, "ih", -0.4, -0.7), (Q.r0 + 1.45, "normal", -0.4, -0.8), (Q.t_exp + 0.6, "normal", 0, 0.1)]
    ps += [(P.sw, "fala", {}), (P.t_perg, "apresenta", {})]; ol += [(P.sw, "normal", 0, 0.1), (P.t_perg, "normal", -0.4, -0.9), (P.t_perg + 0.7, "feliz", 0, 0)]
    for i, r in enumerate(EP["placar"]):
        ps += [(P.t_num[i], "aponta", dict(ang=150 - 5 * i))]; ol += [(P.t_num[i], "normal", -0.4, -1.0 + 0.12 * i)]
        ps += [(P.t_tit[i] + 0.05, r[4], {})]
        ol += [(P.t_tit[i] + 0.05, "feliz" if r[4] in ("joinha", "comemora") else ("ih" if r[4] == "ombros" else "normal"), 0, 0)]
    ps += [(C.sw, "apresenta", {}), (C.t_com, "aponta", dict(ang=150)), (C.t_mar, "aponta", dict(ang=140)),
           (C.t_seg, "aponta", dict(ang=124)), (C.t_toque + 0.4, "acena", {})]
    ol += [(C.sw, "normal", 0, 0.1), (C.t_com, "normal", -0.5, -1.0), (C.t_mar, "normal", -0.4, -0.8), (C.t_seg, "normal", -0.3, -0.5),
           (C.t_toque + 0.4, "feliz", 0, 0)]
    T.olhos = sorted(ol, key=lambda x: x[0])
    T.poses = sorted(ps, key=lambda x: x[0])
    ordem = [0, T.t_voa, T.t_rampa[0], T.t_rampa[1], T.t_conte]
    for Q in T.Q:
        ordem += [Q.sw, Q.t_q] + Q.t_lin + [Q.t_op[l] for l in "ABC"] + Q.n + [Q.r0, Q.t_sobe, Q.t_exp]
    ordem += [P.sw, P.t_conta, P.t_perg, P.t_sai] + [x for ab in zip(P.t_num, P.t_tit) for x in ab] + [C.sw, C.t_com, C.t_mar, C.t_seg, C.t_toque, T.dur]
    assert all(a <= b + 1e-6 for a, b in zip(ordem, ordem[1:])), ordem
    assert T.dur - C.sw >= 3.5
    return T

T = None


# ---------- fase do telão ----------
def fase(t):
    """('gancho' | 'q' | 'placar' | 'cta', índice)"""
    if t < T.Q[0].sw: return "gancho", -1
    for k in range(NQ - 1, -1, -1):
        if t >= T.Q[k].sw and t < (T.Q[k + 1].sw if k + 1 < NQ else T.P.sw): return "q", k   # (o app passa com o telão da 5ª atrás)
    return ("cta", -1) if t >= T.C.sw else ("placar", -1)

def tensao(t):
    """Luz baixa da contagem (0..1)."""
    f = 0.0
    for Q in T.Q: f = max(f, (0.8 + 0.05 * Q.k) * ease(prog(t, Q.ten0, 0.3)) * (1 - ease(prog(t, Q.r0, 0.12))))
    return f

CALOR = {1: 0.0, 2: 0.4, 3: 0.72, 4: 1.0}
def calor(t):
    """Quanto o palco está 'quente' (0..1): sobe com o nível da pergunta; fica em 0,6 no app/placar/fecho."""
    fs, k = fase(t)
    if fs == "gancho": return 0.0
    if fs == "q":
        c = CALOR[PERG[k]["nivel"]]; Q = T.Q[k]
        if k > 0: c = lerp(CALOR[PERG[k - 1]["nivel"]], c, ease(prog(t, Q.sw, 0.8)))
        return c
    return 0.6

def tiques(): return [x for Q in T.Q for x in Q.n]

def lamp_forcas(t, n, passo=3, vel=7.0):
    """LEDs correndo; piscam juntos nos tiques; festa na abertura, nas revelações e na 'Lenda'."""
    if t < 0.35: return [1.0 if i < n * t / 0.35 else 0.0 for i in range(n)]
    if n != len(LAMP_TELAO) and any(0 <= t - x < 0.14 for x in tiques()): return [1.0] * n
    if tensao(t) > 0.5:                                                               # contagem: as lâmpadas do telão são o relógio
        e = conta_estado(t)
        if not e or n != len(LAMP_TELAO) or CONTAGEM_MODO == "C": return [0.35] * n
        cy = (TE[1] + TE[3]) / 2; return [0.9 if (math.atan2(x - CX, cy - y) / (2 * math.pi)) % 1.0 <= e[3] else 0.0 for x, y in LAMP_TELAO]
    festa = t < 1.6 or any(Q.r0 <= t < Q.r0 + 1.5 for Q in T.Q) or (T.P.lenda <= t < T.P.lenda + 3.0)
    if festa: return [1.0 if (i + int(t * 8)) % 2 == 0 else 0.35 for i in range(n)]
    f = int(t * (vel + 6 * calor(t)))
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
    tres = glifo(str(NQ), 800, 190, BRANCO); per = glifo("perguntas", 700, 76, BRANCO)
    wt = tres.width + 22 + per.width; x0 = CX - wt / 2; k = 0.75 + 0.25 * mola(p)
    mm.brilho(cv, CX, 640, 300, AZUL, 0.4 * a)
    cc(cv, tres, x0 + tres.width / 2, 640, a, k); cc(cv, per, x0 + tres.width + 22 + per.width / 2, 640 + 40, a, k)
    for i in range(NQ):                                                               # as 5 bolinhas: uma por pergunta
        pb = prog(t, T.t_tres + 0.15 + 0.1 * i, 0.35); x = CX + (i - (NQ - 1) / 2) * 112
        ra = prog(t, lerp(T.t_rampa[0], T.t_rampa[1], i / (NQ - 1)), 0.3)             # rampa: "da mais fácil até a mais cabulosa"
        kr = 1 + (0.06 * i) * ease(ra) + 0.25 * math.sin(math.pi * ra) * (ra < 1)
        cc(cv, bolinha("atual" if ra > 0 else "pend", str(i + 1), 34), x, 790 - 8 * math.sin(t * 4 + i), clamp(pb * 4), (0.6 + 0.4 * mola(pb)) * kr)
        if ra > 0: cc(cv, aa(44, 30, lambda d, S, n=PERG[i]["nivel"]: _barras(d, S, 4, 15, n, 24)), x, 852, clamp(ra * 4))
    s, dest = EP["gancho"]["conte"][1], EP["gancho"]["conte"][2]
    e = ease(prog(t, T.t_conte, 0.25))
    if e > 0: tx(cv, s, CX, 930 + (1 - e) * 18, 700, 54, BRANCO, e, dest)

def cabecalho(cv, t, k, chip_txt=None, chip_a=1.0, nivel=None):
    """'Pergunta n/5' + etiqueta de nível à esquerda, 5 bolinhas de progresso à direita (a respondida fica limão com a letra certa)."""
    if chip_txt and chip_a > 0.01:
        c = chip(*chip_txt); cc(cv, c, LIN_X0 + c.width / 2, HDR_Y, chip_a, 0.8 + 0.2 * chip_a)
        if nivel is not None:
            pn = pilula_nivel(nivel); x = LIN_X0 + c.width + 10 + pn.width / 2
            assert x + pn.width / 2 < DOT_X[0] - DOT_R - 8, "nível encosta nas bolinhas"
            cc(cv, pn, x, HDR_Y, chip_a, 0.8 + 0.2 * chip_a)
    for i, x in enumerate(DOT_X):
        Q = T.Q[i]
        if t >= Q.r0: est, s = "ok", PERG[i]["certa"]
        elif i == k: est, s = "atual", str(i + 1)
        else: est, s = "pend", str(i + 1)
        kk = 1.0
        if est == "atual": kk = 1 + 0.06 * math.sin(t * 6)
        if est == "ok" and t - Q.r0 < 0.5: kk = 1 + 0.5 * (1 - ease((t - Q.r0) / 0.5))
        cc(cv, bolinha(est, s, DOT_R), x, HDR_Y, 1.0, kk)

def tela_pergunta(cv, t, k): _tela_pergunta(cv, t, k)

# ---------- contagem 5-4-3-2-1 (Léo, 15/12): três propostas, nenhuma linha cruza texto ----------
#   "A" letreiro: a placa do alto vira placar de LED com o número; as lâmpadas do telão apagam com o tempo
#   "B" marca-d'água: número só de preenchimento, bem suave, entre o fundo do telão e o texto; as lâmpadas do telão apagam
#   "C" largada: semáforo de corrida desce da treliça no lugar da placa; o número fica na lente do centro e uma luz apaga por segundo, até largar
CONTAGEM_MODO = "C"
CAIXA_A, CAIXA_C = (238, 262, 842, 446), (150, 272, 930, 446)

def conta_estado(t):
    """(pergunta, dígito, tempo desde a entrada do dígito, fração de tempo que resta) ou None."""
    fs, k = fase(t)
    if fs != "q": return None
    Q = T.Q[k]
    if not (Q.n[0] - 0.04 <= t < Q.r0 + 0.12): return None
    i = max(0, sum(1 for x in Q.n if t >= x - 0.04) - 1)
    return Q, len(Q.n) - i, t - (Q.n[i] - 0.04), clamp(1 - (t - Q.n[0]) / max(0.01, Q.r0 - Q.n[0]))

def _abre_conta(t):
    """(pergunta, 0..1): quanto o placar está aberto (gira antes do 5 e devolve a placa depois da revelação)."""
    fs, k = fase(t)
    if fs != "q": return None, 0.0
    Q = T.Q[k]; return Q, ease_io(prog(t, Q.n[0] - 0.30, 0.26)) * (1 - ease_io(prog(t, Q.r0 + 0.10, 0.26)))

def _metal(w, h, r):
    """Caixa de metal escuro com vidro preto, da mesma família da moldura do telão."""
    lay = grad_ret(w, h, r, (40, 56, 88), (8, 14, 30), borda=(82, 130, 210), esp=2)
    lay.alpha_composite(grad_ret(w - 22, h - 22, r - 8, (4, 12, 32), (2, 6, 18), borda=(30, 66, 130), esp=2), (11, 11)); return lay

@functools.lru_cache(maxsize=12)
def _led_numero(dig, cor, alt=150, passo=9):
    """Dígito em pontos de LED (painel de verdade): pontos acesos na forma do número; os apagados ficam quase invisíveis."""
    f = fonte(800, 400); b = f.getbbox(str(dig)); n = int(alt / passo); lg = 15
    m = Image.new("L", (lg * 20, n * 20), 0); g = glifo(str(dig), 800, 400, BRANCO).getchannel("A"); g = g.crop(g.getbbox()); kk = min(n * 20 / g.height, lg * 20 / g.width)
    g = g.resize((int(g.width * kk), int(g.height * kk)), Image.LANCZOS); m.paste(g, ((m.width - g.width) // 2, (m.height - g.height) // 2)); m = np.asarray(m.resize((lg, n), Image.BOX))
    def d_(d, S):
        for y in range(n):
            for x in range(lg):
                on = m[y, x] > 118; r = passo * (0.46 if on else 0.28); cx, cy = (x + 0.5) * passo, (y + 0.5) * passo
                d.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=(cor + (255,)) if on else (30, 60, 112, 120))
    return aa(lg * passo, n * passo, d_, 3)

def _letreiro(img, t, Q, a, dig, u, resta):
    x0, y0, x1, y1 = CAIXA_A; w, h = x1 - x0, y1 - y0; lay = _caixa_a().copy(); d = ImageDraw.Draw(lay, "RGBA"); cor = LIMAO if dig == 1 else (222, 240, 255); cx, cy = w / 2, h / 2
    nb = 8; tot = resta * nb                                                            # barras de LED dos dois lados: recolhem pro número
    for i in range(nb):
        f = clamp(tot - i)
        for s in (-1, 1):
            x = cx + s * (96 + i * 22); hh = 24 + i * 4.5; c = cor if f > 0.5 else (26, 54, 104); d.rounded_rectangle((x - 6, cy - hh, x + 6, cy + hh), 5, fill=c + (255,))
    led = _led_numero(dig, cor); bate = math.exp(-u * 6); mm.brilho(lay, cx, cy, 120, cor if dig == 1 else AZUL_CLARO, 0.35 + 0.5 * bate); cola_centro(lay, led, cx, cy, 1.0, 1 + 0.10 * bate)
    cola_centro(img, lay.resize((w, max(2, int(h * a))), Image.BILINEAR), CX, (y0 + y1) / 2)

@functools.lru_cache(maxsize=1)
def _caixa_a(): return _metal(CAIXA_A[2] - CAIXA_A[0], CAIXA_A[3] - CAIXA_A[1], 34)
@functools.lru_cache(maxsize=1)
def _caixa_c(): return _metal(CAIXA_C[2] - CAIXA_C[0], CAIXA_C[3] - CAIXA_C[1], 87)

@functools.lru_cache(maxsize=12)
def _lente(estado):
    """Lente de semáforo (160 px): 'acesa' azul, 'final' limão, 'apagada'."""
    c1, c2 = dict(acesa=((150, 212, 255), (28, 108, 236)), final=((232, 255, 130), (150, 204, 0)), apagada=((18, 28, 50), (8, 14, 28)))[estado]
    n = 160; Y, X = np.mgrid[0:n * 2, 0:n * 2]; r = np.sqrt((X - n) ** 2 + (Y - n) ** 2) / n; g = np.clip(np.sqrt((X - n * 0.8) ** 2 + (Y - n * 0.62) ** 2) / (n * 1.35), 0, 1)[..., None]
    rgb = np.array(c1) * (1 - g) + np.array(c2) * g; rgb = np.where((r > 0.86)[..., None], np.array([10, 18, 38]), rgb); rgb = np.where(((r > 0.955))[..., None], np.array([84, 130, 206]), rgb)
    return Image.fromarray(np.dstack([rgb, np.clip((1 - r) * n, 0, 1) * 255]).astype(np.uint8), "RGBA").resize((n, n), Image.LANCZOS)

def _largada(img, t, Q, a, dig, u, resta):
    x0, y0, x1, y1 = CAIXA_C; w, h = x1 - x0, y1 - y0; lay = _caixa_c().copy(); d = ImageDraw.Draw(lay); cx, cy = w / 2, h / 2; n = len(Q.n)
    for j, x in enumerate((-302, 302, -184, 184)):                                         # luzes dos lados: apagam uma por segundo, de fora pra dentro
        acesa = j >= n - dig; some = 1.0 if acesa else 1 - ease(clamp(u / 0.18)) if j == n - dig - 1 else 0.0
        mm.brilho(lay, cx + x, cy, 84, AZUL_CLARO, 0.42 * some); cola_centro(lay, _lente("apagada"), cx + x, cy, 1.0, 0.64)
        if some > 0.01: cola_centro(lay, _lente("acesa"), cx + x, cy, some, 0.64)
    bate = math.exp(-u * 6); fim = dig == 1; mm.brilho(lay, cx, cy, 170, LIMAO if fim else AZUL_CLARO, 0.45 + 0.4 * bate)
    cola_centro(lay, _lente("final" if fim else "acesa"), cx, cy, 1.0, 0.99 + 0.05 * bate); cola_centro(lay, glifo(str(dig), 800, 140, NAVY if fim else BRANCO), cx, cy + 2, 1.0, 1 + 0.10 * bate)
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), _caixa_c().getchannel("A")))
    for s in (-1, 1): ImageDraw.Draw(img).line((CX + s * 250, 140, CX + s * 250, y0 + 4 - (1 - a) * 260), fill=(40, 60, 98, 255), width=7)      # hastes na treliça
    cola_centro(img, lay, CX, (y0 + y1) / 2 - (1 - a) * 260)

@functools.lru_cache(maxsize=5)
def _marca_dagua(dig):
    """Máscara L do número (quadro inteiro), recortada pela tela do telão; menos forte em cima das barras de opção."""
    x0, y0 = tq(TI[0], TI[1]); x1, y1 = tq(TI[2], TI[3]); y0 = 560; y1 -= 18; alt = y1 - y0; g = glifo(str(dig), 800, 700, BRANCO).getchannel("A"); g = g.crop(g.getbbox()); k = alt / g.height
    g = g.resize((int(g.width * k * 1.25), int(alt)), Image.LANCZOS); m = Image.new("L", (W, H), 0); m.paste(g, (int(CX - g.width / 2), int((y0 + y1) / 2 - alt / 2))); return m

def _dagua(img, t, Q, a, dig, u, resta):
    x0, y0, x1, y1 = (int(v) for v in (*tq(TI[0], TI[1]), *tq(TI[2], TI[3]))); r, g, b = img.convert("RGB").split()
    tx_ = ImageChops.darker(ImageChops.darker(r, g), b).point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))     # o texto fica por cima, intocado
    m = ImageChops.multiply(_marca_dagua(dig), ImageChops.invert(tx_)); f = FORCA_B * (1 + 0.9 * math.exp(-u * 6)) * clamp(u / 0.08) * (1 - ease(prog(t, Q.r0 - 0.02, 0.14)))
    pr = Image.new("L", (W, H), 0); dp = ImageDraw.Draw(pr); dp.rounded_rectangle((x0, y0, x1, y1), 20, fill=255); dp.rectangle((x0, y0, x1, 556), fill=0)           # fora do cabeçalho
    m = ImageChops.multiply(m, pr); c = mascara_apresentador(t)
    if c: m.paste(0, (int(c[1]), int(c[2])), c[0])
    lay = Image.new("RGBA", (W, H), (LIMAO if dig == 1 else (206, 232, 255)) + (0,)); lay.putalpha(m.point(lambda v: int(min(255, v * f)))); img.alpha_composite(lay)
FORCA_B = 0.17

def contagem_palco(img, t):
    Q, a = _abre_conta(t)
    if Q is None or a <= 0.01: return
    e = conta_estado(t) or (Q, len(Q.n) if t < Q.n[0] else 1, 1.0, 1.0 if t < Q.n[0] else 0.0)
    if CONTAGEM_MODO == "B":
        if conta_estado(t): _dagua(img, t, Q, a, *e[1:])
    else: (_letreiro if CONTAGEM_MODO == "A" else _largada)(img, t, Q, a, *e[1:])

def _tela_pergunta(cv, t, k):
    Q, q = T.Q[k], PERG[k]
    # intertítulo "Pergunta n/3" (+ "Última, a mais difícil")
    sai = ease_io(prog(t, Q.t_q - 0.22, 0.24))
    if sai < 1:
        p = prog(t, Q.sw, 0.45); a = clamp(p * 4) * (1 - sai); kk = (0.7 + 0.3 * mola(p)) * (1 - 0.25 * sai)
        tx(cv, "Pergunta", CX, 600 - 40 * sai, 700, 66, BRANCO, a)
        mm.brilho(cv, CX, 800, 260, AZUL, 0.45 * a)
        cc(cv, numero_grande(k), CX, 800 - 60 * sai, a, kk)
        pk = prog(t, Q.sw + 0.25, 0.35)                                              # nível grande no intertítulo
        cc(cv, pilula_nivel(k, 40), CX, 960 - 40 * sai, clamp(pk * 4) * (1 - sai), 0.7 + 0.3 * mola(pk))
    cp = ease(prog(t, Q.t_q - 0.08, 0.3))
    cabecalho(cv, t, k, (f"Pergunta {k + 1}/{NQ}", f"{k + 1}/{NQ}"), cp, nivel=k)
    # pergunta
    some = ease(prog(t, Q.t_sobe, 0.22)); qt = Q_TAMS[k]
    for i, (s, _) in enumerate(q["pergunta"]):
        e = ease(prog(t, Q.t_lin[i], 0.22))
        if e > 0 and some < 1: tx(cv, s, CX, Q_Y0 + i * int(qt * 1.22) + (1 - e) * 16 - 20 * some, 700, qt, BRANCO, e * (1 - some))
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
                s = selo_certa(); assert s.width <= SELO_W
                assert LIN_X0 + OP_TX - 6 + larg(q["opcoes"][l][0], 700, OP_TAM) + 16 <= LIN_X0 + LIN_W - 18 - s.width, "selo encosta no texto"
                cc(cv, s, LIN_X0 + LIN_W - 18 - s.width / 2, cy, clamp(ps_ * 4), 0.7 + 0.3 * mola(ps_))
    # explicação (+ ponto)
    ex = q["explicacao"]; hc = LAY[k][q["certa"]][1]; y = Q_Y0 + hc + 44
    for i, s in enumerate(ex["linhas"]):
        e = ease(prog(t, Q.t_exp + 0.12 * i, 0.25))
        if e > 0: tx(cv, s, CX, y + i * EXP_TAM * 1.22 + (1 - e) * 16, 700, EXP_TAM, BRANCO, e, ex["destaque"])
    if Q.t_ponto is not None:
        pp = prog(t, Q.t_ponto, 0.35)
        if pp > 0: cc(cv, pilula_ponto(q["ponto"]["texto"], q["certa"]), CX, y + len(ex["linhas"]) * EXP_TAM * 1.22 + 64, clamp(pp * 4), 0.7 + 0.3 * mola(pp))

PL_H, PL_GAP, PL_Y0, PL_NW = 74, 10, 556, 122          # 5 faixas; a etiqueta do número é larga ("0 ou 1")
PL_TAM = corpo_que_cabe([r[1] for r in EP["placar"]], 700, 48, LIN_W - PL_NW - 60)

@functools.lru_cache(maxsize=None)
def linha_placar(i, com_titulo, festa):
    n, tit = EP["placar"][i][0], EP["placar"][i][1]; w, h = LIN_W, PL_H; ult = i == len(EP["placar"]) - 1
    if ult and festa: lay = grad_ret(w, h, 34, (46, 132, 250), (0, 90, 214), borda=LIMAO, esp=5)
    else: lay = grad_ret(w, h, 34, (22, 80, 176), (12, 54, 134), borda=AZUL_CLARO, esp=3)
    on = ult and festa
    pc = grad_ret(PL_NW, h - 20, int((h - 20) * 0.3), (220, 255, 84) if on else AZUL_CLARO, (176, 232, 0) if on else AZUL_ESC, borda=BRANCO, esp=3)
    g = glifo(n, 800, 40 if len(n) < 3 else 32, NAVY if on else BRANCO); pc.alpha_composite(g, ((PL_NW - g.width) // 2, (pc.height - g.height) // 2))
    lay.alpha_composite(pc, (12, 10))
    s = tit if com_titulo else "?"; tl = linha(s, 700, PL_TAM, BRANCO if com_titulo else GELO)
    lay.alpha_composite(tl, (12 + PL_NW + 24, (h - linha("Ag", 700, PL_TAM, BRANCO).height) // 2)); return lay

def tela_placar(cv, t):
    P = T.P; p = prog(t, P.sw, 0.3)
    sai = ease_io(prog(t, P.t_sai, 0.26)); cabecalho(cv, t, NQ, ("Seu nível", "nível"), sai)
    if sai < 1:                                                                       # a pergunta aparece grande e sozinha, na palavra falada; depois dá lugar à lista
        e0 = ease(prog(t, P.t_conta, 0.25)) * (1 - sai); e1 = prog(t, P.t_perg, 0.45); e2 = prog(t, P.t_perg + 0.22, 0.5); sobe = -46 * sai
        if e1 > 0: mm.brilho(cv, CX, 800, 430, AZUL, (0.42 + 0.08 * math.sin(t * 5)) * ease(e1) * (1 - sai))
        tx(cv, "Conta pra gente:", CX, 574 + (1 - ease(prog(t, P.t_conta, 0.25))) * 16 + sobe, 600, 50, GELO, e0)
        if e1 > 0: tx(cv, "Qual é o seu", CX, 664 + (1 - ease(e1)) * 26 + sobe, 800, 96, BRANCO, clamp(e1 * 4) * (1 - sai))
        if e2 > 0: cc(cv, glifo("nível?", 800, 168, LIMAO), CX, 892 + sobe, clamp(e2 * 4) * (1 - sai), (0.7 + 0.3 * mola(e2)) * (1 + 0.012 * math.sin(max(0, t - P.t_perg - 0.8) * 5)))
    for i in range(len(EP["placar"])):
        pn = prog(t, P.t_num[i], 0.35)
        if pn <= 0: continue
        festa = i == len(EP["placar"]) - 1 and t >= P.lenda; y = PL_Y0 + i * (PL_H + PL_GAP) + PL_H / 2
        pt_ = prog(t, P.t_tit[i], 0.3)
        kk = (0.95 + 0.05 * ease(pn)) * (1 + (0.06 * math.sin(prog(t, P.lenda, 0.5) * math.pi) if festa else 0))
        kk *= 1 + 0.04 * math.sin(math.pi * pt_) * (pt_ < 1)
        if festa: mm.brilho(cv, CX, y, 460, LIMAO, 0.2 + 0.08 * math.sin(t * 6))
        cc(cv, linha_placar(i, t >= P.t_tit[i], festa), CX, y + (1 - ease(pn)) * 22, clamp(pn * 4), kk)
        if festa: mm.particulas(cv, CX, y, t - P.lenda, n=24, raio=480, seed=31, dur=0.8, tam=11)
    assert PL_Y0 + 5 * (PL_H + PL_GAP) - PL_GAP <= CONT_MAX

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

IT_H = 140
IT_TAM = corpo_que_cabe([l for k in ("comenta", "marca") for l in EP["interacao"][k][0]], 700, 48, LIN_W - OP_TX - 40)

@functools.lru_cache(maxsize=None)
def linha_interacao(qual):
    ls, _, dest = EP["interacao"][qual]; w, h = LIN_W, IT_H
    lay = grad_ret(w, h, 34, (16, 54, 128), (8, 34, 92), borda=(70, 130, 220), esp=2)
    ic = icone("comenta" if EP["interacao"][qual][1].lower().startswith("con") else qual); lay.alpha_composite(ic, (22, (h - ic.height) // 2))
    passo = int(IT_TAM * 1.2); alt = linha("Ag", 700, IT_TAM, BRANCO).height; y0 = (h - (passo * (len(ls) - 1) + alt)) // 2
    for i, l in enumerate(ls): lay.alpha_composite(linha(l, 700, IT_TAM, BRANCO, dest), (OP_TX + 6, y0 + i * passo))
    return lay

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
SEG_Y = 916                                                                           # centro da faixa "Seguir" (projeto)

def tela_cta(cv, t):
    C = T.C
    for qual, t0, y in (("comenta", C.t_com, 556), ("marca", C.t_mar, 708)):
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
    return [(Q.r0, 30 + 12 * PERG[Q.k]["nivel"], 2.0) for Q in T.Q] + [(T.P.lenda, 130, 2.8), (T.P.lenda + 0.9, 70, 2.4)]

def confete(img, t):
    d = ImageDraw.Draw(img, "RGBA"); cores = (AZUL_CLARO, BRANCO, AZUL, LIMAO, AZUL_CLARO)
    for j, (t0, n, dur) in enumerate(rajadas()):
        dt = t - t0
        if not (0 <= dt < dur): continue
        rng = np.random.default_rng(21 + j); a = int(255 * clamp((dur - dt) / 0.6))
        for i in range(n):
            lado = -1 if i % 2 else 1; x0 = CX + lado * rng.uniform(380, 470); vx = -lado * rng.uniform(40, 260); vy = -rng.uniform(620, 1020)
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
    f = max(f, ease(prog(t, T.P.lenda, 0.25)) * (1 - ease_io(prog(t, T.P.lenda + 2.6, 0.5))))

    f = max(f, 0.7 * ease(prog(t, T.C.t_toque + 0.1, 0.25)) * (1 - ease_io(prog(t, T.C.t_toque + 1.6, 0.4))))
    return f

def ap_estado(t):
    """(x dos pés, alpha, escala) do apresentador. No app ele dá uns passos pro lado e apresenta o celular."""
    A = T.A
    if A.t0 - 0.35 <= t < A.t_cel_sai + 0.5:                                        # sai andando antes de o celular entrar
        q = ease_io(prog(t, A.t0 - 0.35, 0.5)) * (1 - ease_io(prog(t, A.t_cel_sai, 0.5)))
        return lerp(AP_X, AP_X_APP, q), 1.0, 1.0 - (1 - AP_K_APP) * q
    if FECHO_MODO == 'lado' and t > T.C.t_toque: return lerp(AP_X, 818, k_fecho(t)), 1.0, 1.0
    return AP_X, 1.0, 1.0                                                           # já em cena no 1º quadro (capa)

@functools.lru_cache(maxsize=1)
def mascara_fora_telao():
    m = Image.new("L", (W, H), 255); ImageDraw.Draw(m).rounded_rectangle(tuple(int(v) for v in TEQ), 40, fill=0)
    return m.filter(ImageFilter.GaussianBlur(18))

def _sem_placas(m, t):
    """Na luz baixa da contagem as plaquinhas continuam acesas (menos onde o apresentador passa na frente)."""
    if not PLACAS_ACESAS: return m
    f = Image.new("L", (W, H), 0); d = ImageDraw.Draw(f)
    for x, y, r in PLACAS_ACESAS: d.rounded_rectangle((x - r, y - r, x + r, y + r), 12, fill=110)
    c = mascara_apresentador(t)
    if c: f.paste(0, (int(c[1]), int(c[2])), c[0])
    return ImageChops.multiply(m, ImageChops.invert(f.filter(ImageFilter.GaussianBlur(3))))

def palco(t, com_apresentador=True):
    img = fundo().copy(); ten = tensao(t); cal = calor(t)
    if cal > 0.01: mm.brilho(img, CX, 1180, 700, AZUL, 0.45 * cal * (0.85 + 0.15 * math.sin(t * 4)))   # fundo do palco esquenta
    for i, x in enumerate(REFLETORES):
        f = liga(t, i) * (1 - 0.6 * ten); mm.brilho(img, x, 207, 58 + 14 * cal, QUENTE, 0.95 * f); mm.disco(img, x, 205, 9, (255, 248, 230), 0.25 + 0.7 * f)
    gl, gx, gy = brilho_plataforma(); festa = palmas_forca(t)
    cola(img, gl, gx, gy, 0.55 + 0.25 * math.sin(t * 2.2) + 0.2 * festa)
    mm.brilho(img, PLAT[0], PLAT[1] - 6, 260, AZUL_CLARO, 0.16 + 0.1 * festa + 0.1 * cal)
    acende(img, LAMP_PLAT, lamp_forcas(t + 0.6, len(LAMP_PLAT), 3, 5.0), 11)
    acende(img, LAMP_RIBALTA, [0.35 + 0.4 * festa] * len(LAMP_RIBALTA), 12)                 # ribalta suave (auditório, não show)
    if ten > 0.01:                                                                    # telão pulsa a cada tique
        pul = max([math.exp(-max(0, t - x) * 5) for x in tiques() if t >= x] + [0.25])
        mm.brilho(img, CX, 756, 620, AZUL, ten * (0.35 + 0.5 * pul))
    placa(img, t); poe_telao(img, t)
    if com_apresentador: apresentador(img, t)
    confete(img, t)
    forca = 1 + 0.45 * max(0, 1 - abs(t - 0.4) / 0.5) + 0.6 * cal
    for Q in T.Q: forca += 0.5 * max(0, 1 - abs(t - Q.r0 - 0.15) / 0.5)
    forca += 0.7 * max(0, 1 - abs(t - T.P.lenda - 0.3) / 0.8)
    img = luzes(img, t, forca * (1 - 0.65 * ten)); img = recua_palco(img, t)
    poe_plateia(img, t)                                                               # na frente das luzes: silhuetas em penumbra
    if ten > 0.01:                                                                    # luz baixa em volta do telão
        lay = Image.new("RGBA", (W, H), (1, 5, 16, 0)); lay.putalpha(_sem_placas(mascara_fora_telao(), t).point(lambda v: int(v * 0.5 * ten)))
        img.alpha_composite(lay)
    selos_fecho(img, t)                                                                # por cima da luz: nada cobre os selos
    contagem_palco(img, t)                                                            # por cima da luz baixa: o número fica aceso
    flash = 80 * (1 - (t - 0.3) / 0.3) if 0.3 <= t < 0.6 else 0.0
    for Q in T.Q:
        if 0 <= t - Q.r0 < 0.3: flash = max(flash, 95 * (1 - (t - Q.r0) / 0.3))
    if 0 <= t - T.P.lenda < 0.35: flash = max(flash, 110 * (1 - (t - T.P.lenda) / 0.35))
    if flash > 0: img.alpha_composite(novo((255, 240, 214, int(flash))))
    return img


# ---------- celular com a tela real (uma entrada; as telas trocam na palavra falada) ----------
@functools.lru_cache(maxsize=8)
def cel(nome, rolar, L): return mm.celular(mm.tela(nome, rolar), L)   # rolagem/ com topo fixo: sem a ilha de abas (ERROS 15/16)

@functools.lru_cache(maxsize=1)
def cel_sombra(nome, rolar):
    f = PH_BIG / PH_W; return mm.sombra_de(cel(nome, rolar, PH_BIG), int(34 * f), 0.6, int(26 * f))

_B = int(PH_BIG * 0.026); _TW = PH_BIG - 2 * _B
Z_B, PH_CX1 = 1.26, 378                       # zoom final e centro final (o boneco fica à direita)
TROCA = 0.28
def zoom_celular(t): return 1 + (Z_B - 1) * ease_io(prog(t, T.A.t_zB, 0.6))
def cx_celular(t): return lerp(PH_CX0, PH_CX1, ease_io(prog(t, T.A.t_zB, 0.6)))

def tela_xy(sx, sy, z, cx):
    """Ponto da captura (px da tela 1179×2556) → quadro, com o celular preso pelo topo em PH_TOP e zoom z."""
    k = PH_W * z / PH_BIG; s = _TW / mm.TELA_W
    return cx - PH_BIG * k / 2 + (_B + sx * s) * k, PH_TOP + (_B + sy * s) * k

def estado_tela(t):
    """(i da tela atual, imagem do celular em PH_BIG, em_troca). Mesma tela = rola a página; tela nova = desliza da direita."""
    ts = T.A.telas; i = max(0, sum(1 for x in ts if x[0] <= t) - 1)
    _, nome, rolar, _ = ts[i]
    if i == 0 or t - ts[i][0] >= TROCA or t < ts[0][0]: return i, cel(nome, rolar, PH_BIG), False
    q = ease_io((t - ts[i][0]) / TROCA); _, n0, r0, _ = ts[i - 1]
    if n0 == nome:
        im = mm.tela(nome, lerp(r0, rolar, q))
    else:
        a, b = mm.tela(n0, r0), mm.tela(nome, rolar); im = a.copy(); dx = int(mm.TELA_W * (1 - q))
        im.paste(a.crop((int(mm.TELA_W * q * 0.3), 0, mm.TELA_W, mm.TELA_H)), (0, 0))
        if mm.TELA_W - dx > 0: im.paste(b.crop((0, 0, mm.TELA_W - dx, mm.TELA_H)), (dx, 0))
        im.paste(b.crop((0, 0, mm.TELA_W, mm.CAB_H)), (0, 0))                  # o topo do app não desliza
    return i, mm.celular(im, PH_BIG), True

def cena_celular(img, t):
    A = T.A; te = t - A.tp0
    if te < 0: return
    sai = ease_io(prog(t, A.t_cel_sai, 0.26))
    if sai >= 0.999: return
    z = zoom_celular(t); k = PH_W * z / PH_BIG; cx = cx_celular(t)
    i, lay, troca = estado_tela(t); _, nome, rolar, b = A.telas[i]
    e = mm.entrada_celular(te); hh = lay.height * k; cy = PH_TOP + hh / 2 + e["dy"] + sai * 260; al = e["alpha"] * (1 - sai)
    if e["ang_y"] >= 0.3:
        mm.poe_celular(img, cel(nome, rolar, PH_W), cx, cy, al, e["k"], e["ang_y"])
    else:
        kk = k * e["k"]; sh, pad, dy = cel_sombra(A.telas[0][1], A.telas[0][2]); w, h = lay.width * kk, lay.height * kk
        shp = sh.resize((max(1, int(sh.width * kk)), max(1, int(sh.height * kk))), Image.BILINEAR)
        cola(img, shp, cx - w / 2 - pad * kk, cy - h / 2 - pad * kk + dy * kk, al)
        cola_centro(img, lay, cx, cy, al, kk)
    t_an = A.telas[i][0] + (TROCA if i > 0 else -0.3)                             # o 1º anel já nasce no "vê o óleo"
    if sai > 0.01 or troca or t < t_an: return                              # anel por fora do cartão, já no tamanho final
    a = ease(prog(t, t_an, 0.18))
    if i + 1 < len(A.telas): a *= 1 - ease(prog(t, A.telas[i + 1][0] - 0.08, 0.08))
    if a > 0.01:
        x0, y0 = tela_xy(b[0], b[1], z, cx); x1, y1 = tela_xy(b[2], b[3], z, cx)
        cola(img, anel(int(x1 - x0), int(y1 - y0), 26, LIMAO, 5), x0, y0, a * (0.85 + 0.15 * math.sin((t - t_an) * 9)))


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
    k_app = ease_io(prog(t, A.t0 - 0.22, 0.25)) * (1 - ease_io(prog(t, A.t_cel_sai, 0.3)))
    no_app = A.t0 - 0.22 <= t < A.t_cel_sai + 0.5                                   # o telão já está desfocado quando a legenda entra
    img = palco(t, com_apresentador=not no_app)
    if k_app > 0.02:
        img = desfoca(img, k_app); img.alpha_composite(novo((1, 6, 18, int(118 * k_app))))
        placa(img, t)                                                              # a vinheta segue nítida no alto
    cena_celular(img, t)
    if no_app: apresentador(img, t)                                                # ao lado, apresentando o celular
    if A.t0 <= t < A.t_cel_sai: legenda(img, t, T.leg_app, T.dest_app, A.t_cel_sai)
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

def _aplauso(dur, gente, seed):
    """Aplauso de auditório: muitas palmas soltas, cada pessoa no seu ritmo (nada de chiado de estádio)."""
    rng = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n); m = int(0.035 * SR); tt = np.arange(m) / SR
    moldes = [som.bp(rng.standard_normal(m), f, f * 2.6) * np.exp(-tt * rng.uniform(90, 150)) for f in rng.uniform(700, 1500, 14)]
    for _ in range(gente):
        ritmo = rng.uniform(0.17, 0.26); t = rng.uniform(0, 0.35); fim = dur - rng.uniform(0.1, 0.75); g = rng.uniform(0.3, 1.0); c = moldes[int(rng.integers(0, 14))]
        while t < fim: som.por(x, c, t, g * rng.uniform(0.7, 1.0)); t += ritmo * rng.uniform(0.9, 1.12)
    e = np.minimum(1, np.arange(n) / (0.18 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.55 * SR)); return x * e / (np.sqrt(np.mean(x ** 2)) + 1e-9)

def som_plateia():
    """Cama da plateia do começo ao fim: murmúrio leve, 'uuuh' de expectativa que cresce na contagem, aplauso e vibração no acerto."""
    n = int(T.dur * SR); rng = np.random.default_rng(33); tt = np.arange(n) / SR; out = np.zeros(n)
    rms = lambda v: v / (np.sqrt(np.mean(v ** 2)) + 1e-9)
    vozes = sum(som.bp(rng.standard_normal(n), f, f * 1.5) * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(1.6, 4.2) * tt + rng.uniform(0, 6.28))) ** 2 for f in (260, 380, 520, 760, 1100))
    nivel = np.full(n, 0.014); A = T.A
    for a, b, v in [(Q.ten0, Q.r0, 0.004) for Q in T.Q]: nivel[int(a * SR):int(b * SR)] = v
    nivel = som.lp(nivel, 2.0); out += rms(vozes) * nivel * np.minimum(1, (T.dur - tt) / 0.8)
    for k, Q in enumerate(T.Q):                                                       # expectativa: cresce até a revelação
        d = Q.r0 - Q.ten0; y = rms(_vozes(d, (340, 820), list(np.random.default_rng(50 + k).uniform(120, 250, 16)), 0.16, 50 + k)); m = len(y)
        som.por(out, y * (np.arange(m) / m) ** 1.6 * np.minimum(1, (m - np.arange(m)) / (0.05 * SR)) * 0.048, Q.ten0)
    for k, Q in enumerate(T.Q):
        som.por(out, _aplauso(2.5, 34, 70 + k) * 0.058, Q.r0 + 0.04)
        v = sfx_vibra(1.5); som.por(out, v / (np.sqrt(np.mean(v ** 2)) + 1e-9) * 0.040, Q.r0 + 0.03)
    L = T.P.lenda; v = sfx_vibra(2.2); som.por(out, _aplauso(3.1, 48, 90) * 0.085, L + 0.1); som.por(out, v / (np.sqrt(np.mean(v ** 2)) + 1e-9) * 0.065, L + 0.1)
    som.por(out, _aplauso(1.7, 30, 95) * 0.050, 0.3); som.por(out, _aplauso(2.6, 34, 96) * 0.055, T.C.t_toque + 0.15)
    return out

def audio(saida):
    ev = [(0.0, sfx_fanfarra(), -3)] + [(0.11 * k, sfx_liga(), -10) for k in range(3)]
    ev += [(0.32, sfx_brilho(), -8), (T.t_voa, "whoosh", -10), (T.t_tres, "pop", -5), (T.t_conte, "pop", -9)]
    for i, (tm, eixo) in enumerate(T.flips): ev += [(tm - FLIP / 2, sfx_giro() if eixo == "x" else som.whoosh(0.34, False, 11), -7)]
    sem, sub, imp = [], [], [0.34]
    for k, Q in enumerate(T.Q):
        ev += [(Q.sw + 0.1, "pop", -6), (Q.t_q, "whoosh", -14)] + [(Q.t_op[l], "pop", -5) for l in "ABC"]
        ev += [(x, "tique", 0) for x in Q.n] + [(x, "grave", -13) for x in Q.n] + [(Q.r0, "acerto", -2), (Q.r0 + 0.02, sfx_brilho(), -9)]
        ev += [(Q.t_sobe, "whoosh_desce", -12), (Q.t_exp, "pop", -9)]
        sem.append((Q.ten0, Q.r0)); sub.append((Q.ten0, Q.r0)); imp.append(Q.r0)
    P = T.P; ev += [(P.t_perg, "whoosh", -10), (P.t_perg + 0.24, "pop", -5), (P.t_sai, "whoosh", -14)]
    ev += [(x, "pop", -5) for x in P.t_num] + [(P.lenda, sfx_fanfarra(), -4)]
    imp.append(P.lenda)
    C = T.C; ev += [(C.t_com, "pop", -6), (C.t_mar, "pop", -6), (C.t_seg, "pop", -4), (C.t_toque, "clique", -4),
                    (C.t_toque + 0.12, "notificacao", -5), (C.t_baixa + 0.05, "pop", -8), *((x, "pop", -12) for x in C.t_lojas if x < T.dur), (0.0, som_plateia(), 0)]
    ev += [(x + 0.05, "pop", -9) for x in T.P.t_tit[:-1]]
    tr = som.trilha(T.dur, estilo="auditorio", calmo=[], sem_batida=sem, impactos=imp, subidas=sub)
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

def confere_area(passo=10, de=0.0, ate=1e9):
    """Apresentador inteiro em x 90–990 / y 300–1500 (e x ≤ 928, fora da coluna do Reels) e sem cobrir texto do telão."""
    pior = None
    for i in range(int(T.dur * passo)):
        t = i / passo
        if not de <= t < ate: continue
        c = camada_ap(t)
        if not c: continue
        lay, x0, y0, a, _ = c; m = lay.getchannel("A").point(lambda v: 255 if v > 40 else 0); b = m.getbbox()
        if not b: continue
        bb = (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3])
        if mm.fora_da_area(bb) or bb[2] > 928: pior = (round(t, 2), bb); break
        if not (T.A.t0 <= t < T.A.t_cel_sai + 0.5):                              # plateia nunca na frente do telão nem dele da cintura pra cima
            pl = plateia_camada(t, piso=False).getchannel("A").point(lambda v: 255 if v > 40 else 0); cin = int(AP_Y + HIP_Y * AP_ESC)
            if t >= T.C.t_baixa + 0.10 and pl.crop(SELOS_CX).getbbox(): pior = (round(t, 2), "plateia nos selos"); break
            if pl.crop((0, 0, W, int(TEQ[3]))).getbbox(): pior = (round(t, 2), "plateia na frente do telão"); break
            if ImageChops.multiply(pl.crop((int(bb[0]), int(bb[1]), int(bb[2]), cin)), m.crop((b[0], b[1], b[0] + int(bb[2]) - int(bb[0]), b[1] + cin - int(bb[1])))).getbbox(): pior = (round(t, 2), "plateia na frente do apresentador"); break
        if T.A.t0 <= t < T.A.t_cel_sai + 0.5:                                    # no app: telão desfocado atrás; mão nunca sobre o celular
            if T.A.tp0 <= t < T.A.t_cel_sai:
                z = zoom_celular(t); e_ = mm.entrada_celular(t - T.A.tp0)
                borda = cx_celular(t) + PH_BIG * (PH_W * z / PH_BIG) * e_["k"] / 2
                if bb[0] < borda + 4: pior = (round(t, 2), bb, "mão/boneco sobre o celular", round(borda)); break
            continue
        for cb in caixas_telao(t):
            sx0, sy0 = max(0, int(cb[0] - x0)), max(0, int(cb[1] - y0)); sx1, sy1 = min(m.width, int(cb[2] - x0)), min(m.height, int(cb[3] - y0))
            if sx1 > sx0 and sy1 > sy0 and m.crop((sx0, sy0, sx1, sy1)).getbbox():
                pior = (round(t, 2), bb, "cobre texto do telão", tuple(int(v) for v in cb)); break
        if pior: break
    assert pior is None, f"apresentador fora da área / cobrindo texto: {pior}"

def momentos():
    m = [("1o quadro", 0.0), ("entrada", 0.3), ("abertura", 0.9), ("cinco perguntas", T.t_rampa[1] + 0.3), ("conte", T.t_conte + 0.6)]
    for k, Q in enumerate(T.Q):
        n = k + 1
        m += [(f"p{n} intertitulo", Q.sw + 0.6), (f"p{n} pergunta", Q.t_op["C"] + 0.5), *((f"p{n} conta {len(Q.n) - i}", x + 0.3) for i, x in enumerate(Q.n)),
              (f"p{n} revela", Q.r0 + 0.35), (f"p{n} explica", Q.fim - 0.3)]
    P, C = T.P, T.C
    m += [("qual nível", P.t_perg + 0.8)] + [(f"placar {i}", P.t_tit[i] + 0.4) for i in range(5)] + [("lenda festa", P.lenda + 1.2),
          ("comenta", C.t_mar + 0.5), ("seguir", C.t_seg + 0.5), ("seguindo", C.t_toque + 0.6), ("baixe", C.t_baixa + 0.6), ("app store", min(T.dur - 0.1, C.t_lojas[0] + 0.3)), ("play store", min(T.dur - 0.1, C.t_lojas[1] + 0.3)), ("ultimo", T.dur - 1 / FPS)]
    return [(r, round(t, 3)) for r, t in m]


def blocos(saida, wav, g, n, procs=int(os.environ.get("PROCS", 4)), passo=150):
    """renderiza em blocos de 5 s, em paralelo; se cair, é só rodar de novo que continua do último bloco pronto."""
    import subprocess, hashlib, time
    fontes = [os.path.abspath(__file__), os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodios.py"), os.path.join(voz.VOZ, f"R1-{N}-{EPN:02d}-{g}.json" if EPN > 1 else f"R1-{N}-{g}.json")]
    h = hashlib.md5(b"".join(open(q, "rb").read() for q in (fontes[0], fontes[2])) + repr(EP).encode()).hexdigest()[:8]; d = os.path.join(TMP, "b_" + h).replace("\\", "/"); os.makedirs(d, exist_ok=True)
    arqs = [(a, min(a + passo, n), f"{d}/b{a:05d}.mp4") for a in range(0, n, passo)]; fila = [q for q in arqs if not os.path.exists(q[2])]; viva = []; print(len(fila), "blocos a fazer de", len(arqs), flush=True)
    while fila or viva:
        while fila and len(viva) < procs: a, b, f = fila.pop(0); viva.append((subprocess.Popen([sys.executable, "-X", "utf8", os.path.abspath(__file__), g, "--parte", str(a), str(b), f + ".tmp.mp4"]), f))
        for p, f in list(viva):
            if p.poll() is None: continue
            viva.remove((p, f))
            if p.returncode: raise SystemExit("bloco falhou: " + f)
            os.replace(f + ".tmp.mp4", f); print("pronto", os.path.basename(f), time.strftime("%H:%M:%S"), flush=True)
        time.sleep(.5)
    with open(d + "/lista.txt", "w") as l: l.write("".join(f"file '{f}'\n" for *_, f in arqs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", d + "/lista.txt", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", saida], check=True)

def main():
    global T
    g = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("G1", "G2") else "G1"
    T = linha_do_tempo(g, "--sintetico" in sys.argv)
    base = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    if "--clipe" in sys.argv:                                                     # clipe curto de uma pergunta (prova do boneco)
        k = int(sys.argv[sys.argv.index("--clipe") + 1]); Q = T.Q[k]
        t0 = float(sys.argv[sys.argv.index("--de") + 1]) if "--de" in sys.argv else Q.t_q - 0.3
        t1 = min(T.dur, float(sys.argv[sys.argv.index("--ate") + 1]) if "--ate" in sys.argv else Q.fim)
        os.makedirs(TMP, exist_ok=True); wav = audio(os.path.join(TMP, f"audio-{g}.wav"))
        cort = os.path.join(TMP, f"clipe-p{k + 1}.wav")
        import subprocess
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", wav, cort], check=True)
        mm.render(os.path.join(TMP, f"clipe-p{k + 1}.mp4"), round(t1 - t0, 2), lambda t: desenha(t0 + t), audio=cort)
        print(f"clipe {t0:.2f}–{t1:.2f}"); return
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
    if "--parte" in sys.argv:                                                         # um trecho sem som (chamado por blocos())
        i = sys.argv.index("--parte"); a, b, f = int(sys.argv[i + 1]), int(sys.argv[i + 2]), sys.argv[i + 3]
        confere_area(10, a / FPS - 1e-6, b / FPS - 1e-6)                                # a mesma conferência de antes, agora cada bloco confere o seu trecho (4x mais rápido)
        with mm.Video(f, None, crf=19) as v:
            for q in range(a, b): v.quadro(desenha(q / FPS))
        return
    os.makedirs(voz.PECAS, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    wav = audio(os.path.join(TMP, f"audio-{g}.wav"))
    prov = os.path.join(TMP, f"render-{g}.mp4")                                       # só troca o MP4 entregue quando o novo termina inteiro
    blocos(prov, wav, g, int(round(T.dur * FPS)))
    import shutil; shutil.move(prov, base + ".mp4")
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3, colunas=12)
    Q = T.Q
    chave = [("1º quadro", 0.0), ("pergunta 1", Q[0].t_op["C"] + 0.5), ("revelação 1", Q[0].r0 + 0.6), ("contagem da 5ª", Q[4].n[-3] + 0.3),
             ("qual nível", T.P.t_perg + 0.8), ("placar", T.P.lenda + 0.8), ("interação", T.dur - 0.5)]
    mm.folha_recortes([desenha(t) for _, t in chave], base + " - recortes.jpg", rotulos=[r for r, _ in chave])
    print(f"{base}.mp4  {T.dur:.2f} s  ({'voz real' if T.tp['real'] else 'tempo sintético, sem voz'})")


if __name__ == "__main__":
    main()
