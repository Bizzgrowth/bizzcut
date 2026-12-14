import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_12 · Comparar: sin contexto / con contexto → la fórmula. Tramo 351.40–372.63 del montaje (21.23 s). Gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048 libre durante toda la escena).
#  0      ya armada: "Sin contexto" | "Con contexto" y la fila del precio ($28.000.000 ↔ Total proyecto $8.000.000 / $9.520.000)
#  0.73   "tuvimos": fila del servicio (Conserje IA ↔ Agente de IA para Instagram y WhatsApp)
#  1.27   "todo": fila del hotel (40–120 habitaciones ↔ 14 habitaciones · ~70 % · ~18 %)
#  3.43   "no tuvo que… adivinando": marcas ámbar "tuvo que suponer" en cascada a la izquierda
#  6.60   "todo el contexto" (6.87): marcas verdes con el archivo de donde salió cada dato
#  8.51   "un buen prompt": + buen prompt junto a "Con contexto"
#  9.09   "Entonces": salen los pares; entra "La fórmula" con sus cuatro huecos
# 11.84   "mejores modelos": Misma IA · 15.29 "información": + Contexto · 16.53 "buen prompt": + Buen prompt
# 19.23   "resultado útil": = Resultado útil (encabezado real de la propuesta) · 20.65 "negocio": latido · quieta hasta 21.23
# Recortes reales: assets/propuesta-rapida.png (3072 × 8682) y assets/bg_propuesta-casa-marea.png (v4, 3072 × 12034), coords a 2×.
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 21.23
W = 3072                     # ancho de las dos capturas (px a 2×)


def caja(x0, y0, s, x, y, w, h, pad=8):
    """Caja (x, y, w, h) de la captura → px dentro del recorte que empieza en (x0, y0) con escala s."""
    return (round((x - x0) * s - pad), round((y - y0) * s - pad), round(w * s + 2 * pad), round(h * s + 2 * pad))


def recorte(rid, src, x0, y0, w, h, s, fondo, marcas="", extra="", cls=""):
    """Recorte real de una captura con CSS (background-image + position/size). Devuelve (html, ancho, alto)."""
    ww, hh = round(w * s), round(h * s)
    st = (f"width:{ww}px;height:{hh}px;background:{fondo} url({src}) no-repeat;"
          f"background-size:{W * s:.2f}px auto;background-position:{-x0 * s:.2f}px {-y0 * s:.2f}px")
    return f'<div class="e12-fr {cls}" id="{rid}" style="{st}">{marcas}</div>{extra}', ww, hh


def marca(mid, cls, b):
    x, y, w, h = b
    return f'<i class="e12-mk {cls}" id="{mid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></i>'


S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="{p}" height="{p}" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
DUDA = ('<svg width="{p}" height="{p}" viewBox="0 0 30 30"><path d="M10.6 11.2a4.6 4.6 0 0 1 8.9 1.4c0 3-4.5 3.6-4.5 6.4" fill="none" stroke="#fff" '
        'stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="15" cy="23.6" r="2.1" fill="#fff"/></svg>')
I_ARCH = '<path d="M13 5h15l9 9v27a2 2 0 0 1-2 2H13a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M28 5v9h9"/>'
I_CARPETA = '<path d="M5 14a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z"/>'
I_IA = ('<rect x="11" y="11" width="26" height="26" rx="5"/><path d="M18 5v6M30 5v6M18 37v6M30 37v6M5 18h6M5 30h6M37 18h6M37 30h6"/>'
        '<path d="M24 17.5l1.9 4.6 4.6 1.9-4.6 1.9L24 30.5l-1.9-4.6-4.6-1.9 4.6-1.9z"/>')


def tag(tid, cls, icono, texto):
    return f'<span class="e12-tag {cls}" id="{tid}">{icono}<b>{texto}</b></span>'


AMB_IC = DUDA.format(p=22)
VER_IC = ico(I_ARCH, 22, 4)

