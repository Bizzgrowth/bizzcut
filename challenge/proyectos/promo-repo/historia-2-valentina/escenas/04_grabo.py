# 04 · El giro: una noche graba solo su cara, explica como siempre y deja el video en una carpeta.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("04_grabo")
B = Beats(noche=E.w("Una noche"), distinto=E.w("distinto"), grabo=E.w("Grabó"), cara=E.w("cara"), explico=E.w("Explicó"),
          siempre=E.w("siempre", fin=True), dejo=E.w("dejó"), carpeta=E.w("carpeta"), fin_carpeta=E.w("carpeta", fin=True))

# ---- cuarto (ella se endereza: idea)
cuarto_html = cuarto("r", valentina("rv", 500, boca="neutra", ojos="abiertos"))

# ---- app de cámara: su cara en vivo, ilustrada
FEED = (f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#4a3a63,#3a2d50)"></div>'
        f'<div style="position:absolute;left:-80px;top:120px;width:520px;height:420px;background:radial-gradient(closest-side,rgba(255,190,110,.45),rgba(255,190,110,0))"></div>'
        f'<div style="position:absolute;left:560px;top:30px;width:110px;height:110px;border-radius:50%;background:#c8613f;opacity:.55;filter:blur(6px)"></div>'
        f'<div style="position:absolute;left:40px;top:60px;width:120px;height:170px;border-radius:10px;background:#2b2652;opacity:.6;filter:blur(5px)"></div>'
        f'<div id="cam-val" style="position:absolute;left:220px;top:58px;width:340px">{valentina("cv", 340, boca="sonrisa")}</div>')
CAMAPP = f'''{FONDO_MAC}{barra_mac("Cámara", ("Archivo", "Edición", "Ver", "Ventana", "Ayuda"), hora="3:12")}
<div class="capp" id="capp">
 <div class="capp-tb">{LIGHTS}<span class="capp-tt">Cámara</span></div>
 <div class="capp-feed" id="capp-feed">{FEED}
  <div class="capp-rec" id="capp-rec"><i id="capp-dot"></i><span id="capp-t">00:00</span></div>
 </div>
 <div class="capp-bar"><span class="capp-mode">Video</span><span class="capp-btn" id="capp-btn"><i id="capp-in"></i></span><span class="capp-mode dim">Foto</span></div>
</div>'''

# ---- Finder: el archivo va a la carpeta
THUMB = (f'<div class="mov"><div class="mov-img"><div style="position:absolute;inset:0;background:linear-gradient(180deg,#4a3a63,#3a2d50)"></div>'
         f'<div style="position:absolute;left:16px;top:6px;width:64px">{valentina("tv", 64, boca="sonrisa")}</div></div><b>MOV</b></div>')
CARP = f'<div class="carp" id="f-carp">{folder_svg(104, "#56a6f2")}</div>'
ITEMS = finder_iconos("fv", [("f-file", THUMB, "clase-08.mov"), ("f-dir", CARP, "para-editar"), ("f-d2", folder_svg(104, "#56a6f2"), "fotos"), ("f-d3", folder_svg(104, "#56a6f2"), "recursos")])
FINDER = (f'<div class="fwin" id="fwin">{finder("fd", "Clases", "Documentos", ITEMS)}</div>'
          f'<div id="f-ghost" class="ghost" style="width:110px">{THUMB}</div>')
