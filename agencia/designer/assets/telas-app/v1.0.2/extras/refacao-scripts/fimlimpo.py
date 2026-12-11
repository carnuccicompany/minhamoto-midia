"""Fim de tela limpo (regra 1 da REVISAO3): a tela nunca termina numa linha cortada com o
indicador de início em cima do texto. Corta no último vão preto entre blocos perto do fim,
pinta o resto de preto e desenha o indicador de início no lugar certo.

Uso: from fimlimpo import fim_limpo; im2 = fim_limpo(Image.open(p))
     python3 fimlimpo.py entrada.png saida.png [max_perda]
"""
import sys
import numpy as np
from PIL import Image, ImageDraw


def _vazias(arr, y0, y1, x0, x1, lim=10):
    seg = arr[y0:y1, x0:x1]
    return (seg.max(axis=(1, 2)) < lim)


def _fim_container(im, a, W, H, s, fundo, lim_sup, banda, indicador):
    # tela dentro de um cartão grande (lista, ficha): corta num vão vazio DENTRO do cartão
    # e estende esse vão (com as bordas do cartão) até o fim, sem linha cortada.
    c = a[:, int(W * 0.12):int(W * 0.88)]
    uni = (c.max(axis=1) - c.min(axis=1)).max(axis=1) < 8
    # só estende faixa ESCURA e sem cor (fundo de cartão); nunca botão azul/colorido
    med = c.mean(axis=1)
    escura = (med.max(axis=1) < 70) & ((med.max(axis=1) - med.min(axis=1)) < 18)
    uni = uni & escura
    y = fundo
    while y > lim_sup:
        if uni[y - banda:y].all():
            yy = y - banda
            while yy > 0 and uni[yy - 1]:
                yy -= 1
            corte = (yy + y) // 2
            # não terminar logo abaixo de um título solto
            out = im.copy()
            linha = im.crop((0, corte, W, corte + 1))
            for yy2 in range(corte, H):
                out.paste(linha, (0, yy2))
            d = ImageDraw.Draw(out)
            if indicador:
                d.rounded_rectangle((W // 2 - int(205 * s), H - int(36 * s), W // 2 + int(205 * s), H - int(22 * s)),
                                    radius=int(7 * s), fill=(255, 255, 255))
            return out
        y -= 1
    return None


def fim_limpo(im, max_perda=0.16, banda=14, indicador=True, topo_min=None):
    im = im.convert('RGB')
    if termina_em_botao(im):
        return None  # folha que termina em botão: celular inteiro, sem corte
    W, H = im.size
    a = np.asarray(im).astype(int)
    s = H / 2556.0
    # área útil: acima do indicador original (que fica em ~H-36*s)
    fundo = int(H - 70 * s)
    lim_sup = int(H * (1 - max_perda))
    if topo_min is not None:
        lim_sup = max(lim_sup, topo_min)
    vaz = _vazias(a, 0, H, int(W * 0.04), int(W * 0.96))
    # procura, de baixo pra cima, a banda vazia mais baixa que termina antes de 'fundo'
    y = fundo
    corte = None
    while y > lim_sup:
        if vaz[y - banda:y].all():
            # sobe até o começo do vão pra cortar no meio dele
            yy = y - banda
            while yy > 0 and vaz[yy - 1]:
                yy -= 1
            corte = (yy + y) // 2 if (y - yy) < 60 * s else yy + int(24 * s)
            break
        y -= 1
    # se o que existe abaixo de 'fundo' já é vazio até a borda, nada a fazer
    if corte is None:
        if vaz[fundo - banda:fundo].all():
            corte = fundo
        else:
            r = _fim_container(im, a, W, H, s, fundo, lim_sup, banda, indicador)
            if r is not None:
                return r
            # sem vão: pelo menos nada de texto sobrando embaixo do indicador
            out = im.copy(); d = ImageDraw.Draw(out)
            y0 = H - int(44 * s)
            while y0 > H - int(90 * s) and not vaz[y0 - 1]:
                y0 -= 1
            d.rectangle((0, y0, W, H), fill=(0, 0, 0))
            if indicador:
                d.rounded_rectangle((W // 2 - int(205 * s), H - int(36 * s), W // 2 + int(205 * s), H - int(22 * s)),
                                    radius=int(7 * s), fill=(255, 255, 255))
            return out
    # não terminar num título de seção solto (ex.: "outubro 2026" sem nada embaixo)
    for _ in range(3):
        y = corte
        while y > 0 and vaz[y - 1]:
            y -= 1
        fim_bloco = y
        while y > 0 and not vaz[y - 1]:
            y -= 1
        ini_bloco = y
        if fim_bloco - ini_bloco < 80 * s and ini_bloco > lim_sup - 200 * s:
            yy = ini_bloco
            while yy > 0 and vaz[yy - 1]:
                yy -= 1
            corte = (yy + ini_bloco) // 2
        else:
            break
    out = im.copy()
    d = ImageDraw.Draw(out)
    d.rectangle((0, corte, W, H), fill=(0, 0, 0))
    if indicador:
        d.rounded_rectangle((W // 2 - int(205 * s), H - int(36 * s), W // 2 + int(205 * s), H - int(22 * s)),
                            radius=int(7 * s), fill=(255, 255, 255))
    return out


def termina_em_botao(im, frac=0.16):
    """Folha que termina em botão (azul/verde do app) no pé: não cortar (celular inteiro)."""
    a = np.asarray(im.convert('RGB')).astype(int)
    H = a.shape[0]
    b = a[int(H * (1 - frac)):]
    mx = b.max(2); mn = b.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    cor = (sat > 0.45) & (mx > 120)
    return cor.mean() > 0.04


if __name__ == '__main__':
    mp = float(sys.argv[3]) if len(sys.argv) > 3 else 0.16
    r = fim_limpo(Image.open(sys.argv[1]), mp)
    if r is None:
        print('SEM VAO', sys.argv[1]); sys.exit(1)
    r.save(sys.argv[2]); print('ok', sys.argv[2])

