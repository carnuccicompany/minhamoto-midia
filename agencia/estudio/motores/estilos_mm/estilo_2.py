#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 2 "Acendeu no painel" · 3D low-poly feito do zero (numpy + PIL).

    python estilo_2.py G1            -> MP4 + folha + recortes
    python estilo_2.py G2
    python estilo_2.py G1 --quadros  -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/p2/quadros-G1)

Motor: malhas de quadriláteros, câmera em perspectiva, recorte no plano próximo, descarte de face de costas, ordenação
por profundidade (com camadas), sombreamento chapado (sol + ambiente de céu/chão), névoa de profundidade e sombra
projetada no chão. Desenha em 2x com PIL e reduz (sem serrilhado).
Cenário: avenida de dia, fim de tarde claro (nada de noite/neon). Marca: jaqueta e capacete nos azuis oficiais + celular.
"""
import os, sys, math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import mm, voz, som
from mm import W, H, FPS, clamp, ease, ease_io, mola, lerp, prog, mix

N_PECA, NOME = 2, "Acendeu no painel"
PECAS = voz.PECAS
TMP = os.path.normpath(os.path.join(mm.AGENCIA, "..", "..", "_tmp", "p2"))
SS = 2                                   # desenha em 2x e reduz
EM, DS, SH, NF = 1, 2, 4, 8              # sem sombreamento · dupla face · projeta sombra · sem névoa
NEAR = 0.12

def _n(v):
    v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)

# luz de fim de tarde claro: sol morno vindo da frente-esquerda, ambiente frio do céu
LUZ = _n((0.30, 0.72, 0.62))
SOL = np.array((0.56, 0.50, 0.40)); AMB_CEU = np.array((0.60, 0.65, 0.76)); AMB_CHAO = np.array((0.46, 0.44, 0.45))
NEVOA = np.array((226., 233., 238.)); NEVOA_D = 120.0
COR_SOMBRA, F_SOMBRA = (44, 58, 104), 70


# ====================== motor 3D ======================
class Malha:
    __slots__ = ("q", "c", "b", "f", "l")
    def __init__(s, q, c, b, f, l): s.q, s.c, s.b, s.f, s.l = q, c, b, f, l

def malha(q, cor, bias=0.0, flags=0, camada=4):
    q = np.asarray(q, float).reshape(-1, 4, 3); n = len(q)
    return Malha(q, np.broadcast_to(np.asarray(cor, float), (n, 3)).copy(), np.full(n, float(bias)), np.full(n, flags, int), np.full(n, camada, int))

def junta(ms):
    ms = [m for m in ms if m is not None and len(m.q)]
    return Malha(np.concatenate([m.q for m in ms]), np.concatenate([m.c for m in ms]), np.concatenate([m.b for m in ms]),
                 np.concatenate([m.f for m in ms]), np.concatenate([m.l for m in ms]))

def mover(m, R=None, t=None, piv=(0, 0, 0)):
    q = m.q
    if R is not None: piv = np.asarray(piv, float); q = (q - piv) @ R.T + piv
    if t is not None: q = q + np.asarray(t, float)
    return Malha(q, m.c, m.b, m.f, m.l)

def com(m, bias=None, flags=None, camada=None, cor=None):
    if bias is not None: m.b[:] = bias
    if flags is not None: m.f[:] = flags
    if camada is not None: m.l[:] = camada
    if cor is not None: m.c[:] = cor
    return m

def rot(eixo, graus):
    a = math.radians(graus); c, s = math.cos(a), math.sin(a)
    if not isinstance(eixo, str):
        k = _n(eixo); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        return np.eye(3) + s * K + (1 - c) * (K @ K)
    if eixo == "x": return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])     # + = inclina pra baixo (frente desce)
    if eixo == "y": return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])     # + = vira pra direita
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])                     # z: + = deita pra esquerda

def normais(q):
    n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)

def orienta(q, centro):
    """Faz a normal de cada face apontar pra fora (longe de `centro`)."""
    q = np.asarray(q, float).reshape(-1, 4, 3)
    n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); inv = (n * (q.mean(1) - np.asarray(centro, float))).sum(1) < 0
    q[inv] = q[inv][:, ::-1]; return q

_F8 = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
def caixa8(P, cor, **kw):
    """Hexaedro: P = 8 pontos (anel de baixo 0-3, anel de cima 4-7)."""
    P = np.asarray(P, float); return malha(orienta(np.array([[P[i] for i in f] for f in _F8]), P.mean(0)), cor, **kw)

def caixa(c, s, cor, R=None, **kw):
    c = np.asarray(c, float); x, y, z = np.asarray(s, float) / 2
    P = np.array([[-x, -y, -z], [x, -y, -z], [x, -y, z], [-x, -y, z], [-x, y, -z], [x, y, -z], [x, y, z], [-x, y, z]])
    if R is not None: P = P @ R.T
    return caixa8(P + c, cor, **kw)

def prisma(p0, p1, r0, r1=None, n=6, cor=(128, 128, 128), u=(1, 0, 0), tampas=(True, True), ang=0.0, **kw):
    """Prisma/tronco entre dois pontos; r = raio ou (raio_u, raio_v)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = _n(p1 - p0); u = np.asarray(u, float); u = u - d * (u @ d)
    if np.linalg.norm(u) < 1e-6: u = np.cross(d, (0, 1, 0)) if abs(d[1]) < 0.9 else np.cross(d, (0, 0, 1))
    u = _n(u); v = np.cross(d, u)
    r1 = r0 if r1 is None else r1
    r0 = (r0, r0) if np.isscalar(r0) else r0; r1 = (r1, r1) if np.isscalar(r1) else r1
    a = ang + 2 * np.pi * np.arange(n) / n; ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]
    A = p0 + r0[0] * ca * u + r0[1] * sa * v; B = p1 + r1[0] * ca * u + r1[1] * sa * v
    Q = [[A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]] for k in range(n)]
    if tampas[0]: Q += [[p0, A[(k + 1) % n], A[k], A[k]] for k in range(n)]
    if tampas[1]: Q += [[p1, B[k], B[(k + 1) % n], B[(k + 1) % n]] for k in range(n)]
    return malha(orienta(np.array(Q), (p0 + p1) / 2), cor, **kw)

def anel(c, r0, r1, n, cor, ref, **kw):
    """Coroa circular no plano x = c.x (parede de pneu/aro)."""
    c = np.asarray(c, float); a = 2 * np.pi * np.arange(n + 1) / n
    P = lambda r, k: c + np.array((0, r * math.cos(a[k]), r * math.sin(a[k])))
    return malha(orienta(np.array([[P(r0, k), P(r1, k), P(r1, k + 1), P(r0, k + 1)] for k in range(n)]), ref), cor, **kw)

def _oct(z, yc, hw, hh, ch=0.36):
    return np.array([(hw, yc - hh * (1 - ch), z), (hw, yc + hh * (1 - ch), z), (hw * (1 - ch), yc + hh, z), (-hw * (1 - ch), yc + hh, z),
                     (-hw, yc + hh * (1 - ch), z), (-hw, yc - hh * (1 - ch), z), (-hw * (1 - ch), yc - hh, z), (hw * (1 - ch), yc - hh, z)])

def loft(secs, cor, ch=0.36, **kw):
    """Corpo facetado ao longo de z: secs = [(z, y_centro, meia_larg, meia_alt)], seção octogonal."""
    S = [_oct(*s, ch=ch) for s in secs]; Q = []
    for a, b in zip(S[:-1], S[1:]):
        q = np.array([[a[k], a[(k + 1) % 8], b[(k + 1) % 8], b[k]] for k in range(8)]); Q.append(orienta(q, (a.mean(0) + b.mean(0)) / 2))
    cen = np.mean([s.mean(0) for s in S], 0)
    for s in (S[0], S[-1]):
        c = s.mean(0); Q.append(orienta(np.array([[c, s[k], s[(k + 1) % 8], s[(k + 1) % 8]] for k in range(8)]), cen))
    return malha(np.concatenate(Q), cor, **kw)

def revol(perfil, n, cor, **kw):
    """Sólido de revolução em torno de Y: perfil = [(raio, y)] de baixo pra cima. Ângulo 0 = +z, cresce pra +x."""
    a = 2 * np.pi * np.arange(n) / n; Q = []
    P = lambda r, y, k: np.array((r * math.sin(a[k % n]), y, r * math.cos(a[k % n])))
    for (r0, y0), (r1, y1) in zip(perfil[:-1], perfil[1:]):
        for k in range(n): Q.append([P(r0, y0, k), P(r0, y0, k + 1), P(r1, y1, k + 1), P(r1, y1, k)])
    (rb, yb) = perfil[0]
    if rb > 1e-6: Q += [[np.array((0, yb, 0)), P(rb, yb, k), P(rb, yb, k + 1), P(rb, yb, k + 1)] for k in range(n)]
    ym = np.mean([p[1] for p in perfil])
    return malha(orienta(np.array(Q), (0, ym, 0)), cor, **kw)


def camera(pos, alvo, fov, centro=(W / 2, H / 2), giro=0.0):
    pos = np.asarray(pos, float); fw = _n(np.asarray(alvo, float) - pos); r = _n(np.cross((0, 1, 0), fw)); u = np.cross(fw, r)
    if giro:
        a = math.radians(giro); r, u = r * math.cos(a) + u * math.sin(a), u * math.cos(a) - r * math.sin(a)
    return dict(pos=pos, R=np.stack([r, u, fw]), f=(H / 2) / math.tan(math.radians(fov) / 2), c=centro)

def projeta(cam, p):
    pc = (np.asarray(p, float) - cam["pos"]) @ cam["R"].T; z = max(pc[2], 1e-3)
    return cam["c"][0] + cam["f"] * pc[0] / z, cam["c"][1] - cam["f"] * pc[1] / z, pc[2]

_CEU_E = np.array([-1.0, 0.0, 0.07, 0.22, 0.48, 1.0])
_CEU_C = np.array([(226, 233, 238), (228, 235, 240), (178, 211, 240), (104, 168, 232), (48, 116, 212), (30, 92, 196)], float)
def ceu(cam):
    """Céu em degradê pela elevação do raio (acompanha a inclinação da câmera)."""
    R = cam["R"]
    if abs(R[0, 1]) < 1e-6:
        dy = (cam["c"][1] - (np.arange(H * SS) + 0.5) / SS) / cam["f"]; e = (R[1, 1] * dy + R[2, 1]) / np.sqrt(dy * dy + 1)
        col = np.stack([np.interp(e, _CEU_E, _CEU_C[:, k]) for k in range(3)], -1).astype(np.uint8)[:, None, :]
        return Image.fromarray(col, "RGB").resize((W * SS, H * SS), Image.NEAREST)
    gw, gh = 54, 96; x = (np.arange(gw) + 0.5) * W / gw; y = (np.arange(gh) + 0.5) * H / gh
    dx = (x[None, :] - cam["c"][0]) / cam["f"]; dy = (cam["c"][1] - y[:, None]) / cam["f"]; R = cam["R"]
    e = (R[0, 1] * dx + R[1, 1] * dy + R[2, 1]) / np.sqrt(dx * dx + dy * dy + 1)
    arr = np.stack([np.interp(e, _CEU_E, _CEU_C[:, k]) for k in range(3)], -1)
    return Image.fromarray(arr.astype(np.uint8), "RGB").resize((W * SS, H * SS), Image.BILINEAR)

def _recorta(p):
    """Recorta um polígono (k,3 no espaço da câmera) no plano z = NEAR."""
    out = []; n = len(p)
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]; ia, ib = a[2] >= NEAR, b[2] >= NEAR
        if ia: out.append(a)
        if ia != ib: k = (NEAR - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * k)
    return out

def _poligonos(q, cam):
    """(n,4,3) do mundo -> lista de polígonos 2D (já em 2x), com recorte no plano próximo. Devolve (índice, pontos)."""
    pc = (q - cam["pos"]) @ cam["R"].T; z = pc[:, :, 2]; f = cam["f"] * SS; cx, cy = cam["c"][0] * SS, cam["c"][1] * SS
    ok = z.min(1) >= NEAR; parc = (~ok) & (z.max(1) > NEAR); out = []
    if ok.any():
        i = np.nonzero(ok)[0]; p = pc[i]; sx = cx + f * p[:, :, 0] / p[:, :, 2]; sy = cy - f * p[:, :, 1] / p[:, :, 2]
        vis = (sx.max(1) > 0) & (sx.min(1) < W * SS) & (sy.max(1) > 0) & (sy.min(1) < H * SS)
        P = np.stack([sx, sy], -1)[vis].reshape(-1, 8).tolist(); out = list(zip(i[vis].tolist(), P))
    for i in np.nonzero(parc)[0]:
        r = _recorta(list(pc[i]))
        if len(r) >= 3:
            pts = []
            for v in r: pts += [min(max(cx + f * v[0] / v[2], -30000), 30000), min(max(cy - f * v[1] / v[2], -30000), 30000)]
            out.append((int(i), pts))
    return out, z.mean(1)

