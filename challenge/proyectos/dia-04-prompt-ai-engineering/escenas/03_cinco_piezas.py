import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 03 · Un buen prompt en 1 minuto (bloque 3 del guion, 01:40–03:10). Gráfica, la cocina de Clawd (estilo del Día 3).
#  0–14     "algo rico": el papel cuelga en la pared, el chef duda (? ? ?) y sale un pescado; el comensal hace una mueca.
# 14–31     La comanda completa (Para · Alergias · Término · Hora) → sale el plato correcto; el comensal sonríe.
# 31–80     La comanda se vuelve la tarjeta del prompt: Rol · Contexto · Tarea · Formato · Límites (una a una) + Ejemplo;
#           etiqueta "prompt engineering" y llega alguien nuevo al equipo. Calma al final.
from componentes import *  # noqa: E402,F403

DUR = 83

# ------------------------------------------------------------------ platos (íconos planos, vista lateral, como la pasta del Día 3)
BASE_PLATO = ('<ellipse cx="80" cy="104" rx="66" ry="6" fill="#e2d9c7"/>'
              '<ellipse cx="80" cy="90" rx="76" ry="18" fill="#ffffff" stroke="#ddd4c3" stroke-width="2.5"/>'
              '<ellipse cx="80" cy="88" rx="52" ry="10" fill="#f1ece2"/>')
PESCADO = ('<svg width="184" height="129" viewBox="0 0 160 112">' + BASE_PLATO +
           # cola y cuerpo
           '<path d="M112 72 L142 52 C146 62 146 82 142 92 Z" fill="#d39a55"/>'
           '<path d="M24 74 C30 54 58 46 82 48 C104 50 116 62 118 74 C114 86 100 96 78 96 C52 96 30 90 24 74Z" fill="#e6b877"/>'
           '<path d="M24 74 C30 58 42 52 52 50 C48 62 48 84 52 95 C38 92 28 86 24 74Z" fill="#d9a35b"/>'
           # marcas de la parrilla
           '<g stroke="#b5773a" stroke-width="3" stroke-linecap="round"><path d="M64 58 L56 84"/><path d="M80 56 L72 88"/><path d="M96 58 L88 88"/></g>'
           # ojo y aleta
           '<circle cx="40" cy="70" r="4.2" fill="#fff"/><circle cx="40.6" cy="70.4" r="2.2" fill="#1e2229"/>'
           '<path d="M74 50 C80 40 92 40 98 52" fill="#d39a55"/>'
           # limón y hierbas
           '<path d="M118 96 A15 15 0 0 1 148 96 Z" fill="#f4d774" stroke="#e2a535" stroke-width="2.4"/>'
           '<path d="M133 96 L126 85 M133 96 L133 82 M133 96 L140 85" stroke="#e2a535" stroke-width="1.6"/>'
           '<path d="M16 96 C14 86 22 80 30 82 C30 90 24 96 16 96Z" fill="#3f8f6b"/>'
           '<path d="M28 98 C30 88 38 86 44 90 C42 96 36 99 28 98Z" fill="#4fa57d"/>'
           '</svg>')
CARNE = ('<svg width="184" height="129" viewBox="0 0 160 112">' + BASE_PLATO +
         # espárragos
         '<g stroke-linecap="round"><path d="M22 92 L62 74" stroke="#3f8f6b" stroke-width="6"/><path d="M26 98 L66 80" stroke="#4fa57d" stroke-width="6"/>'
         '<path d="M30 102 L68 86" stroke="#3f8f6b" stroke-width="6"/></g>'
         '<g fill="#2d6b50"><circle cx="62" cy="74" r="4"/><circle cx="66" cy="80" r="4"/><circle cx="68" cy="86" r="4"/></g>'
         # carne
         '<path d="M58 70 C58 52 76 44 98 46 C120 48 134 58 132 74 C130 88 112 96 92 96 C70 96 58 86 58 70Z" fill="#7c3f22"/>'
         '<path d="M62 68 C62 54 78 48 98 50 C118 52 128 60 127 72 C125 84 110 90 92 90 C72 90 62 82 62 68Z" fill="#9a5230"/>'
         '<g stroke="#5e2e17" stroke-width="3.4" stroke-linecap="round"><path d="M78 56 L70 82"/><path d="M96 54 L88 86"/><path d="M114 58 L106 86"/></g>'
         # papas
         '<g fill="#f2c96e" stroke="#dcab45" stroke-width="2"><rect x="122" y="80" width="22" height="14" rx="6" transform="rotate(-14 133 87)"/>'
         '<rect x="132" y="90" width="20" height="13" rx="6" transform="rotate(10 142 96)"/></g>'
         '<path d="M90 46 C88 38 94 33 100 35 C100 41 96 46 90 46Z" fill="#3f8f6b"/>'
         '</svg>')
