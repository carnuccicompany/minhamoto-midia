# Tutorial do app (DV): padrão aprovado no piloto DV05 (10/12).
# Cada dvXX.py define CARDS e chama render('DVXX', CARDS). Rodar de novo puxa as telas atuais de /tmp/telas-102.
import asyncio, os, base64, re, sys
from playwright.async_api import async_playwright
T = '/tmp/telas-102'; FON = '/tmp/mmm/agencia/designer/assets/fontes'
ASS = '/tmp/mmm/agencia/designer/assets'
OUT = '/home/claude/refazer/final'
AZ = '#1F6FEA'; LI = '#C9F03D'; NV = '#0B2A66'

def b64(p):
    ext = p.split('.')[-1]
    mt = {'png': 'image/png', 'jpg': 'image/jpeg', 'svg': 'image/svg+xml'}[ext]
    return f"data:{mt};base64," + base64.b64encode(open(p, 'rb').read()).decode()

TEMAS = {'lima': ('radial-gradient(90% 70% at 50% 30%,#FBFFEC,#F2FAD2 70%,#ECF7C4)', NV, AZ, 'rgba(11,42,102,.75)'),
         'azul': ('radial-gradient(90% 70% at 50% 30%,#F4F8FF,#E6F0FF 70%,#DCE9FF)', NV, AZ, 'rgba(11,42,102,.75)'),
         'branco': ('linear-gradient(180deg,#FFFFFF,#F1F5FC)', NV, AZ, 'rgba(11,42,102,.75)'),
         'final': ('radial-gradient(85% 55% at 50% 0%,#2A78F0,#1653C4 50%,#0A2B70)', '#fff', LI, 'rgba(255,255,255,.9)')}
SWOOSH = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'>"
          "<path d='M3 14 C 50 4, 120 3, 197 9' stroke='%23C9F03D' stroke-width='7' fill='none' stroke-linecap='round'/></svg>")

def css(tema):
    bg, tit, ac, txt = TEMAS[tema]
    return f"""
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-600-normal.woff2');font-weight:600}}
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-800-normal.woff2');font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:I;background:{bg};position:relative;color:{tit}}}
.t{{font-weight:800;letter-spacing:-2.2px;line-height:1.04}}
.t .a{{color:{ac}}}
.p{{font-weight:400;font-size:31px;line-height:1.4;color:{txt};letter-spacing:-.3px;margin-top:30px}}
.mk{{position:relative;white-space:nowrap}}
.mk::after{{content:'';position:absolute;left:-2%;width:104%;top:86%;height:0.3em;background:url("{SWOOSH}") no-repeat center/100% 100%}}
.lima .mk::after{{filter:brightness(.82) saturate(1.3)}}
.fone{{border-radius:70px;background:#0b0b0d;padding:13px;box-shadow:0 0 0 3px #2b3240,0 40px 80px rgba(5,20,60,.35);flex:none}}
.fone .tela{{width:100%;height:100%;border-radius:58px;overflow:hidden;background:#000}}
.fone .tela img{{width:100%;display:block}}
.tags{{text-align:center;font-weight:600;font-size:28px;color:{ac};margin-top:44px}}
.cx{{position:absolute}}
"""

def tit(s):
    """'linha escura<br>|linha destaque [[palavra]]' -> HTML. '|' abre o destaque (azul), [[...]] leva o traço limão."""
    s = re.sub(r'\[\[(.+?)\]\]', r"<span class='mk'>\1</span>", s)
    if '|' in s:
        a, b = s.split('|', 1); s = f"{a}<span class='a'>{b}</span>"
    return s

def fone(img, w, h=None, extra=''):
    p = img if img.startswith('/') else os.path.join(T, img)
    hh = h or int(w * 2556 / 1179)
    return (f"<div class='fone' style='width:{w+26}px;height:{hh+26}px;{extra}'>"
            f"<div class='tela'><img src='{b64(p)}'></div></div>")

