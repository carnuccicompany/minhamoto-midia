#!/usr/bin/env python3
"""4º quadro do MinhaMoto, com o mascote oficial: duas direções em quadro parado.
Uso: python -X utf8 quadros.py traca A-1 [amostras]   (calcula o cenário 3D) | A-1 A-2 A-3 (monta). A direção B e a folha ficam em dir_b.py: pecas | B-1 ... | folha"""
import sys, os, math
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter, shift
AQUI = os.path.dirname(os.path.abspath(__file__)); EST = os.path.normpath(AQUI + "/../.."); sys.path.insert(0, AQUI); sys.path.append(EST + "/motores/estilos_mm")
from letreiro import letreiro, LET_A, LET_B
NOMES = dict(quadro="Papo de Garagem", mascote="Limão")        # provisórios: troque só aqui
TELA_APP = "31-sistema-motor"                                  # tela real v1.0.2: Motor, com "Óleo do motor"
POSES = "C:/Users/repal/estudio-mm/_tmp/app_mascote/src/assets/jornada"; TMP = "C:/Users/repal/estudio-mm/_tmp/mascote_dir"; SAI = EST + "/quadros/mascote"
W, H = 1080, 1920; AZUL, NAVY, PRETO, LIMAO, BRANCO, CLARO = (31, 111, 234), (5, 31, 67), (1, 7, 17), (201, 240, 61), (244, 247, 252), (82, 169, 254)
F32 = np.float32
def fonte(p, t): return ImageFont.truetype(f"{EST}/motores/estilos_mm/fontes/poppins-latin-{p}-normal.ttf", t)
def escrita(txt, peso, tam, ent=-.022):
    """Máscara da linha (entreletra justa), recortada na largura da tinta; altura fixa, com a linha de base em 1,1 corpo."""
    k = 3; f = fonte(peso, int(tam * k)); w = int(f.getlength(txt) + tam * k); im = Image.new("L", (w, int(tam * k * 1.6))); d = ImageDraw.Draw(im); x = tam * k * .3
    for i, c in enumerate(txt): d.text((x, tam * k * 1.1), c, font=f, fill=255, anchor="ls"); x += f.getlength(txt[i:i + 2]) - f.getlength(txt[i + 1:i + 2]) + (ent * tam * k if c != " " else 0)
    b = im.getbbox(); return im.crop((b[0], 0, b[2], im.height)).resize((round((b[2] - b[0]) / k), round(im.height / k)), Image.LANCZOS)
def poe_texto(im, txt, x, yb, peso, tam, cor, anc="e", sombra=0., alpha=1.):
    m = escrita(txt, peso, tam); x = int(x - (m.width / 2 if anc == "c" else 0)); y = int(yb - tam * 1.1)
    if sombra: s = Image.new("L", im.size); s.paste(m, (x, y + 5)); s = s.filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(min(255, v * 1.6) * sombra)); im.paste((1, 5, 14), (0, 0), s)
    im.paste(cor, (x, y), m.point(lambda v: int(v * alpha)) if alpha < 1 else m); return (x, y, x + m.width, int(yb))
def pose(nome, esc, graus=0.0):
    """Pose oficial ampliada: Lanczos com cor pré-multiplicada e nitidez leve. Nada é redesenhado nem recolorido."""
    a = np.asarray(Image.open(f"{POSES}/{nome}.webp").convert("RGBA"), F32) / 255; a[..., :3] *= a[..., 3:]; h, w = a.shape[:2]; n = (round(w * esc), round(h * esc)); c = np.stack([np.asarray(Image.fromarray(a[..., i]).resize(n, Image.LANCZOS)) for i in range(4)], -1); al = np.clip(c[..., 3], 0, 1); rgb = c[..., :3] / np.maximum(al, 1e-3)[..., None]
    rgb = np.where(al[..., None] > .02, rgb, 0); s = 1.15 * esc; bl = np.stack([gaussian_filter(rgb[..., i] * al, s) for i in range(3)], -1) / np.maximum(gaussian_filter(al, s), 1e-3)[..., None]; rgb = np.clip(rgb + .55 * (rgb - bl) * (al > .9)[..., None], 0, 1)
    al = np.clip((al - .10) / .86, 0, 1); im = Image.fromarray((np.dstack([rgb, al]) * 255 + .5).astype(np.uint8), "RGBA"); return im.rotate(graus, Image.BICUBIC, expand=True) if graus else im
def recorte_luz(m, dx, dy, larg):
    """Fio de luz na borda voltada para (dx, dy), só nos últimos px do contorno."""
    a = np.asarray(m.getchannel("A"), F32) / 255; b = shift(a, (-dy, -dx), order=1); return gaussian_filter(np.clip(a - b, 0, 1) * a, larg * .35) * a
