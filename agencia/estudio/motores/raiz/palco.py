#!/usr/bin/env python3
"""Palco fixo do Raiz (versão suave): muro azul-marinho quase liso, luz de poste, farol, moto parada e chão molhado.
O muro e a luz são assados uma vez; por quadro só se misturam ganhos, camadas, reflexo e acabamento."""
import sys
sys.dont_write_bytecode = True
from cenas import *
CW_ = LM; PE, BASE = HM, 1846; LIN_LIMAO = lin(LIMAO); FX = 800       # x do farol no quadro

def motos():
    """Motos paradas de perfil, desenhadas por estilo_9_motos (importado, não editado); cache próprio."""
    arq = f"{TMP}/motos.pkl"
    if os.path.exists(arq): return pickle.load(open(arq, "rb"))
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilos_mm")); import estilo_9_motos as E; E.TMP = TMP; out = {}
    for i, n in enumerate(E.NOMES):
        if n in ("custom", "esportiva"): continue
        m = E.MOTOS[i](.275); g = E.MOTOS[i](.36)["a"]; out[n] = dict(rgb=(m["A"] * .75 + m["B"] * 1.5 + m["C"] * .30).astype(F32), em=m["em"], a=m["a"], farol=m["farol"], sil=np.clip(g, 0, 1).astype(F32))
    pickle.dump(out, open(arq, "wb"), 4); return out
def amplia(a, w, h): return np.asarray(Image.fromarray(a.astype(F32)).resize((w, h), Image.BILINEAR))

def muro():
    """Reboco liso pintado de marinho, barra mais escura no pé e tijolo só na quina de cima. Devolve cor linear e relevo."""
    h, w = HM, LM; Y, X = np.mgrid[0:h, 0:w].astype(F32); X += X0; r = lambda e, k, *a: ruido(h, w, e, k, *a)
    desemp = r(260, 1, 4, .55, 1.5, .8); cor = lin((31, 46, 80)) * (.80 + .40 * desemp)[..., None] * (.94 + .12 * r(5, 2, 2))[..., None]; alt = (desemp - .5) * 7 + (r(46, 3, 4, .6, 1.6, .7) - .5) * 2.6 + (r(4, 4, 2, .8) - .5) * .9
    ba = sm(1497, 1500, Y + (r(60, 6, 2) - .5) * 2)[..., None]; cor = cor * (1 - ba * .42)                                     # barra pintada no pé do muro
    d = (X + 60) / 330 + Y / 250 + (r(120, 7, 5, .6) - .5) * .9; tj = sm(1.0, .985, d); bw, bh = 112, 50; fi = np.floor(Y / bh); u = X / bw + .5 * (fi % 2); ci = np.floor(u); fx, fy = (u - ci) * bw, (Y / bh - fi) * bh; b_ = np.minimum(np.minimum(fx, bw - fx), np.minimum(fy, bh - fy)) + (r(12, 8, 3) - .5) * 4; t = sm(3, 7, b_); hs = np.modf(np.abs(np.sin(ci * 127.1 + fi * 311.7)) * 43758.5)[0]
    tij = lin((74, 60, 66)) * (.7 + .5 * hs)[..., None] * t[..., None] + lin((34, 40, 56)) * (1 - t[..., None]); cor = cor * (1 - tj[..., None]) + tij * tj[..., None]; alt = alt * (1 - tj) + (t * 5 - 9) * tj; gy, gx = np.gradient(gf(alt, .8)); return cor, gx, gy

