#!/usr/bin/env python3
"""Som do Raiz (versão suave): batida de rua discreta a 84 BPM, baixo redondo e teclado quente, tudo sintetizado do zero.
Na contagem a batida sai e ficam tique, coração e tensão; na resposta certa, um acorde limpo."""
import sys, os
sys.dont_write_bytecode = True
from episodio import *
from scipy.ndimage import uniform_filter1d
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilos_mm")); import som, soundfile as sf
SR = som.SR; BPM = 84; B = 60 / BPM
def t_(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def baixo(m, d): t = t_(d); f = hz(m); return (np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t) * np.exp(-t * 5)) * np.minimum(1, t / .012) * np.exp(-t * 1.5) * np.clip((d - t) / .08, 0, 1) * .7
def bumbo(): t = t_(.32); return np.sin(2 * np.pi * np.cumsum(47 + 70 * np.exp(-t * 42)) / SR) * np.exp(-t * 12) * np.minimum(1, t / .003) * .9
def aro(s=0): t = t_(.14); r = np.random.default_rng(s); return (som.bp(r.standard_normal(len(t)), 1100, 3800) * np.exp(-t * 48) * .35 + np.sin(2 * np.pi * 420 * t) * np.exp(-t * 70) * .22)
def chimbal(s=0): t = t_(.07); return som.hp(np.random.default_rng(s).standard_normal(len(t)), 7500) * np.exp(-t * 75) * .07
def tecla(m, d, v=1.0): t = t_(d); f = hz(m); return np.sin(2 * np.pi * f * t + .9 * np.exp(-t * 4) * np.sin(2 * np.pi * f * t * 2)) * np.minimum(1, t / .008) * np.exp(-t * 1.9) * np.clip((d - t) / .2, 0, 1) * (1 + .12 * np.sin(2 * np.pi * 4.6 * t)) * .22 * v
def tique(alto=False): t = t_(.09); f = 1180 if alto else 880; return np.sin(2 * np.pi * f * t) * np.exp(-t * 62) * np.minimum(1, t / .002) * .5
def coracao(): t = t_(.34); return np.sin(2 * np.pi * np.cumsum(46 + 34 * np.exp(-t * 34)) / SR) * np.exp(-t * 12) * np.minimum(1, t / .006) * .9
def certo(): x = np.zeros(int(1.9 * SR)); [som.por(x, tecla(m, 1.7, 1.2), a) for a, m in ((0, 65), (.055, 69), (.11, 72), (.165, 76))]; return x
def ar(d=.7): t = t_(d); return som.lp(np.random.default_rng(4).standard_normal(len(t)), 1400) * np.sin(np.pi * t / d) ** 2 * .10
def tensao(d, j): t = t_(d); u = t / d; f = 110 * (1 + .03 * u); return (som.lp(sum(2 * ((f * k * t) % 1) - 1 for k in (1, 1.004, 1.498)), 420) * .10 + np.sin(2 * np.pi * 55 * t) * .16) * u ** 1.6 * np.clip((d - t) / .06, 0, 1) * (1 + .12 * j)

