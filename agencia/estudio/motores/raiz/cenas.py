#!/usr/bin/env python3
"""Conteúdo de cada cena do Raiz (versão suave). Textos, opções e níveis ficam aqui, fáceis de trocar.
Cena = lista de camadas com cor já em luz linear e transparência; o palco só soma muro, luz e camadas."""
import json, pickle, sys
from fontes import *
TMP = "C:/Users/repal/estudio-mm/_tmp/raiz"; os.makedirs(TMP, exist_ok=True)
LM, HM, X0 = 1200, 1660, -60               # tela com 60 px de sobra de cada lado; pé do muro em y 1660
NIVEIS = [("0 a 1", "Garupa"), ("2 a 3", "Motoqueiro de domingo"), ("4", "Raiz"), ("5", "Nasceu de capacete")]
EDICAO = "Edição Quebrada"
PERG = [  # preparação, pergunta, opções, certa, letreiro da certa, tirada
    (["Você abriu espaço no corredor", "e o motoboy esticou a perna."], ["O que ele falou?"], ["Deu cãibra", "Valeu, parceiro!", "Vai virar à direita"], 1, ["Valeu,", "parceiro!"], ["Sem buzina, sem briga.", "Educação de capacete."]),
    (["O parceiro comprou", "um terreno com a moto."], ["O que rolou?"], ["Caiu da moto", "Trocou a moto num lote", "Parou em vaga alheia"], 0, ["Caiu", "da moto!"], ["Terreno à vista, sem escritura", "e sem desconto."]),
    (["A lendária Sete Galo"], ["é qual moto?"], ["CB 400", "XT 600", "CBX 750"], 2, ["CBX 750!"], ["Essa cantava", "antes do despertador."]),
    (["Motoboy chamou", "pro bololô."], ["O que vai rolar?"], ["Churrasco da firma", "Protesto com buzinaço", "Sorteio de entrega"], 1, ["Protesto", "com buzinaço!"], ["Mexeu com um,", "acordou o bairro inteiro."]),
    (["Qual moto ganhou o apelido de"], ["Viúva Negra?"], ["CB 400", "CG 125", "RD 350"], 2, ["RD 350!"], ["Acertou? Então sua primeira", "carteira era de papel."])]
ESQ, DIR = 140, 940; YO = (842, 962, 1082); YN = 1324; OW, OH = 800, 98
CW, CH = 760, 1040; CY = 866; LIN = (520, 640, 760, 880)
OFF, APOIO, AZP = (232, 238, 247), (176, 194, 222), (20, 44, 92)       # papel/letra, texto de apoio, azul de impressão
def lin(c): return (np.array(c, F32) / 255) ** 2.2

def papel(w, h, cor=OFF, seed=0):
    """Papel liso: grão quase invisível."""
    w, h = int(w), int(h); return (np.array(cor, F32) / 255 * (.985 + .03 * ruido(h, w, 4, seed, 2, .7))[..., None]).astype(F32)

TQ = [q for p in PERG for q in p[1]]; HP, HQ, HT = altura([x for p in PERG for x in p[0]], 32, "MED"), altura(TQ, 92, "TIT"), altura([x for p in PERG for x in p[5]], 37)       # mesmo corpo nas cinco perguntas
H2, HV, HN = altura([p[4][1] for p in PERG if len(p[4]) > 1], 100, "TIT"), altura(["Enquanto tiver estrada"], 30, "TXT", 416), altura([n for _, n in NIVEIS], 34, "TXT", 486)

