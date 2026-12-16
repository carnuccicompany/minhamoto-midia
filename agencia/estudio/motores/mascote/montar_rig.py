#!/usr/bin/env python3
"""Separa a pose oficial quiz-motivos em camadas de rig (corpo, braço que gesticula, cabeça, rosto sem olhos, interrogação).
Tudo sai dos pixels oficiais; só o que estava escondido atrás de outra peça é completado. Coordenadas em px da arte (560x560).
Uso: python -X utf8 montar_rig.py"""
import sys, os, json
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, distance_transform_edt, binary_fill_holes, label, binary_dilation, binary_erosion
ARTE = "C:/Users/repal/estudio-mm/_tmp/app_mascote/src/assets/jornada/quiz-motivos.webp"; SAI = "C:/Users/repal/estudio-mm/_tmp/mascote/rig/camadas"
K = 3; F32 = np.float32                          # camadas em 3x a arte
def curva(p, n=14):
    """Catmull-Rom aberta pelos pontos."""
    p = np.array(p, float); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [tuple(v) for v in o] + [tuple(p[-1])]
def poli(pts, pena=0., n=560):
    """Máscara de polígono (px da arte) com antialias e pena (px da arte)."""
    s = 2; im = Image.new("L", (n * K * s,) * 2); ImageDraw.Draw(im).polygon([((x + .0) * K * s, y * K * s) for x, y in pts], fill=255); m = np.asarray(im.resize((n * K,) * 2, Image.BOX), F32) / 255
    return gaussian_filter(m, pena * K) if pena else m
def _reduz(a, f): h, w = a.shape[0] // f * f, a.shape[1] // f * f; return a[:h, :w].reshape(h // f, f, w // f, f, -1).mean((1, 3))
def _amplia(a, n):
    return np.stack([np.asarray(Image.fromarray(a[..., i].astype(F32)).resize((n, n), Image.BILINEAR)) for i in range(a.shape[2])], -1)
def preenche(rgb, ok):
    """Completa onde ok=0 a partir da vizinhança, do detalhe fino ao largo (escalas grandes em resolução reduzida)."""
    ok = ok.astype(F32); acc = rgb * ok[..., None]; falta = 1 - ok; n = rgb.shape[0]
    for s, f in ((1.5, 1), (3, 1), (6, 2), (12, 4), (24, 8), (48, 12), (100, 24), (220, 40)):
        x = np.dstack([rgb * ok[..., None], ok]); x = _reduz(x, f) if f > 1 else x; x = np.stack([gaussian_filter(x[..., i], s / f) for i in range(4)], -1); x = _amplia(x, n) if f > 1 else x
        g = np.clip(x[..., 3] * 6, 0, 1) * falta; acc += x[..., :3] / np.maximum(x[..., 3:], 1e-4) * g[..., None]; falta = falta - g
        if falta.max() < .002: break
    return acc
