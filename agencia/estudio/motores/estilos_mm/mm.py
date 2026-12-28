#!/usr/bin/env python3
"""Base comum do lote ESTILOS-MM-Leo (criativos de venda do MinhaMoto, 08/12/2026).

Segue a régua do DESIGN-MINHAMOTO.md:
- 1080x1920, 30 fps; tudo o que importa entre y 300-1500 e x 90-990; texto entre x 140-940 (regra de 08/12);
- Poppins; azuis oficiais + verde-limão só em detalhe; vermelho/laranja só em alerta;
- o app só aparece como tela REAL (telas-app/v1.0.2) inteira dentro de UM mockup de celular;
- CTA: "Baixe agora o MinhaMoto na App Store e no Google Play", selos mais embaixo e separados, botão que recebe o toque;
- oferta (Léo, 08/12), oferta antiga, não vale mais: "7 dias grátis" + "R$ 19,90", NUNCA "por mês". Cartão atual = B ("Experimente o MinhaMoto Pro", sem prazo e sem preço). [OFERTA MUDOU pra 3 dias (Davi, 17/12), prazo só com OK do Léo]
Só Python + PIL + numpy + scipy + ffmpeg (mesma pilha do motor do K6).
"""
import os, math, subprocess, json, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
SEG = (90, 300, 990, 1500)          # área segura (x0, y0, x1, y1)
TX0, TX1 = 140, 940                 # texto
AQUI = os.path.dirname(os.path.abspath(__file__))
AGENCIA = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
ASSETS = os.path.join(AGENCIA, "designer", "assets")
TELAS = os.path.join(ASSETS, "telas-app", "v1.0.2")
FONTES = os.path.join(AQUI, "fontes")

# paleta oficial (agencia/estudio/produtos/minhamoto.md)
AZUL, AZUL_ESC, AZUL_CLARO = (40, 122, 245), (0, 95, 222), (82, 169, 254)
NAVY, NAVY2, PRETO = (5, 31, 67), (15, 87, 168), (1, 7, 17)
LIMAO, BRANCO = (198, 255, 0), (255, 255, 255)
ALERTA, AMBAR = (255, 77, 66), (255, 176, 32)     # só em alerta
CINZA = (138, 147, 166)


# ---------- utilidades ----------
@functools.lru_cache(maxsize=None)
def fonte(peso, tam):
    return ImageFont.truetype(os.path.join(FONTES, f"poppins-latin-{peso}-normal.ttf"), int(tam))

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def mola(x):
    x = clamp(x)
    return 1 - math.cos(x * math.pi * 2.2) * math.exp(-5.5 * x)
def lerp(a, b, k): return a + (b - a) * k
def prog(t, t0, dur): return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)
def mix(c1, c2, k): return tuple(int(round(lerp(a, b, k))) for a, b in zip(c1, c2))

_med = ImageDraw.Draw(Image.new("RGB", (4, 4)))
def larg(s, peso, tam): return _med.textlength(s, font=fonte(peso, tam))
def caixa_texto(s, peso, tam): return _med.textbbox((0, 0), s, font=fonte(peso, tam))

NAO_TERMINA = {"o", "a", "os", "as", "um", "uma", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas", "pra", "pro",
               "para", "por", "com", "e", "ou", "que", "se", "ao", "à", "sem", "seu", "sua", "é"}
def quebra(s, peso, tam, largura):
    """Quebra pela largura real da Poppins; linha nunca termina em artigo/preposição/conjunção (ERROS 20)."""
    pal, linhas, cur = s.split(), [], []
    for w in pal:
        if cur and larg(" ".join(cur + [w]), peso, tam) > largura:
            while len(cur) > 1 and cur[-1].lower().strip(",.") in NAO_TERMINA:
                w = cur.pop() + " " + w
            linhas.append(" ".join(cur)); cur = w.split()
        else:
            cur.append(w)
    if cur: linhas.append(" ".join(cur))
    return linhas

