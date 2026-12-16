#!/usr/bin/env python3
"""Boca pela fala: recebe o áudio e o JSON de tempos por palavra [[palavra, início, fim], ...] e devolve as curvas da boca.
As vogais são encaixadas nos picos de energia do som (o tempo do transcritor é só a primeira estimativa)."""
import re, unicodedata, subprocess
import numpy as np
from scipy.ndimage import gaussian_filter1d
SR = 16000; HZ = 200
VOG = "aeiouáéíóúâêôãõà"
# forma: (lábio de cima sobe, lábio de baixo desce, cantos para dentro(+)/fora(-), redondez 0..1, dentes 0..1, língua 0..1) em px da arte
F = dict(a=(2.6, 19, 1, 0, 1, 1), E=(2.4, 14, -1, 0, 1, .9), e=(2.0, 9.5, -2.5, 0, 1, .8), i=(1.6, 6.2, -4, 0, 1, .6), O=(3.2, 14.5, 9, .75, .45, .5), o=(3.0, 10.5, 12, .95, .25, .3), u=(2.2, 6.2, 15, 1, .05, .1),
         PB=(-.15, 0, 1, 0, 0, 0), FV=(1.5, 2.2, -1, 0, 1, 0), TD=(1.6, 4.6, -1, 0, 1, .7), L=(1.8, 6.5, 0, 0, 1, 1), S=(1.6, 3.6, -3, 0, 1, .1), CH=(2.4, 5.2, 7, .5, 1, .1), K=(1.6, 6.0, 0, 0, 1, .4), X=(0, 0, 0, 0, 1, .5))
def le(audio): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def energia(x, dur):
    """Volume em dB (0 = fala forte), a 200 Hz."""
    n = SR // HZ; p = np.convolve(x * x, np.hanning(400) / np.hanning(400).sum(), "same"); p = np.interp(np.arange(int(dur * HZ)) / HZ, np.arange(0, len(p), n) / SR, p[::n], right=1e-12); d = 10 * np.log10(p + 1e-9); return np.clip(d - np.percentile(d, 95), -60, 6)
def fones(pal):
    """Grafia -> sequência de fones simples do português falado: [(forma, é_vogal, força)]."""
    p = re.sub(r"[^a-záéíóúâêôãõàç]", "", pal.lower()); out = []; i = 0; ac = [k for k, c in enumerate(p) if c in "áéíóúâêôãõ"]; vs = [k for k, c in enumerate(p) if c in VOG]
    if ac: ton = ac[0]
    elif len(vs) <= 1: ton = vs[0] if vs else -1
    else: ton = vs[-1] if p[-1] in "rlzui" or p.endswith(("ou", "im", "um")) else vs[-2]
    if ac == [] and p.endswith(("ou", "eu", "ei", "iu", "ai")) and len(vs) > 1: ton = vs[-2]
    while i < len(p):
        c = p[i]; d = p[i:i + 2]
        if c in VOG:
            b = unicodedata.normalize("NFD", c)[0]; forte = i == ton; fim = i >= len(p) - 1 or (i == len(p) - 2 and p[-1] == "s"); f = {"a": "a", "e": "e", "i": "i", "o": "o", "u": "u"}[b]
            if c == "é": f = "E"
            if c == "ó" or (forte and p in ("encosta", "moto")): f = "O" if b == "o" else f
            if fim and not forte and b in "eo" and len(vs) > 1: f = {"e": "i", "o": "u"}[b]
            semi = i > 0 and p[i - 1] in VOG and b in "iu" and not c in "íú"; v = (1.0 if forte else .66) * (.85 if i + 1 < len(p) and p[i + 1] in "mn" else 1)
            out.append((f, not semi, v * (.8 if semi else 1)))
        elif d in ("ch", "lh", "nh"): out.append((dict(ch="CH", lh="L", nh="TD")[d], False, .8)); i += 1
        elif d == "qu" or d == "gu": out.append(("K", False, .8)); i += 1; out += [("u", False, .9)] if i + 1 < len(p) and p[i + 1] in "aáã" else []
        elif c in "pbm": out.append(("PB", False, 1)) if not (c == "m" and i == len(p) - 1) else None
        elif c in "fv": out.append(("FV", False, 1))
        elif c in "td": out.append(("CH" if i + 1 < len(p) and p[i + 1] in "ií" else "TD", False, .85))
        elif c in "nlr": out.append(("L" if c != "n" else "TD", False, .8)) if not (c == "n" and i + 1 < len(p) and p[i + 1] not in VOG) else None
        elif c in "szcçx": out.append(("K" if c == "c" and not (i + 1 < len(p) and p[i + 1] in "eiéíê") else ("CH" if c == "x" else "S"), False, .85))
        elif c in "jg": out.append(("CH" if c == "j" or (i + 1 < len(p) and p[i + 1] in "eiéí") else "K", False, .85))
        elif c == "k": out.append(("K", False, .8))
        i += 1
    return out
