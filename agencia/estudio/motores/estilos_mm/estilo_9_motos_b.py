#!/usr/bin/env python3
"""Motos dos episódios 02 a 06 do Desafio do ronco, na mesma técnica do estilo_9_motos.py (perfil direito, em mm, luz por código).

    python -X utf8 estilo_9_motos_b.py [nome ...] [--pano]   -> folha em _tmp/estilo_9b/

Sem marca e sem logo: cada desenho imita só o TIPO da moto do áudio (motor, rodas, tanque, escape certos para ela).
Peças comuns viram funções (motores, rodas, frentes, bancos); cada moto é a combinação. EPISODIOS diz as 5 motos de cada um.
"""
import math, os, sys
import numpy as np
import estilo_9_motos as em
from estilo_9_motos import (M, BORRACHA, FOSCO, PRETO, MOTOR, FERRO, ALU, ALU_CLARO, CROMO, CROMO_ESC, COURO, VIDRO, OURO, LENTE, LENTE_V, LENTE_A,
                            pintura, curva, tampa, recheio, optica, fundo_vao)
FURO = M((.01, .01, .012), 1, .1, .3)
BEGE = M((.30, .20, .115), 1.0, .34, .22, grao=.10)


# ---------- motores (vistos do lado direito) ----------
def carter(A, mat=MOTOR): A.poli([(545, 450), (660, 505), (860, 500), (965, 400), (950, 262), (860, 200), (600, 196), (530, 300)], mat, 24, 16)
def embreagem(A, c, r, a=ALU, b=ALU_CLARO, n=8):
    A.disco(c, r, a, 26, ao=.85, ao_r=18); A.disco(c, r * .76, b, 14, ao=.4); A.anel(c, r * .52, 5, FERRO, ao=.2)
    for i in range(n): t = i * 2 * math.pi / n; A.parafuso((c[0] + r * .88 * math.cos(t), c[1] + r * .88 * math.sin(t)), 6)
def mono(A, ang=10, n=8, w=180, alto=0, cab=ALU, cil=FERRO, bloco=MOTOR):
    """um cilindro só, em pé (ou deitado para a frente com ang grande)."""
    carter(A, bloco); a = math.radians(ang); u = np.array((math.sin(a), math.cos(a))); o = np.array((770 - 40 * math.sin(a), 455.))
    A.aletas(o + u * (85 + alto / 2), w, 150 + alto, ang, n, cil, MOTOR); A.aletas(o + u * (190 + alto), w * 1.05, 62, ang, 3, cab, MOTOR); v = np.array((u[1], -u[0])); c = o + u * (240 + alto)
    A.poli([tuple(c + v * x + u * y) for x, y in ((-80, -18), (-70, 34), (0, 50), (70, 34), (80, -18))], cab, 18, 10); [A.parafuso(tuple(c + v * x + u * 8), 8) for x in (-48, 48)]
    embreagem(A, (680, 368), 116); A.disco((868, 342), 58, ALU, 18, ao=.8); A.disco((868, 342), 36, ALU_CLARO, 10, ao=.4); return tuple(o + u * (205 + alto) + v * 78)
def linha(A, canos, ang=10, cil=FERRO, cab=ALU, n=8, w=250, cor=CROMO, r=18, bloco=MOTOR, boca=(780, 138), redonda=True, liso=False):
    """motor em linha: do lado aparece um bloco só; quem conta os cilindros são os canos."""
    carter(A, bloco)
    if liso: A.barra((790, 470), (826, 650), w * .92, bloco, 26); A.barra((800, 560), (812, 566), w * .9, FERRO, 4)
    else: A.aletas((812, 552), w, 130, ang, n, cil, MOTOR)
    A.aletas((832, 650), w + 12, 56, ang, 3, cab, MOTOR); A.poli([(706, 676), (716, 752), (820, 776), (950, 748), (968, 680), (840, 664)], cab, 22, 14); [A.parafuso(q, 8) for q in ((738, 704), (840, 694), (940, 704))]
    if redonda: A.disco((944, 716), 30, ALU_CLARO, 12)
    embreagem(A, (690, 368), 118, *((ALU, ALU_CLARO) if cab is not MOTOR else (FERRO, MOTOR))); A.disco((870, 342), 62, ALU if cab is not MOTOR else FERRO, 18, ao=.8); A.disco((870, 342), 40, ALU_CLARO if cab is not MOTOR else MOTOR, 10, ao=.4)
    A.barra((560, 640), (690, 655), 50, FERRO, 12); A.disco((640, 640), 34, FERRO, 12); passo = {4: 30, 3: 42, 2: 60}[canos]
    for i in range(canos):
        dx = passo * i; A.tubo([(960 - i * 6, 655 - i * 10), (1048 - dx * .8, 610 - i * 12), (1064 - dx, 450), (1018 - dx, 275), (920 - dx * .9, 168 - i * 2), boca], r, cor, ao=.8, ao_r=8); A.disco((962 - i * 8, 652 - i * 10), r + 6, ALU, 8, ao=.5)
def v45(A, cor=CROMO, filtro=True, cil=ALU):
    """V2 de custom: dois cilindros grandes a 45 graus, varetas e filtro redondo."""
    A.poli([(560, 400), (640, 450), (800, 470), (985, 440), (1050, 330), (1010, 215), (880, 170), (640, 168), (540, 230)], MOTOR, 22, 14)
    for ang, fx in ((-22.5, -1), (22.5, 1)):
        a = math.radians(ang); u = np.array((math.sin(a), math.cos(a))); v = np.array((u[1], -u[0])); o = np.array((815, 292.))
        A.aletas(o + u * 208, 196, 150, ang, 8, cil, MOTOR); A.aletas(o + u * 312, 220, 62, ang, 3, ALU_CLARO, MOTOR, esp=.6)
        A.poli([tuple(o + u * t + v * l) for t, l in ((340, -112), (388, -104), (418, -62), (422, 30), (398, 96), (345, 108))], cor, 20, 12); [A.parafuso(tuple(o + u * 362 + v * l), 8, CROMO) for l in (-78, 0, 78)]
        for l in (-22, 18): A.tubo([o + u * 60 + v * l * 1.2, o + u * 338 + v * (l - 14 * fx)], 9, CROMO, ao=.7)
    A.poli([(640, 402), (770, 432), (915, 415), (985, 350), (960, 272), (850, 232), (700, 232), (620, 300)], cor, 18, 14); [A.parafuso(q, 7, CROMO) for q in ((660, 380), (770, 412), (905, 396), (960, 330), (850, 250), (700, 252))]
    A.disco((760, 322), 50, CROMO, 14); A.disco((760, 322), 33, PRETO, 8)
    if filtro: A.poli([(730, 660), (815, 690), (900, 660), (915, 600), (880, 530), (815, 510), (745, 530), (715, 600)], CROMO, 24, 16, ao=.85, ao_r=20); A.disco((815, 600), 46, PRETO, 10)
def v90(A, cor=FERRO, ar=False, capa=MOTOR):
    """dois em V a 90 graus: um cilindro quase deitado para a frente, o outro em pé para trás."""
    A.poli([(540, 440), (640, 500), (800, 500), (900, 430), (930, 320), (860, 215), (620, 200), (530, 300)], MOTOR, 24, 16)
    for ang, o, h in ((-14, (668, 470), 160), (74, (860, 400), 170)):
        a = math.radians(ang); u = np.array((math.sin(a), math.cos(a))); v = np.array((u[1], -u[0])); o = np.array(o, float)
        if ar: A.aletas(o + u * 90, 190, h, ang, 9, cor, MOTOR)
        else: A.barra(o, o + u * h, 172, cor, 26)
        c = o + u * (h + 34); A.poli([tuple(c + v * x + u * y) for x, y in ((-104, -34), (-100, 34), (-50, 62), (54, 62), (100, 34), (104, -34))], cor, 22, 14); A.disco(tuple(c + u * 6 + v * 30), 44, capa, 14, ao=.6); A.disco(tuple(c + u * 6 - v * 44), 34, capa, 12, ao=.6); [A.parafuso(tuple(c + v * x + u * 40), 7) for x in (-70, 70)]
        A.barra(o + u * 20 - v * 6, c - u * 10 - v * 6, 64, capa, 18, ao=.7)
    embreagem(A, (700, 352), 112, FERRO, MOTOR); A.disco((700, 352), 40, ALU, 12)
def boxer(A, tampa_=ALU):
    """boxer: o cilindro sai de lado, apontado para quem olha; a tampa do cabeçote é a primeira coisa que se vê."""
    A.poli([(520, 470), (620, 560), (880, 570), (990, 470), (980, 280), (880, 220), (620, 215), (520, 310)], MOTOR, 26, 18); A.poli([(870, 560), (960, 530), (1000, 430), (990, 320), (930, 270), (900, 420)], FERRO, 20, 10)
    for i in range(6): k = 1 - i * .03; A.poli([(800 + x * k, 400 + y * k - i * 2) for x, y in ((-190, -60), (-170, 72), (-90, 110), (110, 110), (180, 60), (186, -70), (110, -112), (-110, -112))], FERRO if i % 2 else MOTOR, 8, ao=.7, ao_r=7)
    A.poli([(640, 360), (652, 450), (720, 492), (890, 490), (956, 440), (958, 350), (892, 308), (708, 306)], tampa_, 34, 30, ao=.95, ao_r=20, sulcos=[(curva([(690, 430), (800, 446), (915, 428)], False), 6, 7), (curva([(690, 365), (800, 352), (915, 366)], False), 6, 7)]); [A.parafuso(q, 10) for q in ((668, 400), (800, 400), (932, 394))]
    A.tubo([(900, 310), (930, 220), (840, 160), (600, 160), (470, 200)], 22, CROMO, ao=.8)