def render3d(cena, cam, sombras=True):
    """Desenha a cena (Malha no espaço do mundo) e devolve imagem RGB 1080x1920."""
    q, flags = cena.q, cena.f
    nrm = normais(q); vd = ((q.mean(1) - cam["pos"]) * nrm).sum(1); ds = (flags & DS) > 0
    vis = (vd < 0) | ds
    nl = np.where(((vd > 0) & ds)[:, None], -nrm, nrm)
    ndl = np.clip(nl @ LUZ, 0, 1); hemi = 0.5 + 0.5 * nl[:, 1]
    luz = AMB_CHAO * (1 - hemi)[:, None] + AMB_CEU * hemi[:, None] + SOL * ndl[:, None]
    col = np.where(((flags & EM) > 0)[:, None], cena.c, cena.c * luz)
    iv = np.nonzero(vis)[0]
    polys, zm = _poligonos(q[iv], cam)
    fk = 1 - np.exp(-np.maximum(zm, 0) / NEVOA_D); fk = np.where((flags[iv] & NF) > 0, fk * 0.12, fk)
    colv = col[iv]; colv = np.clip(colv + (NEVOA - colv) * fk[:, None], 0, 255).astype(np.uint8)
    cam_l = cena.l[iv]; chave = -(zm - cena.b[iv])
    itens = [(int(cam_l[i]), float(chave[i]), p, (int(colv[i, 0]), int(colv[i, 1]), int(colv[i, 2]))) for i, p in polys]
    itens.sort(key=lambda it: (it[0], it[1]))
    img = ceu(cam); d = ImageDraw.Draw(img); fez_sombra = not sombras
    for cam_i, _, p, c in itens:
        if cam_i >= 2 and not fez_sombra:
            _sombras(img, cena, nrm, cam); fez_sombra = True
        d.polygon(p, fill=c)
    return img.reduce(SS)

def _sombras(img, cena, nrm, cam):
    sel = ((cena.f & SH) > 0) & ((nrm @ LUZ) > 0.02)
    if not sel.any(): return
    q = cena.q[sel]; ps = q - LUZ * (q[:, :, 1:2] / LUZ[1]); ps[:, :, 1] = 0.0
    polys, _ = _poligonos(ps, cam); m = Image.new("L", img.size, 0); dm = ImageDraw.Draw(m)
    for _, p in polys: dm.polygon(p, fill=F_SOMBRA)
    bb = m.getbbox()
    if bb: img.paste(COR_SOMBRA, bb, m.crop(bb))


# ====================== modelos ======================
PRATA, GRAF, PRETO3, CROMO, MOTOR = (226, 230, 236), (54, 58, 68), (30, 32, 38), (172, 178, 190), (104, 108, 120)
JAQ, CAPA, VISOR, CALCA, LUVA = mm.AZUL, (14, 44, 98), (16, 20, 34), (52, 58, 74), (26, 28, 34)

def roda(zc, ang):
    c = np.array((0, 0.30, zc)); ex = np.array((1.0, 0, 0)); P = []
    P.append(prisma(c - 0.05 * ex, c + 0.05 * ex, 0.30, n=18, cor=(36, 38, 46), u=(0, 1, 0), tampas=(False, False)))
    for s in (-1, 1):
        P.append(anel(c + s * 0.05 * ex, 0.225, 0.30, 18, (44, 46, 54), c))
        P.append(anel(c + s * 0.052 * ex, 0.185, 0.225, 18, (158, 164, 176), c, bias=0.03))
        P.append(anel(c + s * 0.040 * ex, 0.0, 0.185, 9, (40, 43, 52), c))
    for k in range(5):
        R = rot("x", math.degrees(ang) + 72 * k)
        P.append(caixa(c + R @ np.array((0, 0.105, 0)), (0.094, 0.19, 0.036), (150, 156, 168), R=R, bias=0.05))
    P.append(prisma(c - 0.075 * ex, c + 0.075 * ex, 0.048, n=8, cor=(112, 118, 130), u=(0, 1, 0), bias=0.09))
    return junta(P)

def arco(c, r, a0, a1, n, larg, esp, cor, **kw):
    """Paralama: n caixas ao longo de um arco no plano yz (ângulo 0 = +z, 90 = +y)."""
    P = []; c = np.asarray(c, float)
    for k in range(n):
        b0, b1 = math.radians(lerp(a0, a1, k / n)), math.radians(lerp(a0, a1, (k + 1) / n)); pts = []
        for rr in (r, r + esp):
            for (b, x) in ((b0, -larg / 2), (b0, larg / 2), (b1, larg / 2), (b1, -larg / 2)):
                pts.append(c + np.array((x, rr * math.sin(b), rr * math.cos(b))))
        P.append(caixa8(pts, cor, **kw))
    return junta(P)

# painel: quadrilátero em coordenadas locais da moto (TL, TR, BR, BL vistos pelo piloto)
_PN_C = np.array((0, 1.168, 1.022)); _PN_U = _n((0, 0.62, 0.78)); _PN_N = _n((0, 0.78, -0.62)); _PN_W, _PN_H = 0.150, 0.094
PAINEL_LOCAL = np.array([_PN_C + (-_PN_W, 0, 0) + _PN_U * _PN_H, _PN_C + (_PN_W, 0, 0) + _PN_U * _PN_H,
                         _PN_C + (_PN_W, 0, 0) - _PN_U * _PN_H, _PN_C + (-_PN_W, 0, 0) - _PN_U * _PN_H])
EIXO_DIR = (np.array((0, 0.30, 1.30)), np.array((0, 0.99, 0.955)))     # eixo da direção (garfo)

@functools.lru_cache(maxsize=2)
def _moto_fixa():
    """Parte que não gira com o guidão."""
    P = []
    # tanque + faixa azul (marca em detalhe)
    P.append(loft([(0.40, 0.845, 0.095, 0.060), (0.52, 0.885, 0.150, 0.105), (0.74, 0.905, 0.168, 0.125), (0.88, 0.885, 0.135, 0.105), (0.945, 0.86, 0.085, 0.07)], PRATA))
    for s in (-1, 1):
        P.append(caixa8([(s * 0.150, 0.86, 0.52), (s * 0.162, 0.86, 0.52), (s * 0.176, 0.87, 0.80), (s * 0.166, 0.87, 0.80),
                         (s * 0.150, 0.925, 0.52), (s * 0.162, 0.925, 0.52), (s * 0.176, 0.95, 0.80), (s * 0.166, 0.95, 0.80)], mm.AZUL, bias=0.04))
    P.append(prisma((0, 1.012, 0.80), (0, 1.03, 0.80), 0.035, n=8, cor=(60, 64, 74), bias=0.03))            # tampa do tanque
    # banco, rabeta, tampas laterais
    P.append(loft([(-0.36, 0.875, 0.105, 0.035), (-0.10, 0.865, 0.140, 0.045), (0.24, 0.835, 0.135, 0.045), (0.45, 0.845, 0.09, 0.035)], PRETO3, bias=0.01))
    P.append(loft([(-0.46, 0.83, 0.06, 0.035), (-0.24, 0.79, 0.125, 0.065), (0.12, 0.72, 0.135, 0.105), (0.40, 0.70, 0.115, 0.115)], PRATA))
    P.append(caixa((0, 0.80, -0.475), (0.10, 0.045, 0.03), (120, 44, 50)))                                    # lanterna (discreta)
    P.append(arco((0, 0.30, 0), 0.335, 62, 172, 5, 0.13, 0.02, GRAF))                                         # paralama traseiro
    P.append(caixa((0, 0.60, -0.50), (0.17, 0.11, 0.012), (206, 208, 212), R=rot("x", 18)))                   # placa sem nada escrito
    # bagageiro + baú (moto de trabalho)
    P.append(caixa((0, 0.925, -0.36), (0.26, 0.02, 0.34), (40, 42, 50)))
    P.append(caixa((0, 1.085, -0.38), (0.42, 0.29, 0.40), (66, 72, 88)))
    P.append(caixa((0, 1.245, -0.38), (0.44, 0.035, 0.42), (88, 94, 112)))
    P.append(caixa((0, 1.10, -0.584), (0.20, 0.03, 0.01), mm.LIMAO, flags=EM, bias=0.02))                     # refletivo pequeno
    # escapamento
    P.append(prisma((0.10, 0.60, 0.80), (0.145, 0.33, 0.74), 0.022, n=6, cor=CROMO))
    P.append(prisma((0.145, 0.33, 0.74), (0.17, 0.32, 0.20), 0.022, n=6, cor=CROMO))
    P.append(prisma((0.17, 0.32, 0.22), (0.20, 0.43, -0.44), 0.036, 0.056, n=8, cor=CROMO))
    P.append(prisma((0.20, 0.43, -0.44), (0.203, 0.435, -0.47), 0.04, n=8, cor=(60, 62, 70)))
    # quadro, balança, amortecedores, pedaleiras, protetor de corrente
    P.append(prisma((0, 0.93, 0.93), (0, 0.50, 0.80), 0.022, n=5, cor=PRETO3))
    P.append(prisma((0, 0.72, 0.30), (0, 0.50, 0.30), 0.02, n=5, cor=PRETO3))
    for s in (-1, 1):
        P.append(prisma((s * 0.085, 0.40, 0.34), (s * 0.085, 0.30, 0.0), (0.016, 0.028), n=4, cor=(48, 50, 58), ang=math.pi / 4))
        P.append(prisma((s * 0.125, 0.33, 0.02), (s * 0.125, 0.76, -0.13), 0.022, n=6, cor=(190, 194, 204)))
        P.append(prisma((s * 0.125, 0.47, -0.03), (s * 0.125, 0.70, -0.11), 0.034, n=6, cor=(64, 68, 80), bias=0.01))
        P.append(prisma((s * 0.14, 0.37, 0.42), (s * 0.25, 0.37, 0.42), 0.016, n=5, cor=PRETO3))
    P.append(caixa((-0.115, 0.42, 0.17), (0.02, 0.07, 0.42), (48, 50, 58), R=rot("x", 15)))
    return junta(P)

@functools.lru_cache(maxsize=16)
def _motor(kq=0):
    """Bloco do motor; kq (0 a 10) puxa a cor pro vermelho de alerta (só na cena de alerta)."""
    k = kq / 10.0; cz = lambda c: mix(c, mm.ALERTA, 0.82 * k); P = []
    P.append(caixa((0, 0.41, 0.50), (0.27, 0.25, 0.44), cz((78, 82, 94))))
    P.append(caixa((0.0, 0.40, 0.50), (0.31, 0.17, 0.26), cz((112, 116, 128)), bias=0.01))
    Rc = rot("x", 22)
    for i in range(5):
        P.append(caixa(np.array((0, 0.545, 0.665)) + Rc @ np.array((0, 0.045 * i, 0)), (0.20 + 0.02 * (i % 2), 0.028, 0.20 + 0.02 * (i % 2)),
                       cz((142, 147, 158) if i % 2 else (104, 108, 120)), R=Rc))
    return junta(P)

@functools.lru_cache(maxsize=2)
def _moto_frente():
    """Conjunto que gira com o guidão (sem a roda)."""
    P = []
    for s in (-1, 1):
        P.append(prisma((s * 0.095, 0.30, 1.30), (s * 0.095, 0.62, 1.14), 0.026, n=6, cor=(70, 74, 86)))
        P.append(prisma((s * 0.095, 0.60, 1.15), (s * 0.095, 1.00, 0.95), 0.019, n=6, cor=(196, 200, 210)))
    P.append(arco((0, 0.30, 1.30), 0.332, 30, 146, 6, 0.118, 0.018, PRATA))                                    # paralama dianteiro
    P.append(caixa((0, 0.965, 0.97), (0.26, 0.035, 0.07), (48, 50, 58), R=rot("x", -27)))                     # mesa
    # farol com carenagem
    P.append(caixa8([(-0.13, 0.80, 1.02), (0.13, 0.80, 1.02), (0.11, 0.82, 1.17), (-0.11, 0.82, 1.17),
                     (-0.15, 1.04, 0.99), (0.15, 1.04, 0.99), (0.12, 1.02, 1.13), (-0.12, 1.02, 1.13)], PRATA))
    P.append(malha(orienta(np.array([[(-0.092, 0.838, 1.170), (0.092, 0.838, 1.170), (0.102, 0.998, 1.134), (-0.102, 0.998, 1.134)]]), (0, 0.9, 1.0)),
                   (58, 62, 74), bias=0.03))
    P.append(malha(orienta(np.array([[(-0.072, 0.858, 1.168), (0.072, 0.858, 1.168), (0.082, 0.978, 1.141), (-0.082, 0.978, 1.141)]]), (0, 0.9, 1.0)),
                   (252, 250, 240), flags=EM, bias=0.06))                                                     # lente
    P.append(caixa8([(-0.14, 1.03, 0.99), (0.14, 1.03, 0.99), (0.12, 1.02, 1.12), (-0.12, 1.02, 1.12),
                     (-0.118, 1.262, 1.085), (0.118, 1.262, 1.085), (0.108, 1.252, 1.105), (-0.108, 1.252, 1.105)], (200, 206, 216)))   # bolha escura
    for s in (-1, 1):                                                                                          # piscas (lente clara)
        P.append(prisma((s * 0.13, 0.93, 1.06), (s * 0.20, 0.93, 1.06), 0.008, n=4, cor=PRETO3))
        P.append(caixa((s * 0.215, 0.93, 1.07), (0.05, 0.035, 0.06), (214, 216, 220)))
    # caixa do painel (a face recebe a textura na cena de dentro)
    c = _PN_C - _PN_N * 0.035; ex = np.array((1.0, 0, 0)); pts = []
    for dn in (-0.035, 0.033):
        for (a, b) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            pts.append(c + _PN_N * dn + ex * a * (_PN_W + 0.012) + _PN_U * b * (_PN_H + 0.010))
    P.append(caixa8(pts, (30, 32, 40)))
    # guidão, manoplas, manetes, retrovisores
    P.append(prisma((-0.355, 1.092, 0.885), (0.355, 1.092, 0.885), 0.013, n=6, cor=(44, 46, 54)))
    for s in (-1, 1):
        P.append(prisma((s * 0.06, 0.985, 0.955), (s * 0.06, 1.092, 0.885), 0.014, n=5, cor=(44, 46, 54)))
        P.append(prisma((s * 0.245, 1.092, 0.885), (s * 0.37, 1.092, 0.885), 0.021, n=7, cor=(22, 24, 30)))
        P.append(prisma((s * 0.225, 1.097, 0.905), (s * 0.36, 1.092, 0.955), 0.006, n=4, cor=(150, 154, 164)))
        P.append(prisma((s * 0.215, 1.092, 0.89), (s * 0.325, 1.30, 0.905), 0.007, n=4, cor=(44, 46, 54)))
        P.append(caixa((s * 0.345, 1.325, 0.905), (0.115, 0.068, 0.022), (40, 42, 52)))
        P.append(malha(orienta(np.array([[(s * 0.345 - 0.054, 1.293, 0.893), (s * 0.345 + 0.054, 1.293, 0.893), (s * 0.345 + 0.054, 1.357, 0.893), (s * 0.345 - 0.054, 1.357, 0.893)]]),
                               (s * 0.345, 1.325, 0.95)), (150, 190, 232), flags=EM, bias=0.02))              # espelho (reflete o céu)
    return junta(P)

