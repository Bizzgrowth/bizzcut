import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 06 · Momento wow: el equipo trabajando (bloque 6 del guion, 06:00–07:30) · sigue de 05 (11:52), "Dale." ya escrito.
# Enter → los tres Agent aparecen casi juntos (orden y desfase reales: web, Instagram +9 s, WhatsApp +18 s) → cada fila muestra
# la herramienta real que está usando (agentes_run2/*.jsonl, rutas relativas) mientras el explorador se llena en el orden real
# (web/index.html, web/styles.css, whatsapp/guia…, instagram/calendario…) → Done con sus números reales (1m 36s · 1m 20s ·
# 2m 35s) → el reloj del spinner se queda en 2m 44s → tarjeta: "A la vez 2 min 44 s" frente a "Uno por uno 5 min 31 s"
# (barras con los tiempos reales) y, al lado, el recorte del transcript con los tres Done.
# Tiempo comprimido: 1 s de la corrida real = 0,19 s de video (el contador del spinner muestra el tiempo real).
import runpy

_C = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "04_proyecto.py"), run_name="d5_comun")
globals().update({k: v for k, v in _C.items() if not k.startswith("__")})

DUR = 54
HORA = "11:52"

ENTRADA = entrada(f'<div class="tr" id="in-dale">❯ {DALE}<span class="caret"></span></div>')
fmt = lambda v: f"{v}s" if v < 60 else f"{v // 60}m {v % 60:02d}s"  # noqa: E731
SPIN = spin_block(["Thinking…", "Orchestrating…"], timer=True).replace(
    '<span id="sp-tm">0s</span>', '<span id="sp-tm">' + "".join(f'<span class="tm{"" if v == 0 else " h"}" id="tm-{v}">{fmt(v)}</span>' for v in range(165)) + '</span>')
assert 'id="tm-164"' in SPIN
TRANS = ('<div id="flow"><div class="fbox" id="fbox"></div>' + "".join(f'<div class="fbox ok" id="fb-{g}"></div>' for g, *_ in AG) + banner() + usuario("u1", PEDIDO, oculto=False) + LEE_HECHO + plan(oculto=False)
         + usuario("u2", [DALE]) + equipo() + SPIN + ENTRADA + '</div>')
VS = armar_vs(arbol(abierta=True), editor_md("br", "brief_hotel.md", BRIEF), tab("tb-br", "brief_hotel.md") + TABS_R, TRANS, modo="max")

# ---------------------------------------------------------------- tarjeta final: a la vez frente a uno por uno (tiempos reales)
ESC = 1560 / 331          # px por segundo real en las barras (331 s = 5 min 31 s ocupa 1560 px)
BARRAS = [("web", "Web", 0, 96, "1m 36s", "#d9653b"), ("ig", "Instagram", 9, 155, "2m 35s", "#e2a535"),
          ("wa", "WhatsApp", 18, 80, "1m 20s", "#3f8f6b")]


def barra(bid, nombre, x0, dur, txt, color):
    tinta = "#3a2a05" if color == "#e2a535" else "#fff"
    return (f'<div class="eq-bar" id="{bid}" style="left:{x0 * ESC:.1f}px;width:{dur * ESC:.1f}px;background:{color};color:{tinta}">'
            f'<b>{nombre}</b><span>{txt}</span></div>')


def fila_g(fid, titulo, numero, barras, color):
    return (f'<div class="eq-gf" id="{fid}"><div class="eq-gh"><span class="eq-gt">{titulo}</span><span class="eq-gn" id="{fid}-n" style="color:{color}">{numero}</span></div>'
            f'<div class="eq-gp">{"".join(barras)}</div></div>')


PAR = [barra(f"bp-{b}", n, x, d, t, c) for b, n, x, d, t, c in BARRAS]
SEQ, acc = [], 0
for b, n, x, d, t, c in BARRAS:
    SEQ.append(barra(f"bs-{b}", n, acc, d, t, c))
    acc += d
EJE = "".join(f'<span class="eq-tk" style="left:{m * 60 * ESC:.1f}px">{m} min</span>' for m in range(6))
# recorte del transcript real: los tres Done, uno por columna
RECORTE = ('<div class="eq-rec" id="rec">'
           + "".join(f'<div class="eq-rc"><div><span class="ok">⏺</span> <b>Agent</b>({d})</div><div class="g">⎿ {h}</div></div>' for _, d, _, h in AG)
           + '</div>')
TARJETA = ('<div class="cmp" id="cmp"><div class="cmp-in">' + RECORTE
           + '<div class="eq-gw">' + fila_g("ga", "Los tres a la vez", "2 min 44 s", PAR, "#3f8f6b")
           + fila_g("gb", "Uno por uno", "5 min 31 s", SEQ, "#1e2229")
           + f'<div class="eq-eje">{EJE}</div><div class="eq-corte" id="corte" style="left:{164 * ESC:.1f}px"></div></div>'
           + '</div></div>')

cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CURSOR("cur")) + TARJETA)

CSS = CSS_COMUN + """
#in-vacio { display: none; }
#u1, #plan { display: block; }
/* tarjeta */
.cmp { position: absolute; inset: 0; background: var(--ground); opacity: 0; z-index: 40; }
.cmp-in { position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: center; align-items: center; gap: 46px; }
.eq-rec { display: flex; gap: 16px; }
.eq-rc { background: #fff; border-radius: 16px; padding: 16px 20px; box-shadow: 0 0 0 1px rgba(60,45,30,.12), 0 8px 24px rgba(60,45,30,.07);
      font: 26px/40px var(--mono); color: #3b3b3b; white-space: pre; opacity: 0; }
.eq-rc .ok { color: #2c7a39; } .eq-rc .g { color: #6f6f6f; padding-left: 1ch; }
.eq-gw { position: relative; width: 1560px; }
.eq-gf { margin-bottom: 30px; }
.eq-gh { display: flex; align-items: baseline; gap: 28px; margin-bottom: 14px; }
.eq-gt { font: 700 40px var(--font); color: #5a5f68; }
.eq-gn { font: 800 84px/1 var(--font); letter-spacing: -.02em; opacity: 0; }
.eq-gp { position: relative; height: 196px; border-left: 3px solid #c9c2b5; }
#ga .eq-bar:nth-child(1) { top: 0; } #ga .eq-bar:nth-child(2) { top: 66px; } #ga .eq-bar:nth-child(3) { top: 132px; }
#gb .eq-gp { height: 62px; }
#gb .eq-bar { top: 0; }
.eq-bar { position: absolute; height: 60px; border-radius: 12px; display: flex; align-items: center; justify-content: space-between;
       padding: 0 20px; font: 600 27px var(--font); white-space: nowrap; overflow: hidden; transform-origin: 0 50%; transform: scaleX(0); }
.eq-bar b { font-weight: 800; } .eq-bar span { opacity: .95; }
.eq-eje { position: relative; height: 40px; border-top: 3px solid #c9c2b5; }
.eq-tk { position: absolute; top: 8px; transform: translateX(-50%); font: 600 24px var(--font); color: #8b8478; }
.eq-tk:first-child { transform: none; }
.eq-corte { position: absolute; top: 112px; bottom: 40px; width: 0; border-left: 4px dashed #3f8f6b; opacity: 0; }
"""
escribir("06_equipo", DUR, cuerpo, css_extra=CSS)