def cabe(s, peso, tam, largura, linhas_max=2, minimo=40):
    """Maior corpo (até tam) em que o texto cabe em linhas_max linhas."""
    while tam > minimo:
        q = quebra(s, peso, tam, largura)
        if len(q) <= linhas_max and all(larg(l, peso, tam) <= largura for l in q): return tam, q
        tam -= 2
    return tam, quebra(s, peso, tam, largura)

def novo(cor=(0, 0, 0, 0), tam=(W, H)): return Image.new("RGBA", tam, cor)

def cola(img, lay, x, y, alpha=1.0):
    """Cola uma camada RGBA em (x, y) com opacidade, recortando o que sai do quadro."""
    if alpha <= 0.003: return
    if alpha < 0.997:
        lay = lay.copy(); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = int(round(x)), int(round(y))
    x0, y0 = max(0, -x), max(0, -y); x1, y1 = min(lay.width, img.width - x), min(lay.height, img.height - y)
    if x1 <= x0 or y1 <= y0: return
    if (x0, y0, x1, y1) != (0, 0, lay.width, lay.height): lay = lay.crop((x0, y0, x1, y1))
    img.alpha_composite(lay, (x + x0, y + y0))

def sombra_de(lay, blur=18, forca=0.5, dy=12):
    a = lay.getchannel("A").point(lambda v: int(v * forca))
    pad = blur * 3
    sh = Image.new("L", (lay.width + 2 * pad, lay.height + 2 * pad), 0); sh.paste(a, (pad, pad))
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); out = Image.new("RGBA", sh.size, (0, 0, 0, 0)); out.putalpha(sh)
    return out, pad, dy

def escala(lay, k):
    if abs(k - 1) < 0.002: return lay
    return lay.resize((max(1, int(lay.width * k)), max(1, int(lay.height * k))), Image.LANCZOS if k < 1 else Image.BICUBIC)

def gira(lay, graus):
    if abs(graus) < 0.05: return lay
    return lay.rotate(graus, resample=Image.BICUBIC, expand=True)

def cola_centro(img, lay, cx, cy, alpha=1.0, k=1.0, graus=0.0, sombra=None):
    lay = gira(escala(lay, k), graus)
    if sombra:
        sh, pad, dy = sombra_de(lay, *sombra); cola(img, sh, cx - lay.width / 2 - pad, cy - lay.height / 2 - pad + dy, alpha)
    cola(img, lay, cx - lay.width / 2, cy - lay.height / 2, alpha)
    return (cx - lay.width / 2, cy - lay.height / 2, cx + lay.width / 2, cy + lay.height / 2)


# ---------- texto ----------
@functools.lru_cache(maxsize=4096)
def _linha(s, peso, tam, cor, destaque, cor_destaque, contorno):
    """Linha de texto como camada; `destaque` = palavras (separadas por |) que saem na cor de destaque."""
    f = fonte(peso, tam); asc, desc = f.getmetrics(); w = int(larg(s, peso, tam)) + 8 + 2 * contorno
    lay = novo(tam=(w, asc + desc + 8 + 2 * contorno)); d = ImageDraw.Draw(lay)
    alvo = set(p.lower() for p in destaque.split("|")) if destaque else set()
    x = 4 + contorno
    for i, pal in enumerate(s.split(" ")):
        c = cor_destaque if pal.lower().strip(",.!?…:;\"'") in alvo else cor
        if contorno: d.text((x, 4 + contorno), pal, font=f, fill=c, stroke_width=contorno, stroke_fill=(0, 0, 0, 150))
        else: d.text((x, 4), pal, font=f, fill=c)
        x += larg(pal + " ", peso, tam)
    return lay

