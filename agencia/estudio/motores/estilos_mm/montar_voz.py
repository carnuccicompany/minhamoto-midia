#!/usr/bin/env python3
"""Monta a voz de um episódio novo: escolhe entre as versões do Eleven, alinha palavra por palavra e abre os espaços.

    python -X utf8 montar_voz.py ouvir quiz 2 a.mp3 b.mp3     -> transcreve cada versão e aponta o que saiu diferente do roteiro
    python -X utf8 montar_voz.py quiz 2 a.mp3                 -> pecas/ESTILOS-MM-Leo/voz/R1-5-02-G1.mp3 + .json (contagem 5 s com a voz aprovada do Quiz 01)
    python -X utf8 montar_voz.py ronco 2 a.mp3                -> .../voz/R1-9-02-G1.mp3 + .json e os 5 roncos em .../roncos/
"""
import sys, os, json, re, difflib, subprocess, numpy as np
import voz, alinhar, episodios as E
SR = 44100; RONC = "C:/Users/repal/estudio-mm/_tmp/roncos"; G = 7.2
# sons em que a queda de volume É a resposta (moto que apaga): não nivelar
SEM_NIVELAR = {"450034": 99.0}

def corta_ronco(sid, ss, saida, g=7.2, faixa=9.0):
    """10 s do som real a partir de ss. Só mexe no volume: se variar mais que 'faixa' dB nos 7,2 s que tocam, sobe as partes baixas (moto passando ao longe some no celular)."""
    sr = 44100; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", "10.0", "-i", f"{RONC}/{sid}.mp3", "-af", "highpass=f=45", "-ar", str(sr), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    h = sr // 10; n = len(x) // h; db = np.array([20 * np.log10(np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2)) + 1e-6) for i in range(n)]); db = np.convolve(np.pad(db, 3, "edge"), np.hanning(9)[1:-1] / np.hanning(9).sum(), "valid")
    u = db[:int(g * 10)]; topo, var = np.percentile(u, 95), np.percentile(u, 95) - u.min()
    if var > faixa: x = x * (10 ** (np.interp(np.arange(len(x)), (np.arange(n) + .5) * h, np.clip((topo - db) * (1 - faixa / var), 0, 34)) / 20))[:, None].astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=7,afade=t=in:d=0.06,apad=whole_dur=10", "-ar", str(sr), "-ac", "2", "-b:a", "192k", saida], input=x.tobytes(), check=True)


def le(f, *a): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def ouve(mp3):
    c = mp3 + ".w.json"
    if os.path.exists(c): return json.load(open(c, encoding="utf8"))
    w = [(a, float(b), float(c_)) for a, b, c_ in alinhar._whisper(mp3)]; json.dump(w, open(c, "w", encoding="utf8"), ensure_ascii=False); return w
def alinha(mp3, falas):
    ww = [x for x in ouve(mp3) if alinhar._norm(x[0])]; pal = [(w, k) for k, f in enumerate(falas) for w in f.split()]
    a = [alinhar._norm(w) for w, _ in pal]; b = [alinhar._norm(x[0]) for x in ww]; t0 = [None] * len(a); t1 = [None] * len(a); dif = []
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i1 - i0): t0[i0 + k], t1[i0 + k] = ww[j0 + k][1:]
            continue
        dif.append((" ".join(w for w, _ in pal[i0:i1]), "".join(x[0] for x in ww[j0:j1]).strip()))
        if i1 > i0:                                     # trecho ouvido diferente (número, sigla): reparte o tempo que o ouvido deu
            if j1 > j0: ini, fim = ww[j0][1], ww[j1 - 1][2]
            else: ini = ww[j0 - 1][2] if j0 else 0.0; fim = ww[j0][1] if j0 < len(ww) else ini + .3
            ps = [alinhar._peso(pal[k][0]) for k in range(i0, i1)]; ac = 0
            for k in range(i0, i1): t0[k] = ini + (fim - ini) * ac / sum(ps); ac += ps[k - i0]; t1[k] = ini + (fim - ini) * ac / sum(ps)
    P = [dict(w=w, t0=t0[i], t1=max(t1[i], t0[i] + .04), fala=k) for i, (w, k) in enumerate(pal)]
    return P, dif
def base(kind, ep):
    e = (E.QUIZ if kind == "quiz" else E.RONCO)[ep]; todas = [E.limpa(f) for f in e["falas"]]; return e, todas, [f for f in todas if f != E.CONTA]
