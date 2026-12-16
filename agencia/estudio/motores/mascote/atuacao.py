#!/usr/bin/env python3
"""Atuação: transforma um roteiro de gestos (chaves por canal, no tempo da fala) e a fala em parâmetros do rig, com mola, atraso em cadeia,
respiração, olhar vivo e piscadas. Reutilizável: o que muda de um episódio para outro é só o dicionário de gestos."""
import math, zlib
import numpy as np
from scipy.ndimage import gaussian_filter1d
import boca as B
from rig_motor import PAR, NOM, IDX, REP
HZ = 480
# canal: (frequência da mola em Hz, amortecimento). Quanto menor, mais pesado.
MOLA = dict(YAW=(2.5, .80), PIT=(2.7, .74), ROL=(2.2, .78), HX=(2.2, .8), HY=(2.8, .72), BX=(1.35, .82), BR=(1.3, .82), BL=(1.7, .85), BT=(1.5, .8), SHL=(2.6, .62), SHR=(2.6, .62), AB=(1.9, .74), EL=(2.15, .70), EX=(2.2, .8), WR=(2.6, .62), HS=(2.2, .8),
            F1=(4.6, .64), F2=(5., .60), FL=(3., .7), TH=(3., .7), BLY=(4.6, .72), BRY=(4.6, .72), BLR=(4.2, .75), BRR=(4.2, .75), BLC=(4., .8), BRC=(4., .8), SOR=(3., .85), CHK=(3., .85), LOL=(4., .85), LOR=(4., .85), LID=(4.5, .9), GXa=(9., .9), GYa=(9., .9), CDa=(1.5, .88), CXa=(.6, .9), CYa=(.6, .9), QS=(2.7, .52), QP=(2.1, .62), QR=(1.7, .42))
def mola(alvo, f, z):
    """Mola amortecida de 2ª ordem (integração semi-implícita) adiantada em 65% do atraso próprio, para o gesto chegar junto com a palavra."""
    w = 2 * math.pi * f; x = float(alvo[0]); v = 0.; o = np.empty(len(alvo)); dt = 1 / HZ
    for i, a in enumerate(alvo.tolist()): v += (w * w * (a - x) - 2 * z * w * v) * dt; x += v * dt; o[i] = x
    k = int(.65 * 2 * z / w * HZ); return np.concatenate([o[k:], np.full(k, o[-1])]) if k else o
def chaves(ks, n, t0, ini=0.):
    """[(chega_em, valor, duração)] -> alvo em curva de arranco e freada suaves. Entre as chaves, o valor fica."""
    y = np.full(n, float(ini)); t = np.arange(n) / HZ - t0; atual = float(ini)
    for c, v, d in sorted(ks):
        u = np.clip((t - (c - d)) / d, 0, 1); s = u ** 3 * (10 - 15 * u + 6 * u * u); k = int(np.searchsorted(t, c - d)); base = y[min(k, n - 1)]; y[k:] = base + (v - base) * s[k:]
    return y
def ruido(n, periodo, semente):
    """Ruído lento e contínuo, sem período: pontos aleatórios alisados."""
    r = np.random.default_rng(zlib.crc32(str(semente).encode())); m = int(n / HZ / periodo) + 6; p = r.standard_normal(m); x = np.arange(n) / HZ / periodo + 1.5; i = x.astype(int); u = x - i; a, b, c, d = (p[np.clip(i + k, 0, m - 1)] for k in (-1, 0, 1, 2)); return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3) * .7