# alvo acústico por fone: (volume, chiado, abertura F1, anterioridade F2), pesos, duração típica em s
AC = dict(a=((1, 0, .95, .1), .085), E=((1, 0, .6, .7), .085), e=((.92, 0, -.2, .8), .070), i=((.8, 0, -.9, 1.), .065), O=((1, 0, .7, -.7), .085), o=((.95, 0, 0, -.8), .070), u=((.75, 0, -.7, -.7), .060), PB=((.32, 0, -.6, -.5), .060), FV=((.38, .35, -.4, 0), .070), TD=((.34, .2, -.4, .2), .050), L=((.72, 0, -.3, 0), .045), S=((.50, 1., 0, .3), .085), CH=((.52, .9, 0, .5), .085), K=((.28, .2, 0, 0), .055))
def tracos(x, dur):
    """Volume, chiado, abertura e anterioridade a cada 10 ms, normalizados pela própria voz (serve para qualquer voz)."""
    n, h = 512, SR // 100; T = int(dur * 100); x = np.concatenate([np.zeros(n // 2), x, np.zeros(T * h + n)]); S = np.abs(np.fft.rfft(np.stack([x[i * h:i * h + n] for i in range(T)]) * np.hanning(n), axis=1)) ** 2; f = np.fft.rfftfreq(n, 1 / SR); b = lambda lo, hi: 10 * np.log10(S[:, (f >= lo) & (f < hi)].sum(1) + 1e-7)
    e = b(90, 7800); e = np.clip((e - np.percentile(e, 94) + 34) / 34, 0, 1.1); b1, b2, b3, b4 = b(90, 480), b(520, 1150), b(1550, 2900), b(3800, 7800); v = e > .55; z = lambda y: np.clip((y - np.median(y[v])) / (np.std(y[v]) + 1e-6), -1.8, 1.8) * .8; chi = np.clip((b4 - np.maximum(b1, b2) + 12) / 18, 0, 1)
    return np.stack([e, chi, z(b2 - b1), z(b3 - b2)], 1)
def alinha(pals, x, dur):
    """Alinhamento forçado simples: percorre os fones em ordem e escolhe os cortes que melhor batem com o som. O tempo do transcritor é só uma dica fraca."""
    tr = tracos(x, dur); T = len(tr); seq = [("|", False, 0, -1)]
    for k, (w, a, b) in enumerate(pals): seq += [(f, v, fo, k) for f, v, fo in fones(w)] + [("|", False, 0, -1)]
    prev = []
    for k, (w, a, b) in enumerate(pals): m = sum(1 for q in seq if q[3] == k); prev += [a + (b - a) * (j + .5) / m for j in range(m)]
    inf = 1e9; D = np.full((len(seq) + 1, T + 1), inf); V = np.zeros((len(seq) + 1, T + 1), int); D[0, 0] = 0; tt = np.arange(T + 1) / 100; ip = 0
    for i, (f, v, fo, k) in enumerate(seq):
        if f == "|": c = np.cumsum(np.r_[0, 3.2 * (tr[:, 0] - .05).clip(0) ** 2 + .9 * (tr[:, 0] > .45) - .010]); dmin, dmax = 0, 260; dic = None
        else:
            al, d0 = AC[f]; al = (al[0] * (.72 if v and fo < .7 else 1), *al[1:]); p = (2.2, 1.6, .45, .40) if v else (2.0, 1.5, .10, .08); c = np.cumsum(np.r_[0, sum(p[j] * (tr[:, j] - al[j]) ** 2 for j in range(4))]); dmin, dmax = (4 if v and fo > .8 else 2), 34 if v and fo > .8 else 24 if v or f in ("S", "CH") else 13; dic = prev[ip]; ip += 1
        for d in range(dmin, dmax):
            if d > T: break
            cu = D[i, :T + 1 - d] + c[d:] - c[:T + 1 - d] if d else D[i].copy()
            if f != "|": cu = cu + .55 * np.log(d / 100 / (d0 * (1.15 if fo > .8 else .8))) ** 2 + 2.2 * ((tt[:T + 1 - d] + d / 200 - dic) / .22) ** 2
            elif 0 < d < 5: cu = cu + .25
            alvo = D[i + 1, d:]; m = cu < alvo; alvo[m] = cu[m]; V[i + 1, d:][m] = d
    j = int(np.argmin(D[-1] + (T - np.arange(T + 1)) * 0)); seg = []
    for i in range(len(seq), 0, -1): d = V[i, j]; seg.append((seq[i - 1], (j - d) / 100, j / 100)); j -= d
    seg.reverse(); novos = [[w, min(a for q, a, b in seg if q[3] == k), max(b for q, a, b in seg if q[3] == k)] for k, (w, _, _) in enumerate(pals)]; return seg, novos