def faz(saida):
    n = int(DUR * SR); tt = np.arange(n) / SR; bat, har, fx = np.zeros(n), np.zeros(n), np.zeros(n); RESP = (FA[2], FA[4], FA[6], FA[8], FA[10]); pausa = lambda t: any(p["t0"] - .05 <= t < f["t0"] - .02 for p, f in zip(PA, RESP))
    AC = ((38, (53, 57, 60, 64)), (34, (53, 57, 58, 62)), (41, (53, 57, 60, 65)), (36, (52, 55, 58, 64))); i = 0       # Dm9, Bb7M, F, C7
    while i * B < DUR:
        t = i * B; c = (i // 4) % 4; k = i % 4; b_, ac = AC[c]; q5 = SEQ[9][1] <= t < RESP[4]["t0"]; pz = pausa(t)
        if k == 0: som.por(har, som._pad(ac[:3], 4 * B + .4, 420 if pz or q5 else 700, np.random.default_rng(i)), t, .55)
        if not pz:
            if not q5 and k in (0, 2): [som.por(har, tecla(m, 1.6, .8 if k == 0 else .5), t + (.5 * B if k == 2 else 0) + .012 * j) for j, m in enumerate(ac)]
            if k == 0: som.por(bat, baixo(b_, 1.1), t); som.por(bat, bumbo(), t, .8)
            if k == 1: som.por(bat, baixo(b_, .45), t + B * .5, .6); som.por(bat, bumbo(), t + B * .5, .5)
            if k == 2 and c % 2: som.por(bat, baixo(b_ + 7, .5), t + B * .75, .5)
            if k in (1, 3): som.por(bat, aro(i), t, .8 if not q5 else .45)
            if not q5: [som.por(bat, chimbal(i + j), t + h * B, g) for j, (h, g) in enumerate(((0, .7), (.56, 1)))]
        i += 1
    p = lambda x, t, db: som.por(fx, x, max(0, t), 10 ** (db / 20)); p(certo(), w(0, 2), -13)
    for _, a in SEQ[1:]: p(ar(), a - .1, -7)                                   # a luz respira na troca de cena
    for d in PASSOS.values():
        for k, (a, du, _) in d.items():
            if k in ("op0", "op1", "op2", "edicao", "placa", "carimbo", "comente", "carta"): p(bumbo(), a + du * .35, -16)
    for j, (pa, f) in enumerate(zip(PA, RESP)):
        u = (pa["t1"] - pa["t0"]) / 5; p(tensao(pa["t1"] - pa["t0"], j), pa["t0"], 3)
        for k in range(5): t = pa["t0"] + u * k; p(tique(k == 4), t, -4 + k); p(coracao(), t, -2); p(coracao(), t + .26, -7)
        p(certo(), f["t0"] - .02, -4 if j < 4 else -3); p(bumbo(), f["t0"] - .02, -4)
    for dt in (.45, .85, 1.5): p(som.buzina(), SEQ[8][1] + dt, -24)            # buzinaço lá longe
    p(coracao(), w(9, 1) - .04, -2); p(certo(), w(11, 14), -9); p(certo(), w(14, 4), -10); p(tique(), LOJAS[0], -15); p(tique(True), LOJAS[1], -15)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{PECAS}/voz/R1-10-G1.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout; v = np.frombuffer(r, F32).astype(float); v = np.pad(v, (0, max(0, n - len(v))))[:n]; a = f"{TMP}/v.wav"; sf.write(a, v * .5, SR, subtype="FLOAT"); v *= 10 ** ((-15 - som._lufs(a) - 6.02) / 20)
    e = np.sqrt(np.maximum(uniform_filter1d(v ** 2, int(.18 * SR)), 0)); fala = np.clip(e / .05, 0, 1); duck = 1 - .62 * uniform_filter1d(fala, int(.12 * SR)); fim = np.clip((DUR - tt) / .9, 0, 1)
    m = (som.hp(bat, 32) * .42 + har * .30) * duck * fim * .62; fx = fx * (1 - .35 * fala) * fim; L = v + m + fx * .62; R_ = v + m + np.roll(fx, 220) * .62; bruto = f"{TMP}/bruto.wav"; sf.write(bruto, np.stack([L, R_], 1) * .5, SR, subtype="FLOAT"); g = -14 - som._lufs(bruto)
    for _ in range(4):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bruto, "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=70:level=false,aresample={SR}", saida], check=True); x = -14 - som._lufs(saida)
        if abs(x) < .1: break
        g += x
    voz_x_fundo = 20 * np.log10(np.sqrt((v[fala > .9] ** 2).mean()) / np.sqrt(((m + fx * .62)[fala > .9] ** 2).mean())); print("voz acima do fundo:", round(voz_x_fundo, 1), "dB"); return saida

if __name__ == "__main__":
    wav = faz(f"{TMP}/audio.wav"); print(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