def atraso(y, s): k = int(s * HZ); return np.concatenate([np.full(k, y[0]), y[:-k]]) if k > 0 else y
def atua(ep, audio, pals):
    """ep: dict(dur, t0, gestos, piscadas, risos, respira, acentos, ...). Devolve matriz (tempo x parâmetros) a 480 Hz e a fala."""
    dur, t0 = ep["dur"], ep["t0"]; n = int((dur + .1) * HZ); t = np.arange(n) / HZ; ta = t - t0; G = ep["gestos"]; DR = ep.get("amplitude", {}); fala = B.curvas(audio, pals, dur); fb = np.arange(len(fala["MA"])) / B.HZ; pega = lambda k: np.interp(ta, fb, fala[k])
    I = ep.get("inicio", {}); C = {k: mola(chaves(G.get(k, []), n, t0, I.get(k, 1. if k in ("EX", "HS", "QP") else 0.)) * DR.get(k, 1), *m) for k, m in MOLA.items()}; P = np.repeat(REP[None], n, 0).astype(np.float64); poe = lambda k, v: P.__setitem__((slice(None), IDX[k]), v)
    en = pega("en"); en = np.where(ta < 0, 0, en); acento = gaussian_filter1d(en, .05 * HZ) - gaussian_filter1d(en, .30 * HZ)
    # riso: solavancos do diafragma, cada um com sua força
    riso = np.zeros(n); sac = np.zeros(n)
    for a, f in ep.get("risos", []): u = np.clip(ta - a, 0, None); riso += f * (u / .06) * np.exp(1 - u / .06) * (ta >= a); sac += f * np.sin(2 * math.pi * 5.6 * u) * np.exp(-u / .10) * (ta >= a)
    # respiração: inspira nas pausas, solta falando
    r = np.full(n, .35); 
    for a, f in ep.get("respira", []): r += f * (np.clip((ta - a + .42) / .42, 0, 1) ** 2 * (3 - 2 * np.clip((ta - a + .42) / .42, 0, 1))) * np.exp(-np.clip(ta - a, 0, None) / 1.05)
    r = mola(r + .18 * np.sin(2 * math.pi * t / 3.7 + .6), 2.2, .9)
    # tronco: peso de uma perna para a outra, ombros seguindo a cabeça
    yaw = C["YAW"] + .010 * ruido(n, .9, "y"); pit = C["PIT"] - .050 * acento * ep.get("forca_acento", 1) + .007 * ruido(n, .8, "p"); rol = C["ROL"] + .009 * ruido(n, 1.2, "r"); bx = C["BX"] + 1.9 * ruido(n, 1.9, "bx")
    br = C["BR"] + atraso(bx, .05) * .0022 + .0035 * ruido(n, 2.1, "br"); poe("BX", bx); poe("BR", br); poe("BT", C["BT"] + .42 * atraso(yaw, .11) + .010 * ruido(n, 1.7, "bt")); poe("BL", C["BL"] + 1.9 * r - 1.4 * sac * .5 - .8 * riso); poe("BS", .013 * r)
    pesc = atraso(rol, .09) * 9; poe("SHL", C["SHL"] + 2.3 * r + 5.2 * riso + 1.8 * sac - pesc * .5); poe("SHR", C["SHR"] + 2.1 * r + 4.8 * riso + 1.6 * sac + pesc * .5)
    poe("YAW", yaw); poe("PIT", pit - .045 * riso + .020 * sac); poe("ROL", rol + .010 * sac); poe("HX", C["HX"]); poe("HY", C["HY"] + 2.6 * acento * ep.get("forca_acento", 1) + 1.5 * sac - .25 * r + 1.2 * riso); poe("FX", 15 * yaw); poe("FY", -13 * pit)
    # braço: ombro conduz, punho e dedos atrasam com a velocidade do antebraço
    el = C["EL"] + .045 * acento + .010 * ruido(n, 1.1, "el") + .020 * riso; vel = gaussian_filter1d(np.gradient(el) * HZ, .012 * HZ); va = mola(vel, 3.6, .55)
    poe("EL", el); poe("AB", C["AB"] + .006 * ruido(n, 1.6, "ab") + .012 * riso); poe("EX", C["EX"]); poe("HS", C["HS"]); poe("WR", C["WR"] - .055 * va + .014 * ruido(n, .9, "wr")); poe("F1", C["F1"] + .050 * va + .018 * ruido(n, .8, "f1")); poe("F2", C["F2"] + .065 * va + .022 * ruido(n, .7, "f2")); poe("FL", C["FL"] + .02 * ruido(n, 1., "fl")); poe("TH", C["TH"] + .030 * va + .02 * ruido(n, .9, "th"))
    # boca: fala + sorriso, com o riso abrindo por cima
    so = C["SOR"]; ri = np.clip(gaussian_filter1d(riso, .012 * HZ), 0, 1.4); rd = pega("RD"); cin = pega("IN"); ma, mb = pega("MA"), pega("MB"); mb = np.maximum(mb, ri * ep.get("boca_riso", 17)); ma = np.maximum(ma, ri * 1.6); hi = np.clip(so, 0, 1.6)
    poe("MA", ma); poe("MB", mb); poe("MSH", .78 - .34 * rd - .10 * np.clip(mb / 25, 0, 1)); poe("MSU", 1 + .12 * so - 1.15 * rd); poe("MSL", 1 + .10 * so - .55 * rd); poe("MLX", cin * 1.0 - 4.2 * so + .10 * mb * (1 - rd)); poe("MRX", -cin * .95 + 3.6 * so - .10 * mb * (1 - rd)); poe("MLY", -3.4 * so + 2.2 * rd + .05 * mb); poe("MRY", -2.6 * so + 2.0 * rd + .04 * mb + 1.6 * rd)
    poe("MTE", pega("TE")); poe("MTG", pega("TG") * (1 - ri.clip(0, 1)) + ri.clip(0, 1)); poe("CHK", np.clip(hi * .6 + ri, 0, 1.2))
    # sobrancelhas: gesto + microacento da voz
    bv = np.clip(acento, 0, 1); poe("BLY", C["BLY"] + 4.5 * bv + .35 * ruido(n, 1.3, "bl") + 1.5 * ri); poe("BRY", C["BRY"] + 3.0 * bv + .25 * ruido(n, 1.4, "bb") + 1.0 * ri)
    for k in ("BLR", "BRR", "BLC", "BRC"): poe(k, C[k])
    # olhos: olhar com microssacadas, pálpebra que acompanha, piscadas
    rg = np.random.default_rng(7); gx = C["GXa"].copy(); gy = C["GYa"].copy(); a = .3; mx = np.zeros(n); my = np.zeros(n)
    while a < dur: k = int(a * HZ); mx[k:] = rg.uniform(-.45, .45); my[k:] = rg.uniform(-.3, .3); a += rg.uniform(.45, 1.15)
    gx += mola(mx, 16, 1.); gy += mola(my, 16, 1.); gx -= 6.5 * (C["YAW"] - gaussian_filter1d(C["YAW"], .9 * HZ)); poe("GX", gx); poe("GY", gy)      # o olho fica no público enquanto a cabeça anda
    pE = np.zeros(n); pD = np.zeros(n)
    for p in ep["piscadas"]:
        a, quem, fe, fi, ab = (*p, "2", .075, .03, .15)[:5] if len(p) == 1 else (*p, *(".075 .03 .15".split()))[:5]; fe, fi, ab = float(fe), float(fi), float(ab); u = ta - a; c = np.where(u < 0, np.clip(1 + u / fe, 0, 1), np.where(u < fi, 1, np.clip(1 - (u - fi) / ab, 0, 1))); c = c * c * (3 - 2 * c)
        if quem in ("2", "E"): pE = np.maximum(pE, c)
        if quem in ("2", "D"): pD = np.maximum(pD, c)
    lid = C["LID"] + .045 * gy - .030 * C["BLY"]; ap = .16 * hi + .42 * ri.clip(0, 1); fech = lambda b, p: b + (1 - b) * p
    poe("LIL", fech(lid + ap * .5, pE)); poe("LIR", fech(lid + ap * .5 - .012 * C["BRY"], pD)); poe("LOL", np.clip(C["LOL"] + ap, 0, .85)); poe("LOR", np.clip(C["LOR"] + ap, 0, .85)); P[:, IDX["BLY"]] -= 1.6 * pE; P[:, IDX["BRY"]] -= 1.2 * pD
    # interrogação
    q = np.clip(C["QS"], 0, None); vq = np.gradient(C["QP"]) * HZ; poe("QS", np.where(q < .012, 0, q)); poe("QP", C["QP"]); poe("QK", np.clip(vq * .030, -.16, .16)); poe("QR", C["QR"] + .030 * ruido(n, 1.3, "qr") + .02 * sac); poe("QY", 2.0 * ruido(n, 1.5, "qy") - 2.2 * sac); poe("QX", 1.2 * ruido(n, 1.7, "qx"))
    # câmera e luminária
    u = t / dur; cam = ep.get("camera", (4., 3.80)); poe("CD", cam[0] + (cam[1] - cam[0]) * (u * u * (3 - 2 * u) * .45 + u * .55) + C["CDa"]); poe("CX", C["CXa"] + .010 * ruido(n, 4.2, "cx")); poe("CY", C["CYa"] + .006 * ruido(n, 3.8, "cy")); poe("CR", .0016 * ruido(n, 4.5, "cr"))
    la = .0235 * np.sin(2 * math.pi * t / 2.57 + .9) * (1 + .30 * ruido(n, 5., "la")) + .004 * np.sin(2 * math.pi * t / 1.93); poe("LA", la); poe("LI", 1 + .010 * ruido(n, .5, "li")); poe("VG", -38 + 300 * yaw - 160 * pit + 420 * la + 60 * rol)
    # canais diretos (sem mola): pose, celular grande, óculos, deslocamento do boneco e do 2º membro; somam ao que já existe
    for k, ks in ep.get("diretos", {}).items():
        soma_ = k in ("CD", "CX", "CY", "EL", "WR", "BX", "YAW", "ROL", "PIT"); v = chaves([(c, x, max(d, 1e-3)) for c, x, d in ks], n, t0, 0. if soma_ else ep.get("inicio", {}).get(k, float(REP[IDX[k]])))
        if k == "PO": v = np.round(v)
        P[:, IDX[k]] = P[:, IDX[k]] + v if soma_ else v
    return P, fala