class Cena:
    def __init__(s): s.p = []
    def camada(s, nome, A, C, x, y):
        """A = alfa, C = cor linear pré-multiplicada; (x, y) = canto em px do quadro. Mesmo nome: junta numa camada só."""
        x, y = int(round(x)), int(round(y)); h, w = A.shape
        for q in s.p:
            if q["nome"] == nome:
                x0, y0, x1, y1 = min(x, q["x"]), min(y, q["y"]), max(x + w, q["x"] + q["A"].shape[1]), max(y + h, q["y"] + q["A"].shape[0]); a = np.zeros((y1 - y0, x1 - x0), F32); c = np.zeros((*a.shape, 3), F32)
                z = np.s_[q["y"] - y0:q["y"] - y0 + q["A"].shape[0], q["x"] - x0:q["x"] - x0 + q["A"].shape[1]]; a[z] = q["A"]; c[z] = q["C"]; z = np.s_[y - y0:y - y0 + h, x - x0:x - x0 + w]; c[z] = c[z] * (1 - A[..., None]) + C; a[z] = a[z] * (1 - A) + A; q.update(x=x0, y=y0, A=a, C=c, ordem=s._ordem(*a.shape)); return
        s.p.append(dict(nome=nome, x=x, y=y, A=A.astype(F32), C=C.astype(F32), ordem=s._ordem(h, w)))
    @staticmethod
    def _ordem(h, w): return np.linspace(0, .89, w, dtype=F32)[None] + np.linspace(0, .11, h, dtype=F32)[:, None]
    def tinta(s, nome, m, x, y, cor, anc="e", gasto=0, seed=1):
        """Letra chapada, sem desgaste. anc: e = esquerda, c = centro; y = topo."""
        p = 22; m = np.pad(m, p); h, w = m.shape; f = gf(m, .35) * (1 - gasto * sm(.50, .80, ruido(h, w, 22, seed, 4, .7))); so = gf(m, 7) * .30; a = f + so * (1 - f); s.camada(nome, a, f[..., None] * lin(cor), (x if anc == "e" else x - (w - 2 * p) / 2) - p, y - p)
    def papel(s, nome, arte, cx, cy, ang=0.0, seed=0):
        """Papel colado liso: borda quase reta, sombra curta."""
        h, w = arte.shape[:2]; p = 30; n = (ruido(h, w, 90, seed, 3, .5) - .5) * 1.1; yy, xx = np.mgrid[0:h, 0:w].astype(F32); f = np.clip(np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) + n, 0, 1); luz = 1 + .05 * (ruido(h, w, 260, seed + 1, 3) - .5) + .03 * (ruido(h, w, 3, seed + 2, 2) - .5)
        f = np.pad(f, p); C = np.pad(np.clip(arte * luz[..., None], 0, 1) ** 2.2, ((p, p), (p, p), (0, 0))) * f[..., None]
        if ang: f = np.clip(gira(f, ang, False), 0, 1); C = np.clip(gira(C, ang, False), 0, 1)
        so = np.roll(gf(f, 8), 7, 0) * .42; s.camada(nome, f + so * (1 - f), C, cx - w / 2 - p, cy - h / 2 - p)

def assina(c, n=None):
    """Símbolo branco + MinhaMoto sempre em azul claro; numeração discreta à direita."""
    g = logo(40); c.tinta("assina", g, ESQ, 302, (222, 231, 245)); m, b = base_("MinhaMoto", 25); c.tinta("assina", m, ESQ + g.shape[1] + 15, 334 - b, AZUL_CLARO)
    if n: m, b = base_(f"{n}/5", 25); c.tinta("num", m, DIR - m.shape[1], 334 - b, OFF)

def linhas(txts, h, papel_, maxw=800): return [(*base_(x, h, papel_, maxw), h) for x in txts]
def bloco(ls, y, gap):
    """Empilha [(máscara, base, altura)] por linha de base. Devolve [(máscara, y do topo)] e a última linha de base."""
    out = []
    for m, b, h in ls: y += h; out.append((m, y - b)); y += gap
    return out, y - gap
def escreve(a, txt, h, nome, x, yb, cor, maxw=600, anc="e"):
    """Texto impresso no papel a, com linha de base em yb."""
    m, b = base_(txt, h, nome, maxw); z = np.zeros(a.shape[:2], F32); X = int(x if anc == "e" else x - m.shape[1] / 2); Y = int(yb - b); z[Y:Y + m.shape[0], X:X + m.shape[1]] = m; return tinge(a, z, cor)

def tarja(txt, h, alt=80, marg=34, seed=5):
    """Tira de papel do tamanho do texto."""
    m, b = base_(txt, h); a = papel(m.shape[1] + 2 * marg, alt, OFF, seed); return escreve(a, txt, h, "TXT", marg, alt / 2 + h / 2, TINTA, 9999)

# ---------- cenas ----------
def c_vinheta():
    c = Cena(); assina(c); h1 = altura(["Só Motoqueiro"], 999, "TIT", 780); y = 468 + h1; m, b = base_("Só Motoqueiro", h1, "TIT"); c.tinta("titulo", m, ESQ, y - b, OFF)
    if F_["raiz"] == "logo": m, h2 = logotipo(800); y += 84 + h2; c.tinta("titulo", m, ESQ, y - m.shape[0] + 1, LIMAO)
    else: h2 = altura(["Raiz"], 999, "TIT"); m, b = base_("Raiz", h2, "TIT", 801); y += 88 + h2; c.tinta("titulo", m, ESQ, y - b, LIMAO)
    y += 60 + h1; m, b = base_("Sabe", h1, "TIT"); c.tinta("titulo", m, ESQ, y - b, OFF)
    a = tarja(EDICAO, 31); c.papel("edicao", a, ESQ + a.shape[1] / 2, y + 120, 0, 8); m, b = base_("Errou? Volta pra garupa.", 35); c.tinta("errou", m, ESQ, y + 252 - b, OFF); return c

