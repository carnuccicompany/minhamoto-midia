#!/usr/bin/env python3
"""Camadas das poses quiz-resumo e quiz-virada no MESMO espaço da cabeça da pose quiz-motivos.
Cada arte é registrada pela cabeça (escala, giro e posição que fazem o capacete dela coincidir com o da pose pronta); assim a cabeça,
o rosto, a boca e os olhos já calibrados servem em todas as poses e o corte entre poses casa. Só corpo, braços, papel, celular e óculos
saem de cada arte. Tudo é pixel oficial; só o que estava escondido atrás de outra peça é completado.
Espaço: px da arte quiz-motivos (560x560); a tela das poses vai de x=-90 a 490 e y=0 a 580 (OX, OY, N), em K vezes.
Uso: python -X utf8 montar_poses.py"""
import sys, os, json
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import map_coordinates, binary_dilation, binary_fill_holes, binary_closing, gaussian_filter
from scipy.optimize import minimize
from montar_rig import preenche
ART = "C:/Users/repal/estudio-mm/_tmp/app_mascote/src/assets/jornada/quiz-{}.webp"; RIG = "C:/Users/repal/estudio-mm/_tmp/mascote/rig"; SAI = RIG + "/camadas2"
OX, OY, N, K = -90, 0, 580, 3; F32 = np.float32
# Peças que se mexem: contorno (px do espaço da cabeça), raiz (cotovelo, eixo, início e fim da transição de peso)
POSES = {
 "virada": dict(ini=(1.22, .007, 288, 128),
   faixa=[([(128, 356.5), (136, 357.4), (141, 359.4), (146, 362.4), (151, 366.6), (154.8, 373), (156.3, 381), (155.6, 389), (153.4, 396), (146, 392), (140, 383), (133, 370), (127, 362)], [(131, 356.1), (136, 356.8), (141, 358.8), (146.4, 361.8), (151.5, 366.1), (155.3, 372.8), (156.8, 381), (156.1, 389), (153.9, 396)])], pecas={
   "fone": dict(poli=[(-18, 226), (-12, 213), (58, 212), (65, 222), (65, 300), (75, 315), (85, 330), (90, 350), (88, 372), (82, 388), (80, 412), (80, 440), (92, 463), (106, 495), (112, 545), (20, 545), (-5, 490), (-25, 465), (-40, 448), (-45, 425), (-52, 395), (-55, 350), (-50, 310), (-40, 288), (-26, 280), (-19, 282)], raiz=((70, 515), (-.23, -.97), 20, 95)),
   "aponta": dict(poli=[(144, 368), (147, 356), (158, 351), (178, 354), (202, 361), (224, 370), (240, 381), (250, 393), (257, 404), (275, 409), (300, 413), (325, 418), (350, 424), (372, 433), (390, 444), (403, 457), (411, 472), (411, 487), (404, 498), (390, 504), (368, 505), (345, 500), (322, 492), (300, 484), (275, 478), (250, 475), (228, 471), (208, 464), (194, 452), (186, 438), (183, 420), (184, 405), (192, 399), (176, 393), (160, 388), (149, 381)], raiz=((392, 478), (-.906, -.423), 12, 75), cheio=1, sem_limao_ate=200)}),
 "resumo": dict(ini=(1.159, -.021, 242, 138), estende_x=(-1e9, 360), faixa=[([(86, 337), (58, 351), (58, 369), (86, 355.5)], [(86, 336.5), (58, 350.5)]), ([(86, 337), (58, 351), (58, 369), (86, 355.5)], [(86, 356.5), (58, 369.5)])], sob=[[(286, 300), (352, 300), (352, 545), (282, 545)], [(52, 335), (84, 335), (86, 455), (48, 458)]], pecas={
   "dedo": dict(poli=[(33, 207), (37, 198), (45, 196), (52, 203), (55, 245), (68, 250), (78, 262), (90, 270), (95, 285), (92, 305), (80, 320), (73, 335), (78, 345), (80, 370), (77, 385), (77, 410), (73, 440), (62, 456), (45, 462), (26, 461), (12, 450), (7, 420), (7, 385), (10, 360), (14, 340), (10, 320), (6, 300), (7, 278), (18, 260), (31, 253), (31, 235)], raiz=((42, 448), (0., -1.), 6, 60)),
   "papel": dict(poli=[(291, 446), (300, 400), (312, 320), (318, 276), (350, 274), (400, 272), (445, 264), (470, 256), (473, 262), (455, 300), (440, 340), (458, 358), (463, 395), (470, 440), (478, 500), (480, 548), (300, 548), (296, 470)], raiz=((330, 515), (.67, -.74), 8, 70))}),
}
OCULOS = dict(esq=(218., 215.), dir=(292., 203.), alvo_esq=(208.5, 200.), alvo_dir=(285.5, 183.),
              aro=[[(143, 201), (168, 197), (210, 192), (252, 185), (256, 189), (256, 232), (238, 236), (180, 243), (172, 238), (169, 214), (146, 215)], [(253, 186), (268, 183), (300, 175), (333, 166), (334, 170), (331, 214), (312, 219), (278, 226), (263, 230), (258, 202)]],
              lente=[[(180, 205), (243, 196), (246, 226), (184, 234)], [(271, 191), (323, 178), (322, 210), (275, 220)]])
