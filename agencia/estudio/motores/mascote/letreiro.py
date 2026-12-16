#!/usr/bin/env python3
"""Lettering próprio do quadro: letras construídas com aro, haste e arco (nada de fonte pronta). O "o" de "Papo" é uma porca sextavada."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageChops
from scipy.ndimage import gaussian_filter, distance_transform_edt
U = 400                                       # altura de x, em px, no desenho mestre
def _sup(cx, cy, rx, ry, a, b, n, k=90):
    out = []
    for t in np.linspace(math.radians(a), math.radians(b), k): c, s = math.cos(t), math.sin(t); out.append((cx + rx * math.copysign(abs(c) ** (2 / n), c), cy + ry * math.copysign(abs(s) ** (2 / n), s)))
    return out
def _glifo(ch, e, n, W):
    """Traços em unidades de altura de x; linha de base em y=0, para baixo é positivo. Devolve (traços, avanço)."""
    r = e / 2; rx, ry = W / 2 - r, .5 - r; cx, cy = W / 2, -.5; aro = _sup(cx, cy, rx, ry, 0, 360, n); d = W - r; C = -1.42 + r        # C = eixo do topo das maiúsculas
    if ch == "a": return [aro, [(d, -1 + r), (d, -r)]], W
    if ch == "o": return [aro], W
    if ch == "d": return [aro, [(d, C), (d, -r)]], W
    if ch == "p": return [aro, [(r, -1 + r), (r, .42 - r)]], W
    if ch == "g": return [aro, [(d, -1 + r)] + _sup(cx, .02, rx, .42 - r - .02, 0, 140, n)], W
    if ch == "e": return [_sup(cx, cy, rx, ry, 0, -306 if n < 3 else -284, n), [(r, cy), (d, cy), "fino"]], W
    if ch == "r": return [[(r, -1 + r), (r, -r)], _sup(r + .46, -.30, .46, .70 - r, 180, 292, n)], r + (.62 if n < 3 else .84)
    if ch == "m": a = W * .80 - r * 1.1; return [[(r, -1 + r), (r, -r)], _sup(r + a / 2, -.5, a / 2, .5 - r, 180, 360, n) + [(r + a, -r)], _sup(r + 1.5 * a, -.5, a / 2, .5 - r, 180, 360, n) + [(r + 2 * a, -r)]], 2 * a + e
    if ch == "P": h = .335; return [[(r, C), (r, -r)], [(r, C), (.46, C)] + _sup(.46, C + h, W * .96 - r - .46, h, -90, 90, n) + [(r, C + 2 * h)]], W * .96
    if ch == "G": X = W * 1.22; ax, ay = X / 2, (C - r) / 2; return [_sup(ax, ay, X / 2 - r, (-r - C) / 2, -42, -360, n), [(ax + .08, ay), (X - r, ay)]], X
    if ch == " ": return [], .42
    raise KeyError(ch)
def linha(txt, alt_x, e=.30, n=2.0, W=1.04, ent=.085, porca=None, redondo=True):
    """Devolve (máscara das letras, máscara da porca, y da linha de base). porca = índice da letra 'o' que vira porca."""
    k = U; pad = int(.4 * k); xs = 0; pos = []
    for i, ch in enumerate(txt): t, a = _glifo(ch, e, n, W); pos.append((t, xs, a)); xs += a + (ent if ch != " " else 0)
    w, h = int(xs * k) + 2 * pad, int((1.5 + .55) * k) + 2 * pad; by = pad + int(1.5 * k); A = Image.new("L", (w, h)); B = Image.new("L", (w, h))
    for i, (ts, x0, a) in enumerate(pos):
        d = ImageDraw.Draw(B if i == porca else A); ox = pad + x0 * k
        if i == porca:
            c = (ox + W * k / 2, by - .5 * k); R = .5 * k / math.cos(math.pi / 6) * 1.0; d.polygon([(c[0] + R * math.cos(math.radians(60 * j)), c[1] + R * math.sin(math.radians(60 * j))) for j in range(6)], fill=255); q = (.5 - e * 1.02) * k; d.ellipse((c[0] - q, c[1] - q, c[0] + q, c[1] + q), fill=0); continue
        for t in ts:
            ek = e * (.74 if t[-1] == "fino" else 1) * k; t = [q for q in t if q != "fino"]
            p = [(ox + x * k, by + y * k) for x, y in t]; q = ek / 2; l = Image.new("L", A.size, 255); ImageDraw.Draw(l).line(p, fill=0, width=1); D = distance_transform_edt(np.asarray(l)); m = Image.fromarray(((D <= q) * 255).astype(np.uint8)); A = ImageChops.lighter(A, m); d = ImageDraw.Draw(A)
            if not redondo:
                for (x, y), (u, v) in ((p[0], p[1]), (p[-1], p[-2])):
                    L = math.hypot(x - u, y - v); a1, a2 = (x - u) / L * q, (y - v) / L * q; d.polygon([(x - a2, y + a1), (x - a2 + a1, y + a1 + a2), (x + a2 + a1, y - a1 + a2), (x + a2, y - a1)], fill=255)
    f = alt_x / k; out = []
    for m in (A, B):
        a = np.asarray(m, np.float32) / 255; a = np.clip((gaussian_filter(a, .022 * k) - .5) * 12 + .5, 0, 1); out.append(Image.fromarray((a * 255).astype(np.uint8)).resize((int(w * f), int(h * f)), Image.LANCZOS))
    bb = [b for b in (out[0].getbbox(), out[1].getbbox()) if b]; x0, x1 = min(b[0] for b in bb), max(b[2] for b in bb); return out[0].crop((x0, 0, x1, out[0].height)), out[1].crop((x0, 0, x1, out[0].height)), by * f
def letreiro(nome, alt_x, cor, cor_porca, entre=1.80, alinha="e", **k):
    """Nome do quadro em duas linhas (quebra depois de "de"). Devolve camada RGBA justa."""
    ls = nome.split(" de ", 1); ls = [ls[0] + " de", ls[1]] if len(ls) == 2 else [nome]; ms = [linha(l, alt_x, porca=l.rfind("o") if i == 0 and "o" in l else None, **k) for i, l in enumerate(ls)]
    w = max(m[0].width for m in ms); H = int(alt_x * (1.6 + entre * (len(ms) - 1) + .6)) + 8; im = Image.new("RGBA", (w, H))
    for i, (a, b, base) in enumerate(ms):
        x = 0 if alinha == "e" else (w - a.width) // 2; y = int(alt_x * (1.55 + entre * i) - base)
        for m, c in ((a, cor), (b, cor_porca)): t = Image.new("RGBA", im.size); q = Image.new("RGBA", m.size, c + (0,)); q.putalpha(m); t.paste(q, (x, y)); im.alpha_composite(t)
    return im.crop(im.getbbox())
LET_A = dict(e=.225, n=2.1, W=1.0, ent=.10)                                  # placa pintada, cantos redondos
LET_B = dict(e=.262, n=3.4, W=.94, ent=.062, redondo=False)                 # bloco reto, editorial
if __name__ == "__main__":
    o = Image.new("RGB", (1300, 1000), (8, 20, 48))
    for i, k in enumerate((LET_A, LET_B)): l = letreiro("Papo de Garagem", 110, (240, 244, 250), (201, 240, 61), **k); o.paste(l, (40, 40 + 480 * i), l)
    o.save("C:/Users/repal/estudio-mm/_tmp/mascote_dir/letreiro.png")
