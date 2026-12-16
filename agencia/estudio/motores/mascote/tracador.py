#!/usr/bin/env python3
"""Roda cena.glsl na placa de vídeo, num Edge sem janela e com perfil próprio, e devolve a imagem linear (float)."""
import http.server, threading, subprocess, json, os, time, base64, io, shutil
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); TMP = "C:/Users/repal/estudio-mm/_tmp/mascote_dir"
NAV = next(p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe") if os.path.exists(p))
PAG = """<!doctype html><body><script>(async()=>{const log=m=>fetch('/log',{method:'POST',body:String(m)});try{
const c=await(await fetch('/cfg')).json(),cv=document.createElement('canvas');cv.width=c.w;cv.height=c.h;const g=cv.getContext('webgl2',{powerPreference:'high-performance'});g.getExtension('EXT_color_buffer_float');g.getExtension('EXT_float_blend');
const di=g.getExtension('WEBGL_debug_renderer_info');await log(g.getParameter(di?di.UNMASKED_RENDERER_WEBGL:g.RENDERER));
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o};const P=g.createProgram(),vs=sh(g.VERTEX_SHADER,'#version 300 es\\nin vec2 a;void main(){gl_Position=vec4(a,0,1);}'),fs=sh(g.FRAGMENT_SHADER,await(await fetch('/glsl')).text());g.attachShader(P,vs);g.attachShader(P,fs);const t0=Date.now();g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS)){await log('ERRO '+g.getShaderInfoLog(fs)+g.getProgramInfoLog(P));await fetch('/fim',{method:'POST',body:''});return}
await log('compilou em '+(Date.now()-t0)+' ms');g.useProgram(P);const bf=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,bf);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(g.getAttribLocation(P,'a'),2,g.FLOAT,false,0,0);
const fb=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,fb);for(let i=0;i<2;i++){const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texStorage2D(g.TEXTURE_2D,1,g.RGBA32F,c.w,c.h);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0+i,g.TEXTURE_2D,t,0)}g.drawBuffers([g.COLOR_ATTACHMENT0,g.COLOR_ATTACHMENT0+1]);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
const im=new Image();im.src='/tinta';await im.decode();const tx=g.createTexture();g.bindTexture(g.TEXTURE_2D,tx);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);
const U=n=>g.getUniformLocation(P,n);g.uniform2f(U('res'),c.w,c.h);g.uniform1i(U('cena'),c.cena);for(const k of ['cam','placa','fone'])g.uniform4fv(U(k),c[k]);g.uniform4fv(U('elC'),c.elC.flat());g.uniform4fv(U('elR'),c.elR.flat());g.uniform1f(U('lampX'),c.lampX);g.uniform1f(U('bal'),c.bal);
g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE);g.enable(g.SCISSOR_TEST);g.viewport(0,0,c.w,c.h);const uq=U('quadro'),b1=new Float32Array(4),TX=c.ladrilho;
for(let s=0;s<c.spp;s++){g.uniform1i(uq,s);for(let y=0;y<c.h;y+=TX)for(let x=0;x<c.w;x+=TX){g.scissor(x,y,TX,TX);g.drawArrays(g.TRIANGLES,0,3);g.flush()}g.readBuffer(g.COLOR_ATTACHMENT0);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,b1);if(s%16==0)await log('spp '+s+' '+(Date.now()-t0)+' ms')}
for(let i=0;i<2;i++){g.readBuffer(g.COLOR_ATTACHMENT0+i);const d=new Float32Array(c.w*c.h*4);g.readPixels(0,0,c.w,c.h,g.RGBA,g.FLOAT,d);await fetch('/img'+i,{method:'POST',body:d.buffer})}
await fetch('/fim',{method:'POST',body:''})}catch(e){await log('ERRO '+e);await fetch('/fim',{method:'POST',body:''})}})()</script>"""
def traca(cena, w=1080, h=1920, spp=64, tinta=None, elipses=(), cam=(0, 800, 4.0, 1900), placa=(0, 0, 0, 0), fone=(0, 0, 0, 0), lampX=.5, bal=.69, ladrilho=270, limite=1500, angle="d3d11", fala=True):
    """Devolve (cor linear HxWx3, frente HxW, alfa HxW)."""
    from PIL import Image
    if tinta is None: tinta = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
    b = io.BytesIO(); tinta.save(b, "PNG"); el = list(elipses)[:6] + [((0, 0, 0, 0), (0, 0, 0, 0))] * (6 - len(elipses))
    cfg = dict(w=w, h=h, spp=spp, cena=cena, cam=cam, placa=placa, fone=fone, lampX=lampX, bal=bal, ladrilho=ladrilho, elC=[list(e[0]) for e in el], elR=[list(e[1]) for e in el]); got = {}; fim = threading.Event(); falhas = []
    class S(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def ok(s, d=b"", t="text/plain"): s.send_response(200); s.send_header("Content-Type", t); s.send_header("Content-Length", str(len(d))); s.end_headers(); s.wfile.write(d)
        def do_GET(s): s.ok(*{"/": (PAG.encode(), "text/html"), "/cfg": (json.dumps(cfg).encode(), "application/json"), "/glsl": (open(f"{AQUI}/cena.glsl", "rb").read(), "text/plain"), "/tinta": (b.getvalue(), "image/png")}.get(s.path, (b"",)))
        def do_POST(s):
            d = s.rfile.read(int(s.headers.get("Content-Length", 0))); s.ok()
            if s.path == "/log": m = d.decode("utf8", "replace"); fala and print("  ", m[:1500], flush=True); m.startswith("ERRO") and falhas.append(m)
            elif s.path == "/fim": fim.set()
            else: got[s.path] = np.frombuffer(d, np.float32).reshape(h, w, 4)[::-1].copy()
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=srv.serve_forever, daemon=True).start(); perfil = f"{TMP}/nav_{os.getpid()}"
    p = subprocess.Popen([NAV, "--headless=new", f"--user-data-dir={perfil}", "--no-first-run", "--disable-extensions", "--disable-gpu-watchdog", "--ignore-gpu-blocklist", f"--use-angle={angle}", "--disable-background-networking", "--disable-sync", f"http://127.0.0.1:{srv.server_port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    fim.wait(limite); p.terminate(); srv.shutdown()
    if falhas or "/img1" not in got: raise RuntimeError(falhas or "sem imagem")
    a, x = got["/img0"], got["/img1"]; return a[..., :3] / spp, x[..., 0] / spp, x[..., 1] / spp
def tom(c, exp=1.0):
    """Curva suave de filme, para sRGB 0..1."""
    x = np.maximum(c * exp, 0); y = (x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14); return np.clip(y, 0, 1) ** (1 / 2.2)
if __name__ == "__main__":
    import sys
    from PIL import Image
    c, f, a = traca(int(sys.argv[1]), spp=int(sys.argv[2]), angle=sys.argv[3] if len(sys.argv) > 3 else "d3d11"); Image.fromarray((tom(c) * 255).astype(np.uint8)).save(f"{TMP}/t{sys.argv[1]}.png")
