# 01 · Gancho: «A Sebastián le dieron un fin de semana para hacer un tutorial… y no sabe ni grabar su pantalla.»
# Oficina al atardecer. El calendario pasa el fin de semana de golpe; un buscador delata que no sabe grabar su pantalla.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("01_gancho")
B = Beats(seb=E.w("Sebastián"), fin=E.w("fin de semana"), semana=E.w("semana"), tutorial=E.w("tutorial…"),
          ysabe=E.w("y no sabe"), ni=E.w("ni grabar"), grabar=E.w("grabar"), pantalla=E.w("pantalla."), pantallaf=E.w("pantalla.", fin=True))

BUSCA = (f'<div class="busca" id="bq"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#5b6b7a" stroke-width="2.4" stroke-linecap="round">'
         f'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
         f'<span class="bq-t"><span class="tw" id="bq-tx">cómo grabar mi pantalla</span><i class="bq-car" id="bq-car"></i></span></div>')
TAG = (f'<div class="chip" id="tag" style="left:250px;top:268px"><span class="tg-dot"></span>Tutorial para el <b style="color:{C["coral"]};margin-left:-4px">lunes</b></div>')
cuerpo = escena_oficina("of", "tarde", seb_boca="sonrisa") + TAG + BUSCA
CSS = f"""
.busca {{ position:absolute; left:220px; top:262px; width:680px; height:104px; border-radius:52px; background:#fff; display:flex; align-items:center; gap:14px;
  padding:0 26px; box-shadow:0 18px 44px rgba(10,26,38,.30), 0 0 0 2px rgba(19,41,61,.06); opacity:0; font:600 38px var(--ui); color:#13293d; }}
.bq-t {{ display:flex; align-items:center; white-space:pre; }}
.bq-car {{ display:inline-block; width:3px; height:44px; background:#13293d; margin-left:3px; opacity:0; }}
.tg-dot {{ width:22px; height:22px; border-radius:50%; background:{C["coral"]}; box-shadow:0 0 0 6px rgba(242,103,75,.22); }}
#tag {{ opacity:0; }}
"""

js = r"""
Escena((M) => {
  // cámara: un empuje suave hacia su cara, toda la escena junta
  H_.camSet(M, "of", 1, 0, 0);
  H_.cam(M, "of", 0, DUR, 1.05, 0, 30, "sine.inOut");
  H_.relojFijo(M, "of-rj", 5.95);
  H_.vapor(M, "of-taza", DUR);
  H_.respira(M, "of-seb", DUR);
  H_.parpadeos(M, "of-seb", 0.8, B.ni - 0.3);
  M.tl.set("#of-seb-glow", { opacity: 0.55 }, 0);
  M.tl.set("#of-lap-glow", { opacity: 0.6 }, 0);
  // «fin de semana»: el calendario pasa VIE → SÁB → DOM → LUN
  [0, 1, 2].forEach((k) => {
    const t = B.fin + k * 0.24;
    M.tl.to(`#of-cal-h${k}`, { rotationX: -80, y: -10, opacity: 0, transformPerspective: 900, duration: 0.2, ease: "power2.in" }, t);
  });
  H_.cejas(M, "of-seb", "arriba", B.fin + 0.1);
  H_.boca(M, "of-seb", "o", B.semana + 0.15);
  // «tutorial…»: la etiqueta de la tarea
  M.tl.fromTo("#tag", { opacity: 0, y: 24, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }, B.tutorial - 0.05);
  M.tl.to("#tag", { opacity: 0, y: -16, duration: 0.25, ease: "power2.in" }, B.ysabe - 0.1);
  // «y no sabe ni grabar su pantalla»: el buscador lo delata
  M.tl.fromTo("#bq", { opacity: 0, y: 30, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "power3.out", immediateRender: false }, B.ysabe - 0.05);
  M.parpadeo("#bq-car", B.ysabe + 0.1, null, 1);
  M.type("#bq-tx", B.ni, 0.038, { cursor: false });
  H_.boca(M, "of-seb", "mueca", B.grabar);
  H_.cejas(M, "of-seb", "preocupadas", B.grabar);
  H_.sudor(M, "of-seb", B.pantalla - 0.1, 2.0);
  M.tl.fromTo("#of-sebw", { x: 0 }, { x: -5, duration: 0.06, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, B.pantalla);
});
"""
E.s(B.fin, "bank:paper_1", -24)
E.s(B.fin + 0.24, "bank:paper_2", -25)
E.s(B.fin + 0.48, "bank:paper_3", -24)
E.s(B.tutorial - 0.05, "ui:minimal/notification", -24)
E.s(B.ysabe - 0.05, "ui:minimal/open", -25)
E.s(B.ni, "cc0:typing_bed", -27, dur=0.9)
E.s(B.pantalla, "ui:minimal/error", -26)
generar(E, cuerpo, js, CSS, beats=B)
