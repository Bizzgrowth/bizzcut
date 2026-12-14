import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_03 · ¿Y si le das contexto? Tramo 37.93–53.50 del montaje (15.57 s). Gráfica → Chrome.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048 libre durante toda la escena).
#  0–5.9   "¿Y si le das contexto?": Clawd (el de la cocina) con cuatro huecos de contexto vacíos; "misma IA" (1.53)
#          y la tarjeta del objetivo, el mismo de antes (3.71).
#  5.9–8.1 Las cuatro tarjetas de archivo entran al nombrarlas: empresa.md (negocio) · tarifas.md · notas_reunion.md
#          (cliente) · propuesta_ejemplo.md (lo que necesitamos).
#  8.3–9.4 Las tarjetas viajan a Clawd, que las lee (✻ Thinking…).
#  9.4–    Chrome se abre desde Clawd con la propuesta real de Casa Marea (captura assets/bg_propuesta-casa-marea.png);
#          leve zoom a la portada (10.5) y sello ✓ "lista para enviar" (12.85), quieto hasta el final.
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 15.57

# ------------------------------------------------------------------ íconos
MD = ('<svg width="64" height="40" viewBox="0 0 208 128"><rect x="5" y="5" width="198" height="118" rx="14" fill="none" '
      'stroke="currentColor" stroke-width="12"/><path d="M30 98V30h20l20 25 20-25h20v68H90V59L70 84 50 59v39zm125 0l-30-33h20V30h20v35h20z" '
      'fill="currentColor"/></svg>')
DIANA = (f'<svg width="64" height="64" viewBox="0 0 48 48"><circle cx="24" cy="24" r="20" fill="none" stroke="{ACENTO}" stroke-width="4"/>'
         f'<circle cx="24" cy="24" r="12" fill="none" stroke="{ACENTO}" stroke-width="4"/><circle cx="24" cy="24" r="4.5" fill="{ACENTO}"/></svg>')