def membrana(rgb, buraco, caixa, voltas=240):
    """Laplace multirresolução: pele lisa dentro do buraco, usando só o que é pele em volta. caixa em px da arte."""
    x0, y0, x1, y1 = (v * K for v in caixa); o = rgb[y0:y1, x0:x1]; b = (buraco[y0:y1, x0:x1] > .01)[..., None]; a = np.where(b, o[~b[..., 0]].mean(0), o); r = rgb.copy()
    for d in (24, 12, 6, 3, 1):
        for _ in range(voltas if d > 1 else voltas // 2): p = np.pad(a, ((d, d), (d, d), (0, 0)), mode="edge"); m = (p[2 * d:, d:-d] + p[:-2 * d, d:-d] + p[d:-d, 2 * d:] + p[d:-d, :-2 * d]) / 4; a = np.where(b, m, o)
    r[y0:y1, x0:x1] = a; return r
def salva(nome, rgb, al):
    Image.fromarray((np.dstack([np.clip(rgb, 0, 1), np.clip(al, 0, 1)]) * 255 + .5).astype(np.uint8), "RGBA").save(f"{SAI}/{nome}.png")
V = lambda pts, k=7, ox=290, oy=260: [(ox + x / k, oy + y / k) for x, y in pts]      # pontos medidos nas ampliações
def monta():
    os.makedirs(SAI, exist_ok=True); a = np.asarray(Image.open(ARTE).convert("RGBA"), F32) / 255; a[..., :3] *= a[..., 3:]; n = (560 * K,) * 2
    c = np.stack([np.asarray(Image.fromarray(a[..., i]).resize(n, Image.LANCZOS)) for i in range(4)], -1); al = np.clip(c[..., 3], 0, 1); rgb = np.where(al[..., None] > .02, c[..., :3] / np.maximum(al, 1e-3)[..., None], 0)
    s = 1.15 * K; bl = np.stack([gaussian_filter(rgb[..., i] * al, s) for i in range(3)], -1) / np.maximum(gaussian_filter(al, s), 1e-3)[..., None]; rgb = np.clip(rgb + .55 * (rgb - bl) * (al > .9)[..., None], 0, 1)      # mesma nitidez aprovada na cena A-1
    rgb = preenche(rgb, (al > .93).astype(F32)); al = np.clip((al - .10) / .86, 0, 1); yy, xx = (np.mgrid[0:n[0], 0:n[0]].astype(F32) + .5) / K
    # interrogação
    lb, _ = label(al > .05); q = np.zeros_like(al)
    for i in np.unique(lb[:int(258 * K), int(385 * K):]):
        if i: ys, xs = np.where(lb == i); q = np.maximum(q, (lb == i) * 1.) if xs.min() > 385 * K and ys.max() < 260 * K else q
    q = binary_dilation(q > 0, iterations=3) * al; salva("interrogacao", rgb, q); al = al * (q == 0)
    # cabeça
    baixo = curva(V([(-40, -60), (30, 20), (120, 112), (200, 190), (300, 245), (430, 295), (555, 326), (700, 352), (850, 374), (1000, 382), (1150, 377), (1250, 366), (1395, 346), (1500, 309), (1620, 226), (1720, 110), (1800, 0)], 7, 90, 270))
    cab = poli([(20, 0), (20, 250)] + baixo + [(400, 240), (400, 0)], .45) * al
    # rosto (verde dentro da abertura do capacete)
    mx, mn = rgb.max(-1), rgb.min(-1); sat = (mx - mn) / np.maximum(mx, .05); verde = np.clip((sat - .40) / .25, 0, 1) * (rgb[..., 1] > rgb[..., 2] * 1.25) * (rgb[..., 1] >= rgb[..., 0] * .95); lb, _ = label(verde > .5); pele = lb == lb[int(225 * K), int(215 * K)]
    cheio = binary_fill_holes(binary_erosion(binary_dilation(pele, iterations=7), iterations=7)); liso = gaussian_filter(cheio.astype(F32), 1.9 * K); cheio = liso > .5; d_ = distance_transform_edt(cheio) - distance_transform_edt(~cheio); furo = gaussian_filter(np.clip(d_ / 2.2 + .35, 0, 1).astype(F32), .6); dist = distance_transform_edt(cheio) / K
    # olhos, pálpebras e sobrancelhas saem da pele; a pele embaixo é completada e as peças voltam em camadas próprias
    ESQ = [(100, 362), (150, 292), (250, 232), (370, 186), (480, 163), (580, 160), (655, 182), (692, 250), (702, 350), (672, 440), (602, 500), (502, 538), (382, 559), (290, 552), (208, 512), (150, 442), (118, 385), (100, 362)]
    DIR = [(974, 140), (1010, 70), (1080, 12), (1170, -32), (1265, -46), (1322, -22), (1350, 40), (1362, 120), (1345, 220), (1272, 312), (1172, 351), (1082, 346), (1021, 290), (985, 205), (974, 140)]
    esq, dir_ = (poli(curva(V(p, 10, 170, 165))) for p in (ESQ, DIR)); olho = np.clip(esq + dir_, 0, 1); escuro = np.clip((.50 - mx) / .16, 0, 1) * np.clip((.62 - sat) / .2, 0, 1)
    SOB = ([(418, 598), (424, 562), (448, 536), (500, 516), (600, 489), (700, 454), (780, 420), (808, 415), (827, 434), (832, 476), (816, 506), (740, 536), (640, 560), (540, 582), (475, 609), (440, 631), (422, 622), (418, 598)],
           [(951, 362), (975, 340), (1040, 291), (1095, 254), (1140, 242), (1180, 253), (1212, 291), (1222, 326), (1213, 340), (1190, 331), (1150, 314), (1110, 326), (1060, 366), (1022, 405), (1003, 432), (988, 434), (970, 408), (951, 362)])
    sob = [poli(curva(V(p, 6, 100, 90))) for p in SOB]
    sb = np.clip(sob[0] + sob[1], 0, 1); tampa = binary_dilation((olho > .01) | (sb > .03), iterations=9) | (binary_dilation(escuro > .3, iterations=5) & (yy < 222) & (yy > 125) & (dist > 2)); miolo = binary_erosion(cheio, iterations=5) & pele & ~tampa
    cx = np.s_[85 * K:305 * K, 130 * K:350 * K]; cola = lambda v, f=0.: (lambda o: (o.__setitem__(cx, v), o)[1])(np.full(al.shape + v.shape[2:], f, F32)); r_, t_, c_, s_ = rgb[cx], tampa[cx], cheio[cx], sat[cx]
    dentro = dist[cx] > 2.0; fonte = binary_erosion(c_, iterations=4) & (s_ > .62) & ~t_; tudo = preenche(r_, fonte.astype(F32)); bom = dentro & ~t_ & ((s_ > .55) | (dist[cx] > 8)); tl = np.stack([gaussian_filter(tudo[..., i], 1.3 * K) for i in range(3)], -1); bo = np.clip((dist[cx] - 1.6) / 1.6, 0, 1)[..., None] * (bom | (dist[cx] < 3.5))[..., None]; base = membrana(np.where(dist[cx][..., None] < 3.5, r_ * bo + tl * (1 - bo), np.where(bom[..., None], r_, tudo)), t_ & c_, (0, 0, 220, 220))
    borr = np.stack([gaussian_filter(base[..., i], 1.5 * K) for i in range(3)], -1); longe = np.clip(gaussian_filter((t_ & c_).astype(F32), 1.0 * K) * 1.6, 0, 1)[..., None]; base = base * (1 - longe) + borr * longe
    salva("rosto", cola(base), np.clip(dist / 40, 0, 1))      # alfa = distância da borda do rosto (0..40 px)
    h_ = gaussian_filter(sb, 1.0 * K) > .47; sb = gaussian_filter(np.clip((distance_transform_edt(h_) - distance_transform_edt(~h_)) / 2.6 + .5, 0, 1).astype(F32), .7)
    cs = preenche(r_, (binary_erosion(sb[cx] > .5, iterations=2) & (mx[cx] < .36) & (s_ < .45)).astype(F32)); salva("sobrancelhas", cola(cs), sb)
    # esclera com a pupila retirada; alfa = distância com sinal da forma do olho (0,5 = borda; 10 px de alcance)
    brco = (mx > .70) & (sat < .42) & binary_erosion(olho > .9, iterations=3); elip = lambda x, y, a, b: poli([(170 + (x + a * np.cos(t)) / 10, 165 + (y + b * np.sin(t)) / 10) for t in np.linspace(0, 6.283, 60)]); pup = elip(460, 345, 152, 152) + elip(1100, 172, 142, 150)
    es = preenche(r_, (brco & (pup < .01))[cx].astype(F32)); es = np.stack([gaussian_filter(es[..., i], 1.2 * K) for i in range(3)], -1); sd = (distance_transform_edt(olho > .5) - distance_transform_edt(olho <= .5)) / K; salva("olhos", cola(es), np.clip(gaussian_filter(sd.astype(F32), 1.2) / 20 + .5, 0, 1))
    # capacete com o forro completado atrás do rosto
    anel = binary_dilation(cheio, iterations=5); forro = ~binary_dilation(cheio, iterations=6) & (mx < .42) & (sat < .5); cap = rgb.copy(); pr = preenche(r_, forro[cx].astype(F32)); pr = np.stack([gaussian_filter(pr[..., i], 1.3 * K) for i in range(3)], -1); an = np.clip(gaussian_filter(anel[cx].astype(F32), 2.0) * 1.5, 0, 1)[..., None]; cap[cx] = r_ * (1 - an) + pr * an; salva("cabeca", cap, cab); Image.fromarray((furo * 255).astype(np.uint8)).save(f"{SAI}/furo.png")
    # braço que gesticula: antebraço, mão e cotovelo
    esqb = curva(V([(426, 760), (410, 868), (345, 960), (300, 1012), (284, 1085), (290, 1172), (318, 1250), (345, 1315), (318, 1400), (303, 1500), (330, 1560)]))
    br = poli(esqb + [(340, 560), (560, 560), (560, 255), (372, 255), (358, 330)], .35) * al; br *= (yy > 262) | (xx > 372); salva("braco", rgb, br)
    # corpo: braço de cima completado sob o antebraço, pescoço completado sob o capacete
    ext = poli([(150, 300)] + curva(V([(150, 480), (240, 560), (340, 650), (392, 740), (418, 840), (436, 950), (446, 1060), (448, 1180), (440, 1290), (430, 1400), (400, 1500)])) + [(345, 560), (150, 560)], .3); cot = np.clip(1 - ((xx - 347) * .37 - (yy - 453) * .93) / 4, 0, 1)
    so_corpo = al * (1 - cab) * poli([(0, 250)] + baixo + [(400, 240), (560, 240), (560, 560), (0, 560)], .45) * ((yy > 312) | (np.abs(xx - 222) < 54)); visto = so_corpo * (1 - poli(esqb + [(340, 560), (560, 560), (560, 255), (372, 255), (358, 330)], 0)); falta = binary_dilation((poli(esqb + [(340, 560), (560, 560), (560, 255), (372, 255), (358, 330)]) > .01), iterations=2) & (cot < .5); limao = (sat > .5) & (rgb[..., 1] > rgb[..., 2])
    fonte = (visto > .97) & ~falta & ~(limao & (yy < 378) & (xx > 305)) & ~((xx > 290) & (yy > 432)); corp = preenche(rgb, fonte.astype(F32)); reg = falta & (xx > 322) & (yy > 372); corp = np.where(reg[..., None], corp * (1 - .10 * np.clip((xx - 345) / 12, 0, 1))[..., None], rgb)
    sombra = np.array([.050, .050, .060], F32); gola = poli([(169.5, 318), (170.5, 280), (274, 280), (275.2, 322), (268, 330), (180, 330)], .3); topo = curva(V([(548, 318), (640, 362), (760, 396), (900, 408), (1050, 406), (1180, 388), (1300, 350)], 7, 90, 270)); acima = poli([(160, 270)] + topo + [(285, 270)], .8)
    corp = corp * (1 - acima[..., None]) + sombra * acima[..., None]; ac = np.maximum(np.where(falta, 0, so_corpo), 0); ac = np.maximum(ac * (cot < 2), al * ext * (1 - cab) * (xx > 300)); ac = np.maximum(ac, np.where(cot > .5, so_corpo, 0)); ac = np.maximum(ac, gola * (acima > .02)); ac = np.where((yy > 372) & (xx > 340) & (xx < 356) & (cot <= .5), np.maximum(ac, ext), ac); salva("corpo", corp, ac)
    print("camadas em", SAI)
if __name__ == "__main__": monta()
