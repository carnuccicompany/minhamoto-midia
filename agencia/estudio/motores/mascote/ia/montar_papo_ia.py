"""Papo de Garagem 01 (vídeo-modelo, ~57 s): cenas de IA (Seedance) com a voz do mascote,
cortes nas pausas com punch-in, celular flutuando com as telas reais do app navegando,
legenda karaokê com pílula limão e cartão final com ícone, "Baixe agora o MinhaMoto" e selos.
Uso: python -X utf8 montar_ep2.py <saida.mp4> [trilha.wav]"""
import sys, os, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.dont_write_bytecode = True
MOT = "C:/Users/repal/estudio-mm/minhamoto-midia/agencia/estudio/motores"
sys.path.insert(0, MOT + "/estilos_mm"); sys.path.insert(0, MOT + "/mascote")
import mm, som_cena, trilha_mascote
AQ = os.path.dirname(os.path.abspath(__file__)); RAW, TMP = AQ + "/raw", AQ + "/tmp"
ASSETS = "C:/Users/repal/estudio-mm/minhamoto-midia/agencia/designer/assets"
FONTE = MOT + "/estilos_mm/fontes/poppins-latin-{}-normal.ttf"
W, H, FPS, T0 = 1080, 1920, 30, 0.30
NARR = AQ + "/voz/narr.wav"; FIM_FALA = 54.98; DUR = round(T0 + FIM_FALA + 1.6, 2)
LIMAO, BRANCO, CLARO, NAVY = (201, 240, 61), (246, 248, 252), (82, 169, 254), (5, 31, 67)
F32 = np.float32
def es(u): u = min(max(u, 0.), 1.); return u * u * (3 - 2 * u)
def eo(u): u = min(max(u, 0.), 1.); return 1 - (1 - u) ** 3
def back(u, s=1.7): u = min(max(u, 0.), 1.); u -= 1; return 1 + u * u * ((s + 1) * u + s)

# ---------------- cenas: cortes nas pausas + remapeamento de tempo onde a IA esticou a fala ----------------
INI = [0.0, 6.69, 15.08, 27.01, 34.38, 42.27, 49.24]
SEG = {  # (início no clipe, fim no clipe, velocidade): emendas nas pausas, escondidas pelo punch-in
    1: [(0, 5.85, 1), (6.23, 7.07, 1)],
    2: [(0, 7.26, 1), (7.61, 7.82, 1), (7.82, 8.80, 1.29), (8.80, 8.96, 1)],
    3: [(0, 11.93, 1)], 4: [(0, 7.37, 1)], 5: [(0, 7.89, 1)], 6: [(0, 6.97, 1)],
    7: [(0, 5.74, 1), (6.50, 7.07, 1), ("rev", 6.50, 7.07), (6.50, 7.07, 1)],
}
def base(saida):
    args = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc = []; rot = []; k = 0
    for c in range(1, 8):
        args += ["-i", f"{RAW}/s{c}.mp4"]
        for s in SEG[c]:
            if s[0] == "rev": fc.append(f"[{c-1}:v]trim={s[1]}:{s[2]},setpts=PTS-STARTPTS,reverse,fps={FPS}[p{k}]")
            else: fc.append(f"[{c-1}:v]trim={s[0]}:{s[1]},setpts=(PTS-STARTPTS)/{s[2]},fps={FPS}[p{k}]")
            rot.append(f"[p{k}]"); k += 1
    fc.append("".join(rot) + f"concat=n={k}:v=1:a=0,tpad=start_duration={T0}:start_mode=clone:stop_duration=3:stop_mode=clone,trim=duration={DUR},setsar=1[o]")
    subprocess.run(args + ["-filter_complex", ";".join(fc), "-map", "[o]", "-c:v", "libx264", "-preset", "fast", "-crf", "8", "-pix_fmt", "yuv420p", saida], check=True)

