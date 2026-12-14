# 05 · «Así que, camino a casa, en el bus, hace lo único que sí sabe hacer: hablar. Saca el celular y graba notas de voz,
#      como si se lo explicara a un amigo.» Bus al atardecer: la ciudad pasa por la ventana; el bus (ventana, asiento,
#      tubo, Sebastián y su mochila) se mece como UN bloque.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("05_bus")
B = Beats(casa=E.w("casa,"), bus=E.w("bus,"), unico=E.w("único"), hablar=E.w("hablar."), saca=E.w("Saca"), celular=E.w("celular"),
          graba=E.w("graba"), notas=E.w("notas"), voz=E.w("voz,"), como=E.w("como si"), amigo=E.w("amigo."), amigof=E.w("amigo.", fin=True))

SEB = f'<div id="sebw" style="position:absolute;left:240px;top:330px;width:600px">{sebastian("bs", 600, boca="neutra", brazo="cel", ojos="cansados")}</div>'
PIERNAS = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs><linearGradient id="jn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a5f8f"/><stop offset="1" stop-color="#2a4670"/></linearGradient></defs>
 <rect x="230" y="1480" width="620" height="130" rx="40" fill="#24539a"/><rect x="230" y="1480" width="620" height="24" rx="12" fill="#5b8fd6" opacity=".6"/>
 <path d="M330 1500 L520 1500 L516 1960 L350 1960 Z" fill="url(#jn)"/><path d="M560 1500 L750 1500 L730 1960 L564 1960 Z" fill="url(#jn)"/>
 <path d="M440 1520 L438 1960 M650 1520 L646 1960" stroke="#22406a" stroke-width="4" opacity=".6"/>
 <path d="M340 1600 Q430 1630 515 1600 M565 1600 Q650 1630 745 1600" stroke="#2a4670" stroke-width="5" fill="none" opacity=".5"/>
</svg>'''
burb = "".join(
    f'<div class="vn" id="vn{k}" style="left:{x}px;top:{y}px"><span class="vn-pl"><svg width="22" height="24" viewBox="0 0 16 18"><path d="M2 1l13 8-13 8z" fill="#fff"/></svg></span>'
    f'<span class="vn-w">{onda(22, 1.3 + k, 34, color="#0f978f", ancho_barra=4, gap=3)}</span><span class="vn-t">{d}</span></div>'
    for k, (x, y, d) in enumerate([(80, 300, "0:41"), (440, 276, "0:38"), (110, 430, "0:52")]))
cuerpo = bus("b", persona=SEB + mochila(540, 1150, 640) + PIERNAS) + burb
CSS = """
.vn { position:absolute; display:flex; align-items:center; gap:12px; padding:14px 20px 14px 14px; border-radius:40px; background:#fff7ec;
  box-shadow:0 14px 34px rgba(5,15,30,.35); opacity:0; }
.vn-pl { width:48px; height:48px; border-radius:50%; background:#0f978f; display:grid; place-items:center; padding-left:4px; box-sizing:border-box; }
.vn-w { display:flex; align-items:center; height:40px; }
.vn-t { font:800 28px Jakarta; color:#13293d; margin-left:6px; }
.tira { will-change: transform; }
"""

js = r"""
Escena((M) => {
  // la ciudad pasa (cada plano a su velocidad, en bucle sin cortes)
  const pasa = (sel, periodo, dur) => M.tl.fromTo(sel, { x: 0 }, { x: -periodo, duration: dur, ease: "none", repeat: Math.ceil(DUR / dur) }, 0);
  pasa("#b-f0", 1600, 40); pasa("#b-f1", 1400, 9); pasa("#b-f2", 1200, 3.4);
  // el bus se mece: todo el interior junto (ventana, asiento, tubo, él, mochila)
  const mece = [];
  for (let t = 0, k = 0; t < DUR; k++) { const d = 0.5 + 0.35 * Math.abs(Math.sin(k * 1.7)); mece.push({ y: (k % 2 ? -1 : 1) * (2 + 2.5 * Math.abs(Math.sin(k * 2.3))), rotation: (k % 2 ? 1 : -1) * 0.12, duration: d, ease: "sine.inOut" }); t += d; }
  M.tl.to("#b-sala", { keyframes: mece, transformOrigin: "540px 1500px" }, 0);
  // cámara: empuje suave de toda la escena
  H_.camSet(M, "b", 1, 0, 0);
  H_.cam(M, "b", 0, DUR, 1.05, 0, 40, "sine.inOut");
  H_.respira(M, "bs", DUR);
  H_.parpadeos(M, "bs", 0.7, B.hablar - 0.2);
  H_.parpadeos(M, "bs", B.hablar + 1.6, DUR, [], 0);
  // el brazo con el celular empieza abajo (detrás de la mochila)
  M.tl.set("#bs-brazo", { y: 420 }, 0);
  H_.cejas(M, "bs", "preocupadas", 0);
  // «hablar.»: se le prende el foco
  M.tl.to("#bs-par .lid", { scaleY: 0, transformOrigin: "50% 0%", duration: 0.15 }, B.hablar - 0.1);
  H_.cejas(M, "bs", "arriba", B.hablar);
  H_.boca(M, "bs", "ladeada", B.hablar + 0.1);
  // «Saca el celular»: sube el brazo con el celular frente a la boca
  M.tl.to("#bs-brazo", { y: 0, duration: 0.55, ease: "power3.out" }, B.saca);
  H_.cejas(M, "bs", "normal", B.celular);
  // «graba notas de voz…»: habla y salen burbujas de nota de voz
  H_.habla(M, "bs", B.graba, B.amigof, "sonrisa");
  [B.notas, B.voz + 0.2, B.como + 0.5].forEach((t, k) => {
    M.tl.fromTo(`#vn${k}`, { opacity: 0, scale: 0.4, x: 120 - k * 60, y: 260 }, { opacity: 1, scale: 1, x: 0, y: 0, duration: 0.5, ease: "back.out(1.5)", transformOrigin: "80% 100%", immediateRender: false }, t - 0.05);
    M.tl.to(`#vn${k}`, { y: -26, duration: 1.6, ease: "sine.inOut" }, t + 0.45);
  });
  M.tl.to(".vn", { opacity: 0, y: "-=20", duration: 0.3, stagger: 0.06, ease: "power2.in" }, DUR - 0.45);
  M.tl.to("#bs-cabp", { rotation: -5, svgOrigin: "200 300", duration: 0.5, ease: "sine.inOut" }, B.como);
});
"""
E.s(B.hablar - 0.05, "ui:minimal/toggle-on", -24)
E.s(B.saca, "bank:swish_2", -28)
for k, t in enumerate([B.notas, B.voz + 0.2, B.como + 0.5]):
    E.s(t - 0.05, "bank:bubble_%d" % (k + 1), -24)
generar(E, cuerpo, js, CSS, beats=B)
