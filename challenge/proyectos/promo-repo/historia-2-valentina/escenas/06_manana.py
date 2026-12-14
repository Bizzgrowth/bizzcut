# 06 · A la mañana siguiente la clase está editada: pantallas reales, cortes en los silencios, ella en el recuadro.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("06_manana")
B = Beats(manana=E.w("mañana"), clase=E.w("clase"), editada=E.w("editada."), pantallas=E.w("Pantallas"), cortes=E.w("cortes"),
          silencios=E.w("silencios"), ella=E.w("ella"), recuadro=E.w("recuadro"), esquina=E.w("esquina."), sin1=E.w("Sin zooms"),
          zooms=E.w("zooms"), sin2=E.w("Sin contraseñas"), claves=E.w("contraseñas"), vista=E.w("vista.", fin=True))

# ---- cuarto de mañana, sin Valentina (se fue a dormir)
tazas = (taza("a-t1", 796, 1136, "#fff1d8") + taza("a-t2", 878, 1126, C["teal"], .88) + taza("a-t3", 292, 1150, C["terracota"]))
silla = ('<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">'
         '<path d="M420 760 Q540 730 660 760 L672 1000 L408 1000 Z" fill="#2f8f8a"/><path d="M432 780 Q540 756 648 780" stroke="#3aa39d" stroke-width="10" fill="none" stroke-linecap="round"/></svg>')
CUARTO = cuarto("a", "", dia=0.0)

# ---- el editor con la clase lista
TERM = terminal("pt", usuario="valen", host="MacBook-Air", carpeta="~/mi-curso", fs=15, ultimo_acceso=None)
FORM = formulario_web("pl", "Ingresa a tu panel", [("usuario", "Usuario", "", "profe.valen"), ("clave", "Contraseña", "", "••••••••••")],
                      "Entrar", subtitulo="Mi Curso · plataforma de clases", acento="47, 143, 138")
PAGB = f'<div style="position:absolute;inset:0;background:#f3f7f6;display:flex;justify-content:center;padding-top:30px">{FORM}</div>'
NAVB = navegador("pn", "mi-curso.app/ingresar", PAGB, pestanas=[("Ingresar · Mi Curso", favicon_letra("M", "#e0663f"))], perfil="V", color_perfil="#2f8f8a")
RECUADRO = (f'<div id="rq" class="rq"><div class="rq-bg"></div><div style="position:absolute;left:14px;top:8px;width:150px">{valentina("qv", 150, boca="sonrisa")}</div></div>')
REC = (f'<div class="estatico" id="rc2" style="position:absolute;left:0;top:0;width:768px;height:432px;transform:scale(.78125);transform-origin:0 0;overflow:hidden;background:#fff">'
       f'<div id="zw2" style="position:absolute;left:0;top:0;width:768px;height:432px;transform-origin:0 0">'
       f'<div id="vA" style="position:absolute;inset:0">{TERM}</div><div id="vB" style="position:absolute;inset:0;opacity:0">{NAVB}</div></div>{RECUADRO}</div>')

def ola(n, sem, alto=26):
    return "".join(f'<i style="height:{max(2, alto * abs(math.sin(k * 0.71 + sem) * math.sin(k * 0.23 + sem * 2))):.0f}px"></i>' for k in range(n))
# tomas separadas por silencios (huecos rayados) que se cierran
SEGS = [(60, 190), (230, 380), (430, 540), (580, 720), (770, 900)]
segs, huecos, x = "", "", 60
for k, (a, b) in enumerate(SEGS):
    segs += (f'<div class="seg" id="sg{k}" style="left:{a}px;width:{b - a - 2}px"><div class="sv" style="background:#2f8f8a"><span>{"clase-08" if k == 0 else ""}</span></div>'
             f'<div class="sa">{ola(int((b - a) / 4), k + 1.0)}</div></div>')
    if k + 1 < len(SEGS):
        huecos += f'<div class="hq" id="hq{k}" style="left:{b}px;width:{SEGS[k + 1][0] - b - 2}px"></div>'