# ---------------- câmera: empurrões lentos e punch-ins nas piadas ----------------
CAM = [  # (de, até, zoom inicial, zoom final, foco y no clipe 720x1280)
    (-1, 5.85, 1.00, 1.07, 520), (5.85, 6.69, 1.16, 1.18, 470),           # "Clássico!"
    (6.69, 10.82, 1.10, 1.10, 500), (10.82, 13.95, 1.00, 1.04, 520), (13.95, 15.08, 1.15, 1.17, 470),
    (15.08, 34.38, 1.00, 1.00, 640),                                        # app: plano aberto
    (34.38, 38.84, 1.00, 1.02, 600), (38.84, 42.27, 1.10, 1.12, 500),
    (42.27, 43.70, 1.00, 1.00, 560), (43.70, 45.95, 1.17, 1.19, 470),      # "Ih, ficou bravinho?"
    (45.95, 49.24, 1.00, 1.00, 600), (49.24, 54.98, 1.00, 1.06, 560), (54.98, 99, 1.03, 1.03, 560)]
def camera(fr, tn):
    for a, b, z0, z1, fy in CAM:
        if a <= tn < b: z = z0 + (z1 - z0) * es((tn - max(a, 0)) / max(b - max(a, 0), 1e-3)); break
    im = Image.fromarray(fr)
    cw, ch = 720 / z, 1280 / z; x0 = (720 - cw) / 2; y0 = min(max(fy - ch * fy / 1280, 0), 1280 - ch)
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).filter(ImageFilter.UnsharpMask(2, 45, 2)))

# ---------------- celular flutuando com as telas reais navegando ----------------
CEL = dict(entra=17.95, sai=34.30, cx=846, cy=800, larg=452)
TW = CEL["larg"] - 2 * max(8, int(CEL["larg"] * .026)); TH = int(TW * mm.TELA_H / mm.TELA_W); KS = TW / mm.TELA_W
def _pg(nome, rol):
    if rol: im = Image.open(f"{mm.TELAS}/rolagem/{nome}.png").convert("RGB")
    else: im = mm._tela(nome).convert("RGB")
    return im.resize((TW, round(im.height * KS)), Image.LANCZOS)
CAB = round(mm.CAB_H * KS)
TELAS = [  # (nome, rolagem?, de, até, rolagem px (captura) início, fim, tempo da rolagem)
    ("03-manutencao", True, 17.95, 23.18, 0, 1830, (21.0, 22.9)),
    ("32-chegando-a-hora", False, 23.18, 25.45, 0, 0, None),
    ("15-notificacoes", False, 25.45, 27.00, 0, 0, None),
    ("06-historico", True, 27.00, 31.40, 0, 2350, (27.9, 31.2)),
    ("07-documentos", False, 31.40, 34.40, 0, 0, None)]
PG = {n: (_pg(n, r), _pg(n, False) if r else None) for n, r, *_ in TELAS}
def tela_em(i, tn):
    n, r, a, b, s0, s1, tr = TELAS[i]; pg, cab = PG[n]
    if not r: return pg.crop((0, 0, TW, TH))
    s = s0 + (s1 - s0) * es((tn - tr[0]) / (tr[1] - tr[0])); y = round(s * KS); y = min(y, pg.height - TH)
    im = pg.crop((0, y, TW, y + TH)); im.paste(cab.crop((0, 0, TW, CAB)), (0, 0)); return im
def tela(tn):
    i = max(j for j, t in enumerate(TELAS) if t[2] <= tn or j == 0); im = tela_em(i, tn)
    if i > 0:
        u = (tn - TELAS[i][2]) / .32
        if u < 1:  # navegação: a tela nova entra da direita, a anterior sai pra esquerda (como no app)
            e = eo(u); ant = tela_em(i - 1, tn); c = Image.new("RGB", (TW, TH)); dx = round(TW * e)
            c.paste(ant.crop((0, 0, TW, TH)), (-round(dx * .3), 0)); sh = Image.new("L", (TW, TH), round(90 * e)); c.paste((0, 0, 0), (0, 0), sh)
            c.paste(im, (TW - dx, 0)); return c
    return im
