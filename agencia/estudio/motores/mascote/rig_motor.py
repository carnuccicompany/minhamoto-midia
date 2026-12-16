#!/usr/bin/env python3
"""Motor do rig: recebe os parâmetros de cada quadro (com subamostras de movimento) e devolve os quadros prontos, pela placa de vídeo.
Não sabe nada de roteiro: quem atua é atuacao.py; quem junta tudo é episodio.py."""
import sys, os, io, json, re, http.server, threading, subprocess, time, shutil, queue
sys.dont_write_bytecode = True
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); RIG = "C:/Users/repal/estudio-mm/_tmp/mascote/rig"
NAV = next(p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe") if os.path.exists(p))
# nome: valor de repouso
PAR = dict(CX=0, CY=0, CD=4, CR=0, LA=0, LI=1,                                           # câmera e luminária
           BX=0, BL=0, BT=0, BR=0, BS=0, SHL=0, SHR=0,                                    # tronco e ombros
           HX=0, HY=0, YAW=0, PIT=0, ROL=0, FX=0, FY=0, VG=-60,                           # cabeça
           AB=0, EL=0, EX=1, WR=0, HS=1, F1=0, F2=0, FL=0, TH=0,                          # braço e mão
           MA=0, MB=0, MSH=.75, MSU=1, MSL=1, MLX=0, MLY=0, MRX=0, MRY=0, MTE=1, MTG=1, CHK=0,   # boca
           LIL=0, LIR=0, LOL=0, LOR=0, GX=0, GY=0,                                        # olhos
           BLX=0, BLY=0, BLR=0, BLC=0, BRX=0, BRY=0, BRR=0, BRC=0,                        # sobrancelhas
           QS=0, QP=1, QX=0, QY=0, QR=0, QK=0, JX=0, JY=0,                                # interrogação e tremido de antisserrilhado
           PO=0, MX=0, MY=0, OC=0, A2=0, A2X=0, A2Y=0,                                   # pose, deslocamento do boneco, óculos, 2º membro
           CEL=0, CEL8=0, CO=0, CEX=360, CEY=760, CEW=640, CEQ=2.0, CER=0, CEG=0)        # celular grande: crescimento, opacidade, app aberto, centro, largura, proporção, giros                                # interrogação e tremido de antisserrilhado
NOM = list(PAR); NP4 = (len(NOM) + 3) // 4; REP = np.array([PAR[n] for n in NOM] + [0] * (NP4 * 4 - len(NOM)), np.float32); IDX = {n: i for i, n in enumerate(NOM)}
def glsl():
    t = open(f"{AQUI}/rig.glsl", encoding="utf8").read(); b = {m.group(1): m.group(2) for m in re.finditer(r"//@(\w+)\n(.*?)(?=//@|\Z)", t, re.S)}; dfs = "".join(f"#define {n} p_({i})\n" for n, i in IDX.items()) + "#define J vec2(JX,JY)\n"
    cab = "#version 300 es\nprecision highp float; precision highp int;\n"; c = b.pop("comum").replace("NP4", str(NP4)); return {k: cab + dfs + c + v for k, v in b.items()}
PAG = """<!doctype html><body><script>(async()=>{const log=m=>fetch('/log',{method:'POST',body:String(m)});try{
const c=await(await fetch('/cfg')).json(),S=await(await fetch('/glsl')).json(),cv=document.createElement('canvas');cv.width=cv.height=8;const g=cv.getContext('webgl2',{powerPreference:'high-performance',alpha:true});g.getExtension('EXT_color_buffer_float');g.getExtension('EXT_float_blend');g.getExtension('OES_texture_float_linear');const an=g.getExtension('EXT_texture_filter_anisotropic');
const sh=(t,n)=>{const o=g.createShader(t);g.shaderSource(o,S[n]);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw n+': '+g.getShaderInfoLog(o);return o};
const pr=(v,f)=>{const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,v));g.attachShader(P,sh(g.FRAGMENT_SHADER,f));g.bindAttribLocation(P,0,'a');g.bindAttribLocation(P,1,'z');g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))throw v+f+g.getProgramInfoLog(P);const m={};return{P,u:n=>n in m?m[n]:(m[n]=g.getUniformLocation(P,n))}};
const pf=c.cen?pr('fundo_vs','fundo_fs'):0,pl=c.cen?pr('lamp_vs','lamp_fs'):0,pp=pr('peca_vs','peca_fs'),pb=pr('peca_vs','sombra_fs'),ps=pr('quad_vs','soma_fs'),pe=pr('quad_vs','fim_fs');
const tx=async(u,mip)=>{const b=await createImageBitmap(await(await fetch(u)).blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'});const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,b);b.close();g.generateMipmap(g.TEXTURE_2D);par(mip?g.LINEAR_MIPMAP_LINEAR:g.LINEAR);if(an&&mip)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,4);return t};
const par=m=>{g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,m);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE)};
const th=async(u,w,h)=>{const d=new Uint16Array(await(await fetch(u)).arrayBuffer()),t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA16F,w,h,0,g.RGBA,g.HALF_FLOAT,d);par(g.LINEAR);return t};
const T={};for(const n of ['corpo','braco','cabeca','interrogacao','furo','rosto','sobrancelhas','olhos'])T[n]=await tx('/cam/'+n+'.png',1);for(const n of c.texs)T[n]=await tx('/c2/'+n+'.png',1);
let C={};if(c.cen){for(const n of ['f0','f1','f2','n0','n1','n2','bri'])C[n]=await th('/cen/'+n+'.bin',n=='bri'?300:1200,n=='bri'?520:2080);C.tin=await tx('/cen/tinta.png',1);C.lamp=await tx('/cen/lamp.png',1)}
const malha=(x0,y0,x1,y1,nx,ny,z)=>{const v=[],ix=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){v.push(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny);if(z)v.push(z[j*(nx+1)+i])}for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const k=j*(nx+1)+i;ix.push(k,k+1,k+nx+1,k+1,k+nx+2,k+nx+1)}const va=g.createVertexArray();g.bindVertexArray(va);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array(v),g.STATIC_DRAW);const st=z?12:8;g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,st,0);if(z){g.enableVertexAttribArray(1);g.vertexAttribPointer(1,1,g.FLOAT,false,st,8)}const e=g.createBuffer();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,e);g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint32Array(ix),g.STATIC_DRAW);return{va,n:ix.length}};
const MS={},malhaDe=m=>{const k=m.join();return MS[k]||(MS[k]=malha(...m))};const Q=malha(-1,-1,1,1,1,1),LQ=malha(0,0,1,1,1,1);let Fu,Fr;if(c.cen){const z=new Float32Array(await(await fetch('/cen/z.bin')).arrayBuffer()),n=151*261;Fu=malha(0,0,1200,2080,150,260,z.subarray(0,n));Fr=malha(0,0,1200,2080,150,260,z.subarray(n,2*n))}
const alvo=(w,h,f)=>{const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texStorage2D(g.TEXTURE_2D,1,f,w,h);par(g.LINEAR);const b=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,b);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);return{t,b}};
const A=alvo(c.w,c.h,g.RGBA16F),B=alvo(c.w,c.h,g.RGBA16F),O=alvo(c.w,c.h,g.RGBA8);g.viewport(0,0,c.w,c.h);g.enable(g.BLEND);
const lig=(p,o)=>{let i=0;for(const k in o){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,o[k]);g.uniform1i(p.u(k),i++)}};const des=m=>{g.bindVertexArray(m.va);g.drawElements(g.TRIANGLES,m.n,g.UNSIGNED_INT,0)};
const D=new Float32Array(await(await fetch('/par')).arrayBuffer()),np=c.np,t0=Date.now();let o=0,buf=new Uint8Array(c.w*c.h*4),pend=null;await log('pronto');
for(let q=0;q<c.subs.length;q++){const ns=c.subs[q];g.bindFramebuffer(g.FRAMEBUFFER,B.b);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
 for(let s=0;s<ns;s++){const V=D.subarray(o,o+np);o+=np;g.bindFramebuffer(g.FRAMEBUFFER,A.b);const k=c.fundo;g.clearColor(k[0],k[1],k[2],1);g.clear(g.COLOR_BUFFER_BIT);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);
  if(c.cen){g.useProgram(pf.P);g.uniform4fv(pf.u('P'),V);g.uniform2f(pf.u('tam'),1200,2080);g.uniform1f(pf.u('frente'),0);lig(pf,{l0:C.f0,l1:C.f1,l2:C.f2,tin:C.tin,bri:C.bri});des(Fu);g.useProgram(pl.P);g.uniform4fv(pl.u('P'),V);lig(pl,{tex:C.lamp,bri:C.bri});des(LQ)}
  const L_=c.lista[Math.round(V[c.ipo])],aberto=V[c.icel]>.002,frente_=L_.filter((it,k)=>aberto&&k>=L_.findIndex(x=>x.p==8)&&L_.some(x=>x.p==8));
  const peca_=it=>{if(it.p==3&&V[c.iqs]<.01)return;if(it.p==8&&!aberto)return;const pr_=it.sh?pb:pp;g.useProgram(pr_.P);g.uniform4fv(pr_.u('P'),V);g.uniform1i(pr_.u('peca'),it.p);g.uniform3fv(pr_.u('org'),it.org);g.uniform4fv(pr_.u('MA_'),it.ma);g.uniform4fv(pr_.u('MB_'),it.mb);g.uniform4fv(pr_.u('CEA'),c.cea);g.uniform1f(pr_.u('sombra'),it.sh?1:0);
   if(it.sh){g.uniform1f(pr_.u('forca'),it.sh);lig(pr_,{tex:T[it.t]});g.blendEquation(g.FUNC_REVERSE_SUBTRACT);g.blendFuncSeparate(g.ONE_MINUS_DST_ALPHA,g.ONE,g.ZERO,g.ONE);des(malhaDe(it.m));g.blendEquation(g.FUNC_ADD);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);return}
   g.uniform1f(pr_.u('solto'),c.cen?0:1);if(it.p==0||it.p==2||it.p==5)g.blendFuncSeparate(g.ONE,g.ONE_MINUS_SRC_ALPHA,g.ZERO,g.ONE_MINUS_SRC_ALPHA);else g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);lig(pr_,{tex:T[it.t],tex2:T[it.t2||it.t],furo:T.furo,rosto:T.rosto,sobr:T.sobrancelhas,olhos:T.olhos,oculos:T.oculos});des(malhaDe(it.m))};
  for(const it of L_)if(!frente_.includes(it))peca_(it);
  if(c.cen){g.useProgram(pf.P);g.uniform1f(pf.u('frente'),1);lig(pf,{l0:C.n0,l1:C.n1,l2:C.n2,tin:C.tin,bri:C.bri});des(Fr)}
  for(const it of frente_)peca_(it);
  g.bindFramebuffer(g.FRAMEBUFFER,B.b);g.blendFunc(g.ONE,g.ONE);g.useProgram(ps.P);g.uniform1f(ps.u('peso'),1/ns);lig(ps,{tex:A.t});des(Q);g.flush()}
 g.bindFramebuffer(g.FRAMEBUFFER,O.b);g.blendFunc(g.ONE,g.ZERO);g.useProgram(pe.P);g.uniform1f(pe.u('semente'),(c.ini+q)*.137%1);g.uniform1f(pe.u('solto'),c.cen?0:1);lig(pe,{tex:B.t});des(Q);g.readPixels(0,0,c.w,c.h,g.RGBA,g.UNSIGNED_BYTE,buf);if(pend)await pend;pend=fetch('/q?'+q,{method:'POST',body:buf.slice()});}
if(pend)await pend;await log('fim em '+(Date.now()-t0)+' ms');await fetch('/fim',{method:'POST',body:''})}catch(e){await log('ERRO '+e);await fetch('/fim',{method:'POST',body:''})}})()</script>"""
def desenha(quadros, w=1080, h=1920, cen=True, fundo=(.29, .18, .31), ini=0, limite=1500, fala=True):
    """quadros: lista de matrizes (subamostras x parâmetros). Gera (índice, imagem HxWx3 uint8) em ordem."""
    po = sorted({int(round(float(x))) for q in quadros for x in q[:, IDX["PO"]]}); lista = [LISTAS[k] if k in po else [] for k in range(len(LISTAS))]; texs = sorted({x for k in po for it in LISTAS[k] for x in (it["t"], it.get("t2", it["t"])) if x not in ("corpo", "braco", "cabeca", "interrogacao")} | {"oculos"})
    cfg = dict(w=w, h=h, cen=cen, fundo=fundo, ini=ini, np=NP4 * 4, iqs=IDX["QS"], ipo=IDX["PO"], icel=IDX["CEL8"], cea=CEA, lista=lista, texs=texs, subs=[len(q) for q in quadros]); par = np.concatenate(quadros).astype(np.float32).tobytes(); fila = queue.Queue(3); falhas = []
    class S(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        def log_message(s, *a): pass
        def ok(s, d=b"", t="text/plain"): s.send_response(200); s.send_header("Content-Type", t); s.send_header("Content-Length", str(len(d))); s.end_headers(); s.wfile.write(d)
        def do_GET(s):
            p = s.path.split("?")[0]
            if p == "/": s.ok(PAG.encode(), "text/html")
            elif p == "/cfg": s.ok(json.dumps(cfg).encode())
            elif p == "/glsl": s.ok(json.dumps(glsl()).encode())
            elif p == "/par": s.ok(par)
            elif p.startswith("/c2/") and ".." not in p: s.ok(open(f"{RIG}/camadas2/{p[4:]}", "rb").read())
            elif p.startswith(("/cam/", "/cen/")): s.ok(open(f"{RIG}/{'camadas' if p[2] == 'a' else 'cen'}/{os.path.basename(p)}", "rb").read())
            else: s.ok()
        def do_POST(s):
            d = s.rfile.read(int(s.headers.get("Content-Length", 0)))
            if s.path == "/log": m = d.decode("utf8", "replace"); fala and print("  ", m[:1800], flush=True); m.startswith("ERRO") and falhas.append(m)
            elif s.path == "/fim": fila.put(None)
            else: fila.put((int(s.path.split("?")[1]), np.frombuffer(d, np.uint8).reshape(h, w, 4)[::-1, :, :3]))
            s.ok()
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); srv.handle_error = lambda *a: None; threading.Thread(target=srv.serve_forever, daemon=True).start(); perfil = f"{RIG}/nav_{os.getpid()}"
    p = subprocess.Popen([NAV, "--headless=new", f"--user-data-dir={perfil}", "--no-first-run", "--disable-extensions", "--disable-gpu-watchdog", "--ignore-gpu-blocklist", "--use-angle=d3d11", "--disable-background-networking", "--disable-sync", f"http://127.0.0.1:{srv.server_port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        while True:
            it = fila.get(timeout=limite)
            if it is None: break
            yield it
    finally:
        p.terminate(); srv.shutdown(); time.sleep(.5); shutil.rmtree(perfil, ignore_errors=True)
    if falhas: raise RuntimeError(falhas[0][:1500])
# peças de cada pose, na ordem de desenho: p = tipo no shader, t = textura, m = malha (x0, y0, x1, y1, nx, ny), sh = sombra que a peça faz
Z8 = [0.] * 8; O0 = [0., 0., 560.]; O2 = [-90., 0., 580.]
def _raiz(pose, peca, pulso=None):
    d = json.load(open(f"{RIG}/camadas2/{pose}/pose.json"))["raiz"][peca]; (ex, ey), (ax, ay), r0, r1 = d; px, py = pulso or (ex, ey); return [ex, ey, ax, ay, r0, r1, px, py]
def _listas():
    L0 = [dict(p=0, t="corpo", m=[60, 270, 400, 560, 85, 73]), dict(p=2, t="cabeca", m=[40, 0, 380, 340, 85, 85]), dict(p=1, t="braco", m=[318, 256, 520, 500, 101, 122], sh=1), dict(p=3, t="interrogacao", m=[388, 60, 520, 262, 12, 18]), dict(p=1, t="braco", m=[318, 256, 520, 500, 101, 122])]
    for it in L0: it.update(org=O0, ma=Z8, mb=Z8)
    if not os.path.exists(f"{RIG}/camadas2/resumo/pose.json"): return [L0]
    ma1, mb1 = _raiz("resumo", "dedo", (45, 338)), _raiz("resumo", "papel"); ma2, mb2 = _raiz("virada", "aponta", (262, 425)), _raiz("virada", "fone")
    L1 = [dict(p=5, t="resumo/corpo", m=[-10, 240, 482, 560, 98, 64]), dict(p=2, t="cabeca", m=[40, 0, 380, 340, 85, 85], org=O0), dict(p=7, t="resumo/papel", m=[284, 248, 480, 552, 49, 76], sh=1), dict(p=7, t="resumo/papel", m=[284, 248, 480, 552, 49, 76]), dict(p=6, t="resumo/dedo", m=[0, 188, 102, 470, 26, 94], sh=1), dict(p=6, t="resumo/dedo", m=[0, 188, 102, 470, 26, 94])]
    L2 = [dict(p=5, t="virada/corpo", m=[-62, 248, 482, 560, 109, 62]), dict(p=2, t="cabeca", m=[40, 0, 380, 340, 85, 85], org=O0), dict(p=7, t="virada/fone", m=[-62, 204, 118, 552, 45, 87], sh=1), dict(p=7, t="virada/fone", m=[-62, 204, 118, 552, 45, 87]), dict(p=8, t="cel_app", t2="cel_logo", m=[0, 0, 1, 1, 1, 1], org=[0., 0., 1.], sh=0), dict(p=6, t="virada/aponta", m=[138, 344, 416, 512, 70, 42], sh=1), dict(p=6, t="virada/aponta", m=[138, 344, 416, 512, 70, 42])]
    for L, a, b in ((L1, ma1, mb1), (L2, ma2, mb2)):
        for it in L: it.setdefault("org", O2); it.update(ma=a, mb=b)
    L2[4]["sh"] = 0; del L2[4]["sh"]; L2.insert(4, dict(p=8, t="cel_app", m=[0, 0, 1, 1, 1, 1], org=[0., 0., 1.], ma=Z8, mb=Z8, sh=3.5)); return [L0, L1, L2]
LISTAS = _listas(); CEA = [-25., 213., 73., 421.]      # retângulo do celular na mão (quiz-virada), de onde o celular grande nasce
def pose(**k):
    v = REP.copy()
    for n, x in k.items(): v[IDX[n]] = x
    return v
def amostras(v, n=16, w=1080, h=1920):
    """Repete a pose com deslocamentos menores que 1 px: antisserrilhado."""
    q = np.repeat(v[None], n, 0)
    for i in range(n): q[i, IDX["JX"]] = (((i * .7548777) % 1) - .5) * 2 / w; q[i, IDX["JY"]] = (((i * .5698403) % 1) - .5) * 2 / h
    return q
