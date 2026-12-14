# 10 · «Su jefa lo vio dos veces. —¿Quién te editó esto? —Nadie. Solo hablé.» Lunes en la mañana.
# Dos planos: B plano medio de la jefa con su tablet → corte → A general de la oficina (Sebastián responde).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("10_jefa")
B = Beats(jefa=E.w("Su jefa"), vio=E.w("vio"), dos=E.w("dos veces."), veces=E.w("veces."), quien=E.w("¿Quién"), quienf=E.w("esto?", fin=True),
          nadie=E.w("Nadie."), nadief=E.w("Nadie.", fin=True), solo=E.w("Solo"), hable=E.w("hablé."), hablef=E.w("hablé.", fin=True))
B.update(c1=round((B.quienf + B.nadie) / 2 * FPS) / FPS)

JEFA_B = f'<div id="jbw" style="position:absolute;left:170px;top:270px;width:760px">{jefa("pj-jefa", 760, boca="neutra", tablet=True)}</div>'
REPLAY = (f'<div class="chip" id="rep" style="left:60px;top:264px"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{C["turq"]}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">'
          f'<path d="M3 12a9 9 0 109-9 9.5 9.5 0 00-6.7 2.8L3 8"/><path d="M3 3v5h5"/></svg>Visto <b style="color:{C["turq"]}" id="rep-n">1</b><b style="color:{C["turq"]};display:none" id="rep-n2">2</b> veces</div>')
Bp = f'<div id="shB" style="position:absolute;inset:0">{plano_jefa("pj", JEFA_B, "manana")}{REPLAY}</div>'
VN = (f'<div class="vn10" id="vn10"><span class="vn-pl"><svg width="30" height="30" viewBox="0 0 24 24"><rect x="8" y="2" width="8" height="13" rx="4" fill="#fff"/>'
      f'<path d="M5 11a7 7 0 0014 0M12 18v4" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></span>'
      f'<span style="display:flex;align-items:center">{onda(18, 2.2, 40, color="#0f978f", ancho_barra=5, gap=3)}</span></div>')
A = f'<div id="shA" style="position:absolute;inset:0;opacity:0">{escena_oficina("of", "manana", seb_boca="sonrisa")}{VN}</div>'
cuerpo = Bp + A
CSS = """
#rep { opacity:0; }
.vn10 { position:absolute; left:600px; top:290px; display:flex; align-items:center; gap:14px; padding:14px 24px 14px 14px; border-radius:44px; background:#fff7ec;
  box-shadow:0 14px 34px rgba(10,26,38,.28); opacity:0; }
.vn10 .vn-pl { width:58px; height:58px; border-radius:50%; background:#0f978f; display:grid; place-items:center; }
"""

js = r"""
Escena((M) => {
  M.tl.set("#shB", { opacity: 0 }, B.c1); M.tl.set("#shA", { opacity: 1 }, B.c1);
  // ---------- B · la jefa con el tablet ----------
  M.tl.fromTo("#pj-mundo", { scale: 1.0 }, { scale: 1.04, duration: B.c1, ease: "sine.inOut" }, 0);
  H_.respira(M, "pj-jefa", DUR, 0.008);
  H_.parpadeos(M, "pj-jefa", 0.9, B.c1);
  M.tl.set(["#pj-jefa-ojos", "#pj-jefa-par"], { y: 8, x: -2 }, 0);
  M.tl.fromTo("#rep", { opacity: 0, y: 20, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, B.vio - 0.1);
  M.tl.set("#rep-n", { display: "none" }, B.dos);
  M.tl.set("#rep-n2", { display: "inline" }, B.dos);
  M.tl.fromTo("#rep svg", { rotation: 0 }, { rotation: -360, duration: 0.5, ease: "power2.inOut", immediateRender: false }, B.dos - 0.15);
  M.tl.to("#rep", { opacity: 0, y: -14, duration: 0.25, ease: "power2.in" }, B.quien - 0.25);
  H_.cejas(M, "pj-jefa", "arriba", B.dos);
  H_.boca(M, "pj-jefa", "o", B.veces);
  // «¿Quién te editó esto?»: baja el tablet y mira hacia él
  M.tl.to("#pj-jefa-tab", { y: 60, duration: 0.4, ease: "power2.inOut" }, B.quien - 0.3);
  M.tl.to(["#pj-jefa-ojos", "#pj-jefa-par"], { y: 0, x: -9, duration: 0.2, ease: "power2.out" }, B.quien - 0.2);
  M.tl.to("#jbw", { rotation: -2.5, transformOrigin: "50% 100%", duration: 0.4, ease: "power2.out" }, B.quien - 0.2);
  H_.habla(M, "pj-jefa", B.quien, B.quienf, "o");
  // ---------- A · Sebastián responde ----------
  H_.camSet(M, "of", 1.02, -10, 14);
  H_.cam(M, "of", B.c1, DUR - B.c1, 1.05, -16, 26, "sine.out");
  H_.relojFijo(M, "of-rj", 9.1);
  [0, 1, 2].forEach((k) => M.tl.set(`#of-cal-h${k}`, { opacity: 0 }, 0));   // el calendario ya dice LUN 16
  H_.vapor(M, "of-taza", DUR);
  H_.respira(M, "of-seb", DUR);
  H_.parpadeos(M, "of-seb", B.c1 + 0.9, DUR);
  M.tl.set("#of-seb-glow", { opacity: 0.4 }, 0);
  M.tl.set("#of-lap-glow", { opacity: 0.4 }, 0);
  M.tl.set(["#of-seb-ojos", "#of-seb-par"], { x: 9 }, 0);
  M.tl.set("#of-seb-cabp", { rotation: 4, svgOrigin: "200 300" }, 0);
  H_.cejas(M, "of-seb", "arriba", B.nadie);
  M.tl.to("#of-seb-torso", { y: -12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, B.nadie + 0.05);
  M.tl.to("#of-seb-cabp", { rotation: -6, svgOrigin: "200 300", duration: 0.3, ease: "power2.out" }, B.nadie);
  H_.habla(M, "of-seb", B.nadie, B.nadief, "ladeada");
  H_.habla(M, "of-seb", B.solo, B.hablef, "feliz");
  M.tl.fromTo("#vn10", { opacity: 0, scale: 0.5, x: -80, y: 60 }, { opacity: 1, scale: 1, x: 0, y: 0, duration: 0.45, ease: "back.out(1.7)", transformOrigin: "0% 100%", immediateRender: false }, B.hable - 0.1);
});
"""
E.s(B.vio - 0.1, "ui:minimal/play", -25)
E.s(B.dos - 0.15, "ui:minimal/redo", -26)
E.s(B.quien - 0.3, "bank:swish_1", -32)
E.s(B.hable - 0.1, "bank:bubble_3", -24)
generar(E, cuerpo, js, CSS, beats=B)
