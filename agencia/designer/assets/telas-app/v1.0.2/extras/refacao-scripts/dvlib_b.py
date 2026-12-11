"""Base do Tutorial do app DV16–DV30 — padrão aprovado no piloto DV05 (10/12).
Fundos pastel (azul/branco/lima), final azul escuro, traço curvo limão sob a palavra-chave.
Telas reais oficiais do GitHub (v1.0.2, Minha Titan, 26/11) em /tmp/telas-titan; extras do mesmo gerador. Rodada 2 (10/12). Rodar de novo com telas novas = carrossel atualizado.
(dvlib.pyc = versão anterior desta mesma base, usada pelos scripts DV01–DV15 do outro fork.)"""
import sys as _s0; _s0.path.insert(0,"/home/claude/refazer/qa"); import dump as _dump
import asyncio, os, base64
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
T = '/tmp/telas-titan'; R = T + '/rolagem'; SA = T + '/sem-abas'
FON = '/tmp/mmm/agencia/designer/assets/fontes'
ASS = '/home/claude/refazer/dv05'
OUT = '/home/claude/refazer/final'
CROPS = OUT + '/_scripts/telas_b2'
AZ = '#1F6FEA'; LI = '#C9F03D'; NV = '#0B2A66'

def b64(p):
    ext = p.split('.')[-1]
    mt = {'png': 'image/png', 'jpg': 'image/jpeg', 'svg': 'image/svg+xml'}[ext]
    return f"data:{mt};base64," + base64.b64encode(open(p, 'rb').read()).decode()

def tela(nome, cortado=False):
    """'05-combustivel.png' (oficial) | 'c:nome' (recorte da página inteira).
    cortado=True: o celular mostra só parte da tela -> usa a versão sem a ilha de abas (sem-abas/),
    pra ilha nunca aparecer cortada pela metade."""
    if nome.startswith('c:'):
        return os.path.join(CROPS, nome[2:] + '.png')
    if cortado and os.path.exists(os.path.join(SA, nome)):
        return os.path.join(SA, nome)
    return os.path.join(T, nome)

import numpy as _np
def _gaps(src):
    a = _np.asarray(src.convert('L')).astype(int)
    return a[:, 40:1139].max(1) < 14

def _uniforme(src):
    a = _np.asarray(src.convert('L')).astype(int)[:, 80:1100]
    return (a.max(1) - a.min(1)) < 8

def achar_y(src, y, topo=365, H=2556, sobra=300):
    """Ajusta y pra começar num vão preto entre blocos (sem texto fantasma, nenhum bloco cortado em
    cima) e terminar com uma faixa vazia de 90 px (o indicador de início nunca fica sobre texto).
    Pode passar do fim da página em até `sobra` px (fica preto, como o fim real da página)."""
    g = _gaps(src); u = _uniforme(src); L = len(g); alt = H - topo
    ymax = max(topo, L - alt + sobra)
    def ok_ini(v): return v < L - 8 and g[v:v + 8].all()
    def ok_fim(v):
        e = v + alt
        if e >= L: return True
        return u[max(0, e - 95):e].all()
    for crit in ((ok_ini, ok_fim), (ok_ini,)):
        for d in sorted(range(-450, 451, 2), key=abs):
            v = min(max(topo, y + d), ymax)
            if all(c(v) for c in crit):
                return v
    return min(max(topo, y), ymax)

def corte_fim(src, v, alt):
    """Se o fim do recorte cai no meio de um texto, termina o conteúdo na última faixa vazia
    (até 360 px antes) e deixa preto abaixo, como o fim de uma página."""
    u = _uniforme(src); L = len(u); e = min(L, v + alt)
    if e >= L or u[max(0, e - 95):e].all():
        return e
    for r in range(e - 95, e - 360, -2):
        if r > v and u[max(0, r - 24):r].all():
            return r
    return e

