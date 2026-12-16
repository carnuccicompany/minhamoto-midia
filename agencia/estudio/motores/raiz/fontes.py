#!/usr/bin/env python3
"""A letra do Raiz num lugar só. Para trocar a fonte do vídeo inteiro, mude OPCAO (ou a variável de ambiente RAIZ_OPCAO).
Todas já estavam no projeto, com licença SIL OFL 1.1 (uso comercial livre)."""
import sys
sys.dont_write_bytecode = True
from tinta import *
OPCAO = os.environ.get("RAIZ_OPCAO", "B")       # B = escolhida pelo Léo em 15/12
_ES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilos_mm", "fontes")).replace("\\", "/"); _PR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "direcao-v2", "fontes")).replace("\\", "/"); _TMP = "C:/Users/repal/estudio-mm/_tmp/raiz"
def _ttf(nome):
    """Converte o woff2 do projeto para ttf na pasta temporária (o PIL não lê woff2)."""
    d = f"{_TMP}/{nome}.ttf"
    if not os.path.exists(d): from fontTools.ttLib import TTFont; f = TTFont(f"{_PR}/{nome}.woff2"); f.flavor = None; f.save(d)
    return d
def _pop(p): return f"{_ES}/poppins-latin-{p}-normal.ttf"
# papel da letra -> (arquivo, entreletra em fração do corpo, inclinação)
_A = dict(TIT=(_pop(800), -.030, 0), TXT=(_pop(700), -.012, 0), MED=(_pop(500), -.008, 0))
OPCOES = dict(
    A=dict(_A, raiz="letra"),
    B=dict(_A, TIT=(_pop(800), -.030, .20), raiz="letra"),
    C=dict(TIT=(_ttf("sora-latin-800-normal"), -.040, 0), TXT=(_ttf("sora-latin-800-normal"), -.022, 0), MED=(_ttf("montserrat-latin-600-normal"), -.010, 0), raiz="letra"),
    D=dict(_A, raiz="logo"))
F_ = dict(OPCOES[OPCAO]); F_["MARCA"] = F_["TIT"][:2] + (0,)       # o nome MinhaMoto nunca inclina

@functools.lru_cache(maxsize=None)
def _f(arq, tam): return ImageFont.truetype(arq, tam)
def escrita(txt, papel_, tam):
    """Máscara 0..1 recortada na tinta + distância do topo à linha de base + altura da maiúscula. Desenhada em 3x e reduzida."""
    arq, ent, inc = F_[papel_]; k = 3; f = _f(arq, max(8, int(round(tam * k)))); asc, desc = f.getmetrics(); pad = int(tam * k * .4); w = int(f.getlength(txt) + 2 * pad + abs(ent) * tam * k * len(txt)); H = asc + desc + 2 * pad; im = Image.new("L", (w, H)); d = ImageDraw.Draw(im); x = float(pad)
    for i, ch in enumerate(txt): d.text((x, pad), ch, font=f, fill=255); x += (f.getlength(txt[i:i + 2]) - f.getlength(txt[i + 1]) if i + 1 < len(txt) else 0) + (ent if ch != " " and txt[i + 1:i + 2] != " " else 0) * tam * k
    b = pad + asc
    if inc: im = im.transform((w + int(H * inc), H), Image.AFFINE, (1, inc, -inc * b, 0, 1, 0), Image.BICUBIC)
    bb = im.getbbox(); bb = (bb[0], bb[1] - (bb[1] - b) % k, bb[2], bb[3]); im = im.crop(bb); m = np.asarray(im.resize((max(1, round(im.width / k)), max(1, round(im.height / k))), Image.LANCZOS), F32) / 255; return m, (b - bb[1]) / k
@functools.lru_cache(maxsize=None)
def _cap(papel_): z = _f(F_[papel_][0], 1000).getbbox("H"); return (z[3] - z[1]) / 1000
def base_(txt, h, papel_="TXT", maxw=800):
    """Linha com maiúscula de h px, sem passar de maxw. Devolve (máscara, topo até a linha de base)."""
    t = h / _cap(papel_); m, b = escrita(txt, papel_, t); return (m, b) if m.shape[1] <= maxw + 1 else escrita(txt, papel_, t * maxw / m.shape[1])
def altura(txts, h, papel_="TXT", maxw=800):
    """Maior altura de maiúscula (até h) em que todas as linhas cabem em maxw: mantém o mesmo corpo no conjunto."""
    return min([h] + [100 * maxw / base_(t, 100, papel_, 1e9)[0].shape[1] for t in txts])
def alt_(*a, **k): return base_(*a, **k)[0]

# ---------- "Raiz" desenhada ----------
def logotipo(larg):
    """Letreiro próprio: traço único, grosso e redondo, com encontro de traços suavizado. Devolve (máscara, altura da maiúscula)."""
    U = 900; e = .240 * U; w, h = int(3.15 * U), int(1.5 * U); ox, oy = int(.2 * U), int(.25 * U); im = Image.new("L", (w, h)); d = ImageDraw.Draw(im)
    def traco(pts, g=1.0):
        p = [(ox + x * U, oy + y * U) for x, y in pts]; d.line(p, fill=255, width=int(e * g), joint="curve"); r = e * g / 2
        for x, y in p: d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    arco = lambda cx, cy, rx, ry, a, b: [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in np.linspace(math.radians(a), math.radians(b), 60)]
    T, B, X = .125, .875, .425                                            # eixo do topo, da base e da altura de x
    traco([(.125, B), (.125, T)]); traco([(.125, T), (.42, T)] + arco(.42, .335, .225, .21, -90, 90) + [(.125, .545)]); traco([(.40, .545), (.655, B)])
    cx = 1.165; q = .022; traco(arco(cx, (X + B) / 2, .240, (B - X) / 2 - q * .3, 0, 360)); traco([(cx, X + q), (cx + .20, X + q)], .9); traco([(cx, B - q), (cx + .20, B - q)], .9); traco([(cx + .250, X), (cx + .250, B)])
    ix = 1.725; traco([(ix, X + .02), (ix, B)]); d.ellipse([ox + (ix - .148) * U, oy - .055 * U, ox + (ix + .148) * U, oy + .241 * U], fill=255)
    zx = 2.03; traco([(zx, X), (zx + .475, X), (zx + .01, B), (zx + .49, B)])
    a = np.asarray(im, F32) / 255; a = np.clip((gf(a, .020 * U) - .5) * 14 + .5, 0, 1); ys, xs = np.where(a > .5); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; k = larg / a.shape[1]; m = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((int(larg), int(a.shape[0] * k)), Image.LANCZOS), F32) / 255; return m, U * k