def dois_tempos(A, cor=ALU):
    """2 tempos: cilindro baixo de aletas largas, cabeçote raiado e nenhuma válvula."""
    A.poli([(520, 440), (620, 490), (860, 470), (950, 380), (930, 270), (820, 205), (600, 205), (515, 300)], ALU, 30, 20); A.aletas((760, 545), 220, 160, 12, 9, cor, MOTOR, esp=.45); A.aletas((785, 655), 190, 60, 12, 5, ALU_CLARO, MOTOR, esp=.4); A.tubo([(794, 682), (806, 734)], 11, BORRACHA)
    A.poli([(560, 400), (660, 446), (820, 428), (884, 350), (840, 262), (690, 236), (580, 290)], ALU_CLARO, 30, 22, ao=.6); A.disco((660, 345), 44, ALU, 12); [A.parafuso(q, 7) for q in ((590, 385), (800, 410), (850, 320), (720, 252))]; A.barra((560, 560), (650, 566), 60, FERRO, 14)


# ---------- rodas, quadro, escapes ----------
def rodas(A, E, D, R1, R2, tipo="liga", aro=FERRO, raio=ALU, n=5, d1=120, d2=148, pneu="rua", perfil=96):
    for c, R, d, g in ((E, R1, d1, 90), (D, R2, d2, 54)):
        A.roda(c, R, R - perfil, tipo, aro, raio, 0 if d < 0 else d, n, g, pneu)
        if d < 0: A.disco(c, -d, ALU, 18, ao=.6); A.disco(c, -d * .78, ALU_CLARO, 12, ao=.4)                  # freio a tambor
def berco(A, mat=PRETO):
    A.tubo([(1110, 880), (1048, 620), (1010, 300), (930, 178), (620, 170), (470, 250), (430, 420), (430, 660)], 17, mat); A.tubo([(1100, 840), (800, 760), (440, 690), (120, 730), (-90, 800)], 16, mat); fundo_vao(A, [(440, 720), (1040, 780), (1020, 420), (960, 220), (560, 200), (440, 380)])
def balanca(A, E, mat=PRETO):
    x, y = E; A.barra((-40, y), (470, 372), 54, mat, 16); A.barra((-56, y), (30, y + 4), 66, mat, 14); A.disco(E, 26, FERRO, 9)
def amort2(A, E, mola_=CROMO, capa=None):
    A.tubo([(262, 705), (72, E[1] + 78)], 15, CROMO); A.mola((240, 668), (98, E[1] + 124), 58, 10, mola_, 12)
    if capa: A.tubo([(262, 705), (178, 560)], 33, capa)
    A.disco((266, 712), 20, FERRO, 8); A.disco((70, E[1] + 74), 20, FERRO, 8)
def ponteira(A, p0, p1, r, mat=CROMO, ponta=None, boca=30):
    """ponteira reta de p0 até p1, com fecho e furo de saída."""
    a, b = np.array(p0, float), np.array(p1, float); u = (b - a) / np.linalg.norm(b - a); A.tubo([a, a + u * 90], r * .62, mat, r, ao=.8); A.tubo([a + u * 90, b], r, mat, ao=.85, ao_r=18); A.tubo([b - u * 4, b + u * 44], r, ponta or mat, r * .80); A.disco(tuple(b + u * 50), boca * .62, FURO, 5, ao=.3)
def pedal(A, c=(440, 330)): A.poli([(c[0] - 60, c[1] + 140, 1), (c[0] + 30, c[1] + 150, 1), (c[0] + 30, c[1] + 50), (c[0] - 10, c[1] - 30), (c[0] - 60, c[1] - 20), (c[0] - 50, c[1] + 60)], ALU, 12, 6); A.tubo([(c[0] - 30, c[1] - 8), (c[0] + 60, c[1] - 12)], 13, FOSCO)


# ---------- frentes ----------
def farol_redondo(A, c=(1245, 862), r=104, casco=PRETO):
    x, y = c; A.poli([(x - 75, y + r * .96), (x - 13, y + r), (x + 17, y), (x - 11, y - r), (x - 73, y - r * .94), (x - 119, y)], casco, 44, 28); A.forma([("poli", curva([(x - 13, y + r), (x + 27, y + r * .75), (x + 43, y), (x + 29, y - r * .75), (x - 11, y - r * 1.02), (x + 1, y)]), 1)], CROMO, 14, 6)
    A.poli([(x + 1, y + r * .85), (x + 31, y + r * .6), (x + 45, y), (x + 33, y - r * .62), (x + 3, y - r * .85), (x + 11, y)], LENTE, 16, 12, emis=.8); optica(A, (x + 27, y), 12, r * .56); A.farol = (x + 7, y)
def relogio(A, c=(1130, 1014), n=2, r=38):
    for i in range(n): q = (c[0] + 44 * i, c[1] + 8 * i); A.disco(q, r, CROMO, 12, ao=.6); A.disco(q, r * .75, PRETO, 4, ao=0)
def guidao(A, tipo="alto", mat=CROMO):
    if tipo == "alto": q, p = [(1118, 965), (1105, 1050), (1040, 1100), (910, 1066)], [(1030, 1098), (900, 1062)]
    elif tipo == "baixo": q, p = [(1118, 965), (1110, 1030), (1050, 1060), (930, 1030)], [(1040, 1060), (918, 1026)]
    elif tipo == "puxado": q, p = [(1118, 965), (1120, 1070), (1060, 1140), (860, 1076)], [(1000, 1124), (848, 1070)]
    elif tipo == "chifre": q, p = [(1118, 965), (1150, 1150), (1118, 1290), (960, 1250)], [(1090, 1290), (946, 1244)]
    A.tubo(q, 12, mat); A.tubo(p, 18, BORRACHA); b = p[0]; A.barra((b[0] + 22, b[1] + 16), (b[0] + 8, b[1] - 30), 34, FOSCO, 10); A.tubo([(b[0] + 32, b[1] + 6), (b[0] - 60, b[1] - 30), (p[1][0] + 12, p[1][1] - 34)], 6, ALU_CLARO); return b
def frente(A, D, gx=1124, gy=962, r=27, inv=False, sup=CROMO, inf=ALU_CLARO, corte=.5, sanf=False, pinca=True, capa=None):
    A.garfo((gx, gy), D, r, inv, sup, inf, corte, sanf)
    if capa: a, b = np.array((gx, gy), float), np.array(D, float); A.tubo([a + (b - a) * .10, a + (b - a) * .50], r * 1.35, capa)
    if pinca: A.pinca(D, 158, 122, FERRO)
    A.barra((gx - 12, gy - 82), (gx + 76, gy - 44), 40, PRETO, 12); A.barra((gx + 26, gy - 197), (gx + 114, gy - 158), 40, PRETO, 12)
def paralama(A, D, R, P, ini=200, fim=48, esp=34, filete=None, folga=22):
    """para-lama em arco colado no pneu: de 'ini' graus (atrás) até 'fim' (na frente)."""
    t = np.radians(np.linspace(ini, fim, 26)); r0 = R + folga; w = esp * np.clip(np.minimum(np.linspace(0, 6, 26), np.linspace(6, 0, 26)) + .35, 0, 1); ex = [(D[0] + (r0 + k) * math.cos(a), D[1] + (r0 + k) * math.sin(a)) for a, k in zip(t, w)]; de = [(D[0] + (r0 - 6) * math.cos(a), D[1] + (r0 - 6) * math.sin(a)) for a in t[::-1]]
    A.poli(ex + de, P, 18, 12, reto=True, tinta=[([("tubo", np.array([(D[0] + (r0 + esp * .45) * math.cos(a), D[1] + (r0 + esp * .45) * math.sin(a)) for a in t]), 5, 1)], filete)] if filete else ())
def pisca(A, p0, p1, r=20): A.tubo([p0, p1], 7, CROMO); A.disco(p1, r, LENTE_A, 12)
def lanterna(A, c, w=52, h=72, mat=LENTE_V): x, y = c; A.poli([(x - w, y), (x - w * .3, y + h / 2, 1), (x, y + h / 2 - 4, 1), (x, y - h / 2, 1), (x - w * .7, y - h / 2 + 4)], mat, 14, 6)


# ---------- tanques e bancos ----------
GOTA = [(470, 772), (510, 868), (620, 950), (780, 985), (940, 965), (1050, 905), (1086, 830), (1060, 762), (940, 742), (760, 752), (600, 742), (500, 742)]
RETO = [(468, 765), (492, 862), (590, 935), (760, 962), (960, 955), (1070, 905), (1092, 830), (1060, 758), (900, 735), (700, 738), (520, 735)]
LAGRIMA = [(500, 740), (600, 826), (740, 920), (880, 962), (1010, 962), (1066, 915), (1070, 835), (1020, 775), (860, 755), (680, 732), (560, 722)]
MUSCULO = [(470, 772), (520, 880), (640, 970), (800, 1002), (960, 972), (1080, 900), (1112, 820), (1050, 742), (900, 712), (740, 742), (600, 735), (500, 736)]
def tanque(A, pts, P, tinta=(), tp=(740, 978), ang=8, joelho=False, sulcos=()):
    tampa(A, tp, 66, ang); A.poli(pts, P, 52, 76, tinta=tinta, sulcos=sulcos)
    if joelho: A.poli([(520, 780), (570, 856), (680, 876), (742, 820), (690, 772), (580, 758)], BORRACHA, 14, 10, ao=.4, sulcos=[([(560 + 30 * i, 775), (590 + 30 * i, 862)], 4, 4) for i in range(5)])
