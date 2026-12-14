import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 02 · Bienvenida: "Día 5 · Orquestación de agentes en paralelo" y adelanto de la clase en tres tarjetas (estilo de la 02 del Día 4):
# el plan real de run1 (acortado: Fase 1 con los tres agentes y sus carpetas, Fase 2 revisor, "¿Lo lanzo así?") → 3 agentes a la vez
# (tiempos reales de agentes_run2: 1m 36s · 2m 35s · 1m 20s) → revisor: Agent(Segunda revisión contra brief) y lo que coincide con el
# brief según el resumen real de run3 (precios, políticas, forma de reservar). Clawd cae sobre el revisor.
from componentes import *  # noqa

DUR = 11.0
CW_IN, CH_IN = 448, 462

CHECK = ('<svg width="20" height="20" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="5" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')


def cabeza(txt):
    return f'<div class="b5-fh"><span class="b5-bu">{burst(20, "#d77757")}</span>{txt}</div>'


# ---- 1 · el plan (run1, acortado; mismo texto)
FILAS = [("Web", "entrega/web/", "#d9653b"), ("Instagram", "entrega/instagram/", "#c98a17"), ("WhatsApp", "entrega/whatsapp/", "#3f8f6b")]
PLAN = (f'<div class="b5-doc">{cabeza("Claude Code")}<div class="b5-src">'
        '<div class="b5-ln hd">## Plan</div>'
        '<div class="b5-ln"><b>Fase 1: tres agentes en paralelo.</b></div>'
        '<div class="b5-tab">' + '<div class="b5-tr th"><span>Agente</span><span>Carpeta</span></div>'
        + "".join(f'<div class="b5-tr" style="--c:{c}"><span><b>{a}</b></span><span>{b}</span></div>' for a, b, c in FILAS) + '</div>'
        '<div class="b5-ln"><b>Fase 2: revisor.</b></div>'
        '<div class="b5-ln q">¿Lo lanzo así?</div>'
        '</div></div>')

# ---- 2 · tres agentes a la vez
AG = [("Web", "1m 36s", 96, "#d9653b"), ("Instagram", "2m 35s", 155, "#e2a535"), ("WhatsApp", "1m 20s", 80, "#3f8f6b")]
agentes = "".join(
    f'<div class="b5-ag" id="b5-ag{k}"><div class="b5-acl">{clawd(f"a5{k}", 6)}</div>'
    f'<div class="b5-ai"><div class="b5-at"><b>{n}</b><span class="b5-tm" id="b5-tm{k}">{t}</span></div>'
    f'<div class="b5-bar"><i id="b5-bf{k}" style="background:{c}"></i></div></div>'
    f'<span class="b5-ok" id="b5-ok{k}">{CHECK}</span></div>'
    for k, (n, t, s, c) in enumerate(AG))
EQUIPO = f'<div class="b5-eq">{agentes}<div class="b5-tot" id="b5-tot"><span>a la vez</span><b>2 min 44 s</b></div></div>'

# ---- 3 · revisor (run3: "Los datos, precios, políticas y la forma de reservar coinciden con el brief")
REV_ITEMS = ["Precios", "Políticas", "Forma de reservar"]
REV = (f'<div class="b5-doc">{cabeza("Claude Code")}<div class="b5-src rv">'
       '<div class="b5-ln"><span class="b5-dot">⏺</span> <b>Agent</b>(Segunda revisión contra brief)</div>'
       '<div class="b5-ln g">  ⎿  Done (7 tool uses · 2m 06s)</div></div>'
       '<div class="b5-rv">' + "".join(f'<div class="b5-ri" id="b5-ri{k}"><span class="b5-rc">{CHECK}</span>{t}</div>' for k, t in enumerate(REV_ITEMS))
       + '<div class="b5-pill" id="b5-pill">Coincide con el brief</div></div></div>')