def opcao(i, txt, cor=OFF, caixa=AZP, tl=OFF):
    a = papel(OW, OH, cor, 60 + i); a[:, :96] = papel(96, OH, caixa, 5); em(a, alt_("ABC"[i], 36), 48, OH / 2, tl); return escreve(a, txt, 36, "TXT", 128, OH / 2 + 18, TINTA, OW - 160)

def c_pergunta(n):
    prep, q, ops, ce, _, _ = PERG[n]; c = Cena(); assina(c, n + 1)
    if n == 4:
        for m, y in bloco(linhas(("Só os", "de verdade"), altura(["de verdade"], 120, "TIT", 760), "TIT"), 480, 56)[0]: c.tinta("verdade", m, ESQ, y, LIMAO)
    tot = HP * len(prep) + 30 * (len(prep) - 1) + 56 + HQ; b_, y = bloco(linhas(prep, HP, "MED"), 428 + (290 - tot) / 2, 30); [c.tinta("pergunta", m, ESQ, yy, APOIO) for m, yy in b_]; [c.tinta("pergunta", m, ESQ, yy, OFF) for m, yy in bloco(linhas(q, HQ, "TIT"), y + 56, 0)[0]]
    for i, o in enumerate(ops): c.papel(f"op{i}", opcao(i, o), 540, YO[i], 0, 70 + i)
    for k in (5, 4, 3, 2, 1): m = alt_(str(k), 122, "TIT"); c.tinta(f"n{k}", m, 540, YN - m.shape[0] / 2, LIMAO, "c")
    c.papel("certa", opcao(ce, ops[ce], LIMAO, TINTA, LIMAO), 540, YO[ce], 0, 70 + ce); return c

def c_resposta(n):
    _, _, _, _, L, T = PERG[n]; c = Cena(); assina(c, n + 1); l = linhas(L[:1], 136 if len(L) > 1 else 150, "TIT") + linhas(L[1:], H2, "TIT")
    for i, (m, y) in enumerate(bloco(l, 436 if len(L) > 1 else 490, 54)[0]): c.tinta(f"c{i}", m, ESQ, y, LIMAO)
    if n == 1:       # placa de terreno, com carimbo azul
        w, h = 520, 320; a = papel(w, h, OFF, 7); yy, xx = np.mgrid[0:h, 0:w]; bd = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy)); tinge(a, ((bd > 14) & (bd < 18)).astype(F32), AZP); escreve(a, "Vende-se", 62, "TIT", w / 2, 150, TINTA, 420, "c"); escreve(a, "este terreno", 36, "TXT", w / 2, 226, TINTA, 420, "c"); c.papel("placa", a, ESQ + w / 2, 962, 0, 12)
        m = alt_("Vendido", 42, "TIT"); hh, ww = 84, m.shape[1] + 56; a = papel(ww, hh, (28, 96, 204), 3); em(a, m, ww / 2, hh / 2, OFF); c.papel("carimbo", a, ESQ + w - 20, 1112, 4, 13)
    for i, x in enumerate(T): m, b = base_(x, HT); c.tinta(f"t{i}", m, ESQ, 1342 + 68 * i - b, OFF)
    return c

def capacete(w, h):
    """Retrato 3x4: só o capacete, viseira fechada."""
    s = 4; im = Image.new("RGB", (w * s, h * s), (196, 210, 232)); d = ImageDraw.Draw(im); W_, H_ = w * s, h * s; c = W_ / 2; P = lambda *p: [(c + a * W_, b * H_) for a, b in p]
    d.polygon(P((-.50, 1), (-.44, .87), (-.18, .75), (.18, .75), (.44, .87), (.50, 1)), fill=(13, 28, 62)); d.rounded_rectangle((c - .315 * W_, H_ * .12, c + .315 * W_, H_ * .78), int(.30 * W_), fill=(24, 62, 136)); d.rounded_rectangle((c - .275 * W_, H_ * .33, c + .275 * W_, H_ * .575), int(.11 * W_), fill=(8, 16, 38)); d.polygon(P((-.20, .37), (-.06, .36), (-.13, .53), (-.22, .50)), fill=(58, 92, 150)); d.rectangle((c - .03 * W_, H_ * .12, c + .03 * W_, H_ * .33), fill=OFF); return np.asarray(im.resize((w, h), Image.LANCZOS), F32) / 255