class Palco:
    def __init__(s):
        arq = f"{TMP}/palco.npz"
        if not os.path.exists(arq): s._assa(arq)
        z = np.load(arq); s.WP, s.WF, s.WR = (z[k] for k in "PFR"); h, w = 1920 - PE, CW_; yy, xx = np.mgrid[0:h, 0:w].astype(F32); s.yy, s.xx = yy, xx; n = ruido(h, w, 300, 71, 4, .5, 2.2, .35); f = ruido(h, w, 3.2, 72, 3, .8, 1.5, .6); g = ruido(h, w, 46, 73, 4, .6, 2.2, .5); s.n2 = g - .5; molh = .35 + .65 * sm(.40, .62, n)
        s.chao = lin((46, 58, 84)) * (.45 + 1.1 * f)[..., None] * (1 - .5 * molh)[..., None]; s.esp = (.07 + .20 * molh) * sm(0, 30, yy); X = xx + X0; s.gP = (.22 + .95 * np.exp(-((X - 800) / 330) ** 2) * np.exp(-yy / 230))[..., None] * np.array((.92, .97, 1.06), F32); s.gR = (1.9 * np.exp(-((X - FX - 170) / 230) ** 2 - ((yy - 150) / 80) ** 2))[..., None] * np.array((1, .93, .76), F32)
        s.M = motos(); Y, X = np.mgrid[0:480, 0:300].astype(F32); s.Yq, s.Xq = Y * 4 + 2, X * 4 + 2 + X0
        x = np.linspace(0, 1, 4096) ** 2 * 4; y = np.where(x < .72, x, .72 + .28 * (1 - np.exp(-(x - .72) / .28))); s.lut = (np.clip(y, 0, 1) ** (1 / 2.2) * 255).astype(F32); r = np.random.default_rng(5); s.grao = [np.round(gf(r.standard_normal((1920, 1080)).astype(F32), .6) * 3.3).astype(np.int16)[..., None] for _ in range(6)]
        yy, xx = np.mgrid[0:1920, 0:1200].astype(F32); xx += X0; s.Lc = (.86 + .14 * np.exp(-((xx - 620) / 520) ** 2 - ((yy - 620) / 620) ** 2))[..., None]        # luz que cai no conteúdo: quase plana, para a letra ficar limpa
        s.lamp = s._lampada(); s.fi = s._fios()
        u, v = s.Xq - 908, s.Yq - 88; q = np.hypot(u, v) + 1; cone = np.exp(-((np.arctan2(u, v) + .22) / .46) ** 2) * (v > -4) * np.exp(-q / 520) * .040; s.Gp = (cone + .42 * np.exp(-q / 26) + .05 * np.exp(-q / 150))[..., None] * np.array((.86, .95, 1.12), F32)
        u, v = s.Xq - FX - 4, s.Yq - (BASE - s.M["classica"]["farol"][1] * .275); q = np.hypot(u, v) + 1; fe = np.exp(-((np.arctan2(v, u) - .10) / .17) ** 2) * (u > 0) * np.exp(-q / 270) * .14 * sm(4, 60, q); ha = 2.2 * np.exp(-(q / 12) ** 2) + .34 * np.exp(-q / 24) + .045 * np.exp(-q / 120) + .12 * np.exp(-np.abs(v) / 2.4) * np.exp(-np.abs(u) / 110); s.Gr = (fe + ha)[..., None] * np.array((1.0, .94, .78), F32)
    def _assa(s, arq):
        cor, gx, gy = muro(); Y, X = np.mgrid[0:HM, 0:LM].astype(F32); X += X0; nz = 1 / np.sqrt(gx * gx + gy * gy + 1)
        def luz(px, py, z, alc, rel):
            lx, ly = px - X, py - Y; d = np.sqrt(lx * lx + ly * ly + z * z); nl = np.clip((-gx * lx * rel - gy * ly * rel + z) * nz / d, 0, None) / (z / d); return np.clip(nl, .3, 1.8) / (1 + (d / alc) ** 2) * (1 + (z / alc) ** 2)
        vi = 1 - .62 * np.clip(((X - 540) / 620) ** 2 * .9 + ((Y - 760) / 1150) ** 2, 0, 1)
        P = cor * (luz(900, 110, 330, 400, .75) * vi)[..., None] * np.array((1.95, 2.0, 2.05), F32) + cor * vi[..., None] * np.array((.13, .16, .23), F32); F = cor * (luz(330, 900, 800, 900, .7) * vi)[..., None] * np.array((.66, .66, .67), F32)
        R = cor * (luz(FX + 70, 1590, 60, 150, .10) * sm(FX - 260, FX + 200, X) * sm(1120, 1420, Y))[..., None] * np.array((3.6, 3.2, 2.5), F32); np.savez(arq, P=P.astype(F32), F=F.astype(F32), R=R.astype(F32))
    def _lampada(s):
        k = 3; im = Image.new("RGBA", (420 * k, 190 * k)); d = ImageDraw.Draw(im); P = lambda *p: [(x * k, y * k) for x, y in p]
        d.line(P((420, 10), (330, 46), (236, 62)), fill=(18, 27, 46, 255), width=10 * k, joint="curve"); d.line(P((420, 7), (330, 43), (236, 59)), fill=(64, 88, 128, 255), width=2 * k, joint="curve"); d.polygon(P((262, 50), (250, 40), (140, 52), (104, 74), (110, 84), (250, 80), (264, 70)), fill=(16, 24, 42, 255)); d.line(P((250, 41), (140, 53), (105, 74)), fill=(84, 112, 156, 255), width=2 * k); d.polygon(P((118, 83), (238, 79), (230, 88), (128, 92)), fill=(255, 255, 255, 254)); return np.asarray(im.resize((420, 190), Image.LANCZOS), F32) / 255
    def _fios(s):
        k = 3; im = Image.new("L", (LM * k, 200 * k)); d = ImageDraw.Draw(im); xs = np.linspace(0, 1, 60); [d.line([(x * LM * k, (a + (b - a) * x + q * 4 * x * (1 - x)) * k) for x in xs], fill=255, width=g) for a, b, q, g in ((84, 26, 62, 7), (46, 112, 46, 5))]; return np.asarray(im.resize((LM, 200), Image.BOX), F32)[..., None] / 255
    def facho(s, cx, cy, r): d = np.hypot(s.Xq - cx, (s.Yq - cy) * .86) / r; return .22 + .78 * np.exp(-(d / .95) ** 2)

    def cena(s, ce, est, L, t, moto="classica", sombra=None, extra=None):
        """est = {camada: 0..1}; L = ganhos P, F, R, facho, k (conteúdo inteiro) e km (moto). Devolve imagem em luz linear (1920, 1200, 3)."""
        img = np.empty((1920, CW_, 3), F32); gP, gF, gR, k = L.get("P", 1.), L.get("F", 1.), L.get("R", 1.), L.get("k", 1.); co = amplia(s.facho(*L["facho"]) + (.95 * np.exp(-((s.Xq + (s.Yq - 800) * .22 - L["passa"]) / 190) ** 2) if "passa" in L else 0), CW_, 1920)      # + clarão de farol que passa na rua
        if sombra is not None: co = co * (1 - .97 * sombra)
        for y in range(0, HM, 60):                                              # em faixas: cabe no cache do processador
            z = slice(y, min(HM, y + 60)); u = s.WF[z] * (co[z][..., None] * F32(gF)); u += s.WP[z] * (F32(gP) if sombra is None else (gP * (1 - .78 * sombra[z]))[..., None].astype(F32))
            if y > 1100: u += s.WR[z] * F32(gR)
            img[z] = u
        if extra: extra(img, t, k)
        ch = tuple(p["nome"] for p in ce.p if est.get(p["nome"], 0) >= 1)      # o que já assentou fica somado de uma vez
        if getattr(ce, "ch", None) != ch:
            A, C = np.zeros((1920, CW_, 1), F32), np.zeros((1920, CW_, 3), F32)
            for p in ce.p:
                if p["nome"] in ch: q, a = np.s_[p["y"]:p["y"] + p["A"].shape[0], p["x"] - X0:p["x"] - X0 + p["A"].shape[1]], p["A"][..., None]; C[q] = C[q] * (1 - a) + p["C"]; A[q] = A[q] * (1 - a) + a
            ys = np.flatnonzero(A.max((1, 2)) > 0); ce.ch, ce.ac = ch, (A, C, (ys[0], ys[-1] + 1) if len(ys) else (0, 0))
        A, C, (ya, yb) = ce.ac; k = F32(k)
        for y in range(ya, yb, 60): z = slice(y, min(yb, y + 60)); img[z] *= 1 - A[z] * k; img[z] += C[z] * s.Lc[z] * k
        for p in ce.p:
            v = est.get(p["nome"], 0.)
            if v <= 0 or v >= 1: continue
            fx = p["nome"] in L.get("fixo", ()); dy = 0 if fx else int(round(16 * (1 - v) ** 3)); m = F32(v) if fx else sm(0, .55, v * 1.55 - p["ordem"])[..., None]; q = np.s_[p["y"] + dy:p["y"] + dy + p["A"].shape[0], p["x"] - X0:p["x"] - X0 + p["A"].shape[1]]; img[q] = img[q] * (1 - p["A"][..., None] * m * k) + p["C"] * s.Lc[q] * (m * k)
        # fios e luminária
        img[:200] = img[:200] * (1 - .8 * s.fi); x = CW_ - 410; la = s.lamp[:, :410]; a = la[..., 3:]; lum = ((la[..., 3] > .99) & (la[..., 3] < .9985) & (la[..., 0] > .98))[..., None]; img[:190, x:] = img[:190, x:] * (1 - a) + np.where(lum, .03, la[..., :3] ** 2.2) * a * (.4 + .6 * gP) + lum * np.array((2.2, 2.5, 2.9), F32) * max(0., gP - .05)
        # chão molhado: reflexo curto, quase sem cor
        on = np.sin(s.yy * .22 + t * 2.4 + s.n2 * 9) * .5 + np.sin(s.yy * .09 - t * 1.4 + s.xx * .01); al = (PE - 4 - s.yy * 3.0 + s.n2 * 40 + on * (2 + s.yy * .03)).clip(0, PE - 1).astype(np.int32); jx = (s.xx + s.n2 * 30 + on * (1.5 + s.yy * .03)).clip(0, CW_ - 1).astype(np.int32)
        ref = gf(img[:PE:6, ::6], (11, 7, 0)); ref = ref[(al // 6).clip(0, ref.shape[0] - 1), (jx // 6).clip(0, ref.shape[1] - 1)]; l = ref.mean(2, keepdims=True); ref = np.minimum(l, .5) * .6 / np.maximum(l, 1e-4) * (l + (ref - l) * .45) * np.array((.86, .96, 1.14), F32); km = L.get("km", 1.); img[PE:] = s.chao * (s.gP * gP + s.gR * gR * km) + ref * s.esp[..., None]; img[PE - 8:PE + 6] *= np.abs(np.linspace(-1, 1, 14))[:, None, None] * .5 + .5
        if moto and km > 0:
            m = s.M[moto]; H_, W_ = m["a"].shape; e = .275; X_ = int(FX - X0 - (m["farol"][0] + 540) * e); Y_ = int(BASE - 1470 * e); a = m["a"][..., None] * F32(km); l = m["rgb"] * F32((.42 * gP + .34) * km); sh = np.exp(-((s.xx - X_ - W_ * .48) / (W_ * .36)) ** 4 - ((s.yy + PE - BASE) / 15) ** 2); img[PE:] *= (1 - .85 * km * sh)[..., None]
            y1 = BASE - 24; n = 1920 - y1; a0, a1 = max(0, X_), min(CW_, X_ + W_); kk = s.esp[y1 - PE:, a0:a1, None] * .8; ra, rf = a[::-1][:n, a0 - X_:a1 - X_], l[::-1][:n, a0 - X_:a1 - X_]; img[y1:, a0:a1] = img[y1:, a0:a1] * (1 - ra * kk) + rf * kk * .7
            b1 = min(1920, Y_ + H_); q, z = np.s_[Y_:b1, a0:a1], np.s_[:b1 - Y_, a0 - X_:a1 - X_]; img[q] = img[q] * (1 - a[z]) + l[z] + m["em"][z][..., None] * np.array((2.0, 1.95, 1.7), F32) * F32(gR * km)
        s.G = s.Gp * gP + s.Gr * (gR * km if moto else 0); return img

    def final(s, img, zoom=1.0, cx=540.0, cy=900.0, n=0):
        """Brilho de lente leve, câmera, curva suave e grão fino. Devolve uint8 1080x1920."""
        q = np.minimum(img[::4, ::4], 3); g = gf(q, (3, 3, 0)) * .55 + gf(q, (14, 14, 0)) * .45; g = np.stack([amplia((g * .032 + s.G)[..., c], CW_, 1920) for c in range(3)], -1); x = np.empty(img.shape, np.uint8); k = np.array((.0005, .0011, .0030), F32)
        for y in range(0, 1920, 60): z = slice(y, y + 60); u = img[z] * F32(.95) + g[z] + k; u *= F32(.25); np.clip(u, 0, 1, out=u); np.sqrt(u, out=u); u *= 4095; x[z] = s.lut[u.astype(np.int16)] + .5
        w, h = 1080 / zoom, 1920 / zoom; x0 = min(max(cx - X0 - w * cx / 1080, 0), CW_ - w); y0 = min(max(cy - h * cy / 1920, 0), 1920 - h); a = np.asarray(Image.fromarray(x).resize((1080, 1920), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))).astype(np.int16); a = a + s.grao[n % 6]; return np.clip(a, 0, 255).astype(np.uint8)