BANCO = ('<svg width="150" height="100" viewBox="0 0 150 100">'
         '<rect x="18" y="10" width="12" height="90" rx="4" fill="#cdb894"/><rect x="120" y="10" width="12" height="90" rx="4" fill="#cdb894"/>'
         '<rect x="24" y="62" width="102" height="8" rx="3" fill="#dccdb4"/>'
         '<rect x="0" y="0" width="150" height="18" rx="7" fill="#d9653b"/><rect x="0" y="12" width="150" height="6" rx="3" fill="#b8532e"/></svg>')
MESA = ('<svg width="300" height="170" viewBox="0 0 300 170">'
        '<rect x="24" y="40" width="14" height="130" rx="4" fill="#cdb894"/><rect x="262" y="40" width="14" height="130" rx="4" fill="#cdb894"/>'
        '<rect x="0" y="0" width="300" height="18" rx="6" fill="#cdb894"/>'
        '<rect x="6" y="18" width="288" height="40" fill="#f8e3d8"/><rect x="6" y="52" width="288" height="6" fill="#d9653b"/></svg>')
CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
# gestos del comensal (mismo viewBox que clawd(px) sin gorro: 11 x 8)
CARAS = ('<svg class="cp-cara" width="132" height="96" viewBox="0 0 11 8" shape-rendering="crispEdges">'
         '<g id="cp-meh" fill="#1e2229" opacity="0"><rect x="3.4" y="4.55" width="1.05" height=".5"/><rect x="4.45" y="4.2" width="1.05" height=".5"/>'
         '<rect x="5.5" y="4.55" width="1.05" height=".5"/><rect x="6.55" y="4.2" width="1.05" height=".5"/></g>'
         '<g id="cp-sonrisa" fill="#1e2229" opacity="0"><rect x="3.5" y="4.05" width=".6" height=".55"/><rect x="4.1" y="4.5" width="2.8" height=".55"/>'
         '<rect x="6.9" y="4.05" width=".6" height=".55"/></g></svg>')

# ------------------------------------------------------------------ papel "algo rico" y comanda
NOTA = '<div class="cp-nota" id="cp-nota"><i class="cp-pin"></i><span>algo rico</span></div>'
CAMPOS = [("Para", "mesa 4"), ("Alergias", "pescado"), ("Término", "medio"), ("Hora", "8:00 p. m.")]
campos = "".join(f'<div class="cp-cf"><div class="cp-cv" id="cp-c{k}"><span>{a}:</span><b>{b}</b></div></div>' for k, (a, b) in enumerate(CAMPOS))
COMANDA = (f'<div class="cp-com" id="cp-com"><i class="cp-pin"></i><div class="cp-k">COMANDA</div>{campos}</div>')

# ------------------------------------------------------------------ la tarjeta del prompt (5 piezas + ejemplo)
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
ICONOS = {
    "rol": f'<svg width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="15" r="8" {S}/><path d="M8 40c1.5-9 7.5-13 15-13s13.5 4 15 13" {S}/></svg>',
    "contexto": f'<svg width="46" height="46" viewBox="0 0 46 46"><path d="M5 13a3 3 0 0 1 3-3h10l4 5h16a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z" {S}/></svg>',
    "tarea": f'<svg width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="23" r="17" {S}/><circle cx="23" cy="23" r="9.5" {S}/>'
             f'<circle cx="23" cy="23" r="3" fill="currentColor"/></svg>',
    "formato": f'<svg width="46" height="46" viewBox="0 0 46 46"><rect x="6" y="8" width="34" height="30" rx="3.5" {S}/><path d="M6 17h34M18 17v21" {S}/></svg>',
    "limites": f'<svg width="46" height="46" viewBox="0 0 46 46"><rect x="9" y="20" width="28" height="20" rx="4" {S}/><path d="M15 20v-5a8 8 0 0 1 16 0v5" {S}/>'
               f'<circle cx="23" cy="30" r="2.6" fill="currentColor"/></svg>',
}
# mismos colores que en 05_pedido_completo (una pieza, un color)
PIEZAS = [("rol", "Rol", 300, "#d9653b"), ("contexto", "Contexto", 420, "#3f8f6b"), ("tarea", "Tarea", 260, "#7a5aa6"),
          ("formato", "Formato", 360, "#2b7a8c"), ("limites", "Límites", 320, "#5a6270")]
