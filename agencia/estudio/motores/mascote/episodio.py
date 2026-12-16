#!/usr/bin/env python3
"""Junta roteiro + áudio + rig + cenário. A voz é parâmetro: troque o arquivo e boca, legenda e gestos se realinham sozinhos.
Uso: python -X utf8 episodio.py <roteiro> <saida.mp4> [--audio voz.wav] [--tempos t.json] [--larg 1080] [--chapado] [--trecho ini fim]
Cada bloco de quadros roda num processo próprio e fica salvo em disco; rodar de novo continua de onde parou."""
import sys, os, json, math, subprocess, hashlib, importlib, argparse, time
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import rig_motor as m, atuacao as at, boca
FPS = 30; BLOCO = 60; TMP = m.RIG + "/blocos"; LIMAO, BRANCO, AZUL_CLARO = (201, 240, 61), (244, 247, 252), (82, 169, 254)
ASSETS = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "designer", "assets"))
def realinha(ep, ref, novo):
    """Leva todos os gestos do tempo da voz de referência para o tempo da voz nova, palavra a palavra."""
    if len(ref) != len(novo) or max(abs(a[1] - b[1]) + abs(a[2] - b[2]) for a, b in zip(ref, novo)) < .03: return ep
    X, Y = [], []
    for (_, a, b), (_, c, d) in zip(ref, novo):
        for x, y in ((a, c), (b, d)):
            if not X or x > X[-1] + .02: X.append(x); Y.append(max(y, Y[-1] + .015 if Y else y))
    f = lambda t: float(np.interp(t, X, Y)) if X[0] <= t <= X[-1] else (Y[0] + t - X[0] if t < X[0] else Y[-1] + t - X[-1]); e = dict(ep); e["gestos"] = {k: [(f(c), v, max(.10, min(f(c) - f(c - d), d * 1.5))) for c, v, d in ks] for k, ks in ep["gestos"].items()}
    for k in ("respira", "risos"): e[k] = [(f(a), b) for a, b in ep[k]]
    e["piscadas"] = [(f(p[0]), *p[1:]) for p in ep["piscadas"]]; e["dur"] = Y[-1] + ep["dur"] - X[-1]; return e
def prepara(nome, audio=None, tempos=None):
    r = importlib.import_module(nome); audio = audio or r.AUDIO; pal = [w.strip("*~.,?!") for b in r.LEGENDA for l in b for w in l.split()]
    if audio == r.AUDIO: tempos = tempos or r.TEMPOS
    if not tempos:
        tempos = f"{m.RIG}/tempos-{hashlib.md5(open(audio, 'rb').read()).hexdigest()[:10]}.json"
        if not os.path.exists(tempos): json.dump(boca.transcreve(audio, pal), open(tempos, "w", encoding="utf8"), ensure_ascii=False)
    ts = json.load(open(tempos, encoding="utf8")); assert len(ts) == len(pal), f"legenda tem {len(pal)} palavras e o JSON tem {len(ts)}"
    ref = boca.alinha(json.load(open(r.TEMPOS, encoding="utf8")), boca.le(r.AUDIO), r.EP["dur"])[1]; dur = len(boca.le(audio)) / boca.SR + 2; novo = boca.alinha(ts, boca.le(audio), dur)[1]; ep = realinha(r.EP, ref, novo) if audio != r.AUDIO else r.EP; P, fala = at.atua(ep, audio, ts); return r, ep, P, fala, audio