# ---------- layouts ----------
def topo(tema, t, p, tela, alinhar='esq', fs=70, w=800, fw=440, off=60, mt=70):
    """Título no alto, parágrafo, celular embaixo (cortado pela borda)."""
    ta = {'esq': 'left', 'centro': 'center', 'dir': 'right'}[alinhar]
    if alinhar == 'esq': box = f"left:150px;width:{w}px"; ph = f"margin-left:{off}px"
    elif alinhar == 'dir': box = f"right:150px;width:{w}px"; ph = f"margin-left:auto;margin-right:{off}px"
    else: box = "left:80px;right:80px"; ph = "margin:0 auto"
    pw = 'max-width:760px' + (';margin-left:auto;margin-right:auto' if alinhar == 'centro' else (';margin-left:auto' if alinhar == 'dir' else ''))
    return tema, (f"<div class='cx' style='top:150px;{box};text-align:{ta}'>"
                  f"<div class='t' style='font-size:{fs}px'>{tit(t)}</div>"
                  f"<div class='p' style='{pw}'>{p}</div>"
                  f"<div style='margin-top:{mt}px;display:flex'>{fone(tela, fw, extra=ph)}</div></div>")

def lado(tema, t, p, tela, fone_lado='esq', fs=54, tw=440, fw=340):
    """Celular inteiro de um lado, texto do outro, centralizados na altura."""
    txt = (f"<div style='width:{tw}px'><div class='t' style='font-size:{fs}px'>{tit(t)}</div>"
           f"<div class='p'>{p}</div></div>")
    f = fone(tela, fw)
    inner = f + "<div style='width:70px'></div>" + txt if fone_lado == 'esq' else txt + "<div style='width:70px'></div>" + f
    return tema, f"<div class='cx' style='inset:0;display:flex;align-items:center;justify-content:center'>{inner}</div>"

def fone_topo(tema, t, p, tela, fs=62, fw=350, fh=660):
    """Celular no alto (só o topo da tela), título e parágrafo centralizados embaixo."""
    return tema, (f"<div class='cx' style='top:40px;left:0;right:0;display:flex;justify-content:center'>{fone(tela, fw, fh)}</div>"
                  f"<div class='cx' style='top:{40+fh+26+64}px;left:80px;right:80px;text-align:center'>"
                  f"<div class='t' style='font-size:{fs}px'>{tit(t)}</div>"
                  f"<div class='p' style='max-width:780px;margin-left:auto;margin-right:auto'>{p}</div></div>")

def logo(tema, t, p, fs=70):
    """Abertura com o ícone do app no meio."""
    return tema, (f"<div class='cx' style='top:150px;left:80px;right:80px;text-align:center'>"
                  f"<div class='t' style='font-size:{fs}px'>{tit(t)}</div>"
                  f"<div class='p' style='max-width:760px;margin-left:auto;margin-right:auto'>{p}</div></div>"
                  f"<img src='{b64(ASS+'/icon.png')}' style='position:absolute;left:50%;transform:translateX(-50%);top:720px;width:300px;border-radius:66px;box-shadow:0 30px 70px rgba(10,43,112,.28)'>"
                  f"<div class='t' style='position:absolute;left:0;right:0;top:1052px;text-align:center;font-size:46px;font-weight:700;letter-spacing:-1px'>MinhaMoto</div>")

def outros(tema, p, tags, tela='01-garagem.png'):
    tg = ' &nbsp;&nbsp; '.join(f'•&nbsp; {x}' for x in tags)
    return tema, (f"<div class='cx' style='top:160px;left:80px;right:80px;text-align:center'>"
                  f"<div class='t' style='font-size:58px'>{tit('Essa é uma das funções.<br>|Conheça os [[outros recursos.]]')}</div>"
                  f"<div class='p' style='max-width:740px;margin-left:auto;margin-right:auto'>{p}</div>"
                  f"<div class='tags'>{tg}</div>"
                  f"<div style='margin-top:70px;display:flex;justify-content:center'>{fone(tela, 340, 720)}</div></div>")