def texto(img, s, cx, y, peso=700, tam=72, cor=BRANCO, alpha=1.0, destaque="", cor_destaque=LIMAO, ancora="m",
          sombra=True, k=1.0, contorno=0):
    """Uma linha. ancora: m = centralizada em cx, l = começa em cx, r = termina em cx. Devolve a caixa (x0,y0,x1,y1)."""
    lay = _linha(s, peso, int(tam), tuple(cor), destaque, tuple(cor_destaque), contorno)
    if k != 1.0: lay = escala(lay, k)
    x = cx - lay.width / 2 if ancora == "m" else (cx if ancora == "l" else cx - lay.width)
    if sombra:
        sh, pad, dy = sombra_de(lay, 10, 0.55, 4); cola(img, sh, x - pad, y - pad + dy, alpha)
    cola(img, lay, x, y, alpha)
    return (x, y, x + lay.width, y + lay.height)

def bloco(img, s, cx, y, peso=700, tam=72, largura=TX1 - TX0, linhas_max=3, entre=1.18, **kw):
    """Texto em várias linhas, centralizado em cx, começando em y. Devolve (caixa, linhas, corpo)."""
    tam, linhas = cabe(s, peso, tam, largura, linhas_max)
    x0, x1, yy = W, 0, y
    for l in linhas:
        b = texto(img, l, cx, yy, peso, tam, **kw); x0, x1 = min(x0, b[0]), max(x1, b[2]); yy += tam * entre
    return (x0, y, x1, yy), linhas, tam

def pilula(img, s, cx, cy, peso=700, tam=44, cor_fundo=BRANCO, cor=NAVY, alpha=1.0, k=1.0, graus=0.0, pad=(34, 18), raio=None,
           destaque="", cor_destaque=AZUL, borda=None):
    lay = _pilula(s, peso, int(tam), tuple(cor_fundo), tuple(cor), pad, raio, destaque, tuple(cor_destaque), borda)
    return cola_centro(img, lay, cx, cy, alpha, k, graus, sombra=(14, 0.45, 8))

@functools.lru_cache(maxsize=1024)
def _pilula(s, peso, tam, cor_fundo, cor, pad, raio, destaque, cor_destaque, borda):
    t = _linha(s, peso, tam, cor, destaque, cor_destaque, 0)
    w, h = t.width + 2 * pad[0], t.height + 2 * pad[1]
    lay = novo(tam=(w, h)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w - 1, h - 1), raio if raio is not None else h // 2, fill=cor_fundo + (255,),
                        outline=(borda + (255,)) if borda else None, width=3 if borda else 0)
    lay.alpha_composite(t, (pad[0], pad[1]))
    return lay


# ---------- formas ----------
def ret(img, x0, y0, x1, y1, raio, cor, alpha=1.0, sombra=False, borda=None, esp=3):
    w, h = int(x1 - x0), int(y1 - y0)
    if w <= 0 or h <= 0 or alpha <= 0: return
    lay = novo(tam=(w, h)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(min(raio, w / 2, h / 2)), fill=tuple(cor) + (255,) if len(cor) == 3 else tuple(cor),
                        outline=(tuple(borda) + (255,)) if borda else None, width=esp if borda else 0)
    if sombra:
        sh, pad, dy = sombra_de(lay, 16, 0.4, 10); cola(img, sh, x0 - pad, y0 - pad + dy, alpha)
    cola(img, lay, x0, y0, alpha)

def disco(img, cx, cy, r, cor, alpha=1.0):
    r = int(r)
    if r <= 0 or alpha <= 0: return
    lay = novo(tam=(2 * r + 2, 2 * r + 2)); ImageDraw.Draw(lay).ellipse((0, 0, 2 * r, 2 * r), fill=tuple(cor) + (255,))
    cola(img, lay, cx - r, cy - r, alpha)

def brilho(img, cx, cy, r, cor, forca=0.6):
    """Luz redonda e suave (nunca halo quadrado)."""
    lay = _brilho(int(r), tuple(cor)); cola(img, lay, cx - lay.width / 2, cy - lay.height / 2, forca)

@functools.lru_cache(maxsize=64)
def _brilho(r, cor):
    n = 2 * r; y, x = np.ogrid[-r:r, -r:r]; d = np.sqrt(x * x + y * y) / r
    a = (np.clip(1 - d, 0, 1) ** 2 * 255).astype(np.uint8)
    lay = Image.new("RGBA", (n, n), cor + (0,)); lay.putalpha(Image.fromarray(a)); return lay

