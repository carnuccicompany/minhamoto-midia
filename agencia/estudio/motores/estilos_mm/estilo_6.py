#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 6 · "Quanto custa cada km" · desenho à mão em caderno (motoboy/entregador).

python estilo_6.py G1            -> MP4 + folha + recortes em agencia/estudio/pecas/ESTILOS-MM-Leo/
python estilo_6.py G2
python estilo_6.py G1 --quadros  -> só quadros-chave em PNG (_tmp/p6/quadros_G1/)
python estilo_6.py --rabiscos    -> folha com todos os rabiscos (conferência do desenho)

Tudo é desenhado do zero: papel quadriculado, traço de caneta azul que se desenha (com tremor de mão e "fervura" do
traço), ponta de lápis acompanhando. O app entra só como tela real dentro do celular do mm.py.
Toda cena é amarrada ao tempo da fala (voz.fala_t / voz.palavra_t).
"""
import sys, os, math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import mm, voz, som
from mm import W, H, clamp, ease, ease_io, lerp, prog

N = 6
NOME = "Quanto custa cada km"
TMP = os.path.normpath(os.path.join(mm.AQUI, "..", "..", "..", "..", "..", "_tmp", "p6"))
TMP_VOZ = os.path.normpath(os.path.join(TMP, "..", "estilo_6"))   # cópia da narração com os respiros (o MP3 original não muda)

PAPEL = (251, 249, 243)
CANETA = mm.AZUL_ESC                 # traço azul oficial
GRAFITE = (78, 82, 96)
VERMELHO = mm.ALERTA                 # só no risco do "Lucro"
GIZ = (246, 247, 242)                # traço claro por cima da tela escura do app
FERVE = 6                            # trocas de variante do traço por segundo
NVAR = 3
PAN_MAX = 320                        # altura extra do papel (a página sobe entre o gancho e a fala 1)
TELA_APP = "05-combustivel"
ROLAR_POSTOS = 3460                  # rolagem em que a "Comparação de postos" fica no meio da tela (= tela 24 sem a barra de abas)


# =====================================================================================================================
# motor do traço à mão
# =====================================================================================================================
def _cr(pts, fechada=False, n=12):
    """Curva suave (Catmull-Rom) passando pelos pontos."""
    P = np.asarray(pts, float)
    if len(P) < 3 and not fechada:
        return np.stack([np.linspace(P[0, 0], P[-1, 0], 8), np.linspace(P[0, 1], P[-1, 1], 8)], 1)
    P = np.vstack([P[-1], P, P[0], P[1]]) if fechada else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for s in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s * s + (-p0 + 3 * p1 - 3 * p2 + p3) * s ** 3))
    out.append(P[-2])
    return np.array(out)

def _reamostra(P, passo=1.0):
    d = np.hypot(*np.diff(P, axis=0).T); s = np.concatenate([[0], np.cumsum(d)]); L = s[-1]
    if L < 1e-6: return P[:1], 0.0
    n = max(2, int(L / passo) + 1); q = np.linspace(0, L, n)
    return np.stack([np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1])], 1), L

def _ruido(n, rng, comp):
    """Ruído suave de n amostras (comprimento de correlação = comp amostras)."""
    k = max(2, int(n / max(comp, 1)) + 3); v = rng.standard_normal(k + 1); x = np.linspace(0, k - 2, n); i = x.astype(int)
    f = x - i; f = f * f * (3 - 2 * f); return v[i] * (1 - f) + v[i + 1] * f

@functools.lru_cache(maxsize=None)
def _grao(forca):
    rng = np.random.default_rng(31); g = rng.random((640, 640))
    g = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)), float) / 255
    g = clamp_arr((g - 0.5) * 3.2 + 0.5)
    return (1 - forca * g)

def clamp_arr(a): return np.clip(a, 0, 1)


class Rabisco:
    """Construtor: descreve o desenho em coordenadas locais, traço a traço, na ordem em que a mão desenha."""
    def __init__(s): s.tr = []; s.oc = []
    def _add(s, P, w, z, vel, pausa=0.0): s.tr.append(dict(P=np.asarray(P, float), w=w, z=z, vel=vel, pausa=pausa))
    def linha(s, a, b, w=1.0, z=0, vel=1.0, sobra=0.0, barriga=0.012, pausa=0.0):
        a = np.array(a, float); b = np.array(b, float); d = b - a; L = max(np.hypot(*d), 1e-6); u = d / L
        a = a - u * sobra; b = b + u * sobra; m = (a + b) / 2 + np.array([-u[1], u[0]]) * L * barriga
        s._add(_cr([a, m, b]), w, z, vel, pausa)
    def curva(s, pts, w=1.0, z=0, vel=1.0, fechada=False, sobra=0.06, pausa=0.0):
        P = _cr(pts, fechada)
        if fechada and sobra: P = np.vstack([P, P[1:max(2, int(len(P) * sobra))]])
        s._add(P, w, z, vel, pausa)
    def poli(s, pts, w=1.0, z=0, vel=1.0, fechada=True, sobra=3.0):
        n = len(pts)
        for i in range(n if fechada else n - 1): s.linha(pts[i], pts[(i + 1) % n], w, z, vel, sobra)
    def volta(s, cx, cy, rx, ry, a0=-90, voltas=1.0, w=1.0, z=0, vel=1.0, deriva=0.0, sentido=1, pausa=0.0):
        n = int(70 * voltas) + 2; a = np.radians(a0) + sentido * np.linspace(0, 2 * np.pi * voltas, n); k = 1 + deriva * np.linspace(0, 1, n)
        s._add(np.stack([cx + rx * k * np.cos(a), cy + ry * k * np.sin(a)], 1), w, z, vel, pausa)
    def arco(s, cx, cy, rx, ry, a0, a1, w=1.0, z=0, vel=1.0):
        a = np.radians(np.linspace(a0, a1, max(6, int(abs(a1 - a0) / 5))))
        s._add(np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], 1), w, z, vel)
    def oclui(s, pts, z): s.oc.append((np.asarray(pts, float), z))
    def forma(s, pts, w=1.0, z=0, vel=1.0, curva=True, oc=True):
        """Contorno fechado que também esconde o que está atrás (z menor)."""
        if curva: s.curva(pts, w, z, vel, fechada=True); dens = _cr(pts, True)
        else: s.poli(pts, w, z, vel); dens = np.asarray(pts, float)
        if oc: s.oclui(dens, z)
    def disco_oc(s, cx, cy, r, z):
        a = np.linspace(0, 2 * np.pi, 40); s.oclui(np.stack([cx + r * np.cos(a), cy + r * np.sin(a)], 1), z)
    def hachura(s, pts, ang=45, passo=7, w=0.5, z=0, vel=2.5):
        """Sombra em tracinhos paralelos dentro do polígono (vai e volta, como a mão faz)."""
        P = np.asarray(pts, float); a = math.radians(ang); R = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
        Q = P @ R.T; x0, y0 = Q.min(0); x1, y1 = Q.max(0)
        ox, oy = P.min(0) - 4; mk = Image.new("L", (int(P[:, 0].max() - ox) + 8, int(P[:, 1].max() - oy) + 8), 0)
        ImageDraw.Draw(mk).polygon([(float(x - ox), float(y - oy)) for x, y in P], fill=255); M = np.asarray(mk)
        vai = True; y = y0 + passo * 0.6
        while y < y1:
            xs = np.arange(x0, x1, 1.0); pts_l = np.stack([xs, np.full_like(xs, y)], 1) @ R   # volta pro espaço local
            ix = np.clip((pts_l[:, 0] - ox).astype(int), 0, M.shape[1] - 1); iy = np.clip((pts_l[:, 1] - oy).astype(int), 0, M.shape[0] - 1)
            dentro = M[iy, ix] > 0; idx = np.where(dentro)[0]
            if len(idx) > 4:
                seg = pts_l[idx[0]:idx[-1] + 1]
                s._add(seg if vai else seg[::-1], w, z, vel)
                vai = not vai
            y += passo

    def fecha(s, esc=1.0, esp=5.0, cor=CANETA, amp=1.5, seed=1, grao=0.16, nvar=NVAR):
        return Desenho(s, esc, esp, cor, amp, seed, grao, nvar)


class Desenho:
    """Rabisco pronto: camadas por traço (alfa + instante em que cada pixel é riscado), em nvar variantes de tremor."""
    def __init__(s, rb, esc, esp, cor, amp, seed, grao, nvar):
        s.cor = tuple(cor); s.nv = nvar
        # 1) esconde o que fica atrás (traço de z menor não passa por dentro de forma de z maior)
        niveis = sorted(set(z for _, z in rb.oc)); masc = {}
        if rb.oc:
            mx = max(float(P[:, 0].max()) for P, _ in rb.oc) + 30; my = max(float(P[:, 1].max()) for P, _ in rb.oc) + 30
            for z in niveis:
                im = Image.new("L", (int(mx) + 30, int(my) + 30), 0); d = ImageDraw.Draw(im)
                for P, zo in rb.oc:
                    if zo >= z: d.polygon([(float(x) + 20, float(y) + 20) for x, y in P], fill=255)
                masc[z] = np.asarray(im.filter(ImageFilter.MinFilter(5)))        # encolhe 2 px: o próprio contorno não some
        tracos = []
        for tr in rb.tr:
            P, _ = _reamostra(tr["P"], 1.0)
            acima = [z for z in niveis if z > tr["z"]]
            if acima and len(P) > 1:
                M = masc[min(acima)]; ix = np.clip((P[:, 0] + 20).astype(int), 0, M.shape[1] - 1); iy = np.clip((P[:, 1] + 20).astype(int), 0, M.shape[0] - 1)
                fora = (P[:, 0] + 20 < 0) | (P[:, 1] + 20 < 0) | (P[:, 0] + 20 >= M.shape[1]) | (P[:, 1] + 20 >= M.shape[0])
                vis = (M[iy, ix] == 0) | fora
                ini = None
                for i, v in enumerate(np.append(vis, False)):
                    if v and ini is None: ini = i
                    elif not v and ini is not None:
                        if i - ini >= 5: tracos.append(dict(tr, P=P[ini:i]))
                        ini = None
            elif len(P) > 1:
                tracos.append(dict(tr, P=P))
        # 2) escala, tempo de cada traço (proporcional ao comprimento; a mão levanta entre um e outro)
        for tr in tracos:
            tr["P"], tr["L"] = _reamostra(tr["P"] * esc, 1.0)
        tracos = [tr for tr in tracos if tr["L"] > 2]
        tt = 0.0; ant = None
        for tr in tracos:
            if ant is not None: tt += (10 + 0.3 * float(np.hypot(*(tr["P"][0] - ant)))) + tr["pausa"]
            tr["u0"] = tt; tt += (tr["L"] + 22) / tr["vel"]; tr["u1"] = tt; ant = tr["P"][-1]
        for tr in tracos: tr["u0"] /= tt; tr["u1"] /= tt
        s.tracos = tracos
        # 3) variantes de tremor + largura irregular; caixa comum
        rng0 = np.random.default_rng(seed); pad = int(esp * max(tr["w"] for tr in tracos) + amp * 3 + 6)
        allp = np.vstack([tr["P"] for tr in tracos]); s.bx = int(math.floor(allp[:, 0].min())) - pad; s.by = int(math.floor(allp[:, 1].min())) - pad
        s.w = int(math.ceil(allp[:, 0].max())) + pad - s.bx; s.h = int(math.ceil(allp[:, 1].max())) + pad - s.by
        base = []
        for tr in tracos:                                             # imperfeição fixa da mão (igual nas variantes)
            n = len(tr["P"]); base.append((_ruido(n, rng0, 70) * amp, _ruido(n, rng0, 70) * amp, _ruido(n, rng0, 45), _ruido(n, rng0, 60)))
        G = _grao(grao); s.var = []; s.cheio = []; s.pontas = None
        for v in range(nvar):
            rng = np.random.default_rng(seed * 100 + v); lista = []; tot = np.zeros((s.h, s.w), np.uint8)
            for tr, (bxn, byn, bw, bp) in zip(tracos, base):
                n = len(tr["P"]); P = tr["P"].copy()
                P[:, 0] += bxn + _ruido(n, rng, 26) * amp * 0.5; P[:, 1] += byn + _ruido(n, rng, 26) * amp * 0.5
                q = np.arange(n); larg = esp * tr["w"] * (0.86 + 0.16 * bw + 0.06 * _ruido(n, rng, 30))
                larg *= np.clip(0.55 + q / 9.0, 0, 1) * np.clip(0.5 + (n - 1 - q) / 14.0, 0, 1)      # entra e sai afinando
                larg = np.maximum(larg, 1.4); press = np.clip(0.9 + 0.1 * bp, 0.72, 1.0)
                x0 = int(P[:, 0].min() - larg.max() - 3); y0 = int(P[:, 1].min() - larg.max() - 3)
                bw_ = int(P[:, 0].max() + larg.max() + 4) - x0; bh_ = int(P[:, 1].max() + larg.max() + 4) - y0
                A = Image.new("L", (bw_ * 2, bh_ * 2), 0); dA = ImageDraw.Draw(A)
                T = Image.new("I", (bw_ * 2, bh_ * 2), 1 << 20); dT = ImageDraw.Draw(T)
                X = (P[:, 0] - x0) * 2; Y = (P[:, 1] - y0) * 2; uu = (tr["u0"] + (tr["u1"] - tr["u0"]) * q / max(n - 1, 1)) * 10000
                for i in range(n):
                    r = larg[i]; dA.ellipse((X[i] - r, Y[i] - r, X[i] + r, Y[i] + r), fill=int(255 * press[i]))
                for i in range(n - 1, -1, -1):
                    r = larg[i] + 2.5; dT.ellipse((X[i] - r, Y[i] - r, X[i] + r, Y[i] + r), fill=int(uu[i]))
                a = np.asarray(A.reduce(2)).astype(np.float32)
                gy = (y0 - s.by) % 600; gx = (x0 - s.bx) % 600
                gg = np.tile(G, (2, 2))[gy:gy + a.shape[0], gx:gx + a.shape[1]] if a.shape[0] <= 640 and a.shape[1] <= 640 else np.resize(G, a.shape)
                a = (a * gg).astype(np.uint8); t_ = np.asarray(T)[::2, ::2][:a.shape[0], :a.shape[1]].astype(np.int32)
                lx, ly = x0 - s.bx, y0 - s.by
                lista.append(dict(x=lx, y=ly, A=a, T=t_, u0=tr["u0"], u1=tr["u1"]))
                reg = tot[ly:ly + a.shape[0], lx:lx + a.shape[1]]; np.maximum(reg, a, out=reg)
                if v == 0: tr["Pj"] = P
            s.var.append(lista); lay = Image.new("RGBA", (s.w, s.h), s.cor + (0,)); lay.putalpha(Image.fromarray(tot)); s.cheio.append(lay)

    def desenha(s, img, ox, oy, p, t=0.0, alpha=1.0):
        if p <= 0 or alpha <= 0: return
        v = int(t * FERVE) % s.nv
        if p >= 1: mm.cola(img, s.cheio[v], ox + s.bx, oy + s.by, alpha); return
        a = np.zeros((s.h, s.w), np.uint8); lim = p * 10000
        for k in s.var[v]:
            if p <= k["u0"]: break
            reg = a[k["y"]:k["y"] + k["A"].shape[0], k["x"]:k["x"] + k["A"].shape[1]]
            if p >= k["u1"]: np.maximum(reg, k["A"], out=reg)
            else: np.maximum(reg, np.where(k["T"] <= lim, k["A"], 0).astype(np.uint8), out=reg)
        lay = Image.new("RGBA", (s.w, s.h), s.cor + (0,)); lay.putalpha(Image.fromarray(a)); mm.cola(img, lay, ox + s.bx, oy + s.by, alpha)

    def ponta(s, p):
        """Onde está a ponta do lápis no progresso p: (x, y, levantada 0..1)."""
        p = clamp(p); ant = None
        for tr in s.tracos:
            if p < tr["u0"]:
                if ant is None: return tr["Pj"][0][0], tr["Pj"][0][1], 0.0
                e = (p - ant["u1"]) / max(tr["u0"] - ant["u1"], 1e-6); a, b = ant["Pj"][-1], tr["Pj"][0]
                return lerp(a[0], b[0], e), lerp(a[1], b[1], e), math.sin(e * math.pi)
            if p <= tr["u1"]:
                f = (p - tr["u0"]) / max(tr["u1"] - tr["u0"], 1e-6); i = int(f * (len(tr["Pj"]) - 1)); return tr["Pj"][i][0], tr["Pj"][i][1], 0.0
            ant = tr
        q = s.tracos[-1]["Pj"][-1]; return q[0], q[1], 0.0


class Escrita:
    """Texto lido (Poppins) "escrito" pelo lápis: aparece da esquerda pra direita, com a ponta fazendo o vaivém da letra."""
    def __init__(s, txt, peso, tam, cor, graus=-3.0, grao=0.14, destaque="", cor_destaque=None):
        base = mm._linha(txt, peso, int(tam), tuple(cor), destaque, tuple(cor_destaque or cor), 0).copy()
        a = np.asarray(base.getchannel("A")).astype(np.float32); G = np.resize(np.tile(_grao(grao), (1, 4)), a.shape) if a.shape[1] > 2560 else np.tile(_grao(grao), (1, 4))[:a.shape[0], :a.shape[1]]
        base.putalpha(Image.fromarray((a * G).astype(np.uint8)))
        s.w0, s.h0 = base.size; s.g = graus; s.lay = base.rotate(graus, resample=Image.BICUBIC, expand=True); s.n = max(2, len(txt.replace(" ", "")))
        s.tam = tam
    def desenha(s, img, cx, cy, p, t=0.0, alpha=1.0):
        if p <= 0 or alpha <= 0: return
        lay = s.lay
        if p < 1:
            wv = int(lay.width * clamp(0.02 + 0.98 * p)); lay = lay.crop((0, 0, max(1, wv), lay.height))
        mm.cola(img, lay, cx - s.lay.width / 2, cy - s.lay.height / 2, alpha)
    def ponta(s, p):
        p = clamp(p); dx = (p - 0.5) * s.w0; dy = math.sin(p * s.n * 2 * math.pi) * s.tam * 0.2 + s.tam * 0.05
        a = math.radians(-s.g); return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a), 0.0
    def caixa(s, cx, cy): return (cx - s.lay.width / 2, cy - s.lay.height / 2, cx + s.lay.width / 2, cy + s.lay.height / 2)


@functools.lru_cache(maxsize=None)
def _adesivo_icone(lado=150, graus=-7.0):
    """Ícone oficial do app (assets/icon.png) como adesivo colado na folha: borda branca de adesivo + sombra curta."""
    ic = Image.open(os.path.join(mm.ASSETS, "icon.png")).convert("RGBA").resize((lado, lado), Image.LANCZOS)
    b = 10; S = 2; tot = lado + 2 * b
    m = Image.new("L", (tot * S, tot * S), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tot * S - 1, tot * S - 1), int(lado * 0.26) * S, fill=255)
    m = m.resize((tot, tot), Image.LANCZOS); lay = Image.new("RGBA", (tot, tot), (255, 255, 255, 0)); lay.putalpha(m)
    mi = Image.new("L", (lado * S, lado * S), 0); ImageDraw.Draw(mi).rounded_rectangle((0, 0, lado * S - 1, lado * S - 1), int(lado * 0.22) * S, fill=255)
    ic.putalpha(Image.fromarray(np.minimum(np.asarray(ic.getchannel("A")), np.asarray(mi.resize((lado, lado), Image.LANCZOS)))))
    lay.alpha_composite(ic, (b, b)); lay = lay.rotate(graus, resample=Image.BICUBIC, expand=True)
    sh, pad, dy = mm.sombra_de(lay, 10, 0.35, 6); out = Image.new("RGBA", (lay.width + 2 * pad, lay.height + 2 * pad), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, dy)); out.alpha_composite(lay, (pad, pad)); return out


class Adesivo:
    """O ícone do app colado na folha: cai girando um pouco e assenta com mola (p = 0..1)."""
    def desenha(s, img, cx, cy, p, t=0.0, alpha=1.0):
        if p <= 0 or alpha <= 0: return
        lay = _adesivo_icone(); k = 0.55 + 0.45 * mm.mola(p)
        mm.cola_centro(img, lay, cx, cy - 26 * (1 - ease(p)), alpha * clamp(p / 0.25), k, 10 * (1 - ease(p)))
    def ponta(s, p): return 0.0, 0.0, 1.0
    def caixa(s, cx, cy): w = _adesivo_icone().width / 2; return (cx - w, cy - w, cx + w, cy + w)


# =====================================================================================================================
# os rabiscos (coordenadas locais; cada um é desenhado uma vez e fica em cache)
# =====================================================================================================================
def _roda(r, cx, cy, z=1):
    r.volta(cx, cy, 80, 80, a0=-120, voltas=1.07, w=1.75, z=z, deriva=-0.012)             # pneu
    r.volta(cx, cy, 58, 58, a0=40, voltas=1.04, w=0.8, z=z)                                # aro
    for k in range(5):
        a = math.radians(18 + k * 72); r.linha((cx + 12 * math.cos(a), cy + 12 * math.sin(a)), (cx + 55 * math.cos(a), cy + 55 * math.sin(a)), 0.5, z, 2.2)
    r.volta(cx, cy, 11, 11, a0=0, voltas=1.2, w=1.0, z=z)                                  # cubo

@functools.lru_cache(maxsize=None)
def d_moto(cor=CANETA, esc=0.95, esp=5.6, seed=3):
    """Moto de entrega (tipo CG) com baú e o entregador de capacete, de lado, indo pra direita. Caixa local ~700x460."""
    r = Rabisco()
    # --- quem fica na frente esconde o que está atrás
    jaq = [(256, 218), (262, 168), (292, 118), (338, 104), (366, 128), (356, 172), (336, 218)]
    braco = [(338, 118), (364, 126), (404, 172), (444, 146), (456, 166), (400, 206), (378, 192), (334, 150)]
    perna = [(260, 214), (326, 210), (386, 232), (396, 262), (378, 350), (344, 350), (352, 272), (300, 254), (260, 250)]
    bota = [(338, 346), (380, 346), (402, 362), (400, 376), (338, 376)]
    bau = [(66, 92), (228, 92), (228, 234), (66, 234)]
    tanque = [(344, 226), (368, 192), (428, 180), (468, 196), (474, 226), (444, 248), (362, 250)]
    banco = [(204, 224), (262, 216), (346, 224), (352, 246), (214, 248)]
    escap = [(302, 378), (150, 352), (118, 360), (120, 380), (150, 392), (302, 398)]
    carter = [(336, 322), (358, 300), (432, 298), (452, 330), (436, 366), (352, 370)]
    farol = [(486, 172), (512, 160), (532, 180), (524, 206), (496, 210)]
    # 1) rodas (o que aparece no 1º quadro)
    _roda(r, 150, 360); _roda(r, 558, 360)
    # 2) quadro, motor, escapamento
    r.linha((472, 214), (414, 318), 1.0, 1); r.linha((340, 345), (156, 360), 1.0, 1)        # tubo do quadro e balança
    r.forma(carter, 1.0, 2)
    r.poli([(372, 262), (420, 256), (428, 300), (378, 304)], 0.9, 2, sobra=2)                 # cilindro
    for k in range(4): r.linha((374 + k, 270 + k * 9), (422 + k, 265 + k * 9), 0.5, 2, 2.5)   # aletas
    r.volta(394, 334, 20, 20, a0=10, voltas=1.1, w=0.7, z=2)                                 # tampa do motor
    r.curva([(424, 296), (446, 318), (440, 364), (400, 384), (302, 386)], 1.0, 3)            # curva do escape
    r.forma(escap, 1.1, 4)
    r.linha((232, 252), (178, 334), 0.9, 1); r.linha((244, 254), (190, 338), 0.6, 1, 2)       # amortecedor
    r.linha((370, 374), (400, 378), 1.3, 3)                                                  # pedaleira
    # 3) tanque, banco, lateral, rabeta
    r.forma(tanque, 1.15, 3); r.curva([(372, 204), (410, 192), (446, 198)], 0.5, 3, 2)       # brilho do tanque
    r.forma(banco, 1.1, 3)
    r.poli([(244, 252), (332, 254), (312, 312), (252, 302)], 0.8, 2, sobra=2)
    r.curva([(210, 250), (160, 256), (112, 268)], 1.0, 2); r.arco(150, 360, 96, 96, 212, 296, 0.9, 2)   # rabeta e paralama
    # 4) frente: garfo, farol, guidão, retrovisor, paralama
    r.linha((474, 200), (554, 354), 1.2, 3); r.linha((488, 196), (566, 346), 0.7, 3, 2)
    r.forma(farol, 1.0, 4); r.arco(558, 360, 95, 95, 205, 318, 1.0, 2)
    r.linha((474, 198), (462, 160), 1.0, 3); r.linha((466, 160), (438, 152), 1.7, 3)
    r.linha((458, 158), (450, 120), 0.7, 3); r.volta(444, 108, 17, 10, a0=30, voltas=1.1, w=0.8, z=3)
    # 5) baú de entrega
    r.linha((112, 240), (238, 240), 1.2, 3, sobra=3)                                          # bagageiro
    r.forma(bau, 1.25, 5, curva=False)
    r.linha((66, 124), (228, 124), 0.9, 6, sobra=2)                                           # tampa
    r.poli([(136, 114), (160, 114), (160, 136), (136, 136)], 0.7, 6, sobra=1)                 # fecho
    r.hachura([(196, 130), (224, 130), (224, 230), (196, 230)], ang=-35, passo=9, w=0.45, z=6)
    # 6) o entregador (capacete com viseira, sem rosto)
    r.forma(jaq, 1.15, 5); r.forma(perna, 1.1, 6); r.forma(bota, 1.0, 6, curva=False)
    r.forma(braco, 1.1, 7); r.volta(450, 157, 12, 12, a0=0, voltas=1.15, w=1.0, z=8); r.disco_oc(450, 157, 12, 8)
    capa = [(338 + 52 * math.cos(a) * (1.06 if math.cos(a) > 0 else 1.0), 62 + 50 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)]
    r.forma(capa, 1.25, 8)
    viseira = [(350, 42), (388, 50), (391, 78), (352, 84)]
    r.poli(viseira, 0.9, 9, sobra=1); r.hachura(viseira, ang=-30, passo=4.6, w=0.55, z=9)
    r.curva([(292, 66), (310, 96), (346, 106)], 0.6, 9, 2)                                    # friso do capacete
    r.linha((306, 166), (330, 214), 0.5, 6, 2)                                                # dobra da jaqueta
    # 7) chão e risco de velocidade
    r.linha((60, 444), (652, 444), 0.8, 0, 2, sobra=0, barriga=0.004)
    r.linha((-18, 300), (44, 300), 0.8, 0, 2); r.linha((-40, 336), (36, 336), 0.8, 0, 2); r.linha((-10, 372), (48, 372), 0.8, 0, 2)
    return r.fecha(esc, esp, cor, amp=1.5, seed=seed)

@functools.lru_cache(maxsize=None)
def d_interrogacao(esc=1.0, esp=6.0, cor=CANETA, circ=True, seed=5):
    """Interrogação grande riscada à mão, com o círculo em volta (caixa local ~300x330, centro em 150,165)."""
    r = Rabisco()
    r.curva([(104, 118), (108, 84), (136, 62), (172, 64), (196, 90), (192, 126), (166, 152), (150, 176), (148, 204)], 2.3, 0, 0.9)
    r.volta(148, 246, 7, 7, a0=0, voltas=2.2, w=2.2, z=0, deriva=0.4)
    if circ: r.volta(150, 160, 128, 142, a0=-150, voltas=1.16, w=1.3, z=0, vel=1.5, deriva=0.07, pausa=30)
    return r.fecha(esc, esp, cor, amp=1.8, seed=seed)

@functools.lru_cache(maxsize=None)
def d_sublinhado(larg=600, cor=CANETA, esp=6.0, seed=7, duplo=True):
    r = Rabisco()
    r.curva([(0, 6), (larg * 0.3, 0), (larg * 0.65, 8), (larg, 2)], 1.2, 0, 1.6)
    if duplo: r.curva([(larg * 0.94, 20), (larg * 0.6, 24), (larg * 0.3, 18), (larg * 0.1, 24)], 0.9, 0, 1.8)
    return r.fecha(1.0, esp, cor, amp=1.4, seed=seed)

@functools.lru_cache(maxsize=None)
def d_risco(larg=760, alt=110, seed=9):
    """O risco forte por cima do "Lucro" (vermelho de alerta): duas passadas rápidas."""
    r = Rabisco()
    r.linha((0, alt), (larg, 0), 1.7, 0, 1.0, barriga=0.02)
    r.linha((larg - 6, alt * 0.05 + 50), (10, alt + 42), 1.6, 0, 1.0, barriga=-0.015)
    r.linha((18, alt + 2), (larg - 24, 26), 1.5, 0, 1.0, barriga=0.012)
    return r.fecha(1.0, 11.5, VERMELHO, amp=2.6, seed=seed, grao=0.2)

def _caixa(r, x0, y0, x1, y1, dx, dy, z):
    """Pacote: frente + tampa + lateral, com a fita."""
    r.forma([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1.1, z, curva=False)
    r.oclui([(x0, y0), (x0 + dx, y0 - dy), (x1 + dx, y0 - dy), (x1 + dx, y1 - dy), (x1, y1), (x0, y1)], z)
    r.linha((x0, y0), (x0 + dx, y0 - dy), 1.0, z, sobra=1); r.linha((x0 + dx, y0 - dy), (x1 + dx, y0 - dy), 1.0, z, sobra=2)
    r.linha((x1, y0), (x1 + dx, y0 - dy), 1.0, z, sobra=1); r.linha((x1 + dx, y0 - dy), (x1 + dx, y1 - dy), 1.0, z, sobra=2)
    r.linha((x1, y1), (x1 + dx, y1 - dy), 1.0, z, sobra=1)
    mx = (x0 + x1) / 2
    r.linha((mx - 9, y0), (mx - 9, y0 + (y1 - y0) * 0.34), 0.6, z, 2); r.linha((mx + 9, y0), (mx + 9, y0 + (y1 - y0) * 0.34), 0.6, z, 2)
    r.linha((mx - 9, y0), (mx - 9 + dx, y0 - dy), 0.6, z, 2); r.linha((mx + 9, y0), (mx + 9 + dx, y0 - dy), 0.6, z, 2)
    r.hachura([(x1 + 2, y0 - 1), (x1 + dx - 1, y0 - dy + 3), (x1 + dx - 1, y1 - dy - 2), (x1 + 2, y1 - 3)], ang=62, passo=8, w=0.42, z=z)

@functools.lru_cache(maxsize=None)
def d_pacotes(esc=1.0, esp=5.2, seed=11):
    """Pilha de pacotes das entregas (caixa local ~230x240)."""
    r = Rabisco()
    _caixa(r, 8, 118, 142, 228, 24, 18, 1)             # o de baixo
    _caixa(r, 40, 34, 128, 104, 20, 15, 2)             # o de cima
    _caixa(r, 160, 160, 210, 228, 16, 12, 3)           # o pequeno, na frente
    r.linha((0, 236), (232, 236), 0.7, 0, 2, barriga=0.004)
    return r.fecha(esc, esp, CANETA, amp=1.3, seed=seed)

@functools.lru_cache(maxsize=None)
def d_bomba(esc=1.0, esp=5.2, seed=13):
    """Bomba de combustível (sem marca), caixa local ~180x240."""
    r = Rabisco()
    corpo = [(22, 52), (118, 52), (118, 222), (22, 222)]
    r.forma(corpo, 1.2, 2, curva=False)
    r.poli([(30, 38), (110, 38), (110, 52), (30, 52)], 0.9, 1, sobra=1)                        # topo
    r.poli([(8, 222), (132, 222), (132, 236), (8, 236)], 1.0, 1, sobra=1)                      # base
    r.poli([(36, 68), (104, 68), (104, 112), (36, 112)], 0.9, 3, sobra=1)                      # visor (sem número)
    r.linha((46, 84), (94, 84), 0.55, 3, 2); r.linha((46, 97), (80, 97), 0.55, 3, 2)
    r.curva([(70, 136), (54, 164), (58, 184), (70, 190), (82, 184), (86, 164), (70, 136)], 0.9, 3)   # gota
    r.hachura([(60, 166), (80, 166), (80, 186), (60, 186)], ang=40, passo=6, w=0.45, z=3)
    r.poli([(118, 84), (136, 84), (136, 130), (118, 130)], 0.9, 3, sobra=1)                    # suporte do bico
    r.curva([(136, 96), (160, 96), (170, 130), (166, 190), (148, 204), (132, 190), (134, 150)], 1.1, 3)   # mangueira
    r.linha((128, 126), (140, 152), 1.6, 4)                                                    # bico
    return r.fecha(esc, esp, CANETA, amp=1.3, seed=seed)

def _cifrao(r, cx, cy, k, z, w=0.9):
    r.curva([(cx + 9 * k, cy - 10 * k), (cx, cy - 15 * k), (cx - 9 * k, cy - 8 * k), (cx, cy), (cx + 9 * k, cy + 8 * k), (cx, cy + 15 * k), (cx - 9 * k, cy + 10 * k)], w, z, 1.4)
    r.linha((cx, cy - 21 * k), (cx, cy + 21 * k), w * 0.8, z, 1.6)

@functools.lru_cache(maxsize=None)
def d_moedas(esc=1.0, esp=5.2, seed=17):
    """Pilha de moedas + uma em pé + duas caindo (dinheiro no bolso). Caixa local ~270x380."""
    r = Rabisco()
    cx, rx, ry = 92, 74, 22
    r.volta(cx, 236, rx, ry, a0=-170, voltas=1.06, w=1.1, z=2); r.volta(cx, 236, rx * 0.66, ry * 0.6, a0=10, voltas=1.05, w=0.6, z=2, vel=1.6)
    for i in range(1, 5):
        y = 236 + i * 27; r.arco(cx, y, rx, ry, 4, 176, 1.1, 2)
        r.linha((cx - rx, y - 27), (cx - rx, y), 1.0, 2, sobra=1); r.linha((cx + rx, y - 27), (cx + rx, y), 1.0, 2, sobra=1)
        for k in range(4): r.linha((cx - 40 + k * 27, y - 8 + abs(k - 1.5) * -3 + 14), (cx - 40 + k * 27, y + 4 + abs(k - 1.5) * -3 + 14), 0.4, 2, 2.5)
    # moeda em pé, encostada na pilha
    r.volta(206, 300, 50, 50, a0=-60, voltas=1.07, w=1.2, z=3); r.disco_oc(206, 300, 50, 3)
    r.volta(206, 300, 37, 37, a0=120, voltas=1.04, w=0.6, z=4, vel=1.6); _cifrao(r, 206, 300, 1.05, 4)
    # duas caindo
    for (mx, my, k) in ((70, 120, 1.0), (158, 52, 0.85)):
        r.volta(mx, my, 30 * k, 30 * k, a0=-40, voltas=1.08, w=1.1, z=3); _cifrao(r, mx, my, 0.62 * k, 3, 0.8)
        r.linha((mx - 14 * k, my - 52 * k), (mx - 14 * k, my - 82 * k), 0.6, 0, 2); r.linha((mx + 12 * k, my - 48 * k), (mx + 12 * k, my - 70 * k), 0.6, 0, 2)
    r.linha((0, 372), (268, 372), 0.7, 0, 2, barriga=0.004)
    # brilho
    r.linha((246, 222), (262, 206), 0.7, 0, 2); r.linha((258, 240), (278, 236), 0.7, 0, 2); r.linha((232, 208), (236, 188), 0.7, 0, 2)
    return r.fecha(esc, esp, CANETA, amp=1.3, seed=seed)

@functools.lru_cache(maxsize=None)
def d_moedona(esc=1.0, esp=6.4, seed=41):
    """Moeda grande com cifrão (o ganho do dia), caixa local ~330x330, centro em 165,165."""
    r = Rabisco()
    r.volta(165, 165, 150, 150, a0=-120, voltas=1.08, w=1.4, z=0, deriva=-0.01)
    r.volta(165, 165, 120, 120, a0=30, voltas=1.04, w=0.7, z=0, vel=1.5)
    _cifrao(r, 165, 165, 4.6, 0, 1.9)
    for k in range(7):
        a = math.radians(200 + k * 20); r.linha((165 + 126 * math.cos(a), 165 + 126 * math.sin(a)), (165 + 144 * math.cos(a), 165 + 144 * math.sin(a)), 0.5, 0, 2.5)
    return r.fecha(esc, esp, CANETA, amp=1.6, seed=seed)

@functools.lru_cache(maxsize=None)
def d_brilhos(seed=43):
    """Risquinhos de destaque dos dois lados do botão do CTA (traço claro sobre a capa)."""
    r = Rabisco()
    for sx, x0 in ((-1, 0), (1, 760)):
        for dy, comp in ((-52, 44), (0, 58), (52, 44)):
            r.linha((x0 + sx * 6, dy * 0.55), (x0 + sx * comp, dy), 1.0, 0, 1.2)
    return r.fecha(1.0, 6.0, mm.AZUL_CLARO, amp=1.4, seed=seed, grao=0.08)

@functools.lru_cache(maxsize=None)
def d_moedas_rastro(esc=1.0, esp=5.0, seed=19):
    """Moedinhas escapando atrás da moto (o custo de cada km). Caixa local ~170x240."""
    r = Rabisco()
    for (mx, my, k) in ((120, 56, 1.0), (62, 122, 0.82), (104, 196, 0.66)):
        r.volta(mx, my, 30 * k, 30 * k, a0=-30, voltas=1.08, w=1.1, z=1); _cifrao(r, mx, my, 0.62 * k, 1, 0.8)
        r.linha((mx + 40 * k, my - 10 * k), (mx + 64 * k, my - 14 * k), 0.6, 0, 2); r.linha((mx + 42 * k, my + 10 * k), (mx + 60 * k, my + 12 * k), 0.6, 0, 2)
    return r.fecha(esc, esp, CANETA, amp=1.2, seed=seed)

@functools.lru_cache(maxsize=None)
def d_sinal(qual, esp=6.0, seed=23):
    r = Rabisco()
    if qual == "-": r.linha((0, 0), (50, -3), 1.5, 0, 1.2)
    else: r.linha((0, 0), (50, -3), 1.5, 0, 1.2); r.linha((2, 25), (52, 22), 1.5, 0, 1.2)
    return r.fecha(1.0, esp, CANETA, amp=1.0, seed=seed)

@functools.lru_cache(maxsize=None)
def d_seta(pts, cor=CANETA, esp=5.0, seed=29):
    """Seta curva passando pelos pontos; a ponta fica no último."""
    r = Rabisco(); P = np.asarray(pts, float); r.curva([tuple(p) for p in P], 1.1, 0, 1.2)
    d = P[-1] - P[-2]; a = math.atan2(d[1], d[0])
    for da in (2.55, -2.55):
        r.linha(tuple(P[-1]), (P[-1][0] + 34 * math.cos(a + da), P[-1][1] + 34 * math.sin(a + da)), 1.1, 0, 1.4)
    return r.fecha(1.0, esp, cor, amp=1.2, seed=seed)

@functools.lru_cache(maxsize=None)
def d_circulo(rx, ry, cor, esp=7.0, seed=31, voltas=1.18):
    r = Rabisco(); r.volta(0, 0, rx, ry, a0=-160, voltas=voltas, w=1.0, z=0, deriva=0.07)
    return r.fecha(1.0, esp, cor, amp=1.8, seed=seed, grao=0.08)


# =====================================================================================================================
# cenário: papel quadriculado, fita da legenda, capa do caderno, lápis
# =====================================================================================================================
def _espiral(d, y, escuro):
    """Furo + arame da espiral na borda esquerda (fica fora da área que importa)."""
    d.ellipse((30, y - 13, 58, y + 15), fill=(52, 58, 72, 255) if not escuro else (0, 4, 12, 255))
    d.ellipse((33, y - 9, 57, y + 15), fill=(30, 34, 46, 255) if not escuro else (0, 2, 8, 255))
    for k, c in ((0, (120, 128, 142, 255)), (-3, (206, 212, 222, 255))):
        d.line([(-12, y - 14 + k), (20, y - 10 + k), (46, y + 2 + k)], fill=c, width=7 if k == 0 else 3, joint="curve")

@functools.lru_cache(maxsize=None)
def papel():
    """Folha quadriculada clara, com textura leve, margem e espiral. Alta o bastante pra página subir (PAN)."""
    hh = H + PAN_MAX + 8; rng = np.random.default_rng(4)
    arr = np.empty((hh, W, 3), np.float32); arr[:] = PAPEL
    man = Image.fromarray((rng.random((hh // 90 + 2, W // 90 + 2)) * 255).astype(np.uint8)).resize((W, hh), Image.BICUBIC)
    arr += ((np.asarray(man, np.float32) / 255 - 0.5) * 3.2)[:, :, None]                       # manchas suaves do papel
    arr += (rng.standard_normal((hh, W)) * 1.7)[:, :, None]                                  # fibra
    linha = np.array((176, 204, 240), np.float32)
    for x in range(27, W, 54): arr[:, x:x + 2] = arr[:, x:x + 2] * 0.42 + linha * 0.58
    for y in range(20, hh, 54): arr[y:y + 2] = arr[y:y + 2] * 0.42 + linha * 0.58
    xs = np.arange(W, dtype=np.float32); sombra = 1 - 0.10 * np.clip(1 - xs / 90, 0, 1) ** 2   # a folha afunda na espiral
    arr *= sombra[None, :, None]
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA"); d = ImageDraw.Draw(im)
    d.line([(94, 0), (94, hh)], fill=(112, 168, 248, 255), width=3)                           # margem (azul da marca)
    for y in range(64, hh, 108): _espiral(d, y, False)
    return im

@functools.lru_cache(maxsize=None)
def vinheta():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); dd = np.sqrt(((x - W / 2) / (W * 0.78)) ** 2 + ((y - H / 2) / (H * 0.74)) ** 2)
    a = (np.clip(dd - 0.62, 0, 1) ** 1.6 * 150).clip(0, 60).astype(np.uint8)
    lay = Image.new("RGBA", (W, H), (30, 50, 90, 0)); lay.putalpha(Image.fromarray(a)); return lay

def folha(desloc):
    """Recorte 1080x1920 do papel, com a página deslocada `desloc` px pra cima."""
    d = int(round(clamp(desloc, 0, PAN_MAX))); im = papel().crop((0, d, W, d + H)); im.alpha_composite(vinheta()); return im

FITA = (112, 310, 968, 470)          # faixa da legenda (dentro da área do feed)
@functools.lru_cache(maxsize=None)
def fita():
    """Fita adesiva navy onde a legenda falada fica (legenda branca precisa de fundo escuro sobre o papel claro)."""
    x0, y0, x1, y1 = FITA; w, h = x1 - x0, y1 - y0; S = 2; rng = np.random.default_rng(8)
    m = Image.new("L", (w * S, h * S), 0); d = ImageDraw.Draw(m)
    esq = [(rng.uniform(0, 9) * S, y) for y in np.linspace(0, h * S, 15)]; dire = [(w * S - rng.uniform(0, 9) * S, y) for y in np.linspace(h * S, 0, 15)]
    d.polygon(esq + dire, fill=255); m = m.resize((w, h), Image.LANCZOS)
    g = np.linspace(0, 1, h)[:, None]; cor = np.array(mm.NAVY, np.float32)[None, None, :] * (1.0 + 0.10 * (1 - g))[:, :, None] + 2
    cor = np.repeat(cor, w, axis=1) + (rng.standard_normal((h, w)) * 2.0)[:, :, None]
    lay = Image.fromarray(cor.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
    a = np.asarray(m, np.uint8); lay.putalpha(Image.fromarray(a))
    d2 = ImageDraw.Draw(lay); d2.line([(14, 5), (w - 14, 5)], fill=(255, 255, 255, 26), width=2)
    sh, pad, dy = mm.sombra_de(lay, 12, 0.42, 7)
    out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(lay, (pad, pad))
    return out, pad

def poe_fita(img, alpha=1.0, dy=0):
    lay, pad = fita(); mm.cola(img, lay, FITA[0] - pad, FITA[1] - pad + dy, alpha)

@functools.lru_cache(maxsize=None)
def capa():
    """Capa navy do caderno (fundo do CTA): os elementos brancos do mm.cta precisam de fundo escuro."""
    im = mm.fundo_navy().copy(); rng = np.random.default_rng(12)
    g = (rng.standard_normal((H, W)) * 3.0).astype(np.float32); arr = np.asarray(im.convert("RGB"), np.float32) + g[:, :, None]
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA"); ov = mm.novo(); d = ImageDraw.Draw(ov)
    # costura da capa (tracejado fino, bem discreto, perto da borda)
    x0, y0, x1, y1 = 104, 46, W - 40, H - 46
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        L = math.hypot(bx - ax, by - ay); n = int(L / 30)
        for k in range(n):
            a = k / n; b = (k + 0.55) / n; d.line([(lerp(ax, bx, a), lerp(ay, by, a)), (lerp(ax, bx, b), lerp(ay, by, b))], fill=mm.AZUL_CLARO + (70,), width=3)
    for y in range(64, H, 108): _espiral(d, y, True)
    im.alpha_composite(ov); return im

@functools.lru_cache(maxsize=None)
def _lapis_base(cor_ponta):
    """Lápis azul deitado, com a ponta no centro da imagem (pra girar em torno da ponta)."""
    L, E, S = 440, 34, 2; R = L + 20; im = Image.new("RGBA", (2 * R * S, 2 * R * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = R * S, R * S; e = E * S / 2
    def X(v): return cx + v * S
    # corpo sextavado: 3 faixas (luz, cor, sombra)
    d.rectangle((X(60), cy - e, X(372), cy - e / 3), fill=(92, 160, 252, 255))
    d.rectangle((X(60), cy - e / 3, X(372), cy + e / 3), fill=mm.AZUL + (255,))
    d.rectangle((X(60), cy + e / 3, X(372), cy + e), fill=(18, 84, 196, 255))
    # madeira apontada (com o recorte ondulado do apontador)
    d.polygon([(X(13), cy - 5 * S / 2 * 1.2), (X(62), cy - e), (X(62), cy + e), (X(13), cy + 5 * S / 2 * 1.2)], fill=(240, 208, 160, 255))
    d.polygon([(X(13), cy), (X(62), cy + e / 3), (X(62), cy + e), (X(13), cy + 3 * S)], fill=(214, 178, 128, 255))
    for k in range(3):
        yy = cy - e + (2 * e / 3) * (k + 0.5); d.ellipse((X(52), yy - e / 3, X(72), yy + e / 3), fill=(240, 208, 160, 255) if k < 2 else (214, 178, 128, 255))
    # grafite / mina
    d.polygon([(X(0), cy), (X(15), cy - 3.4 * S), (X(15), cy + 3.4 * S)], fill=tuple(cor_ponta) + (255,))
    # virola e borracha
    d.rectangle((X(372), cy - e - S, X(404), cy + e + S), fill=(196, 202, 214, 255)); d.rectangle((X(372), cy + e / 3, X(404), cy + e + S), fill=(150, 158, 174, 255))
    for v in (380, 388, 396): d.line([(X(v), cy - e - S), (X(v), cy + e + S)], fill=(128, 136, 152, 255), width=S)
    d.rounded_rectangle((X(404), cy - e, X(438), cy + e), 9 * S, fill=(232, 236, 244, 255)); d.rectangle((X(404), cy - e, X(416), cy + e), fill=(232, 236, 244, 255))
    d.rectangle((X(404), cy + e / 3, X(430), cy + e), fill=(204, 210, 224, 255))
    return im.resize((2 * R, 2 * R), Image.LANCZOS)

@functools.lru_cache(maxsize=256)
def _lapis_gira(cor_ponta, graus, lado=1):
    lay = _lapis_base(cor_ponta).rotate(-graus if lado == 2 else graus, resample=Image.BICUBIC)
    if lado < 0: lay = lay.transpose(Image.FLIP_LEFT_RIGHT)
    a = lay.getchannel("A").filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.30)); sh = Image.new("RGBA", lay.size, (20, 30, 60, 0)); sh.putalpha(a)
    return lay, sh

def poe_lapis(img, x, y, levant=0.0, cor_ponta=CANETA, t=0.0, lado=1):
    """Ponta do lápis em (x, y); o corpo sobe pra direita (lado=1) ou pra esquerda (lado=-1), balançando de leve como na mão."""
    g = 56 + 5 * math.sin(t * 9.0) + 4 * math.sin(x * 0.017 + y * 0.011); g = round(g)
    lay, sh = _lapis_gira(tuple(cor_ponta), g, lado); R = lay.width // 2; y -= levant * 16
    mm.cola(img, sh, x - R + 9 + levant * 16, y - R + 12 + levant * 20, 0.9 - 0.3 * levant)
    mm.cola(img, lay, x - R, y - R)


def vira_pagina(pag, a):
    """Página girando em torno da espiral (borda esquerda). a = 0 (deitada) .. pi/2 (de pé, some). Devolve RGBA 1080x1920."""
    c, s = math.cos(a), math.sin(a); f = 3.0 * W; k = f / (f - W * s); xr = max(2.0, W * c * k); dh = H * (k - 1) / 2
    dst = [(0, 0), (xr, -dh), (xr, H + dh), (0, H)]; src = [(0, 0), (W, 0), (W, H), (0, H)]; A = []; B = []
    for (xd, yd), (xs, ys) in zip(dst, src):
        A.append([xd, yd, 1, 0, 0, 0, -xs * xd, -xs * yd]); B.append(xs); A.append([0, 0, 0, xd, yd, 1, -ys * xd, -ys * yd]); B.append(ys)
    coef = np.linalg.solve(np.array(A, float), np.array(B, float))
    if s > 0.01: pag = Image.blend(pag, Image.new("RGBA", pag.size, (10, 20, 40, 255)), 0.24 * s)
    return pag.transform((W, H), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC), xr

@functools.lru_cache(maxsize=None)
def _sombra_dobra():
    w = 220; a = (np.linspace(1, 0, w) ** 1.7 * 120).astype(np.uint8); a = np.repeat(a[None, :], H, axis=0)
    lay = Image.new("RGBA", (w, H), (8, 16, 36, 0)); lay.putalpha(Image.fromarray(a)); return lay


# =====================================================================================================================
# roteiro no tempo da fala
# =====================================================================================================================
class Item:
    """Um rabisco na linha do tempo. pos(t) = origem na tela; t0..t1 = enquanto é desenhado; sai = quando é desfeito."""
    def __init__(s, obj, pos, t0, t1, camada, sai=None, lapis=CANETA, som_=True, some=0.22, lado=1):
        s.obj, s.pos, s.t0, s.t1, s.camada, s.sai, s.lapis, s.som, s.some, s.lado = obj, pos, t0, t1, camada, sai, lapis, som_, some, lado
    def p(s, t):
        p = prog(t, s.t0, s.t1 - s.t0)
        if s.sai is not None and t > s.sai:
            p = min(p, 1 - prog(t, s.sai, s.some))
            if p < 0.05: p = 0.0                       # desfeito: não sobra farelo de traço
        return p
    def desenha(s, img, t):
        p = s.p(t)
        if p > 0: x, y = s.pos(t); s.obj.desenha(img, x, y, p, t)
    def ponta(s, t):
        x, y = s.pos(t); px, py, lv = s.obj.ponta(prog(t, s.t0, s.t1 - s.t0)); return x + px, y + py, lv


def com_pausas(tp, pausas):
    """Cópia dos tempos com silêncio inserido depois de cada fala listada: {fala: segundos}. Guarda os cortes
    (no tempo do áudio original) em tp["pausas"] pra montar a cópia da narração com os mesmos silêncios."""
    import copy
    tp = copy.deepcopy(tp); cortes = []
    for f in sorted(pausas):
        fim = tp["falas"][f]["t1"]; prox = tp["falas"][f + 1]["t0"]
        cortes.append((round(fim + min(0.12, (prox - fim) / 2), 3), pausas[f]))
    tp["pausas"] = cortes
    desl = lambda fala: sum(p for f, p in pausas.items() if fala > f)
    for x in tp["palavras"]: d = desl(x["fala"]); x["t0"] = round(x["t0"] + d, 3); x["t1"] = round(x["t1"] + d, 3)
    for i, x in enumerate(tp["falas"]): d = desl(i); x["t0"] = round(x["t0"] + d, 3); x["t1"] = round(x["t1"] + d, 3)
    return tp

# respiros na fala (G2, 10/12): "de graça" riscado, a conta com o "?" de "sobra", o círculo no custo por km, a página
# que vira pro CTA antes do "Baixe". Nunca parado: o lápis/página seguem se mexendo.
PAUSAS = {"G2": {0: 0.4, 1: 0.4, 2: 0.5, 3: 0.4}}
FIM_CTA = 1.15                           # o CTA segura ~1 s depois do fim da fala


class Peca:
    def __init__(s, g):
        s.g = g; s.tp = tp = voz.tempos(N, g)
        if g in PAUSAS and tp.get("real"): s.tp = tp = com_pausas(tp, PAUSAS[g])
        F = lambda i: voz.fala_t(tp, i); P = lambda tr, f=None, o=0: voz.palavra_t(tp, tr, f, o)
        s.F = [F(i) for i in range(5)]
        (g0, g1), (a0, a1), (b0, b1), (c0, c1), (z0, z1) = s.F
        s.t_apaga = a0 - 0.14                  # o rabisco do gancho é apagado quando começa a fala 1
        s.t_vira = b0 - 0.12                   # a página vira quando começa a fala 2
        # "Baixe" nunca solto (10/12): o CTA entra JUNTO com a palavra "Baixe". A capa do caderno fecha por cima da
        # página logo antes; o título "Baixe agora o MinhaMoto" do mm.cta aparece (0,35 s) enquanto "Baixe" é dito.
        s.t_baixe = z0
        s.t_cta = s.t_baixe - 0.42
        s.t_capa = s.t_cta                     # o logo do CTA já vem na capa que fecha (nenhum quadro vazio na virada)
        s.t_fecha = s.t_capa + 0.36            # capa fechada
        s.dur = round(max(s.t_cta + mm.CTA_DUR, z1 + FIM_CTA), 3)
        s.itens = []; s.sfx = []; s.tremores = []
        fx = lambda x, y: (lambda t, x=x, y=y: (x, y))
        add = lambda *a, **k: s.itens.append(Item(*a, **k))
        AP = dict(sai=s.t_apaga, some=0.24)    # some do papel (apagado) na troca gancho -> fala 1

        if g == "G1":
            # página: moto em cima (fica até virar a página); embaixo a "?" do gancho, que dá lugar à conta
            # "Motoboy: você sabe quanto paga pra rodar 1 km?" -> o lápis já entra riscando a moto; depois a "?" circulada
            add(d_moto(CANETA, 1.15), fx(185, 465), -1.4, P("quanto") - 0.1, "p1")
            add(d_interrogacao(1.28, 7.0), fx(348, 1036), P("quanto") - 0.02, P("1") + 0.25, "p1", **AP)
            yc = 1205
        else:
            # página: moeda grande com cifrão em cima (riscada, depois apagada pra dar lugar à conta); embaixo a moto de entrega rodando
            # "Você pode estar trabalhando de graça e nem sabe." -> risca a moeda (o ganho) com força; as moedas escapam da moto
            quica = lambda t: (262, 930 + 3.0 * math.sin(t * 13.0))
            add(d_moto(CANETA, 1.0, 5.4), quica, -3.0, -1.0, "p1", lapis=None, som_=False)
            add(d_moedona(), fx(375, 512), -0.55, P("trabalhando") + 0.3, "p1", **AP)
            tr = P("graça") - 0.1
            add(d_risco(440, 150), fx(318, 598), tr, tr + 0.5, "p1", lapis=VERMELHO, som_=False, **AP)
            s.sfx += [(tr, som.risco(0.16, 21), -3.0), (tr + 0.17, som.risco(0.16, 22), -3.0), (tr + 0.34, som.risco(0.16, 23), -3.0), (tr + 0.02, "soco", -15)]
            s.tremores += [tr + 0.03, tr + 0.2, tr + 0.37]
            add(d_moedas_rastro(0.95, 5.2), fx(98, 950), P("e", 0) - 0.02, P("sabe.", 0) + 0.3, "p1")
            yc = 640
        s.sfx.append((s.t_apaga, som.risco(0.22, 77), -10))

        # ---------------- fala 1: "Se você não sabe quanto custa cada km, você não sabe quanto sobra no fim do dia." ----------------
        # conta rabiscada: entregas − combustível = ?   (sem valor em R$)
        t = max(P("quanto", 1) - 0.1, s.t_apaga + 0.2); add(d_pacotes(0.98), fx(118, yc - 128), t, t + 0.62, "p1")
        s.e_ent = Escrita("entregas", 700, 44, GRAFITE, graus=-2); add(s.e_ent, fx(262, yc + 178), t + 0.64, t + 0.84, "p1", som_=False)
        t = P("cada", 1) - 0.1; add(d_sinal("-"), fx(372, yc), t, t + 0.12, "p1")
        add(d_bomba(0.98), fx(446, yc - 128), t + 0.15, t + 0.8, "p1")
        s.e_comb = Escrita("combustível", 700, 44, GRAFITE, graus=-2); add(s.e_comb, fx(560, yc + 178), t + 0.82, t + 1.05, "p1", som_=False)
        t = P("você", 1, 1) - 0.02; add(d_sinal("="), fx(636, yc - 12), t, t + 0.2, "p1")
        t = P("quanto", 1, 1) - 0.05; add(d_interrogacao(0.74, 6.4, CANETA, True, 6), fx(741, yc - 124), t, t + 0.7, "p1")
        s.e_sobra = Escrita("sobra", 700, 44, GRAFITE, graus=-2); add(s.e_sobra, fx(852, yc + 178), t + 0.72, t + 0.92, "p1", som_=False)

        # ---------------- fala 2 (página 2 + celular com a tela real de Combustível) ----------------
        # "No app MinhaMoto, você lança o abastecimento e ele mostra na hora quanto custa cada km rodado."
        s.t_cel = s.t_vira + 0.25              # entrada do celular (por cima da página virando)
        # "No app MinhaMoto": o celular fica à esquerda e, na coluna da direita, o ícone oficial do app é colado na folha
        # como adesivo, "MinhaMoto" escrito à mão em azul embaixo e uma seta riscada até o celular (a marca é este app).
        try: tm = P("MinhaMoto", 2)
        except KeyError: tm = s.t_cel + 0.3
        s.t_marca = max(tm - 0.12, s.t_cel + 0.25)
        add(Adesivo(), fx(814, 652), s.t_marca, s.t_marca + 0.42, "p2", lapis=None, som_=False)
        s.e_marca = Escrita("MinhaMoto", 700, 40, mm.AZUL, graus=-3)
        add(s.e_marca, fx(812, 790), s.t_marca + 0.3, s.t_marca + 0.62, "p2", som_=False, lapis=None)   # o lápis não passa por cima da marca
        add(d_seta(((0, 0), (-14, 44), (-46, 80), (-92, 96)), CANETA, 5.0, 51), fx(770, 846), s.t_marca + 0.66, s.t_marca + 0.9, "p2", lapis=None)   # sem lápis: o corpo dele cobriria o "MinhaMoto"
        t = max(P("lança", 2) - 0.1, s.t_marca + 0.96)
        add(d_bomba(0.74, 4.8, 14), fx(752, 1000), t, t + 0.42, "p2")
        s.t_toque = P("abastecimento", 2) + 0.42
        add(d_seta(((0, 0), (-6, 60), (-40, 104), (-92, 120)), CANETA, 5.0, 53), fx(780, 1196), t + 0.45, s.t_toque - 0.06, "p2")
        s.t_zoom1 = P("mostra", 2) - 0.1        # sobe a tela e aproxima no "R$ 0,16 por km"
        tc = P("quanto", 2) - 0.05
        # destaque sem lápis por cima do print (ERROS 29): o anel se risca sozinho, por fora do texto
        add(d_circulo(128, 88, mm.LIMAO, 7.0), s.ancora(590, 1840), tc, tc + 0.4, "fone", sai=c0 - 0.2, lapis=None)

        # ---------------- fala 3 (mesmo celular: rola até a comparação de postos) ----------------
        # "E compara os postos: qual rende mais e sai mais barato. Abastecer certo é dinheiro no seu bolso."
        s.t_rola = c0 - 0.2
        s.t_sai3 = P("Abastecer", 3) - 0.15     # volta pro celular inteiro
        t = s.t_rola + 0.82                     # prova pelo texto real: "Mais econômico: Posto Central" (traço rápido, sem lápis por cima)
        add(d_sublinhado(432, GIZ, 6.0, 33, duplo=False), s.ancora(102, 4246, canto=True), t, t + 0.3, "fone", sai=s.t_sai3 - 0.1, lapis=None)
        t = t + 0.38                         # "...o preço faz o Posto Central sair mais barato."
        add(d_sublinhado(358, GIZ, 6.0, 37, duplo=False), s.ancora(101, 4374, canto=True), t, t + 0.3, "fone", sai=s.t_sai3 - 0.1, lapis=None)
        t = P("Abastecer", 3) + 0.45
        add(d_moedas(1.05), fx(684, 792), t, P("seu", 3) + 0.15, "p2")

        # ---------------- fala do CTA: "Baixe agora o MinhaMoto e descubra quanto sua moto custa por km." ----------------
        # o título do mm.cta é o texto de "Baixe agora o MinhaMoto"; o resto da fala é escrito à mão na capa, entre o
        # botão e os selos (sem legenda duplicando o texto grande do CTA).
        try: td = P("descubra", 4)
        except KeyError: td = s.t_cta + 1.8
        s.t_nota = max(td + 0.02, s.t_cta + 2.3) - s.t_cta        # depois que a mão do toque sai        # tempo local do CTA
        s.n1 = Escrita("Descubra quanto sua moto", 600, 44, (226, 234, 248), graus=-2, grao=0.06)
        s.n2 = Escrita("custa por km", 700, 48, (226, 234, 248), graus=-2, grao=0.06, destaque="km", cor_destaque=mm.LIMAO)
        s.NOTA = ((W / 2, 1256), (W / 2 + 10, 1316))

        # ---------------- som: um risco de lápis por traço, página virando, toques ----------------
        for i, it in enumerate(s.itens):
            if not it.som: continue
            t0 = max(it.t0, 0.02); d = it.t1 - t0; k = 0
            while d > 0.12:
                dd = min(d, 0.36 + 0.07 * ((i + k) % 3)); s.sfx.append((t0, som.risco(dd, 40 + i * 7 + k), -9.0)); t0 += dd + 0.07; d -= dd + 0.07; k += 1
        s.sfx += [(s.t_vira, "pagina", -5), (s.t_cel + 0.5, "pop", -11), (s.t_marca + 0.08, "pop", -12), (s.t_toque, "clique", -8),
                  (s.t_zoom1, "whoosh", -15), (s.t_rola, "whoosh_desce", -15), (s.t_sai3, "whoosh", -17),
                  (s.t_capa, "pagina", -5), (s.t_cta + 0.02, "pop", -10), (s.t_cta + 0.78, "pop", -13), (s.t_cta + 1.95, "clique", -7),
                  (s.t_cta + s.t_nota, som.risco(0.5, 91), -13), (s.t_cta + s.t_nota + 0.6, som.risco(0.4, 92), -13)]
        s.jobs = sorted([it for it in s.itens if it.lapis is not None], key=lambda it: it.t0)
        s.barreiras = [s.t_vira + 0.1, s.t_zoom1, s.t_rola + 0.2, s.t_sai3 + 0.1, s.t_capa]
        # legenda: blocos por expressão, escolhidos à mão; o bloco entra inteiro, centralizado, sempre no mesmo corpo.
        # A fala do CTA não tem legenda: o título do cartão ("Baixe agora o MinhaMoto") e a nota escrita na capa
        # ("Descubra quanto sua moto custa por km") são o texto dela (sem duplicar o texto grande do CTA).
        novo2 = tp["falas"][2]["texto"].startswith("No app")
        cortes = {0: ["Motoboy:", "você sabe quanto", "paga pra rodar", "1 km?"] if g == "G1" else ["Você pode estar", "trabalhando de graça", "e nem sabe."],
                  1: ["Se você não sabe", "quanto custa", "cada km,", "você não sabe", "quanto sobra", "no fim do dia."],
                  2: (["No app MinhaMoto,"] if novo2 else ["No MinhaMoto,"]) + ["você lança", "o abastecimento", "e ele mostra", "na hora", "quanto custa", "cada km rodado."],
                  3: ["E compara os postos:", "qual rende mais", "e sai mais barato.", "Abastecer certo", "é dinheiro", "no seu bolso."]}
        dest = {0: "1|km" if g == "G1" else "graça", 1: "sobra", 2: "km", 3: "barato|bolso"}
        s.blocos = []
        for f in range(4):
            pal = [p for p in tp["palavras"] if p["fala"] == f]; i = 0
            for c in cortes[f]:
                n = len(c.split()); b = pal[i:i + n]; assert " ".join(p["w"] for p in b) == c, (c, [p["w"] for p in b])
                assert c.split()[-1].lower().strip(",.:?") not in mm.NAO_TERMINA, c
                s.blocos.append(dict(txt=c, ini=b[0]["t0"] - 0.05, fim=b[-1]["t1"] + 0.3, dest=dest[f])); i += n
            assert i == len(pal), f
        for i, b in enumerate(s.blocos[:-1]):                    # emenda os blocos vizinhos: a fita nunca fica vazia
            if s.blocos[i + 1]["ini"] - b["fim"] < 0.6: b["fim"] = s.blocos[i + 1]["ini"]
        s.blocos[-1]["fim"] = s.t_fecha                          # a capa que fecha cobre a última legenda
        if s.blocos[0]["ini"] < 0.1: s.blocos[0]["ini"] = -0.5       # no 1º quadro a legenda já está inteira
        s.leg_tam = 76
        while max(mm.larg(b["txt"], 800, s.leg_tam) for b in s.blocos) > (mm.TX1 - mm.TX0) - 40: s.leg_tam -= 2

    # ---------- página 1 ----------
    def pagina1(s, t):
        img = folha(0)
        for it in s.itens:
            if it.camada == "p1": it.desenha(img, t)
        return img

    # ---------- celular: sempre com o topo ABAIXO da fita da legenda (nada do print fica atrás dela) ----------
    ZI = dict(larg=470, topo=490, cx=430, rolar=1)                       # inteiro, apresentado (à esquerda: o ícone do app à direita)
    Z1 = dict(larg=1000, topo=486, cx=540, rolar=900)                    # tela rolada + zoom: "R$ 0,16 por km" no meio da área
    Z2 = dict(larg=1000, topo=486, cx=540, rolar=3562)                   # comparação de postos: texto "Mais econômico" no meio
    Z3 = dict(larg=470, topo=490, cx=398, rolar=3562)                    # inteiro, à esquerda (moedas à direita)


    def estado(s, t):
        def mist(a, b, e, afasta=0.0):
            d = {k: lerp(a[k], b[k], e) for k in a}; d["larg"] -= afasta * math.sin(math.pi * e); return d
        if t < s.t_zoom1: st = dict(s.ZI)
        elif t < s.t_rola: st = mist(s.ZI, s.Z1, ease_io(prog(t, s.t_zoom1, 0.75)))
        elif t < s.t_sai3: st = mist(s.Z1, s.Z2, ease_io(prog(t, s.t_rola, 0.8)), afasta=180)
        else: st = mist(s.Z2, s.Z3, ease_io(prog(t, s.t_sai3, 0.75)))
        st["larg"] = int(round(st["larg"] / 2) * 2); st["topo"] += 2.0 * math.sin(t * 1.5)      # o aparelho respira de leve
        return st

    @staticmethod
    def _geo(st):
        larg = st["larg"]; borda = max(8, int(larg * 0.026)); tw = larg - 2 * borda; e = tw / mm.TELA_W
        h = int(tw * mm.TELA_H / mm.TELA_W) + 2 * borda
        return larg, borda, e, h, st["cx"], st["topo"] + h / 2

    def ancora(s, px, py, canto=False):
        """Posição na tela de um ponto da PÁGINA do app (px, py em px da captura, py contado na página inteira)."""
        def f(t):
            st = s.estado(t); larg, borda, e, h, cx, cy = s._geo(st)
            return (cx - larg / 2 + borda + px * e, cy - h / 2 + borda + (py - st["rolar"]) * e)
        return f

    _cel_cache = (None, None)
    def _cel(s, rolar, larg):
        k = (int(rolar), int(larg))
        if s._cel_cache[0] != k: s._cel_cache = (k, mm.celular(mm.tela(TELA_APP, max(1, int(rolar))), largura=int(larg)))
        return s._cel_cache[1]

    def poe_fone(s, img, t):
        te = t - s.t_cel
        if te < 0: return
        st = s.estado(t); larg, borda, e, h, cx, cy = s._geo(st); ent = mm.entrada_celular(te)
        if te < 1.2:
            lay = s._cel(st["rolar"], larg); mm.poe_celular(img, lay, cx, cy + ent["dy"], ent["alpha"], min(ent["k"], 1.0), ent["ang_y"])
        elif larg <= 600:
            mm.poe_celular(img, s._cel(st["rolar"], larg), cx, cy)
        else:                                   # zoom: só o trecho visível (a parte de baixo do aparelho sai do quadro)
            lay = s._cel(st["rolar"], larg); x0 = int(round(cx - larg / 2)); y0 = int(round(cy - h / 2))
            ax0, ay0 = max(0, -x0 - 150), 0; ax1, ay1 = min(lay.width, W - x0 + 150), min(lay.height, H - y0 + 150)
            rec = lay.crop((ax0, ay0, ax1, ay1)); sh, pad, dy = mm.sombra_de(rec, 30, 0.55, 22)
            mm.cola(img, sh, x0 + ax0 - pad, y0 + ay0 - pad + dy); mm.cola(img, rec, x0 + ax0, y0 + ay0)
        tq = t - s.t_toque                      # toque no botão real "Registrar abastecimento"
        if 0 <= tq <= 0.5:
            x, y = s.ancora(590, 2120)(t); mm.toque(img, x, y, tq)

    def pagina2(s, t):
        img = folha(300)
        for it in s.itens:
            if it.camada != "p2": continue
            if it.t1 < s.t_zoom1 + 0.1 and t > s.t_zoom1 + 0.6: continue          # a bomba some atrás do celular no zoom
            it.desenha(img, t)
        s.poe_fone(img, t)
        for it in s.itens:
            if it.camada == "fone": it.desenha(img, t)
        return img

    # ---------- lápis ----------
    def lapis(s, img, t):
        atual = None; ant = None; prox = None
        for it in s.jobs:
            if it.t0 <= t <= it.t1: atual = it
            elif it.t1 < t: ant = it if (ant is None or it.t1 > ant.t1) else ant
            elif it.t0 > t and prox is None: prox = it
        if atual is not None:
            x, y, lv = atual.ponta(t); poe_lapis(img, x, y, lv, atual.lapis, t, atual.lado); return
        barra = lambda a, b: any(a < q < b for q in s.barreiras)
        fora = lambda it, x: (x + 170 * (1 if it.lado > 0 else -1), 2420.0)                  # a mão entra e sai por baixo
        if (ant is not None and prox is not None and prox.t0 - ant.t1 <= 0.8 and not barra(ant.t1, prox.t0) and ant.lado == prox.lado
                and "fone" not in (ant.camada, prox.camada)):            # sobre a tela do app o lápis nunca fica parado: risca e sai
            e = ease_io((t - ant.t1) / (prox.t0 - ant.t1)); a = ant.ponta(t); b = prox.ponta(prox.t0)
            poe_lapis(img, lerp(a[0], b[0], e), lerp(a[1], b[1], e), math.sin(e * math.pi), prox.lapis if e > 0.5 else ant.lapis, t, ant.lado); return
        DT = 0.36
        if ant is not None and t - ant.t1 < DT and not barra(ant.t1, t + 1e-3):
            e = (t - ant.t1) / DT; e = e * e; a = ant.ponta(t); f = fora(ant, a[0])
            poe_lapis(img, lerp(a[0], f[0], e), lerp(a[1], f[1], e), min(1.0, e * 4), ant.lapis, t, ant.lado); return
        if prox is not None and prox.t0 - t < DT and not barra(t, prox.t0):
            e = ease(1 - (prox.t0 - t) / DT); b = prox.ponta(prox.t0); f = fora(prox, b[0])
            poe_lapis(img, lerp(f[0], b[0], e), lerp(f[1], b[1], e), 1 - e, prox.lapis, t, prox.lado)

    # ---------- legenda (fita opaca + bloco inteiro; a fita só existe enquanto tem texto) ----------
    def legenda(s, img, t):
        for b in s.blocos:
            if not (b["ini"] <= t < b["fim"]): continue
            emenda_antes = any(o["fim"] == b["ini"] for o in s.blocos); emenda_depois = any(o["ini"] == b["fim"] for o in s.blocos)
            a_fita = min(1.0 if emenda_antes else clamp((t - b["ini"]) / 0.1 + 0.4), 1.0 if emenda_depois else clamp((b["fim"] - t) / 0.12))
            poe_fita(img, a_fita)
            dt = t - b["ini"]; k = 0.9 + 0.1 * mm.mola(clamp(dt / 0.24)); a = (1.0 if emenda_antes else clamp(dt / 0.08)) * a_fita; tm = s.leg_tam   # troca de bloco sem quadro de fita vazia
            cy = (FITA[1] + FITA[3]) / 2; x = W / 2 - mm.larg(b["txt"], 800, tm) / 2
            for w in b["txt"].split(" "):
                lw = mm.larg(w, 800, tm); cxw = W / 2 + (x + lw / 2 - W / 2) * k
                if w.strip(",.:;!?") == "MinhaMoto":       # a marca na legenda sempre em azul claro (10/12), nunca limão
                    mm.texto(img, w, cxw, cy - tm * 0.78 * k, 800, tm, mm.AZUL_CLARO, a, "", mm.LIMAO, "m", True, k, 3)
                else:
                    mm.texto(img, w, cxw, cy - tm * 0.78 * k, 800, tm, mm.BRANCO, a, b["dest"], mm.LIMAO, "m", True, k, 3)
                x += mm.larg(w + " ", 800, tm)
            return

    # ---------- CTA: mm.cta com "MinhaMoto" em azul claro no título + o resto da fala escrito à mão ----------
    def cta(s, img, tc):
        # o mm.py pinta o destaque do título com mm.LIMAO: troca só durante a chamada (o cartão "7 dias grátis" já ⚠️ OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, 1.0.9 na loja): so com OK do Leo (D-20261217-produto-3)
        # está em cache e segue limão), como no estilo_2.py.
        mm._cartao_oferta(); limao = mm.LIMAO
        try:
            mm.LIMAO = mm.AZUL_CLARO; mm.cta(img, tc, fundo=False)
        finally:
            mm.LIMAO = limao
        p1 = prog(tc, s.t_nota, 0.75); p2 = prog(tc, s.t_nota + 0.8, 0.5)
        (x1, y1), (x2, y2) = s.NOTA
        s.n1.desenha(img, x1, y1, ease(p1), tc); s.n2.desenha(img, x2, y2, ease(p2), tc)
        if p2 >= 1:                                              # "km" ganha um sublinhado limão riscado (fervendo: o fim do CTA não congela)
            cx2 = x2 + s.n2.w0 / 2 - mm.larg("km", 700, 48) / 2 - 4
            d_sublinhado(78, mm.LIMAO, 5.0, 57, duplo=False).desenha(img, cx2 - 39, y2 + 30, prog(tc, s.t_nota + 1.4, 0.25), tc)

    # ---------- o quadro ----------
    def desenha(s, t):
        if t >= s.t_fecha:
            tc = t - s.t_cta; img = capa().copy()
            pul = 0.5 + 0.5 * math.sin(tc * 5.2); kb = prog(tc, 2.3, 0.5)          # brilho pulsando atrás do botão
            if kb > 0: mm.brilho(img, W / 2, 1140, 420 + 50 * pul, mm.AZUL_CLARO, (0.20 + 0.30 * pul) * kb)
            rng = np.random.default_rng(5)                                          # poeira de grafite subindo (fora do texto)
            for i in range(16):
                x0, y0, v, f = rng.uniform(110, 970), rng.uniform(0, 1), rng.uniform(40, 90), rng.uniform(0, 6.28)
                y = 1560 - ((y0 * 520 + tc * v) % 520); a = 0.55 * math.sin(math.pi * ((1560 - y) / 520)) * prog(tc, 0.4, 0.6)
                if 1040 < y < 1370 and 150 < x0 < 930: continue
                mm.disco(img, x0 + 14 * math.sin(tc * 1.3 + f), y, 3 + (i % 3), mm.AZUL_CLARO if i % 4 else mm.LIMAO, a)
            ag = prog(tc, 1.0, 0.5)                                                 # a metade de cima também não congela: brilhos em volta do logo
            for i, (dx, dy) in enumerate(((-300, 380), (300, 400), (-370, 580), (370, 580), (-210, 300), (225, 310))):
                f = (tc * 0.75 + i * 0.29) % 1.0; kk = math.sin(math.pi * f) * ag
                if kk > 0.03:
                    mm.brilho(img, W / 2 + dx, dy - 30 * f, 46 * kk + 8, mm.AZUL_CLARO, 0.8 * kk); mm.disco(img, W / 2 + dx, dy - 30 * f, 3 + 5 * kk, mm.BRANCO, kk)
            s.cta(img, tc)
            d_brilhos().desenha(img, 160 - 6 * pul, 1140, prog(tc, 2.5, 0.35), t)   # risquinhos do caderno em volta do botão (fervendo)
            return img
        tv = t - s.t_vira
        if tv < 0:
            img = s.pagina1(t); s.lapis(img, t)
        elif tv < 0.6:
            img = s.pagina2(t); a = ease_io(tv / 0.6) * math.pi / 2
            if a < math.pi / 2 - 0.02:
                pg1, xr = vira_pagina(s.pagina1(t), a)
                mm.cola(img, _sombra_dobra(), xr, 0, 0.9 * math.sin(a) + 0.1); img.alpha_composite(pg1)
        else:
            img = s.pagina2(t); s.lapis(img, t)
        for tr in s.tremores:                                   # a mão pesa no risco: a folha treme
            d = t - tr
            if 0 <= d < 0.16:
                k = (1 - d / 0.16); img = mm.camera(img, 1.016, tremor=(9 * k * math.sin(d * 95), 7 * k * math.cos(d * 80)))
        s.legenda(img, t)
        tcp = t - s.t_capa
        if tcp >= 0:                                            # a capa do caderno fecha por cima (vira o fundo do CTA)
            a = (1 - ease_io(tcp / (s.t_fecha - s.t_capa))) * math.pi / 2
            cv = capa().copy()
            if t >= s.t_cta: s.cta(cv, t - s.t_cta)
            cp, xr = vira_pagina(cv, a); mm.cola(img, _sombra_dobra(), xr, 0, 0.9 * math.sin(a) + 0.1); img.alpha_composite(cp)
        return img


# =====================================================================================================================
# saída
# =====================================================================================================================
def caminhos(g):
    base = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    return base + ".mp4", base + " - folha.jpg", base + " - recortes.jpg"

def tempos_chave(pc):
    P = lambda tr, f=None, o=0: voz.palavra_t(pc.tp, tr, f, o); F = pc.F
    return dict(primeiro=0.0, gancho=pc.t_apaga - 0.15, conta=F[1][1] + 0.1, app=pc.t_marca + 0.95, celular=pc.t_cel + 1.3,
                custo_km=P("rodado", 2) + 0.2, postos=P("barato", 3) + 0.3, bolso=F[3][1] + 0.05, vira_cta=pc.t_capa + 0.18,
                baixe=pc.t_baixe + 0.05, nota=pc.t_cta + pc.t_nota + 0.5, cta=pc.t_cta + 3.0, fim=pc.dur - 0.05)

def voz_com_pausas(mp3, cortes, saida):
    """Cópia da narração com silêncio inserido em cada corte [(t no áudio original, segundos)]. O MP3 não muda."""
    import subprocess, soundfile as sf
    bruto = saida.replace(".wav", "_orig.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(som.SR), bruto], check=True)
    x, sr = sf.read(bruto); partes = []; ini = 0; f = int(0.012 * sr)
    for corte, pausa in sorted(cortes):
        k = int(corte * sr); a = x[ini:k].copy(); a[-f:] *= np.linspace(1, 0, f)
        if ini > 0: a[:f] *= np.linspace(0, 1, f)
        partes += [a, np.zeros(int(pausa * sr))]; ini = k
    b = x[ini:].copy(); b[:f] *= np.linspace(0, 1, f); partes.append(b)
    sf.write(saida, np.concatenate(partes), sr); return saida

def audio(pc):
    os.makedirs(TMP, exist_ok=True); wav = os.path.join(TMP, f"audio_{pc.g}.wav")
    tr = som.trilha(pc.dur, estilo="caderno", impactos=[pc.t_cta], subidas=[(pc.t_cta - 1.0, pc.t_cta)], seed=6)
    vz = pc.tp.get("audio")
    if vz and pc.tp.get("pausas"): vz = voz_com_pausas(vz, pc.tp["pausas"], os.path.join(TMP_VOZ, f"voz_{pc.g}_pausas.wav"))
    som.mixar(wav, pc.dur, voz=vz, trilha_=tr, sfx=[(max(0.0, t), n, db) for t, n, db in pc.sfx if t < pc.dur - 0.05])
    return wav

def confere(pc):
    """Trava de formato: todo texto de tela dentro de x 140–940 / y 300–1500 no momento em que é lido."""
    for nome in ("e_lucro", "e_ent", "e_comb", "e_sobra", "e_marca"):
        e = getattr(pc, nome, None)
        if e is None: continue
        it = next(i for i in pc.itens if i.obj is e); x, y = it.pos(it.t1 + 0.05); cx = e.caixa(x, y)
        assert not mm.fora_da_area(cx, texto_=True), (nome, cx)
    for it in pc.itens:                                        # rabiscos do papel dentro de x 90–990 / y 300–1500
        if isinstance(it.obj, Desenho) and it.camada != "fone":
            x, y = it.pos(max(0.0, it.t1) + 0.05); o = it.obj; cx = (x + o.bx + 6, y + o.by + 6, x + o.bx + o.w - 6, y + o.by + o.h - 6)
            assert not mm.fora_da_area(cx), (it.t0, cx)
    assert not mm.fora_da_area(FITA, texto_=False)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; g = args[0] if args else "G1"
    if "--rabiscos" in sys.argv:
        os.makedirs(TMP, exist_ok=True); img = folha(0)
        for d, (x, y) in ((d_moto(), (60, 40)), (d_interrogacao(), (700, 520)), (d_pacotes(), (60, 620)), (d_bomba(), (360, 620)),
                          (d_moedas(), (60, 920)), (d_moedas_rastro(), (420, 960)), (d_risco(), (140, 1420)), (d_sublinhado(), (200, 1600)),
                          (d_circulo(152, 94, mm.LIMAO), (800, 1100)), (d_seta(((0, 0), (10, 110), (64, 196), (128, 222))), (640, 1250))):
            d.desenha(img, x, y, 1.0)
        poe_lapis(img, 600, 1750); p = os.path.join(TMP, "rabiscos.png"); img.convert("RGB").save(p); print(p); return
    pc = Peca(g); confere(pc); mp4, folha_jpg, rec_jpg = caminhos(g); ch = tempos_chave(pc)
    print(f"R1-{N} {g}: {pc.dur:.2f} s ({'voz real' if pc.tp['real'] else 'tempo estimado, sem voz'})")
    if "--quadros" in sys.argv:
        extra = [float(a.split("=")[1]) for a in sys.argv if a.startswith("--t=")]
        ts = sorted(set([round(v, 2) for v in ch.values()] + extra)) if "--so" not in sys.argv else extra
        for p in mm.render(None, pc.dur, pc.desenha, so_quadros=ts, pasta_quadros=os.path.join(TMP, f"quadros_{g}")): print(p)
        return
    os.makedirs(voz.PECAS, exist_ok=True); wav = audio(pc)
    mm.render(mp4, pc.dur, pc.desenha, audio=wav)
    mm.folha_quadros(mp4, folha_jpg, fps=3, colunas=10, larg_q=216)
    mm.folha_recortes([pc.desenha(ch[k]) for k in ("primeiro", "gancho", "app", "custo_km", "postos", "cta")], rec_jpg,
                      rotulos=["1º quadro", "gancho", "no app MinhaMoto", "prova: custo por km", "prova: postos", "CTA"])
    print(mp4); print(folha_jpg); print(rec_jpg)

if __name__ == "__main__":
    main()
