# 03 · La madrugada: el reloj no perdona, el tercer café, las tres de la mañana.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("03_madrugada")
B = Beats(reloj=E.w("reloj"), perdonaba=E.w("perdonaba"), tercer=E.w("Tercer"), cafe=E.w("café"), tres=E.w("tres"), manana=E.w("mañana"))
tazas = (taza("m-t1", 796, 1136, "#fff1d8") + taza("m-t2", 878, 1126, C["teal"], .88) + taza("m-t3", 292, 1150, C["terracota"]))
cuerpo = cuarto("m", valentina("mv", 500, boca="cansada", ojos="cansados", brazo=True)) + f'<div id="m-tz" style="position:absolute;inset:0">{tazas}</div>'
js = r"""
Escena((M) => {
  H_.setCuarto(M, "m", { s: 1.0 });
  H_.camCuarto(M, "m", 0.1, DUR - 0.1, { s: 1.16, x: 0, y: 70 }, "power1.inOut");
  M.tl.fromTo("#m-tz", { scale: 1 }, { scale: 1.16, x: 0, y: 70, transformOrigin: "540px 800px", duration: DUR - 0.1, ease: "power1.inOut" }, 0.1);
  H_.respira(M, "mv", DUR);
  H_.parpadeos(M, "mv", 0.6, B.tres - 0.3);
  M.tl.set("#mv-glow", { opacity: 0.9 }, 0);
  M.tl.set("#mv-cabp", { rotation: -9, x: -6, y: 10, svgOrigin: "200 300" }, 0);
  ["m-t1", "m-t2", "m-t3"].forEach((t) => H_.vapor(M, t, DUR));
  // el reloj no perdona: de la 1:47 a las 2:58 y aterriza en las 3:00
  H_.relojFijo(M, "m-rel", 1.78);
  H_.reloj(M, "m-rel", B.reloj - 0.1, 1.6, 1.78, 2.6, "power2.inOut");
  H_.reloj(M, "m-rel", B.tres - 0.25, 0.45, 2.6, 3.0, "back.out(1.6)");
  M.tl.fromTo("#m-rel", { scale: 1 }, { scale: 1.07, transformOrigin: "50% 50%", duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.tres + 0.15);
  // tercer café: la taza cae y se apoya
  M.tl.fromTo("#m-t3", { y: -260, opacity: 0 }, { y: 0, opacity: 1, duration: 0.42, ease: "power2.in" }, B.tercer - 0.2);
  M.tl.to("#m-t3", { scaleY: 0.86, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.08, yoyo: true, repeat: 1 }, B.tercer + 0.22);
  // las tres: bostezo
  H_.boca(M, "mv", "bostezo", B.tres + 0.1);
  M.tl.to("#mv-par .lid", { scaleY: 0.85, transformOrigin: "50% 0%", duration: 0.25 }, B.tres + 0.1);
  M.tl.to("#mv-cabp", { rotation: -4, y: 0, svgOrigin: "200 300", duration: 0.5, ease: "power2.out" }, B.tres + 0.05);
  H_.boca(M, "mv", "cansada", B.manana + 0.55);
  M.tl.to("#mv-par .lid", { scaleY: 0.55, transformOrigin: "50% 0%", duration: 0.2 }, B.manana + 0.55);
});
"""
for k in range(7):
    E.s(B.reloj - 0.05 + k * 0.22, f"bank:tick_{1 + k % 5}", -27)
E.s(B.tercer + 0.22, "ui:soft/drop", -19)
E.s(B.tres + 0.2, "bank:mallet_1", -24)
generar(E, cuerpo, js, beats=B)
