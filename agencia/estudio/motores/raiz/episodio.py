#!/usr/bin/env python3
"""Episódio 1 do "Só Motoqueiro Raiz Sabe" (R1-10): linha do tempo presa ao JSON da voz.

    python -X utf8 episodio.py quadros 1.0 17.2 ...      -> quadros-chave em _tmp/raiz
    python -X utf8 episodio.py parte k n                 -> processo k de n: blocos do vídeo (retoma do ponto em que parou)
"""
import subprocess, time
from palco import *
PECAS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pecas", "ESTILOS-MM-Leo")); NOME = "R1-10 - So Motoqueiro Raiz Sabe 01 - G1"
J = json.load(open(f"{PECAS}/voz/R1-10-G1.json", encoding="utf8")); FA, PA, PL = J["falas"], J["pausas"], J["palavras"]; FPS = 30
if len(FA) < 15:        # fala 14 ("E baixa agora...") ainda sem voz: tempos provisórios só para os quadros parados
    z = J["dur"] + .25; FA = FA + [dict(FA[13], t0=z, t1=z + 3.4)]; PL = PL + [dict(fala=14, w=x, t0=z + .3 * i, t1=z + .3 * i + .25) for i, x in enumerate("E baixa agora o MinhaMoto, na App Store ou na Play Store!".split())]; J["dur"] = z + 3.4
DUR = FA[-1]["t1"] + 1.05; NF = int(round(DUR * FPS))
def w(f, i): return [p for p in PL if p["fala"] == f][i]["t0"]
def pr(t, a, d): return min(1.0, max(0.0, (t - a) / d))
def es(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)

# início de cada trecho (começo do deslize da câmera) e passos: nome -> (início, duração, fim ou None)
SEQ = [("vinheta", -9)]; PASSOS = {"vinheta": dict(edicao=(w(0, 4) - .06, .45, None), errou=(w(0, 8) - .06, .45, None))}; ALVO = {"vinheta": [(0, 540, 430, 520), (w(0, 2), 540, 740, 560), (w(0, 3), 420, 1000, 560), (w(0, 4) - .1, 520, 960, 720), (w(0, 8), 540, 1060, 720)]}
for n in range(5):
    q, r = FA[2 * n + 1], FA[2 * n + 2]; pa = PA[n]; a = q["t0"] - .34; SEQ.append((f"p{n + 1}", a)); d = {}; b = q["t0"] + .08
    if n == 4: b = w(9, 5) - .10; d["verdade"] = (w(9, 1) - .10, .45, b)
    d["pergunta"] = (b, .50, None); [d.__setitem__(f"op{i}", (b + .40 + .20 * i, .40, None)) for i in range(3)]; u = (pa["t1"] - pa["t0"]) / 5
    for i, k in enumerate((5, 4, 3, 2, 1)): d[f"n{k}"] = (pa["t0"] + u * i, .24, pa["t0"] + u * (i + 1) - .02)
    tr_ = r["t0"]; c = "ABC".index(pa["certa"]); d["certa"] = (tr_ - .04, .32, None); PASSOS[f"p{n + 1}"] = d
    ALVO[f"p{n + 1}"] = [(a, 540, 620, 620), (b + .5, 540, 850, 640), (pa["t0"], 540, 1010, 660), (tr_ - .1, 540, YO[c], 470)]
    L = PERG[n]; it = {0: (2, 6), 1: (3, 8), 2: (4, 6), 3: (3, 6), 4: (2, 5)}[n]; tt = w(2 * n + 2, it[0]); a2 = min(tt - .52, tr_ + .78); SEQ.append((f"r{n + 1}", a2)); d = {f"c{i}": (a2 + .24 + .14 * i, .40, None) for i in range(len(L[4]))}
    d["t0"] = (tt - .08, .40, None); d["t1"] = (w(2 * n + 2, it[1]) - .10, .42, None)
    if n == 1: d["placa"] = (a2 + .42, .34, None); d["carimbo"] = (w(4, 6) - .12, .30, None)
    PASSOS[f"r{n + 1}"] = d; ALVO[f"r{n + 1}"] = [(a2, 540, 560, 560), (a2 + .55, 540, 930, 520), (tt + .9, 540, 1010, 560)]