def particulas(img, cx, cy, t, cores=(AZUL_CLARO, LIMAO, BRANCO), n=14, raio=180, seed=1, dur=0.6, tam=9):
    if not (0 <= t <= dur): return
    rng = np.random.default_rng(seed); p = ease(t / dur); a = 1 - t / dur
    for i in range(n):
        ang = 2 * math.pi * i / n + rng.uniform(-0.2, 0.2); rr = raio * p * rng.uniform(0.6, 1.1)
        disco(img, cx + math.cos(ang) * rr, cy + math.sin(ang) * rr, tam * (1 - 0.5 * p), cores[i % len(cores)], a)

@functools.lru_cache(maxsize=16)
def fundo_grad(c_topo, c_base, luz=None, luz_pos=(0.5, 0.32), luz_r=0.75):
    """Fundo com degradê vertical + luz redonda (premium, não 'PowerPoint azul')."""
    yy = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(c_topo)[None, None, :] * (1 - yy) + np.array(c_base)[None, None, :] * yy
    arr = np.repeat(arr, W, axis=1)
    if luz:
        y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - luz_pos[0] * W) / (luz_r * W)) ** 2 + ((y - luz_pos[1] * H) / (luz_r * W)) ** 2)
        k = np.clip(1 - d, 0, 1)[:, :, None] ** 2
        arr = arr * (1 - k * 0.55) + np.array(luz)[None, None, :] * k * 0.55
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")

def fundo_navy(): return fundo_grad(PRETO, NAVY, luz=NAVY2)

def camera(img, z=1.0, cx=W / 2, cy=H / 2, tremor=(0, 0)):
    """Empurrão de câmera: zoom em torno de (cx, cy)."""
    if abs(z - 1) < 0.002 and tremor == (0, 0): return img
    w2, h2 = int(W * z), int(H * z); im = img.resize((w2, h2), Image.BILINEAR)
    x = int(clamp(cx * z - W / 2 + tremor[0], 0, w2 - W)); y = int(clamp(cy * z - H / 2 + tremor[1], 0, h2 - H))
    return im.crop((x, y, x + W, y + H))


# ---------- celular (UM mockup só, idêntico em todas as peças) ----------
TELA_W, TELA_H = 1179, 2556
CAB_H = 362          # status bar + cabeçalho do app (fixos durante a rolagem), em px da captura @3x

@functools.lru_cache(maxsize=64)
def _tela(nome):
    return Image.open(os.path.join(TELAS, nome + ".png")).convert("RGB")

@functools.lru_cache(maxsize=64)
def _rolagem(nome):
    return Image.open(os.path.join(TELAS, "rolagem", nome + ".png")).convert("RGB")

def tela(nome, rolar=0.0):
    """Tela real 1179x2556. rolar > 0 (px da captura): usa a página inteira de rolagem/ com o topo (status + cabeçalho) fixo,
    sem a barra de abas por cima do conteúdo (ERROS 15 e 16)."""
    if rolar <= 0: return _tela(nome)
    pag = _rolagem(nome); rolar = int(min(rolar, pag.height - TELA_H))
    im = pag.crop((0, rolar, TELA_W, rolar + TELA_H)); im.paste(_tela(nome).crop((0, 0, TELA_W, CAB_H)), (0, 0)); return im

@functools.lru_cache(maxsize=4)
def _mascara_tela(w, h, r):
    m = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    return m.resize((w, h), Image.LANCZOS)

