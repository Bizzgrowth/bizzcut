# 09 · «Cada pantalla, justo en la palabra que él dijo. Cortes limpios. Ni una toma de su cara.»
#      La línea de tiempo del tutorial: cada corte de pantalla cae en su palabra; la pista de cámara queda vacía.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("09_sincronia")
B = Beats(cada=E.w("Cada"), pantalla=E.w("pantalla,"), justo=E.w("justo"), palabra=E.w("palabra"), dijo=E.w("dijo."),
          cortes=E.w("Cortes"), limpios=E.w("limpios."), ni=E.w("Ni una"), toma=E.w("toma"), cara=E.w("cara."))

# tiempos (relativos) de las 6 palabras dentro de las tres notas, tomados de la voz real
ESC8 = Escena("08_tutorial")
pal8 = {w: ESC8.w(w) for w in ["correo", "clave.", "nuevo", "cliente.", "tablero", "semana."]}
a, b = ESC8.w("Entras") - 0.1, ESC8.w("semana.", fin=True) + 0.1
TX0, TW = 200, 648   # pista: x dentro de la tarjeta, ancho
nombres = [("correo", "Correo", "#5b6ee1"), ("clave.", "Clave", "#7b5cd6"), ("nuevo", "Pedido", "#0f978f"),
           ("cliente.", "Cliente", "#13a39b"), ("tablero", "Tablero", "#ff8a3d"), ("semana.", "Semana", "#f2674b")]
# cada pantalla ocupa el mismo ancho; la onda de su voz real se estira por tramos para que cada palabra caiga en su corte
SEG = TW / 6
xs = {w: TX0 + SEG * k for k, (w, _, _) in enumerate(nombres)}
xs_l = [xs[w] for w, _, _ in nombres] + [TX0 + TW]
clips = "".join(f'<div class="cl" id="cl{k}" style="left:{xs_l[k]:.0f}px;width:{SEG - 5:.0f}px;background:{c}"><span>{t}</span></div>'
                for k, (w, t, c) in enumerate(nombres))
ts = [pal8[w] for w, _, _ in nombres] + [b]
NV = []
for k in range(6):
    for j in range(26):
        NV.append(env_global(ESC8.t0 + ts[k] + (ts[k + 1] - ts[k]) * j / 26))
onda_html = "".join(f'<i style="height:{max(4, 74 * v):.0f}px"></i>' for v in NV)
chips = "".join(f'<div class="ch" id="ch{k}" style="left:{xs[w]:.0f}px"><b>{w.strip(".")}</b><i></i></div>' for k, (w, t, c) in enumerate(nombres))
lineas = "".join(f'<i class="ln" id="ln{k}" style="left:{xs[w] - 2:.0f}px"></i>' for k, (w, t, c) in enumerate(nombres))
cortes = "".join(f'<i class="ct" id="ct{k}" style="left:{xs_l[k + 1] - 4:.0f}px"></i>' for k in range(5))
CAMX = (f'<svg width="54" height="44" viewBox="0 0 200 160"><rect x="20" y="40" width="120" height="86" rx="18" fill="#9aa8b3"/>'
        f'<path d="M140 70 L184 46 L184 120 L140 96Z" fill="#9aa8b3"/><circle cx="80" cy="83" r="22" fill="#fff"/>'
        f'<path d="M30 20 L170 150" stroke="{C["coral"]}" stroke-width="16" stroke-linecap="round"/></svg>')