PANT = f'<div id="p-cam">{CAMAPP}</div><div id="p-fin" style="position:absolute;inset:0;opacity:0">{FONDO_MAC}{barra_mac("Finder", hora="3:19")}{FINDER}</div><div id="cw" style="position:absolute;left:0;top:0;z-index:90">{CURSOR("fc")}</div>'
CSS = """
.capp { position:absolute; left:40px; top:40px; width:880px; height:484px; border-radius:12px; overflow:hidden; background:#1e1d22;
  box-shadow:0 0 0 .5px rgba(0,0,0,.6), 0 24px 60px rgba(0,0,0,.45); }
.capp-tb { height:30px; display:flex; align-items:center; padding:0 12px; background:#2a292f; position:relative; }
.capp-tt { position:absolute; left:0; right:0; text-align:center; font:600 12.5px var(--ui); color:#c9c7cf; }
.capp-feed { position:absolute; left:0; right:0; top:30px; height:394px; overflow:hidden; }
.capp-rec { position:absolute; left:16px; top:14px; display:flex; align-items:center; gap:8px; padding:5px 12px; border-radius:8px;
  background:rgba(0,0,0,.45); font:600 14px var(--mono); color:#fff; opacity:0; }
.capp-rec i { width:10px; height:10px; border-radius:50%; background:#ff3b30; }
.capp-bar { position:absolute; left:0; right:0; bottom:0; height:60px; display:flex; align-items:center; justify-content:center; gap:40px; font:600 12.5px var(--ui); color:#f2b544; }
.capp-mode.dim { color:#8d8b96; }
.capp-btn { width:44px; height:44px; border-radius:50%; box-shadow:0 0 0 3px #fff; display:grid; place-items:center; }
.capp-btn i { width:34px; height:34px; border-radius:50%; background:#ff3b30; }
.fwin { position:absolute; left:70px; top:56px; width:820px; height:440px; border-radius:12px; overflow:hidden; background:#fff;
  box-shadow:0 0 0 .5px rgba(0,0,0,.3), 0 24px 60px rgba(0,0,0,.35); }
.fwin .fd-item { width:150px; font-size:13.5px; }
.mov { width:110px; height:88px; position:relative; display:grid; place-items:center; }
.mov-img { position:relative; width:104px; height:72px; border-radius:6px; overflow:hidden; box-shadow:0 0 0 2px #fff, 0 2px 8px rgba(0,0,0,.3); }
.mov b { position:absolute; right:-2px; bottom:2px; font:800 10px var(--ui); color:#fff; background:#6b6b70; padding:1px 5px; border-radius:4px; }
.carp { display:grid; place-items:center; height:88px; }
"""
lap = laptop_frente("k", PANT, extra="")
cuerpo = f'<div id="vista-cuarto" style="position:absolute;inset:0">{cuarto_html}</div><div id="vista-lap" style="position:absolute;inset:0;opacity:0">{lap}</div>'