def faixa(c, z, y0=812, y1=782, e=9): return ([("tubo", curva([(480, y0), (680, y0 + 48), (860, y0 + 56), (1000, y0 + 34), (1090, y1 + 30)], False), e, 1)], z)
def banco_reto(A, mat=COURO, n=6, alto=0, corcova=False):
    A.poli([(-170, 892), (-150, 930 + alto), (0, 930 + alto), (200, 900 + alto * .5), (320, 846), (430, 830), (500, 842, 1), (498, 772, 1), (380, 766), (200, 806), (0, 850), (-150, 866)], mat, 26, 16, sulcos=[(curva([(88 * i - 110, 926 - 10 * max(0, i - 2) + alto * .6), (88 * i - 104, 862 - 12 * max(0, i - 1))], False), 5, 6) for i in range(n)])
    if corcova: A.poli([(-186, 900), (-140, 978), (-40, 975), (20, 920), (-60, 896)], mat, 20, 12)
def banco_duas(A, mat=COURO): A.poli([(-110, 952), (40, 962), (170, 905), (290, 832), (420, 800), (510, 830, 1), (502, 766, 1), (380, 758), (230, 796), (80, 866), (-70, 916)], mat, 26, 16, sulcos=[(curva([(170, 896), (190, 830)], False), 5, 6)])
def rabeta(A, P, Z=None, luz=True):
    A.poli([(-120, 800), (-210, 720), (-300, 560, 1), (-266, 540, 1), (-170, 650), (-20, 700), (200, 712), (220, 780)], FOSCO, 14, 6)
    A.poli([(-262, 800, 1), (-250, 858), (-140, 876), (40, 846), (230, 800), (420, 770), (440, 712, 1), (260, 706), (60, 742), (-120, 776), (-240, 776, 1)], P, 28, 24, tinta=[([("tubo", curva([(-240, 812), (60, 778), (260, 738), (440, 728)], False), 9, 1)], Z)] if Z else ())
    if luz: lanterna(A, (-246, 820))
def lateral(A, P, Z=None): A.poli([(330, 700), (470, 742), (540, 690), (520, 560), (430, 520), (350, 580)], P, 20, 18, tinta=[([("tubo", curva([(345, 640), (440, 660), (530, 640)], False), 12, 1)], Z)] if Z else ())


# ====================================================================================================================
def rua(S=1.0, cor=(.55, .03, .028)):
    """street pequena: um cilindro, rodas finas de liga, bolhinha e escape longo."""
    A = em.Arte(S); P = pintura(cor); E, D = (0, 300), (1330, 300); A.garfo((1100, 950), (1316, 300), 20, False, CROMO, ALU)
    rodas(A, E, D, 300, 300, "liga", PRETO, MOTOR, 6, -78, 124, perfil=76); berco(A); balanca(A, E); amort2(A, E, PRETO); recheio(A, (480, 440, 720, 720), 16, 5); sai = mono(A, 12, 7, 164, 0, FERRO, FERRO)
    A.tubo([sai, (950, 620), (965, 420), (880, 210), (700, 165), (480, 175)], 19, CROMO, ao=.8); ponteira(A, (500, 176), (-150, 268), 44, PRETO, ALU); A.barra((330, 262), (60, 300), 46, CROMO, 10, sulcos=[([(310, 264), (80, 297)], 12, 5)]); pedal(A, (420, 300))
    rabeta(A, P); A.tubo([(-200, 900), (-230, 960), (-60, 950), (80, 900)], 11, PRETO); banco_reto(A, n=2); lateral(A, P, (.75, .78, .82))
    tanque(A, MUSCULO, P, [([("poli", curva([(540, 800), (760, 850), (1090, 838), (1040, 760), (800, 770)]), 1)], (.03, .03, .035))], (740, 994))
    A.poli([(960, 815, 1), (1110, 850), (1180, 770), (1130, 640, 1), (1060, 660), (990, 730)], P, 22, 20, sulcos=[(curva([(1010, 770), (1140, 780)], False), 4, 5)])
    paralama(A, D, 300, P, 178, 42, 30); frente(A, D, 1110, 950, 23)
    A.poli([(1150, 930, 1), (1180, 1050), (1216, 1062), (1270, 960, 1), (1220, 930)], VIDRO, 8, 8, ao=.2); A.poli([(1130, 930), (1220, 960), (1290, 900), (1312, 820), (1270, 745, 1), (1180, 760), (1130, 840)], P, 30, 22); A.poli([(1236, 905), (1285, 885), (1302, 820), (1270, 770), (1226, 790)], LENTE, 16, 12, emis=.7); optica(A, (1264, 840), 22, 40); A.farol = (1285, 838)
    b = guidao(A, "alto", FOSCO); A.retrovisor((b[0], b[1]), (b[0] - 40, b[1] + 130), 100, 62, 14); pisca(A, (1180, 770), (1206, 730), 17); pisca(A, (-120, 790), (-136, 744), 16); return A.final()

def super_(S=1.0, cor=(.10, .52, .05), G=(.02, .022, .028)):
    """esportiva de pista: carenagem bicuda, rabeta alta e fina, ponteira curta."""
    A = em.Arte(S); P = pintura(cor, 1.1, .05); E, D = (0, 312), (1400, 300); A.farol = (1478, 800); A.garfo((1170, 850), (1386, 300), 27, True, OURO, CROMO)
    rodas(A, E, D, 312, 300, "liga", PRETO, MOTOR, 5, 108, 156); fundo_vao(A, [(300, 690), (560, 640), (950, 700), (1130, 820), (1200, 600), (1000, 170), (420, 160), (260, 420)])
    A.poli([(-58, 345), (120, 400), (420, 450), (520, 380), (470, 270), (120, 262), (-58, 280)], ALU, 22, 16, sulcos=[(curva([(40, 328), (420, 372)], False), 24, 7)]); A.disco(E, 27, FERRO, 9); A.poli([(320, 620), (480, 700), (620, 560), (600, 330), (500, 200), (390, 260), (420, 440)], MOTOR, 26, 14); A.mola((470, 620), (430, 420), 54, 7, OURO, 12)
    A.tubo([(680, 160), (520, 180), (420, 250)], 34, CROMO_ESC, ao=.8); A.poli([(380, 210), (440, 300), (380, 390), (60, 520), (6, 480), (10, 390), (60, 350), (280, 218)], PRETO, 46, 30, ao=.9, ao_r=20); A.poli([(64, 522, 1), (0, 494), (-6, 400), (54, 350, 1), (84, 440)], ALU_CLARO, 20, 10); A.disco((14, 444), 24, FURO, 5)
    A.poli([(-60, 880), (-170, 760), (-250, 600, 1), (-222, 590, 1), (-130, 720), (20, 820)], FOSCO, 12, 4)
    A.poli([(-250, 1010, 1), (-120, 1010), (60, 950), (240, 840), (420, 720), (470, 600), (420, 560, 1), (300, 680), (80, 810), (-100, 900), (-240, 975, 1)], P, 34, 30, tinta=[([("poli", curva([(-100, 910), (90, 830), (320, 690), (440, 570), (470, 620), (330, 740), (90, 870)]), 1)], G)]); lanterna(A, (-200, 990), 50, 34)
    A.poli([(-90, 1010), (20, 1010), (110, 950), (40, 940), (-80, 980)], COURO, 18, 10); A.poli([(160, 872), (260, 850), (380, 800), (510, 790), (500, 730), (400, 716), (250, 780)], COURO, 22, 14)
    tampa(A, (760, 956), 62, 2, FERRO); A.poli([(480, 745), (530, 850), (640, 935), (780, 962), (920, 930), (1050, 860), (1090, 790), (960, 690), (780, 610), (640, 560), (540, 600)], P, 60, 80, tinta=[([("poli", curva([(520, 660), (700, 730), (960, 780), (1090, 790), (900, 660), (640, 560)]), 1)], G)])
    A.poli([(540, 570), (680, 590), (860, 680), (1040, 800), (1130, 800), (1080, 700), (900, 590), (700, 480), (590, 470)], ALU, 22, 12)
    A.pinca(D, 172, 132, FERRO); A.garfo((1178, 835), D, 29, True, OURO, CROMO, .62); paralama(A, D, 300, P, 170, 32, 34)
    corpo = [(660, 520, 1), (800, 640), (960, 740), (1080, 860), (1180, 990), (1260, 990), (1390, 920), (1530, 800), (1560, 740, 1), (1480, 690), (1360, 660), (1262, 580), (1180, 440), (1130, 300), (1050, 180), (920, 118), (700, 112), (520, 150), (400, 215, 1), (520, 290), (610, 380)]
    A.poli(corpo, P, 66, 96, ao=.85, ao_r=26, sulcos=[(curva([(1060, 850), (1200, 800), (1360, 790), (1540, 760)], False), 5, 7), (curva([(660, 520), (860, 500), (1040, 560), (1200, 660), (1380, 668)], False), 5, 7)],
           tinta=[([("poli", curva([(560, 350), (800, 400), (1000, 350), (1170, 420), (1120, 280), (1000, 120), (640, 90), (380, 210)]), 1)], G), ([("poli", curva([(1080, 850), (1240, 900), (1420, 870), (1540, 780), (1350, 800), (1180, 800)]), 1)], G)])
    esc = M((.008, .010, .016), 1, .25, .2); A.poli([(960, 590), (1060, 690), (1120, 680), (1110, 570), (1030, 440), (960, 430), (1000, 520)], esc, 12, -14, ao=0); A.poli([(790, 260), (930, 270), (1010, 310), (980, 230), (860, 196), (770, 206)], esc, 10, -8, ao=0); [A.parafuso(q, 9, FERRO) for q in ((720, 500), (1160, 620), (640, 180), (1060, 250), (940, 690))]
    A.poli([(1380, 890), (1500, 800), (1530, 760, 1), (1430, 760), (1350, 800), (1340, 860)], LENTE, 18, 14, emis=.7); optica(A, (1436, 820), 34, 20)
    A.poli([(1160, 970, 1), (1070, 1080), (1130, 1106), (1270, 1040), (1370, 936, 1), (1270, 975)], VIDRO, 14, 18, ao=.2); A.tubo([(1072, 1082), (1130, 1106), (1270, 1041), (1368, 938)], 5, FOSCO, ao=0)
    A.tubo([(1165, 900), (1090, 908), (990, 870)], 12, FOSCO); A.tubo([(1090, 908), (980, 866)], 18, BORRACHA); A.poli([(1080, 1030), (1100, 1086), (1190, 1094), (1236, 1050), (1190, 1014)], PRETO, 20, 14, ao=.7); pedal(A, (450, 400)); return A.final()