def _mat_moto(deita=0.0, yaw=0.0, pos=(0, 0, 0)):
    R = rot("y", yaw) @ rot("z", deita); return R, np.asarray(pos, float)

def moto(guidao=0.0, ang_roda=0.0, deita=0.0, yaw=0.0, pos=(0, 0, 0), descanso=False, motor_k=0.0):
    """Moto de trabalho estilo CG (sem marca). Devolve (malha no mundo, R, t, Rg) pra posicionar piloto e painel."""
    a0, a1 = EIXO_DIR; Rg = rot(a1 - a0, guidao)
    fr = mover(junta([_moto_frente(), roda(1.30, ang_roda)]), Rg, piv=a0)
    P = [_moto_fixa(), _motor(int(round(clamp(motor_k) * 10))), roda(0.0, ang_roda), fr]
    if descanso: P.append(prisma((-0.10, 0.36, 0.36), (-0.30, 0.02, 0.30), 0.014, n=4, cor=PRETO3))
    R, t = _mat_moto(deita, yaw, pos); m = mover(junta(P), R, t); m.f |= SH
    return m, R, t, Rg

def painel_mundo(R, t, Rg):
    a0 = EIXO_DIR[0]; return ((PAINEL_LOCAL - a0) @ Rg.T + a0) @ R.T + t

def _ik(a, c, l1, l2, polo):
    """Cotovelo/joelho: junta entre a e c com ossos l1 e l2, dobrando pro lado de `polo`."""
    a, c = np.asarray(a, float), np.asarray(c, float); d = c - a; L = min(np.linalg.norm(d), (l1 + l2) * 0.999); dn = _n(d)
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(l1 * l1 - x * x, 0)); p = np.asarray(polo, float); p = _n(p - dn * (p @ dn))
    return a + dn * x + p * h

_CAP_PERF = [(0.088, -0.158), (0.130, -0.108), (0.151, -0.038), (0.153, 0.052), (0.127, 0.123), (0.072, 0.161), (0.0, 0.176)]
@functools.lru_cache(maxsize=1)
def _capacete():
    m = revol(_CAP_PERF, 12, CAPA); n = 12
    for j in range(len(_CAP_PERF) - 1):
        for k in range(n):
            i = j * n + k
            if j == 2 and k in (10, 11, 0, 1): m.c[i] = VISOR                         # viseira (sem rosto)
            elif j in (3, 4, 5) and k in (11, 0, 5, 6): m.c[i] = mm.AZUL_CLARO          # faixa da marca
    m.c[2 * n + 0] = (40, 60, 100)                                                     # reflexo do céu na viseira
    m.q[:, :, 2] *= 1.13
    return m

def piloto(pose, R, t, so_bracos=False):
    """Boneco de capacete (sem rosto). pose: quadril, ombros, cabeca (centro), olha=(inclina, vira, tomba), maos e pes."""
    P = []; q = np.asarray(pose["quadril"], float); o = np.asarray(pose["ombros"], float); esp = _n(o - q)
    for s, lado in ((-1, "e"), (1, "d")):
        om = o + np.array((s * 0.195, -0.03, 0)); mao = np.asarray(pose["mao_" + lado], float)
        cot = _ik(om, mao, 0.30, 0.29, pose.get("polo_" + lado, (s * 0.7, -1.0, -0.2)))
        P.append(prisma(om, cot, 0.066, 0.052, n=6, cor=JAQ)); P.append(prisma(cot, mao, 0.052, 0.040, n=6, cor=JAQ))
        P.append(prisma(mao - _n(mao - cot) * 0.03, mao + _n(mao - cot) * 0.012, 0.043, n=6, cor=mm.AZUL_ESC, bias=0.01))   # punho
        P.append(caixa(mao + _n(mao - cot) * 0.045, (0.085, 0.07, 0.10), LUVA, R=pose.get("R_mao", None)))
        if so_bracos: continue
        qd = q + np.array((s * 0.10, -0.02, 0)); pe = np.asarray(pose["pe_" + lado], float)
        joe = _ik(qd, pe, 0.45, 0.45, pose.get("polo_j" + lado, (s * 0.25, 0.5, 1.0)))
        P.append(prisma(qd, joe, 0.090, 0.068, n=6, cor=CALCA)); P.append(prisma(joe, pe, 0.066, 0.050, n=6, cor=CALCA))
        P.append(caixa(pe + np.array((0, -0.045, 0.06)), (0.10, 0.09, 0.27), PRETO3))
    if not so_bracos:
        P.append(prisma(q - esp * 0.10, o, (0.158, 0.110), (0.215, 0.118), n=8, cor=JAQ))
        P.append(prisma(o, o + esp * 0.05, (0.215, 0.118), (0.13, 0.08), n=8, cor=JAQ))
        P.append(prisma(q - esp * 0.12, q + esp * 0.06, (0.162, 0.115), n=8, cor=CALCA, bias=-0.01))
        cab = np.asarray(pose["cabeca"], float)
        P.append(prisma(o + esp * 0.03, cab - esp * 0.10, 0.058, n=6, cor=(20, 22, 30)))
        a, b, c = pose.get("olha", (0, 0, 0))
        P.append(mover(mover(_capacete(), rot("y", b) @ rot("x", a) @ rot("z", c)), t=cab))
    m = mover(junta(P), R, t); m.f |= SH
    return m

POSE_PILOTANDO = dict(quadril=(0, 0.96, 0.10), ombros=(0, 1.41, 0.40), cabeca=(0, 1.615, 0.47), olha=(8, 0, 0),
                      mao_e=(-0.31, 1.112, 0.865), mao_d=(0.31, 1.112, 0.865), pe_e=(-0.215, 0.41, 0.40), pe_d=(0.215, 0.41, 0.40))


# ---------- cenário: avenida de dia ----------
ZMIN, ZL = -30.0, 198.0
X_MEIO = (-3.4, -1.9); X_VIA = (-1.9, 5.2); X_CALC_D = (5.2, 8.4); X_VIA_E = (-10.4, -3.4); X_CALC_E = (-13.4, -10.4)
ASFALTO, CALCADA, GRAMA, FAIXA = (100, 104, 116), (204, 202, 198), (122, 158, 112), (236, 236, 228)
X_CORR, X_FX_CARRO, V_TRANSITO = 1.65, 1.48, 3.0     # corredor = faixa tracejada; carros a 1,48 m dela (vão de ~1,2 m); trânsito a 11 km/h
VAO_DIR = [(36.0, 98.0), (106.0, 143.0)]             # z (no início) sem carro na faixa da direita: a câmera dos balões e do motor passa ali

@functools.lru_cache(maxsize=1)
def _chao():
    zs = [-40, -20, -10, -5, 0, 4, 8, 12, 17, 23, 30, 38, 48, 60, 75, 95, 120, 150, 190, 250, 340, 500, 900]; P = []
    faixas = [(-260, X_CALC_E[0], (196, 194, 190), 0), (*X_CALC_E, CALCADA, 0), (*X_VIA_E, ASFALTO, 0), (*X_MEIO, GRAMA, 0), (*X_VIA, ASFALTO, 0),
              (*X_CALC_D, CALCADA, 0), (X_CALC_D[1], 260, (196, 194, 190), 0),
              (X_CALC_E[1] - 0.18, X_CALC_E[1], (228, 226, 222), 1), (X_MEIO[0] - 0.18, X_MEIO[0], (228, 226, 222), 1), (X_MEIO[1], X_MEIO[1] + 0.18, (228, 226, 222), 1),
              (X_CALC_D[0] - 0.18, X_CALC_D[0], (228, 226, 222), 1), (X_VIA[0] + 0.45, X_VIA[0] + 0.58, FAIXA, 1), (X_VIA_E[1] - 0.58, X_VIA_E[1] - 0.45, FAIXA, 1)]
    for z0, z1 in zip(zs[:-1], zs[1:]):
        for x0, x1, cor, cam in faixas:
            P.append(malha([[(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)]], cor, flags=DS, camada=cam))
    return junta(P)

def _copa(c, r, cor, rng):
    c = np.asarray(c, float); a0 = rng.uniform(0, 6.28); jit = lambda: rng.uniform(0.86, 1.12)
    A = [c + np.array((0.95 * r * jit() * math.cos(a0 + k * 1.0472), -0.25 * r, 0.95 * r * jit() * math.sin(a0 + k * 1.0472))) for k in range(6)]
    B = [c + np.array((0.72 * r * jit() * math.cos(a0 + 0.52 + k * 1.0472), 0.42 * r, 0.72 * r * jit() * math.sin(a0 + 0.52 + k * 1.0472))) for k in range(6)]
    bot, top = c + (0, -0.78 * r, 0), c + (0, 0.92 * r * jit(), 0); Q = []
    for k in range(6):
        k1 = (k + 1) % 6
        Q += [[bot, A[k], A[k1], A[k1]], [A[k], A[k1], B[k], B[k]], [A[k1], B[k1], B[k], B[k]], [top, B[k], B[k1], B[k1]]]
    m = malha(orienta(np.array(Q), c), cor, flags=SH, camada=3)
    m.c += rng.uniform(-9, 9, (len(m.q), 1)); return m

def _arvore(x, z, rng, h=None):
    h = h or rng.uniform(2.3, 3.1); r = rng.uniform(1.5, 2.1); cor = [(84, 150, 98), (102, 164, 104), (70, 134, 96)][rng.integers(3)]
    P = [prisma((x, 0, z), (x, h, z), 0.16, 0.11, n=5, cor=(126, 104, 92), tampas=(False, False), flags=SH, camada=3), _copa((x, h + r * 0.62, z), r, cor, rng)]
    if rng.random() < 0.5: P.append(_copa((x + rng.uniform(-0.8, 0.8), h + r * 1.25, z + rng.uniform(-0.8, 0.8)), r * 0.62, cor, rng))
    return junta(P)

def _poste(x, z, lado):
    P = [prisma((x, 0, z), (x, 7.2, z), 0.10, 0.07, n=5, cor=(120, 126, 138), tampas=(False, False), flags=SH, camada=3),
         prisma((x, 7.1, z), (x + lado * 1.9, 7.5, z), 0.05, n=4, cor=(120, 126, 138), flags=SH, camada=3),
         caixa((x + lado * 2.0, 7.45, z), (0.7, 0.12, 0.3), (232, 234, 238), camada=3)]
    return junta(P)

