"""Tempo de cada palavra a partir do MP3 da narração (gerado na página do ElevenLabs, sem a API de tempos).
Método: transcreve o MP3 com o faster-whisper (tempo por palavra), casa a transcrição com o roteiro aprovado e grava o
mesmo JSON que voz.gerar(). Palavra que o transcritor escreveu diferente (número, nome) é interpolada entre as vizinhas.
uso: python alinhar.py 1 G1   |   python alinhar.py todos"""
import os, re, sys, json, difflib, unicodedata
import voz

_modelo = None
def _whisper(mp3):
    global _modelo
    if _modelo is None:
        from faster_whisper import WhisperModel
        _modelo = WhisperModel("small", device="cpu", compute_type="int8")
    import subprocess, numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    seg, _ = _modelo.transcribe(np.frombuffer(raw, dtype=np.float32), language="pt", word_timestamps=True, vad_filter=False, beam_size=5,
                                condition_on_previous_text=False)
    return [(w.word, w.start, w.end) for s in seg for w in s.words]

def _norm(w):
    w = unicodedata.normalize("NFD", w.lower()); return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))

def _peso(w): return 1.2 + len(re.sub(r"[^\wÀ-ÿ]", "", w))

def alinhar(n, g):
    mp3 = os.path.join(voz.VOZ, f"R1-{n}-{g}.mp3"); lista = voz.falas(n, g)
    ww = [x for x in _whisper(mp3) if _norm(x[0])]
    pal = [(w, k) for k, f in enumerate(lista) for w in f.split()]
    a = [_norm(w) for w, _ in pal]; b = [_norm(x[0]) for x in ww]
    t0 = [None] * len(pal); t1 = [None] * len(pal)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            t0[blk.a + k] = ww[blk.b + k][1]; t1[blk.a + k] = ww[blk.b + k][2]
    casadas = sum(x is not None for x in t0); total = ww[-1][2]
    i = 0
    while i < len(pal):                                   # interpola os buracos
        if t0[i] is not None: i += 1; continue
        j = i
        while j < len(pal) and t0[j] is None: j += 1
        ini = t1[i - 1] if i > 0 else ww[0][1]; fim = t0[j] if j < len(pal) else total
        ps = [_peso(pal[k][0]) for k in range(i, j)]; s = sum(ps); ac = 0
        for k in range(i, j):
            t0[k] = ini + (fim - ini) * ac / s; ac += ps[k - i]; t1[k] = ini + (fim - ini) * ac / s
        i = j
    saida = [dict(w=pal[k][0], t0=round(float(t0[k]), 3), t1=round(float(max(t1[k], t0[k] + 0.04)), 3), fala=pal[k][1]) for k in range(len(pal))]
    for k in range(1, len(saida)):
        assert saida[k]["t0"] >= saida[k - 1]["t0"] - 1e-6, f"tempo voltou em {saida[k]['w']}"
    fl = []; i = 0
    for k, f in enumerate(lista):
        qn = len(f.split()); fl.append(dict(texto=f, t0=saida[i]["t0"], t1=saida[i + qn - 1]["t1"])); i += qn
    import subprocess
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True).stdout)
    d = dict(palavras=saida, falas=fl, dur=round(dur, 3), voz="Gabriel - Shorts & Reels", modelo="eleven_v4", alinhamento="whisper")
    json.dump(d, open(os.path.join(voz.VOZ, f"R1-{n}-{g}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    falt = [pal[k][0] for k in range(len(pal)) if a[k] not in b]
    print(f"R1-{n}-{g}: {dur:.2f} s, {casadas}/{len(pal)} palavras casadas; fora da transcricao: {falt}")
    print("   ouvido:", " ".join(x[0].strip() for x in ww))
    print("   falas:", [(round(f['t0'], 2), round(f['t1'], 2)) for f in fl])
    return d

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "todos":
        for n in (1, 2, 5, 6, 7):
            for g in ("G1", "G2"):
                if os.path.exists(os.path.join(voz.VOZ, f"R1-{n}-{g}.mp3")): alinhar(n, g)
    else: alinhar(int(sys.argv[1]), sys.argv[2])