SEQ += [("placar", FA[11]["t0"] - .36), ("isca", FA[12]["t0"] - .30), ("siga", FA[13]["t0"] - .28)]
PASSOS["placar"] = dict(nv0=(w(11, 2) - .08, .30, w(11, 6) - .1), nv1=(w(11, 6) - .08, .34, w(11, 10) - .1), nv2=(w(11, 10) - .08, .30, w(11, 15) - .1), nv3=(w(11, 14) - .06, .36, None)); PASSOS["placar"]["carta"] = (FA[11]["t0"] - .30, .5, None); R0 = CY - CH // 2
ALVO["placar"] = [(0, 540, 760, 680)] + [(w(11, i) - .1, 540, R0 + LIN[k] + 10, 560) for k, i in enumerate((2, 6, 10, 14))]
PASSOS["isca"] = {**{f"q{i}": (w(12, k) - .10, .30, None) for i, k in enumerate((0, 3, 4, 6))}, "comente": (w(12, 7) - .08, .34, None), "marque": (w(12, 11) - .08, .34, None), "errar": (w(12, 18) - .08, .34, None)}; ALVO["isca"] = [(0, 540, 640, 620), (w(12, 7) - .1, 540, 1120, 620)]
TB = w(14, 0) - .12                     # "Siga o" vira "Baixe agora o"; o nome fica
PASSOS["siga"] = dict(logo=(FA[13]["t0"] - .10, .40, None), siga=(w(13, 0) - .02, .40, TB), nome=(w(13, 2) - .10, .45, None), toda=(w(13, 4) - .08, .40, TB), baixe=(TB + .10, .45, None)); ALVO["siga"] = [(0, 540, 620, 640), (w(13, 2), 540, 900, 680)]
MOTO = {n: "classica" for n, _ in SEQ}; MOTO.update(r3=None, r5=None)      # uma moto só, do começo ao fim; some quando vira sombra no muro
TROCA = .50; SH = 66; SELOS = w(14, 0); LOJAS = (w(14, 6), w(14, 10))              # selos oficiais soltos, pé em y 1480, até o último quadro; cada um respira quando a loja é citada

def facho(nome, t):
    A = ALVO[nome]; i = max([k for k, a in enumerate(A) if a[0] <= t] or [0]); c = np.array(A[i][1:], float)
    if i: k = es((t - A[i][0]) / .9); c = np.array(A[i - 1][1:]) * (1 - k) + c * k
    return c + np.array((10 * math.sin(t * .8), 8 * math.sin(t * 1.1 + 1), 8 * math.sin(t * .9)))

