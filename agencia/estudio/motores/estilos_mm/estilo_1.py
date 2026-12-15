#!/usr/bin/env python3
"""ESTILOS-MM-Leo · peça 1 "Antes x depois" · desenho 2D (cartoon flat de série animada), tela dividida em cima/embaixo.

  python estilo_1.py G1            -> MP4 + folha + recortes em agencia/estudio/pecas/ESTILOS-MM-Leo/
  python estilo_1.py G2
  python estilo_1.py G1 --quadros  -> só quadros-chave em PNG (C:/Users/repal/estudio-mm/_tmp/estilo_1/quadros_G1)

Tudo amarrado ao tempo da fala (voz.fala_t / voz.palavra_t). Em cima fica o "antes" (cinza), embaixo o "depois" (cor):
a linha que divide a tela sobe quando a fala manda olhar o outro lado.
"""
import os, sys, re, copy, math, functools, time
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageOps
import mm, voz, som
from mm import W, H, clamp, ease, ease_io, mola, lerp, prog

N = 1
NOME = voz.ROTEIROS[N]["nome"]
TMP = os.path.normpath(os.path.join(mm.AQUI, "..", "..", "..", "..", "..", "_tmp", "estilo_1"))
TRILHA = "cartoon"

S = 2                     # tudo é desenhado em 2x e reduzido (sem serrilhado)
E = 1.3                   # escala nativa das camadas de cena (o gancho usa a moto em 1.3)
CONT = (13, 24, 54)       # contorno
AZ, AZe, AZc = mm.AZUL, (18, 86, 200), mm.AZUL_CLARO
MET, METe, METc = (150, 160, 180), (104, 116, 142), (212, 219, 232)
ESC = (40, 47, 66)
BR = (250, 251, 253)
JAQ, JAQs = (238, 241, 247), (200, 208, 224)
CALCA, CALCAs = (58, 72, 112), (44, 56, 90)
LUVA = (205, 213, 230)
PELE = (236, 196, 160)
MACACAO, MACACAOs = (172, 184, 208), (140, 152, 180)
LEG_GANCHO = {"G1": "Quando foi|a última vez|que você trocou|o fluido de freio|da sua moto?|Responde rápido.",
              "G2": "Seu mecânico|vai perguntar|quando você|trocou a vela.|Você vai|saber responder?"}
LEG_CORPO = ["Se você travou|pra responder…|sua moto tá|rodando na sorte.",
             "E a sorte acaba:|freio borrachudo|na hora de parar,|corrente estourada,|moto parada|no meio da semana.",
             "Agora olha|o outro lado.",
             "No MinhaMoto,|você sabe|o que trocar|na sua moto|e quando,|antes de dar problema.",
             "E cada serviço|feito fica salvo,|com data,|km e valor.",
             "Na hora de vender,|você prova tudo:|vende mais rápido,|e ela vale mais."]
PAUSA = 3.0                            # segundos de silêncio com contagem depois do gancho (G1)
VEL = 1.03                             # a voz inteira 3% mais rápida (atempo, mesmo tom) pra caber em 35 s com a pausa e o CTA de 4 s
DEST = ["freio|rápido|vela", "travou|sorte", "sorte|borrachudo|estourada|parada", "outro", "MinhaMoto|trocar|quando|problema",
        "salvo|data|km|valor", "prova|rápido|vale"]          # palavras em limão, por fala (o "Quando" do gancho fica branco)


# =====================================================================================================================
# pena: formas chapadas com contorno, em 2x
# =====================================================================================================================
class Pena:
    def __init__(self, w, h, ox=0, oy=0, esc=E, esp=5.0):
        self.w, self.h, self.esc, self.k = w, h, esc, S * esc
        self.im = Image.new("RGBA", (int(round(w * self.k)), int(round(h * self.k))), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im); self.ox, self.oy, self.esp = ox, oy, esp

    def _p(self, pts): k = self.k; return [((x + self.ox) * k, (y + self.oy) * k) for x, y in pts]
    def _e(self, esp): return (self.esp if esp is None else esp) * self.k

    def _linha(self, p, cor, l):
        self.d.line(p, fill=cor, width=max(1, int(round(l))), joint="curve"); r = l / 2
        for x, y in (p[0], p[-1]): self.d.ellipse((x - r, y - r, x + r, y + r), fill=cor)

    def pol(self, pts, cor, esp=None, modo="cf", cont=CONT):
        p = self._p(pts); e = self._e(esp)
        if "c" in modo and e > 0:
            self.d.polygon(p, fill=cont); self.d.line(p + p[:2], fill=cont, width=int(round(2 * e)), joint="curve")
        if "f" in modo: self.d.polygon(p, fill=cor)

    def traco(self, pts, cor, larg, esp=None, modo="cf", cont=CONT):
        p = self._p(pts); e = self._e(esp); l = larg * self.k
        if "c" in modo and e > 0: self._linha(p, cont, l + 2 * e)
        if "f" in modo: self._linha(p, cor, l)

    def elipse(self, cx, cy, rx, ry, cor, esp=None, modo="cf", cont=CONT):
        k = self.k; x = (cx + self.ox) * k; y = (cy + self.oy) * k; e = self._e(esp); rx *= k; ry *= k
        if "c" in modo and e > 0: self.d.ellipse((x - rx - e, y - ry - e, x + rx + e, y + ry + e), fill=cont)
        if "f" in modo: self.d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=cor)

    def circ(self, cx, cy, r, cor, **kw): self.elipse(cx, cy, r, r, cor, **kw)

    def rret(self, x0, y0, x1, y1, r, cor, esp=None, modo="cf", cont=CONT):
        k = self.k; a = ((x0 + self.ox) * k, (y0 + self.oy) * k, (x1 + self.ox) * k, (y1 + self.oy) * k); e = self._e(esp)
        if "c" in modo and e > 0: self.d.rounded_rectangle((a[0] - e, a[1] - e, a[2] + e, a[3] + e), r * k + e, fill=cont)
        if "f" in modo: self.d.rounded_rectangle(a, r * k, fill=cor)

    def txt(self, s, cx, cy, tam, cor, peso=800, esp=0, cont=CONT):
        f = mm.fonte(peso, int(tam * self.k)); e = int(round(esp * self.k))
        self.d.text(((cx + self.ox) * self.k, (cy + self.oy) * self.k), s, font=f, fill=cor, anchor="mm", stroke_width=e, stroke_fill=cont)

    def recorte(self, base, dentro, cor, caixa=None):
        """Pinta `dentro` só onde `base` existe (sombra chapada, faixa, viseira). base/dentro recebem a cor (255).
        caixa = (x0, y0, x1, y1) em unidades de desenho: limita a conta a esse retângulo (mais rápido)."""
        k = self.k; d0, ox0, oy0 = self.d, self.ox, self.oy
        if caixa is None: px, py, tam = 0, 0, self.im.size
        else:
            px = max(0, int((caixa[0] + ox0) * k)); py = max(0, int((caixa[1] + oy0) * k))
            tam = (max(1, min(self.im.width, int((caixa[2] + ox0) * k) + 1) - px), max(1, min(self.im.height, int((caixa[3] + oy0) * k) + 1) - py))
            self.ox, self.oy = ox0 - px / k, oy0 - py / k
        m1 = Image.new("L", tam, 0); m2 = Image.new("L", tam, 0)
        self.d = ImageDraw.Draw(m1); base(255); self.d = ImageDraw.Draw(m2); dentro(255)
        self.d, self.ox, self.oy = d0, ox0, oy0
        self.im.paste(tuple(cor) + (255,), (px, py, px + tam[0], py + tam[1]), ImageChops.multiply(m1, m2))

    def fim(self):
        return self.im.resize((int(round(self.w * self.esc)), int(round(self.h * self.esc))), Image.LANCZOS)


def curva(pts, n=8, fechada=True):
    """Catmull-Rom: contorno liso passando pelos pontos."""
    P = list(pts); out = []; m = len(P)
    for i in (range(m) if fechada else range(m - 1)):
        if fechada: p0, p1, p2, p3 = P[(i - 1) % m], P[i], P[(i + 1) % m], P[(i + 2) % m]
        else: p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, m - 1)]
        for j in range(n):
            t = j / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[a] + (-p0[a] + p2[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t2
                                    + (-p0[a] + 3 * p1[a] - 3 * p2[a] + p3[a]) * t3) for a in (0, 1)))
    if not fechada: out.append(P[-1])
    return out

def gira_pts(pts, graus, c=(0, 0)):
    a = math.radians(graus); ca, sa = math.cos(a), math.sin(a)
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in pts]

_RED = {}
def reduz(lay, f):
    """Camada na escala f, guardada (a maioria das camadas fica muitos quadros na mesma escala)."""
    if abs(f - 1) <= 0.002: return lay
    ch = (id(lay), round(f, 4)); r = _RED.get(ch)
    if r is None or r[0] is not lay:
        if len(_RED) > 400: _RED.clear()
        r = (lay, lay.resize((max(1, int(round(lay.width * f))), max(1, int(round(lay.height * f)))), Image.LANCZOS if f < 1 else Image.BICUBIC)); _RED[ch] = r
    return r[1]

def poe(img, lay, anc, x, y, k=1.0, graus=0.0, alpha=1.0, esc=E):
    """Cola a camada com a âncora (em unidades de desenho) no ponto (x, y) da tela, na escala k."""
    lay = reduz(lay, k / esc)
    if abs(graus) > 0.05: lay = lay.rotate(graus, resample=Image.BICUBIC, center=(anc[0] * k, anc[1] * k))
    mm.cola(img, lay, x - anc[0] * k, y - anc[1] * k, alpha)
    return (x - anc[0] * k, y - anc[1] * k, x - anc[0] * k + lay.width, y - anc[1] * k + lay.height)

def poe_c(img, lay, cx, cy, k=1.0, graus=0.0, alpha=1.0, esc=E):
    """Cola centrada, girando em torno do centro."""
    lay = reduz(lay, k / esc)
    if abs(graus) > 0.05: lay = lay.rotate(graus, resample=Image.BICUBIC, expand=True)
    mm.cola(img, lay, cx - lay.width / 2, cy - lay.height / 2, alpha)
    return (cx - lay.width / 2, cy - lay.height / 2, cx + lay.width / 2, cy + lay.height / 2)

def cinza_img(im, g):
    """Dessatura (o 'antes')."""
    if g <= 0.003: return im
    rgb = im.convert("RGB"); cz = ImageOps.colorize(rgb.convert("L"), (24, 28, 38), (243, 245, 249))
    return Image.blend(rgb, cz, min(1.0, g)).convert("RGBA")

def cinza_lay(lay):
    a = lay.getchannel("A"); cz = ImageOps.colorize(lay.convert("RGB").convert("L"), (24, 28, 38), (243, 245, 249)).convert("RGBA")
    cz.putalpha(a); return cz

def silhueta(lay, cor):
    out = Image.new("RGBA", lay.size, tuple(cor) + (0,)); out.putalpha(lay.getchannel("A")); return out


# =====================================================================================================================
# moto de trabalho (estilo CG, sem marca) e boneco
# =====================================================================================================================
RODA_R = 92
ANC_MOTO = (360, 470)
ANC_BON = (210, 640)

