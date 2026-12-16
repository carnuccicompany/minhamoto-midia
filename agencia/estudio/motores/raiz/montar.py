#!/usr/bin/env python3
"""Junta os blocos do vídeo com o som, grava a peça, as folhas e imprime as conferências. Uso: python -X utf8 montar.py"""
from episodio import *
def roda(*a): return subprocess.run([str(x) for x in a], capture_output=True, text=True, encoding="utf8", errors="replace")
def ff(*a): r = roda("ffmpeg", "-hide_banner", "-nostats", *a); assert r.returncode == 0, r.stderr[-900:]; return r.stderr
if __name__ == "__main__":
    nb = math.ceil(NF / BL); tot = 0
    for b in range(nb):
        q = int(roda("ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f"{TMP}/bl_{OPCAO}/{b:03d}.mp4").stdout.strip().strip(",") or 0); assert q == min(BL, NF - b * BL), f"bloco {b}: {q} quadros"; tot += q
    open(f"{TMP}/lista.txt", "w").write("".join(f"file 'bl_{OPCAO}/{b:03d}.mp4'\n" for b in range(nb))); S = f"{PECAS}/{NOME}"; k = int(78 * 8 * 1000 / DUR - 256)
    ff("-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/lista.txt", "-i", f"{TMP}/audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", f"{k}k", "-bufsize", f"{2 * k}k", "-threads", "3", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{NF / FPS:.4f}", f"{S}.mp4")
    ff("-y", "-i", f"{S}.mp4", "-vf", "fps=1,scale=216:-1,tile=10x9", "-frames:v", "1", "-q:v", "3", f"{S} - folha.jpg"); F = [2.2, 5.5, 12.6, 15.6, 18.75, 30.4, 42.8, 54.3, 55.9, 60.3, 67.9, 73.8, 80.9, 84.2, 87.6]; im = Image.new("RGB", (5 * 432, 3 * 768))
    for i, t in enumerate(F): ff("-y", "-ss", t, "-i", f"{S}.mp4", "-frames:v", "1", f"{TMP}/r.png"); im.paste(Image.open(f"{TMP}/r.png").resize((432, 768), Image.LANCZOS), (i % 5 * 432, i // 5 * 768))
    im.save(f"{S} - recortes.jpg", quality=90)
    print("quadros", tot, "| MB", round(os.path.getsize(f"{S}.mp4") / 1e6, 1)); print(roda("ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,pix_fmt,duration,nb_frames", "-of", "compact", f"{S}.mp4").stdout)
    print(ff("-i", f"{S}.mp4", "-af", "ebur128=peak=true", "-vn", "-f", "null", "-")[-520:]); e = ff("-i", f"{S}.mp4", "-vf", "freezedetect=n=-60dB:d=1.5,blackdetect=d=0.1:pix_th=0.06", "-an", "-f", "null", "-"); print("freeze/black:", [l for l in e.splitlines() if "freeze_" in l or "black_start" in l] or "nada")