def cruiser(S, P, Z, motor, farol, guid, tanq=LAGRIMA, pneu_t=305, saco=False, longa=0, banco="solo", rd=("liga", CROMO, CROMO_ESC, 9), bar=CROMO):
    """base das customs: banco baixo, garfo inclinado, para-lamas cheios."""
    A = em.Arte(S); E, D = (0, 305), (1500 + longa, 315); rt, aro, raio, n = rd; A.garfo((1130, 965), (D[0] - 14, D[1]), 25, False, CROMO, ALU); rodas(A, E, D, pneu_t, 315, rt, aro, raio, n, 130, 146, perfil=92)
    A.tubo([(1140, 900), (1085, 620), (1062, 270), (985, 165), (620, 160), (420, 190)], 17, PRETO); A.tubo([(1150, 870), (900, 770), (560, 700), (300, 640), (120, 610)], 16, PRETO); fundo_vao(A, [(540, 690), (1080, 780), (1060, 260), (960, 190), (480, 200), (430, 420)]); A.barra((-30, 305), (480, 318), 50, PRETO, 14); A.disco(E, 30, CROMO, 10)
    recheio(A, (470, 400, 900, 700), 16, 14); motor(A)
    paralama(A, E, pneu_t, P, 160, 18, 44, Z); lanterna(A, (-318, 500), 46, 70); A.barra((-60, 628), (290, 640), 36, bar, 10)
    if not saco: A.tubo([(215, 640), (60, 380)], 15, CROMO); A.mola((204, 620), (86, 428), 52, 10, PRETO, 12); A.poli([(330, 640, 1), (540, 680, 1), (530, 560), (500, 470, 1), (380, 462), (322, 520)], P, 20, 16)
    if banco == "solo": A.poli([(150, 742), (205, 800), (290, 792), (370, 742), (470, 742), (560, 780, 1), (600, 750), (575, 700, 1), (420, 686), (240, 696), (150, 712)], COURO, 34, 20)
    else: A.poli([(-190, 770), (-170, 846), (-30, 856), (100, 820), (190, 770), (330, 735), (470, 742), (570, 790, 1), (600, 748), (570, 700, 1), (400, 682), (200, 690), (0, 700), (-150, 720)], COURO, 34, 22, sulcos=[(curva([(190, 770), (200, 700)], False), 6, 8)])
    tanque(A, tanq, P, Z and [faixa(0, Z, 770, 800, 8)] or (), (860, 962), 6); paralama(A, D, 315, P, 176, 40, 40, Z); frente(A, D, 1138, 965, 28, False, CROMO, ALU_CLARO, .47); farol(A); b = guidao(A, guid, bar); A.retrovisor(b, (b[0] - 20, b[1] + 100), 96, 60, 12, CROMO_ESC)
    A.barra((915, 205), (1035, 222), 18, CROMO, 8); A.tubo([(990, 235), (1070, 240)], 14, FOSCO); pisca(A, (1180, 780), (1222, 750)); return A

def rocket(S=1.0):
    """musculosa de três cilindros: motor enorme com três canos grossos, dois faróis e pneu traseiro gordo."""
    def motor(A):
        linha(A, 3, cil=FERRO, cab=CROMO, w=330, r=27, boca=(700, 150), liso=True); A.poli([(1060, 740, 1), (1140, 700, 1), (1100, 400, 1), (1030, 420, 1)], FOSCO, 8, sulcos=[([(1044, 450 + i * 18), (1104, 442 + i * 18)], 4, 4) for i in range(14)])
        for i in range(3): dx = 46 * i; A.tubo([(960 - i * 8, 650 - i * 10), (1060 - dx, 590 - i * 14), (1070 - dx, 430), (1010 - dx, 250), (880 - dx, 160), (660, 148)], 26, CROMO, ao=.85, ao_r=11)
        ponteira(A, (640, 150), (-120, 190), 54, CROMO)
    def farol(A): farol_redondo(A, (1222, 830), 78, CROMO); farol_redondo(A, (1262, 872), 88, CROMO)
    A = cruiser(S, pintura((.30, .012, .018), 1.1), (.70, .72, .76), motor, farol, "puxado", MUSCULO, 318, rd=("liga", PRETO, MOTOR, 5)); relogio(A, (1120, 1020), 2, 36); return A.final()

def touring(S=1.0):
    """estradeira americana: para-brisa, malas rígidas, para-lamas fundos e muito cromo."""
    def motor(A): v45(A); A.tubo([(1010, 560), (1062, 520), (1058, 380), (985, 232), (840, 172), (560, 162)], 24, CROMO, ao=.75); ponteira(A, (580, 160), (-260, 172), 42, CROMO)
    def farol(A):
        A.poli([(1080, 960), (1180, 1020), (1270, 1000), (1310, 900), (1290, 780), (1200, 740), (1120, 820)], CROMO, 44, 30); farol_redondo(A, (1290, 880), 92, CROMO); A.poli([(1150, 1010, 1), (1110, 1220), (1060, 1400), (1096, 1420), (1180, 1250), (1260, 1010, 1)], VIDRO, 10, 10, ao=.2); A.tubo([(1062, 1402), (1096, 1420), (1180, 1250), (1258, 1014)], 6, CROMO, ao=0); A.disco((1330, 745), 40, CROMO, 18); A.disco((1342, 745), 28, LENTE, 12, emis=.5)
    P = pintura((.016, .018, .024), 1.15); A = cruiser(S, P, (.55, .42, .20), motor, farol, "puxado", saco=True, banco="duplo", rd=("liga", CROMO, CROMO_ESC, 9))
    A.poli([(-300, 560), (-290, 690), (-180, 716), (150, 700), (300, 660), (310, 520), (230, 400), (-120, 380), (-260, 430)], P, 50, 46, ao=.9, ao_r=22, sulcos=[(curva([(-295, 620), (0, 636), (305, 596)], False), 5, 7)]); A.barra((-40, 560), (60, 562), 34, CROMO, 10); A.tubo([(-330, 400), (-150, 340), (200, 350), (330, 430)], 14, CROMO); return A.final()

def speed(S=1.0):
    """custom inglesa: dois em linha com cara de antigo, um cilindro em pé e dois canos cromados paralelos."""
    def motor(A):
        linha(A, 2, 6, CROMO_ESC, CROMO, 9, 230, CROMO, 24, boca=(700, 170)); ponteira(A, (640, 170), (-110, 186), 42, CROMO); ponteira(A, (600, 250), (-60, 272), 40, CROMO); A.tubo([(1000, 450), (940, 300), (820, 246), (600, 250)], 23, CROMO, ao=.7)
    return cruiser(S, pintura((.09, .10, .115), 1.1), (.62, .64, .68), motor, lambda A: farol_redondo(A, (1250, 890), 92, PRETO), "puxado", banco="duplo", rd=("raiada", CROMO, None, 0), bar=CROMO).final()