_CORES_PREDIO = [(236, 228, 210), (226, 229, 234), (192, 207, 224), (216, 200, 178), (190, 206, 190), (224, 196, 186), (244, 240, 232), (170, 184, 204)]
_CORES_TOLDO = [(92, 150, 164), (236, 232, 222), mm.AZUL_CLARO, (120, 136, 160), (88, 132, 110)]
def _predio(x0, x1, z0, z1, h, cor, rng, lado, loja=True):
    """lado = +1: fachada em x0 (prédio à direita da rua); -1: fachada em x1."""
    P = [caixa(((x0 + x1) / 2, h / 2, (z0 + z1) / 2), (x1 - x0, h, z1 - z0), cor, camada=2)]
    xf = x0 if lado > 0 else x1; e = -0.04 * lado; jan = (126, 158, 196) if rng.random() < 0.7 else (150, 178, 206)
    base = 3.4 if loja else 0.6; andares = int((h - base - 0.6) / 3.1)
    for a in range(andares):
        y0 = base + 0.7 + a * 3.1
        P.append(malha([[(xf + e, y0, z0 + 0.8), (xf + e, y0, z1 - 0.8), (xf + e, y0 + 1.5, z1 - 0.8), (xf + e, y0 + 1.5, z0 + 0.8)]], jan, flags=DS, camada=2, bias=0.5))
        P.append(malha([[(x0 + 0.8, y0, z0 - 0.04), (x1 - 0.8, y0, z0 - 0.04), (x1 - 0.8, y0 + 1.5, z0 - 0.04), (x0 + 0.8, y0 + 1.5, z0 - 0.04)]], jan, flags=DS, camada=2, bias=0.5))
        P.append(malha([[(x0 + 0.8, y0, z1 + 0.04), (x1 - 0.8, y0, z1 + 0.04), (x1 - 0.8, y0 + 1.5, z1 + 0.04), (x0 + 0.8, y0 + 1.5, z1 + 0.04)]], jan, flags=DS, camada=2, bias=0.5))
    if loja:
        P.append(malha([[(xf + e, 0.3, z0 + 0.6), (xf + e, 0.3, z1 - 0.6), (xf + e, 2.6, z1 - 0.6), (xf + e, 2.6, z0 + 0.6)]], (112, 140, 172), flags=DS, camada=2, bias=0.5))
        ct = _CORES_TOLDO[rng.integers(len(_CORES_TOLDO))]; xa = xf - lado * 1.3
        P.append(caixa8([(xf, 2.95, z0 + 0.4), (xf, 2.95, z1 - 0.4), (xa, 2.5, z1 - 0.4), (xa, 2.5, z0 + 0.4),
                         (xf, 3.1, z0 + 0.4), (xf, 3.1, z1 - 0.4), (xa, 2.62, z1 - 0.4), (xa, 2.62, z0 + 0.4)], ct, flags=SH, camada=3))
    if rng.random() < 0.55:
        P.append(caixa((rng.uniform(x0 + 2, x1 - 2), h + 0.9, rng.uniform(z0 + 2, z1 - 2)), (2.4, 1.8, 2.4), mix(cor, (120, 126, 140), 0.35), camada=2))
    return junta(P)

_CORES_CARRO = [(232, 234, 238), (176, 182, 192), (72, 78, 92), (104, 146, 160), (214, 208, 196), (48, 60, 92)]
def _carro(cor, sentido=1):
    P = [caixa((0, 0.55, 0), (1.74, 0.56, 4.05), cor),
         caixa8([(-0.84, 0.83, -1.35), (0.84, 0.83, -1.35), (0.84, 0.83, 0.95), (-0.84, 0.83, 0.95),
                 (-0.70, 1.36, -0.95), (0.70, 1.36, -0.95), (0.70, 1.36, 0.35), (-0.70, 1.36, 0.35)], (62, 84, 112)),
         caixa((0, 1.385, -0.30), (1.44, 0.05, 1.34), cor),
         caixa((0, 0.62, 2.03), (1.3, 0.14, 0.02), (246, 246, 240), flags=EM), caixa((0, 0.62, -2.03), (1.3, 0.12, 0.02), (96, 60, 64))]
    for sx in (-0.80, 0.80):
        for sz in (-1.3, 1.3): P.append(prisma((sx - 0.1, 0.31, sz), (sx + 0.1, 0.31, sz), 0.31, n=8, cor=(34, 36, 44), u=(0, 1, 0), bias=0.05))
    m = junta(P); m.l[:] = 3; m.f |= SH
    return mover(m, rot("y", 180)) if sentido < 0 else m

class Cenario:
    """Tudo o que passa pela moto. Cada objeto guarda o z do seu centro e a velocidade própria; dá a volta a cada ZL metros."""
    def __init__(s, seed=11, transito=False):
        rng = np.random.default_rng(seed); ms, zc, vel = [], [], []
        def poe(m, z, v=0.0):
            ms.append(m); zc.append(np.full(len(m.q), float(z))); vel.append(np.full(len(m.q), float(v)))
        for lado, xb in ((1, 8.5), (-1, -13.5)):                                     # prédios dos dois lados
            z = ZMIN
            while z < ZMIN + ZL - 8:
                w = rng.uniform(9, 17); w = min(w, ZMIN + ZL - z - 1); h = rng.choice([7.5, 10.5, 13.5, 16.5, 22.5, 28.5], p=[.22, .24, .2, .16, .12, .06])
                dp = rng.uniform(10, 15); cor = _CORES_PREDIO[rng.integers(len(_CORES_PREDIO))]
                x0, x1 = (xb, xb + dp) if lado > 0 else (xb - dp, xb)
                poe(mover(_predio(x0, x1, -w / 2, w / 2, h, cor, rng, lado), t=(0, 0, z + w / 2)), z + w / 2); z += w + rng.choice([0.0, 0.0, 2.5, 5.0])
        for i in range(10):                                                           # horizonte de prédios distantes
            for lado in (-1, 1):
                x = lado * rng.uniform(34, 110); z = ZMIN + (i + rng.random()) * ZL / 10; h = rng.uniform(26, 62); w = rng.uniform(14, 24)
                poe(caixa((x, h / 2, z), (w, h, w), (176, 190, 208), camada=2), z)
        for i in range(18):                                                           # canteiro central: árvores e arbustos
            z = ZMIN + i * 11.0 + 3
            if i % 3 == 2: poe(_poste(-2.65, z, 1), z)
            else: poe(_arvore(-2.65, z, rng), z)
            poe(com(_copa((-2.65, 0.45, z + 5.5), 0.75, (96, 150, 100), rng), camada=3), z + 5.5)
        for i in range(9):                                                            # calçada da direita: árvores e postes
            z = ZMIN + i * 22.0 + 9
            poe(_arvore(6.0, z, rng, h=2.6), z); poe(_poste(5.75, z + 11, -1), z + 11)
        for i in range(9): z = ZMIN + i * 22.0 + 14; poe(_arvore(-11.2, z, rng), z)
        for i in range(22):                                                           # faixas tracejadas
            z = ZMIN + i * 9.0
            for x in (1.65, -6.9):
                poe(malha([[(x - 0.07, 0, z), (x + 0.07, 0, z), (x + 0.07, 0, z + 3.2), (x - 0.07, 0, z + 3.2)]], FAIXA, flags=DS, camada=1), z + 1.6)
        zf = ZMIN + 150.0                                                             # faixa de pedestre
        for k in range(9):
            x = X_VIA[0] + 0.55 + k * 0.74
            poe(malha([[(x, 0, zf), (x + 0.42, 0, zf), (x + 0.42, 0, zf + 3.0), (x, 0, zf + 3.0)]], FAIXA, flags=DS, camada=1), zf + 1.5)
        s.z_est = [ZMIN + 46.0, ZMIN + 58.5, ZMIN + 112.0, ZMIN + 171.0]              # carros estacionados na direita
        if not transito:
            for k, z in enumerate(s.z_est): poe(mover(_carro(_CORES_CARRO[k % 6]), t=(4.2, 0, z)), z)
        else:                                                                         # fim de tarde: trânsito lento nas duas faixas, a moto no corredor
            rt = np.random.default_rng(31)
            for lado, xc in ((-1, X_CORR - X_FX_CARRO), (1, X_CORR + X_FX_CARRO)):
                z = ZMIN + (0.0 if lado < 0 else 5.0)
                while z < ZMIN + ZL - 6:
                    livre = lado > 0 and any(a <= z <= b for a, b in VAO_DIR)      # vão na faixa da direita onde a câmera passa (balões e motor)
                    if not livre:
                        poe(mover(_carro(_CORES_CARRO[rt.integers(6)]), t=(xc + rt.uniform(-0.12, 0.12), 0, z)), z, -V_TRANSITO)
                    z += rt.uniform(8.6, 12.5)
        for k, (x, z, v) in enumerate([(-5.3, 20, 12.0), (-8.7, 85, 15.0), (-5.3, 140, 13.0)]):   # carros no sentido contrário
            poe(mover(_carro(_CORES_CARRO[(k + 3) % 6], -1), t=(x, 0, ZMIN + z)), ZMIN + z, v)
        s.m = junta(ms); s.zc = np.concatenate(zc); s.vel = np.concatenate(vel)
    def em(s, dist, t=0.0):
        z = (s.zc - dist - s.vel * t - ZMIN) % ZL + ZMIN
        q = s.m.q.copy(); q[:, :, 2] += (z - s.zc)[:, None]
        return Malha(q, s.m.c, s.m.b, s.m.f, s.m.l)

@functools.lru_cache(maxsize=2)
def cenario(transito=False): return Cenario(transito=transito)

@functools.lru_cache(maxsize=1)
def _nuvens():
    rng = np.random.default_rng(5); P = []
    for i in range(9):
        c = np.array((rng.uniform(-420, 420), rng.uniform(70, 190), rng.uniform(380, 700)))
        for k in range(rng.integers(3, 6)):
            w = rng.uniform(40, 80); P.append(caixa(c + (rng.uniform(-45, 45), rng.uniform(-6, 9), 0), (w, rng.uniform(9, 16), 10),
                                                    (255, 255, 255) if k % 2 else (240, 244, 250), flags=EM | NF | DS, camada=0))
    m = junta(P); m.l[:] = -1; return m

def mundo(dist, t, heroi, cam_z=0.0, corredor=False):
    """Junta chão, cenário que passa, nuvens e os heróis. corredor=True: a moto anda na faixa tracejada entre os carros
    (o chão e o cenário andam -X_CORR em x, os heróis ficam em x = 0)."""
    if not corredor: return junta([_chao(), cenario().em(dist, t), _nuvens()] + list(heroi))
    fundo = mover(junta([_chao(), cenario(True).em(dist, t)]), t=(-X_CORR, 0, 0))
    return junta([fundo, _nuvens()] + list(heroi))


# ====================== painel (textura 2D colada em perspectiva na face 3D) ======================
PT_W, PT_H = 960, 600
_DIAL = (318, 300, 236)
_LUZ_POS = (772, 292)                    # centro da luz da injeção na textura
# ícone clássico de "check engine" (ISO 2423, o mesmo desenho de qualquer painel): bloco do motor com a tampa em cima,
# a entrada à esquerda com a barrinha vertical e o "leque" à direita. Caixa de 120 x 80.
_MOTOR_ICO = [(34, 28), (52, 28), (52, 18), (42, 18), (42, 10), (78, 10), (78, 18), (68, 18), (68, 28), (90, 28), (90, 38), (98, 38),
              (112, 26), (112, 72), (98, 60), (90, 60), (90, 74), (44, 74), (34, 64), (34, 56), (17, 56), (17, 68), (6, 68), (6, 30),
              (17, 30), (17, 40), (34, 40)]
ICO_S = 1.95                              # escala do ícone na textura do painel (bem grande, nítido no close)
def _ico_motor(d, cx, cy, s, cor, esp, cheio=False):
    pts = [(cx + (x - 59) * s, cy + (y - 41) * s) for x, y in _MOTOR_ICO]
    if cheio: d.polygon(pts, fill=cor)
    d.line(pts + pts[:2], fill=cor, width=int(esp), joint="curve")

def _vel_ang(v): return math.radians(225 - clamp(v / 160.0) * 270)

@functools.lru_cache(maxsize=1)
def _painel_base():
    S = 2; im = Image.new("RGBA", (PT_W * S, PT_H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); apagado = (50, 54, 66, 255)
    d.rounded_rectangle((6 * S, 6 * S, (PT_W - 6) * S, (PT_H - 6) * S), 74 * S, fill=(20, 22, 29, 255), outline=(66, 70, 84, 255), width=5 * S)
    cx, cy, R = [v * S for v in _DIAL]
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(9, 11, 15, 255), outline=(84, 90, 106, 255), width=5 * S)
    for v in range(0, 161, 10):
        a = _vel_ang(v); ca, sa = math.cos(a), -math.sin(a); g = v % 20 == 0
        r0, r1 = R - 14 * S, R - (44 if g else 30) * S
        d.line((cx + r0 * ca, cy + r0 * sa, cx + r1 * ca, cy + r1 * sa), fill=(236, 240, 246, 255) if g else (150, 158, 172, 255), width=(6 if g else 3) * S)
        if g:
            f = mm.fonte(600, 33 * S); d.text((cx + (R - 80 * S) * ca, cy + (R - 80 * S) * sa), str(v), font=f, fill=(236, 240, 246, 255), anchor="mm")
    d.text((cx, cy + 84 * S), "km/h", font=mm.fonte(500, 30 * S), fill=(168, 176, 192, 255), anchor="mm")
    d.rounded_rectangle((cx - 92 * S, cy + 122 * S, cx + 92 * S, cy + 172 * S), 12 * S, fill=(18, 23, 32, 255), outline=(60, 66, 80, 255), width=2 * S)
    d.text((cx, cy + 148 * S), "29800 km", font=mm.fonte(500, 27 * S), fill=(176, 196, 224, 255), anchor="mm")
    # luzes-espia apagadas: setas, neutro, farol alto e a da injeção
    for sx, sinal in ((700, -1), (844, 1)):
        x, y = sx * S, 120 * S; w = 30 * S
        d.polygon([(x + sinal * w, y), (x, y - w * 0.8), (x, y - w * 0.36), (x - sinal * w, y - w * 0.36), (x - sinal * w, y + w * 0.36), (x, y + w * 0.36), (x, y + w * 0.8)], fill=apagado)
    d.text((700 * S, 474 * S), "N", font=mm.fonte(700, 54 * S), fill=apagado, anchor="mm")
    x, y = 844 * S, 474 * S
    d.pieslice((x - 4 * S, y - 26 * S, x + 48 * S, y + 26 * S), -90, 90, fill=apagado)
    for k in (-18, 0, 18): d.line((x - 44 * S, y + k * S, x - 12 * S, y + k * S), fill=apagado, width=5 * S)
    _ico_motor(d, _LUZ_POS[0] * S, _LUZ_POS[1] * S, ICO_S * S, apagado, 4 * S, cheio=True)
    return im