# ================================================================ parte 1 · los pares (recortes reales, como trozos de documento)
RAP, CM = PROPUESTA_RAPIDA, PROPUESTA_CM      # CM: propuesta v4, hoja blanca x 656–2415 (a 2×), 3072 × 12034
COL_I, COL_D = 96, 760          # columna izquierda (la rápida) y derecha (Casa Marea)

# --- fila A · el precio: $28.000.000 ↔ ⑥ Inversión, "Total proyecto $8.000.000 · $9.520.000" (tarifas reales)
sA = 1.0
mA_i = marca("e12-mA0", "amb", caja(1925, 6336, sA, 1962, 6445, 198, 45, 9))
hA_i, wA_i, altoA_i = recorte("e12-fA0", RAP, 1925, 6336, 520, 176, sA, "#fff", mA_i)
sA_d = 0.6
mA_d = marca("e12-mA1", "ver", caja(790, 7690, sA_d, 800, 8078, 1472, 60, 7))
hA_d, wA_d, altoA_d = recorte("e12-fA1", CM, 790, 7690, 1492, 480, sA_d, "#fff", mA_d)

# --- fila B · el servicio: "Conserje IA" ↔ ③ "Agente de IA para Instagram y WhatsApp" (lo que sí vendemos)
sB = 0.7
mB_i = marca("e12-mB0", "amb", caja(620, 490, sB, 1060, 652, 230, 40, 7))
hB_i, wB_i, altoB_i = recorte("e12-fB0", RAP, 620, 490, 860, 318, sB, "#fff", mB_i, cls="fade")
sB_d = 0.58
mB_d = marca("e12-mB1", "ver", caja(785, 3290, sB_d, 906, 3346, 680, 48, 7))
hB_d, wB_d, altoB_d = recorte("e12-fB1", CM, 785, 3290, 1090, 420, sB_d, "#fff", mB_d, cls="fade")

# --- fila C · el hotel: "hotel de 40–120 habitaciones" ↔ ② Diagnóstico: 14 habitaciones · ~70 % · ~18 %
sC = 0.61
mC_i = marca("e12-mC0", "amb", caja(620, 6100, sC, 1065, 6258, 507, 42, 6))
hC_i, wC_i, altoC_i = recorte("e12-fC0", RAP, 620, 6100, 980, 230, sC, "#fff", mC_i)
sC_d = 0.56
mC_d = "".join(marca(f"e12-mC{k + 1}", "ver", caja(785, 1624, sC_d, x, 1750, 350, 205, 3)) for k, x in enumerate([800, 1174, 1548]))
hC_d, wC_d, altoC_d = recorte("e12-fC1", CM, 785, 1624, 1128, 346, sC_d, "#fff", mC_d)

FILAS = [  # (fila, y, alto, [(html, w, h, lado, tag)])
    ("A", 182, 290, [(hA_i, wA_i, altoA_i, "i", tag("e12-tA0", "amb", AMB_IC, "tuvo que suponer")),
                     (hA_d, wA_d, altoA_d, "d", tag("e12-tA1", "ver", VER_IC, "tarifas.md"))]),
    ("B", 506, 260, [(hB_i, wB_i, altoB_i, "i", tag("e12-tB0", "amb", AMB_IC, "tuvo que suponer")),
                     (hB_d, wB_d, altoB_d, "d", tag("e12-tB1", "ver", VER_IC, "empresa.md"))]),
    ("C", 806, 236, [(hC_i, wC_i, altoC_i, "i", tag("e12-tC0", "amb", AMB_IC, "tuvo que suponer")),
                     (hC_d, wC_d, altoC_d, "d", tag("e12-tC1", "ver", VER_IC, "notas_reunion.md"))]),
]
celdas = ""
for f, y, alto, items in FILAS:
    for k, (h, w, hh, lado, tg) in enumerate(items):
        x = COL_I if lado == "i" else COL_D
        yy = y + round((alto - hh) / 2)
        celdas += (f'<div class="e12-cell {lado}" id="e12-c{f}{k}" style="left:{x}px;top:{yy}px;width:{w}px;height:{hh}px">'
                   f'{h}{tg}</div>')

