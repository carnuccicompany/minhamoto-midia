import asyncio, os, base64, sys
sys.path.insert(0,'/home/claude/refazer/qa'); import dump as _dump
from playwright.async_api import async_playwright
D='/home/claude/refazer/m01v2'
# Uso: python3 gerar_marcas.py M02 [M03 ...]   (telas em /tmp/telas-marca/<chave>/, gere antes com telas_marcas_todas.sh)
MARCAS={
 'M02':('Yamaha','yamaha',['Fazer 250','MT-03','Lander 250','Factor 150','XMAX','YZF-R3']),
 'M03':('BMW','bmw',['G 310','F 800','F 850 GS','R 1250 GS','R 1300 GS','R 12']),
 'M04':('Harley-Davidson','harley',['Iron 883','Fat Boy','Road Glide','Fat Bob','Night Rod','Ultra Limited']),
 'M05':('Suzuki','suzuki',['V-Strom 650','Hayabusa','Bandit 1250','GSX-S1000','Boulevard M800','Intruder 125']),
 'M06':('Kawasaki','kawasaki',['Ninja 400','Z900','Versys 650','Eliminator 500','Vulcan S 650','Ninja ZX-6R']),
 'M07':('Triumph','triumph',['Tiger 900','Speed Twin 900','Scrambler 400','Street Triple','Bonneville','Rocket 3']),
 'M08':('Royal Enfield','royal',['Himalayan 450','Hunter 350','Meteor 350','Classic 350','Continental GT','Guerrilla 450']),
 'M09':('Dafra','dafra',['Citycom 300i','ADXTG 150','Maxsym 400i','Kansas 150']),
 'M10':('Haojue','haojue',['DK160','DK150','DL160','Master Ride 150']),
 'M11':('Shineray','shineray',['Denver 250','JEF 150','SHI 175','SBM 250S','Titanium 250']),
}
POS={6:[(375,500),(815,500),('L',755),('R',755),(375,1010),(815,1010)],4:[(375,500),(815,500),(375,1010),(815,1010)],5:[(375,500),(815,500),('L',755),('R',755),(540,1010)]}
ASSETS='/home/claude/refazer/final/_scripts/marcas_assets'
from PIL import Image as _Im
FON='/tmp/mmm/agencia/designer/assets/fontes'
def b64(f):
    ext=f.split('.')[-1]; mt={'png':'image/png','jpg':'image/jpeg'}[ext]
    return f"data:{mt};base64,"+base64.b64encode(open(f if f.startswith('/') else os.path.join(D,f),'rb').read()).decode()
LIMA='#C9F03D'
CSS=f"""
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-600-normal.woff2');font-weight:600}}
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:I;src:url('file://{FON}/inter-latin-800-normal.woff2');font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:I;color:#fff;position:relative;
 background:radial-gradient(85% 55% at 50% 0%, #2A78F0 0%, rgba(31,111,234,0) 72%), linear-gradient(180deg,#1653C4 0%,#0F3E98 50%,#0A2B70 100%)}}
body:after{{content:'';position:absolute;inset:0;background:radial-gradient(50% 35% at 85% 95%, rgba(201,240,61,.10), rgba(201,240,61,0) 70%);pointer-events:none}}
.c{{position:absolute;left:60px;right:60px;text-align:center;letter-spacing:-1.5px;line-height:1.08}}
.l{{color:{LIMA}}}
.lz{{color:{LIMA}}}
.sub{{position:absolute;left:120px;right:120px;text-align:center;font-size:32px;line-height:1.4;color:rgba(255,255,255,.9);letter-spacing:-.3px}}
.fone{{position:absolute;border-radius:70px;background:#0b0b0d;padding:13px;box-shadow:0 0 0 3px #2b3240,0 40px 80px rgba(0,8,30,.6)}}
.fone .tela{{width:100%;height:100%;border-radius:58px;overflow:hidden;background:#000}}
.fone .tela img{{width:100%;display:block}}
.lado{{position:absolute;text-align:center}}
.lado h3{{font-weight:700;font-size:44px;line-height:1.15;letter-spacing:-.8px}}
.lado p{{font-weight:400;font-size:31px;line-height:1.4;color:rgba(255,255,255,.85);margin-top:16px}}
.lado hr{{border:0;height:3px;width:110px;margin:46px auto;background:{LIMA};opacity:.9;border-radius:3px}}
.ico{{display:block;margin:0 auto 26px;width:74px;height:74px}}
.chip{{position:absolute;padding:14px 30px;border-radius:999px;background:#1A5BD0;border:2px solid rgba(201,240,61,.6);font-weight:600;font-size:44px;white-space:nowrap;transform:translate(-50%,-50%);letter-spacing:-.6px}}
.ic3{{position:absolute;top:270px;text-align:center;transform:translateX(-50%);font-size:30px;line-height:1.2;color:rgba(255,255,255,.9)}}
.ic3 b{{font-weight:700;color:#fff}}
.ic3 svg{{display:block;margin:0 auto 10px}}
.linha{{position:absolute;top:304px;height:2px;background:rgba(201,240,61,.45)}}
.marca{{position:absolute;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:16px;font-weight:600;font-size:40px;letter-spacing:-.5px}}
.marca img{{width:62px;height:62px;border-radius:15px}}
"""
def svg(path,size=74,sw=3): return f"<svg class='ico' viewBox='0 0 24 24' width='{size}' height='{size}' fill='none' stroke='{LIMA}' stroke-width='{sw/2}' stroke-linecap='round' stroke-linejoin='round'>{path}</svg>"
WRENCH="<path d='M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z'/>"
CLOCK="<path d='M3 12a9 9 0 1 0 3-6.7L3 8'/><path d='M3 3v5h5'/><path d='M12 7v5l3 2'/>"
DOCS="<rect x='8' y='3' width='12' height='16' rx='2'/><path d='M4 7v12a2 2 0 0 0 2 2h10'/>"
CHECK="<circle cx='12' cy='12' r='9'/><path d='M8 12l3 3 5-6'/>"
CAL="<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M3 10h18M8 3v4M16 3v4'/>"
import sys as _sys; _sys.path.insert(0,'/home/claude/refazer/final/_scripts')
from fimlimpo import fim_limpo as _fl
def _limpa(img):
    # regra 1 (REVISAO3): fim de tela limpo, sem linha cortada com o indicador em cima
    if img.startswith('der/') or img.startswith('fixo-'): return img
    src=os.path.join(TELAS,img); dst=os.path.join(TELAS,'fl',img)
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    r=_fl(_Im.open(src),0.2)
    if r is None: return img
    r.save(dst); return 'fl/'+img
