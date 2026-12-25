#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 9 · "Desafio do ronco" (Reels/TikTok ORGÂNICO, SÉRIE) · garagem escura, moto coberta, ronco real.

    python -X utf8 estilo_9.py G1                      -> pecas/ESTILOS-MM-Leo/R1-9 - Desafio do ronco 01 - G1.mp4 (+ folha.jpg e recortes.jpg)
    python -X utf8 estilo_9.py G1 --quadros [t t ...]  -> só quadros-chave em PNG (_tmp/estilo_9/q/)
    python -X utf8 estilo_9.py G1 --clipe 8 18         -> clipe curto com áudio (_tmp/estilo_9/clipe.mp4)
    python -X utf8 estilo_9.py G1 --layout             -> confere área segura e sobreposição sem renderizar a cena
    python -X utf8 estilo_9.py G1 --confere            -> confere o MP4 final (duração, LUFS, congelado, preto, onda x áudio, revelação)

EPISÓDIO NOVO: grave a voz e o JSON (voz.py/alinhar.py) com a mesma estrutura de 13 falas + "roncos", e troque o bloco EP abaixo.
As motos e os panos moram em estilo_9_motos.py (iluminados por código, 3 passes de luz). Todo tempo sai do JSON da voz.
"""
import os, sys, json, math, time, hashlib, subprocess, functools
import numpy as np, soundfile as sf
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter as gf, uniform_filter1d
import mm, som
import estilo_9_motos as em
from mm import W, H, FPS, clamp, ease, ease_io, mola, lerp, prog, AZUL_CLARO, AZUL_ESC, NAVY, LIMAO, BRANCO, larg

# RONCO_EP=2 python estilo_9.py G1 -> episódio 02: falas, opções, sons e legendas moram no episodios.py; as motos, no estilo_9_motos_b.py
EPN = int(os.environ.get("RONCO_EP", "1")); EPI = None
if EPN > 1:
    import episodios, estilo_9_motos_b as emb
    EPI = episodios.RONCO[EPN]; em.TMP += f"_ep{EPN:02d}"; em.NOMES = [n["moto"] for n in EPI["NIVEIS"]]; em.MOTOS = [emb.TODAS[n] for n in em.NOMES]; em.__file__ = emb.__file__          # o cache das motos passa a olhar a data do arquivo novo
F32 = np.float32
PECAS = os.path.join(mm.AGENCIA, "estudio", "pecas", "ESTILOS-MM-Leo"); TMP = em.TMP
VOZ = os.environ.get("RONCO_VOZ") or os.path.join(PECAS, "voz")          # RONCO_VOZ = outra pasta de voz, só para teste
NOME = f"R1-9 - Desafio do ronco {EPN:02d} - G1"; JV = "R1-9-G1" if EPN == 1 else f"R1-9-{EPN:02d}-G1"; TEMA = EPI["tema"] if EPI else ""
VERSAO_FUNDO = 5

# ============================== EP: o que muda de um episódio para o outro ==============================
NIVEIS = [
    dict(nivel="Moleza", moto=0, nome="Harley Sportster", linha="Dois cilindros em V, a 45 graus",
         ops=["Shadow 600", "Harley Sportster", "Boulevard 800"], certa=1),
    dict(nivel="Esquentou", moto=1, nome="Ténéré 250", linha="Um cilindro só, batida seca",
         ops=["Fazer 250", "XRE 300", "Ténéré 250"], certa=2),
    dict(nivel="Ouvido de oficina", moto=2, nome="Hornet 600", linha="Quatro cilindros que gritam",
         ops=["Hornet 600", "Bandit 650", "XJ6"], certa=0),
    dict(nivel="Casca grossa", moto=3, nome="Hayabusa", linha="Quatro cilindros, mais de 1.200 cc",
         ops=["CBR 1100 XX", "ZX-14", "Hayabusa"], certa=2),
    dict(nivel="Quase impossível", moto=4, nome="CB 400 VTEC", linha="Muda de voz quando o giro sobe",
         ops=["Bandit 400", "CB 400 VTEC", "CBR 600"], certa=1),
]
# legenda à mão: (fala, 1ª palavra, última palavra, linhas). Na tela é sempre "você" (a voz diz "escuta", a legenda "escute").
LEG = [
    (0, 0, 4, ["Passa uma moto na rua"]), (0, 5, 11, ["e você já vira", "o pescoço, né?"]), (0, 12, 15, ["Então prove", "que conhece."]),
    (0, 16, 17, ["Cinco roncos."]), (0, 18, 20, ["Aumente o volume!"]),
    (1, 0, 3, ["Primeiro, só", "pra aquecer."]), (1, 4, 5, ["Escute esse."]), (2, 2, 7, ["Essa até", "a sua vó acertava."]),
    (3, 0, 5, ["Segundo. Feche", "o olho e sinta."]), (4, 2, 9, ["Deu até saudade", "de uma estrada de terra."]),
    (5, 0, 4, ["Agora o bicho", "pega. Terceiro!"]), (6, 2, 4, ["Arrepiou aí também?"]),
    (7, 0, 3, ["Quarto. Respeite", "esse aqui."]), (8, 1, 4, ["A lenda, meu parceiro."]),
    (9, 0, 4, ["Último. Se você", "acertar esse,"]), (9, 5, 10, ["eu tiro o capacete", "pra você."]),
    (10, 3, 9, ["Acertou? Então você", "é viciado em moto,"]), (10, 10, 12, ["igual a gente."]),
    (11, 4, 7, ["você conhece pelo ronco?"]), (11, 8, 10, ["Quando ele muda,"]), (11, 11, 14, ["ela tá pedindo cuidado."]),
    (11, 15, 17, ["Vela, óleo, filtro:"]), (11, 18, 21, ["no MinhaMoto você vê"]), (11, 22, 26, ["a hora de cada um."])]          # "E a sua?" e o fecho são texto grande
if EPI:
    NIVEIS = [{**n, "moto": k} for k, n in enumerate(EPI["NIVEIS"])]; LEG = episodios.legendas(EPN)
# fala 13: sem legenda; "Baixe agora o MinhaMoto" e os dois selos já dizem tudo (pedido do Léo)
TAM_LEG = 58

# ============================== tempos (JSON) ==============================
J = json.load(open(os.path.join(VOZ, JV + ".json"), encoding="utf8")); DUR = math.ceil((J["falas"][-1]["t1"] + 1.0) * 30) / 30          # 1 s de respiro depois da última palavra
FALAS, RONCOS = J["falas"], J["roncos"]
PAL = [[p for p in J["palavras"] if p["fala"] == i] for i in range(len(FALAS))]
def pw(f, n): return PAL[f][n]["t0"]
BLOCOS = []
for i, (f, a, b, ls) in enumerate(LEG):
    ini = pw(f, a) - .05; fim = PAL[f][b]["t1"] + .42
    if i + 1 < len(LEG): fim = min(fim, pw(LEG[i + 1][0], LEG[i + 1][1]) - .05)
    for r in RONCOS:                                   # nunca entra no trecho do ronco nem na revelação
        if ini < r["t0"] < fim: fim = r["t0"] - .04
        if ini < r["revela"] < fim: fim = r["revela"] - .04
    if EPI and f in (2, 4, 6, 8, 10) and ini < RONCOS[f // 2 - 1]["revela"] + 1.0 < fim - .5: ini = RONCOS[f // 2 - 1]["revela"] + 1.0          # a legenda espera a resposta certa sair
    BLOCOS.append((ini if i else -1.0, fim, ls, f))            # o 1º quadro já sai com a legenda cheia
INI = [FALAS[2 * k + 1]["t0"] - .14 for k in range(5)]  # corte para o nível k
N0 = len(PAL[0]); T_FILA, T_VOL = pw(0, N0 - 5) - .06, pw(0, N0 - 3) - .05          # "Cinco roncos. Aumenta o volume!" fecha sempre a fala 0
QD = next(i for i, p in enumerate(PAL[11]) if p["w"] == "Quando"); D_ = len(PAL[11]) - QD - 19          # "Quando (ele | o ronco) muda, ela tá pedindo cuidado. Vela, óleo, filtro: no MinhaMoto você vê a hora de cada um."
# fala 11, a "rodada bônus": a sua moto coberta -> o ronco muda -> a onda vira linha, entra no celular e acende a tela
T_SUA, T_CTA = FALAS[11]["t0"] - .10, FALAS[12]["t0"] - .10
T_PULSO, T_MUDA = pw(11, 4) - .02, pw(11, QD + 2 + D_) - .04
T_APP, T_LINHA, T_LIGA = pw(11, QD + 5 + D_) + .02, pw(11, QD + 5 + D_) + .12, pw(11, QD + 6 + D_) + .28
T_ZOOM = T_LIGA + .12; T_ITENS = [pw(11, QD + D_ + j) for j in (7, 8, 9, 12)]          # vela, óleo, filtro, conjunto
T_MARQUE, T_SIGA, T_PROX = pw(12, 6) - .04, pw(12, 16) - .05, pw(12, 20) - .05
T_BAIXE, T_APPLE, T_GOOGLE = pw(13, 0) - .06, pw(13, 6), pw(13, 10)          # fala 13: download, e cada loja na palavra dela
CORTES = INI + [T_SUA, T_CTA, T_PROX]

# ============================== áudio real -> envelope e espectro ==============================
SR = 48000; HZ = 200
def le(arq, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, F32).reshape(-1, ch).astype(np.float64)
def env_de(x, jan=.012): return np.sqrt(np.maximum(uniform_filter1d(x ** 2, int(jan * SR)), 0))[::SR // HZ]

@functools.lru_cache(maxsize=5)
def ronco(k):
    """ronco k em estéreo com o volume percebido igualado: nivelador lento (o começo fraco sobe, o estouro desce) e mesmo LUFS no trecho sozinho."""
    r = RONCOS[k]; x = le(os.path.join(PECAS, r["arquivo"])); n = int((r["t1"] - r["t0"]) * SR); m = som.hp(x.mean(1), 120); e = 10 * np.log10(uniform_filter1d(m ** 2, int(.9 * SR), mode="nearest") + 1e-7)
    g = np.clip((np.percentile(e[:n], 70) - e) * .65, -3, 6.5); g[n:] = g[n]; x = x * 10 ** (uniform_filter1d(g, int(.5 * SR), mode="nearest") / 20)[:, None]
    w = f"{TMP}/nivel{k}_{os.getpid()}.wav"; sf.write(w, x[:n] * .5, SR, subtype="FLOAT"); q = -14.6 - (som._lufs(w) + 6.02); os.remove(w); return x * 10 ** (q / 20)
@functools.lru_cache(maxsize=1)
def analise():
    """por ronco: fino (volume a cada 5 ms), rms (50 ms), pico (estalos) e espectro de 40 faixas por quadro; mais a voz e o toc-toc."""
    R = []
    for k in range(5):
        x = ronco(k).mean(1); fino = env_de(x); rms = env_de(x, .05); n = 4096; esp = []
        fr = np.fft.rfftfreq(n, 1 / SR); b = np.geomspace(40, 9000, 41); fx = [np.nonzero((fr >= b[j]) & (fr < max(b[j + 1], b[j] + 13)))[0] for j in range(40)]
        for i in range(int(len(x) / SR * FPS) + 1):
            c = int(i / FPS * SR); s = x[max(0, c - n // 2):c + n // 2]; f = np.abs(np.fft.rfft(np.pad(s, (0, n - len(s))) * np.hanning(n)))
            esp.append([np.sqrt((f[j] ** 2).mean()) for j in fx])
        E = np.array(esp); E = (E / (np.percentile(E, 97, axis=0) + 1e-9)).clip(0, 1.3)
        pico = np.maximum(fino - uniform_filter1d(fino, HZ // 6), 0)
        R.append(dict(fino=fino / np.percentile(fino, 98), rms=rms / np.percentile(rms, 98), esp=E, pico=(pico / (np.percentile(pico, 98) + 1e-9)).clip(0, 1.5)))
    fv = env_de(le(os.path.join(VOZ, JV + ".mp3"), 1)[:, 0]); tc = env_de(sinal_sua(), .006)
    return R, fv / np.percentile(fv[:int(FALAS[12]["t1"] * HZ)], 98), tc / np.percentile(tc, 99)
def serie(a, ts): return np.interp(np.asarray(ts) * HZ, np.arange(len(a)), a, 0, 0)
def amostra(a, t): return float(serie(a, t))

def ganho_ronco(k, t):
    """volume do ronco k no tempo t (o mesmo no áudio e na luz): cheio até t1, baixinho sob a revelação, some."""
    r = RONCOS[k]; d = t - r["t0"]
    if d < 0 or d > 9.9: return 0.0
    return clamp(d / .03) * lerp(1, .16, ease_io(prog(t, r["t1"] + .02, .45))) * (1 - ease_io(prog(t, r["revela"] + .15, .75)))

def sinal_sua():
    """o motor da moto da pessoa (sintetizado): batida regular de T_PULSO até T_MUDA; depois falha, adianta e ganha um estalo metálico."""
    x = np.zeros(int((T_LIGA - T_PULSO + .6) * SR)); g = np.random.default_rng(11); t = np.arange(int(.16 * SR)) / SR; q = .05; corte = T_MUDA - T_PULSO; fim = T_LINHA + .15 - T_PULSO
    while q < fim:
        ruim = q >= corte; s = np.sin(2 * np.pi * (48 * t + 1.6 * (1 - np.exp(-t * 40)))) * np.exp(-t * 26) * .8 + som.lp(g.standard_normal(len(t)), 900) * np.exp(-t * 45) * .7
        if ruim and g.random() < .45: s = s + sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((410, 55), (1130, 80), (2380, 120))) * .35
        som.por(x, s, q, g.uniform(.35, 1.25) if ruim else .62); q += g.choice([.07, .11, .19, .27]) if ruim else .13
    return x

# ============================== garagem: parede, piso molhado e LED ==============================
BW, BH, MX, MY = 1240, 2080, 80, 80                     # fundo maior que o quadro (folga da câmera)
PISO = FY, YH = 1052, 640; D0 = 1500                         # linha do piso, horizonte e distância da parede
ESC = 2.2                                               # escala da codificação uint8 (gama 2)
LUT = ((np.arange(256) / 255.0) ** 2 * ESC).astype(F32)
def cod(x): return (np.sqrt(np.clip(x / ESC, 0, 1)) * 255 + .5).astype(np.uint8)
def dec(u): return LUT[u]

def luzes(n):
    """tubos de LED por cenário: [(grupo, pontos)], cor e tipo de parede."""
    L = lambda *p: np.array(p, float)
    if n == 0: return [(0, L((72, 360), (72, 960))), (0, L((1008, 360), (1008, 960))), (1, L((200, 232), (880, 232)))], (.055, .30, 1.0), "tijolo"
    if n == 1: return [(0, L((26, 960), (112, 330))), (1, L((-50, 960), (40, 330))), (0, L((1054, 960), (968, 330))), (1, L((1130, 960), (1040, 330))), (1, L((230, 268), (540, 120), (850, 268))), (0, L((230, 196), (540, 48), (850, 196)))], (.035, .27, 1.0), "corrugado"
    if n == 2: return [(0, L((60, 320), (170, 640), (60, 960))), (1, L((-60, 320), (50, 640), (-60, 960))), (0, L((1020, 320), (910, 640), (1020, 960))), (1, L((1140, 320), (1030, 640), (1140, 960)))], (.050, .22, 1.0), "concreto"
    if n == 3: return [(0, L((-60, 150), (1140, 150))), (1, L((-60, 215), (1140, 215))), (0, L((-60, 280), (1140, 280))), (1, L((-60, 985), (1140, 985)))], (.030, .17, .95), "porta"
    if n == 5: return [(0, L((98, 580), (98, 300), (138, 262), (942, 262), (982, 300), (982, 580))), (1, L((20, 690), (20, 130), (1060, 130), (1060, 690)))], (.045, .24, 1.0), "porta"
    t = np.linspace(0, 2 * np.pi, 90)
    return [(0, np.stack([540 + 328 * np.cos(t), 898 + 328 * np.sin(t)], 1)), (1, L((150, 190), (930, 190)))], (.035, .19, .95), "porta"

def ruido(h, w, s, seed):
    v = gf(np.random.default_rng(seed).standard_normal((h, w)).astype(F32), s, mode="wrap"); return v / (v.std() + 1e-9)
def reamostra(a): return np.asarray(Image.fromarray(a.astype(F32)).resize((BW, BH), Image.BICUBIC))

@functools.lru_cache(maxsize=2)
def fundo(n):
    """3 camadas de luz em uint8: ambiente, tubos do grupo 0 e tubos do grupo 1 (cada quadro soma com pesos); e o mapa da névoa."""
    arq = f"{TMP}/cache/fundo{n}_v{VERSAO_FUNDO}.npz"
    if os.path.exists(arq):
        z = np.load(arq); return [z["a"], z["b"], z["c"]], z["nev"].astype(F32)
    tubos, cor, tipo = luzes(n); FY, YH = (735, 420) if n == 5 else PISO;          # o galpão da fila é fundo: o piso começa mais alto
    cor = np.array(cor, F32); yy, xx = np.mgrid[0:BH, 0:BW].astype(F32); X, Y = xx - MX, yy - MY; par = Y < FY
    # relevo e cor da parede
    hp = ruido(BH, BW, 1.2, 1) * .35 + ruido(BH, BW, 7, 2) * .9; alb = .34 + .035 * ruido(BH, BW, 40, 3) + .022 * ruido(BH, BW, 5, 4)
    if tipo == "tijolo":
        fi = np.floor(Y / 46); u = (X + 60 * (fi % 2)) % 120; v = Y % 46; m = np.clip(np.minimum(np.minimum(u, 120 - u), np.minimum(v, 46 - v)) / 5, 0, 1); hp += m * 7
        tj = np.random.default_rng(9).uniform(.72, 1.2, (80, 24)); alb = alb * np.where(m > .5, tj[(fi % 80).astype(int), (np.floor((X + 60 * (fi % 2)) / 120) % 24).astype(int)], .6)
    elif tipo == "corrugado": hp += 11 * np.sin(X / 54 * 2 * np.pi) ** 3; alb *= .9
    elif tipo == "porta": v = (Y % 74) / 74; hp += 20 * np.sqrt(np.clip(1 - (2 * v - 1) ** 2, 0, 1)); alb = alb * np.where(v < .05, .4, 1.0)
    else:
        u, v = (X + 20) % 280, (Y + 40) % 330; hp += 6 * np.clip(np.minimum(np.minimum(u, 280 - u), np.minimum(v, 330 - v)) / 4, 0, 1)
        for du in (40, 240):
            for dv in (46, 284): hp -= 7 * np.exp(-(((u - du) ** 2 + (v - dv) ** 2) / 64) ** 2)
    # objetos da oficina encostados na parede: prateleira, pneus, armário de ferramentas, chaves penduradas
    im = Image.new("L", (BW, BH), 0); d = ImageDraw.Draw(im)
    def cx_(x0, y0, x1, y1, f=200): d.rounded_rectangle([x0 + MX, y0 + MY, x1 + MX, y1 + MY], 7, fill=int(f))
    if n in (0, 2, 4):
        g = np.random.default_rng(n)
        for y in (470, 640, 810):
            cx_(-80, y, 190, y + 12); x = -70
            while x < 150: w_, h_ = int(g.uniform(26, 64)), int(g.uniform(40, 110)); cx_(x, y - h_, min(x + w_, 185), y - 2, g.uniform(110, 220)); x += w_ + int(g.uniform(5, 16))
    for px, py in {0: [(985, 985), (985, 905), (985, 825)], 1: [(70, 985), (70, 905)], 3: [(985, 985), (985, 905), (70, 985)]}.get(n, []):
        d.rounded_rectangle([px + MX - 105, py + MY - 38, px + MX + 105, py + MY + 38], 34, fill=150); d.rounded_rectangle([px + MX - 105, py + MY - 8, px + MX + 105, py + MY + 8], 4, fill=60)
    if n in (1, 2, 4):
        cx_(890, 700, 1180, FY - 6, 190)
        for i in range(5): cx_(905, 716 + i * 66, 1165, 772 + i * 66, 230); cx_(970, 736 + i * 66, 1100, 746 + i * 66, 90)
    if n == 2:
        for x, l_ in ((900, 150), (945, 120), (990, 170), (1035, 110)):
            d.line([(x + MX, 400 + MY), (x + MX, 400 + l_ + MY)], fill=235, width=13); d.ellipse([x + MX - 19, 382 + MY, x + MX + 19, 420 + MY], outline=235, width=11)
    ob = np.asarray(im, F32) / 255; hp = np.where(ob > 0, 24 + 14 * ob, hp); alb = np.where(ob > 0, .10 + .22 * ob, alb); hp = gf(hp, .8)
    sombra = 1 - .55 * gf(np.roll(ob > 0, (16, 10), (0, 1)).astype(F32), 13) * (ob == 0)
    gy, gx = np.gradient(hp); nz = 1 / np.sqrt(1 + (gx * .55) ** 2 + (gy * .55) ** 2); nx, ny = -gx * .55 * nz, -gy * .55 * nz; del gx, gy, hp, xx, yy
    # piso em perspectiva: cimento com poças
    s_ = np.clip((Y - YH) / (FY - YH), .2, None); Xw, Zw = (X - 540) / s_, D0 - D0 / s_
    tex = lambda t_, e: t_[np.abs(Zw / e * 1.6).astype(int) % 512, (np.abs(Xw + 4000) / e).astype(int) % 512]
    poca = np.clip((gf(tex(ruido(512, 512, 9, 21), 2.4), (2, 5)) + .55) * 1.5, 0, 1); poca = poca * poca * (3 - 2 * poca); albp = (.20 + .03 * tex(ruido(512, 512, 1.1, 22), 1.6)) * (1 - .45 * poca)
    q = 4; Xs, Ys, Xws, Zws = X[::q, ::q], Y[::q, ::q], Xw[::q, ::q], Zw[::q, ::q]; cam = []
    for gr in (0, 1):
        E = np.zeros((3,) + Xs.shape, F32); Ep = np.zeros(Xs.shape, F32); el = Image.new("L", (BW, BH), 0); de = ImageDraw.Draw(el)
        for g_, pts in tubos:
            if g_ != gr: continue
            de.line([(x + MX, y + MY) for x, y in pts], fill=255, width=13, joint="curve")
            for x, y in (pts[0], pts[-1]): de.ellipse([x + MX - 6, y + MY - 6, x + MX + 6, y + MY + 6], fill=255)
            Lc = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; k = max(6, int(Lc[-1] / 45)); tt = np.linspace(0, Lc[-1], k); I = Lc[-1] / k * 62
            for tx, ty in zip(np.interp(tt, Lc, pts[:, 0]), np.interp(tt, Lc, pts[:, 1])):
                dx, dy, dz = tx - Xs, ty - Ys, 78.0; r3 = (dx * dx + dy * dy + dz * dz) ** 1.5 + 1; E += np.stack([dx, dy, np.full_like(dx, dz)]) / r3 * I
                h_ = FY - ty; Ep += I * max(h_, 60) / (((tx - 540 - Xws) ** 2 + h_ ** 2 + (Zws + 60) ** 2) ** 1.5 + 1) * 2.1
        sh = np.maximum(nx * reamostra(E[0]) + ny * reamostra(E[1]) + nz * reamostra(E[2]), 0) * alb * sombra; m = np.asarray(el, F32) / 255
        pared = sh[..., None] * cor * .62 + gf(m, 1.0)[..., None] * (np.array((.75, .90, 1.0), F32) * 1.9) + (gf(m, 9) * 1.25 + gf(m, 42) * .75)[..., None] * cor
        pared = (pared * np.clip(.35 + (FY - Y) / 260, .35, 1)[..., None]).astype(F32)
        ref = pared[np.clip(2 * (FY + MY) - np.arange(BH), 0, BH - 1)]; fr = np.clip(1.15 - (Y - FY) / 1150, .3, 1)
        piso = (gf(ref, (7, 2.5, 0)) * (poca * .62 * fr)[..., None] + gf(ref, (70, 16, 0)) * ((1 - .55 * poca) * .34 * fr)[..., None]) + (reamostra(Ep) * albp)[..., None] * cor * .62
        cam.append(cod(np.where(par[..., None], pared, piso))); del pared, ref, piso
    amb = np.where(par, alb * (.55 + .6 * np.maximum(-ny, 0)) * sombra * np.clip((Y + 200) / 900, .2, 1), albp * .8 * np.clip(1.3 - (Y - FY) / 900, .3, 1)); amb = cod(amb[..., None] * np.array((.030, .052, .10), F32) * 1.9)
    luz = (dec(cam[0]) + dec(cam[1])).mean(2); nev = gf(np.asarray(Image.fromarray((np.clip(gf(luz, 34) * 1.6, 0, 1) * 255).astype(np.uint8)).resize((BW // 8, BH // 8), Image.BOX), F32) / 255, 5)
    os.makedirs(f"{TMP}/cache", exist_ok=True); np.savez(arq, a=amb, b=cam[0], c=cam[1], nev=nev.astype(np.float16)); return [amb] + cam, nev

# ============================== sprites das motos e dos panos ==============================
SS, KM, GY = .6, .42, 1150                              # escala da arte, px/mm na tela e linha de apoio
YT = 470; HT = GY + 24 - YT                             # faixa do quadro onde a moto vive

@functools.lru_cache(maxsize=12)
def sprite(tipo, i):
    """3 passes RGB + (alfa, emissão) em uint8 (imagens PIL), centro da moto em mm e posição do farol."""
    m = em.pano(i, SS) if tipo == "pano" else em.moto(i, SS); P = [Image.fromarray(cod(m[k])) for k in "ABC"]
    ae = np.zeros(m["a"].shape + (3,), np.uint8); ae[..., 0] = np.clip(m["a"], 0, 1) * 255; ae[..., 1] = cod(m["em"]); P.append(Image.fromarray(ae))
    x = np.nonzero((em.moto(i, SS)["a"] if tipo == "pano" else m["a"]).max(0) > .5)[0]
    return P, em.X0 + (x[0] + x[-1]) / 2 / SS, m["farol"]

def afim(im, a, c, f, tam): return np.asarray(im.transform(tam, Image.AFFINE, (a, 0, c, 0, a, f), Image.BILINEAR))
def malha(im, a, c, f, tam, desl):
    """como afim, mas cada ponto da tela busca a textura deslocada por desl(x, y) em px: pano vivo."""
    q = 36; gx = np.arange(0, tam[0] + q, q); gy = np.arange(0, tam[1] + q, q); GX, GY_ = np.meshgrid(gx, gy)
    DX, DY = desl(GX.astype(float), GY_.astype(float)); U, V = (GX + DX) * a + c, (GY_ + DY) * a + f; d = []
    for j in range(len(gy) - 1):
        for i in range(len(gx) - 1):
            d.append(((int(gx[i]), int(gy[j]), int(gx[i + 1]), int(gy[j + 1])), (U[j, i], V[j, i], U[j + 1, i], V[j + 1, i], U[j + 1, i + 1], V[j + 1, i + 1], U[j, i + 1], V[j, i + 1])))
    return np.asarray(im.transform(tam, Image.MESH, d, Image.BILINEAR))

def moto_rgb(tipo, i, cam, pesos, kE, desl=None, varre=None, cx=540, km=KM, yt=YT):
    """(rgb premultiplicado, alfa, farol na tela) da moto i na faixa YT.., já com câmera e pesos de luz."""
    P, xc, far = sprite(tipo, i); z, ox, oy = cam; alt = GY + 24 - yt; a = SS / (km * z); sx = (cx - 540) * z + 540 + ox; sy = (GY - 900) * z + 900 + oy      # sx, sy = apoio da moto na tela
    c = (xc - em.X0) * SS - sx * a; f = em.Y1 * SS + (yt - sy) * a
    tr = (lambda im: malha(im, a, c, f, (W, alt), desl)) if desl else (lambda im: afim(im, a, c, f, (W, alt)))
    ae = tr(P[3]); al = ae[..., 0].astype(F32) / 255; kc = F32(pesos[2])
    if varre is not None: kc = (pesos[2] + 2.2 * np.exp(-((np.arange(W) - varre) / 110.0) ** 2)).astype(F32)[None, :, None]
    rgb = dec(tr(P[0])) * F32(pesos[0]) + dec(tr(P[1])) * F32(pesos[1]) + dec(tr(P[2])) * kc
    e = dec(ae[..., 1]) * F32(kE); rgb += e[..., None] * np.array((.42, .72, 1.20) if tipo == "pano" else (.85, .95, 1.1), F32) + (np.maximum(e - .7, 0) * F32(.9))[..., None]
    return rgb, al, (sx + (far[0] - xc) * km * z, sy - far[1] * km * z)

# ============================== fumaça, luz aditiva, onda ==============================
@functools.lru_cache(maxsize=1)
def nevoas(): return [np.clip(.5 + .22 * ruido(512, 512, s, sd), 0, 1).astype(F32) for s, sd in ((26, 51), (13, 52))]
def nevoa(t):
    """fumaça lenta, calculada em 1/8 e ampliada."""
    def anda(a, vx, vy):
        ux, uy = t * vx, t * vy; ix, iy = math.floor(ux), math.floor(uy); fx, fy = F32(ux - ix), F32(uy - iy); y, x = np.arange(H // 8) + iy, np.arange(W // 8) + ix; g = lambda p, q: a[np.ix_((y + p) % 512, (x + q) % 512)]
        return (g(0, 0) * (1 - fx) + g(0, 1) * fx) * (1 - fy) + (g(1, 0) * (1 - fx) + g(1, 1) * fx) * fy
    a, b = nevoas(); return np.clip((anda(a, 5, 2.5) * .6 + anda(b, -8, 1.5) * .55) * 1.5 - .25, 0, 1.2)
def amplia(a, w=W, h=H): return np.asarray(Image.fromarray(a.astype(F32)).resize((w, h), Image.BILINEAR))

@functools.lru_cache(maxsize=1)
def vinheta():
    y, x = np.mgrid[0:H, 0:W].astype(F32); return (1 - .55 * np.clip((np.hypot((x - 540) / 900, (y - 860) / 1250) - .45) / .75, 0, 1) ** 1.5)[..., None].astype(F32)

AZ = np.array((.045, .27, 1.0), F32); AZC = np.array((.10, .46, 1.0), F32); LIM = np.array((.50, 1.0, .0), F32); AMB = np.array((1.0, .46, .06), F32)
ONDA_Y, ONDA_H = 486, 140
def onda(t, fonte, cor, abre=0.0, forca=1.0, y=ONDA_Y, larg_=540, esp=None, alt=ONDA_H, agora=1.0, limao=0.0):
    """Onda neon: cada barra, do centro para fora, é o volume REAL do som de instantes atrás (10 ms por barra), com o peso do espectro
    naquela faixa; a linha fina é o espectro do quadro. Devolve (y0, rgb aditivo)."""
    hh = int(alt * 1.5) // 4 * 4; K = 2; im = Image.new("L", (W * K, 2 * hh * K), 0); d = ImageDraw.Draw(im); im2 = Image.new("L", im.size, 0); d2 = ImageDraw.Draw(im2); B = []; passo = 13; n = int((larg_ - abre) / passo) + 1; v = serie(fonte, t - np.arange(n) * .010)
    if esp is not None:
        pts = [(abre + (larg_ - abre) * j / 39, 8 + esp[j] * alt * .62 * forca * (1 - .6 * j / 39)) for j in range(40)]
        for sx in (1, -1):
            for sy in (1, -1): d.line([((540 + sx * x) * K, (hh + sy * a) * K) for x, a in pts], fill=120, width=3)
    for i in range(n):
        b = .55 + .6 * esp[min(39, int(i * 39 / n))] if esp is not None else 1.0
        a = max(3.0, min(v[i] ** 1.25 * b * (1 - (i / n) ** 2.2 * .75) * (.45 + .55 * agora) * alt * forca, 122))
        for s in ((-1, 1) if i or abre else (1,)): x = (540 + s * (abre + passo * i)) * K; d.rounded_rectangle([x - 3.2 * K, (hh - a) * K, x + 3.2 * K, (hh + a) * K], 3 * K, fill=255); B.append((x, a))
    lim = max(34, .60 * max([a for _, a in B], default=0)); cor = np.array(cor, F32)          # só a ponta das barras que passam do limiar vira limão
    if limao > .01:
        for x, a in B:
            if a > lim:
                for sy in (-1, 1): d2.rounded_rectangle([x - 3.6 * K, min((hh + sy * a) * K, (hh + sy * lim) * K), x + 3.6 * K, max((hh + sy * a) * K, (hh + sy * lim) * K)], 3 * K, fill=255)
    m = np.asarray(im.resize((W, 2 * hh), Image.BOX), F32) / 255; l = np.asarray(im2.resize((W, 2 * hh), Image.BOX), F32) / 255 * F32(limao); m = m * (1 - l); p = m.reshape(2 * hh // 4, 4, W // 4, 4).mean((1, 3)); pl = l.reshape(2 * hh // 4, 4, W // 4, 4).mean((1, 3))
    return y - hh, m[..., None] * (cor * .9 + .55) + (amplia(gf(p, 2.2), W, 2 * hh) * 1.1 + amplia(gf(p, 9), W, 2 * hh) * .8)[..., None] * cor + (l * 1.5 + amplia(gf(pl, 2.0), W, 2 * hh) * 1.2 + amplia(gf(pl, 8), W, 2 * hh) * 1.0)[..., None] * LIM

def clarao(F, x, y, r, cor, k):
    """luz redonda aditiva (farol, flash)."""
    r = int(r); x0, x1, y0, y1 = max(0, int(x - r)), min(W, int(x + r)), max(0, int(y - r)), min(H, int(y + r))
    if k <= .01 or x1 <= x0 or y1 <= y0: return
    Y, X = np.ogrid[y0:y1, x0:x1]; d = np.sqrt((X - x) ** 2 + (Y - y) ** 2) / r; F[y0:y1, x0:x1] += (np.clip(1 - d, 0, 1) ** 3 * k)[..., None].astype(F32) * np.asarray(cor, F32)
def facho(F, x, y, nev, k):
    """facho do farol para a direita, cortado pela fumaça."""
    if k <= .01 or x >= W - 2: return
    x0 = max(0, int(x)); b0, b1 = max(0, int(y - 330)), min(H, int(y + 370)); Y, X = np.ogrid[b0:b1, x0:W]; dx = X - x + 30.0
    a = np.exp(-(np.abs((Y - y) / dx + .02) / .30) ** 2.2) * np.exp(-dx / 520) * np.clip(dx / 40, 0, 1); F[b0:b1, x0:W] += (a * (.35 + .9 * nev[b0:b1, x0:W]) * k)[..., None].astype(F32) * np.array((.62, .84, 1.15), F32)

def linha_led(F, y, x0, x1, cor, k, esp=3.0, brilho=20, reflexo=0.0):
    """filete de LED horizontal com miolo claro, brilho e reflexo no piso; pontas suaves."""
    if k <= .01 or x1 - x0 < 4: return
    b = int(brilho * 3.2); a0, a1 = max(0, int(y - b)), min(H, int(y + b + (70 if reflexo else 0))); Y = np.arange(a0, a1)[:, None] - y; X = np.arange(W)[None]; px = np.clip((X - x0) / 46, 0, 1) * np.clip((x1 - X) / 46, 0, 1)
    v = np.exp(-(Y / esp) ** 2) * 1.5 + .34 * np.exp(-(Y / brilho) ** 2) + reflexo * np.exp(-((Y - 34) / 17) ** 2); miolo = np.exp(-(Y / (esp * .62)) ** 2) * .5
    F[a0:a1] += (v * px * k)[..., None].astype(F32) * np.asarray(cor, F32) + (miolo * px * k)[..., None].astype(F32)
def faiscas(F, d, sd):
    """faíscas limão no flash da revelação: saem de baixo do pano, sobem e caem."""
    if not 0 <= d < .85: return
    g = np.random.default_rng(sd); n = 64; an = g.uniform(-np.pi * .98, -np.pi * .02, n); v = g.uniform(500, 2100, n); vida = g.uniform(.30, .85, n); x0 = 540 + g.uniform(-330, 330, n); esp = g.choice([2, 3, 5], n); im = Image.new("L", (W, H), 0); D = ImageDraw.Draw(im)
    pos = lambda j, q: (x0[j] + np.cos(an[j]) * v[j] * (1 - math.exp(-2.6 * q)) / 2.6, 1090 + np.sin(an[j]) * v[j] * (1 - math.exp(-2.6 * q)) / 2.6 + 900 * q * q)
    for j in range(n):
        if d < vida[j]: D.line([pos(j, max(0, d - .032)), pos(j, d + .004)], fill=int(255 * (1 - d / vida[j]) ** .6), width=int(esp[j]))
    m = np.asarray(im, F32) / 255; p = m.reshape(H // 4, 4, W // 4, 4).mean((1, 3)); F += (m * 1.7 + amplia(gf(p, 2.2)) * 2.2)[..., None] * LIM + (m * .35)[..., None]

@functools.lru_cache(maxsize=5)
def friso(i):
    """máscara do friso de roda da moto i (fita fina no aro), já recortada pelo que passa na frente. O desenho da moto não muda."""
    arq = f"{TMP}/cache/friso{i}_{SS:.2f}.npy"
    if not os.path.exists(arq) or os.path.getmtime(arq) < os.path.getmtime(em.__file__):
        base = em.Arte; feito = []
        class ComFriso(base):
            def __init__(s, *a): super().__init__(*a); s.fr = np.zeros((s.h, s.w), F32); feito.append(s)
            def compoe(s, cx, m, *a, **k): super().compoe(cx, m, *a, **k); x0, y0, x1, y1 = cx; s.fr[y0:y1, x0:x1] *= 1 - m
            def roda(s, c, R, r, *a, **k):
                super().roda(c, R, r, *a, **k); (x0, y0, x1, y1), m = s.mascara([("disco", c, r + 3, 1), ("disco", c, r - 8, -1)]); s.fr[y0:y1, x0:x1] = np.maximum(s.fr[y0:y1, x0:x1], m)
        em.Arte = ComFriso
        try: em.MOTOS[i](SS)
        finally: em.Arte = base
        np.save(arq, (feito[0].fr * 255).astype(np.uint8))
    return Image.fromarray(np.load(arq))
def poe_friso(rgb, i, cam, k):
    """soma o friso limão na moto revelada (mesma câmera de moto_rgb)."""
    if k <= .01: return
    _, xc, _ = sprite("moto", i); z, ox, oy = cam; alt = rgb.shape[0]; a = SS / (KM * z); sx = 540 * 1.0 + ox; sy = (GY - 900) * z + 900 + oy; c = (xc - em.X0) * SS - sx * a; f = em.Y1 * SS + (YT - sy) * a
    m = afim(friso(i), a, c, f, (W, alt)).astype(F32) / 255; q = alt // 4 * 4; p = m[:q].reshape(q // 4, 4, W // 4, 4).mean((1, 3)); rgb += (m * F32(1.25 * k))[..., None] * LIM; rgb[:q] += (amplia(gf(p, 2.4), W, q) * F32(.75 * k))[..., None] * LIM

def cena(n, t, cam, luz, elem, onda_=None, nev_k=1.0, piso_v=0.0):
    """Monta a garagem n em luz linear. elem(F, nev) desenha as motos; onda_ entra atrás delas."""
    L, nv = fundo(n); z, ox, oy = cam; zb = 1 + (z - 1) * .55; a = 1 / zb; c = -(540 + ox * .5) * a + 540 + MX; f = -(900 + oy * .5) * a + 900 + MY; F = np.zeros((H, W, 3), F32)
    for im, w in zip(L, luz):
        if w > .01: F += dec(afim(Image.fromarray(im), a, c, f, (W, H))) * F32(w)
    ne = nevoa(t); nev = amplia(ne); F += amplia(nv[MY // 8:MY // 8 + H // 8, MX // 8:MX // 8 + W // 8] * ne * (luz[1] + luz[2]) * .20 * nev_k)[..., None] * AZ
    if onda_ is not None:
        y0, o = onda_[:2]; F[y0:y0 + len(o)] += o; r = uniform_filter1d(o[::-1], 15, axis=0); r0 = 2 * FY - (y0 + len(o)); h_ = min(len(r), H - r0); F[r0:r0 + h_] += r[:h_] * F32(onda_[2] if len(onda_) > 2 else .15)      # e o reflexo no piso molhado
    elem(F, nev)
    if piso_v > .02:                                    # o piso vibra: ondinhas na lâmina d'água
        y = np.arange(GY - 4, H); s = 5.5 * piso_v * np.sin(y * .42 - t * 60) * np.clip((y - GY) / 66, 0, 1) + 3 * piso_v * np.sin(y * .17 + t * 41); F[GY - 4:H] = F[np.clip((y + s).astype(int), GY - 4, H - 1)]
    return F

def poe_moto(F, rgb, al, refl=.42):
    """moto + sombra e reflexo no piso."""
    F[YT:YT + HT] = F[YT:YT + HT] * (1 - al[..., None]) + rgb; base = GY - YT; n = 330; r = uniform_filter1d(rgb[:base][::-1][:n], 9, axis=0); ra = uniform_filter1d(al[:base][::-1][:n], 9, axis=0)
    k = (np.clip(1 - np.arange(n) / n, 0, 1) ** 1.3).astype(F32)[:, None]; F[GY:GY + n] = F[GY:GY + n] * (1 - (ra * k * F32(.62))[..., None]) + r * (k * F32(refl))[..., None]

# ============================== encenação por tempo ==============================
def nivel_em(t): return max([i for i in range(5) if t >= INI[i]], default=-1)
def vivo(t, s=0.0): return .5 + .5 * math.sin(t * 1.7 + s)
def camera(t, k):
    """câmera sempre viva: deriva lenta + empurrão no ronco + tranco na revelação + tremida nos picos reais."""
    z = 1.015 + .012 * math.sin(t * .55); ox, oy = 9 * math.sin(t * .43), 6 * math.sin(t * .37 + 1)
    if k is not None:
        r = RONCOS[k]; d = t - r["revela"]; z += .045 * ease_io(prog(t, r["t0"], r["revela"] - r["t0"])) * (1 - ease(prog(d, 0, .5))) + (.05 * math.exp(-d * 5) if d >= 0 else 0) + .022 * ease_io(prog(d, .3, 4))
        p = amostra(analise()[0][k]["pico"], t - r["t0"]) * ganho_ronco(k, t); ox += 5.5 * p * math.sin(t * 97); oy += 6.5 * p * math.sin(t * 121 + 1)
        if 0 <= d < .5: q = (1 - d / .5) ** 2 * 15; ox += q * math.sin(t * 83); oy += q * math.sin(t * 109)
    return z, ox, oy
def pisca(t, t0, s=0):
    """tubos acendendo (estalo de reator)."""
    d = t - t0
    return .12 if d < 0 else 1.0 if d > .5 else (.15, 1.1, .25, .9, .4, 1.05, .8, 1.0)[int(d * 16 + s) % 8]

def desl_pano(t, forca):
    """tremor do pano: ondas rápidas que crescem para a barra."""
    def f(x, y):
        yy = np.clip((y + YT - 560) / 600, 0, 1); a = forca * (1.2 + 6.5 * yy); b = 1.3 + 1.6 * yy
        return a * np.sin(x / 47 + t * 71) * np.sin(y / 61 - t * 53) + b * np.sin(x / 130 + t * 1.6), .55 * a * np.sin(x / 39 - t * 83) + .6 * b * np.sin(x / 170 - t * 1.3)
    return f
def voo(F, i, d, cam, pesos):
    """o pano é arrancado: a traseira sai primeiro, o resto vai atrás, para cima e para trás."""
    def des(tt):
        def f(x, y):
            x0, y0 = x, y; sx, sy = x0.copy(), y0.copy()
            for _ in range(9):
                at = .13 * np.clip((sx - 60) / 960, 0, 1) + .10 * np.clip((sy - 560) / 600, 0, 1); q = np.maximum(tt - at, 0); fl = np.clip(q * 5, 0, 1) * 34
                mx = -4200 * q ** 1.75 + fl * np.sin(sy / 70 + tt * 24); my = -3400 * q ** 1.8 + fl * np.sin(sx / 90 - tt * 27); sx = sx * .35 + (x0 - mx) * .65; sy = sy * .35 + (y0 - my) * .65
            return sx - x0, sy - y0
        return f
    acr = aca = 0; n = 6
    for j in range(n): rgb, al, _ = moto_rgb("pano", i, cam, pesos, .25, des(d + j * .0045), yt=0); acr = acr + rgb / n; aca = aca + al / n
    F[:GY + 24] = F[:GY + 24] * (1 - aca[..., None]) + acr

def cena_nivel(t, k):
    r = RONCOS[k]; R = analise()[0][k]; i = NIVEIS[k]["moto"]; rel = t - r["t0"]; g = ganho_ronco(k, t); rms = amostra(R["rms"], rel) * (g > 0); pk = amostra(R["pico"], rel) * g; cam = camera(t, k); d = t - r["revela"]
    esp = R["esp"][min(len(R["esp"]) - 1, int(rel * FPS))] if 0 <= rel < 9.8 else np.zeros(40); lo, hi = float(esp[4:14].mean()), float(esp[22:36].mean())       # graves mexem num grupo de LED, agudos no outro
    amb = [1.5, 1.35, 1.2, 1.0, .8][k]; ta = [1.0, .95, .95, .9, .95][k]
    if t < r["t0"]: luz = (amb, .75 * ta * pisca(t, INI[k] + .05), .75 * ta * pisca(t, INI[k] + .14, 3))
    elif d < 0:
        ap = 1 - .72 * ease_io(prog(t, r["t1"], .35)) * (r["revela"] - r["t1"] > .5); q = ease(prog(t, r["t0"], .25)); luz = (amb * .75 * ap, ta * lerp(.75, .18 + .62 * lo * g, q) * ap, ta * lerp(.75, .18 + .62 * hi * g, q) * ap)
    else: e = math.exp(-d * 3.2); luz = (amb * 1.25, ta * (1.02 + .9 * e + .03 * math.sin(t * 9)), ta * (1.0 + .9 * e + .03 * math.sin(t * 7 + 1)))
    if k == 4 and d < 0 and int(t * 13) % 17 in (3, 5): luz = (luz[0], luz[1] * .45, luz[2])                                                                  # tubo falhando no último nível
    mL = (luz[1] + luz[2]) / 2; ond = None
    if r["t0"] - .02 <= t < r["revela"] + .22:
        li = ease(prog(t, r["t0"], .3)) * (1 - ease(prog(t, r["t1"] - 2.08, .16))); ab = 104 * mola(prog(t, r["contagem_t0"], .35)) * (1 - ease(prog(t, r["t1"], .2))); fo = (1 - ease(prog(d, 0, .2))) * ease(prog(t, r["t0"] - .02, .12)); y0, o = onda(rel, R["fino"], AZC, ab, max(.25, g) * fo, esp=esp, agora=clamp(rms, 0, 1.2), limao=li); ond = (y0, o * F32(fo))
    def elem(F, nev):
        if ond is not None: clarao(F, 540, ONDA_Y, 620, AZ, .20 * rms * g)
        if rel >= 0 and d < 0:                          # filete limão no chão: abre do centro para os lados com o volume real; cede a vez ao anel nos 2 s finais
            ab_ = 110 + 360 * clamp(rms * g, 0, 1.1); linha_led(F, 1171, 540 - ab_, 540 + ab_, LIM, (.12 + .95 * clamp(rms * g, 0, 1.1)) * li, 2.6, 13, .18)
        if d < 0:
            kE = lerp(.10 + .10 * vivo(t), .16 + 1.25 * rms * (.75 + .45 * min(pk, 1)), clamp(g * 1.2)) if rel >= 0 else .55 * ease(prog(t, INI[k] + .35, .4)) * (.75 + .25 * vivo(t, 2))
            rgb, al, far = moto_rgb("pano", i, cam, (.34 + .22 * mL, .30 + .85 * mL, .22 + .65 * mL), kE, desl_pano(t, .12 + min(1.3, pk + .25 * rms) * min(1, g * 1.5))); poe_moto(F, rgb, al); clarao(F, far[0] + 20, far[1], 380, AZC, .26 * kE)
        else:
            va = lerp(-150, 1250, ease_io(prog(max(0, d - .25) % 3.4, 0, 1.5))); e = math.exp(-d * 3); kf = .95 + .7 * rms * g + .08 * math.sin(t * 5)
            rgb, al, far = moto_rgb("moto", i, cam, (.90 + .9 * e, 1.15 + .6 * e, .95 + .5 * e), kf, varre=va); poe_friso(rgb, i, cam, ease(prog(d, .30, .5)) * (.80 + .20 * math.sin(t * 3.1) + .9 * math.exp(-max(0, d - .3) * 4))); poe_moto(F, rgb, al, .5)
            facho(F, far[0], far[1], nev, .95 * ease(prog(d, .05, .35)) * kf); clarao(F, far[0] + 6, far[1], 300, (.5, .78, 1.1), .36 * kf); clarao(F, far[0] + 6, far[1], 60, (1, 1, 1), .8 * kf)
            if d < .62: voo(F, i, d, cam, (.9, 1.2, 1.1))
            if d < .30: clarao(F, 540, 820, 1250, (.62, .82, 1.1), 1.25 * (1 - d / .30) ** 2)
            faiscas(F, d, 40 + k)
    return cena(k, t, cam, luz, elem, ond, 1.0 + .1 * k, (.9 * min(1.2, pk + .35 * rms) * g) if g > .05 else 0)

# fila das cinco motos (abertura e placar), de trás para a frente: moto, x, linha de apoio, px/mm, brilho
FILA = [(1, 282, 818, .192, .62), (0, 798, 818, .192, .62), (4, 290, 975, .222, .80), (2, 800, 975, .222, .80), (3, 540, 1163, .272, 1.0)]
ORDEM = (2, 4, 1, 3, 0)                                 # em que ordem cada uma acende
@functools.lru_cache(maxsize=2)
def fila_img(tipo):
    out = []
    for i, cx, gy, km, q in FILA:
        P, xc, far = sprite(tipo, i); w, h = int((em.X1 - em.X0) * km), int((em.Y1 - em.Y0) * km); A, B, C, ae = (np.asarray(p.resize((w, h), Image.LANCZOS)) for p in P); al = ae[..., 0].astype(F32) / 255
        e = dec(ae[..., 1])[..., None] * np.array((.75, .92, 1.15) if tipo == "moto" else (.42, .72, 1.2), F32); ap = dec(A) * F32(.22) + dec(B) * F32(.55) + dec(C) * F32(.25); ac = dec(A) * F32(.95 if tipo == "moto" else .55) + dec(B) * F32(1.2) + dec(C) + e
        out.append((ap * F32(q), ac * F32(q), al, int(cx - (xc - em.X0) * km), int(gy - em.Y1 * km), (cx + (far[0] - xc) * km, gy - far[1] * km)))
    return out
def poe_fila(F, tipo, acende, pulso):
    for j, (ap, ac, al, x0, y, far) in enumerate(fila_img(tipo)):
        k = acende[j]; h, w = al.shape; a0, a1 = max(0, -x0), min(w, W - x0); m = al[:, a0:a1, None]; rgb = ap[:, a0:a1] * F32(1 - k) + ac[:, a0:a1] * F32(k * pulso); gy = FILA[j][2]; n = 130; xs = slice(x0 + a0, x0 + a1)
        base = gy - y; kk = (np.clip(1 - np.arange(n) / n, 0, 1) ** 1.4)[:, None, None].astype(F32); F[gy:gy + n, xs] = F[gy:gy + n, xs] * (1 - m[base - n:base][::-1] * kk * F32(.6)) + uniform_filter1d(rgb[base - n:base][::-1], 7, axis=0) * kk * F32(.45)
        F[y:y + h, xs] = F[y:y + h, xs] * (1 - m) + rgb; q = k * FILA[j][4] * pulso; clarao(F, far[0], far[1], 150, AZC, .5 * q); clarao(F, far[0], far[1], 34, (1, 1, 1), .9 * q * (tipo == "moto"))

def cena_abertura(t):
    fv = analise()[1]; v = min(1.2, amostra(fv, t)); z, ox, oy = camera(t, None)
    if t >= T_FILA:
        d = t - T_FILA; ac = [clamp((d - .10 - .15 * j) / .06) for j in ORDEM]; ond = None
        return cena(5, t, (z + .03 * d, ox, oy), (1.1, .65 * pisca(t, T_FILA), .65 * pisca(t, T_FILA, 2)), lambda F, nev: poe_fila(F, "pano", ac, .8 + .35 * v), ond)
    p = math.exp(-t * 4); z += .09 * (1 - ease(prog(t, 0, .9))) + .03 * prog(t, 1, 3.5); ox += 14 * p * math.sin(t * 90); oy += 12 * p * math.sin(t * 113); pr = ease(prog(t, pw(0, N0 - 9), .5)); cam = (z, ox, oy)
    def elem(F, nev):
        kE = .28 + .55 * v * (.55 + .75 * pr); rgb, al, far = moto_rgb("pano", 3, cam, (.5, 1.0, .85), kE, desl_pano(t, .15 + .5 * p + .35 * v * pr)); poe_moto(F, rgb, al); clarao(F, far[0] + 20, far[1], 400, AZC, .3 * kE)
        if t < .95:                                     # passa uma moto na rua: vulto com rastro de farol na frente da câmera
            rgb, al, far = moto_rgb("moto", 2, (1.0, 0, 0), (1.0, 1.5, 1.4), 1.4, cx=430 + 1750 * t ** 1.12, km=.55); bl = int(30 + 110 * min(1, t * 3)); rgb, al = (uniform_filter1d(q, bl, axis=1, mode="constant") for q in (rgb, al)); poe_moto(F, rgb * F32(1.15), al * F32(.97), .5)
            x = far[0]; Y, X = np.ogrid[0:H, 0:W]; F += (np.exp(-((Y - far[1]) / 7.0) ** 2) * np.clip(1 - (x - X) / 900, 0, 1) * (X < x + 30) * 1.1)[..., None].astype(F32) * np.array((.5, .78, 1.1), F32); clarao(F, x, far[1], 520, (.55, .80, 1.1), 1.0); clarao(F, x, far[1], 110, (1, 1, 1), 1.8)
    return cena(0, t, cam, (1.5, .80 + .5 * p + .2 * v, .80 + .5 * p + .2 * v), elem, None, 1.3, .5 * p + .3 * v * pr)

def cena_sua(t):
    """fala 11: a sexta moto é a da pessoa. A onda bate regular, muda (âmbar, só aqui), vira uma linha e entra no celular."""
    d = t - T_SUA; v = amostra(analise()[2], t - T_PULSO); z, ox, oy = camera(t, None); ru = ease(prog(t, T_MUDA, .14)); li = ease_io(prog(t, T_LINHA - .10, .34)); ap = ease_io(prog(t, T_APP, .5)); on = ease(prog(t, T_LIGA, .25)); tre = ru * (1 - li)
    ox += 5 * v * tre * math.sin(t * 92); oy += 5 * v * tre * math.sin(t * 113); z += .02 * ease_io(prog(d, 0, 3)); cor = np.array([lerp(a, b, ru) for a, b in zip(AZC, AMB)]); fal = 1 - .55 * ru * (1 - on) * (.6 + .4 * (int(t * 14) % 5 in (1, 3))); y = int(round(lerp(ONDA_Y, 800, li))); ond = None
    if T_PULSO - .1 <= t < T_LINHA + .3: q = ease(prog(t, T_PULSO - .1, .2)); y0, o = onda(t - T_PULSO, analise()[2], cor, 0, q * (1 - li), y=y, alt=132); ond = (y0, o * F32(q * (1 - ease(prog(t, T_LINHA + .12, .16)))), .15 * (1 - ease(prog(t, pw(11, QD + 3 + D_) - .2, .15))))
    def elem(F, nev):
        lz = fal * (1 - .62 * ap); kE = (.35 + .75 * v) * (1 - ap * .8) * ease(prog(d, .15, .4)); rgb, al, far = moto_rgb("pano", 4, (z, ox, oy), (.50 * lz, .95 * lz, .75 * lz), kE, desl_pano(t, .15 + .9 * v * tre)); poe_moto(F, rgb, al); clarao(F, far[0] + 20, far[1], 380, [lerp(a, b, ru) for a, b in zip(AZC, AMB)], .30 * kE)
        if tre > .01: clarao(F, 540, 620, 760, AMB, .13 * tre * (.5 + v))
        if li > .3 and t < T_LIGA + .12:                # a linha corre para dentro do celular
            rec = ease_io(prog(t, T_LIGA - .22, .24)); ext = lerp(700, 200, rec); linha_led(F, y, 540 - ext, 540 + ext, cor, ease(prog(li, .3, .6)), 3.4, 20)
            for s_ in (-1, 1): clarao(F, 540 + s_ * lerp(560, 230, ease_io(prog(t, T_LINHA + .1, T_LIGA - T_LINHA - .1))), y, 90, cor * .6 + .4, 1.3)
        if on > 0: clarao(F, 540, 760, 900, AZ, (.20 + .7 * math.exp(-(t - T_LIGA) * 5)) * on)
    return cena(2, t, (z, ox, oy), (1.25 * (1 - .35 * ap), .78 * pisca(t, T_SUA) * fal * (1 - .35 * ap), .78 * pisca(t, T_SUA, 2) * fal * (1 - .35 * ap)), elem, ond, 1.2, .5 * v * tre)
def cena_prox(t):
    """fecho: a próxima moto já está coberta (mesmo quadro da abertura, o vídeo emenda no começo)."""
    d = t - T_PROX; v = min(1.1, amostra(analise()[1], t)); z, ox, oy = camera(t, None); cam = (z + .012 * d, ox, oy); kE = .30 + .70 * v
    bx = math.exp(-max(0, t - T_BAIXE) * 4) * (t >= T_BAIXE); cam = (cam[0] + .03 * ease_io(prog(t, T_BAIXE, 1.2)), ox, oy); kE += .9 * bx
    def elem(F, nev): rgb, al, far = moto_rgb("pano", 3, cam, (.5, 1.0, .85), kE, desl_pano(t, .15 + .4 * v + .5 * bx)); poe_moto(F, rgb, al); clarao(F, far[0] + 20, far[1], 400, AZC, .3 * kE)
    F = cena(0, t, cam, (1.5, (.8 + .2 * v + .6 * bx) * pisca(t, T_PROX), (.8 + .2 * v + .6 * bx) * pisca(t, T_PROX, 3)), elem, None, 1.3, .25 * v)
    y, x = np.ogrid[GY:H, 0:W]; F[GY:H] *= (1 - .62 * ease(prog(t, T_BAIXE - .1, .3)) * np.exp(-((x - 540) / 400) ** 4 - ((y - 1340) / 170) ** 4))[..., None].astype(F32); return F          # piso limpo e escuro sob os selos, sem borda
def cena_cta(t):
    d = t - T_CTA; v = min(1.1, amostra(analise()[1], t)); z, ox, oy = camera(t, None); ac = [clamp((d - .12 - .13 * j) / .07) for j in ORDEM]
    return cena(5, t, (z + .012 * d, ox, oy), (1.5, (.75 + .2 * v) * pisca(t, T_CTA), (.75 + .2 * v) * pisca(t, T_CTA, 3)), lambda F, nev: poe_fila(F, "moto", ac, .92 + .16 * v))
def cena3d(t):
    if t < INI[0]: return cena_abertura(t)
    if t < T_SUA: return cena_nivel(t, nivel_em(t))
    return cena_sua(t) if t < T_CTA else cena_cta(t) if t < T_PROX else cena_prox(t)

@functools.lru_cache(maxsize=1)
def graos(): g = np.random.default_rng(8); return [gf(g.standard_normal((H + 64, W + 64)).astype(F32), .6) * F32(.019) for _ in range(2)]
@functools.lru_cache(maxsize=1)
def curva_filme(): return em.tom(np.arange(8192) / 8191 * 6 * 1.12).astype(F32)
def filme(F, t):
    """chicote nos cortes, brilho (bloom), vinheta, curva de filme e grão."""
    for tc in CORTES:
        d = t - tc
        if -.14 < d < .17: u = (d + .14) / .14 if d < 0 else 1 - d / .17; F = np.roll(uniform_filter1d(F, int(2 + 230 * u ** 2), axis=1, mode="wrap"), int((-420 if d < 0 else 420) * u ** 2), 1) * F32(1 + .25 * u)
    p = np.maximum((F[::4, ::4] + F[2::4, 2::4]) * F32(.5) - F32(.62), 0); g = gf(p, (5, 5, 0)) * F32(.55) + gf(p, (20, 20, 0)) * F32(.45); F = (F + np.stack([amplia(g[..., c]) for c in range(3)], 2) * F32(.62)) * vinheta()
    F = curva_filme()[np.clip(F * (8191 / 6), 0, 8191).astype(np.uint16)]; s = int(t * FPS); a, c = (s * 29) % 64, (s * 41) % 64
    return Image.fromarray((np.clip(F + graos()[s % 2][a:a + H, c:c + W, None] * (F32(1.15) - F32(.6) * F), 0, 1) * 255).astype(np.uint8))

# ============================== interface (texto, opções, contagem, placar) ==============================
CAIXAS = []                                             # caixas do quadro, para conferir área e sobreposição
def reg(tipo, c, a=1.0):
    if a > .25: CAIXAS.append((tipo, c))
def txt(img, s, cx, yc, peso, tam, cor=BRANCO, a=1.0, k=1.0, dest="", anc="m", tipo="texto"):
    """texto centrado na vertical em yc (pela altura real das letras)."""
    if a <= .01: return
    tam = int(tam); b = mm.caixa_texto("H", peso, tam); mm.texto(img, s, cx, yc - ((b[1] + b[3]) / 2 + 4) * k, peso, tam, cor, a, dest, AZUL_CLARO, anc, True, k)
    w = larg(s, peso, tam) * k; x0 = cx - w / 2 if anc == "m" else cx if anc == "l" else cx - w; r = mm.caixa_texto(s, peso, tam); h = (r[3] - r[1]) * k; reg(tipo, (x0, yc - h / 2, x0 + w, yc + h / 2), a)

@functools.lru_cache(maxsize=8)
def placa(w, h, certa):
    """vidro escuro das opções; a certa vira azul cheio."""
    K = 2; im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = 26 * K
    if certa:
        g = np.linspace(0, 1, h * K)[:, None, None]; gi = Image.fromarray(np.repeat(np.array(AZUL_CLARO) * (1 - g) + np.array(AZUL_ESC) * g, w * K, 1).astype(np.uint8)).convert("RGBA"); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * K - 1, h * K - 1], r, fill=255); gi.putalpha(m); im.alpha_composite(gi)
        d.rounded_rectangle([2, 2, w * K - 3, h * K - 3], r, outline=LIMAO + (255,), width=9)
    else: d.rounded_rectangle([0, 0, w * K - 1, h * K - 1], r, fill=(6, 16, 38, 205), outline=(82, 169, 254, 150), width=4); d.line([(r, 5), (w * K - r, 5)], fill=(190, 225, 255, 90), width=3)
    return im.resize((w, h), Image.LANCZOS)
OP_X0, OP_W, OP_H, OP_Y, OP_P = 140, 800, 92, 1190, 104
def opcoes(img, t, k):
    N, r = NIVEIS[k], RONCOS[k]; d = t - r["revela"]
    if t < r["t0"] - .05 or d > 1.0: return
    pk = amostra(analise()[0][k]["pico"], t - r["t0"]) * ganho_ronco(k, t)
    for i, s in enumerate(N["ops"]):
        ti = r["t0"] + .04 + .09 * i; a = clamp((t - ti) / .10); cy = OP_Y + i * OP_P + OP_H / 2; ok = i == N["certa"] and d >= 0; dx = (1 - ease(prog(t, ti, .35))) * (44 if i % 2 else -44)
        if d >= 0: a *= (1 - ease(prog(d, .78, .2))) if ok else (1 - .72 * ease(prog(d, 0, .14))) * (1 - ease(prog(d, .55, .2)))
        if a <= .02: continue
        b = mm.cola_centro(img, placa(OP_W, OP_H, ok), W / 2 + dx, cy, a, 1 + (.035 * mola(prog(d, 0, .4)) if ok else .006 * min(1, pk))); reg("opcao", (max(90, b[0]), b[1], min(990, b[2]), b[3]), a)
        mm.disco(img, OP_X0 + 56 + dx, cy, 29, BRANCO if ok else (24, 66, 140), a); txt(img, "ABC"[i], OP_X0 + 56 + dx, cy, 700, 34, NAVY if ok else BRANCO, a, tipo="op"); txt(img, s, OP_X0 + 108 + max(0, dx), cy, 700, 46, BRANCO, a, anc="l", tipo="op")
        if ok:                                          # visto em limão (o detalhe da marca)
            v = ease(prog(d, .05, .25)); n1, n2 = min(1, v * 2), max(0, v * 2 - 1); lay = mm.novo(tam=(70, 60)); q = [(8, 30), (lerp(8, 26, n1), lerp(30, 48, n1))] + ([(lerp(26, 60, n2), lerp(48, 10, n2))] if n2 else []); ImageDraw.Draw(lay).line(q, fill=LIMAO + (255,), width=11, joint="curve"); mm.cola(img, lay, OP_X0 + OP_W - 96, cy - 30, a)

@functools.lru_cache(maxsize=120)
def anel(frac100, lim=False, r=82):
    K = 3; n = 2 * r + 40; im = Image.new("RGBA", (n * K, n * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = [n * K / 2 - r * K] * 2 + [n * K / 2 + r * K] * 2
    d.ellipse(q, fill=(4, 12, 30, 170), outline=LIMAO + (95,) if lim else (82, 169, 254, 70), width=(11 if lim else 8) * K); ar = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ar).arc(q, -90, -90 + 360 * frac100 / 100, fill=(LIMAO if lim else (200, 230, 255)) + (255,), width=(11 if lim else 8) * K)
    im, ar = (x.resize((n, n), Image.LANCZOS) for x in (im, ar)); g = Image.new("RGBA", (n, n), (LIMAO if lim else (90, 180, 255)) + (0,)); g.putalpha(ar.getchannel("A").filter(ImageFilter.GaussianBlur(11 if lim else 9)).point(lambda v: min(255, int(v * (2.6 if lim else 1.7))))); g.alpha_composite(im); g.alpha_composite(ar); return g
def contagem(img, t, k):
    """5-4-3-2-1, um por segundo, a partir de "contagem_t0"; nos 2 s finais o anel vira limão."""
    r = RONCOS[k]; N = r["contagem_de"]; u = t - r["contagem_t0"]
    if not (0 <= u < N): return
    n = N - int(u); q = u - int(u); a = clamp(u / .12) * clamp((N - u) / .10); lim = n <= 2; mm.cola_centro(img, anel(int((1 - u / N) * 100), lim), W / 2, ONDA_Y, a, 1 + (.10 if lim else .04) * (1 - ease(q / .3))); txt(img, str(n), W / 2, ONDA_Y, 800, 108, BRANCO, a, 1 + .28 * (1 - ease(q / .22)), tipo="conta")

def cabecalho(img, t, k):
    a = ease(prog(t, RONCOS[k]["t0"] - .05, .25)) * (1 - ease(prog(t, (INI[k + 1] if k < 4 else T_SUA) - .16, .12)))
    if a <= .01: return
    s = f"Nível {k + 1}"; txt(img, s, 140, 338, 700, 34, AZUL_CLARO, a, anc="l", tipo="topo"); txt(img, "· " + NIVEIS[k]["nivel"], 140 + larg(s + " ", 700, 34), 338, 600, 34, (220, 232, 250), a, anc="l", tipo="topo"); txt(img, f"{k + 1}/5", 940, 338, 700, 34, BRANCO, a, anc="r", tipo="topo")
    for i in range(5): mm.ret(img, 712 + i * 32, 333, 736 + i * 32, 343, 5, AZUL_CLARO if i <= k else (52, 74, 112), a * (1 if i != k else .65 + .35 * vivo(t * 2)))

def titulo_nivel(img, t, k):
    """antes do ronco o nível entra grande no alto; vira cabeçalho quando o som começa."""
    d = t - INI[k]; f = 1 - ease(prog(t, RONCOS[k]["t0"] - .22, .2))
    if d < .05 or f <= .01: return
    a = clamp((d - .05) / .12) * f; p = mola(prog(d, .05, .5)); tam, _ = mm.cabe(NIVEIS[k]["nivel"], 800, 128, 770, 1); txt(img, f"Nível {k + 1}", W / 2, 372 - 10 * (1 - p), 700, 46, AZUL_CLARO, a); txt(img, NIVEIS[k]["nivel"], W / 2, 474, 800, tam, BRANCO, a, (1.35 - .35 * p) * (1 + .012 * min(d, 2.4)) if d > .3 else 1.0 * (.9 + .1 * p))

def nome_moto(img, t, k):
    d = t - RONCOS[k]["revela"]; fim = (INI[k + 1] if k < 4 else T_SUA) - .10
    if d < .02 or t > fim: return
    N = NIVEIS[k]; a = clamp((d - .02) / .07) * (1 - ease(prog(t, fim - .12, .12))); tam, _ = mm.cabe(N["nome"], 800, 124, 690, 1); txt(img, N["nome"], W / 2, 428, 800, tam, BRANCO, a, (1 + (.15 if EPI else .25) * (1 - ease(prog(d, .02, .26)))) * (1 + .0065 * d), tipo="nome" if d > .3 else "entra")
    b = ease(prog(d, .55, .3)); desce = any(c in "gjpqy" for c in N["nome"]); txt(img, N["linha"], W / 2, 428 + tam * (.52 if desce else .42) + 38 + 14 * (1 - b), 600, 38, (176, 212, 255), a * b, tipo="sub")

def legenda(img, t):
    for ini, fim, ls, f in BLOCOS:
        if not (ini <= t < fim): continue
        a = clamp((t - ini) / .07) * clamp((fim - t) / .06); k = .90 + .10 * mola(clamp((t - ini) / .28)); y = 1440 if f == 12 else 1448 if f == 11 and ini > T_MUDA + .2 else 1256 if f == 13 else 1262 if len(ls) == 2 else 1298
        for j, l in enumerate(ls): txt(img, l, W / 2, y + j * TAM_LEG * 1.28, 700, TAM_LEG, BRANCO, a, k, "MinhaMoto", tipo="legenda")
        return

def volume(img, t, v):
    """volume subindo, em neon: alto-falante, três ondas que acendem em sequência e cinco barras que crescem."""
    d = t - T_VOL; a = clamp(d / .08); X0v, Y0v, w, h, q = 190, 230, 720, 400, 2; lay = Image.new("RGBA", (w * q, h * q), AZUL_CLARO + (0,)); D = ImageDraw.Draw(lay); cy = 200; OX = 60; P = lambda *c: [((x + OX) * q, y * q) for x, y in c]; k = 1 + .05 * v
    corpo = P((40, cy - 34), (82, cy - 34), (136, cy - 82), (136, cy + 82), (82, cy + 34), (40, cy + 34)); D.polygon(corpo, fill=(10, 52, 128, 255)); D.line(corpo + corpo[:2], fill=(236, 247, 255, 255), width=10 * q, joint="curve")
    for j, raio in enumerate((52, 88, 124)):                # ondas do alto-falante
        n = clamp((d - .06 - .13 * j) / .10)
        if n > 0: R = raio * (.82 + .18 * mola(prog(d, .06 + .13 * j, .35))) * k; D.arc([(200 - R) * q, (cy - R) * q, (200 + R) * q, (cy + R) * q], -46, 46, fill=(236, 247, 255, int(255 * n)), width=10 * q)
    for j in range(5):                                      # barras de volume: sobem da menor para a maior; a última é o detalhe limão
        x = 372 + j * 50; alvo = 44 + 38 * j; n = mola(prog(d, .10 + .10 * j, .38)); alt = max(16, alvo * n * (1 + .07 * v * math.sin(t * 31 + j * 1.7))); on = n > .05
        D.rounded_rectangle([x * q, (cy + 98 - alt) * q, (x + 30) * q, (cy + 98) * q], 11 * q, fill=((LIMAO if j == 4 else (236, 247, 255)) + (255,)) if on else (40, 92, 178, 255))
    lay = lay.resize((w, h), Image.LANCZOS); brilho = Image.new("RGBA", (w, h), (70, 190, 255, 0)); brilho.putalpha(lay.getchannel("A"))          # cor cheia também onde é transparente, para o brilho não escurecer
    for raio, f in ((24, 1), (24, 1), (11, 1), (5, .9)): mm.cola(img, brilho.filter(ImageFilter.GaussianBlur(raio)), X0v, Y0v, a * f)
    mm.cola(img, lay, X0v, Y0v, a); reg("volume", (285, 325, 800, 535))

def ui_abertura(img, t):
    f = 1 - ease(prog(t, T_FILA - .12, .14)); v = min(1, amostra(analise()[1], t))
    if f > .01:
        s = math.exp(-t * 3.2); k = (1 + .10 * s + .012 * t) * .96; jx = 10 * s * math.sin(t * 95) + 2.2 * v * math.sin(t * 60); txt(img, "Desafio", W / 2 + jx, 402, 800, 138, BRANCO, f, k, tipo="tit"); txt(img, "do ronco", W / 2 - jx, 532, 800, 138, AZUL_CLARO, f, k, tipo="tit")
        if TEMA: txt(img, TEMA, W / 2, 652, 700, mm.cabe(TEMA, 700, 58, 760, 1)[0], BRANCO, f, 1 + .006 * t, tipo="tit")          # o assunto do episódio já no 1º quadro
    d = t - T_FILA
    if 0 < d and t < T_VOL: a = clamp(d / .12) * clamp((T_VOL - t) / .1); txt(img, "Da moleza", W / 2, 400, 700, 60, BRANCO, a, .9 + .1 * mola(prog(d, 0, .4)), tipo="tit"); txt(img, "ao quase impossível", W / 2, 478, 700, 60, AZUL_CLARO, a, .9 + .1 * mola(prog(d, .1, .4)), tipo="tit")
    if t >= T_VOL: volume(img, t, v)

TELA_APP = "31-sistema-motor"; CEL_W = 840; CEL_K0 = .60
ITENS = [(82, 1316, 1098, 1556), (82, 1852, 1098, 2092), (82, 2119, 1098, 2360), (82, 1316, 1098, 2360)]          # Vela de ignição, Óleo do motor, Filtro de ar e a lista, em px da captura
@functools.lru_cache(maxsize=1)
def cel(): return mm.celular(mm.tela(TELA_APP), CEL_W), mm.celular(Image.new("RGB", (mm.TELA_W, mm.TELA_H), (3, 5, 10)), CEL_W)          # aceso, apagado
def ui_sua(img, t):
    d = t - T_SUA; f = 1 - ease(prog(t, T_PULSO + .12, .16))
    if d > .05 and f > .01: a = clamp((d - .05) / .1) * f; p = mola(prog(d, .05, .5)); txt(img, "Nível bônus", W / 2, 372, 700, 46, AZUL_CLARO, a); txt(img, "E a sua?", W / 2, 484, 800, 138, BRANCO, a, (.9 + .1 * p) * (1 + .012 * d))
    a = ease(prog(t, T_PULSO + .26, .2)) * (1 - ease(prog(t, T_APP - (.16 if EPI else 0), .15)))          # o título sai antes do celular subir
    if a > .01:
        s = "Nível bônus"; txt(img, s, 140, 338, 700, 34, AZUL_CLARO, a, anc="l", tipo="topo"); txt(img, "· E a sua?", 140 + larg(s + " ", 700, 34), 338, 600, 34, (220, 232, 250), a, anc="l", tipo="topo")
        for i in range(6): mm.ret(img, 752 + i * 32, 333, 776 + i * 32, 343, 5, AZUL_CLARO if i < 5 else LIMAO, a * (1 if i < 5 else .65 + .35 * vivo(t * 4)))
    if t < T_APP: return
    on, off = cel(); bd = max(8, int(CEL_W * .026)); tw = CEL_W - 2 * bd; e = ease(prog(t, T_APP, .42)); z = ease_io(prog(t, T_ZOOM, .36)); k = lerp(CEL_K0, 1.0, z) * (1 + .008 * prog(t, T_ZOOM + .36, 4)); cy = lerp(850, 1405 - on.height / 2, z) - (1 - e) * 620; L = on; yl = int((800 - 850) / CEL_K0 + on.height / 2)
    if t < T_LIGA + .22:                                # tela apagada -> a linha atravessa -> a luz abre a partir da linha
        L = off.copy(); ab = ease(prog(t, T_LIGA, .20))
        if ab > 0: h = int(ab * on.height); y0, y1 = max(0, yl - h), min(on.height, yl + h); L.paste(on.crop((0, y0, CEL_W, y1)), (0, y0))
        q = ease_io(prog(t, T_LIGA - .30, .32)); lay = Image.new("RGBA", L.size, (0, 0, 0, 0)); D = ImageDraw.Draw(lay); c = tuple(int(lerp(x, y, ab)) for x, y in zip((255, 190, 90), (170, 220, 255))); w = q * tw / 2
        if w > 3:
            for x0, x1 in ((bd, bd + w), (CEL_W - bd - w, CEL_W - bd)):
                for yy in ((yl - ab * on.height, yl + ab * on.height) if ab > 0 else (yl,)):
                    if bd < yy < on.height - bd: D.line([(x0, yy), (x1, yy)], fill=c + (int(255 * (1 - ab * .7)),), width=12)
            g = Image.new("RGBA", L.size, c + (0,)); g.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(26)).point(lambda x: min(255, int(x * 2.4)))); g.putalpha(ImageChops.multiply(g.getchannel("A"), off.getchannel("A"))); L.alpha_composite(g); L.alpha_composite(lay)
    if t >= T_ITENS[0] - .12:                           # a lista escurece de leve e só o item da palavra fica aceso, com moldura limão
        s = tw / mm.TELA_W; n = max([j for j in range(4) if t >= T_ITENS[j]], default=-1); q = clamp((t - (T_ITENS[n] if n >= 0 else T_ITENS[0] - .12)) / .10); L = L.copy(); B = lambda c, m=0: [bd + c[0] * s - m, bd + c[1] * s - m, bd + c[2] * s + m, bd + c[3] * s + m]; esc = (.0 if n == 3 else 1.0) if n >= 0 else q; esc = 1 - q if n == 3 else esc
        if esc > 0:
            v = Image.new("RGBA", L.size, (0, 0, 0, 0)); D = ImageDraw.Draw(v); D.rectangle(B((62, 1306, 1118, 2374)), fill=(6, 9, 16, int(150 * esc))); v.putalpha(v.getchannel("A").filter(ImageFilter.GaussianBlur(16))); v = Image.merge("RGBA", [Image.new("L", v.size, q_) for q_ in (6, 9, 16)] + [ImageChops.multiply(v.getchannel("A"), on.getchannel("A"))]); D = ImageDraw.Draw(v)
            if n >= 0: D.rounded_rectangle(B(ITENS[min(n, 2)]), 27, fill=(0, 0, 0, 0))
            L.alpha_composite(v)
        if n >= 0:
            m = 5 + 12 * (1 - ease(prog(t, T_ITENS[n], .22))); mo = Image.new("RGBA", L.size, LIMAO + (0,)); ImageDraw.Draw(mo).rounded_rectangle(B(ITENS[n], m), 30, outline=LIMAO + (255,), width=7); g = Image.new("RGBA", L.size, LIMAO + (0,)); g.putalpha(mo.getchannel("A").filter(ImageFilter.GaussianBlur(11)).point(lambda x: min(255, int(x * (1.1 + .4 * math.sin(t * 7)) * q)))); mo.putalpha(mo.getchannel("A").point(lambda x: int(x * q))); L.alpha_composite(g); L.alpha_composite(mo)
    bx = mm.poe_celular(img, L, W / 2, cy, clamp((t - T_APP) / .12), k, 0); reg("celular", (bx[0], max(300, bx[1]), bx[2], bx[3]))

def ui_cta(img, t):
    d = t - T_CTA; a1 = clamp((d - .03) / .1) * clamp((T_MARQUE - t) / .1); a2 = clamp((t - T_MARQUE) / .1) * clamp((T_SIGA - t) / .1); a3 = clamp((t - T_SIGA) / .1); z = lambda t0: (.86 + .14 * mola(prog(t, t0, .45))) * (1 + .008 * (t - t0))
    txt(img, "Comente quantas", W / 2, 388, 800, 82, BRANCO, a1, z(T_CTA), tipo="tit"); txt(img, "você acertou", W / 2, 486, 800, 82, AZUL_CLARO, a1, z(T_CTA), tipo="tit")
    txt(img, "Marque o amigo", W / 2, 388, 800, 76, BRANCO, a2, z(T_MARQUE), tipo="tit"); txt(img, "que jura que conhece", W / 2, 482, 800, 66, AZUL_CLARO, a2, z(T_MARQUE), tipo="tit")
    if a3 > 0: mm.cola_centro(img, mm._simbolo(190), W / 2, 372, a3, z(T_SIGA)); reg("logo", (445, 320, 635, 425)); txt(img, "Siga o MinhaMoto", W / 2, 492, 800, 80, BRANCO, a3, z(T_SIGA), "MinhaMoto", tipo="tit")
    # placar de 0 a 5
    a = ease(prog(d, .25, .3)); y = 1318 + (1 - a) * 40; txt(img, "Seu placar", W / 2, y - 82, 600, 36, (200, 222, 252), a, tipo="placar"); pos = (d * 2.6) % 10; at = int(round(pos if pos <= 5 else 10 - pos))
    for i in range(6):
        x = 190 + i * 140; on = i == at; pl = 1.14 if on else 1; pp = mola(prog(d, .25 + .06 * i, .4)); mm.disco(img, x, y, 50 * pl * pp, LIMAO if on else (70, 120, 205), a); mm.disco(img, x, y, 45 * pl * pp, AZUL_ESC if on else (8, 34, 84), a); txt(img, str(i), x, y, 800, 46, BRANCO, a, pl, tipo="placar")
SELO_K, SELO_Y, SELO_X = 1.15, 1330, (383, 681)          # +15%, no meio do piso livre; o conjunto fica centralizado, com 30 px entre os dois
@functools.lru_cache(maxsize=1)
def selos(): im = Image.open(os.path.join(mm.ASSETS, "selos-lojas.png")).convert("RGBA"); return [q.resize((round(q.width * SELO_K), round(q.height * SELO_K)), Image.LANCZOS) for q in (im.crop((14, 18, 233, 90)), im.crop((259, 18, 506, 90)))]          # arquivo oficial, sem placa: mesma altura, mesma cor
COMENTARIO = "O meu é o da "; T_DIGITA = T_PROX + .50
def ui_prox(img, t):
    """convite a comentar: a pergunta grande, a próxima moto coberta e a caixa de comentário com o cursor piscando."""
    d = t - T_PROX; f = 1 - ease(prog(t, T_BAIXE - .12, .14)); a = clamp((d - .03) / .1) * f; z = (.86 + .14 * mola(prog(d, 0, .45))) * (1 + .006 * d); txt(img, "Qual é o ronco", W / 2, 388, 800, 92, BRANCO, a, z, tipo="tit"); txt(img, "que você mais gosta?", W / 2, 486, 800, 67, AZUL_CLARO, a, z, tipo="tit")
    b = clamp((d - .14) / .12) * f; y = 1262 + 40 * (1 - ease(prog(d, .14, .35)))
    if b > 0:
        mm.cola_centro(img, placa(760, 116, False), W / 2, y, b); reg("caixa", (160, y - 58, 920, y + 58), b); mm.disco(img, 224, y, 36, (24, 66, 140), b); mm.disco(img, 224, y - 10, 12, (200, 225, 255), b); lay = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); ImageDraw.Draw(lay).pieslice([24, 66, 96, 138], 180, 360, fill=(200, 225, 255, 255)); lay = lay.resize((60, 60), Image.LANCZOS); mm.cola(img, lay, 194, y - 27, b)
        n = int(max(0, t - T_DIGITA) * 17); s = COMENTARIO[:n]; txt(img, s or "Comente aqui", 288, y, 600, 44, BRANCO if s else (140, 170, 215), b, anc="l", tipo="caixa_txt"); x = 288 + (larg(s.rstrip(), 600, 44) + (12 if s.endswith(" ") else 0) if s else -14) + 8; digita = 0 < n <= len(COMENTARIO)
        if digita or int((t - T_DIGITA) * 2.6) % 2 == 0: mm.ret(img, x, y - 30, x + 6, y + 30, 3, LIMAO, b)
        lay = Image.new("RGBA", (112, 112), (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(14, 16), (102, 56), (14, 96), (28, 56)], fill=AZUL_CLARO + (255,)); mm.cola_centro(img, lay.resize((56, 56), Image.LANCZOS), 868, y, b)
    txt(img, "Siga o MinhaMoto", W / 2, 1400, 700, 46, BRANCO, clamp((d - .22) / .12) * f, 1, "MinhaMoto", tipo="placar")
def ui_baixe(img, t):
    """fala 13: "Baixe agora o MinhaMoto" e os selos das lojas, soltos no piso escuro; cada um acende de leve quando é citado."""
    d = t - T_BAIXE; a = clamp((d - .04) / .1); z = (.86 + .14 * mola(prog(d, 0, .45))) * (1 + .006 * d); txt(img, "Baixe agora", W / 2, 388, 800, 92, BRANCO, a, z, tipo="tit"); txt(img, "o MinhaMoto", W / 2, 494, 800, 104, BRANCO, a, z, "MinhaMoto", tipo="tit")
    for i, (im, cx, t0) in enumerate(zip(selos(), SELO_X, (T_APPLE, T_GOOGLE))):
        a = ease(prog(d, .14 + .08 * i, .22)); q = ease(prog(t, t0 - .04, .16)) * (1 - .75 * ease(prog(t, t0 + .55, .4))); k = 1 + .07 * q; cy = SELO_Y + 14 * (1 - a)
        if a <= 0: continue
        if q > .02: g = Image.new("RGBA", (im.width + 120, im.height + 120), AZUL_CLARO + (0,)); m = Image.new("L", g.size, 0); ImageDraw.Draw(m).rounded_rectangle([60, 60, 59 + im.width, 59 + im.height], 12, fill=255); g.putalpha(m.filter(ImageFilter.GaussianBlur(17))); mm.cola_centro(img, g, cx, cy, a * q * .85, k)
        mm.cola_centro(img, im, cx, cy, a, k); reg("selos", (cx - im.width * k / 2, cy - im.height * k / 2, cx + im.width * k / 2, cy + im.height * k / 2), a)
    cr = credito_sons()                                     # CC BY pede crédito: pequeno, embaixo dos selos, sem falar (Léo, 25/12)
    if cr:
        tam = 22
        while larg(cr, 500, tam) > 780 and tam > 16: tam -= 1
        txt(img, cr, W / 2, 1446, 500, tam, (150, 170, 205), .8 * ease(prog(d, .3, .3)), 1, tipo="credito")

def credito_sons():
    """autores dos sons CC BY do episódio, numa linha: "Sons: A e B (freesound.org, CC BY, editados)"."""
    if not EPI: return ""
    au = list(dict.fromkeys(x[2] for x in EPI["SOM"] if x[3].upper().startswith("CC BY")))
    if not au: return ""
    return "Sons: " + (", ".join(au[:-1]) + " e " + au[-1] if len(au) > 1 else au[0]) + " (freesound.org, CC BY, editados)"

def desenha(t, com_cena=True):
    t = min(t, DUR - 1e-3); img = (filme(cena3d(t), t) if com_cena else Image.new("RGB", (W, H))).convert("RGBA"); CAIXAS.clear(); k = nivel_em(t)
    if t < INI[0]: ui_abertura(img, t)
    elif t < T_SUA: titulo_nivel(img, t, k); cabecalho(img, t, k); nome_moto(img, t, k); opcoes(img, t, k); contagem(img, t, k)
    elif t < T_CTA: ui_sua(img, t)
    elif t < T_PROX: ui_cta(img, t)
    elif t < T_BAIXE: ui_prox(img, t)
    else: ui_baixe(img, t)
    legenda(img, t); return img

# ============================== som ==============================
def audio(saida):
    n = int(DUR * SR); tt = np.arange(n) / SR; mix = np.zeros((n, 2)); v = le(os.path.join(VOZ, JV + ".mp3"), 1)[:, 0]; v = np.pad(v, (0, max(0, n - len(v))))[:n] * 10 ** (4.6 / 20)
    ev = np.sqrt(np.maximum(uniform_filter1d(v ** 2, int(.12 * SR)), 0)); fala = uniform_filter1d(np.clip(ev / (np.percentile(ev, 95) + 1e-9) * 3, 0, 1), int(.2 * SR))
    for k, r in enumerate(RONCOS):                      # roncos reais, em estéreo, com o mesmo ganho que move a luz
        x = ronco(k); i = int(r["t0"] * SR); m = min(len(x), n - i); gt = np.arange(0, m / SR + .01, .005); g = np.interp(np.arange(m) / SR, gt, [ganho_ronco(k, r["t0"] + q) for q in gt]); mix[i:i + m] += x[:m] * g[:, None]
    # trilha tensa e grave: base "suspense" do som.py + pedal grave; zero dentro dos roncos
    ten = som.lp(som.trilha(DUR, estilo="suspense", calmo=[(0, DUR)], sem_batida=[(T_SUA, T_CTA)], seed=9)[:n], 2600); ped = sum(np.sin(2 * np.pi * f * tt + p) * a for f, p, a in ((41.2, 0, .5), (61.7, 1, .28), (82.4, 2, .22), (123.5, 1.4, .09))) * (.7 + .3 * np.sin(2 * np.pi * .23 * tt)); porta = np.ones(n)
    for r in RONCOS: porta = np.where((tt >= r["t0"] - .30) & (tt < r["revela"]), np.minimum(porta, np.clip((r["t0"] - .03 - tt) / .27, 0, 1)), porta)
    mix += ((ten * .50 + np.tanh(ped * 1.6) * .19) * porta * (1 - .55 * fala) * np.clip((DUR - tt) / .9, 0, 1) * .40 + v)[:, None]; fx = np.zeros((n, 2))
    def p(x, t, db, pan=0.0): y = np.zeros(n); som.por(y, x, t, 10 ** (db / 20)); fx[:, 0] += y * (1 - max(0, pan)); fx[:, 1] += y * (1 + min(0, pan))
    # passagem de moto da abertura: trecho real de ronco com doppler e panorâmica
    x = le(os.path.join(PECAS, RONCOS[2]["arquivo"])).mean(1)[:int(2.4 * SR)]; m = int(1.5 * SR); u = np.arange(m) / SR; y = np.interp(np.cumsum(1.10 - .26 / (1 + np.exp(-(u - .38) * 9))) / SR, np.arange(len(x)) / SR, x) * np.exp(-((u - .30) / np.where(u < .30, .55, .42)) ** 2); pa = np.clip(u / .9, 0, 1); fx[:m, 0] += y * .42 * np.sqrt(1 - pa * .85); fx[:m, 1] += y * .42 * np.sqrt(.2 + .8 * pa); p(som.grave(), 0.0, -9)
    for c in CORTES: p(som.whoosh(.36, True, 5), c - .20, -8)
    p(som.whoosh(.3, False, 4), T_FILA - .12, -9); p(som.pop(), T_VOL, -7); [p(som.clique(), T_VOL + .10 + .10 * j, -13 + 2 * j) for j in range(5)]; p(sinal_sua(), T_PULSO, -7); p(som.whoosh(.36, True, 6), T_LIGA - .34, -9); p(som.acerto(), T_LIGA, -14); [p(som.pop(), q, -10) for q in T_ITENS]
    for j in range(5): p(som.clique(), T_FILA + .10 + .15 * j, -4, -.6 + .3 * j)
    nt = np.arange(int(.35 * SR)) / SR
    for k, r in enumerate(RONCOS):                      # revelação: impacto grave + pano batendo no ar
        p(som.grave(), r["revela"], -5); p(som.whoosh(.5, False, 8 + k), r["revela"], -3, -.5); p(som.lp(np.random.default_rng(k).standard_normal(len(nt)), 3200) * np.exp(-nt * 14) * np.sin(nt * 2 * np.pi * 21) ** 2 * .5, r["revela"] + .04, -4, -.4)
        for q in (.05, .17): p(som.clique(), INI[k] + q, -10)
    for q in (T_CTA + .03, T_MARQUE, T_SIGA, T_PROX + .03, T_BAIXE + .02): p(som.pop(), q, -7)
    for q in (T_APPLE, T_GOOGLE): p(som.clique(), q, -9)
    for j in range(len(COMENTARIO)): p(som.tique(), T_DIGITA + (j + 1) / 17, -17)
    for j in range(6): p(som.tique(), T_CTA + .25 + .06 * j, -12)
    for r in RONCOS: fx[(tt >= r["t0"] - .01) & (tt < r["t1"])] = 0      # dentro do ronco, só o ronco
    bruto = f"{TMP}/bruto.wav"; sf.write(bruto, (mix + fx) * .5, SR, subtype="FLOAT"); g = -14 - som._lufs(bruto)
    for _ in range(4):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bruto, "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=70:level=false,aresample={SR}", saida], check=True); e = -14 - som._lufs(saida)
        if abs(e) < .1: break
        g += e
    return saida

# ============================== conferências ==============================
TEXTOS = {"texto", "legenda", "nome", "sub", "op", "topo", "tit", "placar", "conta"}
def confere_layout(passo=.1):
    """área segura, sobreposição e linha de legenda terminando em artigo/preposição, sem renderizar a cena."""
    pr = []
    for t in np.arange(0, DUR, passo):
        desenha(float(t), False); C = list(CAIXAS); t = round(float(t), 2)
        pr += [(t, "fora", tp, tuple(int(v) for v in c)) for tp, c in C if tp not in ("celular", "entra") and mm.fora_da_area(c, tp in TEXTOS)]
        for i in range(len(C)):
            for j in range(i + 1, len(C)):
                (p, c), (q, e) = C[i], C[j]
                if (p in ("op", "opcao") and q in ("op", "opcao")) or (p, q) == ("caixa", "caixa_txt"): continue
                if c[0] < e[2] - 1 and e[0] < c[2] - 1 and c[1] < e[3] - 1 and e[1] < c[3] - 1: pr.append((t, "sobrepõe", p, q, tuple(int(v) for v in c), tuple(int(v) for v in e)))
    return pr + [("legenda", l) for *_, ls in LEG for l in ls if l[-1] not in ".!?" and l.split()[-1].lower().strip(",.!?") in mm.NAO_TERMINA]

def cinza(mp4, ss, dur, vf, h, w): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", mp4, "-t", f"{dur:.3f}", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout, np.uint8).reshape(-1, h, w).astype(F32)
def confere(mp4):
    r = lambda *c: subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, *c, "-f", "null", "-"], capture_output=True, text=True, encoding="utf8", errors="replace").stderr
    print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames,duration", "-of", "compact", mp4], capture_output=True, text=True).stdout.strip())
    print("som:", [l.strip() for l in r("-map", "0:a", "-af", "ebur128=peak=true").splitlines()[-14:] if "I:" in l or "Peak:" in l])
    print("congelado (1 s) / preto:", [l.split("] ")[-1] for l in r("-map", "0:v", "-vf", "freezedetect=n=-50dB:d=1.0,blackdetect=d=0.05:pix_th=0.08").splitlines() if "freeze_" in l or "black_start" in l] or "nenhum")
    for k, q in enumerate(RONCOS):                      # onda medida nos pixels do vídeo x volume medido no áudio do próprio MP4
        a = q["t0"] + .6; V = cinza(mp4, a, 6.3, "crop=1080:420:0:296,scale=270:105", 105, 270); b = (V > 170); e = b[:, :, :108].mean((1, 2)) + b[:, :, 162:].mean((1, 2))
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a - .4:.3f}", "-i", mp4, "-t", "6.9", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, F32); f = np.array([np.sqrt((x[int((.4 + i / 30 - .18) * SR):int((.4 + i / 30 + .02) * SR)] ** 2).mean()) for i in range(len(e))])
        lum = cinza(mp4, q["revela"] - .5, 1.0, "scale=90:160", 160, 90).mean((1, 2)); j = int(np.argmax(np.diff(lum))) + 1
        print(f"ronco {k + 1}: correlação onda x áudio {np.corrcoef(e, f)[0, 1]:.2f} (variação do volume {f.std() / f.mean():.0%}); revelação: JSON {q['revela']:.2f} s, flash no vídeo {q['revela'] - .5 + j / FPS:.2f} s")

# ============================== saída ==============================
CHAVES = sorted({round(x, 2) for x in [0, .25, .6, T_FILA - .4, T_FILA + .7, T_VOL + .7] + [q for k, r in enumerate(RONCOS) for q in (INI[k] + .6, r["t0"] + 1.2, r["t0"] + 5.6, r["revela"] + .12, r["revela"] + 1.1)] + [T_PULSO - .3, T_MUDA + .2, T_LIGA + .3, *[q + .25 for q in T_ITENS], T_CTA + .8, T_MARQUE + .8, T_SIGA + .7, T_PROX + 1.4, T_BAIXE + .7, T_GOOGLE + .4, DUR - .05]}) if EPI else [0, .25, .6, 2.3, 4.2, 5.2, 6.1, 6.6, 7.6, 9.3, 12.3, 14.6, 15.06, 15.2, 15.4, 16.0, 17.5, 20.2, 24.6, 27.2, 29.4, 32.2, 36.5, 38.9, 42.2, 46.2, 49.6, 53.0, 57.6, 60.6, 63.2, 66.9, 68.3, 69.8, 71.0, 72.6, 74.8, 77.2, 78.6]
def parte(a, b, saida):
    with mm.Video(saida, None, 16) as v:
        for i in range(a, b): v.quadro(desenha(i / FPS))
def monta(saida, a, b, procs=4, bloco=300):
    """renderiza em blocos de 10 s gravados assim que terminam (se cair, é só rodar de novo que ele continua), junta e põe o som."""
    h = hashlib.md5(b"".join(open(q, "rb").read() for q in (os.path.abspath(__file__), em.__file__, os.path.join(VOZ, JV + ".json"))) + repr((NIVEIS, LEG, TEMA) if EPI else "").encode()).hexdigest()[:8]; d = f"{TMP}/blocos_{h}"; os.makedirs(d, exist_ok=True)
    ini_f = int((T_CTA - .16) * FPS) // bloco * bloco; cs = sorted({*range(a, min(b, ini_f) + 1, bloco), *range(max(a, ini_f), b, 60), b}); arqs = [(x, y, f"{d}/b{x:05d}_{y:05d}.mp4") for x, y in zip(cs, cs[1:])]          # o fecho vai em blocos de 2 s
    fila = [q for q in arqs if not os.path.exists(q[2])]; print(len(fila), "blocos a fazer de", len(arqs), "em", d, flush=True); viva = []
    while fila or viva:
        while fila and len(viva) < procs: x, y, f = fila.pop(0); viva.append((subprocess.Popen([sys.executable, "-X", "utf8", os.path.abspath(__file__), "G1", "--parte", str(x), str(y), f[:-4] + ".tmp.mp4"]), f))
        for p, f in list(viva):
            if p.poll() is None: continue
            viva.remove((p, f))
            if p.returncode: raise SystemExit(f"bloco falhou: {f}")
            os.replace(f[:-4] + ".tmp.mp4", f); print("pronto", os.path.basename(f), flush=True)
        time.sleep(.5)
    codifica([f for *_, f in arqs], saida, a, b - a)
def codifica(arqs, saida, a, n):
    """junta as partes, põe o som e codifica uma vez só, em dois passes."""
    with open(f"{TMP}/lista.txt", "w") as f: f.write("".join(f"file '{q}'\n" for q in arqs))
    wav = audio(f"{TMP}/audio.wav"); base = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/lista.txt"]; cod_ = ["-c:v", "libx264", "-preset", "slow", "-b:v", f"{min(7000, int(85e3 * 8 / (n / FPS) - 256))}k", "-maxrate", "14000k", "-bufsize", "14000k", "-pix_fmt", "yuv420p", "-passlogfile", f"{TMP}/2p"]
    subprocess.run(base + ["-map", "0:v", *cod_, "-pass", "1", "-f", "null", "-"], check=True)          # dois passes a 7 Mbps (arquivo final abaixo de 90 MB)
    subprocess.run(base + ["-ss", str(a / FPS), "-i", wav, "-map", "0:v", "-map", "1:a", *cod_, "-pass", "2", "-c:a", "aac", "-b:a", "256k", "-t", str(n / FPS), "-movflags", "+faststart", saida], check=True)
def provas(final):
    mm.folha_quadros(final, final[:-4] + " - folha.jpg", 2); q = [0.0, RONCOS[0]["t0"] + 3.2, RONCOS[0]["revela"] + .9, RONCOS[3]["revela"] + 1.5, T_ITENS[1] + .2, T_CTA + 1.2, T_BAIXE - .5, T_GOOGLE + .4]
    mm.folha_recortes([desenha(x) for x in q], final[:-4] + " - recortes.jpg", ["abertura", "ronco", "revelação 1", "revelação 4", "app", "placar", "pergunta", "fecho"])

def main():
    A = sys.argv; os.makedirs(TMP, exist_ok=True); final = os.path.join(PECAS, NOME + ".mp4"); arg = lambda n, i=1: A[A.index(n) + i]
    if "--parte" in A: return parte(int(arg("--parte")), int(arg("--parte", 2)), arg("--parte", 3))
    if "--quadros" in A: return print(len(mm.render(None, 0, desenha, None, [float(x) for x in A[A.index("--quadros") + 1:]] or CHAVES, f"{TMP}/q")), "quadros em", f"{TMP}/q")
    if "--layout" in A: return print("\n".join(map(str, confere_layout())) or "layout ok")
    if "--audio" in A: return print(audio(f"{TMP}/audio.wav"))
    if "--clipe" in A: return monta(f"{TMP}/clipe.mp4", int(float(arg("--clipe")) * FPS), int(float(arg("--clipe", 2)) * FPS))
    if "--confere" in A: return confere(final)
    if "--provas" in A: return provas(final)
    for q in range(6): em.moto(q % 5, SS); em.pano(q % 5, SS); fundo(q); friso(q % 5)           # aquece o cache antes de abrir os processos
    pr = confere_layout(); assert not pr, pr[:10]
    monta(final, 0, int(round(DUR * FPS)), int(arg("--procs")) if "--procs" in A else 4); provas(final); confere(final); print(final)
if __name__ == "__main__": main()