def final():
    simb = b64(ASS + '/simbolo-branco.svg')
    return 'final', (f"<img src='{simb}' style='position:absolute;left:50%;transform:translateX(-50%);top:330px;width:300px'>"
                     "<div class='t' style='position:absolute;left:0;right:0;top:540px;text-align:center;font-size:52px;font-weight:700;letter-spacing:-1px'>MinhaMoto</div>"
                     "<div class='t' style='position:absolute;left:80px;right:80px;top:700px;text-align:center;font-size:62px;font-weight:700;letter-spacing:-1.5px;line-height:1.18'>Assine o MinhaMoto<br>por apenas <span class='a'>R$19,90/mês</span><br>e mantenha a sua moto<br>sob controle.</div>"
                     f"<img src='{b64(ASS+'/selos-lojas.png')}' style='position:absolute;left:50%;transform:translateX(-50%);top:1080px;height:96px'>")

def compara(tema, t, p, esq, dir_):
    """Dois cartões lado a lado (ex.: lembretes manuais x MinhaMoto)."""
    def cart(titulo, linhas, destaque):
        cor = AZ if destaque else NV
        borda = f"border:2px solid {AZ};" if destaque else "border:1px solid rgba(11,42,102,.12);"
        topo_l = f"<div style='height:10px;width:90px;border-radius:6px;background:{LI};margin-bottom:26px'></div>" if destaque else "<div style='height:10px;margin-bottom:26px'></div>"
        ls = ''.join(f"<div style='font-size:29px;line-height:1.35;color:rgba(11,42,102,.8);padding:22px 0;border-top:1px solid rgba(11,42,102,.1)'>{x}</div>" for x in linhas)
        return (f"<div style='flex:1;background:#fff;border-radius:28px;padding:36px 34px 20px;{borda}box-shadow:0 20px 50px rgba(10,43,112,.10);text-align:left'>"
                f"{topo_l}<div style='font-weight:800;font-size:36px;color:{cor};letter-spacing:-.8px;margin-bottom:14px'>{titulo}</div>{ls}</div>")
    return tema, (f"<div class='cx' style='top:150px;left:80px;right:80px;text-align:center'>"
                  f"<div class='t' style='font-size:68px'>{tit(t)}</div>"
                  f"<div class='p' style='max-width:760px;margin-left:auto;margin-right:auto'>{p}</div>"
                  f"<div style='display:flex;gap:28px;margin-top:70px'>{cart(*esq, False)}{cart(*dir_, True)}</div></div>")

def render(ID, cards):
    async def main():
        async with async_playwright() as pw:
            b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
            pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
            d = os.path.join(OUT, ID); os.makedirs(d, exist_ok=True); tmp = os.path.join(OUT, '_html'); os.makedirs(tmp, exist_ok=True)
            for i, (tema, s) in enumerate(cards, 1):
                f = os.path.join(tmp, f'{ID}_{i}.html')
                open(f, 'w').write(f"<html><head><meta charset='utf-8'><style>{css(tema)}</style></head><body class='{tema}'>{s}</body></html>")
                await pg.goto('file://' + f); await pg.wait_for_timeout(350)
                # aviso de texto que estoura a área
                over = await pg.evaluate("[...document.querySelectorAll('.t,.p')].some(e=>{const r=e.getBoundingClientRect();return r.right>1050||r.left<30||r.bottom>1330})")
                if over: print(f'ATENÇÃO {ID} card {i}: texto fora da área')
                await pg.screenshot(path=os.path.join(d, f'{i:02d}.jpg'), type='jpeg', quality=93)
            await b.close()
    asyncio.run(main()); print('ok', ID, len(cards))
