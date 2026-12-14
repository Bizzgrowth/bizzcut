import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_06 · Las cinco piezas del prompt. Tramo 159.47–210.60 del montaje (51.13 s). Gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048 libre durante toda la escena).
#  0      arranca con la tarjeta "❯ PROMPT" de v2_05 (mismo lugar y forma) y el chef; en el primer segundo la tarjeta crece
#         a la tarjeta grande y Clawd salta a la columna derecha (se le cae el gorro: ahora es "tu IA")
#  1.45   "cinco elementos": título "Las 5 piezas del prompt" y los números 1–5
#  3.39   Rol → director comercial (6.77) · experto en ventas (8.41) · estratega de marketing (10.51)
# 13.05   Contexto → empresa (15.29) · servicios (15.99) · clientes (16.81)
# 17.85   Tarea → qué hacer, exactamente (19.31)
# 20.92   Formato → documento (24.25) · tabla (25.01) · página web (25.41)
# 29.45   Límites → no inventar precios (32.55) · no dar información (33.77)
# 35.34   "elemento adicional": + y la tarjeta dorada; Clawd se sube · 38.12 Ejemplos · 40.66 resultados que ya funcionaron
# 44.36   "prompt engineering": sello · 46.96 "= instrucciones claras" · quieta desde 48.2 hasta el final
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 51.13