# ---------- teatro de sombras: o farol projeta as silhuetas no muro ----------
TY0, TY1 = 742, 1192
def _ln(d, pts, l): d.line(pts, fill=255, width=int(l), joint="curve"); [d.ellipse((x - l / 2, y - l / 2, x + l / 2, y + l / 2), fill=255) for x, y in pts]
def frente(d, x, b, u, perna=0.0, bag=True, bra=0.0):
    """Motoqueiro de capacete, de frente, sentado na moto reta. Devolve o centro do farol."""
    P = lambda *p: [(x + a * u, b - c * u) for a, c in p]; E = lambda a, c, rx, ry: d.ellipse((x + (a - rx) * u, b - (c + ry) * u, x + (a + rx) * u, b - (c - ry) * u), fill=255)
    d.rounded_rectangle((x - .062 * u, b - .66 * u, x + .062 * u, b), .05 * u, fill=255); d.polygon(P((-.115, .42), (-.10, 1.0), (.10, 1.0), (.115, .42), (.075, .42), (.06, .70), (-.06, .70), (-.075, .42)), fill=255)
    d.polygon(P((-.17, .62), (-.20, .98), (.20, .98), (.17, .62), (.10, .40), (-.10, .40)), fill=255); E(0, .92, .125, .125)
    if bag: d.rounded_rectangle((x - .30 * u, b - 1.70 * u, x + .30 * u, b - 1.12 * u), .05 * u, fill=255)
    d.polygon(P((-.27, 1.47), (-.14, 1.56), (.14, 1.56), (.27, 1.47), (.20, .92), (-.20, .92)), fill=255); E(0, 1.71, .145, .175); d.rectangle((x - .10 * u, b - 1.62 * u, x + .10 * u, b - 1.48 * u), fill=255)
    for s in (-1, 1): _ln(d, P((s * .24, 1.43), (s * .43, 1.24), (s * .39, 1.10)), .115 * u); _ln(d, P((0, 1.04), (s * .22, 1.10), (s * .46, 1.08)), .045 * u); _ln(d, P((s * .27, 1.10), (s * .40, 1.33)), .02 * u); E(s * .43, 1.36, .085, .05)
    _ln(d, P((-.15, .90), (-.30, .72), (-.20, .36)), .135 * u); _ln(d, P((-.20, .34), (-.27, .30)), .10 * u)
    k = perna; _ln(d, P((.15, .90), (.30 + .22 * k, .72 + .10 * k), (.20 + .70 * k, .36 + .26 * k)), .13 * u); _ln(d, P((.20 + .70 * k, .35 + .26 * k), (.27 + .80 * k, .30 + .33 * k)), .10 * u); return (x, b - .92 * u)
def carro(d, x, b, u):
    P = lambda *p: [(x + a * u, b - c * u) for a, c in p]; d.rounded_rectangle((x - .90 * u, b - .92 * u, x + .90 * u, b - .20 * u), .14 * u, fill=255); d.polygon(P((-.80, .84), (-.60, 1.40), (-.50, 1.47), (.50, 1.47), (.60, 1.40), (.80, .84)), fill=255); [d.rounded_rectangle((x + s * .70 * u - .13 * u, b - .4 * u, x + s * .70 * u + .13 * u, b), .04 * u, fill=255) for s in (-1, 1)]; [d.ellipse((x + s * .98 * u - .10 * u, b - 1.0 * u, x + s * .98 * u + .10 * u, b - .86 * u), fill=255) for s in (-1, 1)]; return [(x - .64 * u, b - .64 * u), (x + .64 * u, b - .64 * u)]

