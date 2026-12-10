#!/usr/bin/env python3
"""Som do lote ESTILOS-MM-Leo: efeitos sutis + trilha ORIGINAL sintetizada (sem sample de terceiros), variada por peça,
e mixagem com a narração (a trilha abaixa quando a voz entra). Baseado no trilha.py aprovado no K6.

trilha(dur, estilo=..., secoes=...) -> array mono 48 kHz
mixar(saida, dur, voz=None, trilha=None, sfx=[(t, nome, dB)], alvo=-14) -> wav estéreo 48 kHz
"""
import subprocess, re, os, tempfile
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def env(n, a, d, s=0.0, r=0.05):
    t = np.arange(n) / SR; e = np.where(t < a, t / max(a, 1e-4), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rel = min(n, int(r * SR)); e[-rel:] *= np.linspace(1, 0, rel); return e
def por(buf, x, t, g=1.0):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    e = min(len(buf), i + len(x)) - i
    if e > 0: buf[i:i + e] += x[:e] * g

# ---------- efeitos ----------
def pop():
    t = np.arange(int(0.09 * SR)) / SR; f = 900 * np.exp(-t * 18) + 280
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38) * 0.5
def clique():
    t = np.arange(int(0.035 * SR)) / SR; return (np.sin(2 * np.pi * 2400 * t) + 0.5 * np.sin(2 * np.pi * 4100 * t)) * np.exp(-t * 160) * 0.35
def whoosh(dur=0.32, sobe=True, seed=3):
    n = int(dur * SR); x = np.random.default_rng(seed).standard_normal(n); out = np.zeros(n); blocos = 48; passo = max(1, n // blocos)
    for i in range(0, n, passo):
        k = i / n; fc = (300 + 2400 * k) if sobe else (2700 - 2300 * k); j = min(n, i + passo)
        out[i:j] = bp(x[i:j], fc * 0.7, fc * 1.4)
    out /= np.abs(out).max() + 1e-9; return out * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.5
def bip(f=1320, dur=0.11):
    t = np.arange(int(dur * SR)) / SR; return np.sin(2 * np.pi * f * t) * env(len(t), 0.004, 0.2, 0.7, 0.03) * 0.3
def alerta():
    x = np.zeros(int(0.42 * SR)); por(x, bip(880, 0.13), 0.0); por(x, bip(880, 0.13), 0.2); return x
def grave():
    n = int(1.2 * SR); t = np.arange(n) / SR; f = 38 + 60 * np.exp(-t * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6); return np.tanh(1.3 * x) * 0.8
def notificacao():
    x = np.zeros(int(0.5 * SR)); t = np.arange(int(0.3 * SR)) / SR
    for i, m in enumerate((84, 88)): por(x, np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 11) * 0.28, i * 0.11)
    return x
def acerto():
    x = np.zeros(int(0.9 * SR)); t = np.arange(int(0.5 * SR)) / SR
    for i, m in enumerate((72, 76, 79, 84)): por(x, (np.sin(2 * np.pi * hz(m) * t) + 0.3 * np.sin(4 * np.pi * hz(m) * t)) * np.exp(-t * 7) * 0.22, i * 0.07)
    return x
def buzina():
    n = int(0.55 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f in (233, 311): x += 2 * ((f * t) % 1) - 1
    return lp(x, 2600) * env(n, 0.01, 2, 0.9, 0.08) * 0.22
def risco(dur=0.35, seed=5):
    """lápis/caneta riscando o papel."""
    n = int(dur * SR); x = bp(np.random.default_rng(seed).standard_normal(n), 1800, 6500)
    m = 0.6 + 0.4 * np.sin(2 * np.pi * 23 * np.arange(n) / SR); return x * m * np.sin(np.linspace(0, np.pi, n)) ** 0.6 * 0.16
def pagina():
    n = int(0.3 * SR); x = hp(np.random.default_rng(9).standard_normal(n), 2500); return x * np.sin(np.linspace(0, np.pi, n)) ** 3 * 0.2
def palmas(dur=1.4, seed=11):
    rng = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n)
    for _ in range(90):
        c = bp(rng.standard_normal(int(0.03 * SR)), 900, 3800) * np.exp(-np.arange(int(0.03 * SR)) / SR * 90); por(x, c, rng.uniform(0, dur - 0.05), rng.uniform(0.2, 0.6))
    return x * np.sin(np.linspace(0, np.pi, n)) ** 0.7 * 0.5
def soco():
    """impacto de HQ (POW)."""
    n = int(0.3 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(70 + 140 * np.exp(-t * 30)) / SR) * np.exp(-t * 12) + 0.4 * lp(np.random.default_rng(2).standard_normal(n), 1800) * np.exp(-t * 40)) * 0.7
def tique():
    t = np.arange(int(0.05 * SR)) / SR; return np.sin(2 * np.pi * 1000 * t) * np.exp(-t * 90) * 0.4
