# 01 · Gancho: «Valentina tardaba seis horas en editar siete minutos de clase.» Noche, el reloj gira seis horas.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("01_gancho")
B = Beats(seis=E.w("seis horas"), siete=E.w("siete minutos"), clase=E.w("clase"))
tag = (f'<div id="g-tag" style="position:absolute;left:96px;top:930px;display:flex;align-items:center;gap:14px;padding:14px 24px 14px 18px;'
       f'background:#fff6e8;border-radius:22px;box-shadow:0 12px 30px rgba(10,5,25,.35);font:800 40px Jakarta;color:#2a1f33;opacity:0">'
       f'<span style="width:46px;height:46px;border-radius:50%;background:{C["terracota"]};display:grid;place-items:center">'
       f'<svg width="20" height="22" viewBox="0 0 20 22"><path d="M3 2l15 9-15 9z" fill="#fff6e8"/></svg></span>7:04 min</div>')
cuerpo = cuarto("g", valentina("gv", 500, boca="cansada", ojos="cansados")) + f'<div style="position:absolute;inset:0">{taza("g-t1", 836, 1136, "#fff1d8")}</div>' + tag
js = r"""
Escena((M) => {
  H_.setCuarto(M, "g", { s: 1.22, x: 0, y: 40 });
  H_.camCuarto(M, "g", 0, B.seis + 1.4, { s: 1.0, x: 0, y: 0 }, "power2.inOut");
  H_.respira(M, "gv", DUR);
  H_.parpadeos(M, "gv", 0.9, DUR);
  M.tl.set("#gv-glow", { opacity: 0.9 }, 0);
  H_.vapor(M, "g-t1", DUR);
  // el reloj corre seis horas: de las 9 de la noche a las 3
  H_.relojFijo(M, "g-rel", 9);
  H_.reloj(M, "g-rel", B.seis - 0.1, 1.7, 9, 15, "power2.inOut");
  M.tl.fromTo("#g-rel", { scale: 1 }, { scale: 1.06, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 1, ease: "power2.out" }, B.seis - 0.1);
  // siete minutos: la etiqueta del video
  M.tl.fromTo("#g-tag", { opacity: 0, y: 24, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, B.siete - 0.05);
  M.tl.to("#g-tag", { y: -6, duration: 1.2, ease: "sine.inOut" }, B.siete + 0.45);
  // la cabeza baja un poco: cansancio
  M.tl.to("#gv-cabp", { rotation: -4, y: 6, svgOrigin: "200 300", duration: 1.2, ease: "power2.inOut" }, B.clase - 0.4);
});
"""
E.s(B.seis - 0.05, "bank:whoosh_1", -24)
for k in range(9):   # tic-tac acelerado mientras gira
    E.s(B.seis + 0.05 + 1.5 * (1 - (1 - k / 9) ** 1.6), f"bank:tick_{1 + k % 5}", -26 + k * 0.3)
E.s(B.siete, "ui:soft/select", -22)
generar(E, cuerpo, js, beats=B)
