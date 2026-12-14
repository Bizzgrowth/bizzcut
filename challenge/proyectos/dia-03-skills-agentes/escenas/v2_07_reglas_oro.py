import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_07 · Sus "reglas de oro": el primer prompt que le pega a Claude (4:37.4–5:16.6 del montaje, 39.2 s). Va sobre su toma.
# Hoja de documento limpia (su Google Doc "Prompt universal", Paso 1) con los puntos reales del prompt; cada punto se
# resalta cuando ella lo lee y a la izquierda se enciende su palabra clave.
#  0     el documento ya armado ("estos pasos") · 3.5 "reglas de oro": el título cambia
#  4.3   1 · analiza los documentos · 6.4 2 · lee la reunión (8.6) o la idea del negocio (10.9)
# 11.9   3 · proceso (12.9), actores (14.5), entradas (15.5), salidas (16.5), herramientas (17.3), reglas de negocio (18.4)
# 19.6   4 · no inventes requisitos · 23.5 5 · dudas que bloquean → 28.4 "si te falta algo, pregúntame"
# 29.8   6 · prepara el contexto y actualiza la documentación (33.2) · 36.3 "antes de implementar código" · calma
# Esquina de Dayanne: abajo izquierda (x ≤ 420, y ≥ 670 libre).
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 39.2

S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=40):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I = {
    "doc": ico('<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'),
    "chat": ico('<path d="M8 10h32v22H22l-9 7v-7H8z"/><path d="M16 19h16M16 25h10"/>'),
    "flow": ico('<rect x="5" y="17" width="11" height="14" rx="3"/><rect x="32" y="17" width="11" height="14" rx="3"/><path d="M16 24h16M27 19l5 5-5 5"/>'),
    "no": ico('<circle cx="24" cy="24" r="16"/><path d="M13 13l22 22"/>'),
    "q": ico('<circle cx="24" cy="24" r="17"/><path d="M19 19a5 5 0 0 1 10 1c0 4-5 4-5 8"/><path d="M24 34v.5"/>'),
    "edit": ico('<path d="M10 6h16l8 8v8"/><path d="M10 6v36h12"/><path d="M38 26l5 5-12 12h-5v-5z"/>'),
}
CLAVES = [("doc", "Documentos"), ("chat", "Reunión o idea"), ("flow", "Proceso y reglas"),
          ("no", "No inventar"), ("q", "Preguntar"), ("edit", "Documentar")]


def mk(mid, texto, fuerte=False):
    return f'<span class="hm{" fu" if fuerte else ""}" id="{mid}">{texto}</span>'


PUNTOS = [
    f'{mk("m1", "Analiza los documentos disponibles")} del proyecto.',
    f'Lee la transcripción de la {mk("m2a", "reunión con el cliente")} o {mk("m2b", "la idea del negocio")}.',
    (f'Identifica el {mk("m3a", "proceso actual")}, los {mk("m3b", "actores")} involucrados, las {mk("m3c", "entradas")}, '
     f'las {mk("m3d", "salidas")}, las {mk("m3e", "herramientas")} y las {mk("m3f", "reglas de negocio")}.'),
    f'{mk("m4", "No inventes requisitos", True)} que no estén respaldados por la información disponible.',
    f'Identifica las dudas que realmente bloqueen decisiones importantes: {mk("m5", "si te falta algo, pregúntame", True)}.',
    (f'Prepara el {mk("m6a", "contexto inicial")} del proyecto y {mk("m6b", "actualiza la documentación")} a medida que '
     f'comprendas mejor el proceso.'),
]

items = "".join(
    f'<div class="g-it" id="it{k}"><span class="g-n" id="n{k}"><b>{k + 1}</b><i>{CHECK}</i></span><div class="g-tx">{p}</div></div>'
    for k, p in enumerate(PUNTOS))
claves = "".join(
    f'<div class="g-li" id="k{k}"><span class="g-ki">{I[ic]}</span><b>{t}</b><span class="g-kb" id="kb{k}">{CHECK}</span></div>'
    for k, (ic, t) in enumerate(CLAVES))
DOCS_ICO = ('<svg width="30" height="40" viewBox="0 0 30 40"><path d="M2 0h18l10 10v28a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2z" fill="#4285f4"/>'
            '<path d="M20 0v8a2 2 0 0 0 2 2h8z" fill="#a1c2fa"/><path d="M7 19h16M7 24h16M7 29h11" stroke="#fff" stroke-width="2.4"/></svg>')