_sh = {}
def celular(fr, tn):
    a, b = CEL["entra"], CEL["sai"]; e = back((tn - a) / .42, 1.4) * (1 - es((tn - b) / .30))
    if tn < a or e <= .001: return fr
    lay = mm.celular(tela(tn), CEL["larg"]); s = .80 + .20 * min(e, 1.06)
    fl = 7 * math.sin(2 * math.pi * (tn - a) / 3.4); rot = 1.6 * math.sin(2 * math.pi * (tn - a) / 5.1) - 3 * (1 - min(e, 1))
    lay = lay.resize((round(lay.width * s), round(lay.height * s)), Image.BICUBIC).rotate(rot, Image.BICUBIC, expand=True)
    x0 = round(CEL["cx"] + (1 - min(e, 1)) * 140 - lay.width / 2); y0 = round(CEL["cy"] + fl - lay.height / 2)
    al = np.asarray(lay.getchannel("A"), F32) / 255
    sh = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24)); sa = np.asarray(sh, F32) / 255 * .55 * min(e, 1)
    f = fr.astype(F32)
    def mist(alfa, cor, x, y):
        hh, ww = alfa.shape; X0, Y0, X1, Y1 = max(x, 0), max(y, 0), min(x + ww, W), min(y + hh, H)
        if X0 >= X1 or Y0 >= Y1: return
        A = alfa[Y0 - y:Y1 - y, X0 - x:X1 - x, None]; C = cor if (np.isscalar(cor) or np.ndim(cor) == 1) else cor[Y0 - y:Y1 - y, X0 - x:X1 - x]
        f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - A) + C * A
    mist(sa, 0., x0 - 6, y0 + 22)
    # brilho azul atrás do celular (luz da tela na parede)
    mist(np.asarray(sh.resize((round(sh.width * 1.25), round(sh.height * 1.1))), F32) / 255 * .22 * min(e, 1), np.array([40, 110, 255], F32), x0 - round(sh.width * .125), y0 - round(sh.height * .05))
    mist(al * min(e, 1) ** .5, np.asarray(lay.convert("RGB"), F32), x0, y0)
    return np.clip(f + .5, 0, 255).astype(np.uint8)