def legendas(r, ep, pals, larg):
    """Blocos definidos à mão; cada palavra entra quando é dita, no lugar certo da linha. Devolve função que carimba um quadro."""
    import quadros as q
    k = larg / 1080; tam = 66 * k; esp = .25 * tam; bl = []; i = 0; t0 = ep["t0"]
    for b in r.LEGENDA:
        ps = []; y0 = (1400 if len(b) == 2 else 1440) * k
        for j, l in enumerate(b):
            mk_ = lambda tt: [(q.escrita(w.replace("*", "").replace("~", ""), 800, tt), LIMAO if "*" in w else AZUL_CLARO if "~" in w else BRANCO) for w in l.split()]; ms = mk_(tam); e_ = esp; W = sum(a.width for a, _ in ms) + esp * (len(ms) - 1)
            if W > 800 * k: tt = tam * 800 * k / W * .985; ms = mk_(tt); e_ = .25 * tt; W = sum(a.width for a, _ in ms) + e_ * (len(ms) - 1)   # linha longa sem quebra: encolhe só ela, nunca deixa palavra sozinha
            x = larg / 2 - W / 2; assert W <= 800 * k, (l, W / k)
            for a, c in ms: ps.append([x, y0 + 80 * k * j - tam * 1.1, np.asarray(a, np.float32) / 255, np.array(c, np.float32), pals[i][1] + t0]); x += a.width + e_; i += 1
        bl.append(ps)
    ocu = set(getattr(r, "OCULTOS", ())); ini = [b[0][4] for b in bl]; fimv = [min(ini[n + 1] - .15, pals[sum(len(x) for x in bl[:n + 1]) - 1][2] + t0 + .95) if n + 1 < len(bl) else ep["dur"] + 1 for n in range(len(bl))]
    def carimba(im, t):
        h, w = im.shape[:2]; y0, y1 = int(1310 * k), int(1540 * k); f = im[y0:y1].astype(np.float32); masc = np.zeros(f.shape[:2], np.float32); cor = []
        for nb_, (b, a, z) in enumerate(zip(bl, ini, fimv)):
            if nb_ not in ocu and a - .08 <= t <= z + .09:
                sai = np.clip((z + .09 - t) / .09, 0, 1)
                for x, y, mk, c, tw in b:
                    e = np.clip((t - tw + .05) / .13, 0, 1); e = 1 - (1 - e) ** 3
                    if e <= 0: continue
                    yy = y + (1 - e) * 13 * k - y0; xi, yi = int(round(x)), int(math.floor(yy)); fr = yy - yi; a_ = np.zeros((mk.shape[0] + 1, mk.shape[1]), np.float32); a_[:-1] += mk * (1 - fr); a_[1:] += mk * fr; a_ *= e * sai; s = np.s_[yi:yi + a_.shape[0], xi:xi + a_.shape[1]]; masc[s] = np.maximum(masc[s], a_); cor.append((s, a_, c))
        if cor:
            from scipy.ndimage import gaussian_filter
            so = np.clip(gaussian_filter(np.roll(masc, int(5 * k), 0), 11 * k) * 1.6, 0, 1)[..., None] * .55; f = f * (1 - so) + np.array([1, 5, 14]) * so
            for s, a_, c in cor: f[s] = f[s] * (1 - a_[..., None]) + c * a_[..., None]
            im[y0:y1] = np.clip(f + .5, 0, 255).astype(np.uint8)
        return cta(im, t) if cta else im
    cta = chamada(r, larg); return carimba