LISTA = [("l0", "Pantallas reales"), ("l1", "Cortes en silencios"), ("l2", "Cámara en la esquina"), ("l3", "Zooms automáticos"), ("l4", "Contraseñas ocultas")]
lista = "".join(f'<div class="ck" id="{i}"><i class="ck-o"><svg width="14" height="14" viewBox="0 0 14 14"><path d="M3 7.5l2.6 2.6L11 4.6" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>{t}</span></div>' for i, t in LISTA)
ED = f'''{FONDO_MAC}{barra_mac("Editor", ("Archivo", "Edición", "Marcador", "Clip", "Ver", "Ventana", "Ayuda"), hora="8:02", oscuro=True)}
<div class="ed" id="ed2">
 <div class="ed-tb">{LIGHTS}<span class="ed-tt">clase-08 — Editor</span><span class="ed-ok" id="ed-ok">✓ Lista</span><span class="ed-exp" id="ed-exp">Exportar<i id="ed-bar"></i></span></div>
 <div class="ed-prev" id="ed-prev2">{REC}</div>
 <div class="ed-insp"><div class="ed-h">Edición automática</div>{lista}</div>
 <div class="ed-tl" id="ed-tl2">
  <div class="ed-tools"><span class="tool on"><svg width="12" height="14" viewBox="0 0 17 25"><path d="M1.5 1.5v19.2l4.6-4.4 3 6.8 3.1-1.3-3-6.7h6.3z" fill="#d8d6de"/></svg></span>
   <span class="tc">00:07:04:00</span><span class="tc2">clase-08 · 1080p · 30 fps</span></div>
  <div class="ed-ruler">{"".join(f'<span style="left:{60 + k * 80}px">{k // 2}:{"30" if k % 2 else "00"}</span>' for k in range(11))}</div>
  <div class="ed-kfrow"></div>
  <div class="ed-tracks" id="trk">{huecos}{segs}</div>
  <div class="ed-ph" id="ed-ph2"><i></i></div>
 </div>
</div>'''
CSS = CSS_EDITOR + """
.ed-ok { position:relative; margin-left:auto; margin-right:8px; font-size:11.5px; font-weight:700; color:#3fc56b; opacity:0; }
.ed-exp { margin-left:0 !important; overflow:hidden; }
.ed-exp i { position:absolute; left:0; bottom:0; height:3px; width:100%; background:#3fc56b; transform-origin:0 50%; transform:scaleX(0); }
.hq { position:absolute; top:0; height:76px; border-radius:4px; background:repeating-linear-gradient(135deg, rgba(255,90,90,.28) 0 6px, rgba(255,90,90,.08) 6px 12px);
  box-shadow:inset 0 0 0 1px rgba(255,90,90,.5); }
.ck { display:flex; align-items:center; gap:10px; height:44px; border-bottom:1px solid #2e2d35; font-size:15px; font-weight:600; color:#8d8b96; }
.ck-o { width:24px; height:24px; border-radius:50%; background:#3d3c45; display:grid; place-items:center; flex:none; }
.ck-o svg { opacity:0; }
.rq { position:absolute; right:14px; bottom:14px; width:178px; height:150px; border-radius:16px; overflow:hidden; box-shadow:0 0 0 3px #fff, 0 8px 22px rgba(0,0,0,.35); z-index:20; }
.rq-bg { position:absolute; inset:0; background:radial-gradient(90% 80% at 30% 30%, #f6d3b0, #e9a77e); }
.estatico .tw .c { display:inline !important; }
.estatico .wf-ph { display:none; }
"""
lap = laptop_frente("n", ED, fondo_noche=False)
cuerpo = (f'<div id="vc" style="position:absolute;inset:0">{CUARTO}<div style="position:absolute;inset:0">{tazas}</div></div>'
          f'<div id="vl" style="position:absolute;inset:0;opacity:0">{lap}</div>')