CABEZAS = (f'<div class="e12-hd i" id="e12-hd0"><span class="e12-hic amb" id="e12-hic0">{DUDA.format(p=46)}</span><b>Sin contexto</b></div>'
           f'<div class="e12-hd d" id="e12-hd1"><span class="e12-hic ver" id="e12-hic1">{CHECK.format(p=46)}</span><b id="e12-hdt1">Con contexto</b></div>'
           f'<span class="e12-bp" id="e12-bp"><i>+</i>buen prompt</span>')
PARES = f'<div class="e12-l" id="e12-pares">{CABEZAS}{celdas}</div>'

# ================================================================ parte 2 · la fórmula
ARCHIVOS = ["empresa.md", "tarifas.md", "notas_reunion.md", "propuesta_ejemplo.md"]
archs = "".join(f'<span class="e12-fc" id="e12-a{k}">{ico(I_ARCH, 22, 4)}{a}</span>' for k, a in enumerate(ARCHIVOS))
piezas = "".join(f'<span class="e12-pz" id="e12-p{k}" style="--c:{PIEZA[c][1]}"><i></i>{PIEZA[c][0]}</span>'
                 for k, c in enumerate(["rol", "contexto", "tarea", "formato", "limites"]))
TARJ = [
    ("ia", "ia", f'<span class="e12-cic ia">{ico(I_IA, 54, 3)}</span>', "Misma IA",
     f'<div class="e12-cuer ia"><div class="e12-clw" id="e12-clw">{clawd("e12-cl", 12)}</div>'
     f'<span class="e12-mm">mismo modelo</span></div>'),
    ("ctx", "ctx", f'<span class="e12-cic ctx">{ico(I_CARPETA, 54, 3)}</span>', "Contexto",
     f'<div class="e12-cuer">{archs}</div>'),
    ("pr", "pr", '<span class="e12-cic pr"><b>❯</b></span>', "Buen prompt",
     f'<div class="e12-cuer">{piezas}</div>'),
]
X_T = [96, 710, 1324]
tarjetas = ""
for k, (tid, cls, icono, titulo, cuerpo) in enumerate(TARJ):
    tarjetas += (f'<div class="e12-hueco" id="e12-h{k}" style="left:{X_T[k]}px"></div>'
                 f'<div class="e12-card e12-t" id="e12-t{k}" style="left:{X_T[k]}px">'
                 f'<div class="e12-ch">{icono}<b>{titulo}</b></div>{cuerpo}</div>')
OPS = (f'<span class="e12-op" id="e12-op0" style="left:653px;top:412px">+</span>'
       f'<span class="e12-op" id="e12-op1" style="left:1267px;top:412px">+</span>'
       f'<span class="e12-op eq" id="e12-op2" style="left:96px;top:850px">=</span>')
# encabezado real de la propuesta: logo BizzGrowth · PROPUESTA COMERCIAL · Casa Marea Hotel Boutique · subtítulo
s_hero = 0.4
hero, _, _ = recorte("e12-hero", CM, 760, 180, 1220, 470, s_hero, "#fff")
RESULTADO = (f'<div class="e12-hueco r" id="e12-h3"></div>'
             f'<div class="e12-card e12-res" id="e12-res">'
             f'<span class="e12-ok" id="e12-ok">{CHECK.format(p=70)}</span>'
             f'<div class="e12-rx"><b>Resultado<br/>útil</b><span class="e12-lista" id="e12-lista">{ico(I_ARCH, 24, 4)}lista para enviar</span></div>'
             f'<div class="e12-hw" id="e12-hw">{hero}</div></div>')
FORMULA = (f'<div class="e12-l" id="e12-form"><div class="e12-ft" id="e12-ft">La <em>fórmula</em></div>'
           f'{tarjetas}{OPS}{RESULTADO}</div>')