def chopper(S=1.0):
    """chopper dos anos 70: garfo comprido, tanquinho, guidão chifre e motor inglês de dois cilindros em pé."""
    A = em.Arte(S); P = pintura((.46, .085, .012), 1.15); E, D = (0, 320), (1550, 345); A.garfo((1106, 985), (1536, 345), 19, False, CROMO, CROMO); rodas(A, E, D, 320, 345, "raiada", CROMO, None, 0, -84, -52, perfil=74)
    A.tubo([(1120, 940), (1040, 620), (990, 260), (900, 180), (560, 180), (430, 250)], 15, P); A.tubo([(1110, 905), (800, 760), (500, 640), (200, 440), (0, 320)], 15, P); A.tubo([(430, 250), (200, 290), (0, 320)], 14, P); A.tubo([(430, 250), (470, 450), (480, 650)], 15, P); fundo_vao(A, [(520, 620), (960, 700), (960, 300), (880, 210), (560, 200), (500, 400)])
    A.poli([(430, 300), (560, 440), (900, 440), (960, 340), (900, 220), (620, 200), (460, 230)], ALU, 34, 22, ao=.8); A.disco((600, 320), 92, CROMO, 24, ao=.7); A.disco((850, 330), 70, CROMO, 20, ao=.7); A.aletas((740, 540), 240, 190, 0, 9, FERRO, MOTOR); A.aletas((740, 660), 250, 50, 0, 3, ALU, MOTOR); A.poli([(630, 690), (650, 740), (830, 740), (850, 690)], CROMO, 16, 10)
    for dx in (-70, 70): A.tubo([(740 + dx, 430), (740 + dx, 640)], 10, CROMO, ao=.6)
    A.disco((560, 540), 44, CROMO, 14); A.barra((570, 560), (640, 570), 50, FERRO, 12)
    for i in range(2): A.tubo([(850 - 20 * i, 660), (940 - 40 * i, 600 - 10 * i), (930 - 50 * i, 380 + 40 * i), (800, 232 + 58 * i), (400, 214 + 62 * i), (-150, 300 + 80 * i), (-330, 420 + 80 * i)], 24, CROMO, ao=.8, ao_r=12)
    [A.disco((-336, 424 + 80 * i), 14, FURO, 4, ao=.2) for i in range(2)]
    paralama(A, E, 320, P, 150, 22, 30, None, 12); lanterna(A, (-296, 560), 40, 60); A.tubo([(20, 680), (-40, 900), (-110, 1230), (-140, 1240), (-120, 900), (-60, 560)], 10, CROMO)
    A.poli([(-110, 980), (-70, 1000), (40, 780), (180, 720), (380, 700), (470, 740, 1), (480, 690), (380, 640), (160, 650), (20, 690), (-60, 820)], COURO, 26, 16, sulcos=[(curva([(60 + 90 * i, 770 - 30 * min(i, 2)), (70 + 90 * i, 660)], False), 5, 6) for i in range(4)])
    tampa(A, (850, 950), 54, 14); A.poli([(560, 740), (640, 830), (780, 920), (920, 960), (1030, 950), (1070, 890), (1040, 830), (900, 800), (720, 740), (600, 715)], P, 44, 60, tinta=[([("poli", curva([(640, 790), (800, 860), (980, 920), (1060, 890), (900, 850), (760, 780)]), 1)], (.95, .55, .08))])
    A.garfo((1124, 985), D, 22, False, CROMO, CROMO, .42); A.barra((1090, 900), (1190, 935), 34, CROMO, 12); A.barra((1130, 1000), (1060, 985), 34, CROMO, 12); farol_redondo(A, (1290, 850), 72, CROMO); guidao(A, "chifre"); A.tubo([(960, 210), (1040, 220)], 13, FOSCO); return A.final()

def classica_(S, P, Z, motor, rd, tanq=GOTA, banco=banco_reto, amort=CROMO, tinta=None, casco=PRETO, capa=None, guid="alto", relog=2, garfo_=(27, False, CROMO, ALU_CLARO, .50, False), D=(1400, 300), R=(312, 300), d=(120, 148), pneu="rua", lat=True, rab=None, joelho=False, farol=(1245, 862), fr=104, capam=None, para=True, sul=()):
    """base das motos de rua clássicas (e das retrôs de hoje)."""
    A = em.Arte(S); E = (0, R[0]); tipo, aro, raio, n, perfil = rd; r, inv, sup, inf, corte, sanf = garfo_; A.garfo((1112, 960), (D[0] - 14, D[1]), r - 3, inv, sup, inf); rodas(A, E, D, R[0], R[1], tipo, aro, raio, n, d[0], d[1], pneu, perfil); berco(A); balanca(A, E, ALU if amort is OURO else PRETO)
    if amort: amort2(A, E, amort, capam)
    recheio(A, (470, 440, 720, 740), 18, 33); motor(A); (rab or rabeta)(A, P, Z); banco(A)
    if lat: lateral(A, P, Z)
    tanque(A, tanq, P, tinta if tinta is not None else [faixa(0, Z)], joelho=joelho, sulcos=sul)
    if para: paralama(A, D, R[1], P if para is True else para, 182, 44, 32, Z if para is True else None)
    frente(A, D, 1124, 962, r, inv, sup, inf, corte, sanf, d[1] > 0, capa); farol_redondo(A, farol, fr, casco)
    if relog: relogio(A, n=relog)
    b = guidao(A, guid, FOSCO if amort is None or amort is OURO else CROMO); A.retrovisor(b, (b[0] - 60, b[1] + 112), 104, 70, 12, CROMO_ESC); pisca(A, (1168, 790), (1194, 757)); pisca(A, (-110, 790), (-122, 744), 18); return A

def cb750(S=1.0):
    def m(A): linha(A, 4); ponteira(A, (800, 138), (-190, 250), 46, CROMO); pedal(A)
    return classica_(S, pintura((.34, .016, .020)), (.80, .55, .16), m, ("liga", ALU, ALU_CLARO, 5, 92), RETO, casco=CROMO, farol=(1245, 862)).final()
def cb350(S=1.0):
    def m(A): linha(A, 2, 8, ALU, ALU, 9, 220, CROMO, 21, boca=(800, 160)); ponteira(A, (800, 158), (-170, 222), 44, CROMO); pedal(A)
    P = pintura((.62, .24, .02)); B = (.78, .78, .74); return classica_(S, P, B, m, ("raiada", CROMO, None, 0, 78), GOTA, tinta=[([("poli", curva([(470, 740), (500, 800), (700, 820), (900, 815), (1090, 800), (1050, 730), (700, 730)]), 1)], B)], capa=P, casco=P, d=(-86, -92), capam=P, garfo_=(24, False, CROMO, ALU, .5, False), para=CROMO, joelho=True).final()
LAGRIMA_INT = [(462, 752), (520, 850), (650, 940), (800, 972), (960, 958), (1060, 900), (1090, 826), (1050, 770), (880, 750), (680, 742), (540, 730)]
def _interceptor(S, m):
    return classica_(S, pintura((.62, .045, .020)), (.82, .84, .86), m, ("raiada", ALU, None, 0, 84), LAGRIMA_INT, banco=lambda A: banco_reto(A, COURO, 7, 6), amort=OURO, casco=CROMO, tinta=[([("poli", curva([(500, 760), (700, 860), (960, 880), (1090, 830), (1060, 780), (860, 790), (680, 775)]), 1)], (.80, .81, .80))], para=CROMO).final()
def nsu(S=1.0):
    """alemã de 1954: preta, aro fino, banco de molas, para-lamas fundos e freio a tambor."""
    def m(A): s = mono(A, 4, 9, 176, 10, ALU_CLARO, ALU, ALU); A.tubo([s, (940, 640), (960, 430), (880, 230), (700, 175), (560, 170)], 20, CROMO, ao=.8); ponteira(A, (570, 170), (-200, 210), 42, CROMO, None, 24); pedal(A, (430, 310)); A.poli([(400, 620), (470, 690), (600, 680), (620, 560), (520, 520), (410, 540)], P, 26, 18)
    def selim(A): [A.mola((x, 800), (x + 4, 720), 46, 5, CROMO, 9) for x in (150, 230)]; A.poli([(110, 820), (150, 872), (260, 862), (380, 826), (470, 838), (520, 820, 1), (500, 785), (380, 776), (220, 786)], COURO, 26, 16); A.poli([(-250, 850), (-230, 892), (-60, 892), (40, 862), (30, 826), (-100, 826), (-220, 826)], COURO, 22, 14)
    def rab(A, P_, Z): paralama(A, (0, 318), 318, P_, 178, 14, 44, Z); lanterna(A, (-330, 560), 34, 44)
    P = pintura((.016, .016, .018), 1.2); Z = (.72, .70, .62); return classica_(S, P, Z, m, ("raiada", CROMO, None, 0, 72), GOTA, banco=selim, amort=PRETO, rab=rab, casco=P, capa=P, capam=P, relog=0, guid="baixo", d=(-88, -88), R=(318, 310), D=(1360, 310), garfo_=(25, False, PRETO, PRETO, .5, False), lat=False, joelho=True).final()
def mz(S=1.0):
    """2 tempos do leste europeu: tanque quadradão, cilindro largo deitado e escape comprido baixo."""
    def m(A): dois_tempos(A); A.tubo([(860, 560), (960, 520), (960, 380), (870, 200), (680, 160), (520, 165)], 24, CROMO, ao=.8); ponteira(A, (540, 166), (-230, 214), 48, CROMO, None, 26); pedal(A, (430, 310))
    T = [(462, 765), (480, 890), (560, 950), (760, 970), (990, 962), (1084, 900), (1096, 800), (1050, 745), (800, 735), (520, 738)]
    return classica_(S, pintura((.030, .145, .30)), (.80, .82, .84), m, ("raiada", ALU, None, 0, 80), T, banco=lambda A: banco_reto(A, COURO, 3, 8), amort=PRETO, capam=PRETO, d=(-84, 140), sul=[(curva([(500, 850), (760, 866), (1080, 850)], False), 5, 6)], garfo_=(26, False, CROMO, ALU, .5, True), casco=PRETO, guid="alto").final()