cuerpo = f'''<div class="bg9"></div>
<div class="tl" id="tl">
 <div class="tl-h"><b>Tutorial · Órbita</b><span>3 notas de voz · 6 pantallas</span></div>
 <div class="tr" id="tr1" style="top:128px"><div class="tr-l">Pantallas</div>{clips}{cortes}</div>
 <div class="tr" id="tr2" style="top:330px"><div class="tr-l">Su voz</div><div class="ow" style="left:{TX0}px;width:{TW}px">{onda_html}</div>{chips}</div>
 {lineas}
 <div class="tr" id="tr3" style="top:540px"><div class="tr-l">Cámara</div><div class="vac" id="vac" style="left:{TX0}px;width:{TW}px">{CAMX}<span>0 tomas</span></div></div>
</div>'''
CSS = f"""
.bg9 {{ position:absolute; inset:0; background:radial-gradient(80% 60% at 30% 25%, #e3f4f1 0%, #f6f3ec 65%); }}
.tl {{ position:absolute; left:40px; top:350px; width:880px; height:720px; border-radius:32px; background:#13293d; box-shadow:0 30px 60px rgba(19,41,61,.35); opacity:0; }}
.tl-h {{ position:absolute; left:32px; top:26px; right:32px; display:flex; flex-direction:column; gap:2px; }}
.tl-h b {{ font:800 38px Jakarta; color:#fff; }} .tl-h span {{ font:600 24px var(--ui); color:#8fb4c4; }}
.tr {{ position:absolute; left:0; right:0; height:150px; }}
.tr-l {{ position:absolute; left:32px; top:0; bottom:0; width:160px; display:flex; align-items:center; font:800 28px Jakarta; color:#cfe3ea; }}
.cl {{ position:absolute; top:22px; height:118px; border-radius:12px; overflow:hidden; opacity:0; transform-origin:0 50%; }}
.cl span {{ position:absolute; left:8px; top:8px; font:800 22px Jakarta; color:#fff; white-space:nowrap; }}
.ct {{ position:absolute; top:10px; width:4px; height:142px; background:#fff; border-radius:2px; opacity:0; }}
.ow {{ position:absolute; top:50px; height:90px; display:flex; align-items:center; gap:1.5px; opacity:0; }}
.ow i {{ flex:1; background:#2fc3b6; border-radius:2px; }}
.ch {{ position:absolute; top:-6px; width:0; opacity:0; }}
.ch b {{ position:absolute; left:4px; top:0; font:800 22px Jakarta; color:#13293d; background:{C["ambar"]}; padding:3px 9px; border-radius:10px; white-space:nowrap; }}
.ch i {{ position:absolute; left:-2px; top:0; width:4px; height:140px; background:{C["ambar"]}; border-radius:2px; }}
.ln {{ position:absolute; top:268px; width:4px; height:58px; background:{C["ambar"]}; border-radius:2px; transform-origin:50% 100%; transform:scaleY(0); }}
.vac {{ position:absolute; top:22px; height:118px; border-radius:12px; border:3px dashed #4c6a80; display:flex; align-items:center; justify-content:center; gap:14px; opacity:0; box-sizing:border-box; }}
.vac span {{ font:800 30px Jakarta; color:#cfe3ea; }}
"""

js = r"""
Escena((M) => {
  M.tl.fromTo("#tl", { opacity: 0, y: 40, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "power3.out", immediateRender: false }, Math.max(0, B.cada - 0.15));
  M.tl.fromTo("#tr2 .ow", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, B.cada + 0.1);
  // «Cada pantalla»: los clips entran
  for (let k = 0; k < 6; k++) M.tl.fromTo(`#cl${k}`, { opacity: 0, scaleX: 0.4 }, { opacity: 1, scaleX: 1, duration: 0.3, ease: "power3.out", immediateRender: false }, B.pantalla - 0.05 + k * 0.06);
  // «justo en la palabra que él dijo»: cada palabra se une con el borde de su clip
  for (let k = 0; k < 6; k++) {
    const t = B.justo + k * ((B.dijo - B.justo + 0.2) / 6);
    M.tl.fromTo(`#ch${k}`, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.2, ease: "back.out(2)", immediateRender: false }, t);
    M.tl.to(`#ln${k}`, { scaleY: 1, duration: 0.18, ease: "power2.out" }, t + 0.08);
    M.tl.fromTo(`#cl${k}`, { boxShadow: "0 0 0 0px rgba(255,190,92,0)" }, { boxShadow: "0 0 0 4px rgba(255,190,92,1)", duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, t + 0.2);
  }
  // «Cortes limpios»: las uniones se marcan
  for (let k = 0; k < 5; k++) {
    M.tl.fromTo(`#ct${k}`, { opacity: 0, scaleY: 0.3 }, { opacity: 1, scaleY: 1, duration: 0.18, ease: "back.out(2)", immediateRender: false }, B.cortes + k * 0.08);
  }
  // «Ni una toma de su cara»: la pista de cámara, vacía
  M.tl.fromTo("#vac", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }, B.ni - 0.05);
  M.tl.fromTo("#vac svg", { scale: 0.5, rotation: -12 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.5)", immediateRender: false }, B.toma);
  M.tl.fromTo("#tl", { y: 0 }, { y: -10, duration: DUR, ease: "sine.inOut", immediateRender: false }, 0.5);
});
"""
E.s(B.cada - 0.15, "bank:whoosh_1", -30)
for k in range(6):
    E.s(B.pantalla - 0.05 + k * 0.06, "bank:tick_%d" % (k % 5 + 1), -28)
    E.s(B.justo + k * ((B.dijo - B.justo + 0.2) / 6) + 0.08, "ui:minimal/snap", -28)
for k in range(5):
    E.s(B.cortes + k * 0.08, "bank:cut_hit_%d" % (k + 1), -30)
E.s(B.ni - 0.05, "ui:minimal/info", -26)
generar(E, cuerpo, js, CSS, beats=B)