def sombras(P, nome, t, ta):
    """Devolve (máscara cheia, função que soma luz) do trecho de resposta."""
    if nome not in ("r1", "r3", "r4", "r5"): return None, None
    u = t - ta - .2; im = Image.new("L", (CW_, 1920)); d = ImageDraw.Draw(im); X = lambda x: x - X0; luz_, arcos = [], []
    if nome == "r1":
        a = es((u - .35) / .8); e = es((u - .3) / 2.6); l1 = carro(d, X(268 - 12 * a), 1180, 178); l2 = carro(d, X(690 + 128 * a), 1180, 178); k = es((u - .95) / .4) * (1 - es((u - 2.7) / .4)); s_ = 128 + 66 * e
        # abre um contorno claro em volta do motoboy, para a silhueta não grudar no carro
        g = Image.new("L", im.size); f = frente(ImageDraw.Draw(g), X(486 + 4 * math.sin(t * 5)), 1120 + 62 * e, s_, k); ga = np.asarray(g, F32); halo = np.clip(gf(ga, 7) / 255 * 3.2, 0, 1); A = np.asarray(im, F32) * (1 - halo); im = Image.fromarray(np.maximum(A, ga).astype(np.uint8)); luz_ = [(p, .8, 13) for p in l1 + l2] + [(f, 2.2, 15)]
    elif nome in ("r3", "r5"):
        s_ = P.M["classica"]["sil"]; z = .80 + .035 * es(u / 4); h, w_ = int(s_.shape[0] * z), int(s_.shape[1] * z); a = Image.fromarray((s_ * 255).astype(np.uint8)).resize((w_, h), Image.BILINEAR); fx, fy = (P.M["classica"]["farol"][0] + 540) * .36 * z, (1470 - P.M["classica"]["farol"][1]) * .36 * z; ex, ey = 400 * .36 * z, (1470 - 330) * .36 * z
        if nome == "r5": a = a.transpose(Image.FLIP_LEFT_RIGHT); fx, ex = w_ - fx, w_ - ex
        x = X(540) - w_ / 2 + 10 * math.sin(t * 1.1) + (1 - es(u / .7)) * (-90 if nome == "r3" else 90); y = 1196 - h + 16 + 1.2 * math.sin(t * 70); im.paste(a, (int(x), int(y))); luz_ = [((x + fx, y + fy), 2.4 * min(1, max(0, u - .2) * 4), 17)]; sg = -1 if nome == "r3" else 1; ex0 = x + (30 if nome == "r3" else w_ - 30)
        if nome == "r3": arcos = [(ex0, y + ey, sg, (t * 1.6 + k / 3) % 1) for k in range(3)]
    else:
        for i, (x, b, s_) in enumerate(((350, 1140, 160), (730, 1140, 160), (220, 1196, 200), (860, 1196, 200), (540, 1200, 222))):
            k = es((u - .18 - .10 * i) / .35); g = Image.new("L", im.size); f = frente(ImageDraw.Draw(g), X(x), b + 40 * (1 - k) + 1.4 * math.sin(t * 38 + i), s_ * (.9 + .1 * k), bag=i % 2 == 0); ga = np.asarray(g, F32) * k; halo = np.clip(gf(ga[700:1300], 6) / 255 * 3, 0, 1) * .75; A = np.asarray(im, F32).copy(); A[700:1300] *= 1 - halo; im = Image.fromarray(np.maximum(A, ga).astype(np.uint8)); pis = .55 + .45 * (math.sin(t * 13 + i * 1.9) > -.2); luz_.append((f, 2.0 * k * pis, 14))
            if i in (2, 3): arcos += [(f[0] + (-1, 1)[i - 2] * 34, f[1] - 150, (-1, 1)[i - 2], (t * 2.1 + q / 2) % 1) for q in range(2)] if u > 1 else []
    m = np.zeros((1920, CW_), F32); m[640:1290] = gf(np.asarray(im, F32)[640:1290] / 255, 2.6)
    def soma(img, t, kk=1.0):
        for (x, y), k, r in luz_:
            if k <= 0: continue
            x, y = int(x), int(y); q = 110; a0, b0, a1, b1 = max(0, x - q), y - q, min(CW_, x + q), y + q; Y_, X_ = np.mgrid[b0:b1, a0:a1].astype(F32); R_ = np.hypot(X_ - x, Y_ - y); img[b0:b1, a0:a1] += ((1.5 * sm(r, r * .7, R_) + .5 * np.exp(-R_ / 22) + .22 * np.exp(-np.abs(Y_ - y) / 2) * np.exp(-np.abs(X_ - x) / 46)) * sm(q, q * .6, R_) * k * kk * .8)[..., None] * np.array((1, .98, .84), F32)
        for x, y, sg, f in arcos:
            x, y = int(x), int(y); R0_ = 26 + 96 * f; a0, b0, a1, b1 = max(0, x - 150), y - 130, min(CW_, x + 150), y + 130; Y_, X_ = np.mgrid[b0:b1, a0:a1].astype(F32); R_ = np.hypot(X_ - x, Y_ - y); an = np.abs(np.arctan2(Y_ - y, (X_ - x) * sg)); img[b0:b1, a0:a1] += (np.exp(-((R_ - R0_) / 3.2) ** 2) * sm(.62, .50, an) * math.sin(math.pi * f) * .55 * kk)[..., None] * lin(OFF)
    return m, soma

