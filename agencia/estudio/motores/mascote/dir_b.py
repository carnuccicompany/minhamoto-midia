#!/usr/bin/env python3
"""Direção B, "Direto na câmera": gráfica e editorial. Cores chapadas, palavra gigante atrás e peças de moto recortadas (3D próprio, cena.glsl)."""
from quadros import *
PECAS = {"coroa": (10, (.35, -.45, .2, 0)), "disco": (11, (-.25, .5, 0, 0)), "vela": (12, (0, 0, -.5, 0)), "corrente": (13, (.5, .25, .35, 0)), "oleo": (14, (.12, -.4, .12, 0)), "porca": (15, (.55, -.6, .2, 0))}
def traca_pecas(nomes=None, spp=110, lado=900):
    from tracador import traca, tom
    for n in nomes or PECAS:
        c, cam = PECAS[n]; cor, _, al = traca(c, w=lado, h=lado, spp=spp, cam=cam, fala=False); cor = limpa(cor / np.maximum(al, 1e-3)[..., None] * (al > 0)[..., None]); im = np.dstack([tom(cor, 1.05), al]); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8), "RGBA").save(f"{TMP}/p_{n}.png"); print(n, flush=True)
def peca(im, n, cx, cy, lado, graus=0, sombra=.45, desfoque=0):
    p = Image.open(f"{TMP}/p_{n}.png"); p = p.crop(p.getbbox()); k = lado / max(p.size); p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
    if graus: p = p.rotate(graus, Image.BICUBIC, expand=True)
    if desfoque: q = Image.new("RGBA", (p.width + 80, p.height + 80)); q.paste(p, (40, 40)); a = np.asarray(q, F32); al = gaussian_filter(a[..., 3], desfoque); c = np.stack([gaussian_filter(a[..., i] * a[..., 3] / 255, desfoque) for i in range(3)], -1) / np.maximum(al / 255, 1e-3)[..., None]; p = Image.fromarray(np.clip(np.dstack([c, al]), 0, 255).astype(np.uint8), "RGBA")
    x, y = int(cx - p.width / 2), int(cy - p.height / 2); s = Image.new("L", im.size); s.paste(p.getchannel("A"), (x + 14, y + 26)); s = s.filter(ImageFilter.GaussianBlur(24)).point(lambda v: int(v * sombra)); im.paste((1, 8, 26), (0, 0), s); im.paste(p, (x, y), p)
def gigante(im, txt, x, yb, tam, cor, peso=800):
    """Palavra enorme de fundo, sangrando para fora do quadro."""
    m = escrita(txt, peso, tam, -.045); im.paste(cor, (int(x), int(yb - tam * 1.1)), m)
def nome_quadro(im, x, y, alt=34, cor=BRANCO, porca=LIMAO): l = letreiro(NOMES["quadro"], alt, cor, porca, entre=1.52, **LET_B); im.paste(l, (x, y), l)
def poe(im, nome, esc, x, y, **k): return img(junta(np.asarray(im, F32) / 255, pose(nome, esc), x, y, **k))
FUNDO2 = (20, 92, 208)
def b1():
    im = Image.new("RGB", (W, H), AZUL); d = ImageDraw.Draw(im)
    for i, (x, yb) in enumerate(((-120, 340), (-420, 1010))): gigante(im, "óleo óleo", x, yb, 640, FUNDO2)
    d.rectangle((84, 486, 996, 1400), fill=PRETO); q = Image.new("RGB", (W, H), PRETO); gigante(q, "óleo", -70, 1010, 640, (9, 30, 72)); im.paste(q.crop((84, 486, 996, 1400)), (84, 486))
    peca(im, "disco", 948, 560, 430); peca(im, "coroa", 120, 1130, 470, -8)
    im = poe(im, "quiz-nome", 1.92, -28, 384, pe=1312, sombra=.55); d = ImageDraw.Draw(im); d.rectangle((0, 1300, W, H), fill=PRETO); d.rectangle((140, 1300, 260, 1308), fill=LIMAO)
    peca(im, "vela", 968, 1150, 290, 12, .6); nome_quadro(im, 140, 304)
    for i, t in enumerate(("Você trocou o óleo", "da sua moto quando?")): poe_texto(im, t, 140, 1396 + 84 * i, 800, 74, BRANCO)
    return im
