#!/usr/bin/env python3
"""Som da cena: voz + ambiente de oficina bem baixo + efeitos discretos, tudo gerado em código."""
import subprocess, json, re
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
def fil(x, lo=None, hi=None, o=2):
    s = butter(o, [lo, hi], "band", fs=SR, output="sos") if lo and hi else butter(o, lo or hi, "high" if lo else "low", fs=SR, output="sos"); return sosfilt(s, x)
def monta(voz, saida, dur, t0, fx):
    """fx: [(nome, tempo no vídeo, ganho)] com nome em pop, recolhe, pano, vento, metal."""
    r = np.random.default_rng(3); n = int(dur * SR); t = np.arange(n) / SR; v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", voz, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); m = np.zeros(n); k = int(t0 * SR); a = v[:n - k]; m[k:k + len(a)] = a; m /= np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)) / .12
    amb = fil(r.standard_normal(n), 60, 420) * .010 + fil(r.standard_normal(n), 900, 3200) * .0012 + np.sin(2 * np.pi * 120 * t) * .0008; amb *= 1 + .25 * np.sin(2 * np.pi * t / 5.3); e = np.zeros(n)
    def soma(x, q, g):
        i = int(q * SR); j = min(n, i + len(x))
        if 0 <= i < j: e[i:j] += x[:j - i] * g
    for nome, q, g in fx:
        u = np.arange(int(.7 * SR)) / SR
        if nome == "pop": x = np.sin(2 * np.pi * (170 * u + 90 * (1 - np.exp(-u * 22)) / 22 * 2)) * np.exp(-u * 24) * (1 - np.exp(-u * 500)) * .10 + fil(r.standard_normal(len(u)), 700, 2600) * np.exp(-((u - .05) / .05) ** 2) * .015
        elif nome == "recolhe": x = fil(r.standard_normal(len(u)), 500, 2200) * np.exp(-((u - .10) / .06) ** 2) * .028 + np.sin(2 * np.pi * 110 * u) * np.exp(-np.maximum(u - .2, 0) * 40) * (u > .2) * .05
        elif nome == "vento": x = fil(r.standard_normal(len(u)), 250, 3800) * np.exp(-((u - .16) / .09) ** 2) * .045 * (1 + .5 * np.sin(2 * np.pi * 7 * u))
        elif nome == "pano": x = fil(r.standard_normal(len(u)), 900, 5200) * np.exp(-((u - .13) / .07) ** 2) * .016
        else: x = sum(np.sin(2 * np.pi * f * u) * np.exp(-u * d) for f, d in ((2130, 13), (3390, 18), (5210, 26))) * (1 - np.exp(-u * 900)) * .0045
        soma(x, q, g)
    y = m + amb + e; fa = int(.12 * SR); y[:fa] *= np.linspace(0, 1, fa); y[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR)); cmd = ["ffmpeg", "-hide_banner", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]; b = y.astype(np.float32).tobytes(); base = "loudnorm=I=-14:TP=-2:LRA=11"
    o = subprocess.run(cmd + ["-af", "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120," + base + ":print_format=json", "-f", "null", "-"], input=b, capture_output=True).stderr.decode("utf8", "replace"); j = json.loads(o[o.rindex("{"):o.rindex("}") + 1])
    subprocess.run(cmd + ["-af", f"acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,{base}:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},alimiter=limit=0.80:level=false,aresample=48000", "-ac", "2", saida], input=b, capture_output=True, check=True)
