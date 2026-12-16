"""Trilha original do quadro do mascote (sintetizada aqui, sem sample e sem direito autoral de terceiros).
Groove hip-hop folgado, 90 BPM, Dm7–G7–Cmaj7–Am7, com cara de garagem. A batida entra no 1º segundo; respiro
quando o app aparece; batida volta forte no bordão; fecho com acorde aberto.
Uso: python -X utf8 trilha_mascote.py <dur> <saida.wav> [app_ini] [bordao_ini]
     python -X utf8 trilha_mascote.py --mixa <som_sem_musica.wav> <trilha.wav> <saida.wav>"""
import sys, os, subprocess, json
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "corretores"))
import trilha as T
SR = T.SR; BPM = 90; BEAT = 60 / BPM; BAR = 4 * BEAT
ACORDES = [[62, 65, 69, 72], [55, 59, 62, 65], [60, 64, 67, 71], [57, 60, 64, 67]]
RAIZ = [38, 43, 36, 45]
rng = np.random.default_rng(11)
def rhodes(notas, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notas:
        f = T.hz(m); x += (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6)) * (1 + .05 * np.sin(2 * np.pi * 5 * t))
    return T.lp(x / len(notas), 2600) * T.env(n, .01, 1.4, .35, .2) * .30
def snare():
    n = int(.25 * SR); t = np.arange(n) / SR
    return (T.bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t * 22) * .30 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .25)
def gerar(dur, saida, app=(18.0, 19.8), bordao=24.6):
    n = int(dur * SR); b = np.zeros(n); bat = np.zeros(n)
    def por(buf, x, t):
        i = int(t * SR)
        if i >= n or i < 0: return
        j = min(n, i + len(x)); buf[i:j] += x[:j - i]
    K, S = T.kick(), snare(); nb = int(dur / BAR) + 1
    for c in range(nb):
        t0 = c * BAR; k = c % 4
        por(b, rhodes(ACORDES[k], BAR + .3), t0); por(b, rhodes(ACORDES[k], .5) * .5, t0 + 2.5 * BEAT)
        for s, (dt, du) in enumerate(((0, 1.5), (1.5 * BEAT, .5), (2.5 * BEAT, 1.0), (3.5 * BEAT, .4))): por(b, T.baixo(RAIZ[k] + (12 if s == 3 else 0), du * BEAT) * .9, t0 + dt)
        for bt in range(4):
            tb = t0 + bt * BEAT; sw = .09 * BEAT
            if bt in (0,) or (bt == 2 and c % 2): por(bat, K, tb)
            if bt == 2 and c % 2 == 0: por(bat, K * .7, tb + .5 * BEAT + sw)
            if bt in (1, 3): por(bat, S, tb)
            por(bat, T.hat() * .8, tb); por(bat, T.hat() * .45, tb + .5 * BEAT + sw)
    t = np.arange(n) / SR
    g = np.ones(n); g[(t >= app[0]) & (t < app[1])] = .15                                  # respiro quando o app aparece
    g = np.convolve(g, np.ones(int(.12 * SR)) / int(.12 * SR), "same")
    y = b * (.75 + .25 * (t > 1.0)) + bat * g
    if bordao: por(y, T.impacto() * .6, bordao)
    f = int(1.2 * SR); y[-f:] *= np.linspace(1, 0, f) ** 1.5
    sf.write(saida, (y / np.max(np.abs(y)) * .8).astype(np.float32), SR)
def mixa(som, trilha, saida, alvo=-14.0, musica_db=-3.0):
    """Música bem baixa e abaixando sozinha quando a voz fala (sidechain), mix final em -14 LUFS."""
    fc = (f"[1:a]volume={musica_db}dB,aformat=channel_layouts=stereo[m];[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc];"
          f"[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[v][md]amix=inputs=2:normalize=0:duration=first[mx]")
    o = subprocess.run(["ffmpeg", "-hide_banner", "-y", "-i", som, "-i", trilha, "-filter_complex", fc + f";[mx]loudnorm=I={alvo}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True, encoding="utf8", errors="replace").stderr
    j = json.loads(o[o.rindex("{"):o.rindex("}") + 1])
    ln = f"loudnorm=I={alvo}:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", som, "-i", trilha, "-filter_complex", fc + f";[mx]{ln},alimiter=limit=0.84:level=false,aresample=48000[o]", "-map", "[o]", saida], check=True)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--mixa": mixa(*a[1:4])
    else: gerar(float(a[0]), a[1], (float(a[2]), float(a[2]) + 1.8) if len(a) > 2 else (18.0, 19.8), float(a[3]) if len(a) > 3 else 24.6)