# ---------------- legenda karaokê ----------------
# blocos com as palavras e os tempos da fala (narr.wav); "/" quebra linha; * = palavra de impacto
BLOCOS = [
    [("Ôôô,", 0.00, .32), ("*barbeiro!", .56, 1.16)],
    [("É,", 1.38, 1.64), ("você", 1.80, 2.02), ("mesmo.", 2.02, 2.42)],
    [("Trocou", 2.66, 2.96), ("o", 2.96, 3.10), ("óleo", 3.10, 3.22), "/", ("da", 3.22, 3.36), ("moto", 3.36, 3.56), ("quando?", 3.56, 3.94)],
    [("Não", 4.90, 5.04), ("lembra,", 5.04, 5.50), "/", ("né?", 5.60, 5.68), ("*Clássico!", 6.10, 6.58)],
    [("O", 6.80, 6.90), ("motor", 6.90, 7.20), ("já", 7.20, 7.40), ("tá", 7.40, 7.50), "/", ("cantando", 7.50, 8.08), ("diferente,", 8.08, 8.44)],
    [("e", 8.90, 8.94), ("você", 8.94, 9.16), ("achando", 9.16, 9.58), "/", ("que", 9.58, 9.74), ("é", 9.74, 9.80), ("ronco", 9.80, 10.08), ("*esportivo?", 10.08, 10.72)],
    [("Anota", 10.92, 11.24), ("aí!", 11.24, 11.52)],
    [("Óleo", 11.78, 12.06), ("vence", 12.06, 12.38), "/", ("por", 12.38, 12.58), ("quilômetro", 12.58, 13.20)],
    [("e", 13.20, 13.38), ("por", 13.38, 13.54), ("*tempo!", 13.54, 13.94)],
    [("O", 14.16, 14.28), ("que", 14.28, 14.36), ("chegar", 14.36, 14.56), ("primeiro.", 14.56, 14.92)],
    [("Eu?", 15.24, 15.46), ("Tô", 15.74, 15.86), ("de", 15.86, 15.98), ("boa!", 15.98, 16.32)],
    [("Uso", 16.60, 16.92), ("o", 16.92, 17.00), ("~MinhaMoto.", 17.00, 17.82)],
    [("Ó", 18.02, 18.14), ("só:", 18.14, 18.32), ("ele", 18.66, 18.74), ("mostra", 18.74, 19.02)],
    [("quanto", 19.02, 19.42), ("falta", 19.42, 19.84), "/", ("pra", 19.84, 20.04), ("próxima", 20.04, 20.42), ("troca.", 20.42, 20.90)],
    [("Sem", 21.12, 21.34), ("chute,", 21.34, 21.76), "/", ("sem", 22.04, 22.18), ("adesivo", 22.18, 22.58), ("apagado.", 22.58, 23.12)],
    [("Tá", 23.24, 23.34), ("chegando", 23.34, 23.66), ("a", 23.66, 23.76), ("hora?", 23.76, 23.96)],
    [("Ele", 24.20, 24.36), ("me", 24.36, 24.46), ("*avisa", 24.46, 24.82), ("antes", 24.82, 25.30)],
    [("do", 25.30, 25.48), ("prejuízo.", 25.48, 26.04), ("*Confia!", 26.36, 26.84)],
    [("Cada", 27.18, 27.42), ("serviço", 27.42, 27.94), "/", ("fica", 27.94, 28.12), ("guardado:", 28.12, 28.76)],
    [("data,", 28.76, 29.28), ("quilometragem", 29.44, 30.24), "/", ("e", 30.24, 30.38), ("quanto", 30.38, 30.72), ("eu", 30.72, 30.86), ("paguei.", 30.86, 31.32)],
    [("E", 31.44, 31.48), ("os", 31.48, 31.56), ("documentos", 31.56, 32.06), "/", ("da", 32.06, 32.14), ("moto?", 32.14, 32.36)],
    [("Tudo", 32.64, 32.82), ("aqui,", 32.82, 33.24), "/", ("num", 33.46, 33.58), ("lugar", 33.58, 33.88), ("só.", 33.88, 34.24)],
    [("E", 34.52, 34.60), ("sabe", 34.60, 34.78), ("quanto", 34.78, 34.98), ("custa?", 34.98, 35.44)],
    [("Menos", 35.60, 36.00), ("de", 36.00, 36.14), ("*vinte", 36.14, 36.62), ("*conto!", 36.62, 37.24)],
    [("Menos", 37.28, 37.58), ("que", 37.58, 37.68), ("um", 37.68, 37.78), ("lanche", 37.78, 38.10), "/", ("no", 38.10, 38.20), ("delivery!", 38.20, 38.56)],
    [("Você", 38.84, 39.00), ("paga", 39.00, 39.26), ("isso", 39.26, 39.48), ("fácil,", 39.48, 40.00)],
    [("e", 40.28, 40.34), ("não", 40.34, 40.42), ("paga", 40.42, 40.78), ("pra", 40.78, 40.90), ("cuidar", 40.90, 41.18), "/", ("da", 41.18, 41.28), ("moto", 41.28, 41.52), ("que", 41.52, 41.66), ("você", 41.66, 41.88), ("*ama?", 41.88, 42.16)],
    [("Tá", 42.38, 42.50), ("*moscando,", 42.50, 43.26), ("hein?", 43.32, 43.46)],
    [("Ih,", 43.74, 43.98), ("ficou", 44.20, 44.42), ("*bravinho?", 44.42, 45.22)],
    [("Quem", 46.08, 46.22), ("cuida,", 46.22, 46.80), ("*roda.", 46.98, 47.34)],
    [("Quem", 47.48, 47.64), ("enrola...", 47.64, 48.20), ("*empurra!", 48.42, 49.14)],
    [("Não", 49.34, 49.48), ("fica", 49.48, 49.68), ("de", 49.68, 49.84), ("fora,", 49.84, 50.12), ("hein!", 50.26, 50.34)],
]
TAM, MAXW, YC = 80, 840, 1392
_fc = {}
def fonte(p, t):
    k = (p, t)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONTE.format(p), t)
    return _fc[k]