def c_placar():
    c = Cena(); a = papel(CW, CH, OFF, 20); yy, xx = np.mgrid[0:CH, 0:CW].astype(F32); a[:128] = papel(CW, 128, (26, 66, 146), 3); fio = lambda y: tinge(a, ((np.abs(yy - y) < 1) & (xx > 48) & (xx < CW - 48)).astype(F32), (188, 201, 222))
    escreve(a, "Carteirinha de Raiz", 36, "TXT", 48, 82, OFF, 540); em(a, logo(54), CW - 100, 64, OFF); a[176:428, 48:248] = capacete(200, 252)
    for k, (r, v) in enumerate((("Nome", "Você"), ("Edição", "Quebrada"), ("Validade", "Enquanto tiver estrada"))): escreve(a, r, 17, "MED", 288, 194 + 90 * k, (84, 106, 146)); escreve(a, v, HV, "TXT", 288, 236 + 90 * k, TINTA, 424)
    def nivel(a_, k, dx, y, forte): escreve(a_, NIVEIS[k][0], 28, "TXT", 60 - dx, y + 14, TINTA if forte else (46, 84, 150), 130); escreve(a_, NIVEIS[k][1], HN, "TXT", 212 - dx, y + HN / 2, TINTA, 500)
    for k, y in enumerate(LIN): nivel(a, k, 0, y, False); fio(y - 60)
    fio(LIN[-1] + 60); escreve(a, "Quantas você acertou?", 25, "TXT", CW / 2, CH - 38, (46, 84, 150), anc="c"); c.papel("carta", a, 540, CY, 0, 77)
    for k, y in enumerate(LIN): t = papel(CW - 48, 104, LIMAO, 60 + k); nivel(t, k, 24, 52, True); c.camada(f"nv{k}", np.ones(t.shape[:2], F32), np.clip(t, 0, 1) ** 2.2, 540 - CW / 2 + 24, CY - CH / 2 + y - 52)
    return c

def c_isca():
    c = Cena(); assina(c); b_, _ = bloco([z for x, h in (("E na sua", 92), ("quebrada,", 150), ("como chama isso?", 92)) for z in linhas([x], altura([x], h, "TIT"), "TIT")], 490, 64)
    for i, (m, y) in enumerate(b_): c.tinta(f"q{i}", m, ESQ, y, LIMAO if i == 1 else OFF)
    a = tarja("Comente seu nível", 37, 94, 38); c.papel("comente", a, ESQ + a.shape[1] / 2, 1150, 0, 5)
    for nm, x, y in (("marque", "Marque o parceiro", 1300), ("errar", "que vai errar tudo", 1368)): m, b = base_(x, 37); c.tinta(nm, m, ESQ, y - b, OFF)
    return c

def c_siga():
    """Siga -> Baixe: o nome fica parado em azul claro e só a linha de cima troca. Os selos entram limpos, por cima (episodio.py)."""
    c = Cena(); c.tinta("logo", logo(196), 540, 486, OFF, "c")
    for nm, x in (("siga", "Siga o"), ("baixe", "Baixe agora o")): m, b = base_(x, 60, "TIT"); c.tinta(nm, m, 540, 862 - b, OFF, "c")
    c.tinta("nome", base_("MinhaMoto", 200, "MARCA", 780)[0], 540, 922, AZUL_CLARO, "c")
    q = [base_(x, 35) for x in ("Toda semana tem", "Raiz")]; w = q[0][0].shape[1] + 16 + q[1][0].shape[1]; x = 540 - w / 2; c.tinta("toda", q[0][0], x, 1180 - q[0][1], OFF); c.tinta("toda", q[1][0], x + w - q[1][0].shape[1], 1180 - q[1][1], LIMAO); return c

CENAS = dict([("vinheta", c_vinheta)] + sum([[(f"p{n + 1}", lambda n=n: c_pergunta(n)), (f"r{n + 1}", lambda n=n: c_resposta(n))] for n in range(5)], []) + [("placar", c_placar), ("isca", c_isca), ("siga", c_siga)])