def subida(dur):
    n = int(dur * SR); t = np.arange(n) / SR; rng = np.random.default_rng(4); out = np.zeros(n); passo = max(1, n // 64)
    fc = 400 * (9000 / 400) ** (t / dur)
    for i in range(0, n, passo):
        j = min(n, i + passo); out[i:j] = bp(rng.standard_normal(j - i), max(200, fc[i] * 0.7), min(20000, fc[i] * 1.3))
    return out * (t / dur) ** 2 * 0.35

SFX = dict(pop=pop, clique=clique, whoosh=whoosh, whoosh_desce=lambda: whoosh(sobe=False), bip=bip, alerta=alerta, grave=grave,
           notificacao=notificacao, acerto=acerto, buzina=buzina, risco=risco, pagina=pagina, palmas=palmas, soco=soco, tique=tique)

# ---------- trilha original, variada por peça ----------
ESTILOS = {
    # nome: (bpm, acordes (midi), raízes, timbre do arpejo, batida)
    "k6":        (100, [[57, 60, 64], [53, 57, 60], [48, 52, 55, 60], [55, 59, 62]], [45, 41, 48, 43], "pluck", "pop"),
    "premium":   (84,  [[50, 57, 62, 65], [46, 53, 58, 62], [53, 57, 60, 65], [48, 55, 60, 64]], [38, 34, 41, 36], "sino", "leve"),
    "cartoon":   (116, [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]], [48, 45, 41, 43], "marimba", "pulo"),
    "suspense":  (96,  [[52, 55, 59], [48, 52, 55], [45, 48, 52], [47, 50, 54, 57]], [40, 36, 33, 35], "pluck", "pop"),
    "auditorio": (124, [[55, 59, 62], [57, 60, 64], [60, 64, 67], [62, 66, 69]], [43, 45, 48, 50], "metal", "show"),
    "caderno":   (92,  [[57, 60, 64], [55, 59, 62], [53, 57, 60], [55, 59, 62]], [45, 43, 41, 43], "violao", "leve"),
    "hq":        (108, [[52, 56, 59], [57, 61, 64], [50, 54, 57], [59, 63, 66]], [40, 45, 38, 47], "baixo", "funk"),
}
def _kick():
    n = int(0.45 * SR); t = np.arange(n) / SR; f = 45 + 110 * np.exp(-t * 28)
    return np.tanh(1.6 * (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5))) * 0.95
def _clap(rng):
    n = int(0.3 * SR); x = bp(rng.standard_normal(n), 900, 4000); e = np.zeros(n)
    for o in (0, 0.011, 0.022): i = int(o * SR); e[i:] += np.exp(-np.arange(n - i) / SR * 38)
    return x * e * 0.35
def _hat(rng, aberto=False):
    n = int((0.22 if aberto else 0.06) * SR); return hp(rng.standard_normal(n), 7000, 4) * np.exp(-np.arange(n) / SR * (14 if aberto else 70)) * 0.16
def _nota(m, timbre, dur=0.4):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    if timbre == "sino": x = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 6)) * np.exp(-t * 4.5) * 0.2
    elif timbre == "marimba": x = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30)) * np.exp(-t * 11) * 0.28
    elif timbre == "metal": x = lp(2 * ((f * t) % 1) - 1, 3200) * env(n, 0.012, 0.3, 0.5, 0.05) * 0.17
    elif timbre == "violao": x = lp(2 * ((f * t) % 1) - 1 + 0.5 * np.sin(2 * np.pi * f * t), 2600) * np.exp(-t * 6.5) * 0.22
    elif timbre == "baixo": x = np.tanh(2 * np.sin(2 * np.pi * f * t)) * np.exp(-t * 8) * 0.2
    else: x = lp(2 * np.abs(2 * ((f * t) % 1) - 1) - 1, 3500) * np.exp(-t * 9) * 0.22
    return x
def _pad(notas, dur, brilho, rng):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notas:
        for dt in (-0.12, 0.0, 0.11): x += 2 * ((hz(m) * 2 ** (dt / 12) * t + rng.uniform(0, 1)) % 1) - 1
    return lp(x / (len(notas) * 3), brilho) * env(n, 0.35, 9, 1.0, 0.3) * 0.32
def _baixo(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    return np.tanh(1.4 * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t))) * env(n, 0.005, 0.25, 0.55, 0.04) * 0.42

def bpm(estilo): return ESTILOS[estilo][0]
def tempo_forte(estilo, t):
    """Arredonda t para a batida mais próxima (cortes no compasso)."""
    b = 60 / bpm(estilo); return round(t / b) * b