def junta(base, m, x, y, frente=None, luz_az=.35, luz_br=.30, pe=None, sombra=0.):
    """Coloca o mascote: atrás do que estiver em 'frente', com fio de luz fino e leve escurecido junto ao balcão."""
    c = np.asarray(m, F32) / 255; al = c[..., 3]; rgb = c[..., :3].copy(); lz = recorte_luz(m, 4, 1, 3)[..., None]; lt = recorte_luz(m, 0, -4, 3)[..., None]; rgb = rgb + lz * np.array([.10, .42, 1.]) * luz_az + lt * np.array([.8, .9, 1.]) * luz_br
    if pe is not None: yy = np.arange(al.shape[0], dtype=F32) + y; k = np.clip((yy - (pe - 130)) / 130, 0, 1) ** 1.6; rgb *= (1 - .42 * k)[:, None, None]
    A = np.zeros((H, W), F32); R = np.zeros((H, W, 3), F32); x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + al.shape[1]), min(H, y + al.shape[0]); s = np.s_[y0 - y:y1 - y, x0 - x:x1 - x]; d = np.s_[y0:y1, x0:x1]; A[d] = al[s]; R[d] = np.clip(rgb[s], 0, 1)
    if frente is not None: A *= 1 - frente
    if sombra: so = gaussian_filter(shift(A, (26, 14), order=1), 30) * sombra; base = base * (1 - (so * (1 - A))[..., None])
    return base * (1 - A[..., None]) + R * A[..., None]
def img(a): return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
def celular(larg):
    import mm; return mm.celular(mm.tela(TELA_APP), larg)

# ---------- direção A: balcão da oficina ----------
D, HOR, FOC = 4.0, 800, 1900
def mundo(X, Y, z=0.): k = FOC / (D - z); return (X - 540) / k, 1.5 - (Y - HOR) / k
A_ = {"A-1": dict(cena=0, bal=.75, lampX=.60, lampY=.10, pose="quiz-motivos", esc=1.42, x=132, corta=508, placa=(140, 292, 510, 428)),
      "A-2": dict(cena=1, bal=.395, lampX=-.02, lampY=.30, pose="quiz-resumo", esc=1.52, x=196, corta=409, placa=(140, 318, 940, 716)),
      "A-3": dict(cena=2, bal=.395, lampX=.62, lampY=.10, pose="quiz-virada", esc=1.50, x=392, corta=434, placa=(140, 300, 510, 436), fone=(86, 1396, 424))}
# volumes de apoio em px da pose: (cx, cy, rx, ry, cor) com cor 0 preto, 1 azul, 2 limão
CORPO = {"quiz-motivos": [(205, 150, 148, 150, 1), (245, 205, 92, 80, 2), (235, 430, 122, 125, 0), (425, 330, 60, 45, 0), (452, 130, 50, 60, 2)], "quiz-resumo": [(240, 150, 132, 148, 1), (270, 190, 80, 70, 2), (235, 350, 110, 100, 0), (95, 240, 38, 70, 0), (400, 300, 60, 75, 0)], "quiz-virada": [(285, 140, 125, 135, 1), (305, 175, 75, 70, 2), (300, 360, 110, 110, 0), (140, 270, 50, 90, 0), (400, 360, 60, 55, 0)]}
def geo(n):
    c = A_[n]; borda = HOR + FOC / (D - .03) * (1.5 - c["bal"]); y = round(borda - c["corta"] * c["esc"] + 6); return c, borda, y
def tinta_A(n):
    """Tudo que é pintado nas placas e no rótulo; o cenário 3D ilumina."""
    c, _, _ = geo(n); im = Image.new("RGBA", (W, H)); x0, y0, x1, y1 = c["placa"]
    if n == "A-2":
        poe_texto(im, "A letra", x0 + 62, y0 + 128, 800, 78, LIMAO + (255,)); ImageDraw.Draw(im).rounded_rectangle((x0 + 62, y0 + 168, x1 - 62, y0 + 171), 1, fill=(70, 108, 176, 255))
        for i, t in enumerate(("Olho no prazo", "e no nível do óleo")): poe_texto(im, t, x0 + 62, y0 + 250 + 82 * i, 700, 66, BRANCO + (255,))
    else:
        if n == "A-1": d = ImageDraw.Draw(im); gx, gy = 150, 1158; d.polygon([(gx, gy - 24), (gx - 13, gy + 4), (gx + 13, gy + 4)], fill=(20, 60, 160, 255)); d.ellipse((gx - 15, gy - 8, gx + 15, gy + 22), fill=(20, 60, 160, 255))
        l = letreiro(NOMES["quadro"], 35, BRANCO, LIMAO, entre=1.52, **LET_A); im.alpha_composite(l, ((x0 + x1 - l.width) // 2, (y0 + y1 - l.height) // 2 + 2))
    return im
def traca_A(n, spp):
    from tracador import traca
    c, borda, y = geo(n); el = []
    for cx, cy, rx, ry, cor in CORPO[c["pose"]]: p = mundo(c["x"] + cx * c["esc"], y + cy * c["esc"]); k = c["esc"] / (FOC / D); el.append(((*p, -.22, 0), (rx * k, ry * k, min(min(rx, ry) * k * .85, .21), cor)))
    zp = -.598 if c["cena"] == 1 else -1.248; x0, y0, x1, y1 = c["placa"]; a, b = mundo(x0, y0, zp), mundo(x1, y1, zp); placa = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2, (a[1] - b[1]) / 2); fone = (0, 0, 0, 0)
    if "fone" in c: fx, fb, fl = c["fone"]; fh = celular(fl).height; a, b = mundo(fx, fb - fh, .58), mundo(fx + fl, fb, .58); fone = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2, (a[1] - b[1]) / 2)
    cor, fr, _ = traca(c["cena"], spp=spp, tinta=tinta_A(n), elipses=el, cam=(c["lampY"], HOR, D, FOC), placa=placa, fone=fone, lampX=c["lampX"], bal=c["bal"]); np.savez(f"{TMP}/{n}.npz", cor=cor.astype(np.float16), fr=fr.astype(np.float16))