filas = "".join(f'<div class="pz-row" id="pz{k}"><span class="pz-n" id="pz-n{k}">{k + 1}</span><i class="pz-ph" id="pz-ph{k}" style="width:{w}px"></i>'
                f'<b class="pz-name" id="pz-t{k}">{nom}</b><span class="pz-ic" id="pz-i{k}" style="color:{c}">{ICONOS[key]}</span></div>'
                for k, (key, nom, w, c) in enumerate(PIEZAS))
MINI_DOC = ('<span class="pz-doc" id="pz-doc"><i></i><i></i><i class="c"></i><i></i>'
            f'<span class="pz-dok">{CHECK}</span></span>')
ESTRELLA = ('<svg width="44" height="44" viewBox="0 0 46 46"><path d="M23 5l5.4 11.4 12.4 1.6-9.1 8.6 2.3 12.3L23 33l-11 5.9 2.3-12.3-9.1-8.6 12.4-1.6Z" '
            'fill="#c9bea9" stroke="#8a7f6e" stroke-width="2.4" stroke-linejoin="round"/></svg>')
TARJETA = (f'<div class="pz-card" id="pz-card"><i class="cp-pin a"></i><div class="cp-k a">PROMPT</div>'
           f'<div class="pz-rows">{filas}'
           f'<div class="pz-row ej" id="pz-ej"><span class="pz-n ej">+</span><b class="pz-name ej">Ejemplo</b>'
           f'<span class="pz-ic ej" id="pz-star">{ESTRELLA}</span>{MINI_DOC}</div></div></div>')

# ------------------------------------------------------------------ preguntas del chef
DUDA = "".join(f'<b class="cp-q" id="cp-q{k}" style="left:{x}px;top:{y}px;font-size:{s}px">?</b>'
               for k, (x, y, s) in enumerate([(612, 470, 92), (700, 420, 116), (790, 482, 84)]))

CUERPO = f'''
  <div class="cp-counter" id="cp-counter"></div>
  <div class="cp-mesa" id="cp-mesa">{MESA}<span class="cp-tent">4</span><i class="cp-ms" id="cp-ms"></i></div>
  <div class="cp-banco" id="cp-banco">{BANCO}</div>
  <i class="cp-home" id="cp-home"></i>

  {NOTA}
  {COMANDA}
  {TARJETA}
  {DUDA}

  <div class="cp-pk" id="cp-fish">{PESCADO}</div>
  <div class="cp-pk" id="cp-steak">{CARNE}</div>

  <div class="cp-cw" id="cp-chef">{clawd("cp-ck", 16, hat=True)}</div>
  <div class="cp-cw" id="cp-din">{clawd("cp-dc", 12)}{CARAS}</div>
  <div class="cp-cw" id="cp-new">{clawd("cp-nw", 11)}</div>

  <!-- composición final (solo para medir destinos) -->
  <div class="cp-fin" id="cp-fin-chef"></div>

  <div class="pz-tagw"><div class="pz-tag" id="pz-tag">prompt engineering</div></div>
'''