def celular(img_tela, largura=560):
    """Monta o celular (corpo escuro, borda fina, cantos redondos) com a tela real inteira. Devolve camada RGBA."""
    borda = max(8, int(largura * 0.026)); tw = largura - 2 * borda; th = int(tw * TELA_H / TELA_W)
    w, h = largura, th + 2 * borda; r_ext = int(largura * 0.135); r_tela = r_ext - borda
    S = 2; lay = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), r_ext * S, fill=(58, 62, 72, 255))                     # aro
    d.rounded_rectangle((3 * S, 3 * S, w * S - 1 - 3 * S, h * S - 1 - 3 * S), (r_ext - 3) * S, fill=(8, 9, 12, 255))  # corpo
    lay = lay.resize((w, h), Image.LANCZOS)
    t = img_tela.resize((tw, th), Image.LANCZOS).convert("RGBA"); t.putalpha(_mascara_tela(tw, th, r_tela))
    lay.alpha_composite(t, (borda, borda))
    return lay

def perspectiva(lay, ang_y):
    """Giro 3D de verdade em torno do eixo vertical (ang_y em graus; + = lado direito mais longe)."""
    if abs(ang_y) < 0.3: return lay
    w, h = lay.size; a = math.radians(ang_y); c = math.cos(a); f = 2.6 * w
    def proj(x, y):
        x3, z3 = x * c, x * math.sin(a); k = f / (f + z3); return x3 * k, y * k
    cantos = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    pts = [proj(x, y) for x, y in cantos]
    minx = min(p[0] for p in pts); maxx = max(p[0] for p in pts); miny = min(p[1] for p in pts); maxy = max(p[1] for p in pts)
    ow, oh = int(maxx - minx) + 2, int(maxy - miny) + 2
    dst = [(p[0] - minx, p[1] - miny) for p in pts]; src = [(0, 0), (w, 0), (w, h), (0, h)]
    A = []; B = []
    for (xd, yd), (xs, ys) in zip(dst, src):
        A.append([xd, yd, 1, 0, 0, 0, -xs * xd, -xs * yd]); B.append(xs)
        A.append([0, 0, 0, xd, yd, 1, -ys * xd, -ys * yd]); B.append(ys)
    coef = np.linalg.solve(np.array(A, float), np.array(B, float))
    return lay.transform((ow, oh), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)

def poe_celular(img, lay, cx, cy, alpha=1.0, k=1.0, ang_y=0.0, graus=0.0):
    lay = perspectiva(lay, ang_y)
    return cola_centro(img, lay, cx, cy, alpha, k, graus, sombra=(34, 0.6, 26))

def entrada_celular(t, dur=0.75):
    """Entrada aprovada (18/11): entra suave meio de lado, assenta centralizado e dá um zoomzinho.
    Devolve dict(dy, ang_y, k, alpha) para o tempo t desde o início da entrada."""
    p = ease(t / dur); m = mola(clamp(t / (dur * 1.25)))
    return dict(dy=(1 - p) * 520, ang_y=(1 - p) * 26, k=0.9 + 0.1 * m, alpha=clamp(t / 0.18))

def toque(img, cx, cy, t, cor=BRANCO):
    """Toque na tela: ponto + onda (0 ≤ t ≤ 0.5 s)."""
    if not (0 <= t <= 0.5): return
    p = t / 0.5; disco(img, cx, cy, 20 + 46 * ease(p), cor, 0.34 * (1 - p)); disco(img, cx, cy, 16, cor, 0.85 * (1 - p) ** 0.5)


# ---------- legenda falada (palavra a palavra, dentro da área do feed) ----------
def blocos_legenda(palavras, max_car=20, max_pal=4, pausa=0.32):
    """Agrupa as palavras faladas em blocos curtos. palavras = [{'w','t0','t1'}...]. Quebra em pausa e pontuação forte."""
    blocos, cur = [], []
    for i, p in enumerate(palavras):
        cur.append(p)
        prox = palavras[i + 1] if i + 1 < len(palavras) else None
        car = sum(len(x["w"]) + 1 for x in cur)
        fim_frase = p["w"][-1] in ".!?…:"
        if (prox is None or fim_frase or (prox["t0"] - p["t1"]) > pausa or len(cur) >= max_pal
                or car + len(prox["w"]) > max_car):
            if prox is not None and not fim_frase and len(cur) > 1 and cur[-1]["w"].lower().strip(",") in NAO_TERMINA \
                    and (prox["t0"] - p["t1"]) <= pausa:
                continue        # não termina o bloco em artigo/preposição
            blocos.append(cur); cur = []
    if cur: blocos.append(cur)
    return blocos