@functools.lru_cache(maxsize=None)
def roda_lay():
    R = RODA_R; p = Pena(2 * R + 20, 2 * R + 20, R + 10, R + 10)
    p.circ(0, 0, R, (36, 42, 60))
    p.circ(0, 0, R - 21, METc, esp=3.5)
    p.circ(0, 0, R - 30, (92, 104, 132), esp=0)
    for i in range(6):
        a = i * math.pi / 3; p.traco([(0, 0), (math.cos(a) * (R - 31), math.sin(a) * (R - 31))], (232, 236, 244), 6, esp=0)
    p.circ(0, 0, 21, MET, esp=3.5); p.circ(0, 0, 7, CONT, esp=0)
    p.circ(R - 10.5, 0, 4.5, (120, 132, 160), esp=0); p.circ(-(R - 10.5) * 0.5, (R - 10.5) * 0.866, 3, (84, 94, 120), esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def moto_lay():
    p = Pena(720, 490, *ANC_MOTO)
    A, F = (-215, -92), (215, -92)
    p.traco([A, (-55, -118)], METe, 14)                                                   # balança
    p.traco([(-200, -130), (-60, -154)], ESC, 10, esp=4)                                  # capa da corrente
    p.traco([(-150, -252), (-192, -125)], mm.LIMAO, 11, esp=4)                            # amortecedor (detalhe limão)
    p.traco([(126, -300), (58, -125)], ESC, 12, esp=4)                                    # quadro
    p.pol(curva([(-78, -168), (-30, -190), (40, -186), (80, -150), (74, -98), (30, -78), (-50, -80), (-88, -116)]), MET)   # motor
    cil = [(8, -180), (62, -172), (80, -238), (26, -248)]
    p.pol(cil, METc)
    for f in (0.28, 0.52, 0.76):
        a = (lerp(cil[0][0], cil[3][0], f), lerp(cil[0][1], cil[3][1], f)); b = (lerp(cil[1][0], cil[2][0], f), lerp(cil[1][1], cil[2][1], f))
        p.traco([a, b], METe, 4, esp=0)
    p.circ(-12, -128, 34, METc, esp=4); p.circ(-12, -128, 13, MET, esp=3)
    p.traco(curva([(64, -204), (96, -168), (84, -112), (22, -86), (-92, -94)], 8, False), METc, 12, esp=4)   # curva do escape
    p.traco([(-96, -99), (-288, -133)], METc, 32)                                         # silencioso
    p.traco([(-112, -110), (-268, -138)], (240, 243, 249), 6, esp=0)
    p.circ(-289, -133, 7, ESC, esp=0)
    p.pol([(-112, -252), (-22, -256), (-34, -178), (-98, -186)], AZe)                     # tampa lateral
    p.pol(curva([(-262, -272), (-180, -270), (-108, -258), (-118, -226), (-200, -232), (-250, -246)], 6), AZ)   # rabeta
    p.traco([(-250, -250), (-296, -214), (-310, -182)], ESC, 12, esp=4)                   # paralama traseiro
    p.pol([(-324, -196), (-300, -204), (-291, -170), (-315, -161)], (232, 236, 244), esp=3)   # placa em branco
    p.traco([(-140, -304), (-268, -304), (-288, -282), (-262, -268)], MET, 8, esp=4)      # bagageiro
    p.pol(curva([(-232, -284), (-205, -306), (-60, -302), (-22, -282), (-30, -262), (-120, -258), (-222, -264)], 6), ESC)   # banco
    p.traco([(-196, -296), (-72, -293)], (72, 82, 108), 5, esp=0)
    tq = curva([(-36, -268), (-28, -312), (30, -338), (98, -330), (138, -296), (118, -262), (40, -252)])
    p.pol(tq, AZ)                                                                         # tanque
    p.recorte(lambda c: p.pol(tq, c, esp=0), lambda c: p.pol([(-60, -284), (160, -272), (160, -230), (-60, -230)], c, esp=0), AZe)
    p.recorte(lambda c: p.pol(tq, c, esp=0), lambda c: p.traco([(-6, -314), (62, -322)], c, 9, esp=0), (150, 205, 255))
    p.circ(52, -337, 9, ESC, esp=3)
    p.traco([(132, -318), (215, -92)], METc, 13)                                          # garfo
    p.traco([(182, -184), (215, -92)], METe, 19)
    p.circ(215, -92, 9, METc, esp=3)
    arc = [(215 + 108 * math.cos(math.radians(a)), -92 - 108 * math.sin(math.radians(a))) for a in range(28, 152, 8)]
    p.traco(arc, AZ, 14)                                                                  # paralama dianteiro
    p.pol(curva([(116, -352), (160, -362), (178, -330), (160, -296), (120, -300)], 6), AZ)   # carenagem do farol
    p.elipse(176, -328, 11, 25, (255, 252, 232), esp=4)
    p.rret(102, -374, 140, -352, 6, ESC, esp=4)                                           # painel
    p.traco([(128, -318), (110, -366)], ESC, 10, esp=4)                                   # guidão
    p.traco([(106, -374), (96, -424)], ESC, 5, esp=3); p.elipse(92, -432, 20, 13, ESC, esp=4)   # retrovisor
    p.traco([(112, -380), (148, -388)], METc, 5, esp=3)                                   # manete
    p.traco([(114, -372), (80, -382)], ESC, 15, esp=4)                                    # manopla
    p.traco([(-40, -86), (-8, -86)], ESC, 9, esp=4)                                       # pedaleira
    return p.fim()


def _capacete(p, c, r, dr):
    cx, cy = c; cxa = (cx - r * 1.4, cy - r * 1.3, cx + r * 1.4, cy + r * 1.3)
    def X(a, b): return (cx + a * r, cx + b * r) if dr > 0 else (cx - b * r, cx - a * r)
    x0, x1 = X(-0.12, 0.98)
    def base(col, **kw):
        p.circ(cx, cy, r, col, **kw); p.rret(x0, cy, x1, cy + r * 1.03, r * 0.4, col, **kw)
    base(None, modo="c"); base(BR, modo="f")
    p.recorte(lambda col: base(col, esp=0), lambda col: p.elipse(cx - dr * r * 0.55, cy + r * 1.0, r * 1.0, r * 0.8, col, esp=0), (212, 219, 234), cxa)
    arco = [(cx + dr * r * 0.74 * math.cos(math.radians(a)), cy - r * 0.74 * math.sin(math.radians(a))) for a in range(70, 200, 10)]
    p.recorte(lambda col: base(col, esp=0), lambda col: p.traco(arco, col, r * 0.17, esp=0), mm.LIMAO, cxa)       # faixa limão (detalhe)
    v0, v1 = X(0.10, 1.2)
    p.recorte(lambda col: base(col, esp=0), lambda col: p.rret(v0 - 4, cy - r * 0.44 - 4, v1 + 4, cy + r * 0.24 + 4, r * 0.24, col, esp=0), CONT, cxa)
    p.recorte(lambda col: base(col, esp=0), lambda col: p.rret(v0, cy - r * 0.44, v1, cy + r * 0.24, r * 0.2, col, esp=0), (26, 40, 78), cxa)
    vis = lambda col: (p.circ(cx, cy, r, col, esp=0), p.rret(x0, cy, x1, cy + r, r * 0.4, col, esp=0))
    h0 = (cx + dr * r * 0.42, cy - r * 0.34); h1 = (cx + dr * r * 0.26, cy + r * 0.12)
    p.recorte(lambda col: p.rret(v0, cy - r * 0.44, v1, cy + r * 0.24, r * 0.2, col, esp=0),
              lambda col: (p.traco([h0, h1], col, r * 0.13, esp=0), p.traco([(h0[0] + dr * r * 0.22, h0[1]), (h1[0] + dr * r * 0.22, h1[1])], col, r * 0.06, esp=0)),
              (96, 160, 245), cxa)

def _bone(p, c, r, dr):
    """Cabeça do mecânico: máscara de solda abaixada (nenhuma pele à mostra, nenhum rosto)."""
    cx, cy = c; X = lambda a: cx + dr * r * a
    forma = curva([(X(-0.98), cy - r * 0.45), (X(-0.25), cy - r * 1.12), (X(0.7), cy - r * 1.0), (X(1.14), cy - r * 0.15),
                   (X(1.0), cy + r * 1.0), (X(0.1), cy + r * 1.14), (X(-0.86), cy + r * 0.7)], 8)
    cxa = (cx - r * 1.5, cy - r * 1.4, cx + r * 1.5, cy + r * 1.4)
    p.pol(forma, (120, 132, 160))
    p.recorte(lambda col: p.pol(forma, col, esp=0), lambda col: p.elipse(X(-0.6), cy + r * 1.0, r * 1.0, r * 0.8, col, esp=0), (94, 106, 134), cxa)
    x0, x1 = sorted((X(0.22), X(1.02)))
    p.rret(x0, cy - r * 0.46, x1, cy + r * 0.12, r * 0.16, (26, 40, 78), esp=4)                       # visor escuro
    p.traco([(X(0.52), cy - r * 0.36), (X(0.40), cy + r * 0.02)], (96, 160, 245), r * 0.11, esp=0)
    p.traco([(X(-0.9), cy - r * 0.5), (X(-0.2), cy - r * 1.02), (X(0.66), cy - r * 0.92)], AZe, r * 0.2, esp=0)   # faixa azul no alto

def _boneco(p, J, tipo="piloto"):
    dr = J.get("dir", 1)
    if tipo == "piloto": cj, cjs, cc, ccs, cl, cb = JAQ, JAQs, CALCA, CALCAs, LUVA, ESC
    else: cj, cjs, cc, ccs, cl, cb = MACACAO, MACACAOs, MACACAO, MACACAOs, (58, 68, 98), ESC
    q, o = J["quadril"], J["ombro"]
    def bota(pe): p.traco([(pe[0] - 8 * dr, pe[1]), (pe[0] + 30 * dr, pe[1])], cb, 27)
    if "pe2" in J:
        p.traco([q, J["joe2"], J["pe2"]], ccs, 40); bota(J["pe2"])
    if "mao2" in J:
        if tipo == "mecanico":
            m2 = J["mao2"]; p.traco([(m2[0] + 2, m2[1] - 10), (m2[0] + 10, m2[1] + 78)], METc, 9, esp=4)   # chave na mão
            p.circ(m2[0] + 11, m2[1] + 86, 12, METc, esp=4); p.circ(m2[0] + 12, m2[1] + 92, 6, CONT, esp=0)
        p.traco([o, J["cot2"], J["mao2"]], cjs, 32); p.circ(J["mao2"][0], J["mao2"][1], 18, cl)
    dx, dy = o[0] - q[0], o[1] - q[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    tronco = [(q[0] - nx * 38, q[1] - ny * 38), (q[0] + nx * 38, q[1] + ny * 38), (o[0] + nx * 45, o[1] + ny * 45), (o[0] - nx * 45, o[1] - ny * 45)]
    def corpo(col, **kw):
        p.pol(tronco, col, **kw); p.circ(o[0], o[1], 45, col, **kw); p.circ(q[0], q[1], 38, col, **kw)
    corpo(None, modo="c"); corpo(cj, modo="f")
    # sombra chapada nas costas
    lado = -dr
    costas = [(q[0] + lado * 16 - dx * 0.3, q[1] - dy * 0.3 + 60), (q[0] + lado * 80, q[1] + 60), (o[0] + lado * 80, o[1] - 80), (o[0] + lado * 20, o[1] - 80)]
    cxa = (min(q[0], o[0]) - 60, min(q[1], o[1]) - 60, max(q[0], o[0]) + 60, max(q[1], o[1]) + 60)
    p.recorte(lambda col: corpo(col, esp=0), lambda col: p.pol(costas, col, esp=0), cjs, cxa)
    if tipo == "piloto":                                                                                 # faixa azul no peito
        a = (lerp(q[0], o[0], 0.56) - nx * 70, lerp(q[1], o[1], 0.56) - ny * 70); b = (lerp(q[0], o[0], 0.56) + nx * 70, lerp(q[1], o[1], 0.56) + ny * 70)
        p.recorte(lambda col: corpo(col, esp=0), lambda col: p.traco([a, b], col, 20, esp=0), AZ, cxa)
    p.traco([q, J["joe"], J["pe"]], cc, 42); bota(J["pe"])
    if tipo == "piloto": _capacete(p, J["cab"], 60, dr)
    else: _bone(p, J["cab"], 46, dr)
    p.traco([o, J["cot"], J["mao"]], cj, 34)
    m = J["mao"]
    if J.get("polegar"):
        p.traco([(m[0] - 2, m[1] - 8), (m[0] - 4, m[1] - 40)], cl, 15)
    p.circ(m[0], m[1], 19, cl)

POSES = {
    "pilota":    dict(quadril=(-90, -300), ombro=(-46, -432), cab=(-26, -514), cot=(28, -394), mao=(90, -378), joe=(28, -268), pe=(-18, -102),
                      cot2=(38, -402), mao2=(100, -384)),
    "parado":    dict(quadril=(-90, -300), ombro=(-50, -434), cab=(-32, -516), cot=(26, -396), mao=(90, -378), joe=(-4, -178), pe=(-60, -15),
                      cot2=(36, -404), mao2=(100, -384)),
    "coca":      dict(quadril=(-90, -300), ombro=(-52, -434), cab=(-38, -516), cot=(48, -486), mao=(-12, -584), joe=(-4, -178), pe=(-60, -15),
                      cot2=(36, -404), mao2=(100, -384)),
    "joinha":    dict(quadril=(-90, -300), ombro=(-52, -436), cab=(-36, -518), cot=(10, -392), mao=(56, -452), joe=(-4, -178), pe=(-60, -15),
                      cot2=(36, -404), mao2=(100, -384)),
    "desespero": dict(quadril=(0, -212), ombro=(4, -350), cab=(8, -434), joe=(12, -112), pe=(8, -15), joe2=(-18, -112), pe2=(-30, -15),
                      cot=(78, -410), mao=(52, -488), cot2=(-66, -410), mao2=(-38, -488)),
    "mecanico":  dict(quadril=(0, -212), ombro=(-4, -350), cab=(-12, -430), joe=(-8, -112), pe=(-10, -15), joe2=(18, -112), pe2=(26, -15),
                      cot=(-56, -322), mao=(-96, -370), cot2=(36, -280), mao2=(32, -210)),
    "mecanico2": dict(quadril=(0, -212), ombro=(-4, -350), cab=(-14, -432), joe=(-8, -112), pe=(-10, -15), joe2=(18, -112), pe2=(26, -15),
                      cot=(-70, -360), mao=(-104, -430), cot2=(36, -280), mao2=(32, -210)),
}
def pose(a, b=None, q=0.0, **extra):
    A = POSES[a]
    if b is None or q <= 0: J = dict(A)
    else:
        B = POSES[b]; J = {k: (lerp(A[k][0], B[k][0], q), lerp(A[k][1], B[k][1], q)) for k in A if k in B}
    for k, (dx, dy) in extra.items(): J[k] = (J[k][0] + dx, J[k][1] + dy)
    return tuple(sorted((k, (int(round(v[0])), int(round(v[1])))) for k, v in J.items()))

@functools.lru_cache(maxsize=256)
def boneco_lay(J, tipo="piloto", dr=1, polegar=False):
    p = Pena(420, 660, *ANC_BON); d = dict(J); d["dir"] = dr; d["polegar"] = polegar
    _boneco(p, d, tipo); return p.fim()

def poe_moto(img, x, y, k, giro_roda, graus=0.0, piloto=None, cz=False, alpha=1.0):
    """Moto (rodas girando) + piloto, com a origem (chão, entre as rodas) em (x, y)."""
    r = roda_lay(); m = moto_lay()
    if cz: r, m = _cz("roda"), _cz("moto")
    a = math.radians(-graus); ca, sa = math.cos(a), math.sin(a)
    for wx in (-215, 215):
        px, py = wx * ca - (-92) * sa, wx * sa + (-92) * ca
        rr = reduz(r, k / E); poe_c(img, rr.rotate(-math.degrees(giro_roda) % 360, resample=Image.BICUBIC), x + px * k, y + py * k, 1.0, alpha=alpha, esc=1.0)
    poe(img, m, ANC_MOTO, x, y, k, graus, alpha)
    if piloto is not None:
        poe(img, cinza_lay(piloto) if cz else piloto, ANC_BON, x, y, k, graus, alpha)

@functools.lru_cache(maxsize=None)
def _cz(nome):
    return cinza_lay(roda_lay() if nome == "roda" else moto_lay())


# =====================================================================================================================
# objetos de cena
# =====================================================================================================================
def _icone_disco(p, cx, cy):
    p.circ(cx, cy, 58, METc, esp=4.5); p.circ(cx, cy, 30, BR, esp=3.5)
    for i in range(8):
        a = i * math.pi / 4 + 0.3; p.circ(cx + 44 * math.cos(a), cy + 44 * math.sin(a), 5, METe, esp=0)
    p.circ(cx, cy, 13, MET, esp=3.5)
    p.pol(curva([(cx + 22, cy - 66), (cx + 62, cy - 44), (cx + 72, cy - 6), (cx + 52, cy + 6), (cx + 34, cy - 20), (cx + 12, cy - 38)], 6), AZ, esp=4.5)   # pinça
    g = [(0, -20), (11, 0), (9, 12), (0, 18), (-9, 12), (-11, 0)]
    p.pol(curva([(cx + 70 + a, cy + 52 + b) for a, b in g], 6), AZc, esp=4)                                  # gota de fluido

def _icone_vela(p, cx, cy, graus=-24):
    def R(pts): return gira_pts([(cx + a, cy + b) for a, b in pts], graus, (cx, cy))
    p.pol(R([(-7, -84), (7, -84), (7, -62), (-7, -62)]), MET, esp=4)                                         # terminal
    p.pol(R([(-14, -64), (14, -64), (16, -8), (-16, -8)]), BR, esp=4.5)                                      # isolador
    for yy in (-50, -36, -22): p.traco(R([(-14, yy), (14, yy)]), (190, 198, 216), 4, esp=0)
    p.pol(R([(-27, -10), (27, -10), (27, 16), (-27, 16)]), MET, esp=4.5)                                     # sextavado
    p.traco(R([(-9, -8), (-9, 14)]), METe, 4, esp=0); p.traco(R([(9, -8), (9, 14)]), METe, 4, esp=0)
    p.pol(R([(-16, 16), (16, 16), (16, 58), (-16, 58)]), METc, esp=4.5)                                      # rosca
    for yy in (26, 37, 48): p.traco(R([(-15, yy - 4), (15, yy + 4)]), METe, 4, esp=0)
    p.traco(R([(0, 58), (0, 72)]), ESC, 6, esp=3); p.traco(R([(16, 58), (16, 80), (-2, 80)]), ESC, 6, esp=3)   # eletrodo

@functools.lru_cache(maxsize=None)
def balao_lay(icone, cauda):
    """Balão de fala com o ícone da pergunta + '?'. cauda: -1 aponta pra baixo à esquerda, +1 pra baixo à direita."""
    p = Pena(400, 310, 0, 0, esp=6)
    rabo = [(118, 196), (196, 196), (62, 292)] if cauda < 0 else [(204, 196), (282, 196), (338, 292)]
    def forma(col, **kw):
        p.rret(14, 14, 386, 216, 70, col, **kw); p.pol(rabo, col, **kw)
    forma(None, modo="c"); forma(BR, modo="f")
    if icone == "freio": _icone_disco(p, 128, 118)
    else: _icone_vela(p, 132, 116)
    p.txt("?", 292, 112, 150, AZ)
    return p.fim()

@functools.lru_cache(maxsize=None)
def pontinhos_lay():
    p = Pena(220, 170, 0, 0, esp=5)
    def forma(col, **kw):
        p.rret(12, 12, 208, 112, 50, col, **kw); p.pol([(60, 100), (104, 100), (40, 160)], col, **kw)
    forma(None, modo="c"); forma(BR, modo="f")
    for i in range(3): p.circ(66 + i * 44, 62, 13, AZ, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def crono_lay():
    p = Pena(280, 320, 140, 185, esp=6)
    p.rret(-17, -152, 17, -100, 7, MET)
    p.traco([(84, -100), (98, -114)], MET, 18); p.traco([(-84, -100), (-98, -114)], MET, 18)
    p.circ(0, 0, 108, AZ); p.circ(0, 0, 84, BR, esp=4)
    for i in range(12):
        a = i * math.pi / 6; r0 = 60 if i % 3 == 0 else 68
        p.traco([(r0 * math.sin(a), -r0 * math.cos(a)), (76 * math.sin(a), -76 * math.cos(a))], CONT, 6 if i % 3 == 0 else 4, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def dado_lay(n):
    """Dado grande (a moto 'rodando na sorte')."""
    p = Pena(220, 220, 110, 110, esp=6); p.rret(-78, -78, 78, 78, 24, BR)
    p.recorte(lambda col: p.rret(-78, -78, 78, 78, 24, col, esp=0), lambda col: p.rret(-78, 40, 78, 100, 0, col, esp=0), (214, 222, 238), (-90, -90, 90, 90))
    P = {1: [(0, 0)], 2: [(-38, -38), (38, 38)], 3: [(-40, -40), (0, 0), (40, 40)], 4: [(-38, -38), (38, -38), (-38, 38), (38, 38)],
         5: [(-40, -40), (40, -40), (0, 0), (-40, 40), (40, 40)], 6: [(-38, -44), (38, -44), (-38, 0), (38, 0), (-38, 44), (38, 44)]}[n]
    for x, y in P: p.circ(x, y, 14, CONT, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def caco_lay(v):
    p = Pena(120, 120, 60, 60, esp=5)
    p.pol([[(-40, -30), (30, -42), (44, 10), (-8, 38)], [(-36, -8), (10, -40), (40, 30), (-20, 36)], [(-30, -34), (38, -20), (18, 40), (-42, 14)]][v], BR)
    p.circ((-4, 6, 4)[v], (-4, 2, -6)[v], 9, CONT, esp=0); return p.fim()

@functools.lru_cache(maxsize=None)
def etiqueta_lay():
    """Etiqueta 'Vendida' pendurada no guidão (pequena, não compete com a legenda)."""
    p = Pena(300, 190, 150, 20, esp=5)
    p.traco([(0, 0), (-92, 80)], CONT, 5, esp=0)
    p.pol([(-118, 80), (-84, 44), (118, 44), (118, 116), (-84, 116)], BR); p.circ(-90, 80, 8, CONT, esp=0)
    p.txt("Vendida", 18, 80, 36, CONT); return p.fim()

@functools.lru_cache(maxsize=None)
def crono_g_lay():
    """Cronômetro grande da contagem 3, 2, 1 (o anel e o número entram por cima, quadro a quadro)."""
    p = Pena(520, 600, 260, 330, esp=7)
    p.rret(-28, -292, 28, -190, 10, MET)
    p.traco([(158, -186), (186, -214)], MET, 32); p.traco([(-158, -186), (-186, -214)], MET, 32)
    p.circ(0, 0, 205, AZ); p.circ(0, 0, 172, BR, esp=5)
    return p.fim()

@functools.lru_cache(maxsize=None)
def numero_lay(n):
    p = Pena(260, 260, 130, 130); p.txt(str(n), 0, 0, 180, CONT, esp=0); return p.fim()

def anel_contagem(frac):
    """Anel que esvazia (frac 1 -> 0), desenhado em 2x: trilho claro + arco azul a partir do alto, sentido horário."""
    n = 448; L = Image.new("RGBA", (n * 2, n * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = n
    d.ellipse((c - 416, c - 416, c + 416, c + 416), fill=(208, 220, 240, 255))
    if frac > 0.002: d.pieslice((c - 416, c - 416, c + 416, c + 416), -90, -90 + 360 * frac, fill=AZ + (255,) if len(AZ) == 3 else AZ)
    d.ellipse((c - 330, c - 330, c + 330, c + 330), fill=(250, 252, 255, 255))
    return L.resize((n, n), Image.LANCZOS)

@functools.lru_cache(maxsize=None)
def ponteiro_lay():
    p = Pena(190, 190, 95, 95, esp=3.5)
    p.traco([(0, 14), (0, -62)], AZe, 9); p.circ(0, 0, 11, CONT, esp=0); p.circ(0, 0, 4, BR, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def interrog_lay(tam=110):
    p = Pena(140, 160, 70, 80); p.txt("?", 0, 0, tam, BR, esp=6); return p.fim()

@functools.lru_cache(maxsize=None)
def gota_lay():
    p = Pena(50, 60, 25, 30, esp=3.5)
    p.pol(curva([(0, -20), (11, 0), (9, 12), (0, 18), (-9, 12), (-11, 0)], 6), AZc); return p.fim()

@functools.lru_cache(maxsize=None)
def postit_lay(v):
    p = Pena(150, 150, 75, 75)
    p.pol([(-56, -56), (56, -56), (56, 38), (38, 56), (-56, 56)], (255, 226, 130))
    p.pol([(56, 38), (38, 56), (38, 38)], (222, 190, 96), esp=3)
    if v == 0:
        for i, l in enumerate((70, 84, 52)): p.traco([(-38, -30 + i * 24), (-38 + l, -30 + i * 24)], CONT, 6, esp=0)
    elif v == 1: p.txt("?", -4, -4, 86, CONT)
    else:
        p.traco([(-34, -30), (34, -30)], CONT, 6, esp=0); p.traco(curva([(-34, -4), (-14, -14), (4, 2), (24, -8), (36, -2)], 6, False), CONT, 6, esp=0)
        p.traco([(-34, 24), (6, 24)], CONT, 6, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def calendario_lays():
    """Calendário de parede inteiro e as duas metades rasgadas."""
    p = Pena(260, 290, 130, 150, esp=5.5)
    corpo = lambda col, **kw: p.rret(-104, -104, 104, 118, 16, col, **kw)
    corpo(BR)
    p.recorte(lambda c: corpo(c, esp=0), lambda c: p.rret(-110, -110, 110, -52, 0, c, esp=0), AZ)
    p.traco([(-104, -52), (104, -52)], CONT, 5, esp=0)
    for x in (-52, 52): p.traco([(x, -124), (x, -88)], METc, 9, esp=4)
    for r in range(3):
        for c in range(4):
            x0 = -84 + c * 44; y0 = -34 + r * 48
            p.rret(x0, y0, x0 + 34, y0 + 36, 6, (222, 228, 240), esp=0)
            if (r, c) in ((0, 1), (1, 2), (2, 0)): p.txt("?", x0 + 17, y0 + 17, 30, (120, 130, 156))
    inteiro = p.fim()
    w, h = inteiro.size; m = Image.new("L", (w * 2, h * 2), 0); d = ImageDraw.Draw(m)
    zig = [(w * (0.50 + (0.06 if i % 2 else -0.05)) * 2, h * 2 * i / 9) for i in range(10)]
    d.polygon([(0, 0)] + zig + [(0, h * 2)], fill=255); m = m.resize((w, h), Image.LANCZOS)
    a = inteiro.getchannel("A"); e = inteiro.copy(); e.putalpha(ImageChops.multiply(a, m))
    dd = inteiro.copy(); dd.putalpha(ImageChops.multiply(a, ImageChops.invert(m)))
    return inteiro, e, dd

@functools.lru_cache(maxsize=None)
def nuvem_lay(v):
    p = Pena(320, 140, 0, 0, esc=0.9)
    for cx, cy, r in ((70, 90, 42), (130, 66, 56), (200, 76, 48), (250, 96, 36)): p.circ(cx, cy, r, (232, 242, 255), esp=0)
    p.rret(40, 84, 276, 130, 22, (232, 242, 255), esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def predios_lay():
    """Faixa de prédios chapados (repete sem emenda)."""
    w, h = 1400, 430; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    longe = [(0, 150, 230), (160, 120, 320), (300, 170, 250), (520, 130, 350), (700, 180, 270), (930, 140, 300), (1090, 160, 240), (1260, 140, 330)]
    for x, bw, bh in longe: d.rectangle((x, h - bh, x + bw, h), fill=(34, 110, 226))
    perto = [(40, 190, 210), (250, 150, 150), (420, 210, 250), (650, 170, 180), (840, 200, 230), (1060, 150, 160), (1220, 170, 200)]
    for i, (x, bw, bh) in enumerate(perto):
        d.rectangle((x, h - bh, x + bw, h), fill=(16, 86, 202))
        for yy in range(h - bh + 24, h - 40, 46):
            for xx in range(x + 22, x + bw - 34, 44): d.rectangle((xx, yy, xx + 22, yy + 24), fill=(58, 132, 238))
        if i % 2 == 0: d.rectangle((x + bw // 2 - 26, h - 62, x + bw // 2 + 26, h), fill=(10, 66, 168))
    return im

@functools.lru_cache(maxsize=None)
def pneus_lay():
    """Pilha de pneus (a oficina do G2)."""
    p = Pena(300, 300, 150, 290)
    for i in range(3):
        y = -34 - i * 50; p.rret(-134, y - 26, -14, y + 26, 22, (44, 50, 70)); p.traco([(-106, y), (-42, y)], (78, 88, 112), 7, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def selo_vale_lay():
    p = Pena(130, 130, 65, 65, esp=5.5)
    p.circ(0, 0, 46, mm.LIMAO)
    p.pol([(0, -28), (26, 0), (10, 0), (10, 26), (-10, 26), (-10, 0), (-26, 0)], CONT, esp=0)
    return p.fim()

@functools.lru_cache(maxsize=None)
def brilho4_lay():
    p = Pena(70, 70, 35, 35, esp=0)
    p.pol([(0, -30), (7, -7), (30, 0), (7, 7), (0, 30), (-7, 7), (-30, 0), (-7, -7)], BR, esp=0); return p.fim()

@functools.lru_cache(maxsize=64)
def anel_lay(w, h):
    """Anel limão desenhado por fora do print (destaca sem apagar nada)."""
    w, h = int(w), int(h); im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, w * 2 - 3, h * 2 - 3), min(h, 44), outline=CONT + (255,), width=18)
    d.rounded_rectangle((7, 7, w * 2 - 8, h * 2 - 8), min(h, 44) - 4, outline=mm.LIMAO + (255,), width=10)
    return im.resize((w, h), Image.LANCZOS)


# =====================================================================================================================
# fundos
# =====================================================================================================================
@functools.lru_cache(maxsize=None)
def ceu(): return mm.fundo_grad((0, 92, 218), (86, 160, 252))

def _raios(base, cx, cy, cor, n=18, fase=0.0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); big = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    for i in range(n):
        a0 = fase + 2 * math.pi * i / n; a1 = a0 + math.pi / n
        d.polygon([(cx * 2, cy * 2), (cx * 2 + 6000 * math.cos(a0), cy * 2 + 6000 * math.sin(a0)), (cx * 2 + 6000 * math.cos(a1), cy * 2 + 6000 * math.sin(a1))], fill=cor)
    ov = big.resize((W, H), Image.LANCZOS); out = base.copy(); out.alpha_composite(ov); return out

@functools.lru_cache(maxsize=None)
def fundo_acorda():
    return _raios(mm.fundo_grad((0, 80, 204), (44, 126, 246)), W / 2, 1000, (255, 255, 255, 17), fase=0.09)

@functools.lru_cache(maxsize=None)
def brilho_botao():
    gl = Image.new("RGBA", (860, 340), (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle((100, 96, 760, 244), 74, fill=(70, 150, 255, 255))
    return gl.filter(ImageFilter.GaussianBlur(30))

@functools.lru_cache(maxsize=None)
def fundo_cta():
    return _raios(mm.fundo_navy(), W / 2, 470, (40, 122, 245, 20), n=16, fase=0.2)


# =====================================================================================================================
# painéis de alerta (fala 2): a única hora em que a cor de alerta entra
# =====================================================================================================================
PW, PH = 840, 600

@functools.lru_cache(maxsize=None)
def _moldura():
    """Máscara de cantos redondos, contorno grosso e sombra chapada do painel (feitos uma vez, em 2x)."""
    tam = ((PW + 60) * 2, (PH + 60) * 2); box = (40, 40, (20 + PW) * 2, (20 + PH) * 2); fim = (PW + 60, PH + 60)
    m = Image.new("L", tam, 0); ImageDraw.Draw(m).rounded_rectangle(box, 80, fill=255)
    c = Image.new("RGBA", tam, (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle(box, 80, outline=CONT + (255,), width=18)
    sb = Image.new("RGBA", tam, (0, 0, 0, 0)); ImageDraw.Draw(sb).rounded_rectangle((box[0] + 28, box[1] + 32, box[2] + 28, box[3] + 32), 80, fill=CONT + (120,))
    return m.resize(fim, Image.LANCZOS), c.resize(fim, Image.LANCZOS), sb.resize(fim, Image.LANCZOS)

def _fecha_painel(p):
    """Recorta o desenho no quadro de cantos redondos, põe o contorno grosso e a sombra chapada."""
    m, c, sb = _moldura(); im = p.im.resize(m.size, Image.LANCZOS).convert("RGB").convert("RGBA"); im.putalpha(m)
    out = sb.copy(); out.alpha_composite(im); out.alpha_composite(c); return out

def _triangulo(p, cx, cy, r):
    p.pol([(cx, cy - r), (cx + r * 0.95, cy + r * 0.72), (cx - r * 0.95, cy + r * 0.72)], mm.ALERTA, esp=6)
    p.txt("!", cx, cy + r * 0.16, r * 1.15, BR)

def painel_freio(tl):
    """Freio borrachudo: a mão aperta o manete até encostar na manopla e a moto segue."""
    p = Pena(PW + 60, PH + 60, 20, 20, esc=1.0, esp=6)
    p.rret(0, 0, PW, PH, 0, mm.AMBAR, esp=0)
    for i in range(8):
        y = 34 + i * 76; x = ((i * 310 - tl * 1300) % 1300) - 260
        p.traco([(x, y), (x + 220, y)], (240, 152, 16), 12, esp=0)
    c = (tl % 0.9) / 0.9
    q = ease(c / 0.28) if c < 0.28 else (1.0 if c < 0.72 else 1 - ease_io((c - 0.72) / 0.28))
    treme = 3 * math.sin(tl * 60) * (1 if 0.28 < c < 0.72 else 0)
    p.traco([(-60, 366), (250, 366)], METe, 34)                                               # guidão
    p.traco([(262, 366), (590, 366)], ESC, 54)                                                # manopla
    for i in range(6): p.traco([(304 + i * 46, 344), (304 + i * 46, 388)], (74, 84, 110), 5, esp=0)
    p.rret(178, 310, 250, 408, 10, MET)                                                       # mesa do manete
    p.rret(150, 222, 268, 312, 14, (236, 240, 247))                                           # reservatório do fluido
    p.rret(168, 248, 250, 294, 7, (92, 82, 74), esp=3.5)                                      # fluido velho, escuro
    p.traco([(160, 222), (258, 222)], ESC, 13, esp=4)
    a = math.radians(lerp(-19, 4.5, q)); P0 = (240, 312); L = 372
    yl = lambda x: P0[1] + (x - P0[0]) * math.tan(a) + treme
    p.traco([P0, (P0[0] + L * 0.5, yl(P0[0] + L * 0.5) - 5), (P0[0] + L * math.cos(a), yl(P0[0] + L * math.cos(a)))], METc, 17)   # manete
    p.circ(P0[0] + L * math.cos(a), yl(P0[0] + L * math.cos(a)), 13, METc)
    p.circ(P0[0], P0[1], 9, ESC, esp=0)
    p.traco([(760, 700), (560, 468)], JAQ, 128)                                               # antebraço
    p.traco([(640, 548), (604, 580)], AZ, 22, esp=0)
    p.elipse(476, 420, 124, 50, LUVA)                                                         # palma
    for i, x in enumerate((372, 422, 472, 522)):
        p.traco([(x + 16, 410), (x + 20, (410 + yl(x)) / 2 + 6), (x - 2, yl(x) - 2)], LUVA, 40)
    p.traco([(330, 432), (352, 404)], LUVA, 36)
    if q > 0.6:                                                                               # manete "mole"
        for i in range(3):
            xx = 640 + i * 30; yy = yl(612) - 10
            p.traco(curva([(xx, yy - 26 - i * 6), (xx + 12, yy), (xx, yy + 26 + i * 6)], 6, False), BR, 7, esp=0)
    _triangulo(p, 706, 128, 78 * (1 + 0.05 * math.sin(tl * 9)))
    return _fecha_painel(p)

def _corrente(p, pts, passo=31):
    seg = [pts[0]]; resto = passo
    for a, b in zip(pts, pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); pos = resto
        while pos <= L:
            seg.append((a[0] + dx * pos / L, a[1] + dy * pos / L)); pos += passo
        resto = pos - L
    for i in range(len(seg) - 1): p.traco([seg[i], seg[i + 1]], METc if i % 2 else METe, 17, esp=3.5)
    for x, y in seg: p.circ(x, y, 4, CONT, esp=0)

def painel_corrente(tl):
    """Corrente estourada: a coroa girando, a corrente arrebenta e os elos voam."""
    p = Pena(PW + 60, PH + 60, 20, 20, esc=1.0, esp=6)
    p.rret(0, 0, PW, PH, 0, mm.ALERTA, esp=0)
    B = (548, 196); tb = 0.26; e = tl - tb
    for i in range(14):                                                                       # raios do estouro (tom sobre tom)
        a0 = 2 * math.pi * i / 14 + 0.1; a1 = a0 + math.pi / 14
        p.pol([B, (B[0] + 1400 * math.cos(a0), B[1] + 1400 * math.sin(a0)), (B[0] + 1400 * math.cos(a1), B[1] + 1400 * math.sin(a1))], (232, 56, 48), esp=0)
    C = (236, 326); ang = 520 * min(tl, tb) + (140 * (1 - math.exp(-3 * e)) if e > 0 else 0)
    dentes = []
    for i in range(22 * 4):
        a = math.radians(ang + i * 360 / 88); r = 152 if i % 4 in (0, 1) else 130
        dentes.append((C[0] + r * math.cos(a), C[1] + r * math.sin(a)))
    p.pol(dentes, METc)
    for i in range(5):
        a = math.radians(ang + i * 72); p.circ(C[0] + 78 * math.cos(a), C[1] + 78 * math.sin(a), 27, (190, 46, 44), esp=4)
    p.circ(C[0], C[1], 30, MET, esp=4.5); p.circ(C[0], C[1], 11, CONT, esp=0)
    vib = 4 * math.sin(tl * 70) if e < 0 else 0
    volta = [(C[0] + 143 * math.cos(math.radians(a)), C[1] + 143 * math.sin(math.radians(a))) for a in range(90, 271, 15)]
    topo = (C[0], C[1] - 143); dir_ = (900, 228)
    _corrente(p, [(900, 440)] + [(C[0] + 60, C[1] + 143)] + volta)
    if e < 0:
        _corrente(p, [topo, ((topo[0] + dir_[0]) / 2, (topo[1] + dir_[1]) / 2 + vib), dir_])
    else:
        m_ = mola(clamp(e / 1.0))
        aL = math.radians(4 + 60 * m_); LL = 300
        _corrente(p, [topo, (topo[0] + LL * 0.5 * math.cos(aL) + 14 * m_, topo[1] + LL * 0.5 * math.sin(aL) + 10), (topo[0] + LL * math.cos(aL), topo[1] + LL * math.sin(aL))])
        aR = math.radians(180 - 4 - 50 * m_); LR = 330
        _corrente(p, [dir_, (dir_[0] + LR * 0.5 * math.cos(aR) - 10 * m_, dir_[1] + LR * 0.5 * math.sin(aR) + 12), (dir_[0] + LR * math.cos(aR), dir_[1] + LR * math.sin(aR))])
        for i, (vx, vy, w) in enumerate(((-150, -470, 500), (190, -540, -420), (40, -360, 700))):   # elos voando
            x = B[0] + vx * e; y = B[1] + vy * e + 700 * e * e
            pts = gira_pts([(x - 15, y), (x + 15, y)], w * e, (x, y)); p.traco(pts, METc, 17, esp=3.5)
            for q_ in pts: p.circ(q_[0], q_[1], 4, CONT, esp=0)
        s = 150 * mola(clamp(e / 0.3)) * (1 - prog(e, 0.5, 0.35))
        if s > 4:
            est = [(B[0] + (s if i % 2 == 0 else s * 0.48) * math.cos(i * math.pi / 8 + 0.2), B[1] + (s if i % 2 == 0 else s * 0.48) * math.sin(i * math.pi / 8 + 0.2)) for i in range(16)]
            p.pol(est, BR, esp=5)
    return _fecha_painel(p)

@functools.lru_cache(maxsize=None)
def _painel_parada_base():
    p = Pena(PW + 60, PH + 60, 20, 20, esc=1.0, esp=6)
    p.rret(0, 0, PW, PH, 0, mm.AMBAR, esp=0)
    p.circ(250, 300, 250, (246, 160, 22), esp=0)
    p.rret(-10, 506, PW + 10, PH + 10, 0, ESC, esp=0); p.traco([(-10, 506), (PW + 10, 506)], CONT, 7, esp=0)
    for x in (60, 330, 600): p.traco([(x, 560), (x + 130, 560)], (150, 160, 182), 10, esp=0)
    for i in range(7):                                                                        # a semana (sem texto)
        x0 = 52 + i * 50; p.rret(x0, 44, x0 + 40, 88, 8, BR, esp=4)
        if i < 2: p.traco([(x0 + 10, 67), (x0 + 18, 75), (x0 + 30, 57)], METe, 6, esp=0)
    lay = p.im
    k = 0.74 * 2; x, y = (20 + 300) * 2, (20 + 508) * 2
    r = _cz("roda")
    for wx in (-215, 215): poe_c(lay, r, x + wx * k, y - 92 * k, k)
    poe(lay, _cz("moto"), ANC_MOTO, x, y, k)
    return lay

def painel_parada(tl):
    """Moto parada no meio da semana: moto no acostamento, piloto com a mão no capacete, a semana riscada no meio."""
    p = Pena(PW + 60, PH + 60, 20, 20, esc=1.0, esp=6); p.im = _painel_parada_base().copy(); p.d = ImageDraw.Draw(p.im)
    for i in range(3):                                                                        # fumacinha do motor
        f = ((tl * 0.7 + i / 3) % 1.0); x = 322 + 22 * math.sin(f * 5 + i); y = 292 - 120 * f; r = (10 + 16 * f) * min(1, (1 - f) * 4)
        def puff(col, **kw):
            p.circ(x - r * 0.7, y + r * 0.2, r * 0.8, col, **kw); p.circ(x + r * 0.1, y - r * 0.3, r, col, **kw); p.circ(x + r * 0.9, y + r * 0.25, r * 0.7, col, **kw)
        if r > 2: puff(None, modo="c", esp=4); puff((214, 220, 233), modo="f")
    b = 4 * math.sin(tl * 7)
    J = pose("desespero", cab=(0, b * 0.5), mao=(0, b * 0.5), mao2=(0, b * 0.5))
    poe(p.im, cinza_lay(boneco_lay(J)), ANC_BON, (20 + 676) * 2, (20 + 512) * 2, 0.84 * 2)
    kx = mola(prog(tl, 0.3, 0.35))
    if kx > 0.02:                                                                             # X vermelho no meio da semana
        for i in (2, 3):
            cx, cy = 52 + i * 50 + 20, 66; s = 15 * kx
            p.traco([(cx - s, cy - s), (cx + s, cy + s)], mm.ALERTA, 9, esp=3.5); p.traco([(cx - s, cy + s), (cx + s, cy - s)], mm.ALERTA, 9, esp=0)
    return _fecha_painel(p)

PAINEIS = (painel_freio, painel_corrente, painel_parada)


# =====================================================================================================================
# linha do tempo (tudo sai do tempo das falas)
# =====================================================================================================================
def tempos_da_peca(g):
    tp = voz.tempos(N, g); fim_g = None
    if g == "G1":                      # pausa com contagem 3, 2, 1 depois de "Responde rápido."
        tp = copy.deepcopy(tp)
        for x in tp["palavras"] + tp["falas"]: x["t0"] /= VEL; x["t1"] /= VEL
        fim_g = max(p["t1"] for p in tp["palavras"] if p["fala"] == 0)
        prox = min(p["t0"] for p in tp["palavras"] if p["fala"] == 1)
        tp["pausa"] = (fim_g + min(0.12, (prox - fim_g) / 2), PAUSA)          # (ponto de corte no áudio original, silêncio inserido)
        for p in tp["palavras"]:
            if p["fala"] >= 1: p["t0"] += PAUSA; p["t1"] += PAUSA
        for f in tp["falas"][1:]: f["t0"] += PAUSA; f["t1"] += PAUSA
    F = [voz.fala_t(tp, i) for i in range(8)]
    pt = lambda s, f=None, o=0: voz.palavra_t(tp, s, f, o)
    def corte(i):                      # corte na batida que cai na pausa antes da fala i
        alvo = F[i][0] - 0.10; b = som.tempo_forte(TRILHA, alvo)
        return b if F[i - 1][1] - 0.02 <= b <= F[i][0] + 0.12 else alvo
    def perto(t, tol=0.18):
        b = som.tempo_forte(TRILHA, t); return b if abs(b - t) <= tol else t
    T = dict(tp=tp, F=F, g=g)
    T["c1"], T["c2"], T["c3"], T["cta"] = corte(1), corte(2), corte(3), F[7][0] - 0.12
    if g == "G1":
        T.update(tBal=-0.14, tPulso=pt("fluido", 0), tR=pt("Responde", 0), mx0=520, k0=1.3, chao0=1420, V=620)
        T["stop0"] = T["tR"] - 0.12; T["stopD"] = 0.6
        T["tC"] = fim_g + 0.12; T["c1"] = T["tC"] + PAUSA                     # um número por segundo; no fim do "1" o vídeo segue
    else:
        fim = pt("mecânico", 0) + 0.6
        T.update(tBal=pt("perguntar", 0) - 0.06, tPulso=pt("vela", 0), tR=pt("Você", 0, 1), mx0=424, k0=0.96, chao0=1400, V=620)
        T["V"] = 260; T["stop0"] = 0.2; T["stopD"] = max(2.2, pt("Você", 0, 1) - 0.1 - 0.2)   # vem rodando devagar até o mecânico
    T["distF"] = T["V"] * (T["stop0"] + T["stopD"] / 2)
    T.setdefault("tC", T["c1"])
    T["tCal"] = pt("responder", 1); T["tRasga"] = pt("sua", 1) - 0.05
    T["tDado"] = pt("rodando", 1) - 0.15; T["tQuebra"] = pt("acaba", 2) + 0.05
    T["p"] = [perto(pt("freio", 2) - 0.14, 0.1), perto(pt("corrente", 2) - 0.1), perto(pt("moto parada", 2) - 0.1)]
    T["te"] = T["c3"] + 0.06
    # fala 4: Manutenção (o que trocar e quando, antes de dar problema)
    T["c4"] = F[4][0] - 0.1
    T["tTapM"] = max(pt("sabe", 4), T["c4"] + 0.8)
    T["tTrocar"] = max(pt("o que trocar", 4) - 0.05, T["tTapM"] + 0.4)
    T["tQuando"] = pt("quando", 4) - 0.08; T["tAntes"] = pt("antes", 4) - 0.05
    T["tSobe"] = max(T["tTrocar"] + 0.7, T["tQuando"] - 0.45)            # a página volta pra cena da estrada ("e quando")
    T["tTapH"] = max(T["tAntes"] - 0.12, T["tSobe"] + 0.75)              # toque na ampulheta
    T["tBalM"] = T["tTapH"] + 0.06                                       # abre o balão "Chegando a hora" ("antes de dar problema")
    # fala 5: Histórico (data, km, valor)
    T["t5"] = F[5][0] - 0.14
    T["tCada"] = max(pt("serviço", 5) - 0.1, T["t5"] + 0.3); T["tRol"] = 0.6
    T["tData"], T["tKm"], T["tValor"] = pt("data", 5), pt("km", 5), pt("valor", 5)
    # fala 6: exportar, vender, vale mais
    T["t6"] = F[6][0] - 0.1; T["volta"] = 0.6
    T["tAnel"] = T["t6"] + T["volta"] - 0.05
    T["tToque"] = max(pt("prova", 6), T["tAnel"] + 0.25)
    T["tEla"] = max(pt("tudo", 6) + 0.22, T["tToque"] + 0.4)          # cena final: celular abre espaço, a moto chega
    T["tVende"] = max(pt("vende", 6), T["tEla"] + 0.62)
    T["tVale"] = max(pt("e ela", 6) - 0.05, T["tVende"] + 0.5)
    T["dur"] = round(T["cta"] + max(mm.CTA_DUR, F[7][1] - T["cta"] + 0.6), 3)
    T["blocos"], T["tam_leg"] = blocos_a_mao(tp, g)
    return T

def blocos_a_mao(tp, g):
    """Blocos da legenda definidos à mão (respeitam as expressões, sem palavra sozinha) + UM corpo de letra pra todos."""
    limpa = lambda x: re.sub(r"[^\wÀ-ÿ]", "", x).lower(); blocos = []
    for i, linha in enumerate([LEG_GANCHO[g]] + LEG_CORPO):
        pal = [p for p in tp["palavras"] if p["fala"] == i]; k = 0
        for frase in linha.split("|"):
            n = len(frase.split()); b = pal[k:k + n]; k += n
            assert [limpa(p["w"]) for p in b] == [limpa(w) for w in frase.split()], (frase, [p["w"] for p in b])
            blocos.append([dict(p, w=w) for p, w in zip(b, frase.split())])
        assert k == len(pal), (i, linha)
    tam = 78
    while max(mm.larg(" ".join(p["w"] for p in b), 800, tam) for b in blocos) > (mm.TX1 - mm.TX0) - 12: tam -= 1
    return blocos, tam

def legenda_fixa(img, t, blocos, tam, y=330):
    """Igual à mm.legenda (cada palavra entra quando é falada), com o mesmo corpo em todos os blocos."""
    for i, b in enumerate(blocos):
        ini = b[0]["t0"] - 0.04; fim = blocos[i + 1][0]["t0"] - 0.04 if i + 1 < len(blocos) else b[-1]["t1"] + 0.45
        if not (ini <= t < fim): continue
        x = W / 2 - mm.larg(" ".join(p["w"] for p in b), 800, tam) / 2
        for p in b:
            dt = t - (p["t0"] - 0.04)
            if dt >= 0:
                k = 0.86 + 0.14 * mola(clamp(dt / 0.22)); lw = mm.larg(p["w"], 800, tam)
                mm.texto(img, p["w"], x + lw / 2, y + (1 - k) * tam * 0.5, 800, tam, mm.BRANCO, clamp(dt / 0.07), DEST[p["fala"]], AZc if p["w"].startswith("MinhaMoto") else mm.LIMAO, "m", True, k, 5)   # MinhaMoto sempre azul-claro
            x += mm.larg(p["w"] + " ", 800, tam)
        return

def efeitos(T):
    g = T["g"]; fx = [(0.02, "whoosh", -11), (T["tBal"], "pop", -7), (T["tPulso"], "pop", -11), (T["stop0"], "whoosh_desce", -13), (T["tR"], "pop", -7)]
    t = T["tR"] + 0.2
    while t < T["tC"] - 0.1: fx.append((t, "tique", -13)); t += 0.2
    if T["tC"] < T["c1"]:              # contagem: tique forte em cada número, tique leve no meio
        for i in range(3): fx += [(T["tC"] + i, "tique", -3), (T["tC"] + i, "pop", -12), (T["tC"] + i + 0.5, "tique", -15)]
    fx += [(T["c1"], "whoosh", -9)] + [(T["c1"] + 0.35 + i * 0.2, "pop", -13) for i in range(3)]
    fx += [(T["c1"] + 0.6 + i * 0.75, "pagina", -15) for i in range(3)]
    fx += [(T["tCal"], "pop", -10), (T["tRasga"], "pagina", -7)]
    fx += [(t, "whoosh", -10) for t in T["p"]] + [(T["p"][1] + 0.26, "soco", -13), (T["p"][2] + 0.3, "pop", -11)]
    fx += [(T["tDado"], "pop", -10), (T["tQuebra"], "soco", -9)]
    fx += [(T["c3"], "whoosh", -8), (T["te"] + 0.55, "pop", -9), (T["c4"], "whoosh", -13)]
    fx += [(T["tTrocar"], "pop", -12), (T["tSobe"], "whoosh", -17), (T["tQuando"], "pop", -12), (T["tTapH"], "clique", -6), (T["tBalM"], "pop", -9)]
    fx += [(T["t5"], "whoosh", -14)]
    fx += [(T[k], "pop", -11) for k in ("tData", "tKm", "tValor")]
    fx += [(T["t6"], "whoosh_desce", -14), (T["tAnel"], "pop", -12), (T["tToque"] - 0.5, "whoosh", -16), (T["tToque"], "clique", -4)]
    fx += [(T["tEla"], "whoosh", -10), (T["tVende"], "pop", -8), (T["tVale"] + 0.05, "pop", -7), (T["cta"], "whoosh", -9), (T["cta"] + 1.95, "clique", -5)]
    return fx


# =====================================================================================================================
# desenho de cada quadro
# =====================================================================================================================
NUVENS = ((120, 470, 0, 14), (640, 560, 1, 9), (980, 500, 2, 12))
REG_M = dict(lista=(26, 1842, 1154, 2440), marco=(62, 938, 774, 1142))    # destaques na Manutenção (px da página)
TOQUE_M = (606, 1248)                  # a ampulheta "2" da cena da estrada (abre o balão "Chegando a hora")
ROL_LISTA = 1300                       # rolagem com "Por quilometragem" inteira no zoom (o corte sob o cabeçalho cai no vão)
ROL_CENA = 342                         # rolagem com a cena da estrada logo abaixo do cabeçalho
REG = dict(data=(378, 1826, 632, 1886), km=(196, 1898, 424, 1956), valor=(866, 1752, 1094, 1816), exportar=(46, 1092, 1134, 1302))
TOQUE_XY = (590, 1197)                 # centro do botão "Exportar histórico" na página (px da captura)

def cria(g):
    T = tempos_da_peca(g); c1, c2, c3, cta_t = T["c1"], T["c2"], T["c3"], T["cta"]
    te, c4 = T["te"], T["c4"]

    def dist(t):
        t0, D, V = T["stop0"], T["stopD"], T["V"]
        if t < t0: return V * t
        u = min(t - t0, D); return V * t0 + V * (u - u * u / (2 * D))

    # ---------------- "antes": gancho em cor, depois cinza na metade de cima ----------------
    def cena_antes(t):
        s1 = ease_io(prog(t, c1, 0.5))
        chao = lerp(T["chao0"], 1400, s1); k = lerp(T["k0"], 1.22, s1)             # o "antes" ocupa o quadro inteiro
        mx = lerp(T["mx0"], 470, s1) - (1 - ease(prog(t, 0, 0.5))) * 300
        ds = dist(t); parado = t >= T["stop0"] + T["stopD"]
        im = ceu().copy()
        for x0, y0, v, vel in NUVENS:
            x = (x0 - ds * 0.06 - t * vel) % (W + 420) - 320
            mm.cola(im, nuvem_lay(v), x, y0)
        pr = predios_lay(); off = int(ds * 0.28) % pr.width; yb = int(chao - 70 - pr.height)
        for xx in (-off, -off + pr.width):
            if xx < W: mm.cola(im, pr, xx, yb)
        d = ImageDraw.Draw(im)
        d.rectangle((0, chao - 70, W, chao - 36), fill=(196, 210, 236)); d.rectangle((0, chao - 36, W, chao - 26), fill=(150, 166, 200))
        d.rectangle((0, chao - 26, W, H), fill=(46, 58, 92))
        off2 = ds % 280
        for x in range(-280, W + 280, 280): d.rounded_rectangle((x - off2, chao + 118, x - off2 + 140, chao + 134), 7, fill=(226, 232, 244))
        # oficina do G2: pilha de pneus, caixa e o mecânico (parceiro, de boné, sem rosto)
        if g == "G2":
            xm = 822 + (T["distF"] - ds) + s1 * 640
            if xm < W + 300:
                poe(im, pneus_lay(), (150, 290), xm + 172, chao - 30, 1.1)
                fala = prog(t, T["tBal"] - 0.15, 0.3) * (0.55 + 0.45 * math.cos((t - T["tBal"]) * 4.6))
                J = pose("mecanico", "mecanico2", ease_io(clamp(fala)), mao=(4 * math.sin(t * 5.3), 7 * math.sin(t * 7)), cab=(0, 2.5 * math.sin(t * 4.6)))
                d.ellipse((xm - 80, chao - 14, xm + 84, chao + 12), fill=(34, 44, 74))
                poe(im, boneco_lay(J, "mecanico", -1), ANC_BON, xm, chao, 1.12, 0, 1.0)
        # moto + piloto
        v = T["V"] * (1 - prog(t, T["stop0"], T["stopD"])) if t >= T["stop0"] else T["V"]
        freia = math.sin(math.pi * prog(t, T["stop0"], T["stopD"] + 0.25)) if t >= T["stop0"] else 0
        quica = 3 * math.sin(t * 15) * (v / T["V"]) + (1.6 * math.sin(t * 38) if (parado and t < c1) else 0)   # parado: motor em marcha lenta
        tp_ = T["stop0"] + T["stopD"] * 0.7
        qpe = ease_io(prog(t, tp_, 0.3))
        qco = ease_io(prog(t, c1 + 0.15, 0.35))
        if qco > 0:
            a = math.sin(2 * math.pi * (int(round((t - c1) * mm.FPS)) % 14) / 14)
            J = pose("parado", "coca", qco, mao=(13 * a * qco, 3 * abs(a) * qco), cab=(0, 2 * a * qco))
        else:
            J = pose("pilota", "parado", qpe, cab=(0, quica * 0.6), ombro=(0, quica * 0.4))
        if t >= c1:                                                             # fala 1: post-its voando (por trás da moto)
            for i in range(5):
                f = ((t - c1 - 0.45) * 0.36 + i * 0.2)
                vis = mola(prog(t, c1 + 0.45 + i * 0.12, 0.35)) * (1 - prog(t, T["p"][0] - 0.25, 0.3))
                if vis <= 0.02: continue
                f = f % 1.0; x = 120 + f * 850; y = (820 + (i % 3) * 130) + 34 * math.sin(f * 9 + i * 1.7)
                poe_c(im, postit_lay(i % 3), x, y, 0.8 * vis * min(1.0, math.sin(math.pi * f) * 5), 360 * f * (1 if i % 2 else -1) * 0.7 + i * 30)
        d.ellipse((mx - 300 * k, chao - 15 * k, mx + 300 * k, chao + 17 * k), fill=(30, 40, 70))
        poe_moto(im, mx, chao + quica * 0.5, k, ds / (RODA_R), graus=-2.6 * freia, piloto=boneco_lay(J))
        if v > 40:                                                              # riscos de velocidade
            for i in range(5):
                yy = chao - 60 * k - i * 78 * k; ph = (t * 3.1 + i * 0.37) % 1.0
                x1 = mx - 300 * k - ph * 220; ln = (60 + 90 * ((i * 7) % 3) / 2) * (v / T["V"])
                d.rounded_rectangle((x1 - ln, yy - 4, x1, yy + 4), 4, fill=(236, 244, 255))
        hx, hy = mx - 30 * k, chao - 516 * k                                    # cabeça do piloto
        sai = 1 - prog(t, T["tC"] - 0.05, 0.22)
        # balão da pergunta
        kb = mola(prog(t, T["tBal"], 0.42)) * sai
        if kb > 0.02:
            pulso = math.sin(math.pi * prog(t, T["tPulso"], 0.35)) if t >= T["tPulso"] else 0
            if g == "G1": bx, by, cau = 752, 602, -1
            else: bx, by, cau = 560 + min(200, T["distF"] - ds), 640, 1
            poe_c(im, balao_lay("freio" if g == "G1" else "vela", cau), bx, by + 6 * math.sin(t * 3.2), kb * (1 + 0.09 * pulso), 2.2 * math.sin(t * 2.4))
        # cronômetro em "Responde rápido" / "Você vai saber responder?"
        kc = mola(prog(t, T["tR"], 0.42)) * sai
        if kc > 0.02:
            cx, cy, kc = (214, 606, kc) if g == "G1" else (200, 640, kc * 0.9)
            tr = 4 * math.sin(t * 46)
            poe(im, crono_lay(), (140, 185), cx + tr, cy, kc, 3 * math.sin(t * 23))
            poe_c(im, ponteiro_lay().rotate(-((t - T["tR"]) * 420) % 360, resample=Image.BICUBIC), cx + tr, cy, kc)
        if t >= T["tR"] and sai > 0:                                             # suor da pressão
            for i in range(3):
                f = ((t - T["tR"]) * 1.5 + i / 3) % 1.0; ang = math.radians(200 + i * 35)
                poe_c(im, gota_lay(), hx + math.cos(ang) * (70 + 60 * f) * k, hy + math.sin(ang) * (70 + 60 * f) * k + 40 * f * f, 0.9 * (1 - 0.4 * f) * sai, 40 - i * 40)
        # pausa do gancho: cronômetro grande contando 3, 2, 1 (anel esvaziando, número pulsando)
        tC = T["tC"]
        if tC < c1 and tC - 0.05 <= t < c1 + 0.2:
            tc = max(0.0, t - tC); i = min(2, int(tc)); u = min(1.0, tc - i)
            kin = mola(prog(t, tC - 0.05, 0.4)) * (1 - prog(t, c1 - 0.04, 0.2))
            esc_ = prog(t, tC - 0.05, 0.25) * (1 - prog(t, c1 - 0.12, 0.14)) * 0.42
            if esc_ > 0: im = Image.blend(im, Image.new(im.mode, im.size, (8, 20, 48, 255)[:len(im.getbands())]), esc_)
            if kin > 0.02:
                bate = math.exp(-u * 9); cx, cy = 540 + 6 * math.sin(u * 60) * bate, 900
                poe(im, crono_g_lay(), (260, 330), cx, cy, 1.3 * kin * (1 + 0.025 * bate), 2.5 * math.sin(u * 50) * bate)
                poe_c(im, anel_contagem(clamp(1 - tc / PAUSA)), cx, cy, kin * (1 + 0.025 * bate), 0, 1.0, esc=1.0)
                poe_c(im, numero_lay(3 - i), cx, cy + 4, 1.3 * kin * (0.72 + 0.28 * mola(prog(u, 0, 0.32))) * (1 + 0.03 * math.sin(tc * 12)), 0, clamp(u / 0.08))
        # fala 1: interrogações, post-its voando, calendário rasgado
        if t >= c1:
            for i, (dx, dy, sz, rot) in enumerate(((-140, -84, 0.7, -14), (-22, -134, 0.8, 4), (104, -92, 0.66, 16))):
                ki = mola(prog(t, c1 + 0.35 + i * 0.2, 0.4)) * (1 - prog(t, T["p"][0] - 0.1, 0.2))
                if ki > 0.02: poe_c(im, interrog_lay(), hx + dx, hy + dy + 7 * math.sin(t * 3 + i * 2), sz * ki, rot + 5 * math.sin(t * 2.2 + i))
            kc2 = mola(prog(t, T["tCal"], 0.45))
            if kc2 > 0.02:
                inteiro, esq, dire = calendario_lays(); cx, cy = 838, 640; er = t - T["tRasga"]
                if er < 0: poe_c(im, inteiro, cx, cy + 5 * math.sin(t * 2.6), kc2, 5 + 2 * math.sin(t * 2))
                else:
                    ant = min(er, 0.12) / 0.12; e2 = max(0.0, er - 0.12)
                    some = 1 - prog(e2, 0.55, 0.25)
                    if some > 0.02:
                        poe_c(im, esq, cx - 6 * ant - 70 * e2 - 10 * e2 * e2, cy + 40 * e2 + 620 * e2 * e2, 1.0, 5 + 10 * ant + 50 * e2, some)
                        poe_c(im, dire, cx + 6 * ant + 90 * e2, cy - 30 * e2 + 760 * e2 * e2, 1.0, 5 - 10 * ant - 70 * e2, some)
        # "rodando na sorte": um dado grande é jogado pra cima e gira; em "a sorte acaba" ele estala e quebra
        td_ = t - T["tDado"]
        if td_ >= 0 and t < T["tQuebra"] + 0.9:
            dx_, dy0 = 846, 880; tq_ = t - T["tQuebra"]
            if tq_ < 0:
                per = 0.62; u = (td_ % per) / per; nb = int(td_ / per); kin = mola(prog(td_, 0, 0.35))
                yy = dy0 - 300 * 4 * u * (1 - u); esm = 1 + 0.12 * max(0.0, 1 - min(u, 1 - u) * 9)
                poe_c(im, dado_lay((3, 5, 2, 6, 1, 4)[nb % 6]), dx_ + 14 * math.sin(td_ * 3), yy, 1.5 * kin * esm, td_ * 250)
            else:
                if tq_ < 0.25: poe_c(im, brilho4_lay(), dx_, dy0 - 60, 5.5 * math.sin(math.pi * tq_ / 0.25), tq_ * 200)
                for i, (vx, vy) in enumerate(((-260, -520), (40, -640), (300, -430))):
                    a_ = 1 - prog(tq_, 0.55, 0.3)
                    if a_ > 0.02: poe_c(im, caco_lay(i), dx_ + vx * tq_, dy0 - 60 + vy * tq_ + 1500 * tq_ * tq_, 1.5, tq_ * (300 + 140 * i) * (1 if i % 2 else -1), a_)
        im = cinza_img(im, prog(t, c1, 0.45))
        # fala 2: três painéis de alerta, um por item
        if t >= T["p"][0] - 0.02:
            P = T["p"]
            esc_ = 0.55 * prog(t, P[0], 0.3) * (1 - prog(t, c3 - 0.36, 0.3))          # a cena recua (escurece) e o cartão vira o assunto
            if esc_ > 0: im = Image.blend(im, Image.new(im.mode, im.size, (20, 22, 30, 255)[:len(im.getbands())]), esc_)
            for i in range(3):
                ini = P[i]; fim = P[i + 1] if i < 2 else c3 - 0.34
                if t < ini: continue
                if t > fim + 0.36: continue
                tl = t - ini; ent = mola(prog(tl, 0, 0.5)); x = lerp(W + 520, 540, ent); rot = (-2.2, 2.0, -1.6)[i] + (1 - ent) * 8
                if t > fim:
                    s = ease_io(prog(t, fim, 0.34)); x = lerp(540, -520, s); rot -= 7 * s
                trem = 5 * math.sin(tl * 55) * (1 - prog(tl, 0.26, 0.4)) if (i == 1 and tl > 0.26) else 0
                poe_c(im, PAINEIS[i](tl), x + trem, 900, 1.07, rot, esc=1.0)
        return im

    # ---------------- "depois": o celular com as telas reais (Manutenção -> Histórico) ----------------
    def geo(t):
        """Largura/posição do celular e o estado da tela: (nomeA, rolA, nomeB, rolB, modo, q) + rolagem usada nos destaques."""
        z1 = ease_io(prog(t, c4, 0.7)); z2 = ease_io(prog(t, T["tCada"], T["tRol"])); z3 = ease_io(prog(t, T["t6"], T["volta"]))
        z4 = ease_io(prog(t, T["tEla"], 0.5))
        lw = 490 + 350 * z1 + 160 * z2 - 160 * z3 - 410 * z4
        topo = 458 + 2 * z1 + 88 * z4; cx = W / 2 + 222 * z4
        rolM = 1 + (ROL_LISTA - 1) * z1 - (ROL_LISTA - ROL_CENA) * ease_io(prog(t, T["tSobe"], 0.42)) \
               - 26 * prog(t, T["tBalM"], T["t5"] - T["tBalM"])                          # deriva leve com o balão aberto
        rolM = int(round(rolM))
        rolH = 1 + 1149 * z2 + 50 * prog(t, T["tData"] - 0.2, T["t6"] - T["tData"] + 0.2)
        rolH = int(round(lerp(rolH, 1, z3)))
        if t < T["t5"]:
            qb = prog(t, T["tBalM"], 0.16)
            tel = ("03", rolM, "32", rolM, "fade", round(qb, 3)) if qb > 0 else ("03", rolM, None, 0, None, 0)
            return int(round(lw)), cx, topo, tel, rolM
        qp = round(ease_io(prog(t, T["t5"], 0.42)), 3)
        tel = ("32", rolM, "06", rolH, "push", qp) if qp < 1 else ("06", rolH, None, 0, None, 0)
        return int(round(lw)), cx, topo, tel, rolH

    @functools.lru_cache(maxsize=4)
    def _pag(nome):
        """Página inteira (rolagem/, sem a barra de abas) + cabeçalho fixo, na resolução da captura.
        "32" = a Manutenção com o balão "Chegando a hora" aberto: a cena da estrada vem da captura 32 (mesmo estado, mesma
        rolagem; o resto da página é idêntico pixel a pixel) e o resto da rolagem/03, então a barra de abas nunca aparece."""
        if nome == "06": pag, vp = mm._rolagem("06-historico"), mm._tela("06-historico")
        else:
            pag, vp = mm._rolagem("03-manutencao"), mm._tela("03-manutencao")
            if nome == "32":
                v = mm._tela("32-chegando-a-hora"); pag = pag.copy(); pag.paste(v.crop((0, 680, mm.TELA_W, 1660)), (0, 680)); vp = v
        return pag, vp.crop((0, 0, mm.TELA_W, mm.CAB_H))

    @functools.lru_cache(maxsize=12)
    def _pag_esc(nome, tw, th):
        pag, cab = _pag(nome)
        if tw == mm.TELA_W: return pag, cab
        return (pag.resize((tw, int(round(pag.height * th / mm.TELA_H))), Image.LANCZOS),
                cab.resize((tw, int(round(mm.CAB_H * th / mm.TELA_H))), Image.LANCZOS))

    def _quadro_tela(nome, rol, tw, th):
        pag, cab = _pag_esc(nome, tw, th)
        y = min(pag.height - th, max(0, int(round(rol * th / mm.TELA_H))))
        im = pag.crop((0, y, tw, y + th)); im.paste(cab, (0, 0)); return im

    def tela_comp(tel, tw, th):
        a, ra, b_, rb, modo, q = tel
        A = _quadro_tela(a, ra, tw, th)
        if modo is None or q <= 0: return A
        B = _quadro_tela(b_, rb, tw, th)
        if q >= 1: return B
        if modo == "fade": return Image.blend(A, B, q)
        out = Image.new("RGB", (tw, th), (0, 0, 0))                                   # empurra (navegação do iOS)
        out.paste(Image.blend(A, Image.new("RGB", A.size, (0, 0, 0)), 0.4 * q), (int(round(-0.3 * tw * q)), 0))
        out.paste(B, (int(round(tw * (1 - q))), 0)); return out

    @functools.lru_cache(maxsize=6)
    def _corpo(lw):
        """O mesmo aparelho do mm.celular (moldura, cantos e máscara da tela idênticos), pra largura lw."""
        b = max(8, int(lw * 0.026)); tw = lw - 2 * b; th = int(tw * mm.TELA_H / mm.TELA_W)
        corpo = mm.celular(Image.new("RGB", (mm.TELA_W // 3, mm.TELA_H // 3), (0, 0, 0)), lw)
        return corpo, mm._mascara_tela(tw, th, int(lw * 0.135) - b), b, tw, th

    @functools.lru_cache(maxsize=3)
    def cel_lay(lw, tel, fixo):
        if not fixo: return mm.celular(tela_comp(tel, mm.TELA_W, mm.TELA_H), lw)     # zoom: o mm.celular de sempre
        corpo, masc, b, tw, th = _corpo(lw)
        tl = tela_comp(tel, tw, th).convert("RGBA"); tl.putalpha(masc)
        lay = corpo.copy(); lay.alpha_composite(tl, (b, b)); return lay

    @functools.lru_cache(maxsize=4)
    def sombra_cel(tam): return mm.sombra_de(mm.celular(Image.new("RGB", (mm.TELA_W // 4, mm.TELA_H // 4)), tam[0]), 34, 0.6, 26)

    def flutuantes(img, t, a):
        for i in range(12):
            x = 70 + (i * 377) % 940; y = 1880 - ((t * (26 + (i % 4) * 9) + i * 190) % 1560); r = 5 + (i % 3) * 3
            if i % 3 == 0: poe_c(img, brilho4_lay(), x, y, 0.5 + 0.2 * math.sin(t * 2 + i), t * 20 + i * 30, 0.5 * a)
            else: mm.disco(img, x, y, r, (255, 255, 255), 0.22 * a)

    def dedo_toca(img, x, y, td):
        """A mão chega, toca em (x, y) aos 0,5 s e sai."""
        if not (0 <= td < 0.88): return
        if td < 0.5: q = ease(td / 0.5); dx, dy, ad = lerp(220, 0, q), lerp(280, 0, q), clamp(td / 0.15)
        elif td < 0.62: dx, dy, ad = 0, -8 * math.sin((td - 0.5) / 0.12 * math.pi), 1.0
        else: q = ease((td - 0.62) / 0.26); dx, dy, ad = lerp(0, 200, q), lerp(0, 260, q), 1 - q
        mm.cola(img, mm._dedo(120), x - 10 + dx, y + 14 + dy, ad)

    def cena_depois(img, t):
        lw, cx, topo, tel, rol = geo(t)
        fixo = geo(t - 0.034)[0] == lw == geo(t + 0.034)[0]
        lay = cel_lay(lw, tel, fixo)
        en = mm.entrada_celular(t - te)
        b = max(8, int(lw * 0.026)); s = (lw - 2 * b) / mm.TELA_W
        # final: a moto bem cuidada chega ao lado do celular, ganha a etiqueta "Vendida" e o selo de "vale mais"
        if t >= T["tEla"] + 0.18:                         # entra depois que o celular abriu espaço (nunca atrás dele)
            e = t - T["tEla"] - 0.18; q = ease(prog(e, 0, 0.5)); mxx = lerp(-280, 306, q); ch = 1410; k = 0.68
            ds = 560 * 0.6 * (q - 1); bal = math.sin(math.pi * prog(e, 0.1, 0.75)) if e < 0.9 else 0
            ImageDraw.Draw(img).ellipse((mxx - 214, ch - 12, mxx + 214, ch + 14), fill=(0, 62, 170))
            J = pose("parado", "joinha", ease_io(prog(e, 0.45, 0.3)), mao=(0, 4 * math.sin(t * 6)))
            poe_moto(img, mxx, ch, k, ds / (RODA_R * k) * 2.2, graus=-2.2 * bal, piloto=boneco_lay(J, "piloto", 1, e > 0.6))
            for i, (dx, dy) in enumerate(((-150, -250), (60, -215), (150, -120))):
                f = ((t * 0.9 + i * 0.33) % 1.0); kk = math.sin(math.pi * f) * prog(e, 0.5, 0.2)
                if kk > 0.03: poe_c(img, brilho4_lay(), mxx + dx * 1.1, ch + dy * 1.1, 0.8 * kk, f * 90)
            tv_ = t - T["tVende"]
            if tv_ >= 0:                                  # "vende mais rápido": a etiqueta cai no guidão e balança
                ke = mola(prog(tv_, 0, 0.35)); hx_, hy_ = mxx + 128 * k, ch - 318 * k
                poe(img, etiqueta_lay(), (150, 20), hx_, hy_ - (1 - ke) * 90, 0.86, 14 * math.sin(tv_ * 5.5) * math.exp(-tv_ * 1.6), clamp(tv_ / 0.1))
            tv = t - T["tVale"]
            if tv >= 0:
                poe_c(img, selo_vale_lay(), 326, 896 - 9 * math.sin(tv * 5), 1.4 * mola(prog(tv, 0, 0.4)) * (1 + 0.05 * math.sin(tv * 9)))
                mm.particulas(img, 326, 896, tv, cores=(mm.LIMAO, BR, AZc), n=14, raio=180, seed=3, dur=0.5, tam=8)
        cy = topo + lay.height / 2
        cx0, cy0 = cx, cy + en["dy"]
        if t > te + 1.2:                                  # mesmo resultado do mm.poe_celular, com a sombra guardada por tamanho
            sh, pad, dy_ = sombra_cel(lay.size)
            mm.cola(img, sh, cx0 - lay.width / 2 - pad, cy0 - lay.height / 2 - pad + dy_); mm.cola(img, lay, cx0 - lay.width / 2, cy0 - lay.height / 2)
        else: mm.poe_celular(img, lay, cx0, cy0, en["alpha"], en["k"], en["ang_y"])
        if t < te + 0.9: return
        esq, top = cx - lay.width / 2, topo
        def na_tela(x, y): return esq + b + x * s, top + b + (y - rol) * s
        def anel(reg, ini, fim, pulsa=False):
            if not (ini <= t < fim): return
            x0, y0 = na_tela(reg[0], reg[1]); x1, y1 = na_tela(reg[2], reg[3]); kk = mola(prog(t, ini, 0.3))
            if pulsa: kk *= 1 + 0.05 * math.sin((t - ini) * 8)
            a = min(1.0, (fim - t) / 0.12)
            ly = anel_lay(round((x1 - x0) / 4) * 4 + 8, round((y1 - y0) / 4) * 4 + 8)
            mm.cola_centro(img, ly, (x0 + x1) / 2, (y0 + y1) / 2, a, 0.8 + 0.2 * kk)
        # Manutenção: o que trocar (lista por quilometragem) e quando (próximo marco, faltam 200 km)
        anel(REG_M["lista"], T["tTrocar"], T["tSobe"] + 0.05)
        anel(REG_M["marco"], T["tQuando"], T["tTapH"] - 0.08)
        if t < T["t5"]: dedo_toca(img, *na_tela(*TOQUE_M), t - (T["tTapH"] - 0.5))
        if 0 <= t - T["tTapH"] <= 0.5:
            x, y = na_tela(*TOQUE_M); mm.toque(img, x, y, t - T["tTapH"])
        # Histórico: data, km e valor; depois "Exportar histórico" (PDF para mostrar na venda)
        anel(REG["data"], T["tData"] - 0.05, T["tKm"] - 0.05)
        anel(REG["km"], T["tKm"] - 0.05, T["tValor"] - 0.05)
        anel(REG["valor"], T["tValor"] - 0.05, T["t6"] + 0.05)
        anel(REG["exportar"], T["tAnel"], T["tEla"] + 0.1, pulsa=True)
        tq = t - T["tToque"]
        if t >= T["t5"]: dedo_toca(img, *na_tela(*TOQUE_XY), t - (T["tToque"] - 0.5))
        if 0 <= tq <= 0.5:
            x, y = na_tela(*TOQUE_XY); mm.toque(img, x, y, tq); mm.particulas(img, x, y, tq, cores=(mm.LIMAO, BR), n=10, raio=150, seed=8, dur=0.45, tam=6)

    def desenha(t):
        if t < c3: img = cena_antes(t)
        else:                                              # virada: o cinza desliza inteiro pra esquerda e o lado azul entra com o celular
            img = fundo_acorda().copy(); flutuantes(img, t, 1.0)
            if t >= te: cena_depois(img, t)
            q = ease_io(prog(t, c3, 0.5))
            if q < 1:
                off = int(W * q); antes = cena_antes(c3 - 0.001).convert("RGB")
                img.paste(antes.crop((off, 0, W, H)), (0, 0))
                d = ImageDraw.Draw(img); d.rectangle((W - off - 2, 0, W - off + 14, H), fill=CONT); d.rectangle((W - off + 14, 0, W - off + 19, H), fill=BR)
        if t < cta_t: legenda_fixa(img, t, T["blocos"], T["tam_leg"])
        else:
            tl = t - cta_t; c = fundo_cta().copy()
            for i in range(12):                            # o CTA não congela: poeira subindo, brilho pulsando atrás do botão, faíscas
                f = (tl * (0.13 + 0.04 * (i % 3)) + i * 0.171) % 1.0
                mm.disco(c, 70 + (i * 251) % 940 + 26 * math.sin(tl * 1.3 + i), 1900 - 1500 * f, 5 + (i % 3) * 3, (70, 140, 240), 0.7 * math.sin(math.pi * f))
            ag = prog(tl, 1.3, 0.5)
            if ag > 0:
                pul = 0.5 + 0.5 * math.sin(tl * 4.4)
                poe_c(c, brilho_botao(), W / 2, 1140, 1.0 + 0.07 * pul, 0, ag * (0.3 + 0.6 * pul), esc=1.0)
            mm.cta(c, tl, fundo=False, cor_marca=AZc)
            ag2 = prog(tl, 1.0, 0.5)                       # a metade de cima também não congela: faíscas piscando em volta do logo
            if ag2 > 0:
                for i, (dx, dy) in enumerate(((-250, 420), (250, 360), (-300, 590), (300, 560), (-170, 320), (190, 640))):
                    f = (tl * 0.75 + i * 0.29) % 1.0; kk = math.sin(math.pi * f) * ag2
                    if kk > 0.03: poe_c(c, brilho4_lay(), W / 2 + dx, dy - 30 * f, 0.95 * kk, f * 120)
            if ag > 0:
                for i, (dx, dy) in enumerate(((-372, -58), (378, 44), (-300, 78), (330, -74))):
                    f = (tl * 0.8 + i * 0.27) % 1.0; kk = math.sin(math.pi * f) * ag
                    if kk > 0.03: poe_c(c, brilho4_lay(), W / 2 + dx, 1140 + dy, 0.9 * kk, f * 90)
            if tl < 0.4:                                   # íris em 2x (borda lisa), centrada no logo e sempre maior que ele
                m = Image.new("L", (W * 2, H * 2), 0); r = (250 + 1400 * ease_io(tl / 0.4)) * 2
                ImageDraw.Draw(m).ellipse((W - r, 880 - r, W + r, 880 + r), fill=255)
                img.paste(c, (0, 0), m.resize((W, H), Image.LANCZOS))
            else: img = c
        return img

    return T, desenha


# =====================================================================================================================
# saída
# =====================================================================================================================
def chaves(T):
    P = T["p"]
    return [0.0, 0.5, 1.2, T["tPulso"] + 0.2, T["tR"] + 0.6, T["tC"] + 1.5, T["c1"] + 0.25, T["c1"] + 1.4, T["tCal"] + 0.5, T["tRasga"] + 0.3,
            T["tDado"] + 0.3, T["tDado"] + 0.9, T["tQuebra"] + 0.1, T["tQuebra"] + 0.3,
            P[0] + 0.2, P[0] + 0.9, P[1] + 0.2, P[1] + 0.6, P[2] + 0.2, P[2] + 1.0, T["c3"] + 0.1, T["c3"] + 0.45, T["te"] + 0.8,
            T["c4"] + 0.35, T["c4"] + 0.9, T["tTrocar"] + 0.4, T["tSobe"] + 0.2, T["tQuando"] + 0.3, T["tTapH"] + 0.05, T["tBalM"] + 0.5,
            T["t5"] + 0.2, T["tCada"] + 0.8, T["tData"] + 0.15, T["tKm"] + 0.25, T["tValor"] + 0.3, T["t6"] + 0.3, T["tAnel"] + 0.2,
            T["tToque"] + 0.1, T["tEla"] + 0.35, T["tVende"] + 0.3, T["tVale"] + 0.4, T["cta"] + 0.2, T["cta"] + 1.2, T["cta"] + 2.1, T["cta"] + 3.6]

def voz_com_pausa(mp3, corte, pausa, saida):
    """Cópia da narração (acelerada VEL vezes com atempo, mesmo tom) com `pausa` s de silêncio inseridos em `corte`
    (corte já no tempo acelerado). O MP3 original não muda; o WAV é refeito do MP3 a cada render."""
    import subprocess, numpy as np, soundfile as sf
    bruto = saida.replace(".wav", "_orig.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", f"atempo={VEL:.4f}", "-ac", "1", "-ar", str(som.SR), bruto], check=True)
    x, sr = sf.read(bruto); k = int(corte * sr); f = int(0.015 * sr); a, b = x[:k].copy(), x[k:].copy()
    a[-f:] *= np.linspace(1, 0, f); b[:f] *= np.linspace(0, 1, f)
    sf.write(saida, np.concatenate([a, np.zeros(int(pausa * sr)), b]), sr); return saida

def main():
    g = next((a for a in sys.argv[1:] if a in ("G1", "G2")), "G1")
    T, desenha = cria(g); os.makedirs(TMP, exist_ok=True)
    base = os.path.join(voz.PECAS, f"R1-{N} - {NOME} - {g}")
    print(f"R1-{N} {g}: {T['dur']:.2f} s ({'voz real' if T['tp']['real'] else 'tempo estimado, sem voz'}) · CTA em {T['cta']:.2f} s")
    if "--quadros" in sys.argv:
        t0 = time.time(); ts = chaves(T)
        out = mm.render(None, T["dur"], desenha, so_quadros=ts, pasta_quadros=os.path.join(TMP, f"quadros_{g}"))
        print(f"{len(out)} quadros em {os.path.dirname(out[0])} · {(time.time() - t0) / len(out):.2f} s por quadro"); return
    wav = os.path.join(TMP, f"audio_{g}.wav"); arq_voz = T["tp"]["audio"]
    if T["tp"].get("pausa") and arq_voz: arq_voz = voz_com_pausa(arq_voz, *T["tp"]["pausa"], os.path.join(TMP, f"voz_{g}_pausa.wav"))
    tr = som.trilha(T["dur"], estilo=TRILHA, calmo=[(T["tC"], T["c3"])], subidas=[(T["c3"] - 1.0, T["c3"])], impactos=[T["c3"], T["cta"]], seed=11)
    if T["tC"] < T["c1"]:                                  # na contagem a trilha continua, mais baixa
        import numpy as np
        tt = np.arange(len(tr)) / som.SR; g_ = 1 - 0.55 * np.clip((tt - T["tC"]) / 0.3, 0, 1) * np.clip((T["c1"] - tt) / 0.3, 0, 1); tr = tr * g_
    som.mixar(wav, T["dur"], voz=arq_voz, trilha_=tr, sfx=efeitos(T))
    t0 = time.time(); mm.render(base + ".mp4", T["dur"], desenha, audio=wav)
    n = int(round(T["dur"] * mm.FPS)); print(f"{base}.mp4 · {n} quadros · {(time.time() - t0) / n:.2f} s por quadro")
    mm.folha_quadros(base + ".mp4", base + " - folha.jpg", fps=3, colunas=10, larg_q=216)
    momentos = [(0.0, "1º quadro"), (T["tPulso"] + 0.3, "gancho"), (T["p"][1] + 0.6, "alerta"), (T["te"] + 0.85, "celular inteiro"),
                (T["tTrocar"] + 0.4, "prova: o que trocar"), (T["tBalM"] + 0.5, "prova: chegando a hora"), (T["tKm"] + 0.2, "prova: Histórico"),
                (T["tToque"] + 0.12, "prova: Exportar"), (T["tVale"] + 0.4, "vale mais"), (T["cta"] + 3.4, "CTA")]
    mm.folha_recortes([desenha(t) for t, _ in momentos], base + " - recortes.jpg", [r for _, r in momentos])
    print("folha e recortes salvos")

if __name__ == "__main__":
    main()