def limpa(c):
    """Tira pontos soltos muito claros e passa um filtro bilateral curto no ruído que sobra."""
    from scipy.ndimage import median_filter
    l = np.log1p(c * 4); m = np.stack([median_filter(l[..., i], 3) for i in range(3)], -1); d = np.abs(l - m).max(-1, keepdims=True); l = np.where(d > .16, m, l); g = l.mean(-1); s = np.zeros_like(l); wt = np.zeros_like(g)
    for dy in range(-3, 4):
        for dx in range(-3, 4): q = np.roll(l, (dy, dx), (0, 1)); w = np.exp(-(dx * dx + dy * dy) / 8 - ((q.mean(-1) - g) / .045) ** 2); s += q * w[..., None]; wt += w
    return np.expm1(s / wt[..., None]) / 4
def direcao_A(n):
    from tracador import tom
    c, borda, y = geo(n); z = np.load(f"{TMP}/{n}.npz"); cor = limpa(z["cor"].astype(F32)); fr = z["fr"].astype(F32); br = np.stack([gaussian_filter(np.clip(cor[..., i] - .9, 0, 5), 14) + .6 * gaussian_filter(np.clip(cor[..., i] - .9, 0, 5), 60) for i in range(3)], -1)
    yy, xx = np.mgrid[0:H, 0:W].astype(F32)
    if c["cena"] == 1: br *= (1 - np.clip((yy - 250) / 60, 0, 1))[..., None]        # sem névoa em volta do texto da placa
    a = tom(cor + br * .30, 1.12).astype(F32)
    yy, xx = np.mgrid[0:H, 0:W].astype(F32); a *= (1 - .34 * np.clip(np.hypot((xx - 540) / 760, (yy - 860) / 1180) - .55, 0, 1))[..., None]
    if c["cena"] != 1: t = np.asarray(tinta_A(n), F32) / 255; q = (t[..., 3] * .42 * (yy < 600))[..., None]; a = a * (1 - q) + t[..., :3] * q        # o letreiro lê de longe
    a = junta(a, pose(c["pose"], c["esc"]), c["x"], y, frente=fr, pe=borda); im = img(a)
    if "fone" in c:
        fx, fb, fl = c["fone"]; f = celular(fl); s = Image.new("L", im.size); s.paste(f.getchannel("A"), (fx + 12, fb - f.height + 14)); so = np.asarray(s.filter(ImageFilter.GaussianBlur(24)), F32) / 255; so[fb - 6:] *= np.exp(-np.arange(H - fb + 6) / 26)[:, None]; im = img(np.asarray(im, F32) / 255 * (1 - .5 * so[..., None]))
        r = f.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, fl, 90)); al = np.asarray(r.getchannel("A"), F32) * np.linspace(.20, 0, 90)[:, None]; r.putalpha(Image.fromarray(al.astype(np.uint8))); im.paste(r, (fx, fb - 2), r); im.paste(f, (fx, fb - f.height), f)
    if n == "A-2": d = ImageDraw.Draw(im); gx, gy = 903, 1357; d.polygon([(gx, gy - 24), (gx - 12, gy + 4), (gx + 12, gy + 4)], fill=(14, 40, 120)); d.ellipse((gx - 14, gy - 7, gx + 14, gy + 21), fill=(14, 40, 120))
    if n == "A-1":
        for i, t in enumerate(("Você trocou o óleo", "da sua moto quando?")): poe_texto(im, t, 540, 1400 + 80 * i, 800, 70, BRANCO, "c", sombra=.55)
    return im
if __name__ == "__main__":
    os.makedirs(SAI, exist_ok=True); a = sys.argv[1:]
    if a[0] == "traca": traca_A(a[1], int(a[2]) if len(a) > 2 else 32)
    else:
        for n in a: direcao_A(n).save(f"{SAI}/{n}.png"); print(n)