def flecha(i):
    return (f'<div class="b5-fl" id="b5-fl{i}"><svg width="70" height="36" viewBox="0 0 70 36"><path id="b5-p{i}" d="M4 18H58M46 6l14 12-14 12" '
            f'fill="none" stroke="#d9653b" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


cuerpo = escena("s2", 0, DUR, f'''
  <div class="b5-tit" id="b5-tit">
    <div class="kicker" id="b5-k">AI CHALLENGE · 30 DÍAS</div>
    <div class="big" id="b5-d">Día 5</div>
    <div class="sub b5-s" id="b5-s">Orquestación de <span class="accent">agentes en paralelo</span></div>
  </div>
  <div class="b5-fila" id="b5-fila">
    <div class="b5-c" id="b5-c0"><div class="b5-de">El plan</div>{PLAN}</div>
    {flecha(0)}
    <div class="b5-c" id="b5-c1"><div class="b5-de">3 agentes a la vez</div>{EQUIPO}</div>
    {flecha(1)}
    <div class="b5-c" id="b5-c2"><div class="b5-de verde">Revisor</div>{REV}
      <div class="b5-cl" id="b5-cl">{clawd("ck5", 9)}</div></div>
  </div>''', grafica=True)

CSS = f"""
.b5-tit {{ position: absolute; left: 0; right: 0; top: 64px; display: flex; flex-direction: column; align-items: center; gap: 14px; }}
.b5-tit .big {{ font-size: 150px; line-height: 1; }}
.b5-s {{ font-size: 64px; font-weight: 800; letter-spacing: -.02em; }}
.b5-fila {{ position: absolute; left: 0; right: 0; top: 270px; bottom: 50px; display: flex; align-items: center; justify-content: center; gap: 26px; }}
.b5-c {{ position: relative; flex: none; width: {CW_IN + 52}px; padding: 24px 26px 26px; border-radius: 22px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .07); }}
.b5-de {{ font-size: 22px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #d9653b; margin-bottom: 16px; }}
.b5-de.verde {{ color: #3f8f6b; }}
.b5-doc {{ position: relative; height: {CH_IN}px; overflow: hidden; border-radius: 12px; background: #fafaf8; border: 1px solid #e7e4dd; }}
.b5-fh {{ display: flex; align-items: center; gap: 10px; height: 46px; padding: 0 16px; background: #fff; border-bottom: 1px solid #e7e4dd;
  font: 700 19px var(--font); color: var(--ink); }}
.b5-bu {{ display: grid; place-items: center; }}
.b5-bu svg {{ display: block; }}
.b5-src {{ padding: 18px 20px; font-family: "DejaVu Sans Mono", Menlo, monospace; font-size: 19px; line-height: 1.5; color: #2a2d33; }}
.b5-src.rv {{ font-size: 16.5px; padding: 18px 16px 10px; }}
.b5-ln {{ margin-bottom: 8px; white-space: pre; }}
.b5-ln.hd {{ color: #1e2229; font-weight: 700; }}
.b5-ln.q {{ margin-top: 14px; color: #1e2229; font-weight: 700; }}
.b5-ln.g {{ color: #6f6f6f; }}
.b5-dot {{ color: #2c7a39; }}
.b5-tab {{ margin: 10px 0 16px; border: 1px solid #ddd8ce; border-radius: 8px; overflow: hidden; }}
.b5-tr {{ display: grid; grid-template-columns: 140px 1fr; height: 50px; align-items: center; border-top: 1px solid #e7e2d8; font-size: 18px; }}
.b5-tr:first-child {{ border-top: 0; }}
.b5-tr span {{ padding: 0 12px; white-space: nowrap; }}
.b5-tr b {{ color: var(--c); }}
.b5-tr.th {{ background: #f1ede5; font-weight: 700; color: #5a5f68; height: 42px; }}
/* equipo */
.b5-eq {{ height: {CH_IN}px; display: flex; flex-direction: column; justify-content: center; gap: 22px; padding: 0 6px; }}
.b5-ag {{ position: relative; display: flex; align-items: center; gap: 18px; padding: 18px 20px; border-radius: 18px; background: #fafaf8; border: 1px solid #ebe6dc; }}
.b5-acl .clawd {{ display: block; }}
.b5-ai {{ flex: 1; }}
.b5-at {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px; }}
.b5-at b {{ font: 800 28px var(--font); letter-spacing: -.02em; }}
.b5-tm {{ font: 600 20px "DejaVu Sans Mono", Menlo, monospace; color: #5a5f68; }}
.b5-bar {{ height: 16px; border-radius: 8px; background: #ece6da; overflow: hidden; }}
.b5-bar i {{ display: block; height: 100%; border-radius: 8px; transform-origin: 0 50%; transform: scaleX(0); }}
.b5-ok {{ position: absolute; right: -12px; top: -12px; width: 38px; height: 38px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 4px #fff; }}
.b5-ok svg {{ display: block; }}
.b5-tot {{ display: flex; align-items: baseline; justify-content: center; gap: 14px; margin-top: 6px; }}
.b5-tot span {{ font: 700 26px var(--font); color: #5a5f68; }}
.b5-tot b {{ font: 800 44px var(--font); letter-spacing: -.02em; color: #3f8f6b; }}
/* revisor */
.b5-rv {{ padding: 4px 22px 0; }}
.b5-ri {{ display: flex; align-items: center; gap: 18px; height: 70px; font: 800 32px var(--font); letter-spacing: -.02em; border-bottom: 2px solid #efe9de; }}
.b5-rc {{ width: 40px; height: 40px; flex: none; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }}
.b5-rc svg {{ display: block; }}
.b5-pill {{ display: inline-block; margin-top: 26px; padding: 12px 24px; border-radius: 999px; background: #e2efe7; color: #2d6b50; font: 800 26px var(--font); }}
.b5-fl {{ flex: none; }}
.b5-cl {{ position: absolute; right: 30px; top: -72px; }}
.b5-cl .clawd {{ display: block; }}
"""
escribir("02_bienvenida", DUR, cuerpo, css_extra=CSS)