def anel(t, n):
    """Cronômetro: anel de tinta limão que se apaga no sentido do relógio, uma volta na pausa toda."""
    p = PA[n]; 
    if not p["t0"] - .1 <= t <= p["t1"]: return None
    k = 1 - pr(t, p["t0"], p["t1"] - p["t0"])
    def f(img, _, kk=1.0):
        q = 150; y0, x0 = YN - q, 540 - X0 - q; Y_, X_ = np.mgrid[-q:q, -q:q].astype(F32); R_ = np.hypot(X_, Y_); an = (np.arctan2(X_, -Y_) / (2 * np.pi)) % 1; b = np.clip(3.6 - np.abs(R_ - 134), 0, 1); on = (b * np.clip((k - an) * 800, 0, 1) * kk)[..., None]; z = img[y0:y0 + 2 * q, x0:x0 + 2 * q]; z[:] = z * (1 - on) + on * LIN_LIMAO * .95 + ((b * .10 * kk)[..., None] * (1 - on)) * lin(OFF)
    return f

class Filme:
    def __init__(s):
        s.P = Palco(); s.tr = {}; im = Image.open(f"{ASSETS}/selos-lojas.png").convert("RGBA"); a = np.asarray(im.getchannel("A")).max(0) > 8; v = [c for c in range(int(im.width * .3), int(im.width * .7)) if not a[c]]; c = v[len(v) // 2]
        p = [q.crop(q.getchannel("A").point(lambda z: 255 * (z > 8)).getbbox()) for q in (im.crop((0, 0, c, im.height)), im.crop((c, 0, im.width, im.height)))]; ls = [q.width * SH / q.height for q in p]; x = 540 - (sum(ls) + 24) / 2      # cada loja separada, arte original, mesma altura
        s.selos = [(p[0], ls[0], x + ls[0] / 2), (p[1], ls[1], x + ls[0] + 24 + ls[1] / 2)]
    def pega(s, n):
        if n not in s.tr:
            if len(s.tr) > 1: s.tr.pop(next(iter(s.tr)))
            s.tr[n] = CENAS[n]()
        return s.tr[n]
    def trecho(s, i, t, k=1.0, km=1.0):
        n, ta = SEQ[i]; est = dict(assina=1, num=1, titulo=1); fixo = []
        for nm, (a, d, f) in PASSOS[n].items(): v = pr(t, a, d); est[nm] = min(v, pr(f, t, .16)) if f is not None and t < f else (0 if f is not None else v)
        so, ex = sombras(s.P, n, t, ta); F, Pp, Rr = 1.0, 1.0, 1.0
        Rr *= 1 + .07 * math.sin(t * 2.3) + .03 * math.sin(t * 5.1); Pp *= 1 + .045 * math.sin(t * 1.25) + .02 * math.sin(t * 3.1)      # a luz respira: nada fica parado
        if n == "p5":                                # só os de verdade: o poste falha duas vezes e apaga; a moto acende o farol alto
            z = t - ta - .25; Pp *= 1 if z < 0 else (.25 if z < .07 else (.85 if z < .20 else (.18 if z < .27 else (.6 if z < .38 else .07)))); k2 = es((z - .40) / .55); Rr *= 1 + 1.5 * k2; F = 1 - .55 * es(z / .4) + .75 * k2
        elif n == "r5": Pp, F, Rr = Pp * .10, 2.1, Rr * 1.3
        elif so is not None: Pp, F = Pp * .60, 1.9
        if so is not None: so = so * k; F = 1 + (F - 1) * k
        if n[0] == "p" and n != "placar":
            j = int(n[1]) - 1; pa = PA[j]; c = est["certa"]; ex = anel(t, j); Pp *= 1 - .18 * es(pr(t, pa["t0"], 5)) * (1 - c)
            if c > 0:                                # as erradas apagam, a certa acende
                for q in range(3):
                    if q != "ABC".index(pa["certa"]): est[f"op{q}"] = 1 - .80 * c; fixo.append(f"op{q}")
        return s.P.cena(s.pega(n), est, dict(P=Pp, R=Rr, passa=540 + 760 * math.sin(t * .85 + .6), F=F * (.55 + .45 * k), facho=facho(n, t), k=k, km=km * (MOTO[n] is not None), fixo=fixo), t, "classica", so, ex)
    def quadro(s, f):
        """Troca de cena pela luz: o conteúdo apaga, a luz respira e o próximo acende no mesmo muro."""
        t = f / FPS; i = max(k for k, (_, a) in enumerate(SEQ) if a <= t); ta = SEQ[i][1]; u = (t - ta) / TROCA; k = km = 1.0
        if i and u < 1:
            a, b = SEQ[i - 1][0], SEQ[i][0]; ve = u < .5; k = 1 - es(2 * u) if ve else es(2 * u - 1)
            if (MOTO[a] is None) != (MOTO[b] is None): km = k
            if ve: i -= 1
        q = s.P.final(s.trecho(i, t, k, km), 1.024 + .012 * math.sin(t * .42) + .05 * (1 - es(t / 2.8)), 540 + 8 * math.sin(t * .55), 900 + 8 * math.sin(t * .47 + 1), n=f); k = es(pr(t, SELOS, .40))
        if k > 0:
            for (im, lg, cx), tl in zip(s.selos, LOJAS):
                z = 1 + .07 * es(pr(t, tl - .05, .28)) * (1 - es(pr(t, tl + .75, .5))); g = im.resize((round(lg * z), round(SH * z)), Image.LANCZOS); g = np.asarray(g, F32); x, y = int(cx - g.shape[1] / 2), int(1480 - SH / 2 - g.shape[0] / 2); c = np.s_[y:y + g.shape[0], x:x + g.shape[1]]; a = g[..., 3:] / 255 * k; q[c] = q[c] * (1 - a) + g[..., :3] * a
        return q

def quadros(ts, saida="k", col=4):
    F = Filme(); ims = []
    for t in ts: a = time.time(); im = Image.fromarray(F.quadro(int(round(t * FPS)))); im.save(f"{TMP}/{saida}_{t:06.2f}.png"); print(t, round(time.time() - a, 2), flush=True); ims.append(im.resize((540, 960), Image.LANCZOS))
    f = Image.new("RGB", (540 * min(col, len(ims)), 960 * math.ceil(len(ims) / col))); [f.paste(m, (k % col * 540, k // col * 960)) for k, m in enumerate(ims)]; f.save(f"{TMP}/{saida}.jpg", quality=90)

BL = 60
def parte(k, n):
    """Processo k de n: pega blocos de 60 quadros ainda não feitos."""
    F = None
    for b in range(0, math.ceil(NF / BL)):
        arq = f"{TMP}/bl_{OPCAO}/{b:03d}.mp4"; tr = arq + ".lock"
        if os.path.exists(arq): continue
        try: os.close(os.open(tr, os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        F = F or Filme(); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-threads", "2", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", arq + ".tmp.mp4"], stdin=subprocess.PIPE)
        for f in range(b * BL, min(NF, (b + 1) * BL)): p.stdin.write(F.quadro(f).tobytes())
        p.stdin.close(); p.wait(); os.replace(arq + ".tmp.mp4", arq); os.remove(tr); print("bloco", b, flush=True)

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "quadros": quadros([float(x) for x in sys.argv[2:]])
    elif c == "parte": parte(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "seq": [print(a, round(b, 2)) for a, b in SEQ]