js = r"""
Escena((M) => {
  const S = "#k-scr";
  const P = { file: H_.LP("#f-file", S, 0.5, 0.35), dir: H_.LP("#f-dir", S, 0.5, 0.4), feed: H_.LP("#cam-val", S, 0.5, 0.35) };
  // ---------- en el cuarto: se endereza, tiene una idea ----------
  H_.setCuarto(M, "r", { s: 1.08, y: 30 });
  H_.camCuarto(M, "r", 0, 2.4, { s: 1.14, y: 60 }, "sine.inOut");
  H_.respira(M, "rv", DUR);
  M.tl.set("#rv-glow", { opacity: 0.9 }, 0);
  H_.relojFijo(M, "r-rel", 3.2);
  M.tl.fromTo("#rv-cabp", { rotation: -6, y: 14 }, { rotation: 0, y: 0, svgOrigin: "200 300", duration: 0.6, ease: "back.out(1.6)", immediateRender: false }, B.noche + 0.1);
  M.tl.set("#rv-cabp", { rotation: -6, y: 14, svgOrigin: "200 300" }, 0);
  M.tl.to(["#rv-cejaL", "#rv-cejaR"], { y: -7, duration: 0.25, ease: "back.out(2)" }, B.distinto - 0.1);
  H_.boca(M, "rv", "sonrisa", B.distinto);
  H_.parpadea(M, "rv", B.noche + 0.05); H_.parpadea(M, "rv", B.distinto + 0.5);
  // ---------- transición: la cámara entra a la laptop ----------
  const tX = B.grabo - 0.35;
  H_.camCuarto(M, "r", tX - 0.15, 0.5, { s: 1.9, y: -120 }, "power2.in");
  M.tl.to("#vista-cuarto", { opacity: 0, duration: 0.25 }, tX + 0.1);
  M.tl.fromTo("#vista-lap", { opacity: 0, scale: 1.12 }, { opacity: 1, scale: 1, transformOrigin: "540px 560px", duration: 0.5, ease: "power3.out" }, tX + 0.05);
  // ---------- graba solo su cara ----------
  H_.zoomPantalla(M, "k", 0, 0.01, 1.0, 480, 270);
  H_.zoomPantalla(M, "k", B.grabo, 0.9, 1.35, P.feed.x, P.feed.y + 20);
  H_.respira(M, "cv", DUR);
  H_.parpadeos(M, "cv", B.grabo + 0.5, B.dejo);
  M.tl.set("#capp-in", { borderRadius: "50%", scale: 1 }, 0);
  M.tl.to("#capp-in", { borderRadius: "6px", scale: 0.55, duration: 0.2, ease: "power2.out" }, B.grabo);
  M.tl.set("#capp-rec", { opacity: 1 }, B.grabo);
  for (let t = B.grabo, on = true; t < B.dejo; t += 0.5, on = !on) M.tl.set("#capp-dot", { opacity: on ? 1 : 0.25 }, t);
  // el contador corre (acelera durante «explicó como siempre»)
  const marcas = [];
  for (let k = 0; k <= 12; k++) marcas.push([B.grabo + k * 0.18, k]);
  for (let k = 1; k <= 14; k++) marcas.push([B.explico + k * 0.07, 12 + Math.round(Math.pow(k / 14, 1.6) * 410)]);
  marcas.forEach(([t, s]) => M.tl.set("#capp-t", { innerHTML: `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}` }, t));
  H_.habla(M, "cv", B.grabo + 0.25, B.cara + 0.5, "sonrisa");
  H_.habla(M, "cv", B.explico - 0.05, B.siempre + 0.1, "feliz");
  M.tl.to("#cv-cabp", { rotation: 5, svgOrigin: "200 300", duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 1 }, B.explico);
  // ---------- deja el video en una carpeta ----------
  const tF = B.dejo - 0.45;
  H_.zoomPantalla(M, "k", tF, 0.6, 1.25, (P.file.x + P.dir.x) / 2, P.file.y + 10);
  M.tl.to("#p-cam", { opacity: 0, duration: 0.25 }, tF);
  M.tl.fromTo("#p-fin", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, transformOrigin: "480px 270px", duration: 0.3, ease: "power3.out", immediateRender: false }, tF);
  M.curIn("fc", tF + 0.1, { x: P.file.x + 120, y: P.file.y + 90 });
  M.curTo("fc", tF + 0.15, P.file, 0.35);
  M.tl.set("#f-file", { className: "fd-item sel" }, B.dejo - 0.02);
  M.clic("fc", B.dejo - 0.02);
  M.arrastrar("#f-ghost", "fc", P.file, P.dir, B.dejo + 0.05, B.carpeta - B.dejo - 0.05, { x: -55, y: -50 });
  M.tl.set("#f-file", { opacity: 0.35 }, B.dejo + 0.1);
  M.tl.set("#f-dir", { className: "fd-item sel" }, B.carpeta - 0.25);
  M.tl.set("#f-ghost", { opacity: 0 }, B.carpeta + 0.05);
  M.tl.set("#f-file", { opacity: 0 }, B.carpeta + 0.05);
  M.tl.fromTo("#f-carp", { scale: 1 }, { scale: 1.12, transformOrigin: "50% 60%", duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.carpeta + 0.05);
});
"""
E.s(B.distinto - 0.1, "ui:soft/focus", -24)
E.s(B.grabo - 0.5, "bank:whoosh_2", -24)
E.s(B.grabo, "ui:soft/start", -20)
E.s(B.dejo - 0.45, "ui:soft/open", -26)
E.s(B.dejo - 0.02, "ui:soft/drag-start", -24)
E.s(B.carpeta + 0.05, "ui:soft/drop", -19)
generar(E, cuerpo, js, CSS, beats=B)