def mascara(txt, tam, peso=800):
    f = fonte(peso, tam * 2); b = f.getbbox(txt); w, h = b[2] - b[0] + 8, int(tam * 2 * 1.35)
    im = Image.new("L", (w, h)); ImageDraw.Draw(im).text((4 - b[0], int(tam * 2 * 1.05)), txt, font=f, fill=255, anchor="ls")
    return im.resize((w // 2, h // 2), Image.LANCZOS)
def prepara():
    out = []
    for bl in BLOCOS:
        linhas = [[]]
        for w in bl:
            if w == "/": linhas.append([])
            else: linhas[-1].append(w)
        tam = TAM
        while True:
            esp = tam * .40; ms = [[(mascara(t.strip("*~"), tam), t, a, b) for t, a, b in ln] for ln in linhas]
            lw = [sum(m.width for m, *_ in ln) + esp * (len(ln) - 1) for ln in ms]
            if max(lw) <= MAXW or tam <= 50: break
            tam -= 2
        lh = tam * 1.18; y0 = YC - lh * len(ms) / 2; pal = []
        for i, ln in enumerate(ms):
            x = 540 - lw[i] / 2
            for m, t, a, b in ln: pal.append(dict(m=np.asarray(m, F32) / 255, x=x, y=y0 + i * lh, t=t, a=a, b=b, imp=t.startswith("*"), az=t.startswith("~"))); x += m.width + esp
        out.append(dict(p=pal, a=pal[0]["a"], b=pal[-1]["b"], tam=tam))
    for i, bl in enumerate(out): bl["fim"] = min(out[i + 1]["a"] - .02, bl["b"] + .9) if i + 1 < len(out) else bl["b"] + .25
    return out
LEG = None
def legenda(fr, tn):
    bl = next((b for b in LEG if b["a"] - .05 <= tn < b["fim"] + .14), None)
    if bl is None: return fr
    f = fr.astype(F32); sai = es((tn - bl["fim"]) / .14); ps = bl["p"]
    ativo = None
    for j, p in enumerate(ps):
        prox = ps[j + 1]["a"] if j + 1 < len(ps) else p["b"] + .25
        if p["a"] <= tn < max(prox, p["b"]): ativo = j
    # pílula limão desliza de palavra em palavra
    if ativo is not None and sai < 1:
        p = ps[ativo]; ant = ps[ativo - 1] if ativo > 0 else p; u = eo((tn - p["a"]) / .10)
        def caixa(q): m = q["m"]; return np.array([q["x"] - 13, q["y"] + m.shape[0] * .14, q["x"] + m.shape[1] + 13, q["y"] + m.shape[0] * .86])
        c = caixa(ant) + (caixa(p) - caixa(ant)) * u if ant["y"] == p["y"] else caixa(p)
        esc = .55 + .45 * back((tn - p["a"] + .03) / .16, 2.2)
        cx, cy = (c[0] + c[2]) / 2, (c[1] + c[3]) / 2; hw, hh = (c[2] - c[0]) / 2 * esc, (c[3] - c[1]) / 2 * esc
        pil = Image.new("L", (W, H)); ImageDraw.Draw(pil).rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), radius=int(hh * .55), fill=255)
        A = np.asarray(pil, F32)[..., None] / 255 * (1 - sai) * min(1, (tn - ps[0]["a"] + .05) / .08)
        f = f * (1 - A * .0)  # (sombra vem do texto)
        f = f * (1 - A) + np.array(LIMAO, F32) * A
    for j, p in enumerate(ps):
        if tn < p["a"] - .03: continue
        u = (tn - p["a"] + .03) / .16; sc = .55 + .45 * back(u, 2.2); al = min(1, u * 2.2) * (1 - sai)
        if al <= 0: continue
        m = p["m"]
        if abs(sc - 1) > .01:
            mi = Image.fromarray((m * 255).astype(np.uint8)); mi = mi.resize((max(1, round(mi.width * sc)), max(1, round(mi.height * sc))), Image.BICUBIC); m2 = np.asarray(mi, F32) / 255
        else: m2 = m
        x = round(p["x"] + (m.shape[1] - m2.shape[1]) / 2); y = round(p["y"] + (m.shape[0] - m2.shape[0]) * .6 + sai * 18)
        cor = np.array(NAVY if j == ativo else (CLARO if p["az"] else BRANCO), F32)
        hh, ww = m2.shape; X0, Y0, X1, Y1 = max(x, 0), max(y, 0), min(x + ww, W), min(y + hh, H)
        A = m2[Y0 - y:Y1 - y, X0 - x:X1 - x, None] * al
        if j != ativo:  # sombra macia pra ler em qualquer fundo
            s = Image.fromarray((m2 * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7)); S = np.asarray(s, F32)[Y0 - y:Y1 - y, X0 - x:X1 - x, None] / 255 * al * .85
            yy = min(Y1 + 4, H) - (Y0 + 4); f[Y0 + 4:Y0 + 4 + yy, X0:X1] *= (1 - S[:yy])
        f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - A) + cor * A
    return np.clip(f + .5, 0, 255).astype(np.uint8)

