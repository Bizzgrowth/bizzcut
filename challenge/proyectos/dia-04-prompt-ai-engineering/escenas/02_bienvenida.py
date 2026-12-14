# 02 · Bienvenida: "Día 4 · Prompt and AI engineering" y adelanto de la clase en tres tarjetas:
# notas de la reunión (nodo-digital/notas_reunion.md, acortado) → la propuesta real (assets/propuesta-casa-marea.png)
# → CLAUDE.md (nodo-digital/CLAUDE.md, acortado). Clawd cae sobre el CLAUDE.md. Mismo estilo que la 02 del Día 3.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa
import html as _h

DUR = 11.0

# ---- tarjetas: misma cáscara (etiqueta + contenido de 448 x 500)
CW_IN, CH_IN = 448, 500

# propuesta-casa-marea.png mide 3072 x 7316; la hoja real va de x=716 a 2355 (1640 px) y empieza en y=80.
K = CW_IN / 1640
IMG = (f'<img src="assets/propuesta-casa-marea.png" alt="" '
       f'style="width:{3072 * K:.1f}px;margin-left:{-716 * K:.1f}px;margin-top:{-80 * K:.1f}px" />')


def md(lineas):
    """Fuente markdown con los colores de VS Code Light+ (encabezados #800000, viñetas #0451a5)."""
    out = []
    for k, ln in enumerate(lineas):
        t = _h.escape(ln)
        if ln.startswith("#"):
            cls = "hd"
        elif ln.startswith("- "):
            cls, t = "li", f'<i>-</i> {t[2:]}'
        elif ln[:2].rstrip(".").isdigit():
            n, resto = t.split(" ", 1)
            cls, t = "li", f'<i>{n}</i> {resto}'
        else:
            cls = ""
        t = t.replace("**", "")
        out.append(f'<div class="b4-ln {cls}">{t}</div>')
    return "".join(out)


# textos reales (acortados, sin inventar) de nodo-digital/notas_reunion.md
NOTAS = md([
    "# Notas · Llamada con Casa Marea Hotel Boutique",
    "## El hotel",
    "- Hotel boutique de 14 habitaciones en Getsemaní, Cartagena.",
    "## Situación actual",
    "- Cerca del 70 % de las reservas llegan por Booking.",
    "## Lo que quieren",
    "- Lista antes del 15 de diciembre.",
])
# textos reales (acortados) de nodo-digital/CLAUDE.md
CLAUDE = md([
    "# Nodo Digital · Propuestas comerciales",
    "## Reglas",
    "1. Los precios salen solo de tarifas.md.",
    "2. Nunca ofrezcas servicios que no vendemos.",
    "3. Si te falta información, pregunta antes de escribir.",
    "4. No prometas nada que no esté en las notas de la reunión.",
])


def doc(nombre, cuerpo):
    return (f'<div class="b4-doc"><div class="b4-fh"><span class="b4-md">M↓</span>{nombre}</div>'
            f'<div class="b4-src">{cuerpo}</div><div class="b4-fade"></div></div>')


def flecha(i):
    return (f'<div class="b4-fl" id="b4-fl{i}"><svg width="70" height="36" viewBox="0 0 70 36"><path id="b4-p{i}" d="M4 18H58M46 6l14 12-14 12" '
            f'fill="none" stroke="#d9653b" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


cuerpo = escena("s2", 0, DUR, f'''
  <div class="b4-tit" id="b4-tit">
    <div class="kicker" id="b4-k">AI CHALLENGE · 30 DÍAS</div>
    <div class="big" id="b4-d">Día 4</div>
    <div class="sub b4-s" id="b4-s"><span class="accent">Prompt</span> and AI engineering</div>
  </div>
  <div class="b4-fila" id="b4-fila">
    <div class="b4-c" id="b4-c0"><div class="b4-de">Notas de la reunión</div>{doc("notas_reunion.md", NOTAS)}</div>
    {flecha(0)}
    <div class="b4-c" id="b4-c1"><div class="b4-de">Propuesta</div><div class="b4-img" id="b4-img">{IMG}</div></div>
    {flecha(1)}
    <div class="b4-c b4-cm" id="b4-c2"><div class="b4-de verde">Memoria del proyecto</div>{doc("CLAUDE.md", CLAUDE)}
      <div class="b4-cl" id="b4-cl">{clawd("ck4", 9)}</div></div>
  </div>''', grafica=True)

CSS = f"""
.b4-tit {{ position: absolute; left: 0; right: 0; top: 64px; display: flex; flex-direction: column; align-items: center; gap: 14px; }}
.b4-tit .big {{ font-size: 150px; line-height: 1; }}
.b4-s {{ font-size: 64px; font-weight: 800; letter-spacing: -.02em; }}
.b4-fila {{ position: absolute; left: 0; right: 0; top: 270px; bottom: 50px; display: flex; align-items: center; justify-content: center; gap: 26px; }}
.b4-c {{ position: relative; flex: none; width: {CW_IN + 52}px; padding: 24px 26px 26px; border-radius: 22px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .07); }}
.b4-de {{ font-size: 22px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #d9653b; margin-bottom: 16px; }}
.b4-de.verde {{ color: #3f8f6b; }}
.b4-doc {{ position: relative; height: {CH_IN}px; overflow: hidden; border-radius: 12px; background: #f7f6f3; border: 1px solid #e7e4dd; }}
.b4-fh {{ display: flex; align-items: center; gap: 10px; height: 46px; padding: 0 16px; background: #fff; border-bottom: 1px solid #e7e4dd;
  font-family: "DejaVu Sans Mono", Menlo, monospace; font-size: 19px; font-weight: 700; color: var(--ink); }}
.b4-md {{ font-family: var(--font); font-size: 17px; font-weight: 800; color: #3a7bd5; letter-spacing: -.02em; }}
.b4-src {{ padding: 16px 18px; font-family: "DejaVu Sans Mono", Menlo, monospace; font-size: 20px; line-height: 1.45; color: #2a2d33; }}
.b4-ln {{ margin-bottom: 4px; }}
.b4-ln.hd {{ color: #800000; font-weight: 700; margin-top: 10px; }}
.b4-ln.hd:first-child {{ margin-top: 0; }}
.b4-ln.li {{ padding-left: 2ch; text-indent: -2ch; }}
.b4-ln.li i {{ font-style: normal; color: #0451a5; }}
.b4-fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 40px; background: linear-gradient(rgba(247,246,243,0), #f7f6f3); }}
.b4-img {{ position: relative; width: {CW_IN}px; height: {CH_IN}px; overflow: hidden; border-radius: 12px; border: 1px solid #e3e1db; background: #fff; }}
.b4-img img {{ display: block; }}
.b4-fl {{ flex: none; }}
.b4-cl {{ position: absolute; right: 30px; top: -72px; }}
.b4-cl .clawd {{ display: block; }}
"""
escribir("02_bienvenida", DUR, cuerpo, css_extra=CSS)