def quadros(P, fps=30, dur=None, w=1080, h=1920, minimo=10, maximo=26, obturador=.5):
    """Subamostras por quadro: mais onde o gesto é rápido. O deslocamento fino de cada amostra resolve o serrilhado."""
    out = []; n = int(round(dur * fps)); esc = np.array([{"EL": 260, "WR": 110, "F1": 75, "F2": 45, "YAW": 190, "PIT": 190, "ROL": 330, "AB": 160, "BX": 1.4, "BR": 420, "HY": 1.4, "QP": 190, "QS": 120, "MB": 1.4, "SHL": 1.4, "SHR": 1.4, "EX": 200, "HS": 120, "CD": 120, "LIL": 30}.get(k, 0) for k in NOM] + [0] * (len(REP) - len(NOM)))
    for q in range(n):
        tc = q / fps; a, b = tc, tc + obturador / fps; v = np.abs(P[min(int(b * HZ), len(P) - 1)] - P[int(a * HZ)]) @ esc; ns = int(np.clip(minimo + v * .55, minimo, maximo)); x = (np.arange(ns) + .5) / ns; i = (a + (b - a) * x) * HZ; k = np.clip(i.astype(int), 0, len(P) - 2); f = (i - k)[:, None]; m = P[k] * (1 - f) + P[k + 1] * f; m = m.astype(np.float32)
        m[:, IDX["JX"]] = (((np.arange(ns) * .7548777 + .5) % 1) - .5) * 2 / w; m[:, IDX["JY"]] = (((np.arange(ns) * .5698403 + .5) % 1) - .5) * 2 / h; out.append(m)
    return out