def b2():
    im = Image.new("RGB", (W, H), PRETO); d = ImageDraw.Draw(im); gigante(im, "A", 70, 1471, 1130, AZUL)
    peca(im, "coroa", 1010, 900, 520, 10, .5); im = poe(im, "quiz-resumo", 1.96, 96, 690, pe=1482, sombra=.6); d = ImageDraw.Draw(im); d.rectangle((0, 1470, W, H), fill=AZUL)
    peca(im, "corrente", 560, 1490, 1240, 0, .6)
    d = ImageDraw.Draw(im); m = escrita("A letra", 800, 46); d.rectangle((140, 306, 140 + m.width + 44, 378), fill=LIMAO); poe_texto(im, "A letra", 162, 358, 800, 46, PRETO)
    for i, t in enumerate(("Olho no prazo", "e no nível do óleo")): poe_texto(im, t, 140, 484 + 98 * i, 800, 86, BRANCO)
    return im
def b3():
    im = Image.new("RGB", (W, H), AZUL); d = ImageDraw.Draw(im); gigante(im, "óleo óleo", -150, 660, 640, FUNDO2); d.ellipse((330, 520, 1290, 1480), fill=PRETO)
    peca(im, "disco", 985, 640, 440); fl, fx, fy = 432, 70, 414; f = celular(fl); s = Image.new("L", im.size); s.paste(f.getchannel("A"), (fx + 16, fy + 34)); im.paste((1, 8, 26), (0, 0), s.filter(ImageFilter.GaussianBlur(32)).point(lambda v: int(v * .6)))
    d.rectangle((0, 1420, W, H), fill=PRETO); peca(im, "corrente", 560, 1690, 1300, 0, 0); b = im.crop((0, 1420, W, H)); im.paste(Image.blend(b, Image.new("RGB", b.size, PRETO), .5), (0, 1420)); d = ImageDraw.Draw(im); fr = np.zeros((H, W), F32); fr[1420:] = 1; im = poe(im, "quiz-virada", 1.62, 366, 730, frente=fr, pe=1426, sombra=.5); im.paste(f, (fx, fy), f)
    a = pose("quiz-virada", 1.62); mk = np.asarray(a.getchannel("A")).copy(); mk[:, 320:] = 0; a.putalpha(Image.fromarray(mk)); im.paste(a, (366, 730), a); nome_quadro(im, 560, 304); return im
def direcao_B(n): return {"B-1": b1, "B-2": b2, "B-3": b3}[n]()
def folha():
    """As duas direções lado a lado: gancho grande, "A letra" e o app ao lado."""
    g, cw, top = 48, 1155, 190; f = Image.new("RGB", (2 * cw + 3 * g, top + 1351 + 2 * g), (8, 12, 22))
    for k, (l, t) in enumerate((("A", "Balcão da oficina"), ("B", "Direto na câmera"))):
        x = g + k * (cw + g); poe_texto(f, l, x, 138, 800, 110, LIMAO); poe_texto(f, t, x + 120, 136, 700, 78, BRANCO); f.paste(Image.open(f"{SAI}/{l}-1.png").resize((760, 1351), Image.LANCZOS), (x, top))
        for i in (2, 3): f.paste(Image.open(f"{SAI}/{l}-{i}.png").resize((374, 665), Image.LANCZOS), (x + 781, top + (i - 2) * 686))
    f.save(f"{SAI}/Direcoes.jpg", quality=93)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "folha": folha(); sys.exit()
    if a[0] == "pecas": traca_pecas(a[1:] or None)
    else:
        for n in a: direcao_B(n).save(f"{SAI}/{n}.png"); print(n)
