"""Folha (sheet) sobre fundo borrado → fundo liso escuro, preservando a folha inteira (inclusive as quinas
arredondadas e a borda clara) e o texto da barra de status.
Rodada 8: a versão anterior pintava retângulos (cinza +17) que deixavam quadrados nas quinas.
Rodada 9: detecta também a base da folha (quinas de baixo) e deixa o fundo liso.
Geometria da folha do app (1179 px de largura): margem lateral x0=23, raio das quinas R=100."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
X0, R = 23, 100
FUNDO = np.array([12, 12, 14], float)

def _left(lum, r):
    row = lum[r]
    for x in range(3, row.shape[0] // 2):
        if row[x] >= 35 and row[x] - row[x - 3] > 15:
            return x
    return None

def topo_folha(a):
    """Linha T do topo da borda da folha, achada pelo desenho da quina (esq. da borda em T+2≈104, T+16≈70, T+40≈45)."""
    lum = a.mean(2); H = lum.shape[0]
    alvo = {2: 103, 6: 90, 16: 69, 40: 44, 80: 26}
    best = None
    for T in range(175, H - 200):
        ok = 0; err = 0
        for k, v in alvo.items():
            x = _left(lum, T + k)
            if x is None or abs(x - v) > 6: break
            err += abs(x - v); ok += 1
        if ok == len(alvo) and (best is None or err < best[0]):
            best = (err, T)
            if err <= 6: break
    return None if best is None else best[1]

def base_folha(a, T):
    """Linha B da base da folha (quinas de baixo arredondadas, espelho do topo). None = a folha vai até o fim da tela."""
    lum = a.mean(2); H = lum.shape[0]
    alvo = {2: 103, 6: 90, 16: 69, 40: 44, 80: 26}
    best = None
    for B in range(H - 3, max(T + 400, H - 400), -1):
        ok = 0; err = 0
        for k, v in alvo.items():
            x = _left(lum, B - k)
            if x is None or abs(x - v) > 8: break
            err += abs(x - v); ok += 1
        if ok == len(alvo) and (best is None or err < best[0]):
            best = (err, B)
            if err <= 8: break
    return None if best is None else best[1]

def mascara_folha(W, H, T, B=None, ss=4):
    m = Image.new('L', (W * ss, H * ss), 0)
    fim = (H + R) if B is None else B
    ImageDraw.Draw(m).rounded_rectangle([X0 * ss, T * ss, (W - X0) * ss - 1, fim * ss], radius=R * ss, fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    # 1 px de folga pra fora: a borda antisserrilhada original fica intacta
    m = m.filter(ImageFilter.MaxFilter(3))
    return np.asarray(m).astype(float) / 255

def limpa_fundo(im, forca=None, app=0.05):
    a = np.asarray(im.convert('RGB')).astype(float); H, W, _ = a.shape
    T = topo_folha(a)
    if T is None:
        return None
    B = base_folha(a, T)
    folha = mascara_folha(W, H, T, B)
    lum = a.mean(2); sat = (a.max(2) - a.min(2)) / np.maximum(a.max(2), 1)
    # texto da barra de status (claro, sem cor) nas primeiras 170 linhas
    txt = np.clip((lum - 175) / 45, 0, 1) * (sat < 0.2); txt[170:, :] = 0
    if B is not None:
        # indicador de início abaixo da folha (claro, sem cor) também fica
        ind = np.clip((lum - 175) / 45, 0, 1) * (sat < 0.2); ind[:B + 4, :] = 0; txt = np.maximum(txt, ind)
    keep = np.maximum(folha, txt)[..., None]
    # fundo: o próprio app escurecido e sem cor (como o iOS escurece atrás da folha), sem manchas coloridas
    # rodada 9: fundo liso (os anéis/manchas do app ainda apareciam em cinza a 38%)
    cinza = lum[..., None].repeat(3, 2)
    fundo = FUNDO * 0.6 + cinza * app   # app>0.05 só em telas sem anéis/manchas atrás (ex.: listas)
    out = a * keep + fundo * (1 - keep)
    return Image.fromarray(out.clip(0, 255).astype('uint8')), T

if __name__ == '__main__':
    import sys
    r = limpa_fundo(Image.open(sys.argv[1]))
    if r is None: print('sem folha'); sys.exit(1)
    r[0].save(sys.argv[2]); print('topo', r[1])