@functools.lru_cache(maxsize=8)
def _luz_ico(cor):
    S = 2; w, h = 380 * S, 300 * S; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    _ico_motor(d, w / 2, h / 2, ICO_S * S, cor + (255,), 4 * S, cheio=True)
    halo = im.filter(ImageFilter.GaussianBlur(16 * S)); halo.putalpha(halo.getchannel("A").point(lambda v: min(255, int(v * 1.5))))
    halo.alpha_composite(im); return halo

def painel_tex(vel, luz_k=0.0, cor=mm.AMBAR):
    S = 2; im = _painel_base().copy(); d = ImageDraw.Draw(im)
    if luz_k > 0.01:
        lay = _luz_ico(tuple(cor))
        if luz_k < 0.99: lay = lay.copy(); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * luz_k)))
        im.alpha_composite(lay, (int(_LUZ_POS[0] * S - lay.width / 2), int(_LUZ_POS[1] * S - lay.height / 2)))
    cx, cy, R = [v * S for v in _DIAL]; a = _vel_ang(vel); ca, sa = math.cos(a), -math.sin(a); L = R - 34 * S
    d.polygon([(cx - sa * 9 * S - ca * 30 * S, cy + ca * 9 * S - sa * 30 * S), (cx + ca * L - sa * 2.5 * S, cy + sa * L + ca * 2.5 * S),
               (cx + ca * L + sa * 2.5 * S, cy + sa * L - ca * 2.5 * S), (cx + sa * 9 * S - ca * 30 * S, cy - ca * 9 * S - sa * 30 * S)], fill=(244, 247, 252, 255))
    d.ellipse((cx - 30 * S, cy - 30 * S, cx + 30 * S, cy + 30 * S), fill=(44, 48, 60, 255))
    d.ellipse((cx - 11 * S, cy - 11 * S, cx + 11 * S, cy + 11 * S), fill=mm.AZUL_CLARO + (255,))
    return im                                  # fica em 2x: no close o painel ocupa a tela inteira e continua nítido

def cola_persp(img, tex, dst):
    """Cola a textura no quadrilátero dst (TL, TR, BR, BL em px da tela)."""
    dst = np.asarray(dst, float); x0, y0 = np.floor(dst.min(0)); x1, y1 = np.ceil(dst.max(0))
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    w, h = tex.size; src = [(0, 0), (w, 0), (w, h), (0, h)]; A, B = [], []
    for (xd, yd), (xs, ys) in zip(dst - (x0, y0), src):
        A.append([xd, yd, 1, 0, 0, 0, -xs * xd, -xs * yd]); B.append(xs)
        A.append([0, 0, 0, xd, yd, 1, -ys * xd, -ys * yd]); B.append(ys)
    coef = np.linalg.solve(np.array(A, float), np.array(B, float))
    lay = tex.transform((int(x1 - x0), int(y1 - y0)), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)
    img.alpha_composite(lay, (int(x0), int(y0)))