# ---------------- cartão final ----------------
CTA_T = 50.55
def prepara_cta():
    ic = Image.open(f"{ASSETS}/icon.png").convert("RGBA").resize((150, 150), Image.LANCZOS)
    mk = Image.new("L", (600, 600)); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 599, 599), 134, fill=255); mk = mk.resize((150, 150), Image.LANCZOS)
    ic.putalpha(Image.fromarray(np.minimum(np.asarray(ic.getchannel("A")), np.asarray(mk))))
    l1 = mascara("Baixe agora", 62, 700); l2a = mascara("o", 104, 800); l2b = mascara("MinhaMoto", 104, 800)
    sel = Image.open(f"{ASSETS}/selos-lojas.png").convert("RGBA"); k = 74 / sel.height; sel = sel.resize((round(sel.width * k), 74), Image.LANCZOS)
    al = np.asarray(sel.getchannel("A")).max(0) > 8; v = [x for x in range(int(sel.width * .3), int(sel.width * .7)) if not al[x]]; cx = v[len(v) // 2]
    s1, s2 = sel.crop((0, 0, cx, 74)), sel.crop((cx, 0, sel.width, 74))
    s1, s2 = s1.crop(s1.getbbox()), s2.crop(s2.getbbox())
    return dict(ic=ic, l1=l1, l2a=l2a, l2b=l2b, s1=s1, s2=s2)
CTA = None
def poe(f, img, x, y, alfa=1.0, cor=None):
    a = (np.asarray(img.getchannel("A") if img.mode == "RGBA" else img, F32) / 255) * alfa
    c = np.asarray(img.convert("RGB"), F32) if cor is None else np.array(cor, F32)
    hh, ww = a.shape; x, y = round(x), round(y); X0, Y0, X1, Y1 = max(x, 0), max(y, 0), min(x + ww, W), min(y + hh, H)
    if X0 >= X1 or Y0 >= Y1: return
    A = a[Y0 - y:Y1 - y, X0 - x:X1 - x, None]; C = c if np.isscalar(c) or c.ndim == 1 else c[Y0 - y:Y1 - y, X0 - x:X1 - x]
    f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - A) + C * A