js = r"""
Escena((M) => {
  const S = "#n-scr";
  const P = { prev: H_.LP("#ed-prev2", S, 0.5, 0.5), tl: H_.LP("#ed-tl2", S, 0.42, 0.5), insp: H_.LP(".ed-insp", S, 0.5, 0.45), rq: H_.LP("#rq", S, 0.5, 0.5), clave: H_.LP("#pl-clave", "#rc2", 0.5, 0.5) };
  const T = M.terminal("pt-tm", { inicio: 0 });
  // ---------- amanece ----------
  H_.setCuarto(M, "a", { s: 1.12, y: 40 });
  H_.camCuarto(M, "a", 0, 2.2, { s: 1.0, y: 0 }, "power2.out");
  M.tl.fromTo("#a-dia", { opacity: 0 }, { opacity: 1, duration: 1.3, ease: "power1.inOut" }, 0.05);
  M.tl.fromTo("#a-sol", { y: 140 }, { y: -40, duration: 2.0, ease: "power2.out" }, 0.0);
  M.tl.fromTo("#a-rayos", { opacity: 0 }, { opacity: 1, duration: 1.4, ease: "power1.inOut" }, 0.4);
  M.tl.to(["#a-lamp", "#a-pool2", "#a-noche", "#a-scrglow"], { opacity: 0, duration: 1.0 }, 0.1);
  H_.reloj(M, "a-rel", 0, 1.6, 3.3, 8.0, "power2.inOut");
  // ---------- a la laptop ----------
  const tX = B.clase - 0.45;
  H_.camCuarto(M, "a", tX - 0.1, 0.5, { s: 1.9, y: -120 }, "power2.in");
  M.tl.to("#vc", { opacity: 0, duration: 0.25 }, tX + 0.1);
  M.tl.fromTo("#vl", { opacity: 0, scale: 1.12 }, { opacity: 1, scale: 1, transformOrigin: "540px 560px", duration: 0.5, ease: "power3.out" }, tX + 0.05);
  M.tl.fromTo("#ed-bar", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power2.inOut" }, tX + 0.2);
  M.tl.fromTo("#ed-ok", { opacity: 0, x: 10 }, { opacity: 1, x: 0, duration: 0.3, ease: "back.out(2)" }, B.editada);
  M.tl.set("#ed-ph2", { x: 70 }, 0);
  M.tl.to("#ed-ph2", { x: 840, duration: DUR - tX, ease: "none" }, tX);
  // la grabación ya editada se reproduce: terminal real con zoom automático suave
  H_.respira(M, "qv", DUR); H_.parpadeos(M, "qv", 0.5, DUR);
  H_.habla(M, "qv", B.clase, B.esquina + 0.3, "sonrisa");
  T.ejecutar("npm run dev", ["", "> mi-curso@1.0.0 dev", "> vite", "", { texto: "  VITE v5.4.2  ready in 412 ms", cls: "ok", pausa: 0.3 }, "",
    { texto: "  ➜  Local:   http://localhost:5173/", cls: "acc" }], B.clase, { velocidad: 0.06, resaltar: -3 });
  const zoom2 = (t, d, s, px, py) => {
    let x = 384 - px * s, y = 216 - py * s;
    x = Math.min(0, Math.max(768 - 768 * s, x)); y = Math.min(0, Math.max(432 - 432 * s, y));
    M.tl.to("#zw2", { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
  };
  // ---------- pantallas reales ----------
  H_.zoomPantalla(M, "n", 0, 0.01, 1.0, 480, 270);
  H_.zoomPantalla(M, "n", B.pantallas - 0.3, 0.8, 1.42, P.prev.x + 20, P.prev.y);
  zoom2(B.pantallas + 0.3, 1.2, 1.55, 240, 110);
  M.tl.set("#l0 .ck-o", { backgroundColor: "#2fb26a" }, B.pantallas); M.tl.set("#l0 .ck-o svg", { opacity: 1 }, B.pantallas); M.tl.set("#l0", { color: "#fff" }, B.pantallas);
  // ---------- cortes limpios en los silencios ----------
  H_.zoomPantalla(M, "n", B.cortes - 0.3, 0.7, 1.75, P.tl.x, P.tl.y + 10);
  const cierre = B.silencios + 0.1;
  const huecos = [[190, 230], [380, 430], [540, 580], [720, 770]];
  let corr = 0;
  [1, 2, 3, 4].forEach((k) => {
    corr += huecos[k - 1][1] - huecos[k - 1][0];
    M.tl.to(`#sg${k}`, { x: -corr, duration: 0.45, ease: "power3.inOut" }, cierre + (k - 1) * 0.08);
  });
  huecos.forEach((h, k) => {
    M.tl.fromTo(`#hq${k}`, { opacity: 1 }, { opacity: 0, scaleX: 0.2, transformOrigin: "50% 50%", duration: 0.3, ease: "power2.in", immediateRender: false }, cierre - 0.15 + k * 0.08);
  });
  M.tl.set("#l1 .ck-o", { backgroundColor: "#2fb26a" }, B.cortes); M.tl.set("#l1 .ck-o svg", { opacity: 1 }, B.cortes); M.tl.set("#l1", { color: "#fff" }, B.cortes);
  // ---------- ella en un recuadro en la esquina ----------
  H_.zoomPantalla(M, "n", B.ella - 0.4, 0.7, 1.42, P.prev.x + 20, P.prev.y);
  zoom2(B.ella - 0.4, 0.01, 1.55, 240, 110);
  M.tl.fromTo("#rq", { boxShadow: "0 0 0 3px #fff, 0 8px 22px rgba(0,0,0,.35)" }, { boxShadow: "0 0 0 7px #f2b544, 0 8px 30px rgba(242,181,68,.7)", duration: 0.25, immediateRender: false }, B.recuadro);
  M.tl.fromTo("#rq", { scale: 1 }, { scale: 1.12, transformOrigin: "100% 100%", duration: 0.25, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.recuadro);
  M.tl.to("#rq", { boxShadow: "0 0 0 3px #fff, 0 8px 22px rgba(0,0,0,.35)", duration: 0.4 }, B.esquina + 0.3);
  M.tl.set("#l2 .ck-o", { backgroundColor: "#2fb26a" }, B.recuadro); M.tl.set("#l2 .ck-o svg", { opacity: 1 }, B.recuadro); M.tl.set("#l2", { color: "#fff" }, B.recuadro);
  // ---------- sin zooms a mano · sin contraseñas a la vista ----------
  H_.zoomPantalla(M, "n", B.sin1 - 0.45, 0.8, 1.3, 515, 230);
  M.tl.to("#vA", { opacity: 0, duration: 0.25 }, B.sin1 - 0.3);
  M.tl.to("#vB", { opacity: 1, duration: 0.25 }, B.sin1 - 0.3);
  zoom2(B.sin1 - 0.3, 0.01, 1, 384, 216);
  zoom2(B.zooms + 0.1, 1.3, 1.15, P.clave.x, P.clave.y - 20);
  [["l3", B.zooms], ["l4", B.claves]].forEach(([id, t]) => {
    M.tl.set(`#${id} .ck-o`, { backgroundColor: "#2fb26a" }, t); M.tl.set(`#${id} .ck-o svg`, { opacity: 1 }, t); M.tl.set(`#${id}`, { color: "#fff" }, t);
    M.tl.fromTo(`#${id} .ck-o`, { scale: 0.6 }, { scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }, t);
  });
  M.tl.fromTo("#pl-clave", { boxShadow: "inset 0 0 0 1px #d6d3df" }, { boxShadow: "inset 0 0 0 2px #2f8f8a, 0 0 0 4px rgba(47,143,138,.25)", duration: 0.25, immediateRender: false }, B.claves);
});
"""
E.s(0.1, "bank:swell_2", -28)
E.s(0.6, "bank:chime_4", -30)
E.s(B.clase - 0.5, "bank:whoosh_3", -26)
E.s(B.editada, "ui:soft/complete", -21)
E.s(B.cortes - 0.3, "bank:whip_3", -30)
for k in range(4):
    E.s(B.silencios + 0.1 + k * 0.08, "bank:cut_hit_%d" % (k + 2), -27)
E.s(B.recuadro, "ui:soft/snap", -21)
E.s(B.zooms, "ui:soft/check", -22)
E.s(B.claves, "ui:soft/lock", -22)
generar(E, cuerpo, js, CSS, beats=B)