# ====================== camadas 2D de apoio ======================
@functools.lru_cache(maxsize=1)
def _vinheta():
    y, x = np.mgrid[0:H // 8, 0:W // 8]; d = np.sqrt(((x - W / 16) / (W / 16)) ** 2 + ((y - H / 16) / (H / 16)) ** 2) / 1.414
    v = (255 * (1 - 0.20 * np.clip(d - 0.38, 0, 1) ** 1.5 / 0.48)).clip(0, 255).astype(np.uint8)
    return Image.fromarray(v, "L").resize((W, H), Image.BILINEAR).convert("RGB")

@functools.lru_cache(maxsize=64)
def _veu_topo(forca=0.50, y0=420, y1=700):
    """Escurece o alto (fora e no começo da área segura) pra legenda branca ler sobre céu/prédio claro."""
    yy = np.arange(H); a = np.where(yy < y0, 1.0, np.clip((y1 - yy) / (y1 - y0), 0, 1)) ** 1.3 * forca * 255
    lay = Image.new("RGBA", (W, H), mm.NAVY + (0,)); lay.putalpha(Image.fromarray(np.repeat(a[:, None], W, 1).astype(np.uint8), "L")); return lay

@functools.lru_cache(maxsize=16)
def _brilho_base(cor):
    r = 200; y, x = np.ogrid[-r:r, -r:r]; a = (np.clip(1 - np.sqrt(x * x + y * y) / r, 0, 1) ** 2 * 255).astype(np.uint8)
    lay = Image.new("RGBA", (2 * r, 2 * r), tuple(cor) + (0,)); lay.putalpha(Image.fromarray(a)); return lay

def brilho(img, cx, cy, r, cor, forca=0.6):
    r = int(r)
    if r < 2 or forca <= 0.003: return
    mm.cola(img, _brilho_base(tuple(cor)).resize((2 * r, 2 * r), Image.BILINEAR), cx - r, cy - r, forca)

def acaba(img, veu=0.32):
    img = ImageChops.multiply(img, _vinheta()).convert("RGBA")
    if veu > 0: img.alpha_composite(_veu_topo(veu))
    return img

def _ico(d, nome, cx, cy, s, cor):
    """Ícones de linha, pequenos (apoio)."""
    e = int(7 * s)
    if nome == "parar":
        d.ellipse((cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), outline=cor, width=e)
        d.rounded_rectangle((cx - 12 * s, cy - 12 * s, cx - 4 * s, cy + 12 * s), 2 * s, fill=cor); d.rounded_rectangle((cx + 4 * s, cy - 12 * s, cx + 12 * s, cy + 12 * s), 2 * s, fill=cor)
    elif nome == "seguir":
        d.line((cx, cy + 28 * s, cx, cy - 24 * s), fill=cor, width=e)
        d.line((cx - 20 * s, cy - 6 * s, cx, cy - 27 * s, cx + 20 * s, cy - 6 * s), fill=cor, width=e, joint="curve")
        for (x, y) in ((cx, cy + 28 * s), (cx - 20 * s, cy - 6 * s), (cx + 20 * s, cy - 6 * s), (cx, cy - 27 * s)): d.ellipse((x - e / 2, y - e / 2, x + e / 2, y + e / 2), fill=cor)
    elif nome == "ligar":                                    # celular de linha
        d.rounded_rectangle((cx - 19 * s, cy - 31 * s, cx + 19 * s, cy + 31 * s), 9 * s, outline=cor, width=e)
        d.ellipse((cx - 4 * s, cy + 16 * s, cx + 4 * s, cy + 24 * s), fill=cor)

def anel_ret(img, x0, y0, x1, y1, cor=mm.LIMAO, alpha=1.0, esp=5, raio=24):
    """Anel desenhado por fora da tela do app (não altera o print)."""
    w, h = int(x1 - x0), int(y1 - y0)
    if w < 8 or h < 8 or alpha <= 0: return
    S = 2; lay = Image.new("RGBA", ((w + 12) * S, (h + 12) * S), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle((6 * S, 6 * S, (w + 6) * S, (h + 6) * S), raio * S, outline=tuple(cor) + (255,), width=esp * S)
    mm.cola(img, lay.reduce(S), x0 - 6, y0 - 6, alpha)


# ====================== roteiro no tempo da fala ======================
# Rodada 2 (10/12, Léo): gancho na rotina (voltando do trampo, corredor entre carros) com a luz da injeção inconfundível;
# balões de pensamento limpos; "MinhaMoto" azul na legenda; fala nova da prevenção com a Manutenção e a Saúde reais.
# Falas (voz real R1-2-G1): 0 gancho · 1 três perguntas · 2 conserta-motor · 3 app resolve na hora · 4 app ajuda a evitar ·
# 5 sem achismo · 6 CTA.
class T: pass                                 # tempos da peça (preenchido em prepara)
TP = None
VEL = 13.0                                    # m/s da moto (uns 47 km/h)
TELA = "12-sinais-problema"; MANUT = "03-manutencao"; SAUDE = "02-saude"
ROL_ITEM, ROL_EXPL = 1700, 1964               # rolagem (px da captura): item da PGM-FI logo abaixo do cabeçalho; explicação logo abaixo do cabeçalho
# trechos reais da página (px da captura): cartão 'Luz "Falha PGM-FI" acesa com o motor funcionando'
PG_CARTAO = (50, 2078, 1130, 2912); PG_TOQUE = (880, 2296); PG_SELO = (760, 2132, 1088, 2218)
PG_CAUSA = (66, 2378, 1114, 2548); PG_FAZER = (66, 2580, 1114, 2884); PG_EXPL = (66, 2378, 1114, 2884)
# Manutenção (rolagem/03): cena da estrada "Revisão da vez 30.000 km · faltam 200 km" e cartões Trocar / Lubrificar
ROL_M, L_M = 370, 630                         # aparelho menor e parado: cena da estrada + os 4 cartões de "Por quilometragem" de uma vez
M_TROCAR = (56, 1870, 576, 2130); M_LUBRIF = (604, 1870, 1124, 2130); M_REV = (74, 740, 780, 1142)          # já com a folga: cabe na margem entre a borda do cartão e o texto
# Saúde (rolagem/02): medidor "89% · Manutenção em dia"
ROL_S = 613; S_MEDIDOR = (222, 1018, 958, 1622)
NAV = 0.45                                    # duração da troca de tela (empurra, como no iPhone)
LEG_Y = 436                                   # a legenda fica dentro do recorte 1:1 (y 420 a 1500)
# legenda em blocos feitos à mão, por expressão (a fala 1 vai nos balões; a fala 6 é o CTA)
LEG = {0: "Você tá voltando|do trampo|e acende|a luz da injeção|no painel.|Você sabe|o que fazer?",
       2: "Errar essa decisão|pode transformar|uma luz acesa|em conserta-motor.",
       3: "Com o MinhaMoto,|você abre o app|e em segundos sabe|o que a luz significa|e o que fazer agora.",
       4: "E mais:|ele te mostra|a hora de cada troca,|lubrificação e revisão,|pra você evitar|que isso aconteça.",
       5: "Sem achismo.|Sem pânico.|Explicado do jeito|que você entende."}
DEST = {0: "injeção", 2: "conserta-motor", 3: "luz", 4: "troca|lubrificação|revisão", 5: "achismo|pânico|entende"}
# Palavras-âncora das cenas (F2-1). As variações (VARS) trocam texto, legenda, destaques e âncoras; o visual é o mesmo.
ANC = dict(acende="acende", motor="em conserta-motor", abre="abre", segundos="em segundos", sabe="sabe", luz="luz", significa="significa",
           fazer="o que fazer", troca="troca", lub="lubrificação", rev="revisão", evitar="evitar", expl="Explicado")
VARS = {}          # preenchido no fim do arquivo: "F2-2": dict(nome, leg, dest, anc)
VOZ_N, VOZ_G, SAIDA, CTA_NOTA = N_PECA, "G1", None, None
MARCA = "minhamoto"                           # sempre em azul claro oficial (regra de 10/12)

def _limpa(x): return "".join(ch for ch in x.lower() if ch.isalnum() or ch == "-")

def prepara(g):
    global TP, LEG, DEST, ANC, VOZ_N, VOZ_G, SAIDA, CTA_NOTA
    if g in VARS:                                          # variação: F2-2, F2-3...
        v = VARS[g]; LEG, DEST = v["leg"], v["dest"]; ANC = dict(ANC, **v.get("anc", {})); VOZ_N, VOZ_G = g, "G1"
        SAIDA = os.path.join(PECAS, f"{g} - {v['nome']}")
    else:
        assert g == "G1", "rodada 2: só o G1 tem a narração nova (o G2 ainda está no texto antigo)"
    A = ANC
    TP = tp = voz.tempos(VOZ_N, VOZ_G); bt = 60 / som.bpm("suspense") / 2
    bate = lambda t: round(t / bt) * bt                     # corte no meio-tempo mais próximo da trilha
    ft = lambda i: voz.fala_t(tp, i); pt = lambda s, f, o=0: voz.palavra_t(tp, s, f, o)
    assert len(tp["falas"]) == 7, "o roteiro novo tem 7 falas"
    T.g = g
    T.acende = pt(A["acende"], 0) + 0.10                       # a luz acende em "acende"
    T.cp = bate(pt(A["acende"], 0) - 0.40)                     # rotina (3ª pessoa no corredor) -> painel, antes de a luz acender
    if T.acende - T.cp < 0.32: T.cp -= bt
    T.c1 = bate(ft(1)[0] - 0.10)                            # painel -> piloto pensando
    if T.c1 < ft(0)[1] - 0.05: T.c1 += bt
    T.c1_cedo = "c1" in A                                   # gancho longo (variação): corta pro piloto numa palavra do gancho
    if T.c1_cedo: T.c1 = bate(pt(A["c1"], 0) - 0.10)
    T.olhares = [(pt(w, 0), v) for w, v in A.get("olhares", [])]   # o piloto vira a cabeça em palavras do gancho
    pal1 = [p for p in tp["palavras"] if p["fala"] == 1]; T.perg = []; cur = []
    for p in pal1:                                          # as três perguntas da fala 1, palavra a palavra
        cur.append(p)
        if p["w"].endswith("?"): T.perg.append(cur); cur = []
    assert len(T.perg) == 3, "a fala 1 tem que ter três perguntas"
    T.q = [q[0]["t0"] for q in T.perg]
    T.c2 = bate(ft(2)[0] - 0.10)                            # -> luz pulsando
    T.c2b = bate(pt(A["motor"], 2))                # -> motor em alerta
    T.c3 = bate(ft(3)[0] - 0.10)                            # corte seco -> moto encostada
    if T.c3 < ft(2)[1] - 0.12: T.c3 += bt
    T.abre = max(pt(A["abre"], 3), T.c3 + 0.9); T.rola = max(pt(A["segundos"], 3), T.abre + 0.7); T.zoom = max(pt(A["sabe"], 3), T.rola + 0.55)
    T.toque = max(pt(A["luz"], 3), T.zoom + 0.6); T.selo = max(pt(A["significa"], 3), T.toque) + 0.12; T.fazer = max(pt(A["fazer"], 3), T.selo + 0.5)
    # fala 4: prevenção (Manutenção -> Saúde)
    T.nav1 = max(ft(4)[0] - 0.30, T.fazer + 0.6)
    T.t_troca = max(pt(A["troca"], 4), T.nav1 + NAV + 0.6); T.t_lub = max(pt(A["lub"], 4), T.t_troca + 0.4)
    T.t_rev = max(pt(A["rev"], 4), T.t_lub + 0.5)
    T.nav2 = max(pt(A["evitar"], 4) - 0.35, T.t_rev + 0.6); T.t_ev = T.nav2 + NAV + 0.05
    # fala 5: volta pra explicação da PGM-FI
    T.nav3 = max(ft(5)[0] - 0.25, T.t_ev + 0.6); T.causa = T.nav3 + 0.62; T.expl = max(pt(A["expl"], 5), T.causa + 0.6)
    if g in VARS and "cta_nota" in VARS[g]:
        n_txt, n_dest, n_anc = VARS[g]["cta_nota"]; CTA_NOTA = (n_txt, n_dest, pt(n_anc, 6))
    T.cta = ft(6)[0] - 0.05; T.sai = max(T.cta - 0.28, ft(5)[1] + 0.02); T.dur = round(T.cta + max(mm.CTA_DUR, ft(6)[1] - T.cta + 0.7), 3)
    T.cont = []
    T.leg = []; T.dest = []
    for f, linha in LEG.items():
        pal = [p for p in tp["palavras"] if p["fala"] == f]; k = 0
        for frase in linha.split("|"):
            ws = frase.split(); b = pal[k:k + len(ws)]; k += len(ws)
            assert [_limpa(p["w"]) for p in b] == [_limpa(w) for w in ws], (frase, [p["w"] for p in b])
            assert len(ws) >= 2, f"palavra sozinha na legenda: {frase}"
            assert ws[-1].lower().strip(",.") not in mm.NAO_TERMINA or ws[-1][-1] in ".,?!:", f"bloco termina em artigo/preposição: {frase}"
            T.leg.append([dict(p, w=w) for p, w in zip(b, ws)]); T.dest.append(set(DEST.get(f, "").split("|")))
        assert k == len(pal), f"blocos da legenda não batem com a fala {f}"
    T.leg_tam = 78                                          # um corpo só pra todos os blocos (o maior que cabe em todos)
    while max(mm.larg(" ".join(p["w"] for p in b), 800, T.leg_tam) for b in T.leg) > mm.TX1 - mm.TX0 - 10: T.leg_tam -= 1
    return tp

def legenda(img, t):
    """Bloco do momento; cada palavra entra quando é falada. 'MinhaMoto' em azul claro, palavras-chave em limão."""
    for i, b in enumerate(T.leg):
        fim = min(T.leg[i + 1][0]["t0"] - 0.04 if i + 1 < len(T.leg) else 1e9, b[-1]["t1"] + 0.45)
        if b[0]["fala"] == 0: fim = min(fim, T.q[0] - 0.05 if T.c1_cedo else T.c1)   # a legenda do gancho sai antes do primeiro balão
        if b[0]["fala"] == 5:                                           # e a última sai junto com o celular
            fim = min(b[-1]["t1"] + 0.75, T.cta) if VOZ_N != N_PECA and i == len(T.leg) - 1 else min(fim, T.sai)   # variação: a frase final fica legível
        if not (b[0]["t0"] - 0.04 <= t < fim): continue
        tam = T.leg_tam; x = W / 2 - mm.larg(" ".join(p["w"] for p in b), 800, tam) / 2
        for p in b:
            dt = t - (p["t0"] - 0.04); lw = mm.larg(p["w"], 800, tam)
            if dt >= 0:
                lp = _limpa(p["w"]); cor = mm.AZUL_CLARO if lp == MARCA else (mm.LIMAO if lp in T.dest[i] else mm.BRANCO)
                k = 0.86 + 0.14 * mola(clamp(dt / 0.22))
                mm.texto(img, p["w"], x + lw / 2, LEG_Y + (1 - k) * tam * 0.5, 800, tam, cor, clamp(dt / 0.07), "", mm.LIMAO, "m", True, k, 5)
            x += mm.larg(p["w"] + " ", 800, tam)
        return

def luz_gancho(t):
    """(brilho 0 a 1, clarão) da luz da injeção: acende uma vez com impacto e fica acesa, respirando de leve."""
    if t < T.acende: return 0.0, 0.0
    dt = t - T.acende
    return clamp(dt / 0.05) * (0.90 + 0.10 * math.sin(dt * 4.4)), math.exp(-dt / 0.22)

def _tremor(t, amp, seed=0):
    return (amp * (math.sin(t * 31.0 + seed) + 0.6 * math.sin(t * 53.0 + 1.7 * seed)), amp * (math.sin(t * 37.0 + 2 + seed) + 0.6 * math.sin(t * 61.0 + seed)))

def _andando(t):
    dist = VEL * t; return dist, dict(guidao=1.4 * math.sin(t * 1.1 + 0.5), ang_roda=dist / 0.30, deita=1.1 * math.sin(t * 0.9))

def cena_rotina(t):
    """Abertura: voltando do trampo no fim de tarde, no corredor entre os carros (3ª pessoa, de trás; sem rosto)."""
    dist, est = _andando(t); mt, R, tr, Rg = moto(**est); pl = piloto(POSE_PILOTANDO, R, tr)
    u = ease_io(prog(t, 0, T.cp)); tx, ty = _tremor(t, 1.2, 7)
    pos = (lerp(0.20, 0.08, u), lerp(2.55, 2.38, u), lerp(-4.2, -3.55, u))      # bem atrás e acima: o corredor inteiro, a moto no meio
    cam = camera(pos, (0.0, lerp(0.85, 0.95, u), 9.0), lerp(46, 44, u), centro=(540 + tx, 850 + ty))
    return acaba(render3d(mundo(dist, t, [mt, pl], corredor=True), cam))

def cena_painel(t, modo):
    """Painel com a moto andando (visão do piloto). 'gancho': a luz da injeção acende e a câmera fecha nela; 'pulso': fala 2."""
    dist, est = _andando(t); mt, R, tr, Rg = moto(**est); br = piloto(POSE_PILOTANDO, R, tr, so_bracos=True)
    pn = painel_mundo(R, tr, Rg); alvo = pn.mean(0); clarao = 0.0
    luzp = (pn[0] * 0.2 + pn[1] * 0.8) * 0.52 + (pn[3] * 0.2 + pn[2] * 0.8) * 0.48
    if modo == "gancho":
        p = ease(prog(t, T.cp, 0.7)); q = ease_io(prog(t, T.acende + 0.10, 0.75)); dr = prog(t, T.acende + 0.85, max(0.1, T.c1 - T.acende - 0.85))
        pos0 = np.array((0.0, lerp(1.625, 1.578, p), lerp(0.02, 0.12, p))); pos1 = np.array((0.05, 1.47 - 0.025 * dr, 0.50 + 0.06 * dr))
        pos = lerp(pos0, pos1, q); fov = lerp(lerp(52, 47.5, p), 27.5 - 1.8 * dr, q)
        tx, ty = _tremor(t, 2.0 + 1.0 * q); cam = camera(pos, lerp(alvo, luzp, q), fov, centro=(540 + tx, lerp(lerp(1090, 1120, p), 1000, q) + ty), giro=-3.5 * q)
        k, clarao = luz_gancho(t); cor = mm.AMBAR; vel = lerp(38, 46, ease(prog(t, T.cp, 1.2))) + 1.2 * math.sin(t * 2.3)
        heroi = [mt] if q < 0.5 else [mt, br]
    else:
        u = prog(t, T.c2, T.c2b - T.c2); p = ease(prog(t, T.c2, 0.5)) * 0.35 + 0.65 * u
        pos = (lerp(0.02, 0.07, p), lerp(1.58, 1.47, p), lerp(0.22, 0.52, p)); fov = lerp(42, 26, p)
        tx, ty = _tremor(t, 2.5 + 6.5 * u, 3); cam = camera(pos, lerp(alvo, luzp, 0.35 + 0.65 * p), fov, centro=(540 + tx, 990 + ty), giro=-5.0 * p)
        k = 0.72 + 0.28 * math.sin((t - T.c2) * 2 * math.pi * 2.4 - 1.2); cor = mm.AMBAR; vel = 50 + 1.5 * math.sin(t * 2.3)
        heroi = [mt, br]
    mt.c = mt.c.copy(); mt.c[(np.abs(mt.c - np.array(mm.AZUL, float)).max(1) < 1)] = PRATA      # visto de cima, a faixa azul do tanque vira lasquinha: sai
    img = acaba(render3d(mundo(dist, t, heroi, corredor=True), cam))
    px = np.array([projeta(cam, c)[:2] for c in pn]); cola_persp(img, painel_tex(vel, k, cor), px)
    fx, fy = _LUZ_POS[0] / PT_W, _LUZ_POS[1] / PT_H                              # brilho da luz (só alerta)
    lx = (px[0] * (1 - fx) + px[1] * fx) * (1 - fy) + (px[3] * (1 - fx) + px[2] * fx) * fy; lp = abs(px[1][0] - px[0][0])
    if k > 0.02:
        forte = 1.0 + 1.3 * clarao if modo == "gancho" else 1.0 + 0.9 * prog(t, T.c2, T.c2b - T.c2)
        brilho(img, lx[0], lx[1], lp * 0.30 * forte, cor, min(0.7, 0.36 * k + 0.3 * clarao)); brilho(img, lx[0], lx[1], lp * 0.12 * forte, (255, 226, 150), 0.35 * k)
    return img

BALAO_TAM = 48
BALOES = [("parar", 690), ("seguir", 716), ("ligar", 700)]             # ícone e altura do balão de cada pergunta
@functools.lru_cache(maxsize=8)
def _balao_base(txt, icone):
    """Balão de pensamento LIMPO (cápsula branca, sem bolinhas em volta) com o ícone de linha; devolve (camada, x do texto, y do texto, altura)."""
    S = 2; tw = int(mm.larg(txt, 700, BALAO_TAM)) + 8; iw = 64; pad = 40
    w = iw + 18 + tw + 2 * pad - 8; h = 124; mx, my = 8, 8
    lay = Image.new("RGBA", ((w + 2 * mx) * S, (h + 2 * my) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((mx * S, my * S, (mx + w) * S, (my + h) * S), h * S // 2, fill=(255, 255, 255, 255))
    _ico(d, icone, (mx + pad + iw / 2) * S, (my + h / 2) * S, S, mm.NAVY + (255,))
    alt = mm._linha("Ag", 700, BALAO_TAM, mm.NAVY, "", mm.LIMAO, 0).height
    return lay.reduce(S), mx + pad + iw + 14, my + (h - alt) // 2 + 2, h

def balao(img, i, t, hx, hy):
    """Pergunta i no balão: cada palavra entra quando é falada (o balão é o texto; não há legenda nesse trecho).
    Bolinhas só no caminho entre o capacete e o balão (pensamento), nunca no balão."""
    pal = T.perg[i]; t0 = pal[0]["t0"] - 0.05; t1 = (T.perg[i + 1][0]["t0"] - 0.05) if i < 2 else 1e9; dt = t - t0
    if dt < 0 or t >= t1: return
    sai = prog(t, t1 - 0.14, 0.14); a = clamp(dt / 0.08) * (1 - sai); kk = (0.6 + 0.4 * mola(clamp(dt / 0.34))) * (1 - 0.10 * sai)
    txt = " ".join(p["w"] for p in pal); ico, by = BALOES[i]; base, x_txt, y_txt, hb = _balao_base(txt, ico); lay = base.copy(); x = x_txt
    assert 540 - base.width / 2 + x_txt >= mm.TX0 and 540 - base.width / 2 + x_txt + mm.larg(txt, 700, BALAO_TAM) <= mm.TX1, "texto do balão fora de x 140-940"
    for p in pal:
        ap = clamp((t - (p["t0"] - 0.04)) / 0.08)
        if ap > 0:
            w = mm._linha(p["w"], 700, BALAO_TAM, mm.NAVY, "", mm.LIMAO, 0)
            if ap < 1: w = w.copy(); w.putalpha(w.getchannel("A").point(lambda v: int(v * ap)))
            lay.alpha_composite(w, (int(x) - 4, y_txt + int((1 - ap) * 8)))
        x += mm.larg(p["w"] + " ", 700, BALAO_TAM)
    yy = by - 5 * math.sin(dt * 2.6)
    x0, y0 = lerp(540, hx, 0.18), yy + hb / 2 + 26; x1, y1 = hx, hy - 152          # do pé do balão até logo acima do capacete
    for j, (f, rr) in enumerate(((0.10, 17), (0.50, 12), (0.88, 8))):
        mm.disco(img, lerp(x0, x1, f), lerp(y0, y1, f), rr, mm.BRANCO, a * clamp((dt - 0.04 * (2 - j)) / 0.08))
    mm.cola_centro(img, lay, 540, yy, a, kk, sombra=(14, 0.35, 8))

def cena_fora(t):
    """Fala 1: o piloto olha o painel; três balões de pensamento, um por pergunta."""
    dist, est = _andando(t); mt, R, tr, Rg = moto(**est); u = prog(t, T.c1, T.c2 - T.c1)
    q1, q2, q3 = T.q; e = lambda a, d=0.4: ease_io(prog(t, a, d))
    incl = 6 + 26 * e(T.c1 + 0.05, 0.35) - 20 * e(q2 - 0.1) + 22 * e(q3 - 0.1); vira = -20 * e(q2 - 0.1) + 14 * e(q3 - 0.1); tomba = 11 * e(q3 - 0.05)
    if T.olhares:                                           # olha pra um lado e pro outro durante o gancho; volta antes do 1º balão
        marcos = T.olhares + [(q1 - 0.45, 0.0)]; ant = 0.0
        for t0, v in marcos: vira += (v - ant) * e(t0 - 0.1, 0.45); ant = v
    pose = dict(POSE_PILOTANDO, olha=(incl, vira, tomba)); pl = piloto(pose, R, tr)
    pos = (lerp(1.70, 1.20, u), lerp(1.38, 1.30, u), lerp(4.05, 3.60, u)); cam = camera(pos, (-0.02, 1.16, 0.55), lerp(41, 38, u), centro=(540, 1335))
    img = acaba(render3d(mundo(dist, t, [mt, pl], corredor=True), cam))
    hx, hy, _ = projeta(cam, R @ np.array(pose["cabeca"]) + tr)
    brilho(img, hx + 6, hy + 96, 150, mm.AMBAR, 0.28 * luz_gancho(t)[0])   # a luz do painel reflete na viseira
    for i in range(3): balao(img, i, t, hx, hy)
    return img

def cena_motor(t):
    """Fim da fala 2: 'conserta-motor'. Motor em alerta (vermelho só aqui), tremor e corte seco."""
    dist, est = _andando(t); u = prog(t, T.c2b, T.c3 - T.c2b); pulso = 0.55 + 0.45 * math.sin((t - T.c2b) * 2 * math.pi * 3.2 - 1.5)
    mk = clamp(0.25 + 0.75 * ease(prog(t, T.c2b, 0.25))) * (0.7 + 0.3 * pulso)
    mt, R, tr, Rg = moto(motor_k=mk, **est); pl = piloto(POSE_PILOTANDO, R, tr)
    tx, ty = _tremor(t, 5 + 8 * u, 5); pos = (lerp(1.55, 1.25, ease(u)), lerp(0.46, 0.52, u), lerp(2.65, 2.2, ease(u)))
    cam = camera(pos, (0.02, 0.56, 0.60), lerp(37, 32, ease(u)), centro=(540 + tx, 960 + ty), giro=4 * u)
    img = acaba(render3d(mundo(dist, t, [mt, pl], corredor=True), cam))
    ex, ey, _ = projeta(cam, R @ np.array((0.1, 0.50, 0.58)) + tr)
    brilho(img, ex, ey, 520, mm.ALERTA, 0.42 * mk); brilho(img, ex, ey, 240, (255, 150, 120), 0.35 * mk * pulso)
    return img

DIST_PARADA, X_PARADA = 60.0, 3.78
def _parada(t):
    """Fala 3 (começo): moto encostada na guia, no descanso; o piloto tira o celular."""
    p = ease_io(prog(t, T.c3 + 0.05, 0.55)); u = prog(t, T.c3, T.abre - T.c3 + 0.3)
    mt, R, tr, Rg = moto(guidao=-24, deita=8.5, pos=(X_PARADA, 0, 0), descanso=True); a0 = EIXO_DIR[0]
    punho_e = Rg @ (np.array((-0.31, 1.112, 0.865)) - a0) + a0; punho_d = Rg @ (np.array((0.31, 1.112, 0.865)) - a0) + a0
    mao_d = lerp(punho_d, np.array((0.11, 1.27, 0.66)), p) + np.array((0, 0.10 * math.sin(p * math.pi), 0))
    pe_e = R.T @ (np.array((X_PARADA - 0.44, 0.10, 0.34)) - tr)
    pose = dict(quadril=(0, 0.96, 0.10), ombros=(0, 1.47, 0.24), cabeca=(0, 1.685, 0.30), olha=(lerp(4, 30, p), lerp(-10, 6, p), -8.5),
                mao_e=punho_e, mao_d=mao_d, pe_e=pe_e, pe_d=(0.215, 0.41, 0.40), polo_je=(-0.6, 0.4, 1.0), polo_d=(0.8, -0.8, -0.3))
    pl = piloto(pose, R, tr)
    Rc = rot("y", -12) @ rot("x", 28)                                          # celular na mão (de costas pra câmera: sem tela inventada)
    cel = mover(junta([caixa((0, 0, 0), (0.078, 0.158, 0.011), (34, 37, 46), R=Rc), caixa(Rc @ np.array((0.018, 0.052, 0.007)), (0.026, 0.026, 0.004), (70, 76, 92), R=Rc, bias=0.02)]),
                R, R @ (mao_d + np.array((-0.01, 0.105, 0.03))) + tr); cel.f |= SH
    pos = (lerp(6.5, 5.75, ease(u)), lerp(1.40, 1.48, u), lerp(4.3, 3.2, ease(u)))
    cam = camera(pos, lerp(np.array((X_PARADA - 0.05, 1.05, 0.50)), np.array((X_PARADA - 0.02, 1.26, 0.45)), ease(u)), lerp(44, 35, ease(u)), centro=(540, 1130))
    img = acaba(render3d(mundo(DIST_PARADA, t, [mt, pl, cel]), cam))
    hx, hy, _ = projeta(cam, R @ np.array(pose["cabeca"]) + tr)
    if p > 0.5: brilho(img, hx, hy + 30, 190, mm.AZUL_CLARO, 0.30 * (p - 0.5) * 2)   # a tela ilumina a viseira
    return img

@functools.lru_cache(maxsize=2)
def _congelado(g):
    """Último quadro 3D da moto encostada + versão desfocada (fundo do celular) + versão escura (fundo do CTA)."""
    base = _parada(T.abre).convert("RGB"); b = base.filter(ImageFilter.GaussianBlur(20))
    claro = Image.blend(b, Image.new("RGB", (W, H), mm.NAVY2), 0.16)
    escuro = Image.blend(Image.blend(b, Image.new("RGB", (W, H), mm.NAVY), 0.80), mm.fundo_navy().convert("RGB"), 0.45)
    return base, claro, escuro

@functools.lru_cache(maxsize=1)
def _sombra_cel():
    w0, h0, p = 400, 843, 70; m = Image.new("L", (w0 + 2 * p, h0 + 2 * p), 0)
    ImageDraw.Draw(m).rounded_rectangle((p, p, p + w0, p + h0), 54, fill=150); m = m.filter(ImageFilter.GaussianBlur(26))
    lay = Image.new("RGBA", m.size, (4, 12, 30, 0)); lay.putalpha(m); return lay, w0, p

@functools.lru_cache(maxsize=8)
def _cel(rolar, largura, nome=TELA): return mm.celular(mm.tela(nome, rolar), largura)

def _cel_itens(itens, largura):
    """Celular com uma tela parada (cache) ou com a troca de tela (uma desliza sobre a outra, como a navegação do app)."""
    itens = [(n, max(1, int(round(r))), dx) for n, r, dx in itens]
    if len(itens) == 1 and abs(itens[0][2]) < 1e-4:
        n, r, _ = itens[0]
        if (n, r) in ((TELA, 1), (TELA, ROL_ITEM), (TELA, ROL_EXPL), (MANUT, ROL_M), (SAUDE, ROL_S)):
            return _cel(r, largura, n)
        return mm.celular(mm.tela(n, r), largura)
    comp = Image.new("RGB", (mm.TELA_W, mm.TELA_H), (0, 0, 0))
    for n, r, dx in itens: comp.paste(mm.tela(n, r), (int(round(dx * mm.TELA_W)), 0))
    comp.paste(mm.tela(itens[-1][0], itens[-1][1]).crop((0, 0, mm.TELA_W, STATUS_H)), (0, 0))   # a barra de status (9:41) não desliza
    return mm.celular(comp, largura)
STATUS_H = 168

def _geo(largura):
    borda = max(8, int(largura * 0.026)); return borda, (largura - 2 * borda) / mm.TELA_W

# O celular real nunca é coberto: fica sempre abaixo da legenda (topo em CEL_TOPO, com barra de status e cabeçalho à mostra).
# Apresentado inteiro (L0); no zoom ele cresce a partir do topo e sai do quadro por baixo; o item certo vem pela rolagem do app.
CEL_TOPO = 578; L0, L1, L2 = 434, 880, 1000; LB = 1000
def estado_cel(t):
    """(largura do aparelho, [(tela, rolagem, deslocamento x em telas)...]) no tempo t. O último item fica por cima."""
    if t < T.zoom: return float(L0), [(TELA, max(1.0, ROL_ITEM * ease_io(prog(t, T.rola, 0.55))), 0.0)]
    if t < T.nav1:
        return L0 * (L1 / L0) ** ease_io(prog(t, T.zoom, 0.6)) * (1 + 0.022 * prog(t, T.zoom + 0.6, T.nav1 - T.zoom - 0.6)), [(TELA, ROL_ITEM, 0.0)]
    if t < T.nav2:                                                           # Manutenção: o aparelho recua e mostra estrada + cartões
        larg = lerp(L1 * 1.022, L_M, ease_io(prog(t, T.nav1, 0.55))) * (1 + 0.010 * prog(t, T.nav1 + 0.55, T.nav2 - T.nav1 - 0.55))
        if t < T.nav1 + NAV:
            k = ease_io(prog(t, T.nav1, NAV)); return larg, [(TELA, ROL_ITEM, -0.3 * k), (MANUT, ROL_M, 1 - k)]
        return larg, [(MANUT, ROL_M, 0.0)]
    if t < T.nav3:                                                           # Saúde: volta a crescer no medidor
        larg = lerp(L_M * 1.010, L1, ease_io(prog(t, T.nav2, 0.55))) * (1 + 0.02 * prog(t, T.nav2 + 0.55, T.nav3 - T.nav2 - 0.55))
        if t < T.nav2 + NAV:
            k = ease_io(prog(t, T.nav2, NAV)); return larg, [(MANUT, ROL_M, -0.3 * k), (SAUDE, ROL_S, 1 - k)]
        return larg, [(SAUDE, ROL_S, 0.0)]
    larg = lerp(L1 * 1.02, L2, ease_io(prog(t, T.nav3, 0.6))) * (1 + 0.010 * prog(t, T.nav3 + 0.6, T.sai - T.nav3 - 0.6))
    if t < T.nav3 + NAV:                                                     # volta (o app "volta" pra tela anterior)
        k = ease_io(prog(t, T.nav3, NAV)); return larg, [(TELA, ROL_EXPL, -0.3 * (1 - k)), (SAUDE, ROL_S, k)]
    return larg, [(TELA, ROL_EXPL, 0.0)]

def _pg(est, x, y):
    """Ponto da página (px da captura) -> px do quadro, no estado atual do celular."""
    larg, rol = est; k = larg / LB; b, s = _geo(LB)
    return 540 + (x - mm.TELA_W / 2) * s * k, CEL_TOPO + (b + (y - rol) * s) * k

def _poe_cel(img, lay, x0, y0, a=1.0):
    sh, w0, p = _sombra_cel(); ks = lay.width / w0
    mm.cola(img, sh.resize((max(1, int(sh.width * ks)), max(1, int(sh.height * ks))), Image.BILINEAR), x0 - p * ks, y0 - p * ks + 22 * ks, a)
    mm.cola(img, lay, x0, y0, a)

def _anel(img, t, est, ret, t0, t1, pad=10, extra=16):
    """Anel limão por fora do bloco (com folga, nunca por cima do texto): aparece em t0, some em t1, sem deslizar pelo print."""
    if not (t0 <= t < t1): return
    a = clamp((t - t0) / 0.10) * clamp((t1 - t) / 0.10); e = pad + (1 - mola(prog(t, t0, 0.4))) * extra
    xa, ya = _pg(est, ret[0] - e, ret[1] - e); xb, yb = _pg(est, ret[2] + e, ret[3] + e)
    anel_ret(img, xa, ya, xb, yb, mm.LIMAO, a, 5, int(34 * est[0] / LB) + 4)

def cena_celular(t):
    """O celular real assume a tela: Sinais de problema (luz da PGM-FI) -> Manutenção (troca, lubrificação, revisão) ->
    Saúde (manutenção em dia) -> volta pra explicação da PGM-FI."""
    base, claro, escuro = _congelado(T.g); kf = prog(t, T.abre, 0.30)
    bg = Image.blend(base, claro, kf) if kf < 1 else claro
    bg = mm.camera(bg, 1.0 + 0.07 * prog(t, T.abre, T.cta - T.abre), W / 2, 1000)
    img = ImageChops.multiply(bg, _vinheta()).convert("RGBA"); img.alpha_composite(_veu_topo(0.45, 430, 572))
    larg, itens = estado_cel(t)
    if t < T.zoom:                                                           # inteiro, entre a legenda e o fim da área segura
        en = mm.entrada_celular(t - T.abre); lay = _cel_itens(itens, L0)
        lay = mm.escala(mm.perspectiva(lay, en["ang_y"]), en["k"]); h0 = _cel(1, L0).height
        _poe_cel(img, lay, 540 - lay.width / 2, CEL_TOPO + h0 / 2 + en["dy"] * 2.7 - lay.height / 2, 1.0)   # entra opaco, deslizando de baixo
        return img
    grande = _cel_itens(itens, LB); k = larg / LB
    lay = grande if abs(k - 1) < 0.002 else grande.resize((int(grande.width * k), int(grande.height * k)), Image.BICUBIC)
    sai = ease_io(prog(t, T.sai, T.cta - T.sai)) ** 2                        # o aparelho sai antes do CTA entrar
    _poe_cel(img, lay, 540 - lay.width / 2, CEL_TOPO + 1500 * sai, 1 - 0.6 * sai)
    if sai <= 0 and len(itens) == 1:                                         # anéis e toque desenhados por fora do print, só com a tela parada
        nome, rol, _ = itens[0]; est = (larg, rol)
        if nome == TELA and t < T.nav1:
            _anel(img, t, est, PG_SELO, T.selo, T.fazer - 0.02); _anel(img, t, est, PG_FAZER, T.fazer, T.nav1)
            tx, ty = _pg(est, *PG_TOQUE); mm.toque(img, tx, ty, t - T.toque)
        elif nome == MANUT:
            _anel(img, t, est, M_TROCAR, T.t_troca, T.t_rev, 5, 8); _anel(img, t, est, M_LUBRIF, T.t_lub, T.t_rev, 5, 8)
            _anel(img, t, est, M_REV, T.t_rev, T.nav2, 0, 8)
        elif nome == SAUDE:
            _anel(img, t, est, S_MEDIDOR, T.t_ev, T.nav3, 14, 14)
        elif nome == TELA:
            _anel(img, t, est, PG_CAUSA, T.causa, T.expl - 0.02); _anel(img, t, est, PG_EXPL, T.expl, T.sai)
    return img

def cena_cta(t):
    base, claro, escuro = _congelado(T.g); tl = t - T.cta; k = ease_io(prog(tl, 0, 0.35))
    bg = Image.blend(claro, escuro, k) if k < 1 else escuro
    img = mm.camera(bg, 1.07 + 0.05 * prog(tl, 0, T.dur - T.cta), W / 2, 1000).convert("RGBA")
    for i in range(14):                                                      # o CTA não congela: luzinhas azuis subindo devagar
        f = (tl * (0.12 + 0.04 * (i % 3)) + i * 0.137) % 1.0
        xb = (40 + (i * 37) % 120) if i % 2 else (920 + (i * 37) % 120)            # só nas laterais: nunca passa atrás de texto
        mm.disco(img, xb + 14 * math.sin(tl * 1.3 + i), 1900 - 1600 * f, 5 + (i % 3) * 3, (70, 140, 240), 0.7 * math.sin(math.pi * f))
    ag = prog(tl, 1.3, 0.5)
    if ag > 0: brilho(img, W / 2, 1140, 330 + 40 * math.sin(tl * 4.4), mm.AZUL, ag * (0.30 + 0.20 * math.sin(tl * 4.4)))   # brilho respirando atrás do botão
    # "MinhaMoto" em azul claro também no título do CTA (regra de 10/12). O mm.py pinta esse destaque com mm.LIMAO:
    # troca a cor só durante esta chamada (o cartão B "Experimente o MinhaMoto Pro" já está em cache, segue limão). Oferta antiga removida em 28/12 (D-20261228-master-5).
    mm._cartao_oferta(); limao = mm.LIMAO
    try:
        mm.LIMAO = mm.AZUL_CLARO; mm.cta(img, tl, fundo=False)
    finally:
        mm.LIMAO = limao
    if CTA_NOTA:                                                             # resto da fala do CTA, pequeno, embaixo do botão
        pn = prog(tl, max(CTA_NOTA[2] - T.cta, 2.4), 0.5)
        if pn > 0: mm.texto(img, CTA_NOTA[0], W / 2, 1236 + 14 * (1 - ease(pn)), 600, 40, (214, 226, 246), ease(pn), CTA_NOTA[1], mm.LIMAO)
    ag2 = prog(tl, 1.0, 0.5)                                                 # a metade de cima também não congela: brilhos piscando em volta do logo
    for i, (dx, dy) in enumerate(((-300, 340), (300, 360), (-370, 560), (370, 560), (-200, 270), (215, 260))):
        f = (tl * 0.75 + i * 0.29) % 1.0; kk = math.sin(math.pi * f) * ag2
        if kk > 0.03:
            brilho(img, W / 2 + dx, dy - 30 * f, 46 * kk + 8, mm.AZUL_CLARO, 0.8 * kk); mm.disco(img, W / 2 + dx, dy - 30 * f, 3 + 5 * kk, mm.BRANCO, kk)
    return img

def desenha(t):
    """Imagem RGBA 1080x1920 do tempo t."""
    if t >= T.cta: return cena_cta(t)
    if t < T.cp: img = cena_rotina(t); corte = 0.0
    elif t < T.c1: img = cena_painel(t, "gancho"); corte = T.cp
    elif t < T.c2: img = cena_fora(t); corte = T.c1
    elif t < T.c2b: img = cena_painel(t, "pulso"); corte = T.c2
    elif t < T.c3: img = cena_motor(t); corte = T.c2b
    elif t < T.abre: img = _parada(t); corte = T.c3
    else: img = cena_celular(t); corte = 0.0
    if corte > 0 and t - corte < 0.28:                                        # soquinho de câmera em cada corte
        img = mm.camera(img, 1 + 0.05 * (1 - ease((t - corte) / 0.28)), W / 2, 960)
    legenda(img, t)
    return img


# ====================== som ======================
def monta_som(saida):
    d = T.dur; sub = [(T.c2 + 0.5, T.c2b), (T.c2b + 0.12, T.c3)]
    tr = som.trilha(d, estilo="suspense", calmo=[(T.c3, d)], impactos=[T.acende, T.c2, T.c2b, T.c3], subidas=sub, seed=22)
    fx = [(0.0, "whoosh", -12), (T.cp - 0.16, "whoosh", -12), (T.acende, "bip", -4), (T.acende + 0.16, "bip", -9)]
    for c in (T.c1, T.c2, T.c2b): fx.append((c - 0.16, "whoosh", -11))
    fx += [(t0, "pop", -8) for t0 in T.q]
    fx += [(T.c2 + 0.834 * k, "alerta", -11) for k in range(int((T.c2b - T.c2) / 0.834) + 1)]
    fx += [(T.c2b, "alerta", -6), (T.c2b + 0.42, "alerta", -6), (T.c3, "whoosh_desce", -12)]
    fx += [(T.abre - 0.05, "whoosh", -11), (T.abre + 0.5, "pop", -12), (T.rola, "pagina", -10), (T.zoom, "whoosh", -15), (T.toque, "clique", -5),
           (T.selo, "pop", -9), (T.fazer, "pop", -11)]
    fx += [(T.nav1, "pagina", -11), (T.t_troca, "pop", -10), (T.t_lub, "pop", -10), (T.t_rev, "pop", -10), (T.nav2, "pagina", -11), (T.t_ev, "acerto", -13), (T.nav3, "pagina", -12)]
    fx += [(T.causa, "pop", -11), (T.expl, "pop", -11),
           (T.sai, "whoosh", -11), (T.cta + 0.02, "pop", -9), (T.cta + 1.95, "clique", -5), (T.cta + 2.0, "acerto", -12)]
    return som.mixar(saida, d, voz=TP.get("audio"), trilha_=tr, sfx=fx)


# ====================== saída ======================
def chaves():
    """Momentos-chave pra revisão rápida."""
    return [("1o quadro", 0.0), ("meio segundo", 0.5), ("rotina fim", T.cp - 0.05), ("painel antes", T.acende - 0.05), ("luz acende", T.acende + 0.08),
            ("luz close", T.acende + 0.95), ("voce sabe", T.c1 - 0.3),
            ("balao 1", T.perg[0][-1]["t0"] + 0.2), ("balao 2", T.perg[1][-1]["t0"] + 0.05), ("balao 3", T.perg[2][-1]["t0"] + 0.3),
            ("luz pulsa", (T.c2 + T.c2b) / 2), ("motor", T.c2b + 0.5), ("encostou", T.c3 + 0.3), ("tira celular", T.abre - 0.05),
            ("celular entra", T.abre + 0.45), ("celular inteiro", T.rola - 0.03), ("rolou", T.zoom - 0.03), ("item toque", T.toque + 0.15),
            ("selo", T.selo + 0.3), ("fazer", T.fazer + 0.5), ("nav manut", T.nav1 + NAV / 2), ("manut", T.nav1 + 1.2),
            ("troca", T.t_troca + 0.45), ("lubrificacao", T.t_lub + 0.4), ("revisao", T.t_rev + 0.45), ("nav saude", T.nav2 + NAV / 2),
            ("saude", T.t_ev + 0.6), ("nav volta", T.nav3 + NAV / 2), ("explicacao 1", T.causa + 0.5), ("explicacao 2", T.expl + 1.0),
            ("sai", T.sai + 0.14), ("cta", T.cta + 0.15), ("cta fim", T.cta + 3.4)]

def main():
    import time
    g = sys.argv[1] if len(sys.argv) > 1 else "G1"; prepara(g); os.makedirs(TMP, exist_ok=True); os.makedirs(PECAS, exist_ok=True)
    base = SAIDA or os.path.join(PECAS, f"R1-{N_PECA} - {NOME} - {g}")
    if "--quadros" in sys.argv:
        pasta = os.path.join(TMP, f"quadros-{g}"); os.makedirs(pasta, exist_ok=True); so = [a for a in sys.argv[2:] if not a.startswith("--")]
        for i, (nome, t) in enumerate(chaves()):
            if so and not any(x in nome for x in so): continue
            t0 = time.time(); desenha(t).convert("RGB").save(os.path.join(pasta, f"{i:02d}-{nome.replace(' ', '_')}.png"))
            print(f"{nome:16s} t={t:6.2f}  {time.time() - t0:.2f} s")
        print("quadros em", pasta); return
    wav = monta_som(os.path.join(TMP, f"som-{g}.wav")); t0 = time.time()
    mm.render(base + ".mp4", T.dur, desenha, audio=wav); n = int(round(T.dur * FPS))
    print(f"{g}: {T.dur:.2f} s, {n} quadros, {(time.time() - t0) / n:.3f} s por quadro")
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3, colunas=12, larg_q=180)
    rec = [("1o quadro", 0.0), ("luz da injeção", T.acende + 0.95), ("pensamento", T.perg[2][-1]["t0"] + 0.3), ("celular inteiro", T.rola - 0.03),
           ("prova: sinais", T.selo + 0.3), ("prova: troca/lubrificação", T.t_lub + 0.4), ("prova: revisão", T.t_rev + 0.45),
           ("prova: em dia", T.t_ev + 0.6), ("explicação", T.expl + 1.0), ("CTA", T.cta + 3.4)]
    mm.folha_recortes([desenha(t) for _, t in rec], base + " - recortes.jpg", [r for r, _ in rec])
    print("pronto:", base + ".mp4")

from variacoes_f2 import VARIACOES as _V        # texto das legendas e âncoras de cada variação (arquivo à parte)
VARS.update(_V)

if __name__ == "__main__":
    main()
