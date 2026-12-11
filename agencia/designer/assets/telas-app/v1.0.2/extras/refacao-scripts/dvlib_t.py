"""Base do Tutorial do app DV01–DV15 (rodada 2, telas da Titan em /tmp/telas-titan) — padrão aprovado no piloto DV05 (10/12).
Fundos pastel (azul/branco/lima), final azul escuro, traço curvo limão sob a palavra-chave.
Telas reais da Titan em /tmp/telas-titan (oficiais do GitHub v1.0.2 + extras do mesmo gerador). Rodar de novo com telas novas = carrossel atualizado.
(dvlib.pyc = versão anterior desta mesma base, usada pelos scripts DV01–DV15 do outro fork.)"""
import sys as _s0; _s0.path.insert(0,"/home/claude/refazer/qa"); import dump as _dump
import asyncio, os, base64
import numpy as np
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
T = '/tmp/telas-titan'; R = T + '/rolagem'
FON = '/tmp/mmm/agencia/designer/assets/fontes'
ASS = '/home/claude/refazer/dv05'
OUT = '/home/claude/refazer/final'
CROPS = OUT + '/_scripts/telas_t'
AZ = '#1F6FEA'; LI = '#C9F03D'; NV = '#0B2A66'

def b64(p):
    ext = p.split('.')[-1]
    mt = {'png': 'image/png', 'jpg': 'image/jpeg', 'svg': 'image/svg+xml'}[ext]
    return f"data:{mt};base64," + base64.b64encode(open(p, 'rb').read()).decode()

SEM_LIMPA = {'fa-jafiz-oleo.png', 'x9f-abast-26nov.png', 'fa-atualizar-km-a.png', 'fa-atualizar-km-b.png', 'fa-completar-docs.png', 'fa-completar-extras.png', 'fa-postos-como.png', 'x9f-jafiz-folga.png', 'x9f-jafiz-oleo.png', 'x9f-atualizar-km.png', 'x9f-reg-pastilhas.png', 'x8-jafiz-folga-km.png', 'x8-jafiz-oleo-km.png', 'x8-completar-docs.png', 'x7e-atualizar-km.png', 'f6-embreagem.png', 'g6-ano-km.png', 'g6-versao-titan.png', 'bk-venc-seguro.png', 'f6-abast26.png', 't3-atualizar-km.png', 'd1-item-embreagem.png', 'q-reg-limpar-ok.png', 'j-registrar-ajustar.png', 'j-registrar-limpar.png'}

FIX_TOPO = {
    'b-bateria-aberta.png': ('03-manutencao', 500),  # telas capturadas roladas: cabeçalho real limpo + faixa preta até o primeiro bloco (sem texto fantasma)
    't3-adicionar-ano.png': ('01-garagem', 480),
    'b-vencimentos.png': ('07-documentos', 500),
    'd1-conheca-suspensao.png': ('13-conheca-moto', 438),
    'd1-adicionar-honda.png': ('01-garagem', 520),
    'dv-conheca-pneus.png': ('05-combustivel', 470),
    'd1-conheca-transmissao.png': ('05-combustivel', 468),
    'r5-comb-outubro.png': ('05-combustivel', 372),
}

def _uniformes(a):
    """a = imagem RGB (np). Retorna vetor bool por linha: linha 'vazia' (sem conteúdo)."""
    g = a[:, 4:-4, :].astype(np.int16).mean(2)
    return g.std(1) < 3.0