def legenda(img, t, blocos, y=330, tam=78, peso=800, destaque="", cor_destaque=LIMAO, cor=BRANCO, contorno=5):
    """Mostra o bloco do momento; cada palavra entra quando é falada (pop). Fica até a 1ª palavra do bloco seguinte."""
    for i, b in enumerate(blocos):
        ini = b[0]["t0"] - 0.04; fim = blocos[i + 1][0]["t0"] - 0.04 if i + 1 < len(blocos) else b[-1]["t1"] + 0.45
        if not (ini <= t < fim): continue
        frase = " ".join(p["w"] for p in b); tm = tam
        while larg(frase, peso, tm) > (TX1 - TX0) and tm > 44: tm -= 2
        x = W / 2 - larg(frase, peso, tm) / 2
        for p in b:
            dt = t - (p["t0"] - 0.04)
            if dt >= 0:
                k = 0.86 + 0.14 * mola(clamp(dt / 0.22)); a = clamp(dt / 0.07)
                lw = larg(p["w"], peso, tm)
                texto(img, p["w"], x + lw / 2, y + (1 - k) * tm * 0.5, peso, tm, cor, a, destaque, cor_destaque, "m", True, k, contorno)
            x += larg(p["w"] + " ", peso, tm)
        return


# ---------- CTA final (molde dos vencedores do Davi, dentro da área do feed) ----------
@functools.lru_cache(maxsize=2)
def _simbolo(larg_px):
    im = Image.open(os.path.join(ASSETS, "simbolo-branco.png")).convert("RGBA")
    return im.resize((larg_px, int(im.height * larg_px / im.width)), Image.LANCZOS)

@functools.lru_cache(maxsize=2)
def _selos(larg_px):
    im = Image.open(os.path.join(ASSETS, "selos-lojas.png")).convert("RGBA")
    return im.resize((larg_px, int(im.height * larg_px / im.width)), Image.LANCZOS)

@functools.lru_cache(maxsize=2)
def _dedo(tam):
    im = Image.open(os.path.join(AGENCIA, "estudio", "motores", "corretores", "icones", "dedo.png")).convert("RGBA")
    return im.resize((tam, int(im.height * tam / im.width)), Image.LANCZOS)