def trilha(dur, estilo="k6", calmo=(), sem_batida=(), impactos=(), subidas=(), seed=7):
    """calmo / sem_batida = listas de (t0, t1); impactos = tempos de grave; subidas = (t0, t1) de riser antes do impacto."""
    b_pm, acordes, raiz, timbre, batida = ESTILOS[estilo]; BEAT = 60 / b_pm; BAR = 4 * BEAT; rng = np.random.default_rng(seed)
    n = int(dur * SR); dr = np.zeros(n); bs = np.zeros(n); pd = np.zeros(n); pl = np.zeros(n); fx = np.zeros(n)
    dentro = lambda t, faixas: any(a <= t < b for a, b in faixas)
    for i in range(int(np.ceil(dur / BAR))):
        t0 = i * BAR; c = i % 4; cal = dentro(t0, calmo)
        por(pd, _pad(acordes[c], BAR + 0.3, 1100 if cal else 2100, rng), t0, 0.8 if cal else 1.0)
        passos = 8 if batida != "leve" else 4
        for k in range(passos):
            m = acordes[c][k % len(acordes[c])] + (12 if k in (3, 7) else 0)
            if not cal or k % 2 == 0: por(pl, _nota(m, timbre), t0 + k * BAR / passos)
        for k in range(4):
            tk = t0 + k * BEAT
            if dentro(tk, sem_batida): continue
            if batida == "leve":
                if k in (0, 2): por(dr, _kick(), tk, 0.6)
                por(dr, _hat(rng), tk + BEAT / 2, 0.7)
            elif batida == "pulo":
                if k in (0, 2): por(dr, _kick(), tk, 0.8)
                if k in (1, 3): por(dr, _clap(rng), tk, 0.7)
                por(dr, _hat(rng), tk + BEAT / 2); por(dr, _hat(rng), tk + BEAT * 0.75, 0.5)
            elif batida == "show":
                por(dr, _kick(), tk, 0.85)
                if k in (1, 3): por(dr, _clap(rng), tk)
                por(dr, _hat(rng, True), tk + BEAT / 2, 0.6)
            elif batida == "funk":
                if k in (0, 2): por(dr, _kick(), tk)
                if k == 1: por(dr, _kick(), tk + BEAT * 0.75, 0.7)
                if k in (1, 3): por(dr, _clap(rng), tk, 0.8)
                por(dr, _hat(rng), tk); por(dr, _hat(rng), tk + BEAT / 2)
            else:
                if k in (0, 2): por(dr, _kick(), tk)
                if k in (1, 3): por(dr, _clap(rng), tk, 0.8)
                por(dr, _hat(rng), tk + BEAT / 2)
            if not cal: por(bs, _baixo(raiz[c] + (12 if k == 3 else 0), BEAT * 0.9), tk)
            elif k in (0, 2): por(bs, _baixo(raiz[c], BEAT * 1.8), tk)
    for a, b_ in subidas: por(fx, subida(b_ - a), a)
    for t in impactos: por(fx, grave(), t)
    mix = dr * 0.85 + bs * 0.9 + pd * 0.8 + pl * 0.7 + fx * 0.8
    fo = int(1.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo); fi = int(0.05 * SR); mix[:fi] *= np.linspace(0, 1, fi)
    return np.tanh(mix * 1.1) / np.tanh(1.1)

def _lufs(arq):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", arq, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); return float(m[-1])

def mixar(saida, dur, voz=None, trilha_=None, sfx=(), alvo=-14.0, trilha_db=-17.0, trilha_sem_voz_db=-3.0):
    """Voz como veio (só ganho); a trilha abaixa enquanto a voz fala (ducking suave); efeitos por cima; limiter; -14 LUFS."""
    n = int(dur * SR); tmp = tempfile.mkdtemp(); v = np.zeros(n)
    if voz:
        w = os.path.join(tmp, "v.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voz, "-ac", "1", "-ar", str(SR), w], check=True)
        x, _ = sf.read(w); g = 10 ** ((alvo + 1.0 - _lufs(w)) / 20); x = x * g; v[:min(n, len(x))] = x[:n]
    m = np.zeros(n)
    if trilha_ is not None:
        t = np.zeros(n); t[:min(n, len(trilha_))] = trilha_[:n]
        if voz:
            e = np.sqrt(np.maximum(lp(v ** 2, 6), 0)); e = e / (e.max() + 1e-9); duck = 1 - np.clip(e * 6, 0, 1) * 0.5
            m = t * duck * 10 ** (trilha_db / 20) * 2.2
        else:
            m = t * 10 ** (trilha_sem_voz_db / 20)
    fx = np.zeros(n)
    for t0, nome, db in sfx: por(fx, SFX[nome]() if isinstance(nome, str) else nome, t0, 10 ** (db / 20))
    mix = v + m + fx
    st = np.stack([mix, mix], 1); bruto = os.path.join(tmp, "m.wav"); sf.write(bruto, st, SR)
    g = alvo - _lufs(bruto)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bruto, "-af", f"volume={g:.2f}dB,alimiter=limit=0.79:level=false", "-ar", str(SR), saida], check=True)
    return saida
