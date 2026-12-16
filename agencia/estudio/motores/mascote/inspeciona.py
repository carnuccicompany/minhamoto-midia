#!/usr/bin/env python3
"""Folha e tiras de quadros consecutivos de um vídeo. Uso: inspeciona.py <video> <saida.jpg> folha 24 [col]  |  tira <inicio_s> <n> [passo] [col] [x0 y0 x1 y1 em fração]"""
import sys, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
v, s, modo = sys.argv[1:4]; j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,nb_frames", "-of", "json", v], capture_output=True).stdout)["streams"][0]; w, h, n = j["width"], j["height"], int(j["nb_frames"]); A = [float(x) for x in sys.argv[4:]]
if modo == "folha": k = int(A[0]); col = int(A[1]) if len(A) > 1 else 8; idx = [int((i + .5) * n / k) for i in range(k)]; cx = (0, 0, 1, 1); lw = 250
else: k = int(A[1]); p = int(A[2]) if len(A) > 2 else 1; col = int(A[3]) if len(A) > 3 else 6; idx = [int(round(A[0] * 30)) + i * p for i in range(k)]; cx = A[4:8] if len(A) > 7 else (.18, .22, .86, .62); lw = 1980 // col
c = [int(cx[0] * w), int(cx[1] * h), int(cx[2] * w), int(cx[3] * h)]; idx = [i for i in idx if i < n]; lh = lw * (c[3] - c[1]) // (c[2] - c[0]); W = Image.new("RGB", (col * lw, -(-len(idx) // col) * lh)); d = ImageDraw.Draw(W); f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15); i0 = min(idx)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(max(0, i0 / 30 - .001)), "-i", v, "-frames:v", str(max(idx) - i0 + 1), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
for q in range(i0, max(idx) + 1):
    b = p.stdout.read(w * h * 3)
    if len(b) < w * h * 3: break
    if q in idx: o = idx.index(q); x, y = o % col * lw, o // col * lh; W.paste(Image.fromarray(np.frombuffer(b, np.uint8).reshape(h, w, 3)).crop(c).resize((lw, lh), Image.LANCZOS), (x, y)); d.text((x + 5, y + 2), f"{q / 30:.2f}", font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
W.save(s, quality=92)
