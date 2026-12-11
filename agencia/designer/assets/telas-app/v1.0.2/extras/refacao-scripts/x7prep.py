"""Rodada 7: prepara telas limpas (1179x2556) pro Tutorial e grava em /tmp/telas-titan/bk-x7-<nome>.png.
Nome bk- = as libs não passam de novo pelo corte automático.
- cabeçalho limpo (de uma página de referência) sem texto fantasma e SEM faixa preta: o conteúdo sobe
  pra logo abaixo do cabeçalho, começando no primeiro bloco inteiro;
- fim limpo: o conteúdo termina num vão (nada cortado), título de seção solto no pé sai, e o
  indicador de início fica num pé preto de 95 px.
uso: prep(nome, fonte, y=None, cab=None)
  fonte: caminho de imagem (tela 2556 ou página inteira de rolagem/)
  y: onde começar o conteúdo na fonte (procura o próximo vão a partir daí); None = logo abaixo do cabeçalho da fonte
  cab: arquivo de onde vem o cabeçalho (0..365); None = o da própria fonte."""
import numpy as np
from PIL import Image, ImageDraw
T = '/tmp/telas-titan'; R = T + '/rolagem'
H = 2556; TOPO = 365; W = 1179

def _vazio(a):
    g = a[:, 12:W - 12]
    return (g.max(1) - g.min(1) < 10) & (g.max(1) < 40)

def _blocos(u, ini, fim):
    """lista (a,b) de blocos de conteúdo entre ini e fim"""
    bl = []; y = ini
    while y < fim:
        while y < fim and u[y]: y += 1
        if y >= fim: break
        a = y
        while y < fim and not u[y]: y += 1
        bl.append((a, y))
    return bl

def prep(nome, fonte, y=None, cab=None, ghost=None, ate=None, pre=28, reserva=95):
    src = Image.open(fonte).convert('RGB')
    if src.height == H:
        src = src.copy(); ImageDraw.Draw(src).rectangle((0, H - 70, W, H), fill=(0, 0, 0))
    if src.height == H and not ate: ate = H - 70
    if ate: src = src.crop((0, 0, W, ate))
    a = np.asarray(src.convert('L')).astype(int); u = _vazio(a); L = len(u)
    ini = y if y is not None else (ghost or TOPO)
    # próximo vão de >= 14 linhas a partir de ini; o conteúdo começa no fim dele
    v = ini
    while v < L - 20 and not u[v:v + 14].all(): v += 1
    while v < L and u[v]: v += 1
    start = max(0, v - pre)
    out = Image.new('RGB', (W, H), (0, 0, 0))
    hdr = Image.open(cab).convert('RGB') if cab else src
    out.paste(hdr.crop((0, 0, W, TOPO)), (0, 0))
    disp = H - TOPO - reserva
    pedaco = src.crop((0, start, W, min(L, start + disp)))
    b = np.asarray(pedaco.convert('L')).astype(int); ub = _vazio(b)
    bl = _blocos(ub, 0, len(ub))
    # fim: descarta bloco cortado no pé
    if bl and bl[-1][1] >= len(ub) - 2:
        bl = bl[:-1]
    # título de seção solto no fim (bloco baixo, só uma linha de texto)
    while len(bl) > 1 and (bl[-1][1] - bl[-1][0]) < 70:
        bl = bl[:-1]
    fim = bl[-1][1] + 20 if bl else len(ub)
    out.paste(pedaco.crop((0, 0, W, min(fim, pedaco.height))), (0, TOPO))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((W // 2 - 210, H - 40, W // 2 + 210, H - 25), radius=8, fill=(235, 235, 240))
    dst = f'{T}/bk-x7-{nome}.png'
    out.save(dst)
    return dst

def folha(nome, fonte):
    """Folha capturada com o fundo escondido: só garante barra de status e indicador; copia."""
    src = Image.open(fonte).convert('RGB')
    dst = f'{T}/bk-x7-{nome}.png'; src.save(dst); return dst
