"""Rodada 8: Manutenção da marca em página única: cabeçalho (título, modelo, km) + "Por quilometragem" e
"Por tempo", cortando o card da estrada. Fim num vão limpo, sem preto grande. Saída: <marca>/fixo-m8-pag.png"""
import sys, numpy as np
from PIL import Image, ImageDraw
H_T = 2556
def faz(m):
    im = Image.open(f'/tmp/telas-marca/{m}/rolagem/03-manutencao.png').convert('RGB')
    a = np.asarray(im).astype(int); W = a.shape[1]; lum = a.mean(2)
    viva = (lum > 40).sum(1)          # pixels claros por linha
    # card da estrada: primeira linha após 500 com >60% da largura "viva"
    top = next(y for y in range(500, a.shape[0]) if viva[y] > 0.6 * W)
    bot = next(y for y in range(top + 200, a.shape[0]) if viva[y] < 0.05 * W)
    H0 = top - 18                      # cabeçalho até logo antes do card
    s0 = bot + 10                      # corpo começa no vão abaixo do card (antes de "Por quilometragem")
    vazio = (lum > 14).sum(1) < 3
    lim = s0 + (H_T - 110 - H0)
    fim = max(y for y in range(s0 + 400, min(lim, a.shape[0])) if vazio[y] and vazio[y - 1] and vazio[y - 2])
    # recua até o início do vão (não cortar card)
    while vazio[fim - 1]: fim -= 1
    fim += 24
    out = Image.new('RGB', (W, H_T), (0, 0, 0))
    out.paste(im.crop((0, 0, W, H0)), (0, 0))
    out.paste(im.crop((0, s0, W, fim)), (0, H0))
    d = ImageDraw.Draw(out); d.rounded_rectangle((W // 2 - 205, H_T - 36, W // 2 + 205, H_T - 22), radius=7, fill=(255, 255, 255))
    out.save(f'/tmp/telas-marca/{m}/fixo-m8-pag.png')
    usado = H0 + (fim - s0)
    print(m, 'H0', H0, 'corpo', s0, fim, 'preto %.0f%%' % (100 * (H_T - usado) / H_T))
for m in sys.argv[1:]: faz(m)