def le(n):
    a = np.asarray(Image.open(ART.format(n)).convert("RGBA"), F32) / 255; a = a.copy(); a[..., :3] *= a[..., 3:]; return a
def registra(n, ini):
    """Escala, giro e centro que levam o capacete da arte n sobre o da quiz-motivos (só casco: sem olhos e boca)."""
    M = le("motivos"); A = le(n); yy, xx = np.mgrid[0:560, 0:560].astype(F32); w = (((((xx - 212) / 178) ** 2 + ((yy - 160) / 172) ** 2) < 1) & ~((((xx - 250) / 75) ** 2 + ((yy - 205) / 80) ** 2) < 1) & (yy < 315)).astype(F32); x = np.array(ini, float)
    for sg in (5, 2):
        Ab = np.stack([gaussian_filter(A[..., i], sg / 1.1) for i in range(4)], -1); Mb = np.stack([gaussian_filter(M[..., i], sg) for i in range(4)], -1)
        def f(p):
            s, r, cx, cy = p; dx, dy = xx - 212, yy - 160; c_, s_ = np.cos(r) / s, np.sin(r) / s; o = np.stack([map_coordinates(Ab[..., i], [cy - dx * s_ + dy * c_, cx + dx * c_ + dy * s_], order=1) for i in range(4)], -1); return float((w[..., None] * (o - Mb) ** 2).sum() / w.sum())
        x = minimize(f, x, method="Nelder-Mead", options=dict(initial_simplex=[x + d for d in ([0, 0, 0, 0], [.04, 0, 0, 0], [0, .04, 0, 0], [0, 0, 6, 0], [0, 0, 0, 6])], maxiter=160)).x
    return x.tolist()
def canon(a, p):
    s, r, cx, cy = p; c_, s_ = np.cos(r) / s, np.sin(r) / s; Y, X = (np.mgrid[0:N * K, 0:N * K].astype(F32) + .5) / K; dx, dy = X + OX - 212, Y + OY - 160
    o = np.stack([map_coordinates(a[..., i], [cy - dx * s_ + dy * c_ - .5, cx + dx * c_ + dy * s_ - .5], order=3, mode="constant") for i in range(4)], -1); return np.clip(o, 0, 1)
def amarelo(rgb): r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; return (g > .45) & (r > .35) & (b < .45 * g) & (g > r * .85)
def esverdeado(rgb): return (rgb[..., 1] > 1.25 * rgb[..., 2] + .02) & (rgb[..., 1] > .12)       # limão, inclusive na sombra
def poli(pts, pena=.35):
    s = 2; im = Image.new("L", (N * K * s,) * 2); ImageDraw.Draw(im).polygon([((x - OX) * K * s, (y - OY) * K * s) for x, y in pts], fill=255); m = np.asarray(im.resize((N * K,) * 2, Image.BOX), F32) / 255
    return gaussian_filter(m, pena * K) if pena else m
def salva(pasta, nome, rgb, al):
    Image.fromarray((np.dstack([np.clip(rgb, 0, 1), np.clip(al, 0, 1)]) * 255 + .5).astype(np.uint8), "RGBA").save(f"{pasta}/{nome}.png")
def cabeca_mascara():
    """Silhueta da cabeça pronta (mesmo espaço), no tamanho da tela das poses."""
    c = np.asarray(Image.open(RIG + "/camadas/cabeca.png"), F32)[..., 3] / 255; m = np.zeros((N * K, N * K), F32); x0 = -OX * K; m[:c.shape[0] - OY * K, x0:x0 + c.shape[1]] = c[OY * K:, :min(c.shape[1], N * K - x0)]; return m