def xsr(S=1.0):
    """retrô moderna: dois em linha, rodas de liga escuras, banco costurado e farol redondo."""
    def m(A):
        linha(A, 2, 16, MOTOR, MOTOR, 5, 240, CROMO_ESC, 22, boca=(760, 150), redonda=False, liso=True); A.poli([(820, 200), (860, 160), (820, 112), (640, 108), (540, 140), (520, 210), (640, 226)], CROMO_ESC, 30, 16); A.poli([(560, 130), (620, 190), (520, 262), (330, 330), (290, 290), (320, 220), (460, 130)], FOSCO, 36, 24, ao=.85); A.disco((318, 282), 22, FURO, 5); A.poli([(1060, 730, 1), (1116, 712, 1), (1080, 430, 1), (1030, 450, 1)], FOSCO, 8); pedal(A)
    P = pintura((.34, .36, .39), .95, .09); return classica_(S, P, (.62, .03, .03), m, ("liga", PRETO, MOTOR, 10, 96), MUSCULO, banco=lambda A: banco_duas(A, BEGE), amort=None, d=(112, 150), R=(315, 300), tinta=[([("poli", curva([(500, 760), (700, 850), (980, 850), (1110, 820), (1050, 740), (760, 742)]), 1)], (.03, .03, .035)), ([("tubo", curva([(520, 800), (700, 862), (980, 862), (1105, 832)], False), 6, 1)], (.62, .03, .03))], garfo_=(29, False, PRETO, FOSCO, .5, False), guid="alto", relog=1, para=PRETO, rab=_curta, lat=False).final()
def _curta(A, P, Z):
    """rabeta curta das retrôs."""
    A.poli([(-60, 850), (-170, 760), (-240, 640, 1), (-212, 626, 1), (-120, 720), (20, 790)], FOSCO, 12, 4); A.poli([(-150, 900), (-60, 915), (200, 840), (470, 752), (440, 700, 1), (240, 735), (0, 820), (-140, 868)], FOSCO, 18, 12); A.disco((-158, 892), 36, LENTE_V, 14); A.mola((470, 640), (420, 440), 56, 7, ALU_CLARO, 12); A.poli([(360, 690), (500, 740), (580, 690), (540, 580), (430, 590)], ALU, 18, 12)
def scrambler(S=1.0):
    """scrambler italiana: V a 90 graus refrigerado a ar, pneu de cravo, tanque em gota com tampa de alumínio e banco reto."""
    def m(A): v90(A, ALU, True); A.tubo([(1040, 440), (1060, 300), (960, 180), (760, 150), (600, 170)], 22, CROMO_ESC, ao=.8); A.tubo([(640, 700), (560, 640), (520, 460), (560, 260), (620, 180)], 20, CROMO_ESC, ao=.7); A.poli([(640, 130), (660, 210), (560, 290), (300, 380), (250, 340), (270, 260), (500, 150)], ALU, 36, 24, ao=.85); A.disco((276, 322), 22, FURO, 5); pedal(A)
    Y = pintura((.78, .46, .015), 1.05); T = [(480, 762), (540, 870), (670, 950), (820, 972), (960, 940), (1070, 866), (1090, 800), (1000, 752), (800, 740), (600, 735)]
    return classica_(S, Y, (.02, .02, .02), m, ("liga", PRETO, MOTOR, 10, 100), T, banco=lambda A: banco_reto(A, COURO, 0), amort=None, d=(112, 152), R=(322, 318), D=(1400, 318), pneu="trail", tinta=[([("poli", curva([(600, 800), (700, 890), (880, 905), (1000, 840), (880, 790), (720, 780)]), 1)], (.42, .44, .47))], garfo_=(29, True, PRETO, CROMO, .6, False), guid="puxado", relog=1, para=PRETO, rab=_curta, lat=False).final()

def monster(S=1.0):
    """naked italiana: quadro de treliça vermelho, V a 90 graus, balança e ponteira dupla curta."""
    A = em.Arte(S); P = pintura((.60, .016, .014), 1.1); E, D = (0, 315), (1410, 300); A.garfo((1120, 915), (1396, 300), 26, True, OURO, CROMO); rodas(A, E, D, 315, 300, "liga", PRETO, MOTOR, 5, 118, 152)
    fundo_vao(A, [(470, 740), (1000, 780), (1060, 560), (980, 300), (860, 200), (560, 200), (440, 380)]); A.poli([(-60, 345), (120, 400), (440, 450), (520, 380), (470, 300), (120, 268), (-60, 278)], ALU, 20, 14); A.disco(E, 26, FERRO, 9); recheio(A, (500, 480, 800, 740), 14, 8); v90(A)
    for a, b in (((1120, 880), (900, 720)), ((900, 720), (560, 700)), ((1090, 800), (940, 590)), ((940, 590), (620, 560)), ((1120, 880), (1090, 800)), ((1040, 815), (940, 590)), ((900, 720), (940, 590)), ((900, 720), (780, 575)), ((780, 575), (720, 710)), ((720, 710), (620, 560)), ((560, 700), (620, 560))): A.tubo([a, b], 15, P, ao=.7, ao_r=8)
    A.poli([(1060, 690, 1), (1112, 676, 1), (1086, 470, 1), (1036, 480, 1)], FOSCO, 8); A.tubo([(1050, 440), (1070, 300), (960, 180), (740, 150), (560, 190)], 23, CROMO_ESC, ao=.8)
    for dy in (0, 92): A.poli([(540, 170 + dy), (580, 250 + dy), (500, 300 + dy), (230, 390 + dy), (180, 350 + dy), (196, 296 + dy), (440, 190 + dy)], PRETO, 34, 22, ao=.85); A.poli([(236, 392 + dy, 1), (178, 372 + dy), (190, 296 + dy), (236, 282 + dy, 1)], ALU, 14, 8); A.disco((204, 338 + dy), 20, FURO, 4)
    A.poli([(-60, 840), (-160, 750), (-232, 620, 1), (-205, 606, 1), (-120, 700), (20, 780)], FOSCO, 12, 4); A.poli([(-190, 930, 1), (-60, 940), (120, 884), (320, 796), (470, 744), (440, 690, 1), (260, 712), (60, 790), (-90, 860), (-180, 904, 1)], P, 24, 20); lanterna(A, (-150, 915), 40, 30); banco_duas(A)
    tampa(A, (720, 1000), 64, 12, FERRO); A.poli([(470, 772), (520, 890), (640, 980), (800, 1008), (960, 970), (1070, 890), (1096, 800), (1010, 760), (860, 800), (700, 770), (560, 740)], P, 54, 84, sulcos=[(curva([(540, 830), (700, 850), (900, 890), (1070, 870)], False), 5, 6)])
    A.garfo((1130, 920), D, 29, True, OURO, CROMO, .60); A.pinca(D, 160, 124, FERRO); paralama(A, D, 300, P, 172, 40, 32); A.barra((1118, 838), (1200, 868), 44, FOSCO, 12); A.barra((1170, 730), (1250, 764), 40, FOSCO, 12)
    A.poli([(1150, 930), (1240, 960), (1310, 900), (1330, 820), (1290, 735), (1200, 720), (1150, 800)], PRETO, 36, 24); A.poli([(1240, 930), (1308, 890), (1326, 820), (1290, 752), (1238, 750), (1226, 840)], LENTE, 18, 12, emis=.7); optica(A, (1282, 840), 24, 46); A.farol = (1300, 840)
    b = guidao(A, "alto", FOSCO); A.retrovisor(b, (b[0] - 50, b[1] + 100), 100, 60, 14); pedal(A); return A.final()

def mt09(S=1.0):
    """naked de três cilindros: motor à mostra, três canos, farol pequeno e rabeta curta."""
    A = em.Arte(S); P = pintura((.055, .062, .075), 1.1); Z = (.02, .20, .85); E, D = (0, 315), (1400, 300); A.garfo((1110, 925), (1386, 300), 26, True, OURO, CROMO); rodas(A, E, D, 315, 300, "liga", M(Z, .95, 1.0, .06), M(Z, .95, 1.0, .06), 5, 118, 152)
    fundo_vao(A, [(470, 760), (1010, 800), (1100, 640), (1060, 300), (960, 180), (560, 180), (430, 380)]); A.poli([(-60, 350), (140, 420), (440, 450), (520, 380), (470, 300), (120, 262), (-60, 276)], ALU, 20, 14, sulcos=[(curva([(40, 320), (430, 380)], False), 20, 6)]); A.disco(E, 26, FERRO, 9); recheio(A, (500, 500, 760, 740), 14, 6)
    linha(A, 3, 18, MOTOR, MOTOR, 5, 250, CROMO, 21, boca=(760, 150), redonda=False, liso=True); A.poli([(430, 560), (520, 690), (760, 760), (1080, 840), (1130, 790), (1040, 700), (800, 660), (620, 560), (560, 440), (450, 420)], ALU, 22, 12); A.poli([(1060, 700, 1), (1116, 684, 1), (1080, 430, 1), (1030, 450, 1)], FOSCO, 8)
    A.poli([(830, 200), (870, 150), (820, 104), (560, 104), (500, 150), (540, 220), (660, 226)], FOSCO, 34, 20, ao=.85); A.disco((520, 160), 20, FURO, 5)
    A.poli([(-30, 830), (-130, 740), (-210, 620, 1), (-184, 606, 1), (-90, 690), (50, 770)], FOSCO, 12, 4); A.poli([(-160, 940, 1), (-40, 950), (140, 880), (330, 790), (470, 744), (440, 690, 1), (260, 712), (80, 790), (-60, 880), (-150, 915, 1)], P, 22, 18); lanterna(A, (-124, 926), 38, 26); banco_duas(A)
    tampa(A, (720, 1000), 64, 12, FERRO); A.poli([(470, 772), (540, 900), (660, 985), (800, 1008), (950, 975), (1060, 895), (1090, 800), (1000, 720), (860, 740), (700, 760), (560, 740)], P, 48, 76, tinta=[([("poli", curva([(780, 760), (900, 880), (1060, 890), (1100, 800), (1000, 710)]), 1)], Z)], sulcos=[(curva([(540, 820), (720, 850), (900, 880)], False), 5, 7)])
    A.poli([(920, 800, 1), (1090, 860), (1180, 800), (1160, 700, 1), (1060, 660), (980, 720)], M(Z, .95, 1.0, .06), 22, 22); A.garfo((1120, 930), D, 29, True, OURO, CROMO, .60); A.pinca(D, 160, 124, FERRO); paralama(A, D, 300, P, 172, 40, 30); A.barra((1110, 848), (1190, 876), 44, FOSCO, 12); A.barra((1160, 740), (1240, 772), 40, FOSCO, 12)
    A.poli([(1130, 930, 1), (1220, 940), (1300, 890), (1316, 810), (1270, 748, 1), (1190, 770), (1150, 850)], PRETO, 24, 18); A.disco((1268, 835), 40, LENTE, 16, emis=.7); optica(A, (1272, 835), 24, 26); A.tubo([(1200, 905), (1290, 892)], 8, LENTE, emis=1.0, ao=.2); A.farol = (1284, 838)
    b = guidao(A, "alto", FOSCO); A.retrovisor(b, (b[0] - 50, b[1] + 110), 100, 54, 14); pedal(A); return A.final()