def escala(img, s): return img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.BICUBIC)
GRAD = None
def cta(fr, tn):
    global GRAD
    if tn < CTA_T - .05: return fr
    c = CTA; f = fr.astype(F32); u = tn - CTA_T
    if GRAD is None:
        y = np.arange(H, dtype=F32); g = np.clip((y - 930) / 260, 0, 1) ** 1.3 * .88; GRAD = g[:, None, None]
    f = f * (1 - GRAD * es(u / .35)) + np.array([3, 12, 32], F32) * GRAD * es(u / .35)
    # ícone com brilho, quica e gira de leve
    e = back(u / .45, 1.8)
    if e > 0:
        gl = Image.new("L", (300, 300)); ImageDraw.Draw(gl).ellipse((40, 40, 260, 260), fill=255); gl = gl.filter(ImageFilter.GaussianBlur(38))
        poe(f, escala(gl, max(e, .01)), 540 - 150 * e, 1118 - 150 * e, .55 * min(1, e) * (.85 + .15 * math.sin(u * 4)), (40, 120, 255))
        ic = escala(c["ic"], max(e, .01)).rotate(-12 * (1 - min(e, 1)), Image.BICUBIC, expand=True); poe(f, ic, 540 - ic.width / 2, 1118 - ic.height / 2)
    # "Baixe agora" / "o MinhaMoto" (MinhaMoto em azul claro, traço limão por baixo)
    for img, x, y, t, cor in ((c["l1"], 540 - c["l1"].width / 2, 1196, .15, BRANCO),):
        e = back((u - t) / .35, 1.6)
        if e > 0: im = escala(img, .6 + .4 * e); poe(f, im, 540 - im.width / 2, y + (img.height - im.height) / 2 + (1 - min(e, 1)) * 20, min(1, e * 1.5), cor)
    lw = c["l2a"].width + 26 + c["l2b"].width; x0 = 540 - lw / 2; y2 = 1262
    e = back((u - .45) / .40, 1.6)
    if e > 0:
        for img, x, cor in ((c["l2a"], x0, BRANCO), (c["l2b"], x0 + c["l2a"].width + 26, CLARO)):
            im = escala(img, .6 + .4 * e); poe(f, im, x + (img.width - im.width) / 2, y2 + (img.height - im.height) / 2, min(1, e * 1.5), cor)
        # brilho que passa por cima do nome
        sx = (u - .9) / .6
        if 0 < sx < 1:
            m = np.asarray(c["l2b"], F32) / 255; xs = np.arange(m.shape[1])[None, :] / m.shape[1]
            band = np.exp(-((xs - (sx * 1.4 - .2)) / .07) ** 2); poe(f, Image.fromarray((m * band * 255).astype(np.uint8)), x0 + c["l2a"].width + 26, y2, .8, (255, 255, 255))
        tr = es((u - .85) / .35)
        if tr > 0:
            bx0 = x0 + c["l2a"].width + 26; bw = c["l2b"].width * tr; yy = y2 + c["l2b"].height * .80
            pil = Image.new("L", (W, H)); ImageDraw.Draw(pil).rounded_rectangle((bx0, yy, bx0 + bw, yy + 9), 4, fill=255); poe(f, pil, 0, 0, 1, LIMAO)
    # selos (cada um quando a loja é citada), soltos, pé em y 1488
    tA, tP = 53.54 - CTA_T, 54.48 - CTA_T; gap = 22; sw = c["s1"].width + gap + c["s2"].width; sx0 = 540 - sw / 2
    for img, x, t in ((c["s1"], sx0, tA - .1), (c["s2"], sx0 + c["s1"].width + gap, tP - .1)):
        e = back((u - t) / .38, 2.0)
        if e > 0: im = escala(img, .5 + .5 * e); poe(f, im, x + (img.width - im.width) / 2, 1488 - img.height + (img.height - im.height) / 2, min(1, e * 1.6))
    return np.clip(f + .5, 0, 255).astype(np.uint8)

# ---------------- som ----------------
FX = [("pop", CEL["entra"] - .03, .9), ("vento", 23.10, .45), ("vento", 25.37, .45), ("vento", 26.92, .45), ("vento", 31.32, .45), ("pano", CEL["sai"], .8),
      ("vento", 5.80, .35), ("vento", 13.90, .35), ("vento", 43.65, .35), ("pop", CTA_T, .8), ("metal", CTA_T + .5, 1.0), ("pop", 53.44, .55), ("pop", 54.38, .55)]
def som(saida, trilha=None):
    seco = TMP + "/som_seco.wav"; som_cena.monta(NARR, seco, DUR, T0, [(n, t + T0, g) for n, t, g in FX])
    if trilha: trilha_mascote.mixa(seco, trilha, saida, musica_db=float(os.environ.get("MUSICA_DB", "-9")))
    else: os.replace(seco, saida)

def main(saida, trilha=None):
    global LEG, CTA
    os.makedirs(TMP, exist_ok=True); bv = TMP + "/base.mp4"
    if not os.environ.get("PULA_BASE"): base(bv)
    LEG = prepara(); CTA = prepara_cta(); wav = TMP + ("/som_musica.wav" if trilha else "/som.wav"); som(wav, trilha)
    dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", bv, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", saida], stdin=subprocess.PIPE)
    so = os.environ.get("SO_QUADROS"); so = [float(x) for x in so.split(",")] if so else None
    n = round(DUR * FPS); i = 0
    for i in range(n):
        b = dec.stdout.read(720 * 1280 * 3)
        if len(b) < 720 * 1280 * 3: break
        t = i / FPS; tn = t - T0
        if so and not any(abs(tn - q) < .5 / FPS for q in so): continue
        fr = np.frombuffer(b, np.uint8).reshape(1280, 720, 3); fr = camera(fr, tn); fr = celular(fr, tn); fr = legenda(fr, tn); fr = cta(fr, tn)
        if so: Image.fromarray(fr).save(f"{TMP}/q_{tn:.2f}.png")
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.kill(); dec.wait(); print("pronto", saida, i + 1, "quadros", DUR, "s")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