CUERPO = PARES + FORMULA

CSS_PROPIO = r'''
.e12-l { position: absolute; inset: 0; }
/* ---------- parte 1 · encabezados de columna */
.e12-hd { position: absolute; top: 44px; display: flex; align-items: center; gap: 22px; white-space: nowrap; }
.e12-hd.i { left: 96px; } .e12-hd.d { left: 772px; }
.e12-hd b { font: 800 90px/1 var(--font); letter-spacing: -.035em; word-spacing: .06em; color: var(--ink); }
.e12-hic { width: 76px; height: 76px; flex: none; border-radius: 50%; display: grid; place-items: center; }
.e12-hic svg { display: block; }
.e12-hic.amb { background: #d98a1c; box-shadow: 0 12px 22px -10px rgba(217,138,28,.75); }
.e12-hic.ver { background: #3f8f6b; box-shadow: 0 12px 22px -10px rgba(63,143,107,.75); }
.e12-bp { position: absolute; left: 1540px; top: 66px; display: inline-flex; align-items: center; gap: 12px; padding: 10px 26px 12px 14px;
  border-radius: 999px; background: #5a63e8; color: #fff; font: 800 34px/1 var(--font); letter-spacing: -.02em; white-space: nowrap;
  box-shadow: 0 16px 30px -14px rgba(62,44,140,.6); opacity: 0; }
.e12-bp i { font-style: normal; width: 38px; height: 38px; border-radius: 50%; background: #fff; color: #5a63e8; display: grid;
  place-items: center; font: 800 36px/1 var(--font); }
/* ---------- recortes */
.e12-cell { position: absolute; }
.e12-fr { position: relative; border-radius: 14px; overflow: hidden; }
.e12-cell .e12-fr, .e12-hw .e12-fr { box-shadow: 0 0 0 1.5px #e3dccf, 0 2px 0 rgba(30,34,41,.03), 0 22px 40px -22px rgba(30,34,41,.30); }
.e12-cell .e12-fr { transition: none; }
.e12-fr.fade::after { content: ""; position: absolute; right: 0; top: 0; bottom: 0; width: 110px; background: linear-gradient(to right, rgba(255,255,255,0), #fff 85%); }
.e12-mk { position: absolute; border-radius: 10px; opacity: 0; }
.e12-mk.amb { border: 4px solid #d98a1c; background: rgba(217,138,28,.13); }
.e12-mk.ver { border: 4px solid #3f8f6b; background: rgba(63,143,107,.10); }
.e12-tag { position: absolute; left: 18px; top: -22px; display: inline-flex; align-items: center; gap: 9px; padding: 7px 16px 8px 10px;
  border-radius: 999px; color: #fff; white-space: nowrap; opacity: 0; z-index: 3; }
.e12-tag svg { display: block; flex: none; }
.e12-tag b { font: 800 24px/1 var(--font); letter-spacing: -.01em; }
.e12-tag.amb { background: #d98a1c; box-shadow: 0 0 0 4px #f6f3ec, 0 10px 18px -8px rgba(217,138,28,.7); }
.e12-cell.d .e12-tag { left: auto; right: 18px; }
.e12-tag.ver { background: #3f8f6b; box-shadow: 0 0 0 4px #f6f3ec, 0 10px 18px -8px rgba(63,143,107,.7); }
.e12-tag.ver b { font: 700 23px/1 var(--mono); letter-spacing: -.02em; }
/* ---------- parte 2 · la fórmula */
.e12-ft { position: absolute; left: 96px; top: 50px; font: 800 104px/1 var(--font); letter-spacing: -.035em; word-spacing: .06em; color: var(--ink);
  white-space: nowrap; opacity: 0; }
.e12-ft em { font-style: normal; color: #5a63e8; }
.e12-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 32px;
  box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 26px 50px -22px rgba(52,58,150,.26); opacity: 0; }
.e12-hueco { position: absolute; top: 232px; width: 500px; height: 360px; border: 4px dashed #ddd5c6; border-radius: 32px; opacity: 0; }
.e12-hueco.r { left: 210px; top: 690px; width: 1190px; height: 320px; }
.e12-t { top: 232px; width: 500px; height: 360px; padding: 34px 32px 0; }
.e12-ch { display: flex; align-items: center; gap: 18px; white-space: nowrap; }
.e12-ch b { font: 800 52px/1 var(--font); letter-spacing: -.03em; word-spacing: .06em; color: var(--ink); }
.e12-cic { width: 88px; height: 88px; flex: none; border-radius: 28px; display: grid; place-items: center; }
.e12-cic svg { display: block; }
.e12-cic.ia { background: #fbeee8; color: #d77757; }
.e12-cic.ctx { background: #e3f1ea; color: #3f8f6b; }
.e12-cic.pr { background: #eceeff; color: #5a63e8; }
.e12-cic.pr b { font: 700 56px/1 var(--mono); margin-top: -4px; }
.e12-cuer { display: flex; flex-wrap: wrap; gap: 12px 12px; margin-top: 30px; }
.e12-cuer.ia { flex-direction: column; align-items: center; gap: 16px; margin-top: 22px; }
.e12-clw { transform-origin: 50% 100%; }
.e12-clw .clawd { display: block; }
.e12-mm { padding: 8px 22px 10px; border-radius: 999px; background: #f1ede5; color: #5d6270; font: 700 28px/1 var(--font); letter-spacing: -.01em; }
.e12-fc { display: inline-flex; align-items: center; gap: 8px; height: 50px; padding: 0 18px 0 12px; border-radius: 14px; background: #eef6f1;
  color: #2f6e52; font: 700 25px/1 var(--mono); letter-spacing: -.03em; white-space: nowrap; opacity: 0; }
.e12-fc svg { display: block; flex: none; }
.e12-pz { display: inline-flex; align-items: center; gap: 10px; height: 54px; padding: 0 22px 0 16px; border-radius: 999px; background: #f6f5fb;
  border: 2px solid #ebe8f4; color: var(--ink); font: 800 28px/1 var(--font); letter-spacing: -.02em; white-space: nowrap; opacity: 0; }
.e12-pz i { width: 18px; height: 18px; border-radius: 50%; background: var(--c); }
.e12-op { position: absolute; width: 76px; height: 76px; margin: -38px 0 0 -38px; border-radius: 50%; background: #1e2229; color: #fff;
  font: 800 62px/72px var(--font); text-align: center; box-shadow: 0 0 0 6px #f6f3ec, 0 14px 24px -10px rgba(30,34,41,.5); opacity: 0; z-index: 5; }
.e12-op.eq { margin: -38px 0 0 0; background: #3f8f6b; box-shadow: 0 0 0 6px #f6f3ec, 0 14px 24px -10px rgba(63,143,107,.7); }
.e12-res { left: 210px; top: 690px; width: 1190px; height: 320px; display: flex; align-items: center; gap: 34px; padding: 0 30px 0 44px;
  border: 3px solid #3f8f6b; background: #fbfdfb; box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 30px 56px -24px rgba(63,143,107,.45); }
.e12-ok { width: 128px; height: 128px; flex: none; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 16px 30px -12px rgba(63,143,107,.75); }
.e12-ok svg { display: block; }
.e12-rx { display: flex; flex-direction: column; gap: 22px; flex: 1; }
.e12-rx b { font: 800 84px/.98 var(--font); letter-spacing: -.035em; color: var(--ink); }
.e12-lista { align-self: flex-start; display: inline-flex; align-items: center; gap: 10px; padding: 9px 20px 10px 14px; border-radius: 999px;
  background: #e3f1ea; color: #2f6e52; font: 800 28px/1 var(--font); letter-spacing: -.01em; white-space: nowrap; opacity: 0; }
.e12-lista svg { display: block; }
.e12-hw { flex: none; }
'''

escribir("v2_12_comparar", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS4 + CSS_PROPIO)