CTA_DUR = 4.0
def cta(img, t, oferta=True, fundo=True, frase=None, cor_marca=None):
    """CTA de 4 s que nunca fica parado > 1,5 s. t = tempo desde o início do CTA.
    Ordem: logo → título em 2 linhas → cartão da oferta → botão que recebe o toque → selos (mais embaixo, separados)."""
    if fundo: img.alpha_composite(fundo_navy())
    resp = 0.5 + 0.5 * math.sin(t * 2.4)                           # o brilho respira (redondo)
    brilho(img, W / 2, 470, 430, AZUL, 0.30 + 0.16 * resp)
    p = mola(prog(t, 0.0, 0.55)); s = _simbolo(300)
    cola_centro(img, s, W / 2, 440, clamp(t / 0.15), 0.7 + 0.3 * p)
    texto(img, "MinhaMoto", W / 2, 520, 800, 84, BRANCO, prog(t, 0.12, 0.25), sombra=False)
    # título: frase obrigatória, 2 linhas equilibradas
    a1 = ease(prog(t, 0.35, 0.3)); a2 = ease(prog(t, 0.5, 0.3))
    texto(img, "Baixe agora o MinhaMoto", W / 2, 668 + (1 - a1) * 26, 700, 58, BRANCO, a1, "MinhaMoto", cor_marca or LIMAO)
    texto(img, "na App Store e no Google Play", W / 2, 742 + (1 - a2) * 26, 600, 46, (214, 226, 246), a2)
    y_btn = 1000
    if oferta:
        a3 = ease(prog(t, 0.75, 0.35)); k3 = 0.92 + 0.08 * mola(prog(t, 0.75, 0.5))
        if a3 > 0:
            card = _cartao_oferta(); cola_centro(img, card, W / 2, 938, a3, k3, sombra=(18, 0.4, 10))
        y_btn = 1140
    else:
        y_btn = 980
    # botão que recebe o toque (toque em 1.9 s, pulso depois)
    ab = ease(prog(t, 1.05, 0.3)); tq = t - 1.95
    kb = 0.9 + 0.1 * mola(prog(t, 1.05, 0.5))
    if 0 <= tq < 0.22: kb *= 1 - 0.05 * math.sin(tq / 0.22 * math.pi)
    kb *= 1 + 0.012 * math.sin(max(0, t - 2.4) * 5.0)
    if ab > 0:
        btn = _botao("Baixe agora"); cola_centro(img, btn, W / 2, y_btn, ab, kb, sombra=(20, 0.5, 12))
        if tq >= 0:
            toque(img, W / 2 + 40, y_btn + 6, tq); particulas(img, W / 2, y_btn, tq, n=16, raio=260, seed=5)
        # mão: chega, toca e sai (só o símbolo, sem círculo)
        td = t - 1.45
        if 0 <= td < 1.3:
            if td < 0.5: q = ease(td / 0.5); dx, dy, ad = lerp(330, 60, q), lerp(95, 30, q), clamp(td / 0.15)   # entra e sai pela direita, sem passar nos selos
            elif td < 0.8: dx, dy, ad = 60, 30 - 8 * math.sin((td - 0.5) / 0.3 * math.pi), 1.0
            else: q = ease((td - 0.8) / 0.5); dx, dy, ad = lerp(60, 330, q), lerp(30, 95, q), (1 - q) ** 2
            cola(img, _dedo(120), W / 2 + dx - 30, y_btn + dy - 10, ad)
    # selos das lojas: mais embaixo e separados do bloco
    a5 = ease(prog(t, 1.3, 0.35))
    if a5 > 0:
        sl = _selos(470); cola(img, sl, W / 2 - sl.width / 2, 1372 + (1 - a5) * 20, a5)

@functools.lru_cache(maxsize=4)
def _botao(s):
    w, h = 640, 128; lay = novo(tam=(w, h)); d = ImageDraw.Draw(lay)
    g = np.linspace(0, 1, h)[:, None, None]; arr = np.array(AZUL_CLARO)[None, None, :] * (1 - g) + np.array(AZUL_ESC)[None, None, :] * g
    grad = Image.fromarray(np.repeat(arr, w, axis=1).astype(np.uint8), "RGB").convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=255); grad.putalpha(m)
    lay.alpha_composite(grad); t = _linha(s, 800, 56, BRANCO, "", LIMAO, 0)
    lay.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2 - 2)); return lay

