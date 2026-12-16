# Motor de reels narrados — arma stage.html = base.html + escenas + tiempos + transiciones.
# uso: python build.py "<proyecto>" [--3d]
# El proyecto tiene:
#   escenas.js  -> las escenas con sc(): 2D sc(inicio, fin, 'transicion', (t,u,p)=>{...}); 3D sc(inicio, fin, 'transicion', ['plano'], (t,u,p)=>{...}). Ver ejemplo\escenas.js
#   warp.json   -> opcional: pares [tiempo_final_del_audio, tiempo_visual] en las frases clave. Sin él, el tiempo es 1:1.
#   TOTAL       -> la duración: del último par de warp.json o, sin warp, de "var TOTAL=..." en escenas.js
#   blender/frames/<plano>/0001.jpg ... -> solo en modo 3D (cuadros renderizados en Blender)
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
modo3d = "--3d" in sys.argv
rd = lambda f: open(f, encoding="utf-8").read()
base = rd(os.path.join(AQUI, "base.html")).replace("window.ready=", "window._r0=")
esc = rd(os.path.join(AQUI, "lib3d.js" if modo3d else "lib2d.js")) + rd(os.path.join(P, "escenas.js"))
wf = os.path.join(P, "warp.json")
if os.path.exists(wf):
    W = json.load(open(wf))
    w = f"\nwindow.TOTAL={W[-1][0]};const WARP={json.dumps(W)};\nfunction warp(t){{for(let i=0;i<WARP.length-1;i++){{const[a,va]=WARP[i],[b,vb]=WARP[i+1];if(t<=b)return va+(vb-va)*(t-a)/(b-a)}}return WARP[WARP.length-1][1]}}\n"
else:
    w = "\nwindow.TOTAL=window.TOTAL||TOTAL;function warp(t){return t}\n"
if modo3d:
    nf = {}
    fd = os.path.join(P, "blender", "frames")
    for s in (os.listdir(fd) if os.path.isdir(fd) else []):
        nf[s] = len([f for f in os.listdir(os.path.join(fd, s)) if f.endswith(".jpg")])
    w = f"\nObject.assign(NF,{json.dumps(nf)});" + w
    tail = rd(os.path.join(AQUI, "tail3d.js"))
else:
    tail = rd(os.path.join(AQUI, "tail.js"))
open(os.path.join(P, "stage.html"), "w", encoding="utf-8").write(base + esc + w + tail + "</script></body></html>")
print("stage.html listo", "(3D)" if modo3d else "")
