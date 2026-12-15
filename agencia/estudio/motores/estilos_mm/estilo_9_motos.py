#!/usr/bin/env python3
"""Motos do "Desafio do ronco" (estilo_9): perfil direito, desenhadas do zero em milímetros e ILUMINADAS por código.

Cada peça da moto é uma forma 2D que ganha relevo (bisel + bojo), vira normal por pixel e reflete um estúdio virtual. A luz sai
em 3 passes separados (A = softbox de cima, B = contraluz azul de trás, C = luz azul-clara da frente), que o vídeo mistura por quadro.

    python -X utf8 estilo_9_motos.py            -> folha com as 5 motos reveladas e cobertas (_tmp/estilo_9/motos.jpg)
    python -X utf8 estilo_9_motos.py 1 [S]      -> só a moto 1, na escala S px/mm
Coordenadas: x para a frente (direita), y para cima, em mm; origem no chão, embaixo do eixo traseiro.
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree

X0, X1, Y0, Y1 = -540, 1920, -40, 1470         # janela da arte, em mm
TMP = "C:/Users/repal/estudio-mm/_tmp/estilo_9"
F32 = np.float32


# ---------- materiais: cor, dif (difuso), spec, rug (rugosidade), metal (0..1), croma (contraste do reflexo) ----------
def M(cor, dif=1.0, spec=0.5, rug=0.12, metal=0.0, croma=0.0, grao=0.0):
    return dict(cor=np.array(cor, F32), dif=dif, spec=spec, rug=rug, metal=metal, croma=croma, grao=grao)
BORRACHA = M((.045, .047, .053), 1.0, .16, .34, grao=.12)
FOSCO = M((.05, .053, .06), 1.0, .28, .26, grao=.05)
PRETO = M((.020, .023, .032), 1.0, .95, .07)
MOTOR = M((.085, .09, .10), 1.0, .42, .22, .4, grao=.05)
FERRO = M((.16, .17, .19), 1.0, .5, .2, .7, grao=.05)
ALU = M((.50, .52, .55), .75, .75, .17, .8, grao=.03)
ALU_CLARO = M((.66, .68, .71), .75, .85, .13, .85, grao=.02)
CROMO = M((.80, .83, .88), .10, 1.15, .05, 1.0, 1.0)
CROMO_ESC = M((.34, .37, .43), .12, 1.1, .07, 1.0, .9)
COURO = M((.040, .041, .046), 1.0, .34, .22, grao=.10)
VIDRO = M((.10, .14, .20), .5, 1.2, .04)
OURO = M((.62, .46, .20), .6, .8, .14, .9)
LENTE = M((.55, .62, .72), .45, 1.3, .05, .3, .5)
LENTE_V = M((.95, .035, .03), 1.3, .8, .07)
LENTE_A = M((.62, .27, .03), .9, 1.0, .07)
def pintura(cor, spec=1.0, rug=.055): return M(cor, .95, spec, rug)


def curva(pts, fecha=True, passo=10):
    """Catmull-Rom por pontos; (x, y, 1) = canto vivo."""
    n = len(pts); P = [np.array(p[:2], float) for p in pts]; canto = [len(p) > 2 and p[2] for p in pts]
    out = []; segs = n if fecha else n - 1
    for i in range(segs):
        p1, p2 = P[i], P[(i + 1) % n]
        p0 = P[i - 1] if (fecha or i > 0) and not canto[i] else p1 + (p1 - p2) * .33
        p3 = P[(i + 2) % n] if (fecha or i + 2 < n) and not canto[(i + 1) % n] else p2 + (p2 - p1) * .33
        # centrípeta
        d01 = max(1e-3, np.linalg.norm(p1 - p0)) ** .5; d12 = max(1e-3, np.linalg.norm(p2 - p1)) ** .5; d23 = max(1e-3, np.linalg.norm(p3 - p2)) ** .5
        m1 = (p1 - p0) / d01 - (p2 - p0) / (d01 + d12) + (p2 - p1) / d12; m2 = (p2 - p1) / d12 - (p3 - p1) / (d12 + d23) + (p3 - p2) / d23
        m1 *= d12; m2 *= d12
        k = max(2, int(np.linalg.norm(p2 - p1) / passo)); t = np.linspace(0, 1, k, endpoint=False)[:, None]
        out.append((2 * t ** 3 - 3 * t ** 2 + 1) * p1 + (t ** 3 - 2 * t ** 2 + t) * m1 + (-2 * t ** 3 + 3 * t ** 2) * p2 + (t ** 3 - t ** 2) * m2)
    if not fecha: out.append(P[-1][None])
    return np.vstack(out)


class Arte:
    def __init__(s, S=1.0):
        s.S = S; s.w, s.h = int((X1 - X0) * S), int((Y1 - Y0) * S)
        s.L = [np.zeros((s.h, s.w, 3), F32) for _ in range(3)]      # passes A, B, C (cor já multiplicada pelo alfa)
        s.a = np.zeros((s.h, s.w), F32); s.em = np.zeros((s.h, s.w), F32); s.rng = np.random.default_rng(3)
        s.farol = (1200, 900)

    def p(s, pts): return [((x - X0) * s.S, (Y1 - y) * s.S) for x, y in pts]

    # ----- máscaras -----
    def mascara(s, formas, pad=4):
        """formas = [('poli', pts, soma?) | ('tubo', pts, raios) | ('disco', c, r)], com sinal: +1 soma, -1 fura. Devolve (caixa, máscara)."""
        xs, ys = [], []
        for f in formas:
            if f[-1] < 0: continue
            if f[0] == "poli": q = np.array(s.p(f[1])); m = 0
            elif f[0] == "tubo": q = np.array(s.p(f[1])); m = np.max(f[2]) * s.S
            else: q = np.array(s.p([f[1]])); m = f[2] * s.S
            xs += [q[:, 0].min() - m, q[:, 0].max() + m]; ys += [q[:, 1].min() - m, q[:, 1].max() + m]
        x0, y0 = max(0, int(min(xs)) - pad), max(0, int(min(ys)) - pad); x1, y1 = min(s.w, int(max(xs)) + pad + 1), min(s.h, int(max(ys)) + pad + 1)
        if x1 <= x0 or y1 <= y0: return None
        K = 3; im = Image.new("L", ((x1 - x0) * K, (y1 - y0) * K), 0); d = ImageDraw.Draw(im)
        tr = lambda pts: [((x - x0) * K, (y - y0) * K) for x, y in s.p(pts)]
        for f in formas:
            v = 255 if f[-1] > 0 else 0
            if f[0] == "poli": d.polygon(tr(f[1]), fill=v)
            elif f[0] == "disco":
                (cx, cy), = tr([f[1]]); r = f[2] * s.S * K; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=v)
            else:
                q = tr(f[1]); rr = np.broadcast_to(f[2], len(q)) * s.S * K
                for i in range(len(q)):
                    (cx, cy), r = q[i], rr[i]; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=v)
                    if i: d.line([q[i - 1], q[i]], fill=v, width=max(1, int(2 * min(r, rr[i - 1]))))
        m = np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX), F32) / 255
        return (x0, y0, x1, y1), m

    def denso(s, pts, rr=None):
        P = np.array([p[:2] for p in pts], float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(2, int(L[-1] * s.S * 2)); t = np.linspace(0, L[-1], n)
        return np.stack([np.interp(t, L, P[:, 0]), np.interp(t, L, P[:, 1])], 1), (np.interp(t, L, rr) if rr is not None else None)
    def dist(s, cx, m, alvo):
        yy, xx = np.nonzero(m > 0); q = np.stack([(xx + cx[0] + .5) / s.S + X0, Y1 - (yy + cx[1] + .5) / s.S], 1); return cKDTree(alvo).query(q, workers=3)
    # ----- luz -----
    def luz(s, nx, ny, nz, mat, cor):
        rx, ry, rz = 2 * nz * nx, 2 * nz * ny, 2 * nz * nz - 1; R = mat["rug"]
        G = lambda v, c, w: np.exp(-((v - c) / math.hypot(w, R)) ** 2) * (w / math.hypot(w, R)) ** .6
        lim = lambda v: np.clip(v, 0, 1)
        softbox = G(ry, .66, .15) * (0.75 + .25 * np.cos(rx * 2.2)) + .34 * G(ry, .18, .07) + .22 * lim(ry) + .10 * G(ry, -.62, .18)
        if not mat["metal"] and R < .08:                                # verniz de pintura: dois tubos de luz nítidos e miolo escuro
            softbox = 1.15 * G(ry, .72, .085) + .62 * G(ry, .40, .028) + .10 * lim(ry) + .16 * G(ry, -.60, .12) + .10 * G(ry, .12, .03)
        if mat["croma"]:
            c = mat["croma"]; sb = .20 + .65 * lim((ry - .02) / (.12 + R)) * lim(1.25 - ry) + 1.0 * G(ry, .74, .10) + .32 * G(ry, -.45, .10) - .18 * G(ry, -.06, .08)
            softbox = softbox * (1 - c) + np.maximum(sb, .02) * c
        difA = .07 + .62 * lim(.12 * nx + .74 * ny + .42 * nz) ** 1.3 + .10 * nz
        fres = .25 + .75 * lim(1 - nz) ** 1.4
        tint = cor * mat["metal"] + (1 - mat["metal"]); sp = mat["spec"]
        A = cor * (mat["dif"] * difA)[..., None] + tint * (sp * .62 * softbox * (.55 + .45 * fres))[..., None] * np.array((.88, .97, 1.10), F32)
        azB, azC = np.array((.05, .30, 1.0), F32), np.array((.16, .52, 1.0), F32)
        gB = lim(-.80 * nx + .52 * ny + .05); gC = lim(.86 * nx + .34 * ny + .02)
        B = (cor * .8 * mat["dif"] * (gB ** 1.5)[..., None] + tint * (sp * 1.35 * gB ** 3 * fres + sp * .5 * G(rx, -.72, .12) * lim(ry + .5))[..., None]) * azB
        C = (cor * .8 * mat["dif"] * (gC ** 1.5)[..., None] + tint * (sp * 1.25 * gC ** 3 * fres + sp * .45 * G(rx, .74, .12) * lim(ry + .5))[..., None]) * azC
        return A, B, C

    def compoe(s, cx, m, hgt, mat, cor=None, ao=.6, ao_r=12, emis=0.0, suave=1.1):
        x0, y0, x1, y1 = cx; S = s.S
        hgt = gf(hgt, max(.5, suave * S))
        gy, gx = np.gradient(hgt); nx, ny = -gx, gy; nz = 1 / np.sqrt(1 + nx * nx + ny * ny); nx, ny = nx * nz, ny * nz
        c = np.broadcast_to(mat["cor"], m.shape + (3,)) if cor is None else cor
        if mat["grao"]:
            g = s.rng.standard_normal(m.shape).astype(F32); c = c * (1 + mat["grao"] * gf(g, .7)[..., None] * 1.6)
        passes = s.luz(nx, ny, nz, mat, c)
        yy = Y1 - (np.arange(y0, y1) + .5) / S; chao = (.50 + .50 * np.clip(yy / 620, 0, 1)).astype(F32)[:, None, None]      # cai para o escuro perto do chão
        if ao > 0:                                                     # sombra de contato no que já está embaixo
            pad = int(ao_r * 3 * S) + 2; X, Y, XX, YY = max(0, x0 - pad), max(0, y0 - pad), min(s.w, x1 + pad), min(s.h, y1 + pad)
            t = np.zeros((YY - Y, XX - X), F32); t[y0 - Y:y1 - Y, x0 - X:x1 - X] = m; d = int(ao_r * .6 * S)
            t = gf(np.roll(t, d, 0), ao_r * S); k = (1 - ao * t)[..., None]
            for L in s.L: L[Y:YY, X:XX] *= k
            s.em[Y:YY, X:XX] *= k[..., 0]
        m3 = m[..., None]
        for L, P in zip(s.L, passes): L[y0:y1, x0:x1] = L[y0:y1, x0:x1] * (1 - m3) + P * chao * m3
        s.a[y0:y1, x0:x1] = s.a[y0:y1, x0:x1] * (1 - m) + m; s.em[y0:y1, x0:x1] = s.em[y0:y1, x0:x1] * (1 - m) + emis * m

    # ----- peças -----
    def forma(s, formas, mat, bisel=14, bojo=0, sulcos=(), tinta=(), ao=.6, ao_r=12, emis=0.0, suave=1.1, perfil=1.0, inclina=(0, 0)):
        """bisel = raio da borda arredondada (mm); bojo = quanto a chapa estufa no miolo (mm); sulcos = [(pts, largura, fundo)];
        tinta = [(formas, cor)] pintada antes da luz; inclina = inclinação geral da chapa (dx, dy)."""
        r = s.mascara(formas)
        if r is None: return
        cx, m = r; S = s.S; x0, y0, x1, y1 = cx
        if len(formas) == 1 and formas[0][0] == "tubo":                # tubo: distância exata até o eixo
            e, rr = s.denso(formas[0][1], np.broadcast_to(formas[0][2], len(formas[0][1]))); dd, j = s.dist(cx, m, e); rj = rr[j]
            h = np.zeros(m.shape, F32); h[m > 0] = np.sqrt(np.maximum(rj * rj - dd * dd, 0)); d = np.zeros(m.shape, F32); d[m > 0] = np.maximum(rj - dd, 0)
        else:                                                          # chapa: distância exata até o contorno (sem serrilhado na luz)
            c = []
            for f in formas:
                if f[0] == "poli": c.append(s.denso(list(f[1]) + [f[1][0]])[0])
                elif f[0] == "disco": t = np.linspace(0, 2 * np.pi, max(16, int(f[2] * S * 12)), endpoint=False); c.append(np.stack([f[1][0] + f[2] * np.cos(t), f[1][1] + f[2] * np.sin(t)], 1))
            d = np.zeros(m.shape, F32); d[m > 0] = s.dist(cx, m, np.vstack(c))[0]; q = bisel - np.minimum(d, bisel)
            h = np.sqrt(np.maximum(bisel * bisel - q * q, 0)) * perfil
            if bisel > 12: k = gf((m > .5).astype(F32), bisel * .10 * S) + 1e-4; h = np.where(m > 0, gf(h, bisel * .10 * S) / k, 0) * np.clip(d / (bisel * .25), 0, 1) ** .5 * .5 + h * (1 - .5 * np.clip(d / (bisel * .25), 0, 1) ** .5)
        if bojo:
            dm = d.max() + 1e-6; b = d / dm; h = h + bojo * gf(np.sqrt(np.clip(1 - (1 - b) ** 2, 0, 1)), min(dm * S * .30, 40 * S))
        if any(inclina): yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(F32) / S; h = h + xx * inclina[0] - yy * inclina[1]
        h = h * S
        for pts, lg, fundo in sulcos:
            q2 = s.mascara([("tubo", pts, lg / 2, 1)], 1)
            if q2 is None: continue
            (a0, b0, a1, b1), mm_ = q2; u0, v0, u1, v1 = max(a0, x0), max(b0, y0), min(a1, x1), min(b1, y1)
            if u1 > u0 and v1 > v0: h[v0 - y0:v1 - y0, u0 - x0:u1 - x0] -= fundo * S * mm_[v0 - b0:v1 - b0, u0 - a0:u1 - a0]
        cor = None
        if tinta:
            cor = np.broadcast_to(mat["cor"], m.shape + (3,)).copy()
            for fs, c in tinta:
                q2 = s.mascara(fs, 1)
                if q2 is None: continue
                (a0, b0, a1, b1), mm_ = q2; u0, v0, u1, v1 = max(a0, x0), max(b0, y0), min(a1, x1), min(b1, y1)
                if u1 > u0 and v1 > v0:
                    k = mm_[v0 - b0:v1 - b0, u0 - a0:u1 - a0, None]; sl = cor[v0 - y0:v1 - y0, u0 - x0:u1 - x0]; sl[:] = sl * (1 - k) + np.array(c, F32) * k
        s.compoe(cx, m, h, mat, cor, ao, ao_r, emis, suave)

    def poli(s, pts, mat, bisel=14, bojo=0, reto=False, furos=(), **k):
        s.forma([("poli", pts if reto else curva(pts), 1)] + [(*f, -1) for f in furos], mat, bisel, bojo, **k)
    def tubo(s, pts, r, mat, r2=None, reto=False, **k):
        q = np.array(pts, float) if reto or len(pts) == 2 else curva(pts, False, 8)
        if r2 is not None:
            if len(q) == 2: q = q[0] + (q[1] - q[0]) * np.linspace(0, 1, 40)[:, None]
            rr = np.linspace(r, r2, len(q))
        else: rr = np.full(len(q), float(r))
        s.forma([("tubo", q, rr, 1)], mat, float(np.max(rr)), **k)
    def disco(s, c, r, mat, bisel=None, furos=(), **k):
        s.forma([("disco", c, r, 1)] + [(*f, -1) for f in furos], mat, bisel if bisel else r, **k)
    def anel(s, c, r, esp, mat, **k): s.forma([("disco", c, r, 1), ("disco", c, r - esp, -1)], mat, esp / 2, **k)
    def parafuso(s, c, r=7, mat=ALU): s.disco(c, r, mat, 3, ao=.5, ao_r=4); s.disco(c, r * .45, FOSCO, 2, ao=0)
    def barra(s, p0, p1, w, mat, bisel=5, **k):
        """retângulo arredondado de p0 a p1 com largura w."""
        a, b = np.array(p0, float), np.array(p1, float); u = (b - a) / np.linalg.norm(b - a); n = np.array((-u[1], u[0])) * w / 2
        s.forma([("poli", [a + n, b + n, b - n, a - n], 1)], mat, bisel, **k)
    def mola(s, p0, p1, w, n, mat, esp=9):
        a, b = np.array(p0, float), np.array(p1, float); u = (b - a) / np.linalg.norm(b - a); v = np.array((-u[1], u[0]))
        for i in range(n):
            c = a + (b - a) * (i + .5) / n; s.tubo([c - v * w / 2 - u * 5, c + v * w / 2 + u * 5], esp / 2, mat, ao=.55, ao_r=5)

    def aletas(s, c, w, h, ang, n, mat, fundo=MOTOR, afina=0.0, esp=.52):
        """Bloco de cilindro com n aletas; ang = inclinação do eixo em graus (0 = em pé, + = para a frente)."""
        a = math.radians(ang); u = np.array((math.sin(a), math.cos(a))); v = np.array((math.cos(a), -math.sin(a))); c = np.array(c, float)
        s.barra(c - u * h / 2, c + u * h / 2, w * .86, fundo, 20)
        for i in range(n):
            k = (i + .5) / n; q = c + u * h * (k - .5); lw = w * (1 - afina * k) / 2
            s.tubo([q - v * lw, q + v * lw], h / n * esp / 2, mat, ao=.7, ao_r=5)

    # ----- rodas -----
    def pneu(s, c, R, ri, tipo="rua"):
        f = [("disco", c, R, 1), ("disco", c, ri, -1)]; cx, m = s.mascara(f); S = s.S; x0, y0, x1, y1 = cx
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(F32); dx = (xx + .5) / S + X0 - c[0]; dy = Y1 - (yy + .5) / S - c[1]
        r = np.sqrt(dx * dx + dy * dy); th = np.arctan2(dy, dx); e = R - ri; k = np.clip((r - ri) / e, 0, 1)
        h = np.sqrt(np.clip(1 - (2 * k - 1.02) ** 2, 0, 1)) * e * .50
        for q in (.16, .22, .58): h -= 1.6 * np.exp(-((k - q) * e / 1.6) ** 2)
        if tipo == "trail":                                             # cravos
            n = 46; cr = ((th * n / (2 * np.pi)) % 1 < .56) & (k > .74); h = h + np.where(cr, 6.0, -5.0) * (k > .74); bl = ((th * n / (2 * np.pi) + .5) % 1 < .4) & (k > .62) & (k < .74); h += 3.5 * bl
        else:                                                           # sulcos curvos
            n = 34 if tipo == "rua" else 26; fase = (th * n / (2 * np.pi) + (k - .7) * 2.4) % 1; h -= 4.5 * (np.abs(fase - .5) < .075) * (k > .70) * (k < .985)
        s.compoe(cx, m, h * S, BORRACHA, None, .5, 14, 0, .8)

    def disco_freio(s, c, R, ri, mat=ALU_CLARO, n=9):
        furos = [("disco", c, ri)]
        for i in range(n * 2):
            for j, rr in enumerate((.90, .80, .70)):
                t = 2 * math.pi * (i + j * .33) / (n * 2); furos.append(("disco", (c[0] + R * rr * math.cos(t), c[1] + R * rr * math.sin(t)), R * .028))
        s.disco(c, R, mat, 2.5, furos, ao=.5, ao_r=7)
        s.disco(c, ri + 8, MOTOR, 5, [("disco", c, ri * .62)], ao=.4, ao_r=5)
        for i in range(6):
            t = 2 * math.pi * i / 6; s.tubo([(c[0] + ri * .55 * math.cos(t), c[1] + ri * .55 * math.sin(t)), (c[0] + (ri + 4) * math.cos(t), c[1] + (ri + 4) * math.sin(t))], 6, MOTOR, ao=.3, ao_r=4)

    def roda(s, c, R, Raro, tipo, aro=MOTOR, raio=None, disco=0, n=5, giro=90, pneu="rua", cubo=34):
        """tipo 'raiada' (raios de aço cruzados) ou 'liga' (n palitos); raio = material dos palitos."""
        raio = raio or aro; s.disco(c, Raro * .98, M((.006, .008, .012), 1, .0, .3), 4, ao=0) if tipo == "cheia" else None
        s.pneu(c, R, Raro - 4, pneu)
        s.anel(c, Raro, 20 if tipo == "raiada" else 24, aro, ao=.3, ao_r=6); s.anel(c, Raro - (15 if tipo == "raiada" else 20), 9, aro, ao=.3, ao_r=4)
        if tipo == "raiada":
            for i in range(36):
                t = 2 * math.pi * i / 36; d = math.radians(34) * (1 if i % 2 else -1); a = (c[0] + cubo * .95 * math.cos(t + d * 1.5), c[1] + cubo * .95 * math.sin(t + d * 1.5))
                s.tubo([a, (c[0] + (Raro - 20) * math.cos(t), c[1] + (Raro - 20) * math.sin(t))], 2.5, CROMO, ao=.35, ao_r=4)
        else:
            for i in range(n):
                t = math.radians(giro) + 2 * math.pi * i / n; u = np.array((math.cos(t), math.sin(t))); v = np.array((-u[1], u[0])); o = np.array(c, float); re = Raro - 16
                for lado in (-1, 1):
                    q = [o + u * cubo * .6 + v * lado * 4, o + u * re * .5 + v * lado * (7 + .02 * re), o + u * re + v * lado * (.15 * re), o + u * re + v * lado * (.17 * re + 34), o + u * re * .5 + v * lado * 36, o + u * cubo * .6 + v * lado * 30]
                    s.poli([(*p_, 1) for p_ in q], raio, 8, ao=.45, ao_r=8)
        s.disco(c, cubo, aro, 14, ao=.5, ao_r=8)
        if disco: s.disco_freio(c, disco, disco * .56)
        s.disco(c, 24, ALU, 8, ao=.6, ao_r=6); s.disco(c, 13, FERRO, 5, ao=.6, ao_r=4)

    def pinca(s, c, ang, R, mat=MOTOR):
        t = math.radians(ang); o = (c[0] + R * math.cos(t), c[1] + R * math.sin(t)); u = (-math.sin(t), math.cos(t)); v = (math.cos(t), math.sin(t))
        q = [(o[0] + u[0] * a + v[0] * b, o[1] + u[1] * a + v[1] * b) for a, b in ((-48, -22), (48, -22), (56, 8), (36, 30), (-36, 30), (-56, 8))]
        s.poli(q, mat, 12, 8, ao=.7); [s.parafuso((o[0] + u[0] * a, o[1] + u[1] * a), 7) for a in (-28, 28)]

    def garfo(s, topo, eixo, r, invertido=False, mat_sup=CROMO, mat_inf=ALU, corte=.55, sanfona=False, atras=False):
        a, b = np.array(topo, float), np.array(eixo, float); m = a + (b - a) * corte; kw = dict(ao=.6, ao_r=10)
        if invertido: s.tubo([m, b], r * .72, mat_inf, **kw); s.tubo([a, m], r, mat_sup, **kw); s.tubo([m - (b - a) * .012, m + (b - a) * .006], r * 1.12, FOSCO, **kw)
        else: s.tubo([a, m], r * .72, mat_sup, **kw); s.tubo([m, b], r, mat_inf, **kw); s.tubo([m - (b - a) * .004, m + (b - a) * .012], r * 1.14, FOSCO, **kw)
        if sanfona:
            for i in range(9): q = a + (b - a) * (.30 + .028 * i); s.tubo([q, q + (b - a) * .010], r * 1.18, FOSCO, ao=.5, ao_r=5)

    def retrovisor(s, base, c, w, h, ang, mat=FOSCO):
        s.tubo([base, ((base[0] * .4 + c[0] * .6) + 6, (base[1] + c[1]) / 2), c], 6, mat, ao=.3)
        a = math.radians(ang); u = np.array((math.cos(a), math.sin(a))); v = np.array((-u[1], u[0])); o = np.array(c, float)
        s.poli([tuple(o + u * x * w / 2 + v * y * h / 2) for x, y in ((-1, -.2), (-.7, .85), (.2, 1), (1, .35), (.8, -.8), (-.3, -1))], mat, 14, 10, ao=.4)

    def final(s):
        """Devolve dict com passes uint8 (A, B, C premultiplicados, escala 0..1.6), alfa e emissão."""
        out = {}
        for k, L in zip("ABC", s.L): out[k] = L
        out["a"] = s.a; out["em"] = s.em; out["S"] = s.S; out["farol"] = s.farol
        return out


def tampa(A, c, w=58, ang=0, mat=CROMO):
    a = math.radians(ang); u = (math.cos(a), math.sin(a)); p0 = (c[0] - u[0] * w / 2, c[1] - u[1] * w / 2); p1 = (c[0] + u[0] * w / 2, c[1] + u[1] * w / 2)
    A.barra(p0, p1, 26, mat, 9, ao=.3, ao_r=6)

def recheio(A, caixa, n, seed, mats=(MOTOR, FERRO, FOSCO)):
    """mangueiras, caixas e suportes atrás do motor (profundidade mecânica)."""
    g = np.random.default_rng(seed); x0, y0, x1, y1 = caixa
    for i in range(n):
        c = np.array((g.uniform(x0, x1), g.uniform(y0, y1))); m = mats[g.integers(len(mats))]; k = g.random()
        if k < .4: w, h = g.uniform(30, 90), g.uniform(24, 60); a = g.uniform(-.4, .4); A.barra(c - (w * math.cos(a) / 2, w * math.sin(a) / 2), c + (w * math.cos(a) / 2, w * math.sin(a) / 2), h, m, 8, ao=.7); A.parafuso(tuple(c), 6, FERRO)
        elif k < .8: d = g.uniform(-1, 1, 2) * 130; A.tubo([tuple(c), tuple(c + d * .5 + g.uniform(-40, 40, 2)), tuple(np.clip(c + d, (x0, y0), (x1, y1)))], g.uniform(7, 14), m, ao=.7)
        else: A.disco(tuple(c), g.uniform(18, 36), m, 10, ao=.7)

def optica(A, c, rx, ry, em=1.0):
    """miolo do farol: refletor e lâmpada, para o vidro não virar chapa branca."""
    el = lambda k: [(c[0] + rx * k * math.cos(t), c[1] + ry * k * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
    A.poli(el(1), M((.10, .12, .16), .8, 1.1, .05, .5, .6), 6, -6, ao=.2, emis=em * .5); A.poli(el(.62), CROMO, 8, 8, ao=.5, emis=em * .9); A.poli(el(.30), LENTE, 6, 6, ao=.3, emis=em * 1.6)

def fundo_vao(A, pts):
    """miolo escuro atrás do motor/quadro, para não vazar o cenário onde a moto real tem peças."""
    A.poli(pts, M((.010, .012, .017), 1, .12, .3), 20, ao=0)


# ====================================================================================================================
# 1 · custom com V2 exposto e guidão alto
def custom(S=1.0):
    A = Arte(S); P = pintura((.012, .040, .125)); E, D = (0, 305), (1515, 325); A.farol = (1262, 925)
    # lado de lá: garfo, guidão e retrovisor
    A.garfo((1118, 1010), (1500, 325), 24, atras=True)
    A.tubo([(1105, 985), (1120, 1120), (1085, 1262), (985, 1268)], 11, CROMO_ESC)
    A.roda(E, 305, 208, "liga", PRETO, MOTOR, 0, 9, 90, cubo=44); A.disco_freio(E, 140, 74)
    A.roda(D, 325, 243, "raiada", CROMO, cubo=40, disco=0); A.disco_freio(D, 146, 78)
    # quadro
    A.tubo([(1140, 900), (1085, 620), (1062, 270), (985, 165), (620, 160), (420, 190)], 17, PRETO)
    A.tubo([(1150, 870), (900, 770), (560, 700), (300, 640), (120, 610)], 16, PRETO)
    A.tubo([(560, 700), (520, 480), (440, 250)], 16, PRETO)
    fundo_vao(A, [(540, 690), (1080, 780), (1060, 260), (960, 190), (480, 200), (430, 420)])
    # correia e balança
    A.poli([(-20, 372), (60, 378), (470, 400), (500, 330), (440, 255), (60, 232), (-20, 238)], FOSCO, 10, furos=[("poli", curva([(30, 345), (430, 362), (430, 290), (30, 262)]))])
    A.barra((-30, 305), (480, 318), 48, PRETO, 14); A.disco((0, 305), 30, CROMO, 10); A.disco((0, 305), 15, FERRO, 6)
    # para-lama traseiro e luz
    A.poli([(-300, 560, 1), (-262, 612), (-160, 690), (-20, 724), (140, 726), (290, 690), (330, 640), (300, 600, 1), (215, 640), (60, 664), (-60, 652), (-180, 604), (-282, 540, 1)], P, 26, 12, sulcos=[(curva([(-270, 585), (-150, 664), (0, 698), (200, 690)], False), 3, 3)])
    A.poli([(-322, 590, 1), (-290, 622), (-262, 604, 1), (-282, 560, 1), (-312, 556)], LENTE_V, 10)
    A.barra((-60, 628), (290, 632), 36, CROMO, 10)
    # amortecedor duplo
    A.tubo([(208, 628), (52, 352)], 15, CROMO); A.mola((196, 606), (80, 402), 50, 11, PRETO, 11); A.disco((210, 630), 21, CROMO, 8); A.disco((50, 348), 19, CROMO, 8)
    # caixa de óleo / tampa lateral
    A.poli([(330, 660, 1), (560, 690, 1), (548, 560), (520, 470, 1), (380, 462), (322, 520)], P, 20, 16); A.parafuso((440, 575), 9, CROMO)
    recheio(A, (560, 420, 1020, 700), 14, 4)
    # motor: carcaça, cilindros a 45 graus, tampas cromadas, varetas
    A.poli([(560, 400), (640, 450), (800, 470), (985, 440), (1050, 330), (1010, 215), (880, 170), (640, 168), (540, 230)], MOTOR, 22, 14)
    for ang, fx in ((-22.5, -1), (22.5, 1)):
        a = math.radians(ang); u = np.array((math.sin(a), math.cos(a))); v = np.array((u[1], -u[0])); o = np.array((815, 292.))
        A.aletas(o + u * 208, 188, 150, ang, 8, ALU, MOTOR)
        A.aletas(o + u * 312, 214, 62, ang, 3, ALU_CLARO, MOTOR, esp=.6)
        q = [o + u * t + v * l for t, l in ((340, -112), (388, -104), (418, -62), (422, 30), (398, 96), (345, 108))]
        A.poli([tuple(x) for x in q], CROMO, 20, 12); [A.parafuso(tuple(o + u * 362 + v * l), 8, CROMO) for l in (-78, 0, 78)]
        for l in (-22, 18): A.tubo([o + u * 60 + v * l * 1.2, o + u * 338 + v * (l - 14 * fx)], 9, CROMO, ao=.7)
        A.tubo([o + u * 300 - v * 100 * (-fx), o + u * 345 - v * 132 * (-fx)], 8, FOSCO)
    # coletores e ponteiras (duas, escalonadas)
    esc = dict(ao=.75, ao_r=14)
    A.tubo([(1010, 560), (1062, 520), (1058, 380), (985, 232), (840, 172), (560, 162)], 23, CROMO, **esc)
    A.tubo([(560, 162), (-120, 172)], 39, CROMO, **esc); A.tubo([(-118, 172), (-190, 173)], 39, CROMO, 33); A.disco((-192, 173), 25, M((.01, .01, .012), 1, .2, .3), 5, ao=.3)
    A.tubo([(640, 540), (602, 470), (560, 360), (470, 268), (380, 262)], 23, CROMO, **esc)
    A.tubo([(400, 262), (-60, 268)], 39, CROMO, **esc); A.tubo([(-58, 268), (-128, 269)], 39, CROMO, 33); A.disco((-130, 269), 25, M((.01, .01, .012), 1, .2, .3), 5, ao=.3)
    for x in (520, 380): A.tubo([(x, 124 if x > 450 else 226), (x, 202 if x > 450 else 304)], 6, ALU, ao=.4)
    # tampa do comando (cromada) e filtro de ar redondo
    A.poli([(640, 402), (770, 432), (915, 415), (985, 350), (960, 272), (850, 232), (700, 232), (620, 300)], CROMO_ESC, 18, 14, sulcos=[(curva([(690, 370), (780, 395), (900, 380)], False), 4, 4)])
    for q in ((660, 380), (770, 412), (905, 396), (960, 330), (850, 250), (700, 252)): A.parafuso(q, 7, CROMO)
    A.disco((760, 322), 50, CROMO, 14); A.disco((760, 322), 33, PRETO, 8)
    A.disco((815, 600), 104, CROMO, 24, ao=.85, ao_r=20); A.disco((815, 600), 76, PRETO, 12, ao=.5); A.anel((815, 600), 54, 6, CROMO, ao=.2); A.disco((815, 600), 14, CROMO, 6)
    # pedaleira avançada
    A.barra((915, 205), (1035, 222), 18, CROMO, 8); A.tubo([(990, 235), (1070, 240)], 14, FOSCO)
    # banco e tanque
    A.poli([(150, 742), (205, 786), (290, 780), (360, 742), (470, 742), (580, 790, 1), (612, 752), (585, 705, 1), (420, 690), (240, 700), (150, 712)], COURO, 34, 20,
           sulcos=[(curva([(330 + i * 42, 752 + 5 * (i > 3) * (i - 3)), (340 + i * 42, 705)], False), 5, 7) for i in range(6)])
    tampa(A, (860, 968), 66, 6)
    A.poli([(560, 748), (620, 832), (740, 925), (880, 968), (1010, 972), (1066, 925), (1068, 845), (1030, 782), (900, 762), (700, 740), (588, 728)], P, 46, 62,
           tinta=[([("tubo", curva([(600, 775), (760, 800), (920, 830), (1062, 905)], False), 7, 1)], (.45, .62, .85)), ([("tubo", curva([(606, 758), (770, 782), (930, 810), (1064, 880)], False), 2.5, 1)], (.45, .62, .85))])
    # frente: para-lama, garfo, mesa, farol, guidão alto
    A.poli([(1210, 512, 1), (1255, 590), (1350, 655), (1470, 686), (1590, 678), (1712, 622, 1), (1688, 598, 1), (1590, 628), (1480, 632), (1378, 602), (1296, 545), (1246, 488, 1)], P, 20, 12)
    A.garfo((1135, 1010), (1515, 325), 27, sanfona=False, corte=.47); A.pinca(D, 158, 118, CROMO_ESC)
    A.barra((1390, 622), (1440, 655), 22, CROMO, 6)
    A.barra((1120, 905), (1218, 958), 40, PRETO, 14); A.barra((1172, 808), (1262, 858), 36, PRETO, 14)
    A.poli([(1196, 1004), (1262, 1012), (1290, 925), (1264, 838), (1198, 848), (1160, 925)], CROMO, 40, 24); A.poli([(1264, 1014), (1300, 990), (1312, 925), (1300, 858), (1266, 836), (1276, 925)], LENTE, 18, 10, emis=.8); optica(A, (1293, 925), 11, 52)
    A.disco((1148, 1036), 34, CROMO, 12); A.disco((1148, 1036), 25, PRETO, 4, ao=0)
    A.tubo([(1140, 985), (1168, 1120), (1128, 1268), (1060, 1300), (960, 1285)], 12.5, CROMO, ao=.6); A.tubo([(1052, 1300), (940, 1280)], 19, FOSCO); A.barra((1066, 1318), (1040, 1270), 34, CROMO, 10)
    A.tubo([(1090, 1292), (1030, 1262), (960, 1248)], 6, CROMO); A.tubo([(1072, 1290), (1150, 1180), (1178, 1040), (1130, 900)], 5, FOSCO)
    A.retrovisor((1078, 1306), (1010, 1388), 96, 56, 12, CROMO_ESC)
    A.tubo([(1165, 835), (1212, 802)], 7, CROMO); A.disco((1215, 800), 20, LENTE_A, 12); A.tubo([(262, 625), (262, 592)], 7, CROMO); A.disco((262, 586), 17, LENTE_A, 10)
    return A.final()


# 2 · trail alta, tanque grande, para-lama alto, bolha
def trail(S=1.0):
    A = Arte(S); P = pintura((.030, .155, .72)); G = pintura((.46, .49, .53), .9, .09); E, D = (0, 325), (1385, 342); A.farol = (1290, 925)
    A.garfo((1085, 1000), (1372, 342), 22, mat_sup=CROMO_ESC); A.tubo([(1090, 1010), (1040, 1105), (900, 1140)], 10, FOSCO)
    A.roda(E, 325, 236, "raiada", ALU, disco=112, pneu="trail", cubo=44); A.roda(D, 342, 272, "raiada", ALU, disco=124, pneu="trail", cubo=36)
    # quadro tubular, vão
    A.tubo([(1100, 930), (1010, 640), (965, 330), (880, 235), (600, 240), (505, 320)], 18, PRETO)
    A.tubo([(1080, 880), (800, 800), (520, 735), (250, 760), (-40, 880)], 15, PRETO); A.tubo([(505, 320), (500, 560), (470, 730), (180, 800)], 15, PRETO)
    fundo_vao(A, [(500, 740), (960, 780), (975, 560), (930, 300), (560, 270), (470, 420)])
    # para-lama traseiro + suporte de placa
    A.poli([(-60, 850), (-220, 800), (-330, 660), (-395, 560, 1), (-368, 548, 1), (-290, 640), (-190, 735), (-40, 760), (120, 750), (140, 800)], FOSCO, 14, 6)
    A.poli([(-330, 862, 1), (-268, 885), (-240, 845), (-300, 818, 1)], LENTE_V, 10)
    # balança e amortecedor
    A.barra((-34, 325), (520, 400), 58, ALU, 14, sulcos=[([(60, 338), (430, 388)], 22, 5)]); A.barra((-60, 325), (40, 330), 70, ALU_CLARO, 12); A.disco((0, 325), 24, FERRO, 8)
    A.mola((500, 640), (440, 430), 62, 8, ALU_CLARO, 13)
    recheio(A, (500, 420, 930, 730), 20, 9); A.barra((470, 560), (600, 600), 90, FOSCO, 16); A.tubo([(700, 640), (620, 660), (560, 640)], 24, FOSCO)
    # motor monocilíndrico em pé
    A.poli([(520, 470), (620, 505), (790, 500), (890, 440), (900, 330), (830, 262), (640, 250), (540, 300)], MOTOR, 24, 16)
    A.aletas((752, 548), 176, 120, 8, 7, FERRO, MOTOR); A.aletas((768, 640), 190, 66, 8, 3, ALU, MOTOR); A.poli([(690, 668), (700, 722), (780, 740), (858, 714), (866, 664), (780, 656)], ALU, 18, 10)
    for q in ((716, 692), (842, 690)): A.parafuso(q, 8)
    A.disco((668, 392), 122, ALU, 26, ao=.8, ao_r=18); A.disco((668, 392), 94, ALU_CLARO, 14, ao=.4); A.anel((668, 392), 72, 5, FERRO, ao=.2)
    for i in range(8): t = i * math.pi / 4 + .2; A.parafuso((668 + 108 * math.cos(t), 392 + 108 * math.sin(t)), 6)
    A.disco((842, 352), 58, ALU, 16, ao=.7); A.disco((842, 352), 36, FERRO, 8, ao=.4); A.tubo([(905, 640), (960, 560), (930, 470)], 14, FOSCO)
    # escape: curva pela frente, sobe e termina alto
    A.tubo([(852, 662), (930, 640), (952, 540), (935, 380), (850, 262), (700, 232), (560, 300), (470, 470), (380, 590)], 21, CROMO_ESC, ao=.8, ao_r=14)
    A.poli([(340, 560), (410, 596), (385, 688), (160, 792), (-170, 892), (-226, 868), (-224, 806), (-140, 758), (120, 648)], FOSCO, 34, 22, sulcos=[(curva([(330, 640), (90, 742), (-160, 826)], False), 5, 5)])
    A.poli([(-176, 884, 1), (-228, 876), (-236, 820), (-196, 792, 1), (-160, 800, 1), (-146, 868, 1)], ALU, 12, 6); A.disco((-224, 842), 19, M((.01, .01, .01), 1, .1, .3), 4, ao=.3)
    A.barra((360, 650), (240, 700), 60, ALU, 10, sulcos=[([(345, 654), (255, 694)], 8, 4)])
    # protetor de motor e pedaleira
    A.poli([(560, 246), (880, 236), (965, 330), (1000, 470, 1), (975, 480, 1), (925, 350), (850, 275), (570, 285)], ALU, 12, 5)
    A.barra((470, 330), (560, 322), 18, FERRO, 6); A.tubo([(560, 322), (610, 326)], 13, FOSCO)
    # bagageiro, rabeta e banco em dois níveis
    A.tubo([(100, 930), (-80, 990), (-300, 1012), (-330, 985), (-200, 935), (0, 890)], 12, FOSCO); A.tubo([(-90, 990), (-70, 925)], 9, FOSCO); A.tubo([(-200, 1005), (-190, 940)], 9, FOSCO)
    A.poli([(-270, 922), (-120, 946), (80, 900), (250, 828), (400, 760), (360, 735, 1), (210, 770), (20, 822), (-150, 858), (-262, 880)], G, 18, 10)
    A.poli([(-70, 958), (60, 968), (190, 905), (320, 858), (470, 858), (560, 905), (610, 900, 1), (560, 800), (470, 752, 1), (350, 768), (190, 826), (40, 892), (-60, 925)], COURO, 32, 18, sulcos=[(curva([(180, 905), (205, 850), (215, 815)], False), 5, 6)])
    # tanque grande com aletas laterais
    tampa(A, (700, 1040), 60, 22, FERRO)
    A.poli([(478, 762), (540, 900), (640, 1004), (780, 1060), (930, 1070), (1050, 1030), (1110, 930), (1085, 800), (1045, 620, 1), (985, 572, 1), (880, 650), (700, 720), (560, 738)], P, 46, 66,
           sulcos=[(curva([(560, 842), (760, 838), (900, 770), (1015, 628)], False), 5, 6)],
           tinta=[([("poli", curva([(640, 962), (800, 1000), (960, 990), (1080, 940), (1078, 914), (950, 958), (800, 966), (650, 930)]), 1)], (.015, .02, .03)), ([("poli", curva([(925, 742), (1070, 846), (1048, 700), (1000, 626)]), 1)], (.015, .02, .03))])
    A.poli([(900, 1048), (1040, 1058), (1190, 1032), (1262, 985), (1240, 912), (1170, 846), (1120, 790), (1070, 640), (1038, 606, 1), (1052, 700), (1072, 820), (1060, 935), (1000, 1010)], G, 26, 22, sulcos=[(curva([(1060, 1010), (1150, 960), (1180, 880)], False), 4, 5)])
    A.disco((1090, 975), 26, FOSCO, 10)
    # farol, bico e bolha
    A.poli([(1090, 1030, 1), (1132, 1180), (1122, 1318), (1146, 1330), (1212, 1230), (1290, 1030, 1), (1200, 1000)], VIDRO, 8, 10, ao=.2); A.tubo([(1122, 1318), (1146, 1330), (1212, 1230), (1290, 1030)], 5, FOSCO, ao=0)
    A.poli([(1170, 1060), (1262, 1052), (1318, 990), (1322, 905), (1270, 850), (1185, 850), (1160, 950)], FOSCO, 26, 18)
    A.poli([(1232, 1010), (1296, 990), (1314, 925), (1290, 872), (1236, 880), (1214, 945)], LENTE, 18, 12, emis=.7); optica(A, (1270, 938), 26, 42)
    # garfo, para-lama alto, freio
    A.garfo((1098, 985), (1385, 342), 26, mat_sup=CROMO, mat_inf=ALU, corte=.42); A.barra((1098, 880), (1170, 905), 44, FOSCO, 12)
    for i in range(6): q = np.array((1098, 985.)) + (np.array((1385, 342.)) - np.array((1098, 985.))) * (.30 + .03 * i); A.tubo([q - (8, 4), q + (10, 4)], 24, FOSCO, ao=.4, ao_r=5)
    A.poli([(1050, 560, 1), (1120, 660), (1240, 738), (1380, 762), (1530, 748), (1668, 678, 1), (1540, 702), (1400, 704), (1296, 670), (1215, 618), (1130, 535, 1)], P, 20, 14)
    A.pinca(D, 160, 106, FERRO); A.tubo([(1340, 440), (1290, 700), (1180, 880)], 6, FOSCO)
    # guidão, protetor de mão, retrovisor
    A.tubo([(1098, 1000), (1085, 1082), (1010, 1140), (880, 1128)], 12, FOSCO); A.tubo([(985, 1140), (868, 1124)], 18, BORRACHA); A.poli([(1000, 1186), (1062, 1178), (1078, 1120), (1030, 1082), (985, 1088)], FOSCO, 16, 10)
    A.retrovisor((1010, 1150), (962, 1322), 84, 110, 80); A.poli([(1060, 1120), (1140, 1150), (1160, 1090), (1090, 1060)], FOSCO, 12)
    A.tubo([(1165, 850), (1182, 800)], 7, FOSCO); A.disco((1182, 796), 18, LENTE_A, 10)
    return A.final()


# 3 · naked moderna, 4 coletores à mostra, farol facetado, escape curto embaixo
def naked(S=1.0):
    A = Arte(S); P = pintura((.060, .070, .090), 1.1); Z = (.02, .22, .95); E, D = (0, 315), (1435, 300); A.farol = (1318, 812)
    A.garfo((1130, 925), (1420, 300), 25, True, OURO, CROMO)
    A.roda(E, 315, 216, "liga", PRETO, MOTOR, 118, 5, 90); A.roda(D, 300, 216, "liga", PRETO, MOTOR, 148, 5, 54)
    fundo_vao(A, [(470, 760), (1010, 800), (1120, 640), (1080, 300), (960, 180), (560, 180), (430, 380)])
    A.poli([(420, 560), (560, 700), (640, 560), (600, 360), (520, 250), (430, 300)], MOTOR, 24, 10)                                   # quadro central
    # balança de alumínio
    A.poli([(-60, 345), (120, 392), (440, 440), (520, 380), (470, 300), (120, 268), (-60, 278)], ALU, 20, 14, furos=[("poli", curva([(150, 355), (380, 385), (400, 335), (150, 310)]))]); A.disco((0, 315), 26, FERRO, 9)
    recheio(A, (560, 520, 1010, 740), 22, 21); A.barra((600, 660), (790, 690), 70, FERRO, 16); A.tubo([(520, 700), (640, 560), (700, 480)], 22, FERRO); A.poli([(470, 720), (640, 742), (980, 745), (1120, 800), (1130, 750), (1000, 690), (760, 690), (560, 640), (480, 660)], MOTOR, 18, 10)
    # motor: bloco preto inclinado, cabeçote, tampa de embreagem
    A.poli([(560, 470), (700, 545), (960, 510), (1015, 380), (960, 235), (800, 190), (600, 200), (530, 320)], MOTOR, 26, 16)
    A.aletas((868, 560), 222, 130, 22, 5, MOTOR, FOSCO, esp=.7); A.poli([(820, 640), (865, 735), (1000, 700), (1040, 610), (950, 590)], FERRO, 22, 14)
    for q in ((870, 702), (985, 672)): A.parafuso(q, 9)
    A.disco((690, 372), 126, FERRO, 26, ao=.85, ao_r=18); A.disco((690, 372), 92, MOTOR, 14, ao=.4); A.disco((690, 372), 28, FERRO, 10)
    for i in range(9): t = i * 2 * math.pi / 9; A.parafuso((690 + 109 * math.cos(t), 372 + 109 * math.sin(t)), 6)
    A.disco((895, 330), 66, FERRO, 18, ao=.8); A.disco((895, 330), 42, MOTOR, 9, ao=.4)
    # radiador
    A.poli([(1060, 720, 1), (1118, 700, 1), (1080, 420, 1), (1030, 440, 1)], FOSCO, 8, sulcos=[([(1042 + i * .3, 460 + i * 17), (1100, 452 + i * 17)], 4, 4) for i in range(14)])
    # quatro coletores, em leque
    for i in range(4):
        dx = 34 * i; A.tubo([(992 - dx * .10, 640 - i * 12), (1092 - dx * .85, 588 - i * 14), (1098 - dx, 430), (1040 - dx, 262), (930 - dx * .9, 178 - i * 2), (790, 152)], 19, CROMO, ao=.8, ao_r=9)
        A.disco((1000 - dx * .12, 636 - i * 12), 24, FERRO, 8, ao=.5)
    A.poli([(820, 196), (860, 160), (820, 116), (640, 112), (560, 140), (560, 190), (640, 208)], CROMO_ESC, 26, 14)
    # ponteira curta e larga, atrás do motor
    A.poli([(600, 128), (640, 190), (540, 260), (250, 372), (40, 418), (12, 372), (30, 292), (210, 220), (470, 130)], ALU, 46, 34, sulcos=[(curva([(560, 170), (290, 275), (50, 345)], False), 5, 6)], ao=.85, ao_r=22)
    A.poli([(48, 420, 1), (4, 398), (6, 310), (34, 286, 1), (74, 290, 1), (90, 396, 1)], PRETO, 14, 6); A.disco((26, 352), 27, M((.01, .01, .012), 1, .1, .3), 5)
    A.poli([(540, 262), (350, 340), (330, 310), (520, 225)], FOSCO, 10, 4)
    # pedaleira
    A.poli([(430, 480, 1), (520, 500, 1), (500, 400), (455, 300), (400, 320), (420, 400)], ALU, 12, 6); A.tubo([(440, 330), (520, 326)], 13, FOSCO)
    # rabeta afiada, placa suporte, banco
    A.poli([(-60, 820), (-160, 730), (-232, 620, 1), (-205, 606, 1), (-120, 690), (20, 760)], FOSCO, 12, 4)
    A.poli([(-210, 905, 1), (-70, 925), (120, 872), (320, 790), (470, 740), (440, 690, 1), (260, 712), (60, 770), (-90, 835), (-200, 880, 1)], P, 24, 20, sulcos=[(curva([(-120, 886), (90, 828), (330, 742)], False), 4, 5)],
           tinta=[([("poli", curva([(-60, 846), (100, 806), (300, 736), (460, 700), (250, 705), (60, 765)]), 1)], Z)])
    A.poli([(-216, 906, 1), (-170, 912), (-160, 866), (-204, 880, 1)], LENTE_V, 8)
    A.poli([(-110, 944), (30, 958), (170, 898), (300, 812), (420, 792), (520, 822, 1), (505, 760, 1), (380, 752), (240, 790), (90, 862), (-60, 914)], COURO, 26, 16, sulcos=[(curva([(170, 890), (186, 840)], False), 5, 6)])
    A.tubo([(-60, 918), (60, 900), (150, 852)], 10, FOSCO)
    # tampa lateral + tanque musculoso + aletas do radiador
    A.poli([(380, 742), (500, 760), (570, 690), (520, 580, 1), (430, 600), (360, 690)], FOSCO, 18, 14)
    tampa(A, (720, 976), 64, 12, FERRO)
    A.poli([(470, 772), (530, 872), (640, 952), (790, 985), (950, 962), (1070, 900), (1110, 830), (1050, 742), (900, 712), (740, 742), (600, 735), (500, 736)], P, 50, 74,
           sulcos=[(curva([(520, 800), (680, 838), (860, 820), (1060, 845)], False), 5, 7)], tinta=[([("poli", curva([(520, 792), (690, 828), (860, 808), (1060, 838), (1040, 740), (880, 700), (700, 735)]), 1)], Z)])
    A.poli([(930, 800, 1), (1120, 850), (1208, 790), (1190, 690), (1120, 560, 1), (1072, 600), (1010, 690)], P, 24, 26, tinta=[([("poli", curva([(1000, 720), (1180, 760), (1190, 690), (1120, 560), (1060, 590)]), 1)], Z)], sulcos=[(curva([(990, 752), (1130, 775), (1190, 742)], False), 4, 5)])
    # frente
    A.garfo((1140, 925), (1435, 300), 28, True, OURO, CROMO, .60); A.pinca(D, 158, 122, FERRO)
    A.poli([(1180, 452, 1), (1240, 545), (1340, 612), (1450, 626), (1545, 596), (1606, 552, 1), (1510, 562), (1410, 550), (1322, 502), (1254, 430, 1)], P, 20, 14)
    A.barra((1130, 840), (1215, 868), 44, FOSCO, 12); A.barra((1180, 735), (1262, 768), 40, FOSCO, 12)
    A.poli([(1150, 935), (1225, 952), (1290, 930), (1300, 890, 1), (1220, 880), (1160, 890)], FOSCO, 14, 8)
    A.poli([(1170, 915, 1), (1262, 928), (1335, 880), (1372, 800), (1352, 715), (1290, 655, 1), (1236, 690), (1222, 770), (1190, 840)], P, 26, 24, sulcos=[(curva([(1250, 905), (1262, 800), (1268, 690)], False), 4, 5)])
    A.poli([(1282, 880, 1), (1338, 862), (1366, 800), (1346, 728, 1), (1292, 738), (1276, 800)], LENTE, 18, 12, emis=.7); optica(A, (1322, 825), 24, 30); optica(A, (1320, 765), 18, 18, .6)
    A.tubo([(1142, 925), (1130, 985), (1072, 1012), (960, 985)], 12, FOSCO); A.tubo([(1062, 1012), (948, 982)], 18, BORRACHA); A.barra((1080, 1030), (1066, 985), 34, FOSCO, 10); A.tubo([(1092, 1020), (1010, 985), (960, 950)], 6, ALU)
    A.retrovisor((1076, 1024), (1010, 1130), 106, 66, 14); A.barra((1232, 722), (1200, 705), 22, FOSCO, 8); A.disco((1194, 702), 13, LENTE_A, 10)
    return A.final()


# 4 · esportiva larga, carenada e bolhuda
def esportiva(S=1.0):
    A = Arte(S); P = pintura((.016, .050, .165), 1.1, .05); G = (.20, .235, .29); E, D = (0, 318), (1480, 300); A.farol = (1552, 742)
    A.garfo((1225, 820), (1466, 300), 28, True, FERRO, CROMO)
    A.roda(E, 318, 216, "liga", FERRO, ALU, 112, 3, 90); A.roda(D, 300, 216, "liga", FERRO, ALU, 156, 3, 30)
    fundo_vao(A, [(260, 690), (560, 640), (1000, 700), (1180, 820), (1280, 600), (1060, 160), (420, 160), (240, 420)])
    # quadro/balança
    A.poli([(-58, 350), (120, 400), (420, 450), (520, 380), (470, 270), (120, 258), (-58, 282)], ALU, 22, 16, sulcos=[(curva([(40, 330), (420, 372)], False), 26, 7)]); A.disco((0, 318), 28, FERRO, 10)
    A.poli([(300, 620), (480, 720), (640, 560), (620, 330), (500, 190), (380, 260), (420, 440)], MOTOR, 26, 14); [A.parafuso(q, 10) for q in ((470, 600), (520, 430), (470, 290))]
    A.poli([(330, 540), (410, 560), (470, 440), (440, 320), (380, 300), (390, 420)], ALU, 14, 8)
    A.poli([(-20, 640), (-150, 620), (-250, 560), (-372, 440, 1), (-350, 428, 1), (-230, 520), (-60, 570), (60, 600)], FOSCO, 12, 4)
    # ponteira enorme e cônica
    A.tubo([(640, 200), (480, 222), (330, 280)], 36, CROMO_ESC, ao=.8)
    A.poli([(310, 218), (372, 300), (300, 372), (-190, 600), (-292, 612), (-330, 560), (-322, 470), (-250, 420), (200, 232)], PRETO, 62, 46, ao=.9, ao_r=24)
    A.poli([(300, 372, 1), (378, 306), (322, 214), (236, 222, 1), (246, 300)], ALU_CLARO, 26, 14)
    A.poli([(-196, 604, 1), (-296, 618), (-344, 560), (-334, 466), (-262, 420, 1), (-212, 470), (-192, 540)], ALU_CLARO, 26, 16); A.disco((-322, 520), 30, M((.01, .01, .012), 1, .1, .3), 6)
    # rabeta com corcova
    A.poli([(-345, 676, 1), (-290, 770), (-180, 872), (-40, 928), (110, 925), (205, 862), (270, 772), (380, 660), (470, 560), (430, 490, 1), (300, 540), (150, 590), (0, 622), (-180, 640), (-320, 652, 1)], P, 56, 62,
           sulcos=[(curva([(-290, 712), (-120, 742), (80, 728), (280, 640), (410, 540)], False), 5, 7)], tinta=[([("poli", curva([(-300, 690), (-100, 722), (90, 706), (280, 615), (430, 520), (430, 480), (200, 560), (-100, 600), (-340, 640)]), 1)], G)])
    A.poli([(-348, 678, 1), (-300, 752), (-262, 742), (-270, 690), (-318, 656, 1)], LENTE_V, 14, 6); A.disco((-170, 668), 24, LENTE_A, 12)
    # banco baixo
    A.poli([(170, 790), (230, 812), (360, 772), (480, 760), (575, 738), (560, 690), (440, 670), (290, 700), (190, 748)], COURO, 26, 16)
    # tanque largo e redondo
    tampa(A, (800, 930), 70, 2, FERRO)
    A.poli([(520, 726), (560, 820), (660, 905), (800, 936), (940, 912), (1070, 840), (1120, 770), (1000, 690), (820, 600), (700, 545), (600, 548), (540, 620)], P, 66, 88, sulcos=[(curva([(580, 640), (740, 720), (930, 790), (1080, 826)], False), 4, 5)])
    # faixa do quadro
    A.poli([(590, 560), (700, 560), (860, 660), (1060, 790), (1170, 800), (1130, 720), (960, 640), (760, 500), (640, 470)], FOSCO, 22, 12)
    # para-lama dianteiro envolvente (antes da carenagem)
    A.pinca(D, 172, 132, FERRO); A.garfo((1235, 800), (1480, 300), 30, True, FERRO, CROMO, .62)
    A.poli([(1196, 330, 1), (1262, 470), (1370, 576), (1500, 612), (1634, 572), (1748, 448, 1), (1668, 474), (1580, 470), (1508, 420), (1462, 372), (1400, 392), (1300, 336, 1)], P, 34, 34, sulcos=[(curva([(1250, 420), (1390, 520), (1540, 540), (1690, 480)], False), 4, 5)])
    # carenagem: bojo único do bico à quilha
    corpo = [(700, 560, 1), (820, 668), (980, 760), (1120, 862), (1250, 1000), (1330, 1010), (1440, 948), (1560, 835), (1638, 715), (1640, 660, 1), (1560, 625), (1440, 610), (1330, 560), (1262, 470), (1205, 330), (1130, 190), (1010, 120), (720, 112), (500, 150), (330, 222, 1), (420, 280), (560, 330), (640, 440)]
    A.poli(corpo, P, 74, 120, ao=.85, ao_r=26,
           sulcos=[(curva([(1120, 862), (1250, 800), (1400, 770), (1620, 690)], False), 5, 7), (curva([(700, 560), (900, 520), (1080, 560), (1230, 640), (1430, 612)], False), 5, 7), (curva([(640, 300), (860, 250), (1060, 290), (1170, 370)], False), 4, 6)],
           tinta=[([("poli", curva([(640, 440), (800, 400), (980, 330), (1200, 330), (1130, 190), (1010, 100), (700, 90), (330, 210), (420, 280), (560, 330)]), 1)], G), ([("tubo", curva([(640, 452), (800, 412), (980, 342), (1205, 344)], False), 5, 1)], (.25, .55, 1.0))])
    # saídas de ar (guelras)
    esc = M((.008, .010, .016), 1, .25, .2)
    A.poli([(1030, 590), (1105, 668), (1172, 660), (1180, 560), (1120, 440), (1050, 420), (1075, 510)], esc, 12, -14, ao=0); A.anel((1300, 1), 1, .5, esc, ao=0)
    A.poli([(1046, 590), (1108, 655), (1150, 650), (1112, 600), (1090, 520), (1062, 440), (1052, 430), (1080, 520)], P, 12, 10, ao=.5)
    A.poli([(880, 250), (1010, 260), (1080, 300), (1050, 220), (940, 190), (860, 200)], esc, 10, -8, ao=0)
    [A.parafuso(q, 9, FERRO) for q in ((760, 520), (1210, 600), (720, 180), (1120, 260), (1010, 700))]
    # farol vertical + entrada de ar, bolha
    A.poli([(1480, 862), (1560, 800), (1622, 712), (1606, 676, 1), (1530, 692), (1482, 742), (1464, 800)], LENTE, 26, 20, emis=.7); optica(A, (1532, 790), 34, 30); optica(A, (1560, 724), 28, 22); A.poli([(1400, 705), (1468, 722), (1500, 672), (1440, 650), (1392, 662)], LENTE_A, 12, 6)
    A.poli([(1228, 978, 1), (1080, 1118), (1150, 1136), (1300, 1072), (1420, 962, 1), (1330, 1000)], VIDRO, 14, 22, ao=.2); A.tubo([(1084, 1118), (1152, 1136), (1300, 1073), (1418, 963)], 5, FOSCO, ao=0)
    # semiguidão e retrovisor
    A.tubo([(1215, 880), (1140, 892), (1040, 850)], 12, FOSCO); A.tubo([(1140, 892), (1030, 846)], 18, BORRACHA); A.tubo([(1150, 886), (1080, 830), (1040, 800)], 6, ALU)
    A.poli([(1128, 1030), (1150, 1092), (1240, 1100), (1290, 1056), (1250, 1018), (1180, 1006)], P, 22, 18, ao=.7); A.tubo([(1240, 1020), (1290, 975)], 12, FOSCO)
    A.tubo([(390, 330), (480, 326)], 14, FOSCO)
    return A.final()


# 5 · naked clássica: farol redondo, 4 cilindros, dois amortecedores, dois relógios
def classica(S=1.0):
    A = Arte(S); P = pintura((.62, .67, .74), 1.0); Z = (.018, .14, .74); E, D = (0, 312), (1410, 300); A.farol = (1252, 862)
    A.garfo((1112, 960), (1396, 300), 24, False, CROMO, ALU)
    A.roda(E, 312, 216, "liga", FERRO, ALU, 120, 5, 90); A.roda(D, 300, 216, "liga", FERRO, ALU, 148, 5, 54)
    # quadro duplo berço
    A.tubo([(1110, 880), (1048, 620), (1010, 300), (930, 178), (620, 170), (470, 250), (430, 420), (430, 660)], 17, PRETO); A.tubo([(1100, 840), (800, 760), (440, 690), (120, 730), (-90, 800)], 16, PRETO)
    fundo_vao(A, [(440, 720), (1040, 780), (1020, 420), (960, 220), (560, 200), (440, 380)])
    A.barra((-40, 312), (470, 372), 62, ALU, 16, sulcos=[([(60, 324), (400, 363)], 24, 5)]); A.barra((-56, 312), (30, 318), 74, ALU_CLARO, 14); A.disco((0, 312), 26, FERRO, 9)
    # amortecedor duplo com reservatório
    A.tubo([(262, 705), (72, 392)], 15, CROMO); A.mola((240, 668), (104, 444), 60, 10, OURO, 13); A.tubo([(266, 712), (236, 660)], 27, FERRO); A.disco((266, 712), 20, FERRO, 8); A.disco((70, 388), 20, FERRO, 8)
    A.tubo([(300, 690), (330, 610)], 20, OURO)
    recheio(A, (470, 440, 960, 740), 20, 33)
    # motor em linha com aletas e tampas redondas
    A.poli([(545, 450), (660, 505), (860, 500), (965, 400), (950, 262), (860, 200), (600, 196), (530, 300)], MOTOR, 24, 16)
    A.aletas((812, 552), 250, 130, 10, 8, FERRO, MOTOR); A.aletas((832, 650), 262, 56, 10, 3, ALU, MOTOR)
    A.poli([(706, 676), (716, 752), (820, 776), (950, 748), (968, 680), (840, 664)], ALU, 22, 14); [A.parafuso(q, 8) for q in ((738, 704), (840, 694), (940, 704))]
    A.disco((944, 716), 30, ALU_CLARO, 12)
    A.disco((690, 368), 118, ALU, 26, ao=.85, ao_r=18); A.disco((690, 368), 88, ALU_CLARO, 14, ao=.4); A.anel((690, 368), 60, 5, FERRO, ao=.2)
    for i in range(8): t = i * math.pi / 4; A.parafuso((690 + 103 * math.cos(t), 368 + 103 * math.sin(t)), 6)
    A.disco((870, 342), 62, ALU, 18, ao=.8); A.disco((870, 342), 40, ALU_CLARO, 10, ao=.4)
    # 4 carburadores
    for i in range(2): A.disco((640 - i * 8, 640 - i * 4), 34, FERRO, 12)
    A.barra((560, 640), (690, 655), 46, FERRO, 12)
    # quatro coletores cromados paralelos, 4 em 1
    for i in range(4):
        dx = 30 * i; A.tubo([(960 - i * 6, 655 - i * 10), (1048 - dx * .8, 610 - i * 12), (1064 - dx, 450), (1018 - dx, 275), (920 - dx * .9, 168 - i * 2), (780, 138)], 18, CROMO, ao=.8, ao_r=8)
        A.disco((962 - i * 8, 652 - i * 10), 23, ALU, 8, ao=.5)
    A.tubo([(800, 138), (560, 132), (430, 168)], 33, CROMO, ao=.8)
    A.tubo([(440, 164), (330, 208)], 34, CROMO, 50, ao=.8); A.tubo([(330, 208), (-130, 392)], 54, CROMO, ao=.85, ao_r=18); A.tubo([(-128, 391), (-176, 410)], 54, CROMO, 44); A.disco((-182, 412), 30, M((.01, .01, .012), 1, .1, .3), 6, ao=.3)
    A.barra((300, 292), (330, 180), 14, ALU, 5)
    A.poli([(380, 470, 1), (470, 480, 1), (470, 380), (430, 300), (380, 310), (390, 390)], ALU, 12, 6); A.tubo([(410, 322), (500, 318)], 13, FOSCO)
    # para-lama traseiro, lanterna, rabeta e banco
    A.poli([(-120, 800), (-210, 720), (-300, 560, 1), (-266, 540, 1), (-170, 650), (-20, 700), (200, 712), (220, 780)], FOSCO, 14, 6)
    A.poli([(-262, 800, 1), (-250, 858), (-140, 876), (40, 846), (230, 800), (420, 770), (440, 712, 1), (260, 706), (60, 742), (-120, 776), (-240, 776, 1)], P, 28, 24, sulcos=[(curva([(-200, 818), (60, 792), (380, 738)], False), 3, 4)],
           tinta=[([("poli", curva([(-240, 826), (-120, 824), (60, 792), (260, 752), (440, 735), (440, 715), (250, 728), (50, 762), (-130, 796), (-245, 800)]), 1)], Z)])
    A.poli([(-300, 818), (-262, 856, 1), (-244, 850, 1), (-246, 786, 1), (-284, 784)], LENTE_V, 14, 6)
    A.poli([(-170, 892), (-40, 918), (120, 900), (280, 836), (400, 818), (500, 838, 1), (498, 772, 1), (380, 766), (230, 794), (40, 846), (-140, 872)], COURO, 28, 18, sulcos=[(curva([(60 * i - 130, 905 - 7 * max(0, i - 3)), (60 * i - 124, 862 - 8 * max(0, i - 2))], False), 5, 5) for i in range(6)])
    A.tubo([(-190, 890), (-80, 878), (70, 850)], 10, CROMO)
    A.poli([(330, 700), (470, 742), (540, 690), (520, 560), (430, 520), (350, 580)], P, 20, 18, tinta=[([("tubo", curva([(345, 640), (440, 660), (530, 640)], False), 12, 1)], Z)])
    # tanque clássico em gota, com faixa
    tampa(A, (740, 978), 66, 8)
    A.poli([(470, 772), (510, 868), (620, 950), (780, 985), (940, 965), (1050, 905), (1086, 830), (1060, 762), (940, 742), (760, 752), (600, 742), (500, 742)], P, 52, 76,
           tinta=[([("poli", curva([(480, 800), (640, 880), (800, 905), (1000, 890), (1085, 840), (1075, 795), (980, 838), (800, 852), (650, 828), (500, 765)]), 1)], Z), ([("tubo", curva([(490, 776), (650, 812), (800, 834), (980, 820), (1070, 782)], False), 4, 1)], Z)])
    # frente: para-lama, garfo convencional, farol redondo, relógios, guidão
    A.poli([(1150, 430, 1), (1210, 530), (1310, 602), (1420, 620), (1530, 588), (1592, 536, 1), (1500, 548), (1400, 548), (1312, 504), (1240, 412, 1)], P, 20, 14, tinta=[([("tubo", curva([(1180, 470), (1280, 566), (1420, 596), (1560, 562)], False), 5, 1)], Z)])
    A.garfo((1124, 962), (1410, 300), 27, False, CROMO, ALU_CLARO, .50); A.pinca(D, 158, 122, FERRO)
    A.barra((1112, 880), (1200, 918), 40, PRETO, 12); A.barra((1150, 765), (1238, 804), 40, PRETO, 12)
    A.poli([(1170, 962), (1232, 965), (1262, 862), (1234, 758), (1172, 764), (1126, 862)], PRETO, 44, 28); A.forma([("poli", curva([(1232, 966), (1272, 940), (1288, 862), (1274, 784), (1234, 756), (1246, 862)]), 1)], CROMO, 14, 6)
    A.poli([(1246, 950), (1276, 925), (1290, 862), (1278, 798), (1248, 774), (1256, 862)], LENTE, 16, 12, emis=.8); optica(A, (1272, 862), 12, 58)
    for dx in (0, 46): A.disco((1120 + dx, 1012 + dx * .18), 40, CROMO, 12, ao=.6); A.disco((1120 + dx, 1012 + dx * .18), 30, PRETO, 4, ao=0)
    A.tubo([(1118, 965), (1110, 1030), (1050, 1070), (930, 1042)], 12, CROMO); A.tubo([(1040, 1070), (918, 1038)], 18, BORRACHA); A.barra((1062, 1086), (1048, 1040), 34, FOSCO, 10); A.tubo([(1072, 1076), (980, 1040), (930, 1004)], 6, ALU_CLARO)
    A.retrovisor((1056, 1082), (990, 1190), 108, 72, 12, CROMO_ESC); A.tubo([(1070, 1050), (1180, 900), (1140, 760)], 5, FOSCO)
    A.tubo([(1168, 790), (1194, 757)], 7, CROMO); A.disco((1196, 754), 20, LENTE_A, 12); A.tubo([(-110, 790), (-122, 746)], 7, CROMO); A.disco((-122, 740), 18, LENTE_A, 10)
    return A.final()


MOTOS = [custom, trail, naked, esportiva, classica]
NOMES = ["custom", "trail", "naked", "esportiva", "classica"]
VERSAO = 1


def moto(i, S=1.0, refaz=False):
    """Moto i (0..4) com cache em disco (float16)."""
    os.makedirs(f"{TMP}/cache", exist_ok=True); arq = f"{TMP}/cache/moto{i}_{S:.2f}.npz"
    if os.path.exists(arq) and not refaz and os.path.getmtime(arq) > os.path.getmtime(os.path.abspath(__file__)):
        z = np.load(arq); return {k: (z[k].astype(F32) if z[k].ndim else float(z[k])) if k != "farol" else tuple(z[k]) for k in z.files}
    m = MOTOS[i](S); np.savez(arq, **{k: np.asarray(v, np.float16) if k in ("A", "B", "C", "a", "em") else np.asarray(v) for k, v in m.items()}); return m


def tom(x):
    """curva de filme (evita estouro chapado)."""
    x = np.maximum(x, 0); x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14); return np.clip(x, 0, 1) ** (1 / 2.2)


def ilumina(m, kA=1.0, kB=1.0, kC=1.0, kE=1.0):
    return m["A"] * kA + m["B"] * kB + m["C"] * kC + m["em"][..., None] * np.array((.75, .9, 1.15), F32) * kE


# ---------- pano: cai sobre a silhueta, sem entregar a resposta ----------
PANO = M((.085, .135, .25), 1.1, .30, .20, grao=.03)

def faz_pano(i, S=.6):
    """Lona acetinada: contorno de cima = casco tensionado da silhueta; dobras que abrem para baixo e barriga entre os apoios."""
    m = moto(i, S); A = Arte(S); g = np.random.default_rng(40 + i); a = m["a"] > .5; h, w = a.shape
    xs = np.arange(w) / S + X0; tem = a.any(0); topo = np.where(tem, Y1 - a.argmax(0) / S, 0); ix = np.nonzero(tem)[0]; xe, xd = xs[ix[0]], xs[ix[-1]]
    P = [(x, y + 16) for x, y in zip(xs[ix], topo[ix])] + [(xe - 62, 34), (xd + 62, 34), (xe - 8, topo[ix[0]] * .72), (xd + 8, topo[ix[-1]] * .72)]
    P = sorted(P); casco = []                                          # casco superior (tensão do pano)
    for p in P:
        while len(casco) > 1 and (casco[-1][0] - casco[-2][0]) * (p[1] - casco[-2][1]) - (casco[-1][1] - casco[-2][1]) * (p[0] - casco[-2][0]) >= 0: casco.pop()
        casco.append(p)
    cx_, cy_ = np.array(casco).T; linha = np.interp(xs, cx_, cy_, 0, 0)
    for (x0, y0), (x1, y1) in zip(casco, casco[1:]):                   # barriga entre apoios, sem afundar dentro da moto
        v = x1 - x0
        if v > 120: k = np.clip((xs - x0) / v, 0, 1); linha = linha - np.where((xs > x0) & (xs < x1), min(120, v * .16) * 4 * k * (1 - k), 0)
    linha = np.maximum(linha, np.where(tem, topo + 8, 0)); linha = gf(linha, 14 * S); linha[(xs < xe - 60) | (xs > xd + 60)] = 0
    on = lambda n, s_: (lambda v: v / (np.abs(v).max() + 1e-6))(gf(g.standard_normal(n), s_, mode="wrap"))
    barra = 12 + 16 * (1 + on(w, 26 * S))                               # barra ondulada no chão
    yy = Y1 - (np.arange(h)[:, None] + .5) / S; aa = np.clip((linha[None] - yy) * S, 0, 1) * np.clip((yy - barra[None]) * S, 0, 1) * (linha > 40)[None]
    prof = np.clip((linha[None] - yy) / np.maximum(linha[None], 1), 0, 1)
    from scipy.ndimage import binary_fill_holes, binary_closing
    cheio = binary_fill_holes(binary_closing(np.pad(a, 60)[::1], iterations=int(40 * S)))[60:-60, 60:-60].astype(F32)
    H = gf(cheio, 62 * S) * 150 + gf(aa.astype(F32), 40 * S) * 60                      # volume: a moto estufa o pano
    apoios = [c for c in casco if c[1] > 250]; xa = np.array([c[0] for c in apoios]); esq, dir_ = xa.min(), xa.max(); base = (xe + xd) / 2
    Y = yy; nd = 30
    for j in range(nd):                                                                # dobras que nascem nos apoios e abrem até o chão
        bx = xe - 40 + (xd - xe + 80) * (j + .5 + g.uniform(-.38, .38)) / nd; ap = xa[np.argmin(np.abs(xa - bx) + g.uniform(0, 160, len(xa)))]
        tx = bx + (ap - bx) * g.uniform(.35, .85); ini = g.uniform(.02, .42); ht = float(np.interp(tx, xs, linha)) * (1 - ini)
        k = np.clip(1 - Y / max(ht, 60), 0, 1); xr = bx + (tx - bx) * (1 - k ** .8) + 16 * np.sin(Y / g.uniform(120, 220) + g.uniform(0, 6)) * k
        am = g.uniform(16, 46) * k ** .75 * np.clip((ht - Y) / 60, 0, 1); la = 9 + g.uniform(16, 34) * k; lado = g.uniform(.55, 1.8)
        dx = xs[None] - xr; H = H + am * np.exp(-np.abs(dx / np.where(dx > 0, la * lado, la)) ** 1.7)
    for (x0, y0), (x1, y1) in zip(apoios, apoios[1:]):                                 # pregas penduradas entre os apoios
        v = x1 - x0
        if v < 150: continue
        for q in range(4):
            k = np.clip((xs - x0) / v, 0, 1); cat = y0 + (y1 - y0) * k - (min(120, v * .16) + 34 + q * g.uniform(44, 62) + q * q * 9) * 4 * k * (1 - k) - 10
            H = H + (20 - 3 * q) * np.sin(np.pi * k)[None] ** .7 * np.exp(-np.abs((Y - cat[None]) / (13 + 4 * q)) ** 1.8)
    H = gf(H, 3.5 * S) + gf(g.standard_normal((h, w)), (34 * S, 9 * S)) * 14
    borda = np.clip(linha[None] - yy, 0, 60); H = H + np.sqrt(np.maximum(60 ** 2 - (60 - borda) ** 2, 0))
    A.compoe((0, 0, w, h), aa.astype(F32), (H * S).astype(F32), PANO, None, 0, 1, 0, 2.2)
    for L in A.L: L *= (aa * (.45 + .55 * np.clip(yy / 420, 0, 1)))[..., None].astype(F32) / np.maximum(1, 1)
    fx, fy = m["farol"]; d = np.sqrt((xs[None] - fx + 20) ** 2 + (yy - fy) ** 2); dob = np.gradient(gf(H, 2 * S), axis=1) * S
    T = (np.exp(-(d / 95) ** 2) * 1.5 + np.exp(-(d / 240) ** 1.4) * .62 + np.exp(-d / 420) * .16) * np.clip(.85 + dob * .5, .3, 1.5) * aa
    return dict(A=A.L[0], B=A.L[1], C=A.L[2], a=aa.astype(F32), em=T.astype(F32), S=S, farol=m["farol"])


def pano(i, S=.6):
    arq = f"{TMP}/cache/pano{i}_{S:.2f}.npz"
    if os.path.exists(arq) and os.path.getmtime(arq) > os.path.getmtime(os.path.abspath(__file__)):
        z = np.load(arq); return {k: (z[k].astype(F32) if z[k].ndim else float(z[k])) if k != "farol" else tuple(z[k]) for k in z.files}
    m = faz_pano(i, S); np.savez(arq, **{k: np.asarray(v, np.float16) if k in ("A", "B", "C", "a", "em") else np.asarray(v) for k, v in m.items()}); return m


def folha(ids, S=.5, colunas=1, saida=None, com_pano=False):
    ims = []
    for i in ids:
      for m in ([pano(i, S), moto(i, S)] if com_pano else [moto(i, S)]):
        h, w = m["a"].shape; fundo = np.ones((h, w, 3), F32) * np.array((.012, .022, .045), F32) * (1 + 1.2 * np.exp(-((np.mgrid[0:h, 0:w][0] / h - .45) / .3) ** 2))[..., None]
        rgb = fundo * (1 - m["a"][..., None]) + ilumina(m, 1.1, 1.1, 1.0, .6); ims.append(Image.fromarray((tom(rgb) * 255).astype(np.uint8)))
    lin = math.ceil(len(ims) / colunas); f = Image.new("RGB", (ims[0].width * colunas, ims[0].height * lin))
    for k, im in enumerate(ims): f.paste(im, (k % colunas * im.width, k // colunas * im.height))
    saida = saida or f"{TMP}/motos.jpg"; f.save(saida, quality=92); return saida


if __name__ == "__main__":
    os.makedirs(TMP, exist_ok=True)
    if len(sys.argv) > 1: i = int(sys.argv[1]) - 1; print(folha([i], float(sys.argv[2]) if len(sys.argv) > 2 else .5, 1, f"{TMP}/moto{i + 1}.jpg"))
    else: print(folha(range(5), .4, 2, None, True))