@functools.lru_cache(maxsize=2)
def _cartao_oferta():
    w, h = 720, 190; lay = novo(tam=(w, h)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 38, fill=(255, 255, 255, 30), outline=(255, 255, 255, 70), width=2)
    # CARTÃO B (aprovado só como preparo em 22 e 24/12; render de 28/12): sem prazo, sem preço, sem "grátis".
    # Cartão antigo (7 dias grátis · Depois, apenas R$ 19,90) REMOVIDO: promessa falsa desde 18/12 (1.0.9 na loja, teste de 3 dias).
    # Nada sobe sem o OK do Léo na peça (D-20261228-master-5).
    t1 = _linha("Experimente", 600, 44, (226, 234, 248), "", LIMAO, 0); lay.alpha_composite(t1, ((w - t1.width) // 2, 22))
    t2 = _linha("o MinhaMoto Pro", 800, 66, LIMAO, "", LIMAO, 0); lay.alpha_composite(t2, ((w - t2.width) // 2, 88))
    return lay


# ---------- saída ----------
class Video:
    """with Video(saida, audio_wav) as v: v.quadro(img)"""
    def __init__(self, saida, audio=None, crf=17):
        self.saida, self.n = saida, 0
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
        if audio: cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida]
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    def quadro(self, img):
        self.p.stdin.write(img.convert("RGB").tobytes()); self.n += 1
    def __enter__(self): return self
    def __exit__(self, *a):
        self.p.stdin.close(); self.p.wait()

def render(saida, dur, desenha, audio=None, so_quadros=None, pasta_quadros=None):
    """desenha(t) -> imagem RGBA 1080x1920. so_quadros = lista de tempos (gera PNGs de conferência, sem vídeo)."""
    if so_quadros is not None:
        os.makedirs(pasta_quadros, exist_ok=True); out = []
        for t in so_quadros:
            p = os.path.join(pasta_quadros, f"q_{t:06.2f}.png"); desenha(t).convert("RGB").save(p); out.append(p)
        return out
    n = int(round(dur * FPS))
    with Video(saida, audio) as v:
        for i in range(n): v.quadro(desenha(i / FPS))
    return saida


# ---------- provas (revisão) ----------
def folha_quadros(mp4, saida, fps=2, colunas=8, larg_q=216):
    """Folha quadro a quadro (2 a 4 fps) do vídeo inteiro."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                               capture_output=True, text=True).stdout)
    n = int(dur * fps) + 1; lin = math.ceil(n / colunas)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"fps={fps},scale={larg_q}:-1,tile={colunas}x{lin}", "-frames:v", "1", saida], check=True)
    return saida

def folha_recortes(quadros, saida, rotulos=None):
    """Prova de formato (regra de 08/12): para cada momento-chave, 9:16 com a máscara do Reels/Stories, 4:5 do feed e 1:1.
    quadros = lista de imagens 1080x1920."""
    esc = 0.3; cw = int(W * esc); gap = 24; linhas = []
    for i, q in enumerate(quadros):
        q = q.convert("RGB")
        a = q.copy().convert("RGBA")                      # 9:16 com a interface por cima
        ov = novo(); d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, 270), fill=(0, 0, 0, 150)); d.rectangle((0, 1560, W, H), fill=(0, 0, 0, 150))
        d.rectangle((930, 900, W, 1560), fill=(0, 0, 0, 150))                       # coluna de ícones do Reels
        d.rectangle((SEG[0], SEG[1], SEG[2], SEG[3]), outline=(198, 255, 0, 255), width=4)
        a.alpha_composite(ov)
        b = q.crop((0, 285, W, 1635)); c = q.crop((0, 420, W, 1500))
        partes = [a.convert("RGB").resize((cw, int(H * esc))), b.resize((cw, int(1350 * esc))), c.resize((cw, int(1080 * esc)))]
        h = int(H * esc) + 40; lin = Image.new("RGB", (3 * cw + 4 * gap, h), (20, 22, 28)); x = gap
        d2 = ImageDraw.Draw(lin)
        for im, nome in zip(partes, ("9:16 + interface", "4:5 feed", "1:1")):
            lin.paste(im, (x, 36)); d2.text((x, 6), (rotulos[i] + " · " if rotulos else "") + nome, font=fonte(600, 20), fill=(230, 230, 230)); x += cw + gap
        linhas.append(lin)
    folha = Image.new("RGB", (linhas[0].width, sum(l.height for l in linhas) + gap * (len(linhas) + 1)), (20, 22, 28)); y = gap
    for l in linhas: folha.paste(l, (0, y)); y += l.height + gap
    folha.save(saida, quality=90); return saida

def fora_da_area(caixa, texto_=False):
    """True se a caixa (x0,y0,x1,y1) sai da área segura. Use nos asserts de cada peça."""
    x0, y0, x1, y1 = caixa; lx0, lx1 = (TX0, TX1) if texto_ else (SEG[0], SEG[2])
    return x0 < lx0 - 0.5 or x1 > lx1 + 0.5 or y0 < SEG[1] - 0.5 or y1 > SEG[3] + 0.5