CUERPO = f'''
<div class="g-left">
  <div class="g-tw"><div class="g-t" id="t0">Primer<br/><em>prompt</em></div><div class="g-t" id="t1">Reglas<br/>de <em>oro</em></div></div>
  <div class="g-list" id="gl">{claves}</div>
</div>
<div class="g-page" id="pg">
  <div class="g-bar">{DOCS_ICO}<b>Prompt universal</b>{nota_desc("pdesc", barra=True)}</div>
  <div class="g-body">
    <div class="g-h1">Paso 1 · Análisis inicial del proyecto</div>
    <div class="g-pre" id="pre">{mk("m0", "Antes de implementar código:")}</div>
    <div class="g-ol">{items}</div>
  </div>
</div>
'''

CSS = r'''
.fm-k { display:inline-flex; align-items:center; padding:12px 26px; border-radius:999px; background:#ece8ff; color:#5b3fd9;
  font:800 26px var(--font); letter-spacing:.14em; white-space:nowrap; }
.g-left { position:absolute; left:64px; top:62px; width:410px; }
.g-tw { position:relative; height:200px; }
.g-t { position:absolute; left:0; top:0; font:800 100px var(--font); letter-spacing:-.04em; line-height:1.0; color:var(--ink); white-space:nowrap; }
.g-t em { font-style:normal; color:#5b3fd9; }
#t1 { opacity:0; }
.g-list { margin-top:30px; display:flex; flex-direction:column; gap:6px; }
.g-li { position:relative; display:flex; align-items:center; gap:16px; height:50px; padding:0 14px; border-radius:16px; color:#6b6480;
  font:800 30px var(--font); letter-spacing:-.02em; white-space:nowrap; }
.g-ki { width:44px; height:44px; flex:none; border-radius:12px; display:grid; place-items:center; background:#ebe6dc; color:#8a8396; }
.g-ki svg { width:28px; height:28px; display:block; }
.g-kb { position:absolute; right:12px; width:36px; height:36px; border-radius:50%; background:#3f8f6b; display:grid; place-items:center; opacity:0; }
.g-kb svg { width:20px; height:20px; display:block; }
/* hoja */
.g-page { position:absolute; left:500px; top:44px; width:1370px; height:992px; background:#fff; border:2px solid #ebe5da; border-radius:26px;
  box-shadow:0 2px 0 rgba(30,34,41,.03), 0 30px 60px -28px rgba(62,44,140,.25); overflow:hidden; font-family:var(--ui); color:#1f1f1f; }
.g-bar { height:78px; display:flex; align-items:center; gap:16px; padding:0 40px; border-bottom:2px solid #f0ece4; background:#fbfaf7; }
.g-bar svg { display:block; }
.g-bar b { font:600 27px var(--ui); color:#1f1f1f; }
.g-tab { margin-left:auto; padding:8px 18px; border-radius:999px; background:#e8f0fe; color:#1a56c4; font:600 21px var(--ui); }
.g-body { padding:40px 66px 0; }
.g-h1 { font:700 50px var(--ui); letter-spacing:-.02em; color:#111; }
.g-pre { margin-top:20px; font:italic 500 31px var(--ui); color:#5f5f66; }
.g-ol { margin-top:22px; display:flex; flex-direction:column; gap:10px; }
.g-it { position:relative; display:flex; gap:22px; align-items:flex-start; padding:12px 20px 12px 16px; margin-left:-16px; border-radius:18px;
  transform-origin:0% 50%; }
.g-n { position:relative; width:50px; height:50px; flex:none; margin-top:-2px; border-radius:50%; background:#ece8ff; color:#5b3fd9;
  display:grid; place-items:center; font:800 27px var(--font); }
.g-n b, .g-n i { grid-area:1/1; display:grid; place-items:center; }
.g-n i { opacity:0; } .g-n i svg { width:26px; height:26px; display:block; }
.g-tx { font:500 33px var(--ui); line-height:1.36; letter-spacing:-.005em; color:#202124; }
.hm { background-image:linear-gradient(#d9cfff,#d9cfff); background-repeat:no-repeat; background-position:0 90%; background-size:0% 44%;
  border-radius:4px; -webkit-box-decoration-break:clone; box-decoration-break:clone; }
.hm.fu { font-weight:800; white-space:nowrap; }
'''

escribir("v2_07_reglas_oro", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + CSS)
