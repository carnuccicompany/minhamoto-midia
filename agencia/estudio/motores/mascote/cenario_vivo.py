#!/usr/bin/env python3
"""Cenário "Balcão da oficina" preparado para animação: reaproveita cena.glsl sem alterar o arquivo.
Traça com sobra nas bordas, guarda a profundidade (para paralaxe de verdade), a luz em 3 posições da luminária e a luminária solta.
Uso: python -X utf8 cenario_vivo.py traca [amostras]   |   assa"""
import sys, os, json
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, median_filter
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import tracador, quadros as q
SAI = "C:/Users/repal/estudio-mm/_tmp/mascote/rig/cen"; W, H, SX, SY = 1200, 2080, 60, 80; DL = .10; F32 = np.float32
def troca(s, a, b):
    assert s.count(a) >= 1, a; return s.replace(a, b)
def shader(so_lamp):
    s = open(f"{AQUI}/cena.glsl", encoding="utf8").read()
    s = troca(s, "(px.x-540.)", "(px.x-600.)"); s = troca(s, "uint sem;", "uint sem; bool prim=false;")
    i = s.index("  { // luminária"); j = s.index("  { // balcão"); s = s[:i] + "  if(!prim){" + s[i:j].strip()[1:] + "\n" + s[j:]
    if so_lamp: bloco = s[i:s.index("  { // balcão")].replace("if(!prim)", ""); s = troca(s, "  vec2 r=vec2(p.z+1.40,1.);", "  vec2 r=vec2(1e3,0.);\n" + bloco + "  return r;")
    s = troca(s, "float m; float t=marcha(ro,rd,14.,m);", "prim=%s; float m; float t=marcha(ro,rd,14.,m);" % ("false" if so_lamp else "b==0"))
    s = troca(s, "if(dot(n,rd)>0.) n=-n;", "if(dot(n,rd)>0.) n=-n; prim=false; if(b==0) zp=p.z;"); s = troca(s, "float alfa=0.,frente=0.;", "float alfa=0.,frente=0.,zp=0.;")
    return troca(s, "oAux=vec4(frente,alfa,0.,1.)", "oAux=vec4(frente,alfa,zp,1.)")
def tinta():
    t = Image.new("RGBA", (W, H)); t.paste(q.tinta_A("A-1"), (SX, SY)); return t
def traca(nome, lampX, spp, so_lamp=False):
    """Igual ao traca() do motor, com o shader adaptado e devolvendo também a profundidade."""
    if os.path.exists(f"{SAI}/{nome}.npz"): return
    pasta = f"{SAI}/sh_{nome}"; os.makedirs(pasta, exist_ok=True); open(f"{pasta}/cena.glsl", "w", encoding="utf8").write(shader(so_lamp)); tracador.AQUI = pasta
    c, borda, y = q.geo("A-1"); el = []
    for cx, cy, rx, ry, cor in q.CORPO["quiz-motivos"][:4]:
        p = q.mundo(c["x"] + cx * c["esc"], y + cy * c["esc"]); k = c["esc"] / (q.FOC / q.D); el.append(((*p, -.22, 0), (rx * k, ry * k, min(min(rx, ry) * k * .85, .21), cor)))
    x0, y0, x1, y1 = c["placa"]; a, b = q.mundo(x0, y0, -1.248), q.mundo(x1, y1, -1.248); placa = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2, (a[1] - b[1]) / 2)
    guarda = {}; arr = np.frombuffer
    def pega(*k, **kw): r = arr(*k, **kw); guarda.setdefault("l", []).append(r) if r.size == W * H * 4 else None; return r
    tracador.np.frombuffer = pega
    try: cor, fr, al = tracador.traca(0, w=W, h=H, spp=spp, tinta=tinta(), elipses=[] if so_lamp else el, cam=(c["lampY"], q.HOR + SY, q.D, q.FOC), placa=placa, lampX=lampX, bal=c["bal"], ladrilho=240, limite=3000)
    finally: tracador.np.frombuffer = arr
    z = guarda["l"][-1].reshape(H, W, 4)[::-1, :, 2] / spp
    np.savez(f"{SAI}/{nome}.npz", cor=cor.astype(np.float16), fr=fr.astype(np.float16), al=al.astype(np.float16), z=z.astype(np.float16)); print(nome, "ok", flush=True)
if __name__ == "__main__":
    os.makedirs(SAI, exist_ok=True)
    if sys.argv[1] == "traca":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
        traca("lamp", .60, max(16, n // 2), True)
        for k, d in (("L0", 0.), ("L1", -DL), ("L2", DL)): traca(k, .60 + d, n)