def chamada(r, larg):
    """Fechamento: só a frase do CTA e os selos oficiais das lojas, pequenos, soltos no escuro, até o último quadro; cada selo respira quando a loja é citada."""
    c = getattr(r, "CTA", None)
    if not c: return None
    import quadros as q
    k = larg / 1080; tam = 62 * k; esp = .25 * tam; ms = [(np.asarray(q.escrita(w.replace("~", ""), 800, tam), np.float32) / 255, np.array(AZUL_CLARO if "~" in w else BRANCO, np.float32)) for w in c["texto"].split()]
    W = sum(a.shape[1] for a, _ in ms) + esp * (len(ms) - 1); assert W <= 800 * k; x = larg / 2 - W / 2; pal = []
    for a, cor in ms: pal.append((int(round(x)), a, cor)); x += a.shape[1] + esp
    yt = int(c["y_texto"] * k - tam * 1.1); im = Image.open(f"{ASSETS}/selos-lojas.png").convert("RGBA"); al = np.asarray(im.getchannel("A")).max(0) > 8; v = [x for x in range(int(im.width * .3), int(im.width * .7)) if not al[x]]; cx = v[len(v) // 2]
    SH = c["altura_selo"] * k; ps = [p.crop(p.getchannel("A").point(lambda z: 255 * (z > 8)).getbbox()) for p in (im.crop((0, 0, cx, im.height)), im.crop((cx, 0, im.width, im.height)))]; ls = [p.width * SH / p.height for p in ps]; x0 = larg / 2 - (sum(ls) + 24 * k) / 2
    selos = [(ps[0], ls[0], x0 + ls[0] / 2, c["lojas"][0]), (ps[1], ls[1], x0 + ls[0] + 24 * k + ls[1] / 2, c["lojas"][1])]; pe = c["pe_selo"] * k
    def es(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
    def poe(im, a, cor, x, y, al_):
        h, w = a.shape[:2]; s = np.s_[y:y + h, x:x + w]; f = im[s].astype(np.float32); aa = a[..., None] * al_; im[s] = np.clip(f * (1 - aa) + cor * aa + .5, 0, 255).astype(np.uint8)
    def f(im, t):
        e = es((t - c["t"]) / .40)
        if e <= 0: return im
        from scipy.ndimage import gaussian_filter
        m = np.zeros(im.shape[:2], np.float32); dy = int(round((1 - e) * 16 * k))
        for x, a, _ in pal: m[yt + dy:yt + dy + a.shape[0], x:x + a.shape[1]] = np.maximum(m[yt + dy:yt + dy + a.shape[0], x:x + a.shape[1]], a)
        so = np.clip(gaussian_filter(np.roll(m, int(5 * k), 0), 11 * k) * 1.6, 0, 1)[..., None] * .55 * e; im[:] = np.clip(im * (1 - so) + np.array([1, 5, 14]) * so + .5, 0, 255).astype(np.uint8)
        for x, a, cor in pal: poe(im, a, cor, x, yt + dy, e)
        es2 = es((t - c["t_selos"]) / .40)
        for p, lg, cx_, tl in selos:
            if es2 <= 0: break
            z = 1 + .07 * es((t - tl + .05) / .28) * (1 - es((t - tl - .75) / .5)); g = np.asarray(p.resize((round(lg * z), round(SH * z)), Image.LANCZOS), np.float32); x, y = int(cx_ - g.shape[1] / 2), int(pe - SH / 2 - g.shape[0] / 2)
            poe(im, g[..., 3] / 255, g[..., :3], x, y, es2)
        return im
    return f
def bloco(a, n):
    w = a.larg; h = w * 16 // 9; r, ep, P, fala, _ = prepara(a.roteiro, a.audio, a.tempos); Q = at.quadros(P, FPS, ep["dur"], w, h, *((10, 26) if w > 700 else (8, 18))); i0 = n * BLOCO; Q = Q[i0:i0 + BLOCO]; leg = legendas(r, ep, fala["palavras"], w); arq = f"{a.pasta}/b{n:03d}.mkv"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "5", "-pix_fmt", "yuv444p", arq + ".tmp.mkv"], stdin=subprocess.PIPE); k = 0
    for i, im in m.desenha(Q, w, h, cen=not a.chapado, ini=i0, fala=False): assert i == k; ff.stdin.write(leg(im.copy(), (i0 + i) / FPS).tobytes()); k += 1
    ff.stdin.close(); assert ff.wait() == 0 and k == len(Q), (k, len(Q)); os.replace(arq + ".tmp.mkv", arq)
def main():
    p = argparse.ArgumentParser(); p.add_argument("roteiro"); p.add_argument("saida"); p.add_argument("--audio"); p.add_argument("--tempos"); p.add_argument("--larg", type=int, default=1080); p.add_argument("--chapado", action="store_true"); p.add_argument("--bloco", type=int); p.add_argument("--pasta"); a = p.parse_args()
    if a.bloco is not None: return bloco(a, a.bloco)
    r, ep, P, fala, audio = prepara(a.roteiro, a.audio, a.tempos); H = hashlib.md5()
    for f in ("rig.glsl", "rig_motor.py", "atuacao.py", "boca.py", "episodio.py", a.roteiro + ".py"): H.update(open(f"{AQUI}/{f}", "rb").read())
    for f in [audio] + [f"{m.RIG}/camadas/{x}" for x in sorted(os.listdir(m.RIG + "/camadas"))] + [os.path.join(d, x) for d, _, xs in os.walk(m.RIG + "/camadas2") for x in sorted(xs)] + ([] if a.chapado else [m.RIG + "/cen/f0.bin", m.RIG + "/cen/f1.bin", m.RIG + "/cen/f2.bin"]): s = os.stat(f); H.update(f"{f}{s.st_size}{s.st_mtime}".encode())
    H.update(f"{a.larg}{a.chapado}".encode()); a.pasta = f"{TMP}/{H.hexdigest()[:10]}"; os.makedirs(a.pasta, exist_ok=True); nq = int(round(ep["dur"] * FPS)); nb = -(-nq // BLOCO); t0 = time.time(); novos = 0
    for n in range(nb):
        if os.path.exists(f"{a.pasta}/b{n:03d}.mkv"): continue
        for tent in range(3):
            c = subprocess.run([sys.executable, "-X", "utf8", __file__, a.roteiro, a.saida, "--bloco", str(n), "--pasta", a.pasta, "--larg", str(a.larg)] + (["--audio", a.audio] if a.audio else []) + (["--tempos", a.tempos] if a.tempos else []) + (["--chapado"] if a.chapado else []))
            if c.returncode == 0: novos += 1; print(f"bloco {n + 1}/{nb} · {time.time() - t0:.0f} s", flush=True); break
        else: raise SystemExit(f"bloco {n} falhou")
    seg = time.time() - t0; import som_cena; wav = f"{a.pasta}/som.wav"; tt = ep["t0"]; qs = sorted(ep["gestos"].get("QS", [])); fx = [("pop", c - d * .6 + tt, 1.) if v > 0 else ("recolhe", c - d + tt - .06, 1.) for c, v, d in qs] + [("pano", c - d * .7 + tt, .8) for c, v, d in ep["gestos"]["EL"] if d >= .40] + [("metal", x, .7) for x in (4.9, 11.3) if x < ep["dur"]] if not hasattr(r, "FX") else [(a, b + tt, c) for a, b, c in r.FX]
    som_cena.monta(audio, wav, ep["dur"], tt, fx); lista = f"{a.pasta}/lista.txt"; open(lista, "w").write("".join(f"file 'b{n:03d}.mkv'\n" for n in range(nb)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "16" if a.larg > 700 else "14", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", a.saida], check=True); print(f"pronto: {a.saida} · {novos} blocos em {seg:.0f} s")
if __name__ == "__main__": main()