def monta_pose(nome, cfg, reg):
    pasta = f"{SAI}/{nome}"; os.makedirs(pasta, exist_ok=True); o = canon(le(nome), reg); al = np.clip(o[..., 3], 0, 1); rgb = np.where(al[..., None] > .02, o[..., :3] / np.maximum(al, 1e-3)[..., None], 0); del o
    rgb = preenche(rgb, (al > .93).astype(F32)); al = np.clip((al - .08) / .88, 0, 1); yy = (np.arange(N * K, dtype=F32)[:, None] + .5) / K + OY
    # a arte termina num esfumado embaixo: estende a última linha firme para baixo (a bancada cobre)
    firme = al > .97; ult = np.where(firme.any(0), N * K - 1 - np.argmax(firme[::-1], 0), -1)
    xs_ = np.arange(N * K) / K + OX; lim = cfg.get("estende_x", (-1e9, 1e9))
    for x in np.where((ult > 0) & (xs_ >= lim[0]) & (xs_ <= lim[1]))[0]:
        u = ult[x] - 3 * K
        if u > 400 * K: rgb[u:, x] = rgb[u, x]; al[u:, x] = 1.
    cab = cabeca_mascara(); bx = binary_dilation(cab > .5, iterations=8 * K); fundo_cab = np.where(firme.any(1))[0]
    mov = np.zeros_like(al); info = {}; am = amarelo(rgb); cheio = np.zeros_like(al)
    for p, d in cfg["pecas"].items():
        pm = poli(d["poli"]); larga = gaussian_filter(binary_dilation(pm > .5, iterations=int(1.5 * K)).astype(F32), .35 * K) * ~(esverdeado(rgb) & (pm < .5))   # a borda iluminada da luva vem junto
        if d.get("sem_limao_ate"): tira = 1 - gaussian_filter((esverdeado(rgb) & (np.arange(N * K)[None, :] / K + OX < d["sem_limao_ate"])).astype(F32), .4 * K); larga = larga * tira; pm = pm * tira
        m = np.maximum(pm, larga) * al; mov = np.maximum(mov, m); cheio = np.maximum(cheio, (m > .3) * 1.) if d.get("cheio") else cheio; salva(pasta, p, rgb, m); info[p] = d["raiz"]
    vis = (al > .9) & (mov < .02) & ~bx; dentro = (binary_fill_holes(binary_closing(vis, iterations=6 * K)) | vis).astype(F32)
    dentro = np.maximum(dentro, binary_dilation(cheio > .3, iterations=K) * 1.)
    for p in cfg.get("sob", []): dentro = np.maximum(dentro, poli(p, .6))
    m2 = np.clip(gaussian_filter(mov, 1.2 * K) * 3., 0, 1); visf = vis & ~binary_dilation(mov > .02, iterations=3 * K); fonte = visf & ~binary_dilation(am | (rgb.min(-1) > .6), iterations=2 * K)
    corp = preenche(rgb, fonte.astype(F32))                                    # o limão nunca escorre para o tecido
    if cfg.get("doador"):                                                      # tecido real da quiz-motivos (mesmo registro), com a luz desta arte
        d = canon(le(cfg["doador"]), (1., 0., 212., 160.)); da = d[..., 3]; drgb = d[..., :3] / np.maximum(da, 1e-3)[..., None]
        bc = np.asarray(Image.open(RIG + "/camadas/braco.png"), F32)[..., 3] / 255; cob = np.zeros_like(da); x0 = -OX * K; cob[:bc.shape[0], x0:x0 + bc.shape[1]] = bc[:, :min(bc.shape[1], N * K - x0)]
        dv = (da > .97) & ~binary_dilation(amarelo(drgb) | (cob > .05), iterations=3 * K) & (yy < cfg["doador_ate"]); ok = (fonte & dv).astype(F32)
        corr = np.stack([gaussian_filter(c, 5 * K) for c in np.moveaxis(preenche(rgb - drgb, ok), -1, 0)], -1); usa = gaussian_filter((dv & ~vis).astype(F32), .8 * K)[..., None]
        corp = corp * (1 - usa) + np.clip(drgb + corr, 0, 1) * usa
    vis_ant = vis; vis = visf
    if cfg.get("grao"):                                                        # grão do tecido: o detalhe fino de um trecho limpo do peito, espelhado em mosaico
        x0, y0, x1, y1 = [int(round((v - o) * K)) for v, o in zip(cfg["grao"], (OX, OY, OX, OY))]; hf = rgb - np.stack([gaussian_filter(c, 1.2 * K) for c in np.moveaxis(rgb, -1, 0)], -1)
        t = hf[y0:y1, x0:x1]; t = np.concatenate([t, t[:, ::-1]], 1); t = np.concatenate([t, t[::-1]], 0); reps = (-(-N * K // t.shape[0]), -(-N * K // t.shape[1]), 1); t = np.tile(t, reps)[:N * K, :N * K]
        corp = corp + t * gaussian_filter((~vis).astype(F32), .8 * K)[..., None]
    for p, borda in cfg.get("faixa", []):                                      # faixa limão que segue por baixo da mão: nítida, cor da própria faixa, contorno escuro
        fm = poli(p, .25) * (1 - vis); cor = preenche(rgb, (am & vis).astype(F32)); corp = corp * (1 - fm[..., None]) + cor * fm[..., None]
        im = Image.new("L", (N * K,) * 2); ImageDraw.Draw(im).line([((x - OX) * K, (y - OY) * K) for x, y in borda], fill=255, width=int(1.6 * K), joint="curve"); ln = gaussian_filter(np.asarray(im, F32) / 255, .35 * K) * (1 - vis)
        corp = corp * (1 - ln[..., None]) + np.array([.035, .04, .03], F32) * ln[..., None]
    vis = visf; corp = np.where(vis[..., None], rgb, corp); ac = al * (1 - m2) + dentro * m2
    # sob a cabeça: sombra do queixo no colarinho; acima dele, nada (a cabeça pronta cobre)
    sombra = np.array([.050, .050, .060], F32); gola = gaussian_filter(bx.astype(F32), 2 * K); corp = corp * (1 - gola[..., None]) + sombra * gola[..., None]
    tem = (cab > .5).any(0); hb = np.where(tem, N * K - 1 - np.argmax((cab > .5)[::-1], 0), -1) / K + OY       # pé da cabeça por coluna
    ac = ac * np.where(bx, (yy > hb[None, :] - 5) & tem[None, :], 1.) * (yy > 255)
    salva(pasta, "corpo", corp, ac); json.dump(dict(reg=reg, raiz=info, ox=OX, oy=OY, n=N), open(f"{pasta}/pose.json", "w")); print(nome, "pronto")
def monta_oculos(reg):
    """Armação da quiz-resumo, levada para os olhos da cabeça pronta. Só os aros: as lentes ficam vazias para os olhos aparecerem."""
    o = canon(le("resumo"), reg); a, b = np.array(OCULOS["esq"]), np.array(OCULOS["dir"]); A, B = np.array(OCULOS["alvo_esq"]), np.array(OCULOS["alvo_dir"]); v, w = b - a, B - A
    s = np.hypot(*w) / np.hypot(*v); r = np.arctan2(w[1], w[0]) - np.arctan2(v[1], v[0]); c_, s_ = np.cos(r), np.sin(r)
    aro = np.clip(sum(poli(p, .3) for p in OCULOS["aro"]), 0, 1) * (1 - np.clip(sum(poli(p, .3) for p in OCULOS["lente"]), 0, 1))
    Y, X = (np.mgrid[0:560 * K, 0:560 * K].astype(F32) + .5) / K; d = np.stack([X - A[0], Y - A[1]]) / s; px = a[0] + d[0] * c_ + d[1] * s_; py = a[1] - d[0] * s_ + d[1] * c_
    cv = lambda img: map_coordinates(img, [(py - OY) * K - .5, (px - OX) * K - .5], order=1, mode="constant")
    al = cv(aro); rgb = np.stack([cv(o[..., i] / np.maximum(o[..., 3], 1e-3)) for i in range(3)], -1)
    salva(SAI, "oculos", rgb, al); print("óculos pronto")
def monta_celular(larg=1300):
    """Celular grande: o mesmo aparelho do mm.celular, com a tela real 31-sistema-motor (v1.0.2) e a abertura (símbolo oficial no preto)."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilos_mm")); import mm
    app = mm.celular(mm.tela("31-sistema-motor"), larg); app.save(f"{SAI}/cel_app.png")
    preto = Image.new("RGB", (mm.TELA_W, mm.TELA_H), (0, 0, 0)); s = Image.open(os.path.join(mm.ASSETS, "simbolo-branco.png")).convert("RGBA"); k = mm.TELA_W * .56 / s.width; s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
    preto.paste(s, ((mm.TELA_W - s.width) // 2, (mm.TELA_H - s.height) // 2), s); mm.celular(preto, larg).save(f"{SAI}/cel_logo.png"); print("celular", app.size, app.size[1] / app.size[0])
if __name__ == "__main__" and "celular" in sys.argv: monta_celular(); sys.exit()
if __name__ == "__main__":
    os.makedirs(SAI, exist_ok=True)
    for n, c in POSES.items():
        r = registra(n, c["ini"]); print(n, np.round(r, 4)); monta_pose(n, c, r)
        if n == "resumo": monta_oculos(r)