def aventura(S, P, G, Z, motor, rd, bico, bolha, D=(1420, 335), R=(322, 340), pneu="trail", escape=True, mala=False, para_alto=False, sub=FOSCO, garfo_=(27, True, OURO, CROMO, .55), farol="duplo", joelheira=True):
    """base das big trails: alta, tanque que desce nas laterais, bico, bolha e protetor de mão."""
    A = em.Arte(S); E = (0, R[0]); tipo, aro, raio, n, perfil = rd; A.garfo((1096, 985), (D[0] - 14, D[1]), garfo_[0] - 3, garfo_[1], garfo_[2], garfo_[3]); rodas(A, E, D, R[0], R[1], tipo, aro, raio, n, 122, 150, pneu, perfil)
    A.tubo([(1100, 930), (1010, 640), (965, 330), (880, 235), (600, 240), (505, 320)], 18, PRETO); A.tubo([(1080, 880), (800, 800), (520, 735), (250, 760), (-40, 880)], 16, sub); A.tubo([(505, 420), (300, 640), (-20, 860)], 14, sub); fundo_vao(A, [(460, 740), (1000, 790), (1010, 560), (950, 280), (560, 240), (450, 420)])
    A.poli([(-60, 850), (-200, 790), (-320, 640), (-380, 540, 1), (-354, 528, 1), (-280, 630), (-180, 730), (-40, 760), (140, 760), (140, 810)], FOSCO, 14, 6); A.poli([(-50, R[0] + 30), (120, 400), (470, 440), (520, 370), (470, 300), (120, 276), (-50, R[0] - 36)], ALU, 22, 14); A.disco(E, 27, FERRO, 9); A.mola((490, 650), (440, 440), 60, 8, ALU_CLARO, 13); recheio(A, (480, 450, 760, 740), 16, 19); motor(A)
    if escape: A.tubo([(800, 150), (680, 156), (520, 190), (420, 330), (330, 500)], 22, CROMO_ESC, ao=.8); A.poli([(300, 470), (382, 500), (376, 590), (170, 700), (-150, 800), (-206, 776), (-204, 710), (-120, 660)], ALU, 36, 24, ao=.9, ao_r=18, sulcos=[(curva([(330, 540), (90, 650), (-150, 740)], False), 5, 5)]); A.poli([(-146, 800, 1), (-212, 786), (-216, 706), (-150, 676, 1), (-120, 740)], PRETO, 14, 8); A.disco((-192, 744), 20, FURO, 4)
    A.poli([(520, 246), (860, 222), (965, 300), (1010, 440, 1), (985, 450, 1), (925, 330), (840, 262), (540, 285)], ALU, 12, 5); pedal(A, (450, 340)); A.tubo([(80, 930), (-90, 985), (-290, 1004), (-320, 980), (-190, 930), (0, 890)], 12, FOSCO); lanterna(A, (-236, 900), 46, 36)
    A.poli([(-250, 922), (-110, 946), (80, 905), (250, 838), (440, 780), (420, 720, 1), (210, 765), (20, 822), (-150, 862), (-244, 884)], G, 20, 12); A.poli([(-60, 956), (70, 966), (190, 905), (320, 856), (460, 856), (540, 888, 1), (520, 800), (440, 762, 1), (340, 772), (190, 830), (40, 896), (-50, 925)], COURO, 30, 18, sulcos=[(curva([(180, 905), (214, 815)], False), 5, 6)])
    if mala:
        A.poli([(-330, 560, 1), (-330, 850, 1), (90, 850, 1), (150, 780, 1), (150, 520, 1), (-250, 520, 1)], ALU, 20, 8, ao=.95, ao_r=24, sulcos=[([(-325, 790), (145, 790)], 5, 7)]); [A.barra((x, 806), (x, 760), 26, FERRO, 6) for x in (-230, 40)]; [A.tubo([(x, 560), (x, 740)], 8, ALU_CLARO, ao=.3) for x in (-270, -180, -90, 0, 90)]
    tampa(A, (720, 1046), 60, 16, FERRO)
    A.poli([(470, 780), (530, 910), (640, 1010), (780, 1060), (930, 1066), (1050, 1020), (1110, 920), (1090, 790), (1040, 620, 1), (980, 590, 1), (880, 670), (700, 730), (560, 745)], P, 46, 70, sulcos=[(curva([(560, 850), (760, 846), (910, 780), (1020, 640)], False), 5, 6)], tinta=[([("poli", curva([(540, 780), (720, 800), (890, 720), (1000, 600), (900, 650), (700, 720), (560, 735)]), 1)], Z)])
    A.poli([(900, 1044), (1040, 1054), (1180, 1030), (1236, 970), (1200, 880), (1140, 770), (1090, 620), (1050, 590, 1), (1058, 700), (1072, 820), (1060, 930), (1000, 1006)], G, 26, 22, sulcos=[(curva([(1070, 1000), (1150, 940), (1150, 850)], False), 4, 5)])
    h = bolha; A.poli([(1080, 1026, 1), (1110, 1026 + h * .6), (1096, 1026 + h), (1126, 1040 + h), (1200, 1020 + h * .55), (1270, 1020, 1), (1190, 1000)], VIDRO, 8, 10, ao=.2); A.tubo([(1096, 1026 + h), (1126, 1040 + h), (1200, 1020 + h * .55), (1268, 1022)], 5, FOSCO, ao=0)
    A.garfo((1106, 985), D, garfo_[0], garfo_[1], garfo_[2], garfo_[3], garfo_[4]); A.pinca(D, 158, 126, FERRO); A.barra((1106, 880), (1180, 905), 44, FOSCO, 12)
    if para_alto: A.poli([(1060, 600, 1), (1150, 700), (1290, 762), (1430, 772), (1580, 742), (1710, 672, 1), (1570, 700), (1430, 712), (1310, 690), (1220, 640), (1130, 570, 1)], P, 20, 14)
    else: paralama(A, D, R[1], FOSCO, 168, 42, 30)
    if bico: A.poli([(1140, 890), (1260, 880), (1400, 842), (1560, 770, 1), (1430, 790), (1300, 800), (1190, 790), (1120, 820)], G, 22, 14)
    A.poli([(1150, 1050), (1250, 1050), (1318, 980), (1320, 900), (1260, 850), (1170, 850), (1140, 950)], FOSCO if farol != "alto" else G, 28, 18)
    if farol == "duplo": A.poli([(1226, 1014), (1296, 990), (1314, 925), (1286, 876), (1226, 884), (1208, 950)], LENTE, 18, 12, emis=.7); optica(A, (1276, 962), 22, 26); optica(A, (1280, 908), 18, 18)
    elif farol == "torto": A.disco((1262, 958), 56, LENTE, 18, emis=.7); optica(A, (1268, 958), 32, 36); A.disco((1250, 878), 34, LENTE, 14, emis=.6); optica(A, (1254, 878), 18, 20)
    else: A.poli([(1200, 1030), (1290, 1004), (1318, 950), (1250, 950), (1190, 980)], LENTE, 14, 10, emis=.7); A.poli([(1206, 930), (1312, 922), (1290, 870), (1214, 872)], LENTE, 14, 10, emis=.7); optica(A, (1262, 985), 26, 18); optica(A, (1262, 900), 26, 16)
    A.farol = (1290, 935); A.tubo([(1098, 1000), (1085, 1082), (1010, 1140), (880, 1128)], 12, FOSCO); A.tubo([(985, 1140), (868, 1124)], 18, BORRACHA); A.poli([(1060, 1180), (1086, 1120), (1030, 1070), (900, 1066), (886, 1090), (1000, 1100), (1030, 1170)], G, 14, 10); A.retrovisor((1010, 1150), (962, 1300), 92, 92, 70); pisca(A, (1170, 856), (1190, 806), 17); return A