CSS = '''
/* cocina */
.cp-counter { position: absolute; left: 40px; top: 830px; width: 1300px; height: 260px; background: #f0e8db; border-top: 20px solid #dccdb4; border-radius: 14px 14px 0 0; }
.cp-mesa { position: absolute; left: 1380px; top: 830px; width: 300px; height: 230px; }
.cp-mesa svg { display: block; }
.cp-tent { position: absolute; left: 10px; top: -50px; width: 50px; height: 50px; border-radius: 10px 10px 2px 2px; background: #fff; border: 3px solid var(--line);
  display: grid; place-items: center; font: 800 28px var(--font); color: #8a7f6e; }
.cp-ms { position: absolute; left: 172px; top: 0; width: 2px; height: 2px; }
.cp-home { position: absolute; left: 860px; top: 830px; width: 2px; height: 2px; }
.cp-pk { position: absolute; left: 768px; top: 701px; width: 184px; height: 129px; opacity: 0; z-index: 6; }
.cp-pk svg { display: block; }
.cp-cw { position: absolute; z-index: 5; }
.cp-cw .clawd { display: block; }
#cp-chef { left: 560px; top: 622px; }
#cp-din { left: 1722px; top: 804px; opacity: 0; }   /* sentado en el banco (asiento a y=900) */
.cp-banco { position: absolute; left: 1713px; top: 900px; width: 150px; height: 100px; }
.cp-banco svg { display: block; }
#cp-new { left: 1468px; top: 724px; opacity: 0; }
.cp-cara { position: absolute; left: 0; top: 0; }
.cp-fin { position: absolute; left: 300px; width: 176px; height: 208px; visibility: hidden; }
.cp-q { position: absolute; font-family: var(--font); font-weight: 800; color: #e2a535; line-height: 1; opacity: 0; z-index: 7;
  text-shadow: 0 4px 0 #f6f3ec; }
/* papeles en la pared */
.cp-pin { position: absolute; left: 50%; top: -13px; width: 26px; height: 26px; margin-left: -13px; border-radius: 50%; background: var(--sun); box-shadow: inset 0 -4px 0 #b7811c; }
.cp-pin.a { background: var(--accent); box-shadow: inset 0 -4px 0 #a8451f; }
.cp-nota { position: absolute; left: 190px; top: 260px; width: 380px; height: 200px; background: #fff; border: 3px solid var(--line); border-radius: 22px;
  box-shadow: 0 6px 0 #ebe4d6; display: grid; place-items: center; opacity: 0; z-index: 3; }
.cp-nota span { font: 800 66px var(--font); letter-spacing: -.03em; color: var(--ink); }
.cp-com { position: absolute; left: 100px; top: 170px; width: 560px; padding: 34px 40px 26px; background: #fff; border: 3px solid var(--line);
  border-radius: 22px; box-shadow: 0 6px 0 #ebe4d6; opacity: 0; z-index: 3; }
.cp-k { font: 800 22px var(--font); letter-spacing: .16em; color: #a8451f; padding-bottom: 14px; border-bottom: 3px dashed #e4ddcf; }
.cp-k.a { color: #a8451f; }
.cp-cf { height: 82px; border-bottom: 2px solid #efe9de; display: flex; align-items: center; }
.cp-cf:last-child { border-bottom: 0; }
.cp-cv { display: flex; align-items: baseline; gap: 16px; opacity: 0; white-space: nowrap; }
.cp-cv span { font: 600 30px var(--font); color: #8a7f6e; }
.cp-cv b { font: 800 40px var(--font); letter-spacing: -.02em; color: var(--ink); }
/* tarjeta del prompt */
.pz-card { position: absolute; left: 540px; top: 92px; width: 840px; padding: 34px 40px 30px; background: #fff; border: 3px solid var(--line);
  border-radius: 26px; box-shadow: 0 7px 0 #ebe4d6; opacity: 0; z-index: 4; }
.pz-rows { margin-top: 14px; }
.pz-row { position: relative; display: flex; align-items: center; gap: 26px; height: 100px; padding: 0 22px; border-radius: 18px; }
.pz-n { width: 56px; height: 56px; flex: none; border-radius: 50%; border: 3px solid #ddd5c6; color: #b9b2a5; display: grid; place-items: center;
  font: 800 27px var(--font); opacity: 0; }
.pz-ph { position: absolute; left: 104px; top: 40px; height: 20px; border-radius: 10px; background: #efe9de; opacity: 0; }
.pz-name { font: 800 54px var(--font); letter-spacing: -.03em; color: var(--ink); opacity: 0; }
.pz-ic { margin-left: auto; color: var(--accent); display: grid; place-items: center; opacity: 0; }
.pz-ic svg { display: block; }
.pz-row.ej { margin-top: 16px; height: 104px; border: 3px dashed #cbbfa9; background: #f3eee4; opacity: 0; }
.pz-n.ej { opacity: 1; border-color: #8a7f6e; background: #8a7f6e; color: #fff; font-size: 36px; }
.pz-name.ej { opacity: 1; color: #6b6152; }
.pz-ic.ej { opacity: 1; margin-left: auto; }
.pz-doc { position: absolute; right: 100px; top: 16px; width: 54px; height: 66px; padding: 12px 9px 0; background: #fff; border: 3px solid #ddd3c1;
  border-radius: 8px; display: flex; flex-direction: column; gap: 6px; opacity: 0; }
.pz-doc i { display: block; height: 5px; border-radius: 3px; background: #ece5d8; }
.pz-doc i.c { width: 60%; }
.pz-dok { position: absolute; right: -16px; bottom: -12px; width: 34px; height: 34px; border-radius: 50%; background: #8a7f6e; display: grid; place-items: center;
  box-shadow: 0 0 0 3px #f3eee4; }
.pz-dok svg { width: 22px; height: 22px; display: block; }
.pz-tagw { position: absolute; left: 0; right: 0; top: 944px; display: flex; justify-content: center; }
.pz-tag { padding: 12px 30px; border-radius: 999px; background: var(--accent-soft); color: #a8451f; font: 800 34px var(--font); letter-spacing: .01em; opacity: 0; }
'''

escribir("03_cinco_piezas", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