def crop(nome, fonte, y, topo=365, livre=False, cab=None):
    """Tela 'rolada': cabeçalho real (0..topo) + conteúdo a partir de y, com indicador de início.
    Rodada 3: y é ajustado pra começar e terminar num vão entre blocos. cab = arquivo de onde vem o
    cabeçalho limpo (padrão: o topo da própria página)."""
    os.makedirs(CROPS, exist_ok=True)
    src = Image.open(fonte).convert('RGB'); W = src.width; H = 2556
    y = achar_y(src, y, topo, H)
    out = Image.new('RGB', (W, H), (0, 0, 0))
    hdr = Image.open(cab).convert('RGB') if cab else src
    out.paste(hdr.crop((0, 0, W, topo)), (0, 0))
    fim = corte_fim(src, y, H - topo)
    out.paste(src.crop((0, y, W, fim)), (0, topo))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((W // 2 - 210, H - 40, W // 2 + 210, H - 25), radius=8, fill=(235, 235, 240))
    out.save(os.path.join(CROPS, nome + '.png'))
    Y_REAL[nome] = y
    return y
Y_REAL = {}

CORTES = {  # nome: (página, y[, cab])  — páginas de rolagem/ das telas oficiais; 'T:arquivo' = tela inteira
    'uso-media': ('04-uso-km', 2780), 'uso-lembrete': ('04-uso-km', 3640),
    'uso-mes': ('04-uso-km', 4120),
    'manut-km': ('03-manutencao', 1650), 'manut-road': ('03-manutencao', 470), 'manut-tempo': ('03-manutencao', 2195),
    'hist-ago': ('06-historico', 2850), 'hist-out': ('06-historico', 2200), 'hist-jul': ('06-historico', 3500),
    'hist-mai': ('06-historico', 4200), 'hist-mar': ('06-historico', 4900), 'hist-2025': ('06-historico', 6700),
    'saude-marco': ('02-saude', 3900), 'saude-medidor': ('02-saude', 960),
    'docs-nota': ('07-documentos', 1700), 'docs-lista': ('07-documentos', 430), 'docs-add': ('07-documentos', 1850),
    'cart-card': ('14-carteirinha', 505), 'hist-resumo': ('06-historico', 630), 'cc-full': ('05-combustivel', 5130),
    'comb-km': ('05-combustivel', 1235), 'comb-postos': ('05-combustivel', 3500), 'comb-hist': ('05-combustivel', 5800), 'comb-tanque': ('05-combustivel', 5100),
    'comb-reg': ('05-combustivel', 1650), 'comb-num': ('05-combustivel', 3150),
    'esp-ficha': ('08-moto-especificacoes', 1650),
    'resumo-segue': ('09-resumo-mes', 1800), 'resumo-feito': ('09-resumo-mes', 1050), 'resumo-meses': ('09-resumo-mes', 2960),
    'lista-cons': ('10-lista-revisao', 1350),
    'bat-limpa': ('T:b-bateria-aberta', 365, '03-manutencao'),
    'hist-dez': ('06-historico', 1500), 'hist-jan2': ('06-historico', 5577),
    # rodada 4: telas inteiras com cabeçalho limpo (sem texto fantasma atrás do cabeçalho)
    'tr-limpa': ('T:d1-conheca-transmissao', 365, '13-conheca-moto'), 'fl-limpa': ('T:b-fluido-aberto', 365, '03-manutencao'),
    'cc-limpa': ('T:d1-comb-como', 365, '05-combustivel'), 'venc-limpa': ('T:b-vencimentos', 365, '07-documentos'),
    'e42a-limpa': ('T:e42a-por-tempo', 365, '03-manutencao'), 'pt-lista': ('T:29b-por-tempo', 1250, '03-manutencao'), 'sp-limpa': ('T:k-sinais-pgm', 365, '12-sinais-problema'), 'ut-limpa': ('T:d1-uso-todo-mes', 365, '04-uso-km'), 'resumo-prev': ('09-resumo-mes', 1300), 'e42b-limpa': ('T:e42b-por-tempo', 365, '03-manutencao'), 'r33-limpa': ('T:33-combustivel-resumo-mes', 470, '05-combustivel'), 'su-limpa': ('T:d1-conheca-suspensao', 400, '13-conheca-moto'), 'pn-limpa': ('T:b-pneus-aberto', 400, '03-manutencao'), 'el-limpa': ('T:d1-conheca-eletrica', 385, '13-conheca-moto'),
}
def preparar_crops():
    for n, v in CORTES.items():
        pg, y = v[0], v[1]
        cab = f'{R}/{v[2]}.png' if len(v) > 2 else None
        if pg.startswith('T:'):
            fonte = os.path.join(SA if os.path.exists(os.path.join(SA, pg[2:] + '.png')) else T, pg[2:] + '.png')
            crop_tela(n, fonte, y, cab)
        else:
            crop(n, f'{R}/{pg}.png', y, cab=cab)

def crop_tela(nome, fonte, y, cab):
    """Tela inteira cujo cabeçalho translúcido mostra texto por trás: troca o cabeçalho por um limpo
    (mesma barra do app) e começa o conteúdo no primeiro vão a partir de y."""
    src = Image.open(fonte).convert('RGB'); W = src.width; H = 2556; topo = 365
    g = _gaps(src); v = y
    while v < 1500 and not (g[v] and g[min(len(g) - 1, v + 6)]): v += 2
    out = Image.new('RGB', (W, H), (0, 0, 0))
    out.paste(Image.open(cab).convert('RGB').crop((0, 0, W, topo)), (0, 0))
    out.paste(src.crop((0, v, W, H)), (0, topo))
    out.save(os.path.join(CROPS, nome + '.png')); Y_REAL[nome] = v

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

USO = []
FOLHAS = {'fa-atualizar-km-a', 'fa-atualizar-km-b', 'fa-completar-docs', 'fa-completar-extras', 'fa-postos-como', 'x9f-atualizar-km', 'x9f-vela-salva', 'x9f-abast-26nov', 'x8-sistema-freios', 'x8-postos-como', 'x8-registrar-vela', 'x8-abast-26nov', 'x7e-abast-central', 'x7e-abast-etanol', 'x7e-sistema-motor', 'x7e-completar-extras', 'x7b-registrar-lubri', 'x7e-registrar-limpar-ok', 'x7e-atualizar-km', 'f6-abast-litros', 'f6-abast-etanol', 'f6-abast-central', 'k-perfil-notif', 'r5-hist-ed-ago', 'bk-venc-lic', 'bk-item-vela-de-ignicao', 'd1-comb-config', '21-item-atrasado', '22-registrar-servico', '23-registrar-servico-itens', '26-registrar-abastecimento',
          '28-item-proximo', '30-item-ja-fiz-antes', '31-sistema-motor', '34-item-inspecionar', 'e35-item-oleo',
          'e36-registrar-oleo', 'e37-registrar-corrente', 'e38-registrar-folga', 'b-jafiz-oleo', 'b-jafiz-folga',
          'b-abast-tanque', 'b-abast-preenchido', 'b-reg-oleo-tempo', 'b-abast-etanol', 'd1-postos-como',
          'd1-sistema-transmissao', 'd1-sistema-freios', 'x-sistema-eletrica', 'x-atualizar-km', 'j-hist-editar',
          'j-registrar-limpar', 'j-registrar-ajustar', 'k-abast-central', 'k-completar-extras', 'k-reg-insp-freio', 'd1-item-pastilhas', 'd1-item-escapamento', 'd1-item-embreagem', 'd1-abast-valor', 'b-jafiz-oleo', 'k-reg-insp-freio', 'd1-registrar-farol', 'd1-postos-como', 'd1-jafiz-corrente', 'bk-item-marcha-lenta', 'bk-item-sistema-de-freio', 'd1-registrar-pastilhas', 'b-abast-etanol', 'bk-hist-ed7', 'd1-comb-como', 'd1-comb-config', 'q-reg-limpar-ok', 'bk-hist-ed0', 'bk-hist-ed8', 'bk6-jafiz-farol', 'bk6-jafiz-dreno'}
def folha_baixa(img, hh, w):
    """Folha (sheet) num celular mais baixo que a tela: mantém a barra de status do topo e mostra a
    folha inteira embaixo, cortando só o fundo desfocado do meio. Nada da folha fica escondido."""
    nome = img[:-4]; Hf = 2556; alvo = round(1179 * hh / w)
    if nome not in FOLHAS or alvo >= Hf - 10:
        return None
    os.makedirs(CROPS, exist_ok=True)
    src = Image.open(tela(img, True)).convert('RGB'); topo = 150
    out = Image.new('RGB', (1179, alvo)); out.paste(src.crop((0, 0, 1179, topo)), (0, 0))
    out.paste(src.crop((0, Hf - (alvo - topo), 1179, Hf)), (0, topo))
    dest = os.path.join(CROPS, f'folha_{nome}_{alvo}.png'); out.save(dest); return dest
_SB = None
def _barra_limpa(src):
    """Folha: o fundo desfocado (às vezes azul) aparece atrás da barra de status. Troca a faixa da
    barra por uma barra limpa em fundo preto (mesma barra do app) e escurece em degradê até 330 px."""
    global _SB
    if _SB is None:
        _SB = Image.open(os.path.join(T, '16-perfil.png')).convert('RGB').crop((0, 0, 1179, 150))
    a = _np.asarray(src).astype(float)
    out = a.copy(); out[:150] = _np.asarray(_SB)
    for y in range(150, 330):
        t = (y - 150) / 180.0
        out[y] = a[y] * t
    return Image.fromarray(out.clip(0, 255).astype('uint8'))

def _fim_limpo(src, vis):
    """Janela 0..vis da tela. Se o pé visível cai em cima de texto, termina o conteúdo na última
    faixa vazia (até 300 px antes), deixa preto abaixo e desenha o indicador de início no pé."""
    u = _uniforme(src); W = src.width; L = src.height; vis = min(vis, L)
    out = src.crop((0, 0, W, vis)).copy()
    e = vis
    if not u[max(0, vis - 95):vis].all():
        for r in range(vis - 95, vis - max(300, int(vis * 0.14)), -2):
            if u[max(0, r - 24):r].all():
                e = r; break
        if e < vis:
            ImageDraw.Draw(out).rectangle((0, e, W, vis), fill=(0, 0, 0))
    # apaga indicador de início que já venha na imagem (perto do pé), pra nunca ficar dois
    _g = _np.asarray(out.convert('L')).astype(int)
    for y in range(max(0, vis - 200), vis):
        lin = _g[y]; mid = lin[W // 2 - 230:W // 2 + 230]; fora = _np.concatenate([lin[:W // 2 - 260], lin[W // 2 + 260:]])
        if (mid > 190).sum() > 300 and fora.max() < 60:
            ImageDraw.Draw(out).rectangle((W // 2 - 240, y - 2, W // 2 + 240, y + 2), fill=(0, 0, 0))
    d = ImageDraw.Draw(out)
    d.rectangle((0, vis - 70, W, vis), fill=(0, 0, 0)) if e < vis or not u[max(0, vis - 70):vis].all() else None
    d.rounded_rectangle((W // 2 - 210, vis - 40, W // 2 + 210, vis - 25), radius=8, fill=(235, 235, 240))
    return out

def fone(img, left, top, w, h=None):
    hh = h or int(w * 2556 / 1179)
    USO.append(img)
    if img[:-4] in FOLHAS and (h is not None or top + hh + 26 > 1350 - 50):
        # folha: celular inteiro (tela completa, sem cortar nada da folha), cabendo no card
        cx = left + w / 2
        hh = min(int(w * 2556 / 1179), hh, 1350 - 50 - 26 - top)
        w = int(hh * 1179 / 2556); left = int(cx - w / 2); h = None
    fb = folha_baixa(img, hh, w)
    caixa = f"<div class='fone' style='left:{left}px;top:{top}px;width:{w+26}px;height:{hh+26}px'>"
    os.makedirs(CROPS, exist_ok=True)
    if img[:-4] in FOLHAS:
        src = Image.open(fb or tela(img, True)).convert('RGB')
        dest = os.path.join(CROPS, f'sb_{os.path.basename(fb or img)}')
        _barra_limpa(src).save(dest)
        return caixa + f"<div class='tela'><img src='{b64(dest)}'></div></div>"
    src_p = tela(img, True)
    _pronta = os.path.basename(img).startswith(('rol-', 'bk-'))
    if _pronta:
        # janela pronta (fim limpo e indicador já desenhados): não passa de novo pelo corte
        _s = Image.open(src_p); vis = int(round(hh * 1179 / w))
        if vis >= _s.height - 8 or top + hh + 26 > 1350:
            return caixa + f"<div class='tela'><img src='{b64(src_p)}'></div></div>"
    if top + hh + 26 <= 1350:   # o pé do celular aparece no card: fim limpo
        src = Image.open(src_p).convert('RGB')
        vis = int(round(hh * 1179 / w))
        dest = os.path.join(CROPS, f'fim_{os.path.basename(src_p)[:-4]}_{vis}.png')
        _fim_limpo(src, vis).save(dest)
        src_p = dest
    return caixa + f"<div class='tela'><img src='{b64(src_p)}'></div></div>"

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

def gravar_uso(ID):
    import json
    os.makedirs(os.path.join(OUT, '_uso'), exist_ok=True)
    cards = []
    for k, img in enumerate(USO):
        if img.startswith('c:'):
            v = CORTES[img[2:]]; pg = v[0].replace('T:', ''); y = Y_REAL.get(img[2:], v[1])
            cards.append({'tela': pg, 'variante': (f'tela com cabeçalho limpo, a partir de y={y}' if v[0].startswith('T:') else f'rolagem y={y} ({img[2:]})')})
        else:
            cards.append({'tela': img[:-4], 'variante': 'tela inteira'})
    json.dump({'id': ID, 'telas': cards}, open(os.path.join(OUT, '_uso', ID + '.json'), 'w'), ensure_ascii=False, indent=1)

def gerar(ID, S):
    """S = lista de (tema, html). Nunca dois fundos iguais seguidos."""
    async def main():
        os.makedirs(os.path.join(OUT, ID), exist_ok=True)
        tmp = os.path.join(OUT, '_scripts', '_html_b'); os.makedirs(tmp, exist_ok=True)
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
    gravar_uso(ID)