def fone(img,left,top,w):
    img=_limpa(img)
    h=int(w*2556/1179)
    return f"<div class='fone' style='left:{left}px;top:{top}px;width:{w+26}px;height:{h+26}px'><div class='tela'><img src='{b64(os.path.join(TELAS,img))}'></div></div>"
# Rodada 9: em M04/M11 a garagem dizia 'Óleo chegando a hora' e o card 4 mostra Óleo 'Em dia' (Por tempo); o c7 delas usa a Lista para revisão.
def montar(cid):
    global TELAS
    NOME,chave,CHIPS=MARCAS[cid]; TELAS='/tmp/telas-marca/'+chave
    HONDA=None; ICON=b64('icon.png'); SELOS=b64('selos-lojas.png')
    sp=os.path.join(ASSETS,cid+'.png'); w,h=_Im.open(sp).size; SB=b64(sp)
    if w/h>1.3:
        W1=470; H1=int(W1*h/w); W2=250; H2=int(W2*h/w)
    else:
        W1=H1=390; W2=H2=270
    SELO1=(f"<div style='position:absolute;left:{540-W1//2-25}px;top:{750-H1//2-25}px;width:{W1+50}px;height:{H1+50}px;border-radius:50%;border:4px solid rgba(201,240,61,.75)'></div>"
           f"<img src='{SB}' style='position:absolute;left:{540-W1//2}px;top:{750-H1//2}px;width:{W1}px;height:{H1}px;filter:drop-shadow(0 40px 40px rgba(0,8,30,.55))'>")
    SELO2=f"<img src='{SB}' style='position:absolute;left:{540-W2//2}px;top:{755-H2//2}px;width:{W2}px;height:{H2}px;filter:drop-shadow(0 30px 30px rgba(0,8,30,.5))'>"
    # nome com perna descendente (y, g, p...) ganha respiro antes de "na garagem?"
    TOPG=354 if any(ch in NOME for ch in 'gjpqy') else 330
    S=[]
    S.append(f"""<div class='c' style='top:120px;font-size:56px;font-weight:400'>Tem uma</div>
    <div class='c fit' style='top:178px;font-size:150px;font-weight:700;letter-spacing:-5px;white-space:nowrap'>{NOME}</div>
    <div class='c' style='top:{TOPG}px;font-size:88px;font-weight:600'><span class='l'>na garagem?</span></div>
    {SELO1}
    <div class='marca' style='top:1048px'><img src='{ICON}'>MinhaMoto</div>
    <div class='sub' style='top:1135px'>Um novo jeito de acompanhar sua moto.</div>
    <div class='c' style='top:1235px;font-size:28px;font-weight:600;letter-spacing:0' ><span class='lz'>Deslize para conhecer →</span></div>""")
    chips=[(t,x,y) for t,(x,y) in zip(CHIPS,POS[len(CHIPS)])]
    S.append(f"""<div class='c' style='top:120px;font-size:62px;font-weight:400'>Qual é o seu</div>
    <div class='c' style='top:190px;font-size:104px;font-weight:700;letter-spacing:-3px'><span class='l'>modelo?</span></div>
    <div style='position:absolute;left:290px;top:505px;width:500px;height:500px;border-radius:50%;border:2px solid rgba(201,240,61,.28)'></div>
    {SELO2}
    """+''.join(("<div class='chip' style='left:388px;top:%dpx;transform:translate(-100%%,-50%%)'>%s</div>"%(y,t) if x=='L' else "<div class='chip' style='left:692px;top:%dpx;transform:translate(0,-50%%)'>%s</div>"%(y,t) if x=='R' else f"<div class='chip' style='left:{x}px;top:{y}px'>{t}</div>") for t,x,y in chips)+
    """<div class='sub' style='top:1160px'><b style='font-weight:600;color:#fff'>Escolha modelo e ano no MinhaMoto.</b><br>E acompanhe os cuidados da sua moto.</div>""")
    def _ic3(x,svgp,a,b): return f"<div class='ic3' style='left:{x}px'><svg viewBox='0 0 24 24' width='54' height='54' fill='none' stroke='{LIMA}' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>{svgp}</svg>{a}<br><b>{b}</b></div>"
    S.append(f"""<div class='c' style='top:95px;font-size:68px;font-weight:600'>Sua moto, mais organizada.<br>Com o <span class='l' style='font-weight:700'>MinhaMoto.</span></div>
    <div class='linha' style='left:300px;width:150px'></div><div class='linha' style='left:630px;width:150px'></div>
    {_ic3(215,CHECK,'O que já','foi feito')}{_ic3(540,WRENCH,'O que falta','fazer')}{_ic3(865,CAL,'O que vem','depois')}
    {fone('der/fixo-02-saude-cont.png',312,430,430)}""")
    S.append(f"""<div class='c' style='top:95px;font-size:66px;font-weight:600'>Do manual do fabricante<br><span class='l' style='font-weight:700'>para a rotina da sua moto.</span></div>
    {fone(next((n for n in ('fixo-m8-pag.png','m4-insp.png','fixo-m4-pag.png') if os.path.exists(os.path.join(TELAS,n))),'fixo-03-manutencao.png' if os.path.exists(os.path.join(TELAS,'fixo-03-manutencao.png')) else '03-manutencao.png'),90,330,404)}
    <div class='lado' style='left:575px;top:430px;width:440px'>{svg(WRENCH)}<h3>Para o seu<br>modelo e ano.</h3><p>Os cuidados que o fabricante prevê para a sua moto, item por item.</p><hr>
    <h3>Por km.<br>E por tempo.</h3><p>Consulte os cuidados pendentes e os próximos marcos do seu plano.</p></div>""")
    S.append(f"""<div class='c' style='top:95px;font-size:66px;font-weight:600'>Fez um serviço?<br><span class='l' style='font-weight:700'>Guarde os detalhes.</span></div>
    <div class='lado' style='left:60px;top:430px;width:440px'>{svg(CLOCK)}<h3>Cada serviço,<br>registrado.</h3><p>Guarde a data, o km e os detalhes dos cuidados que sua moto recebeu.</p><hr>
    <h3>O histórico,<br>sempre à mão.</h3><p>Consulte os registros quando precisar, sem depender da memória.</p></div>
    {fone('06-historico.png',560,330,404)}""")
    S.append(f"""<div class='c' style='top:95px;font-size:62px;font-weight:600'>Documentos ligados à sua moto.<br><span class='l' style='font-weight:700'>Todos no mesmo lugar.</span></div>
    {fone('07-documentos.png',90,330,404)}
    <div class='lado' style='left:575px;top:430px;width:440px'>{svg(DOCS)}<h3>Seus documentos,<br>reunidos.</h3><p>CNH, CRLV, comprovantes de licenciamento e IPVA, apólice do seguro, notas fiscais e recibos.</p><hr>
    <h3>Fácil de<br>encontrar.</h3><p>Guarde as cópias e consulte seus arquivos quando precisar, direto no app.</p></div>""")
    S.append(f"""<div class='marca' style='top:95px'><img src='{ICON}'>MinhaMoto</div>
    <div class='c' style='top:200px;font-size:86px;font-weight:700;letter-spacing:-2.5px'>Sua moto merece<br><span class='l'>esse cuidado.</span></div>
    <div class='sub' style='top:420px'>Baixe o MinhaMoto e tenha<br>os cuidados da sua moto em um só lugar.</div>
    {fone('10-lista-revisao.png' if cid in ('M04','M11') else 'der/fixo-01-garagem-rol.png',412,560,256)}
    <img src='{SELOS}' style='position:absolute;left:50%;transform:translateX(-50%);top:1185px;height:92px'>""")
    
    return S
async def main(ids):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for cid in ids:
          S=montar(cid); O='/home/claude/refazer/final/'+cid; os.makedirs(O,exist_ok=True)
          for i,s in enumerate(S,1):
            f=f'/tmp/_m_{cid}_{i}.html'; open(f,'w').write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{s}</body></html>")
            await pg.goto('file://'+f); await pg.wait_for_timeout(400)
            await pg.evaluate("document.querySelectorAll('.fit').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>60){s-=2;e.style.fontSize=s+'px'}})")
            await pg.screenshot(path=f'{O}/{i:02d}.jpg',type='jpeg',quality=93)
            _dump.dump_html(cid, i, s)
        await b.close()
asyncio.run(main(sys.argv[1:] or list(MARCAS)))