def curvas(audio, pals, dur, adianta=.030):
    """Curvas da boca a 200 Hz no tempo do áudio: MA MB IN RD TE TG; energia 0..1; tempos de palavra corrigidos pelo som."""
    x = le(audio); e = energia(x, dur); seg, novos = alinha(pals, x, dur); es = gaussian_filter1d(e, 2); X = np.array(F["X"], float); T, A, pts = [-.5], [X], []
    def poe(t, v): T.append(max(t, T[-1] + .004)); A.append(v)
    for (f, v, fo, k), a, b in seg:
        if f == "|":
            if b - a > .17: poe(a + .09, X); poe(b - .10, X)
            continue
        d = b - a; c = (a + b) / 2; pts.append((c, f, fo))
        if v: am = np.clip(1.06 + es[min(int(c * HZ), len(es) - 1)] / 42, .55, 1.12) * fo * np.clip(.62 + d * 4.6, .7, 1.08); w = np.array(F[f]) * np.array([am, am, 1, 1, 1, 1]); h = max(0., d * .5 - .035); poe(c - h, w); poe(c + h, w)
        elif f == "PB": poe(c - d * .22, np.array(F[f], float)); poe(c + d * .22, np.array(F[f], float))
        else: poe(c, np.array(F[f]) * np.array([fo, fo, 1, 1, 1, 1]))
    poe(T[-1] + .13, X); poe(dur + 1, X); T = np.array(T); A = np.array(A); g = np.arange(int(dur * HZ)) / HZ + adianta; k = np.clip(np.searchsorted(T, g, "right") - 1, 0, len(T) - 2); u = np.clip((g - T[k]) / np.maximum(T[k + 1] - T[k], 1e-4), 0, 1); u = u * u * (3 - 2 * u); Y = A[k] + (A[k + 1] - A[k]) * u[:, None]
    sua = np.stack([gaussian_filter1d(Y[:, c], 3.4 if c < 2 else 7) for c in range(6)], 1); pb = np.array([t for t, f, _ in pts if f == "PB"] or [-9.]); fe = np.exp(-np.min(np.abs(g[:, None] - pb[None]), 1) ** 2 / (2 * .021 ** 2)); sua[:, :2] = np.maximum(sua[:, :2] * (1 - fe)[:, None], 0)
    return dict(MA=sua[:, 0], MB=sua[:, 1], IN=sua[:, 2], RD=sua[:, 3], TE=sua[:, 4], TG=sua[:, 5], en=gaussian_filter1d(np.clip(1 + e / 30, 0, 1), 5), palavras=novos, seg=seg, pts=pts)
def transcreve(audio, texto):
    """Tempos por palavra do texto certo (lista de palavras), a partir do que o transcritor ouviu."""
    from faster_whisper import WhisperModel
    import difflib
    x = le(audio); s, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(x, language="pt", word_timestamps=True, beam_size=5, condition_on_previous_text=False); ou = [(re.sub(r"\W", "", w.word.lower()), w.start, w.end) for a in s for w in a.words]; al = [re.sub(r"\W", "", w.lower()) for w in texto]; T = [None] * len(al)
    for a, b, n in difflib.SequenceMatcher(None, al, [o[0] for o in ou], autojunk=False).get_matching_blocks():
        for k in range(n): T[a + k] = ou[b + k][1:]
    fim = len(x) / SR; i = 0
    while i < len(T):                                       # palavra não reconhecida: divide o vão entre as vizinhas
        if T[i] is None:
            j = i
            while j < len(T) and T[j] is None: j += 1
            a = T[i - 1][1] if i else 0.; b = T[j][0] if j < len(T) else fim; b = max(b, a + .05 * (j - i))
            for k in range(i, j): T[k] = (a + (b - a) * (k - i) / (j - i), a + (b - a) * (k - i + 1) / (j - i))
            i = j
        else: i += 1
    return [[w, float(a), float(b)] for w, (a, b) in zip(texto, T)]