def indicador(im):
    W, H = im.size
    ImageDraw.Draw(im).rounded_rectangle((W // 2 - 210, H - 40, W // 2 + 210, H - 25), radius=8, fill=(235, 235, 240))

def limpa_fim(im):
    """Regra 1: a tela nunca termina numa linha cortada com o indicador em cima.
    Se há conteúdo encostando no rodapé, corta no último vão entre blocos e pinta o resto da cor do vão."""
    a = np.asarray(im.convert('RGB')); H = a.shape[0]
    u = _uniformes(a)
    base = H - 70
    if u[base - 80:base].all():
        return im, False
    r = base
    while True:
        while r > H - 1100:
            if u[r - 16:r].all():
                break
            r -= 1
        else:
            return im, False
        topo = r - 16
        while topo > 0 and u[topo - 1]:
            topo -= 1
        # bloco logo acima do vão: se for só um rótulo de seção (baixo), sobe mais um vão
        b = topo - 1
        while b > 0 and not u[b - 16:b].all():
            b -= 1
        if topo - b < 110 and r > H - 1000:
            r = b
            continue
        break
    corte = min(topo + 28, r)
    cor = tuple(int(x) for x in np.median(a[topo:r, 4:-4].reshape(-1, 3), 0))
    out = im.convert('RGB').copy()
    ImageDraw.Draw(out).rectangle((0, corte, out.width, H), fill=cor)
    indicador(out)
    return out, True

def _fix_topo(im, nome):
    ref, ate = FIX_TOPO[nome]
    r = Image.open(R + '/' + ref + '.png').convert('RGB')
    out = im.convert('RGB').copy()
    out.paste(r.crop((0, 0, out.width, 365)), (0, 0))
    # sobe o conteúdo para logo abaixo do cabeçalho (sem faixa preta no meio)
    a = np.asarray(im.convert('RGB')); u = _uniformes(a)
    ini = ate
    while ini < a.shape[0] - 1 and u[ini]:
        ini += 1
    gap = 24
    resto = im.convert('RGB').crop((0, ini, out.width, im.height))
    ImageDraw.Draw(out).rectangle((0, 365, out.width, out.height), fill=(0, 0, 0))
    out.paste(resto, (0, 365 + gap))
    return out

def tela(nome):
    """'05-combustivel.png' | tela rolada gerada ('c:nome') | 'sa:nome'. Sempre devolve versão com fim limpo."""
    if nome.startswith('c:'):
        return os.path.join(CROPS, nome[2:] + '.png')
    if nome.startswith('sa:'):
        src = os.path.join(T, 'sem-abas', nome[3:]); nome = nome[3:]
    else:
        sa = os.path.join(T, 'sem-abas', nome)
        src = sa if os.path.exists(sa) else os.path.join(T, nome)
    base = os.path.basename(nome)
    if base in SEM_LIMPA:
        return src          # folhas que já terminam no próprio indicador: não desenhar outro
    if (base.startswith('rol-') or base.startswith('bk-')) and nome not in FIX_TOPO:
        return src          # janelas do banco já vêm com início e fim limpos: sem corte automático
    im = Image.open(src).convert('RGB')
    mudou = False
    if nome in FIX_TOPO:
        im = _fix_topo(im, nome); mudou = True
    im, m2 = limpa_fim(im)
    if not (mudou or m2):
        return src
    os.makedirs(CROPS + '/_l', exist_ok=True)
    dst = os.path.join(CROPS, '_l', nome)
    im.save(dst)
    return dst

def _monta(src, y, topo, H):
    W = src.width
    out = Image.new('RGB', (W, H), (0, 0, 0))
    out.paste(src.crop((0, 0, W, topo)), (0, 0))
    out.paste(src.crop((0, y, W, min(src.height, y + H - topo))), (0, topo))
    indicador(out)
    return limpa_fim(out)

def _preto_fim(im):
    a = np.asarray(im.convert('RGB')); H = a.shape[0]
    u = _uniformes(a); r = H - 70
    while r > 0 and u[r - 1]:
        r -= 1
    return H - 70 - r

def crop(nome, fonte, y, topo=365, livre=False, folga=420):
    """Tela 'rolada': cabeçalho real (0..topo) + conteúdo a partir de y, com indicador de início.
    Regra 2: o conteúdo começa num vão limpo (nada cortado logo abaixo do cabeçalho).
    Regra 1: o fim também é cortado num vão (limpa_fim). Entre os vãos perto de y, escolhe o
    que deixa menos fundo vazio no pé da tela."""
    os.makedirs(CROPS, exist_ok=True)
    src = Image.open(fonte).convert('RGB'); H = 2556
    a = np.asarray(src); u = _uniformes(a)
    maxy = src.height - (H - topo)
    if livre:
        maxy = src.height - 400
    cands = []
    for yy in range(max(topo + 10, y - folga), min(maxy, y + folga) + 1):
        if u[yy - 10:yy + 10].all() and not u[yy + 12]:
            cands.append(yy)          # fim de um vão: o próximo bloco começa logo abaixo
    if not cands:
        cands = [max(topo, min(y, maxy))]
    melhor = None
    for yy in cands:
        im, _ = _monta(src, yy - 24, topo, H)
        pr = _preto_fim(im)
        chave = (pr // 60, abs(yy - y))
        if melhor is None or chave < melhor[0]:
            melhor = (chave, im)
    melhor[1].save(os.path.join(CROPS, nome + '.png'))

CROPLIST = [
    ('g-motos', '01-garagem', 1350), ('g2-motos', 'x9-garagem2', 1300),
    ('s-cuidados', '02-saude', 3350),
    ('m-km', '03-manutencao', 1700), ('m-tempo', '03-manutencao', 2442),
    ('u-proj', '04-uso-km', 1300), ('u-media', '04-uso-km', 2780), ('u-mes', '04-uso-km', 4150), ('u-resumo', '04-uso-km', 4200),
    ('c-resumo', '05-combustivel', 2280), ('c-numeros', '05-combustivel', 3150), ('c-postos', '05-combustivel', 3600),
    ('c-ciclos', '05-combustivel', 4850), ('c-abast', '05-combustivel', 5700),
    ('h-1', '06-historico', 1500), ('h-2', '06-historico', 3400), ('h-3', '06-historico', 5000),
    ('d-meio', '07-documentos', 1050), ('d-fim', '07-documentos', 2850),
    ('e-ficha', '08-moto-especificacoes', 1900), ('e-conhecer', '08-moto-especificacoes', 2750), ('e-dia', '08-moto-especificacoes', 4125),
    ('r-meses', '09-resumo-mes', 2300),
    ('l-itens', '10-lista-revisao', 1450), ('l-grupos', '10-lista-revisao', 3905),
    ('k-1', '11-cuidados', 1200), ('k-2', '11-cuidados', 4600), ('k-3', '11-cuidados', 7300), ('k-4', '11-cuidados', 10800),
    ('x-1', '12-sinais-problema', 2000), ('x-2', '12-sinais-problema', 5200), ('x-3', '12-sinais-problema', 9130), ('x-4', '12-sinais-problema', 11300),
    ('cart-dados', '14-carteirinha', 1700), ('c-media', '05-combustivel', 700), ('h-a', '06-historico', 2450), ('h-b', '06-historico', 4200), ('f-meio', '25-fontes', 800), ('f-fim', '25-fontes', 2200), ('p-fim', '16-perfil', 1900),
    ('c-comp', '05-combustivel', 3900), ('l-pneus', '10-lista-revisao', 2280),
    ('u-media-t', '04-uso-km', 2835), ('u-proj-t', '04-uso-km', 600), ('d-mid2', '07-documentos', 1900), ('e-top', '08-moto-especificacoes', 642), ('h-3', '06-historico', 5000),
]
OPTS = {  # ajustes finos de início (folga) e páginas curtas (livre)
    'u-media-t': dict(folga=30), 'e-top': dict(folga=15), 'm-tempo': dict(folga=20),
    'c-resumo': dict(folga=20), 'c-comp': dict(folga=80), 'l-grupos': dict(folga=12, livre=True), 'u-resumo': dict(folga=40), 'e-dia': dict(folga=40, livre=True),
}
def preparar_crops():
    for nome, f, y in CROPLIST:
        crop(nome, R + '/' + f + '.png', y, **OPTS.get(nome, {}))

TEMAS = {'lima': ('radial-gradient(90% 70% at 50% 30%,#FBFFEC,#F2FAD2 70%,#ECF7C4)', NV, AZ, 'rgba(11,42,102,.75)'),
         'azul': ('radial-gradient(90% 70% at 50% 30%,#F4F8FF,#E6F0FF 70%,#DCE9FF)', NV, AZ, 'rgba(11,42,102,.75)'),
         'branco': ('linear-gradient(180deg,#FFFFFF,#F1F5FC)', NV, AZ, 'rgba(11,42,102,.75)'),
         'final': ('radial-gradient(85% 55% at 50% 0%,#2A78F0,#1653C4 50%,#0A2B70)', '#fff', LI, 'rgba(255,255,255,.9)')}
SW = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'>"
      "<path d='M3 14 C 50 4, 120 3, 197 9' stroke='%23C9F03D' stroke-width='7' fill='none' stroke-linecap='round'/></svg>")

def css(tema):
    bg, tit, ac, txt = TEMAS[tema]
    f = ''.join(f"@font-face{{font-family:I;src:url('file://{FON}/inter-latin-{w}-normal.woff2');font-weight:{w}}}" for w in (400, 600, 700, 800))
    return f + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:I;background:{bg};position:relative;color:{tit}}}