def mezcla(hexa, a, base="#ffffff"):
    """Color `hexa` sobre `base` con opacidad a (tintes suaves de cada pieza)."""
    c = [int(hexa[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(b[k] + (c[k] - b[k]) * a):02x}" for k in range(3))


def oscuro(hexa, f=0.78):
    return "#" + "".join(f"{round(int(hexa[i:i + 2], 16) * f):02x}" for i in (1, 3, 5))


S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
s = 'fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=50):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 46 46"><g {S}>{paths}</g></svg>'


def mini(paths, px=26):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 24 24"><g {s}>{paths}</g></svg>'


ICONOS = {
    "rol": ico('<circle cx="23" cy="15" r="8"/><path d="M8 40c1.5-9 7.5-13 15-13s13.5 4 15 13"/>'),
    "contexto": ico('<path d="M5 13a3 3 0 0 1 3-3h10l4 5h16a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z"/>'),
    "tarea": ico('<circle cx="23" cy="23" r="17"/><circle cx="23" cy="23" r="9.5"/><circle cx="23" cy="23" r="2.6" fill="currentColor"/>'),
    "formato": ico('<rect x="6" y="8" width="34" height="30" rx="3.5"/><path d="M6 17h34M18 17v21"/>'),
    "limites": ico('<rect x="9" y="20" width="28" height="20" rx="4"/><path d="M15 20v-5a8 8 0 0 1 16 0v5"/><circle cx="23" cy="30" r="2.4" fill="currentColor"/>'),
}
M_EMPRESA = mini('<path d="M4 21V5l8-2v18M12 9l8 2v10M3 21h18M7 8h2M7 12h2M7 16h2M15 14h2M15 17h2"/>')
M_SERV = mini('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2M3 12h18"/>')
M_CLIENTES = mini('<circle cx="9" cy="8" r="3.4"/><path d="M3 20c.6-3.8 3-5.6 6-5.6s5.4 1.8 6 5.6"/><circle cx="17" cy="9" r="2.6"/><path d="M16.5 14.2c2.6.1 4 1.7 4.5 4.8"/>')
M_DOC = mini('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>')
M_TABLA = mini('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M3 14.5h18M9.5 5v14"/>')
M_WEB = mini('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/>')
M_NO = mini('<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>')

# (clave, ejemplos) · cada ejemplo: (icono_mini, texto)
PIEZAS = [
    ("rol", [("", "director comercial"), ("", "experto en ventas"), ("", "estratega de marketing")]),
    ("contexto", [(M_EMPRESA, "empresa"), (M_SERV, "servicios"), (M_CLIENTES, "clientes")]),
    ("tarea", [("", "qué hacer, <b>exactamente</b>")]),
    ("formato", [(M_DOC, "documento"), (M_TABLA, "tabla"), (M_WEB, "página web")]),
    ("limites", [(M_NO, "no inventar precios"), (M_NO, "no dar información")]),
]
ANCHOS = [470, 580, 400, 520, 440]          # los renglones vacíos de la tarjeta de v2_05

# ------------------------------------------------------------------ réplica exacta de la tarjeta final de v2_05 (fotograma 0)
o_filas = "".join(f'<div class="e06-opr"><span class="e06-opn" id="e06-on{k}"></span><i class="e06-ob" id="e06-ob{k}" style="width:{w}px"></i></div>'
                  for k, w in enumerate(ANCHOS))
VIEJA = (f'<div class="e06-obg" id="e06-obg"></div>'
         f'<div class="e06-o" id="e06-o"><i class="e06-pin" id="e06-opin"></i>'
         f'<div class="e06-ock" id="e06-ock"><span class="e06-ocg">❯</span>PROMPT</div><div class="e06-oln" id="e06-oln"></div>{o_filas}</div>')

# ------------------------------------------------------------------ la tarjeta grande
filas = ""
for k, (clave, ejemplos) in enumerate(PIEZAS):
    nom, col = PIEZA[clave]
    tinte, tinta = mezcla(col, 0.12), oscuro(col)
    chips = "".join(f'<span class="e06-chip" id="e06-c{k}{j}" style="background:{tinte};color:{tinta}">{ic}<span>{tx}</span></span>'
                    for j, (ic, tx) in enumerate(ejemplos))
    filas += (f'<div class="e06-row" id="e06-r{k}">'
              f'<i class="e06-hl" id="e06-hl{k}" style="background:{mezcla(col, 0.07)};box-shadow:inset 6px 0 0 {col}"></i>'
              f'<div class="e06-ic" id="e06-ic{k}"><span class="e06-ph" id="e06-ph{k}"><b id="e06-n{k}">{k + 1}</b></span>'
              f'<span class="e06-icf" id="e06-icf{k}" style="background:{col};box-shadow:0 10px 20px -8px {mezcla(col, 0.7)}">{ICONOS[clave]}</span></div>'
              f'<div class="e06-tx"><i class="e06-bar" id="e06-bar{k}" style="width:{round(ANCHOS[k] * 1.3)}px"></i>'
              f'<b class="e06-nm" id="e06-nm{k}">{nom}</b><div class="e06-chips">{chips}</div></div></div>')
TARJETA = (f'<div class="e06-card" id="e06-card"><i class="e06-pin" id="e06-pin"></i>'
           f'<div class="e06-ck" id="e06-ck"><span class="e06-cg">❯</span>PROMPT</div><div class="e06-ln" id="e06-ln"></div>'
           f'<div class="e06-rows">{filas}</div></div>')

# ------------------------------------------------------------------ + Ejemplos (la pieza extra, dorada)
ORO, ORO_T = PIEZA["oro"][1], PIEZA["ejemplo"][1]
ESTRELLA = ('<svg width="46" height="46" viewBox="0 0 46 46"><path d="M23 5l5.4 11.4 12.4 1.6-9.1 8.6 2.3 12.3L23 33l-11 5.9 2.3-12.3-9.1-8.6 12.4-1.6Z" '
            'fill="#fff" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>')
CHECK = ('<svg width="22" height="22" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
docs = "".join(f'<span class="e06-doc" id="e06-d{k}"><i></i><i></i><i class="c"></i><i></i><span class="e06-dok" id="e06-dk{k}">{CHECK}</span></span>'
               for k in range(3))
EJEMPLOS = (f'<div class="e06-ej" id="e06-ej">'
            f'<div class="e06-ejp" id="e06-ejp"><span></span><i style="width:220px"></i></div>'
            f'<div class="e06-ejh" id="e06-ejh"><span class="e06-ejs">{ESTRELLA}</span><b>Ejemplos</b></div>'
            f'<div class="e06-docs">{docs}</div>'
            f'<div class="e06-ejc" id="e06-ejc">resultados que<br/>ya te funcionaron</div></div>'
            f'<span class="e06-plus" id="e06-plus">+</span>')

TITULOS = [("e06-h0", 'Con la <em>IA</em>: el <em>prompt</em>'), ("e06-h1", 'Las <em>5 piezas</em> del prompt')]
titulos = "".join(f'<div class="e06-t" id="{i}">{h}</div>' for i, h in TITULOS)
SELLO = ('<div class="e06-st" id="e06-st"><span class="e06-stp" id="e06-stp">Prompt engineering</span>'
         '<span class="e06-steq" id="e06-steq"><i>=</i> instrucciones <span class="e06-cl">claras<i id="e06-sub"></i></span></span></div>')

CUERPO = f'''
  <div class="e06-head" id="e06-head"><div class="e06-kick">PROMPT ENGINEERING</div><div class="e06-tw">{titulos}</div></div>
  {SELLO}

  {VIEJA}
  {TARJETA}
  {EJEMPLOS}

  <div class="e06-ia" id="e06-ia">tu IA</div>
  <div class="e06-cw" id="e06-cw"><div class="e06-cj" id="e06-cj">{clawd("e06-cl", 30, hat=True)}</div></div>
'''

CSS_PROPIO = '''
/* encabezado (idéntico al final de v2_05) */
.e06-head { position: absolute; left: 96px; top: 44px; z-index: 30; }
.e06-kick { display: inline-flex; padding: 12px 26px; border-radius: 999px; background: #eceeff; color: #4a52c9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.e06-tw { position: relative; height: 112px; margin-top: 14px; }
.e06-t { position: absolute; left: 0; top: 0; opacity: 0; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.04;
  color: var(--ink); white-space: nowrap; }
.e06-t em { font-style: normal; color: #5a63e8; }
#e06-h0 { opacity: 1; }
/* sello final */
.e06-st { position: absolute; left: 96px; top: 74px; display: flex; align-items: center; gap: 30px; white-space: nowrap; z-index: 31; }
.e06-stp { display: inline-block; padding: 14px 38px 18px; border-radius: 26px; background: #5a63e8; color: #fff; font: 800 76px var(--font);
  letter-spacing: -.03em; line-height: 1; box-shadow: 0 0 0 6px #f6f3ec, 0 0 0 9px #5a63e8, 0 26px 40px -18px rgba(62,44,140,.55);
  transform: rotate(-2deg); opacity: 0; }
.e06-steq { font: 800 76px var(--font); letter-spacing: -.03em; color: var(--ink); line-height: 1; opacity: 0; }
.e06-steq > i { font-style: normal; color: #e2a535; margin-right: 6px; }
.e06-cl { position: relative; color: #5a63e8; }
.e06-cl i { position: absolute; left: 0; right: 0; bottom: -14px; height: 10px; border-radius: 5px; background: #e2a535; transform: scaleX(0);
  transform-origin: 0 50%; }
/* réplica de la tarjeta de v2_05 (caja y contenido por separado para la transición) */
.e06-obg, .e06-o { position: absolute; left: 540px; top: 252px; width: 860px; border-radius: 30px; }
.e06-obg { background: #fff; border: 2px solid #ebe5da; box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 24px 46px -20px rgba(62,44,140,.25); z-index: 6; }
.e06-o { padding: 34px 48px 26px; border: 2px solid transparent; z-index: 7; will-change: transform; }   /* como .e05-cam de v2_05: mismo suavizado del texto */
.e06-ock { display: flex; align-items: center; gap: 16px; font: 800 34px var(--font); letter-spacing: .18em; color: #4a52c9; padding-bottom: 18px;
  transform-origin: 0 0; white-space: nowrap; }
.e06-ocg, .e06-cg { font: 700 38px var(--mono); letter-spacing: 0; color: #5a63e8; }
.e06-oln { height: 3px; border-top: 3px dashed #e6e3f3; transform-origin: 0 0; }
.e06-opr { display: flex; align-items: center; gap: 28px; height: 98px; }
.e06-opn { width: 56px; height: 56px; flex: none; border-radius: 50%; border: 3px solid #dcd8ea; }
.e06-ob { display: block; height: 26px; border-radius: 13px; background: #efedf6; transform-origin: 0 50%; }
.e06-pin { position: absolute; left: 50%; top: -15px; width: 30px; height: 30px; margin-left: -15px; border-radius: 50%; background: #5a63e8;
  box-shadow: inset 0 -4px 0 #3b43b8; }
/* tarjeta grande */
.e06-card { position: absolute; left: 96px; top: 258px; width: 1280px; padding: 26px 40px 14px; background: #fff; border: 2px solid #ebe5da;
  border-radius: 30px; box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 24px 46px -20px rgba(62,44,140,.25); opacity: 0; z-index: 8; }
.e06-ck { display: flex; align-items: center; gap: 18px; font: 800 38px var(--font); letter-spacing: .18em; color: #4a52c9; padding: 0 0 16px 22px;
  white-space: nowrap; }
.e06-ck .e06-cg { font-size: 42px; }
.e06-ln { height: 3px; border-top: 3px dashed #e6e3f3; }
.e06-rows { margin-top: 8px; }
.e06-row { position: relative; height: 128px; display: flex; align-items: center; gap: 28px; padding: 0 22px; }
.e06-hl { position: absolute; inset: 4px 0; border-radius: 22px; opacity: 0; }
.e06-ic { position: relative; width: 88px; height: 88px; flex: none; }
.e06-ph { position: absolute; inset: 0; border-radius: 50%; border: 4px solid #dcd8ea; display: grid; place-items: center; background: #fff; }
.e06-ph b { font: 800 38px var(--font); color: #b9b4cc; opacity: 0; }
.e06-icf { position: absolute; inset: 0; border-radius: 50%; color: #fff; display: grid; place-items: center; opacity: 0; }
.e06-icf svg { display: block; }
.e06-tx { position: relative; flex: 1; height: 114px; }
.e06-bar { position: absolute; left: 0; top: 42px; height: 30px; border-radius: 15px; background: #efedf6; transform-origin: 0 50%; }
.e06-nm { position: absolute; left: 0; top: 0; font: 800 54px var(--font); letter-spacing: -.03em; line-height: 56px; color: var(--ink); opacity: 0;
  white-space: nowrap; }
.e06-chips { position: absolute; left: 0; top: 66px; display: flex; gap: 12px; white-space: nowrap; }
.e06-chip { display: inline-flex; align-items: center; gap: 9px; height: 48px; padding: 0 20px; border-radius: 999px; font: 700 30px var(--font);
  letter-spacing: -.01em; opacity: 0; }
.e06-chip svg { display: block; flex: none; }
.e06-chip b { font-weight: 800; }
/* + Ejemplos */
.e06-ej { position: absolute; left: 1428px; top: 342px; width: 396px; height: 338px; padding: 30px 30px 0; border-radius: 30px;
  background: #fcf6e6; border: 3px dashed #dcbd72; box-shadow: 0 24px 46px -24px rgba(140,100,20,.35); opacity: 0; z-index: 8; }
.e06-ejp { position: absolute; left: 30px; top: 30px; display: flex; align-items: center; gap: 20px; }
.e06-ejp span { width: 84px; height: 84px; border-radius: 50%; border: 4px dashed #e2cf9c; }
.e06-ejp i { display: block; height: 30px; border-radius: 15px; background: #f3e8c9; }
.e06-ejh { display: flex; align-items: center; gap: 20px; opacity: 0; }
.e06-ejh b { font: 800 54px var(--font); letter-spacing: -.03em; color: var(--ink); }
.e06-ejs { width: 84px; height: 84px; flex: none; border-radius: 50%; background: #e2a535; display: grid; place-items: center;
  box-shadow: 0 10px 20px -8px rgba(176,137,58,.7); }
.e06-ejs svg { display: block; }
.e06-docs { display: flex; gap: 22px; margin-top: 26px; padding-left: 6px; }
.e06-doc { position: relative; width: 62px; height: 78px; padding: 14px 10px 0; background: #fff; border: 3px solid #e7d6ac; border-radius: 9px;
  display: flex; flex-direction: column; gap: 7px; opacity: 0; }
.e06-doc i { display: block; height: 6px; border-radius: 3px; background: #efe5cc; }
.e06-doc i.c { width: 60%; }
.e06-dok { position: absolute; right: -15px; bottom: -13px; width: 34px; height: 34px; border-radius: 50%; background: #3f8f6b; display: grid;
  place-items: center; box-shadow: 0 0 0 3px #fcf6e6; opacity: 0; }
.e06-dok svg { display: block; }
.e06-ejc { margin-top: 26px; font: 800 31px var(--font); letter-spacing: -.015em; line-height: 1.18; color: #8a6620; opacity: 0; }
.e06-plus { position: absolute; left: 1370px; top: 479px; width: 64px; height: 64px; border-radius: 50%; background: #e2a535; color: #fff;
  font: 800 52px var(--font); line-height: 60px; text-align: center; box-shadow: 0 0 0 6px #f6f3ec, 0 12px 22px -8px rgba(176,137,58,.7);
  opacity: 0; z-index: 9; }
/* Clawd, "tu IA" */
.e06-cw { position: absolute; left: 30px; top: 350px; z-index: 20; transform-origin: 50% 100%; }
.e06-cj { transform-origin: 50% 100%; }
.e06-cw .clawd { display: block; }
.e06-ia { position: absolute; left: 1544px; top: 510px; width: 160px; padding: 8px 0 10px; border-radius: 999px; background: #fff; border: 2px solid #e6e3f3;
  text-align: center; font: 800 32px var(--font); color: #4a52c9; box-shadow: 0 14px 28px -16px rgba(62,44,140,.35); opacity: 0; z-index: 9; }
'''

escribir("v2_06_cinco_piezas", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS4 + CSS_PROPIO)
