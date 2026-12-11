"""Grava a imagem EXATA que entrou na tela de cada celular, pra o QA v2 (qa/checar2.py).
Saída: /home/claude/refazer/final/_telas/<ID>-<card>[-<k>].png, 300 px de largura.
- Libs HTML (dvlib_t, dvlib_b, m01v2, gerar_marcas): chamar dump_html(ID, card, html) por card.
- Libs raster (edit/kit.py put_screen/warp_screen): kit chama registra(img) e o hook no Image.save
  grava o que foi registrado quando o card é salvo em final/<ID>/<NN>.jpg."""
import os, re, io, base64, glob
from PIL import Image

D = '/home/claude/refazer/final/_telas'
_RX = re.compile(r"<div class='tela'><img src='data:image/(?:png|jpeg);base64,([^']+)'")
_RXF = re.compile(r"<div class='fone' style='left:(-?\d+)px;top:(-?\d+)px;width:(\d+)px;height:(\d+)px'>\s*<div class='tela'><img src='data:image/(?:png|jpeg);base64,([^']+)'")
CARD_H = 1350
_PEND = []


def _salva(ID, card, k, im):
    os.makedirs(D, exist_ok=True)
    im = im.convert('RGB')
    w = 300; h = max(1, round(im.height * w / im.width))
    nome = f'{ID}-{int(card):02d}' + (f'-{k}' if k else '') + '.png'
    im.resize((w, h), Image.LANCZOS).save(os.path.join(D, nome))


def limpa_card(ID, card):
    for f in glob.glob(os.path.join(D, f'{ID}-{int(card):02d}*.png')):
        os.remove(f)


def _visivel(im, top, W, H):
    """Recorta a tela para a parte que de fato aparece no card (container .tela e borda do card)."""
    w, hh = W - 26, H - 26
    sh = im.height * w / im.width                     # altura da tela escalada no card
    vis = min(hh, CARD_H - (top + 13), sh)
    if vis <= 0: return None
    f = vis / sh
    return im.crop((0, 0, im.width, max(1, int(round(im.height * f)))))


def dump_html(ID, card, html):
    limpa_card(ID, card)
    achados = _RXF.findall(html)
    if achados:
        for k, (l, t, W, H, b) in enumerate(achados):
            im = Image.open(io.BytesIO(base64.b64decode(b)))
            v = _visivel(im, int(t), int(W), int(H))
            if v is not None: _salva(ID, card, k, v)
        return
    for k, b in enumerate(_RX.findall(html)):
        _salva(ID, card, k, Image.open(io.BytesIO(base64.b64decode(b))))


def registra(img):
    _PEND.append(img.copy())


_RXP = re.compile(r'/home/claude/refazer/final/([A-Z]{1,2}\d\d)/(\d\d)\.jpg$')
_orig_save = Image.Image.save


def _save(self, fp, *a, **kw):
    r = _orig_save(self, fp, *a, **kw)
    if isinstance(fp, str):
        m = _RXP.search(os.path.abspath(fp))
        if m:
            ID, card = m.group(1), int(m.group(2))
            limpa_card(ID, card)
            for k, im in enumerate(_PEND):
                _salva(ID, card, k, im)
        _PEND.clear() if m else None
    return r


def instala_hook():
    if Image.Image.save is not _save:
        Image.Image.save = _save
