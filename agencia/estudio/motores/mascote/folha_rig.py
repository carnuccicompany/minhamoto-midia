#!/usr/bin/env python3
"""Folha de quadros do rig: cada célula é uma pose (parâmetros). Uso: from folha_rig import folha"""
import sys; sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import rig_motor as m
def folha(cel, saida, col=4, corte=(110, 400, 900, 1190), esc=.5, cen=False, fala=True, n=12):
    """cel: [(nome, dict de parâmetros)]"""
    w, h = corte[2] - corte[0], corte[3] - corte[1]; a, b = int(w * esc), int(h * esc); lin = -(-len(cel) // col); W = Image.new("RGB", (col * a, lin * (b + 26)), (18, 22, 34)); d = ImageDraw.Draw(W); f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 17)
    for i, im in m.desenha([m.amostras(m.pose(**k), n) for _, k in cel], cen=cen, fala=fala):
        x, y = i % col * a, i // col * (b + 26); W.paste(Image.fromarray(im).crop(corte).resize((a, b), Image.LANCZOS), (x, y + 26)); d.text((x + 8, y + 2), cel[i][0], font=f, fill=(225, 232, 245))
    W.save(saida); return W