def monta(kind, ep, mp3):
    e, todas, falas = base(kind, ep); P, dif = alinha(mp3, falas); x = le(mp3)
    rms = lambda a, b: float(np.sqrt((x[max(0, int(a * SR)):int(b * SR)] ** 2).mean() + 1e-12))
    lim = {k: [[p for p in P if p["fala"] == k][0], [p for p in P if p["fala"] == k][-1]] for k in range(len(falas))}
    def vale(k):                                        # meio do maior silêncio entre a fala k e a k+1
        a, b = lim[k][1]["t0"] + .08, lim[k + 1][0]["t1"] - .04; ts = np.arange(a, b, .01); q = np.array([rms(t - .02, t + .02) for t in ts]); m = q < max(q.min() * 2.5, .004)
        ini = best = None; n = 0
        for i, v in enumerate(np.r_[m, False]):
            if v and ini is None: ini = i
            if not v and ini is not None:
                if i - ini > n: n, best = i - ini, (ini, i)
                ini = None
        s0, s1 = ts[best[0]], ts[best[1] - 1]; lim[k][1]["t1"] = min(lim[k][1]["t1"], float(s0) + .02) if lim[k][1]["t1"] > s0 else float(s0); lim[k + 1][0]["t0"] = float(s1); return float(s0), float(s1)
    V = [vale(k) for k in range(len(falas) - 1)]; print("pausas:", [round(b - a, 2) for a, b in V])
    out, pal, n = [], [], 0
    def poe(y): nonlocal n; out.append(y); n += len(y)
    def corta(a, b): y = x[int(a * SR):int(b * SR)].copy(); f = int(.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y
    def fala(k, alvo, ini, fim):
        o = n / SR; [pal.append({**p, "t0": round(max(p["t0"], ini) - ini + o, 3), "t1": round(min(p["t1"], fim) - ini + o, 3), "fala": alvo}) for p in P if p["fala"] == k]; poe(corta(ini, fim))
    sil = lambda s: np.zeros(int(s * SR), np.float32); d = {}; dest = os.path.join(voz.VOZ, f"R1-{5 if kind == 'quiz' else 9}-{ep:02d}-G1")
    ini_f = lambda k: max(0, lim[0][0]["t0"] - .06) if k == 0 else V[k - 1][1] - .05; fim_f = lambda k: lim[k][1]["t1"] + .25 if k == len(falas) - 1 else V[k][0] + .10
    if kind == "quiz":
        m5 = os.path.join(voz.VOZ, "R1-5-G1"); y5 = le(m5 + ".mp3"); j5 = json.load(open(m5 + ".json", encoding="utf8")); cont = []; k = 0
        for i, f in enumerate(todas):
            if f == E.CONTA:
                c = j5["contagens"][len(cont)]; t = n / SR; seg = y5[int((c["t0"] + 1.6) * SR):int(c["t1"] * SR)].copy(); w5 = [p for p in j5["palavras"] if p["fala"] == c["fala"]]
                h = int(.03 * SR); seg[:h] *= np.linspace(0, 1, h); seg[-h:] *= np.linspace(1, 0, h)
                pal += [{**p, "t0": round(p["t0"] - c["t0"] + t, 3), "t1": round(p["t1"] - c["t0"] + t, 3), "fala": i} for p in w5]
                cont.append(dict(fala=i, t0=round(t, 3), t1=round(t + 5, 3), numeros=[round(t + q, 3) for q in range(5)], voz_a_partir_de=3)); poe(np.r_[sil(1.6), seg, sil(.1)]); continue
            fala(k, i, ini_f(k), fim_f(k)); poe(sil(.18 if i + 1 < len(todas) and todas[i + 1] == E.CONTA else .22 if i + 1 < len(todas) else .3)); k += 1
        d["contagens"] = cont
    else:
        R = []; os.makedirs(os.path.join(voz.PECAS, "roncos"), exist_ok=True)
        for k in range(len(falas)):
            fala(k, k, ini_f(k), fim_f(k))
            if 1 <= k <= 9 and k % 2:
                q = k // 2; sid, ss, autor, lic = e["SOM"][q]; t0 = round(n / SR, 3); poe(sil(G)); arq = f"roncos/{ep:02d}-{q + 1}-{sid}.mp3"
                corta_ronco(sid, ss, os.path.join(voz.PECAS, arq), G, SEM_NIVELAR.get(sid, 9.0))
                R.append(dict(n=q + 1, moto=e["NIVEIS"][q]["linha"] if ep in (2, 3) else e["NIVEIS"][q]["nome"], arquivo=arq, t0=t0, t1=round(t0 + G, 3), contagem_t0=round(t0 + 2.2, 3), contagem_de=5, fonte=f"https://freesound.org/s/{sid}/", inicio=ss, autor=autor, licenca=lic))
            else: poe(sil(.16 if k < len(falas) - 1 else .3))
        for q, r in enumerate(R): r["revela"] = next(p["t0"] for p in pal if p["fala"] == 2 + 2 * q)
        d["roncos"] = R
    fl = [dict(texto=f, t0=min(p["t0"] for p in pal if p["fala"] == i), t1=max(p["t1"] for p in pal if p["fala"] == i)) for i, f in enumerate(todas)]
    y = np.concatenate(out); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", dest + ".mp3"], input=y.astype(np.float32).tobytes(), check=True)
    json.dump(dict(palavras=pal, falas=fl, dur=round(len(y) / SR, 3), voz="Gabriel - Shorts & Reels", modelo="eleven_v4", alinhamento="whisper", **d), open(dest + ".json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print(dest, round(len(y) / SR, 2), "s"); [print(i, f["t0"], f["t1"], f["texto"][:60]) for i, f in enumerate(fl)]
if __name__ == "__main__":
    A = sys.argv[1:]
    if A[0] == "ouvir":
        _, _, falas = base(A[1], int(A[2]))
        for m in A[3:]: P, dif = alinha(m, falas); print("==", m, round(P[-1]["t1"], 1), "s"); [print("   ", q) for q in dif]
    else: monta(A[0], int(A[1]), A[2])