CHECK = ('<svg width="64" height="64" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="3.6" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ los cuatro archivos de bizzgrowth/
ARCHIVOS = [("empresa.md", "el negocio"), ("tarifas.md", "las tarifas"),
            ("notas_reunion.md", "el cliente"), ("propuesta_ejemplo.md", "lo que necesitamos")]
# huecos por llenar (fotograma 0): ícono MD tenue, renglones vacíos y su número
huecos = "".join(f'<div class="e03-slot" id="e03-h{k}"><div class="e03-si">{MD}</div><div class="e03-sb"><i></i><i></i></div>'
                 f'<b class="e03-sn">{k + 1}</b></div>' for k in range(4))
tarjetas = "".join(
    f'<div class="e03-f" id="e03-f{k}"><div class="e03-fi">{MD}</div><div class="e03-ft"><b>{a}</b><span>{q}</span></div>'
    '</div>'
    for k, (a, q) in enumerate(ARCHIVOS))

# ------------------------------------------------------------------ gráfica
GRAFICA = f'''
<div class="e03-g" id="e03-g">
  <div class="e03-t">¿Y si le das <em>contexto</em>?</div>
  <div class="e03-col">{huecos}{tarjetas}</div>
  <div class="e03-objw"><div class="e03-obj" id="e03-obj">{DIANA}<div><span>OBJETIVO</span><b>Propuesta para el hotel</b></div></div></div>
  <div class="e03-clw" id="e03-clw">{clawd("e03-cl", 39)}</div>
  <div class="e03-ia" id="e03-ia">misma IA</div>
  <div class="e03-spw" id="e03-spw">{spinner("e03-sp", "Thinking…")}</div>
</div>'''

# ------------------------------------------------------------------ Chrome con la propuesta real
URL = f"file:///Users/dayanne/Documents/{CARPETA}/propuestas/propuesta-casa-marea.html"
CH = chrome("e03-ch", URL, pagina_img("e03-pg", PROPUESTA_CM, 1536), "Propuesta · Casa Marea", "B")
CHROME = f'<div class="e03-l2" id="e03-l2">{pantalla("e03-c2", barra("e03-b2", "Chrome") + app(CH))}</div>'

SELLO = (f'<div class="e03-sello" id="e03-sello"><div class="e03-sc">{CHECK}</div>'
         f'<div class="e03-st"><b>lista</b><span>para enviar</span></div></div>')

CUERPO = GRAFICA + CHROME + SELLO

CSS_PROPIO = f'''
.e03-g {{ position: absolute; inset: 0; }}
.e03-t {{ position: absolute; left: 96px; top: 50px; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.04;
  color: var(--ink); white-space: nowrap; }}
.e03-t em {{ font-style: normal; color: {VERDE}; }}
/* columna de contexto: huecos vacíos y tarjetas de archivo (y 210–926) */
.e03-col {{ position: absolute; left: 96px; top: 210px; width: 720px; height: 716px; }}
.e03-slot, .e03-f {{ position: absolute; left: 0; width: 720px; height: 164px; border-radius: 28px; box-sizing: border-box; }}
#e03-h0, #e03-f0 {{ top: 0; }} #e03-h1, #e03-f1 {{ top: 184px; }} #e03-h2, #e03-f2 {{ top: 368px; }} #e03-h3, #e03-f3 {{ top: 552px; }}
.e03-slot {{ border: 4px dashed #d3cab8; background: rgba(255,255,255,.45); display: flex; align-items: center; gap: 30px; padding: 0 40px 0 26px; }}
.e03-si {{ width: 112px; height: 112px; flex: none; border-radius: 26px; background: #ece6da; color: #c9bfac; display: grid; place-items: center; }}
.e03-si svg, .e03-fi svg {{ display: block; width: 78px; height: 48px; }}
.e03-sb {{ display: flex; flex-direction: column; gap: 18px; }}
.e03-sb i {{ display: block; width: 320px; height: 24px; border-radius: 12px; background: #ebe5d9; }}
.e03-sb i + i {{ width: 220px; }}
.e03-sn {{ margin-left: auto; font: 800 66px var(--font); color: #ddd5c6; line-height: 1; }}
.e03-f {{ display: flex; align-items: center; gap: 30px; padding: 0 36px 0 26px; background: #fff; border: 2px solid #ebe5da;
  box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 26px 50px -22px rgba(62,44,140,.26); opacity: 0; }}
.e03-fi {{ width: 112px; height: 112px; flex: none; border-radius: 26px; background: #e8f3ee; color: {VERDE}; display: grid; place-items: center; }}
.e03-ft {{ display: flex; flex-direction: column; gap: 8px; min-width: 0; }}
.e03-ft b {{ font: 700 40px var(--mono); letter-spacing: -.02em; color: var(--ink); white-space: nowrap; line-height: 1.1; }}
.e03-ft span {{ font: 700 31px var(--font); color: {VERDE}; white-space: nowrap; }}
/* objetivo y Clawd (columna centrada en x 1200; Clawd va de x 986 a 1415, fuera de la esquina BR) */
.e03-objw {{ position: absolute; left: 870px; width: 660px; top: 210px; display: flex; justify-content: center; }}
.e03-obj {{ display: flex; align-items: center; gap: 24px; padding: 26px 40px 26px 30px;
  background: #fff; border: 2px solid #e6e3f3; border-radius: 30px; box-shadow: 0 26px 50px -22px rgba(62,44,140,.26); opacity: 0; white-space: nowrap; }}
.e03-obj svg {{ display: block; width: 76px; height: 76px; }}
.e03-obj div {{ display: flex; flex-direction: column; gap: 6px; }}
.e03-obj span {{ font: 800 24px var(--font); letter-spacing: .16em; color: #4a52c9; }}
.e03-obj b {{ font: 800 44px var(--font); letter-spacing: -.02em; color: var(--ink); line-height: 1.05; }}
.e03-clw {{ position: absolute; left: 986px; top: 430px; z-index: 4; }}
.e03-clw .clawd {{ display: block; }}
.e03-ia {{ position: absolute; left: 870px; width: 660px; top: 768px; text-align: center; font: 800 44px var(--font); letter-spacing: -.02em;
  color: {CLAWD}; opacity: 0; white-space: nowrap; }}
.e03-spw {{ position: absolute; left: 870px; width: 660px; top: 770px; display: flex; justify-content: center; opacity: 0; }}
.e03-spw .spin {{ font: 500 40px var(--mono); gap: 14px; color: {CLAWD}; }}
.e03-spw .sgw {{ width: 28px; height: 48px; }}
/* Chrome (se abre desde Clawd) */
.e03-l2 {{ position: absolute; inset: 0; overflow: hidden; opacity: 0; z-index: 10; }}
.e03-l2 .ch-page {{ background: #07080c; }}
/* sello */
.e03-sello {{ position: absolute; left: 1430px; top: 330px; z-index: 20; display: flex; align-items: center; gap: 22px; padding: 20px 40px 20px 20px;
  background: #fff; border: 4px solid {VERDE}; border-radius: 999px; box-shadow: 0 24px 50px -18px rgba(0,0,0,.55); opacity: 0; white-space: nowrap; }}
.e03-sc {{ width: 92px; height: 92px; border-radius: 50%; background: {VERDE}; display: grid; place-items: center; }}
.e03-sc svg {{ display: block; }}
.e03-st {{ display: flex; flex-direction: column; line-height: 1; gap: 6px; }}
.e03-st b {{ font: 800 52px var(--font); letter-spacing: -.03em; color: {VERDE}; }}
.e03-st span {{ font: 800 32px var(--font); letter-spacing: -.01em; color: var(--ink); }}
'''

escribir("v2_03_contexto", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS4 + CSS_PROPIO)