def _enlinha(boca=(760, 150), cor=CROMO_ESC):
    def m(A): linha(A, 2, 14, MOTOR, MOTOR, 5, 230, cor, 22, boca=boca, redonda=False, liso=True)
    return m
def africa(S=1.0): return aventura(S, pintura((.58, .020, .018)), pintura((.72, .74, .77), 1.0), (.020, .05, .22), _enlinha(), ("raiada", OURO, None, 0, 80), False, 250, D=(1440, 345), R=(325, 345), para_alto=False, garfo_=(28, True, OURO, CROMO, .52)).final()
def f800(S=1.0): return aventura(S, pintura((.74, .42, .012)), pintura((.04, .043, .05), 1.0), (.02, .02, .024), _enlinha(), ("raiada", PRETO, None, 0, 80), True, 120, D=(1440, 345), R=(325, 345), farol="torto", garfo_=(28, True, PRETO, CROMO, .52)).final()
def versys(S=1.0):
    def m(A): _enlinha((740, 150))(A); A.poli([(830, 200), (870, 150), (820, 104), (560, 104), (440, 170), (430, 230), (520, 250), (660, 226)], FOSCO, 34, 20, ao=.85); A.disco((446, 200), 20, FURO, 5); A.poli([(940, 780), (1110, 800), (1180, 700), (1100, 470, 1), (1040, 430), (960, 520), (900, 660)], pintura((.085, .33, .05)), 30, 26, ao=.8, sulcos=[(curva([(960, 700), (1060, 640), (1090, 500)], False), 5, 6)])
    return aventura(S, pintura((.085, .33, .05)), pintura((.05, .055, .065)), (.02, .022, .028), m, ("liga", PRETO, MOTOR, 5, 96), False, 170, D=(1400, 300), R=(315, 300), pneu="rua", escape=False, farol="alto", garfo_=(27, True, FOSCO, CROMO, .58)).final()
def boxer_(S=1.0): return aventura(S, pintura((.60, .63, .67)), pintura((.05, .055, .065)), (.03, .12, .55), boxer, ("liga", FERRO, ALU, 5, 92), True, 210, D=(1440, 325), R=(320, 325), farol="torto", mala=True, garfo_=(26, False, CROMO, ALU, .40)).final()

def vespa(S=1.0, cor=(.42, .62, .60)):
    """scooter de lata: carroceria inteira, avental, rodinha, farol no guidão e motor 2 tempos escondido na traseira."""
    A = em.Arte(S); P = pintura(cor, 1.1); E, D = (40, 232), (1330, 232); R = 232
    A.tubo([(1086, 1040), (1190, 560), (1290, 300)], 26, FERRO); rodas(A, E, D, R, R, "liga", ALU, ALU_CLARO, 5, -70, -70, perfil=86); A.tubo([(1226, 520), (1284, 300), (D[0], D[1])], 24, ALU, 20); A.mola((1250, 480), (1322, 290), 44, 7, CROMO, 10); A.disco(D, 40, CROMO, 14)
    A.poli([(130, 230), (260, 340), (420, 350), (470, 250), (380, 170), (220, 160)], MOTOR, 24, 14); A.aletas((330, 260), 150, 110, 80, 6, FERRO, MOTOR); ponteira(A, (330, 150), (-150, 130), 34, FERRO, None, 20); A.barra((40, 232), (300, 236), 70, ALU, 20)
    A.poli([(470, 360, 1), (520, 250), (700, 215), (900, 226), (1030, 290), (1110, 430), (1130, 600), (1112, 800), (1076, 1000), (1030, 1010), (1040, 800), (1030, 600), (985, 430), (900, 338), (760, 318), (600, 330)], P, 34, 24, sulcos=[(curva([(1080, 960), (1096, 700), (1060, 420), (940, 268), (720, 246)], False), 6, 6)]); A.tubo([(1072, 1004), (1124, 800), (1142, 600), (1120, 426), (1040, 282), (900, 214)], 9, CROMO, ao=.3)
    A.poli([(560, 356), (640, 372), (860, 372), (940, 420), (900, 336), (760, 318), (600, 326)], BORRACHA, 8, 4, ao=.3, sulcos=[([(620 + 60 * i, 330), (640 + 60 * i, 368)], 5, 4) for i in range(5)])
    A.poli([(-330, 470, 1), (-300, 640), (-170, 740), (60, 772), (330, 770), (500, 740), (560, 640), (540, 420), (470, 300), (400, 270), (340, 360), (220, 462), (40, 500), (-140, 462), (-260, 400), (-312, 396, 1)], P, 54, 40, sulcos=[(curva([(-315, 560), (-60, 640), (300, 650), (545, 600)], False), 4, 5)])
    A.poli([(-230, 500), (-180, 640), (40, 700), (270, 668), (370, 560), (350, 430), (250, 372), (60, 372), (-130, 410)], P, 70, 72, ao=.75, ao_r=16, sulcos=[(curva([(230 + 26 * i, 620 - 8 * i), (250 + 26 * i, 500 - 4 * i)], False), 8, 8) for i in range(4)]); A.tubo([(-214, 470), (-150, 400), (60, 364), (260, 370)], 7, CROMO, ao=.3)
    lanterna(A, (-296, 600), 40, 70); A.poli([(-180, 786), (-160, 850), (20, 866), (230, 852), (330, 826), (480, 830), (556, 800, 1), (540, 752), (330, 760), (60, 762), (-150, 764)], COURO, 30, 20, sulcos=[(curva([(240, 850), (250, 764)], False), 6, 8)]); A.tubo([(-190, 800), (-250, 850), (-240, 880)], 9, CROMO)
    paralama(A, D, R, P, 196, 22, 58, None, 10); A.poli([(1150, 480), (1200, 560), (1290, 560), (1330, 500), (1240, 440)], P, 26, 18, ao=.4)
    A.poli([(1000, 1010), (1000, 1080), (1060, 1130), (1150, 1130), (1200, 1080), (1190, 1010), (1120, 976), (1040, 980)], P, 40, 28); A.poli([(1140, 1126), (1196, 1100), (1208, 1060), (1188, 1008), (1140, 996), (1156, 1060)], CROMO, 14, 8); A.poli([(1150, 1112), (1190, 1092), (1200, 1058), (1182, 1014), (1150, 1006), (1162, 1060)], LENTE, 14, 10, emis=.8); optica(A, (1180, 1060), 12, 36); A.farol = (1186, 1060)
    A.tubo([(1030, 1070), (900, 1060)], 19, BORRACHA); A.tubo([(1040, 1044), (920, 1020)], 6, ALU_CLARO); A.retrovisor((1020, 1100), (970, 1240), 100, 70, 14, CROMO_ESC); A.disco((1136, 760), 24, LENTE_A, 12); return A.final()


interceptor = lambda S=1.0: _interceptor(S, _m_int)
def _m_int(A): linha(A, 2, 14, ALU, ALU_CLARO, 8, 230, CROMO, 22, boca=(800, 150)); ponteira(A, (800, 148), (-210, 300), 47, CROMO); pedal(A)
TODAS = dict(rua=rua, super=super_, rocket=rocket, boxer=boxer_, vespa=vespa, mz=mz, nsu=nsu, chopper=chopper, monster=monster, xsr=xsr, mt09=mt09, scrambler=scrambler, touring=touring, cb750=cb750, interceptor=interceptor, speed=speed, cb350=cb350, africa=africa, versys=versys, f800=f800,
             custom=em.custom, trail=em.trail, naked=em.naked,
             # variações de cor (lote 2, 25/12): o mesmo desenho, outra pintura, pra não repetir a moto no mesmo episódio
             rua_azul=lambda S=1.0: rua(S, (.02, .10, .45)), rua_preta=lambda S=1.0: rua(S, (.035, .037, .045)), rua_branca=lambda S=1.0: rua(S, (.70, .72, .75)),
             super_azul=lambda S=1.0: super_(S, (.02, .12, .55), (.75, .77, .80)), super_vermelha=lambda S=1.0: super_(S, (.60, .02, .02), (.75, .77, .80)), super_laranja=lambda S=1.0: super_(S, (.80, .30, .01)), super_preta=lambda S=1.0: super_(S, (.035, .037, .045), (.60, .02, .02)),
             vespa_vermelha=lambda S=1.0: vespa(S, (.58, .03, .03)), vespa_creme=lambda S=1.0: vespa(S, (.75, .66, .45)), vespa_azul=lambda S=1.0: vespa(S, (.05, .18, .55)))

if __name__ == "__main__":
    from PIL import Image
    ns = [a for a in sys.argv[1:] if not a.startswith("-")] or list(TODAS); d = "C:/Users/repal/estudio-mm/_tmp/estilo_9b"; os.makedirs(d, exist_ok=True); S = .45; fs = []
    for n in ns:
        m = TODAS[n](S); h, w = m["a"].shape; f = np.ones((h, w, 3), np.float32) * np.array((.012, .022, .045), np.float32) * 2; rgb = f * (1 - m["a"][..., None]) + em.ilumina(m, 1.1, 1.1, 1.0, .6); im = Image.fromarray((em.tom(rgb) * 255).astype(np.uint8)); im.save(f"{d}/{n}.png"); fs.append(im); print(n, flush=True)
    c = min(3, len(fs)); L = Image.new("RGB", (c * fs[0].width, -(-len(fs) // c) * fs[0].height)); [L.paste(q, (i % c * q.width, i // c * q.height)) for i, q in enumerate(fs)]; L.save(f"{d}/folha.jpg", quality=88); print(L.size)