.t{{position:absolute;font-weight:800;letter-spacing:-2.2px;line-height:1.04}}
.t .a{{color:{ac}}}
.p{{position:absolute;font-weight:400;font-size:31px;line-height:1.4;color:{txt};letter-spacing:-.3px}}
.mk{{position:relative;white-space:nowrap}}
.mk::after{{content:'';position:absolute;left:-2%;width:104%;top:86%;height:0.3em;background:url("{SW}") no-repeat center/100% 100%}}
.lima .mk::after{{filter:brightness(.82) saturate(1.3)}}
.fone{{position:absolute;border-radius:70px;background:#0b0b0d;padding:13px;box-shadow:0 0 0 3px #2b3240,0 40px 80px rgba(5,20,60,.35)}}
.fone .tela{{width:100%;height:100%;border-radius:58px;overflow:hidden;background:#000}}
.fone .tela img{{width:100%;display:block}}
.tags{{position:absolute;left:0;right:0;text-align:center;font-weight:600;font-size:28px;color:{ac}}}
"""

def fone(img, left, top, w, h=None):
    hh = h or int(w * 2556 / 1179)
    return (f"<div class='fone' style='left:{left}px;top:{top}px;width:{w+26}px;height:{hh+26}px'>"
            f"<div class='tela'><img src='{b64(tela(img))}'></div></div>")

def tt(t, a):
    """t = linha(s) escuras, a = linha(s) azuis; <m>palavra</m> = traço limão; | = quebra"""
    s = t + ('<br>' if t else '') + f"<span class='a'>{a}</span>"
    return s.replace('|', '<br>').replace('<m>', "<span class='mk'>").replace('</m>', '</span>')

def _n(t, a): return tt(t, a).count('<br>') + 1

# ---------- layouts (medidas do piloto DV05) ----------
def capa_e(t, a, p, img, fs=70):
    return ('azul', f"<div class='t' style='left:150px;top:150px;width:820px;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:150px;top:{150+int(fs*1.04*_n(t,a))+40}px;width:760px'>{p}</div>"
            + fone(img, 210, 600, 440, 900))

def capa_c(t, a, p, img, fs=70):
    ptop = 150 + int(fs * 1.04 * _n(t, a)) + 36
    return ('azul', f"<div class='t' style='left:60px;right:60px;top:150px;text-align:center;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:120px;right:120px;top:{ptop}px;text-align:center'>{p}</div>"
            + fone(img, 307, max(ptop + 150, 600), 440, 900))

def icone(t, a, p, fs=70):
    ptop = 170 + int(fs * 1.04 * _n(t, a)) + 36
    return ('azul', f"<div class='t' style='left:60px;right:60px;top:170px;text-align:center;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:150px;right:150px;top:{ptop}px;text-align:center'>{p}</div>"
            f"<img src='{b64(ASS+'/icon.png')}' style='position:absolute;left:390px;top:{ptop+210}px;width:300px;border-radius:66px;box-shadow:0 30px 70px rgba(10,43,112,.35)'>"
            f"<div class='t' style='left:0;right:0;top:{ptop+545}px;text-align:center;font-size:44px;font-weight:700;letter-spacing:-1px'>MinhaMoto</div>")

def fone_esq(t, a, p, img, fs=56):
    ptop = 380 + int(fs * 1.04 * _n(t, a)) + 30
    return ('branco', fone(img, 150, 340, 330) +
            f"<div class='t' style='left:560px;top:380px;width:480px;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:560px;top:{ptop}px;width:420px'>{p}</div>")

def texto_fone_dir(t, a, p, img, fs=54):
    ptop = 400 + int(fs * 1.04 * _n(t, a)) + 30
    return ('branco', f"<div class='t' style='left:110px;top:400px;width:430px;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:110px;top:{ptop}px;width:390px'>{p}</div>" + fone(img, 580, 330, 370))

def dir_(t, a, p, img, fs=66):
    ptop = 150 + int(fs * 1.04 * _n(t, a)) + 36
    return ('lima', f"<div class='t' style='right:150px;top:150px;width:840px;text-align:right;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='right:150px;top:{ptop}px;width:740px;text-align:right'>{p}</div>"
            + fone(img, 560, max(ptop + 150, 600), 440, 900))

def fone_topo(t, a, p, img, fs=62):
    return ('azul', fone(img, 350, 40, 350, 660) +
            f"<div class='t' style='left:60px;right:60px;top:790px;text-align:center;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:150px;right:150px;top:{790+int(fs*1.04*_n(t,a))+40}px;text-align:center'>{p}</div>")

def centro(t, a, p, img, fs=66):
    ptop = 150 + int(fs * 1.04 * _n(t, a)) + 36
    return ('azul', f"<div class='t' style='left:60px;right:60px;top:150px;text-align:center;font-size:{fs}px'>{tt(t,a)}</div>"
            f"<div class='p' style='left:180px;right:180px;top:{ptop}px;text-align:center'>{p}</div>"
            + fone(img, 330, ptop + 170, 400, 1350 - ptop - 170))

def funcoes(p, tags, img):
    tg = ' &nbsp;&nbsp; '.join(f'•&nbsp; {x}' for x in tags)
    return ('branco', f"<div class='t' style='left:60px;right:60px;top:160px;text-align:center;font-size:58px'>Essa é uma das funções.<br><span class='a'>Conheça os <span class='mk'>outros recursos.</span></span></div>"
            f"<div class='p' style='left:170px;right:170px;top:320px;text-align:center'>{p}</div>"
            f"<div class='tags' style='top:500px'>{tg}</div>" + fone(img, 360, 620, 340, 720))

def final():
    return ('final', f"<img src='{b64(ASS+'/simbolo-branco.svg')}' style='position:absolute;left:50%;transform:translateX(-50%);top:330px;width:300px'>"
            "<div class='t' style='left:0;right:0;top:540px;text-align:center;font-size:52px;font-weight:700;letter-spacing:-1px'>MinhaMoto</div>"
            "<div class='t' style='left:80px;right:80px;top:700px;text-align:center;font-size:62px;font-weight:700;letter-spacing:-1.5px;line-height:1.18'>Assine o MinhaMoto<br>por apenas <span class='a'>R$19,90/mês</span><br>e mantenha a sua moto<br>sob controle.</div>"
            f"<img src='{b64(ASS+'/selos-lojas.png')}' style='position:absolute;left:50%;transform:translateX(-50%);top:1080px;height:96px'>")

def gerar(ID, S):
    """S = lista de (tema, html). Nunca dois fundos iguais seguidos."""
    async def main():
        os.makedirs(os.path.join(OUT, ID), exist_ok=True)
        tmp = os.path.join(OUT, '_scripts', '_html_t'); os.makedirs(tmp, exist_ok=True)
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
            pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
            ant = None
            for i, (tema, s) in enumerate(S, 1):
                if tema == ant and tema != 'final':
                    tema = {'azul': 'branco', 'branco': 'azul', 'lima': 'azul'}[tema]
                ant = tema
                f = os.path.join(tmp, f'{ID}_{i}.html')
                open(f, 'w').write(f"<html><head><meta charset='utf-8'><style>{css(tema)}</style></head><body class='{tema}'>{s}</body></html>")
                await pg.goto('file://' + f); await pg.wait_for_timeout(350)
                await pg.screenshot(path=os.path.join(OUT, ID, f'{i:02d}.jpg'), type='jpeg', quality=93)
                _dump.dump_html(ID, i, s)
            await b.close()
    asyncio.run(main())
