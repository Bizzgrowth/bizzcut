import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 10 · Reto del Día 5 (Brief → Tareas independientes → En paralelo, #Día5) → mañana: Día 6 · Conecta tu segundo cerebro
# (Notion · Obsidian · Graphify), con Clawd conectado a las tres. Mismo estilo que la 10 del Día 4.
from componentes import *  # noqa

DUR = 12.0
FLECHA = ('<svg width="64" height="34" viewBox="0 0 70 36"><path d="M4 18H58M46 6l14 12-14 12" fill="none" stroke="#d9653b" '
          'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
BRIEF = (f'<svg width="60" height="60" viewBox="0 0 48 48"><path d="M10 4h20l10 10v28a2 2 0 0 1-2 2H10a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z" {S}/>'
         f'<path d="M30 4v10h10M15 24h18M15 31h18M15 38h11" {S}/></svg>')
TAREAS = (f'<svg width="60" height="60" viewBox="0 0 48 48"><rect x="5" y="6" width="16" height="16" rx="4" {S}/><rect x="27" y="6" width="16" height="16" rx="4" {S}/>'
          f'<rect x="16" y="27" width="16" height="16" rx="4" {S}/></svg>')
PARALELO = (f'<svg width="60" height="60" viewBox="0 0 48 48"><path d="M6 12h30M6 24h36M6 36h24" {S}/>'
            f'<circle cx="40" cy="12" r="3" fill="currentColor"/><circle cx="34" cy="36" r="3" fill="currentColor"/></svg>')


def tile(i, icono, color, txt, sub):
    return (f'<div class="r5-t" id="r5-t{i}"><span class="r5-ic" style="color:{color}">{icono}</span>'
            f'<div class="r5-tx"><b>{txt}</b><span class="r5-sub">{sub}</span></div></div>')


# ---- herramientas del Día 6 (íconos dibujados en plano; Notion con marca() del kit)
OBSIDIAN = ('<svg width="76" height="76" viewBox="0 0 48 48"><path d="M24 3l14 11-4 26-18 5-7-19z" fill="#7a5aa6"/>'
            '<path d="M24 3l-4 20 14 17 4-26z" fill="#9479c0"/><path d="M20 23l-11 3 7 19z" fill="#5f4588"/>'
            '<path d="M20 23l14 17-18 5z" fill="#6c4f99"/></svg>')
GRAPHIFY = ('<svg width="76" height="76" viewBox="0 0 48 48"><g stroke="#c9bfae" stroke-width="3" stroke-linecap="round">'
            '<path d="M12 14L26 24M26 24L38 12M26 24L36 37M26 24L13 36M12 14L13 36"/></g>'
            '<circle cx="12" cy="14" r="5.5" fill="#d9653b"/><circle cx="38" cy="12" r="4.5" fill="#e2a535"/><circle cx="26" cy="24" r="7" fill="#1e2229"/>'
            '<circle cx="36" cy="37" r="5" fill="#3f8f6b"/><circle cx="13" cy="36" r="4" fill="#d9653b"/></svg>')
HERR = [("Notion", marca("notion", 76)), ("Obsidian", OBSIDIAN), ("Graphify", GRAPHIFY)]
herr = "".join(f'<div class="r5-h" id="r5-h{k}"><span class="r5-hi">{ic}</span><b>{n}</b></div>' for k, (n, ic) in enumerate(HERR))
LINEAS = ('<svg class="r5-lines" id="r5-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="r5-ln{k}" d="" fill="none" stroke="#d9653b" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 11"/>' for k in range(3))
          + '</svg>')

cuerpo = escena("s10", 0, DUR, f'''
  <div class="layer" id="s10-a" style="gap:64px">
    <div class="kicker" id="s10-k">RETO DEL DÍA 5</div>
    <div class="r5-fila">
      {tile(0, BRIEF, "#d9653b", "Brief", "tu proyecto")}
      <div class="r5-sg" id="r5-s0">{FLECHA}</div>
      {tile(1, TAREAS, "#e2a535", "Tareas", "que no dependan entre sí")}
      <div class="r5-sg" id="r5-s1">{FLECHA}</div>
      {tile(2, PARALELO, "#3f8f6b", "En paralelo", "a la vez")}
    </div>
    <div class="r5-hash"><div class="big accent" id="s10-h">#Día5</div><div class="r5-cl" id="s10-cw">{clawd("ck10", 11)}</div></div>
  </div>
  {LINEAS}
  <div class="layer" id="s10-b" style="gap:24px">
    <div class="kicker ghostk" id="s10-bk">MAÑANA</div>
    <div class="big" id="s10-l1" style="font-size:150px;line-height:1">Día 6</div>
    <div class="sub r5-l2" id="s10-l2">Conecta tu <span class="accent">segundo cerebro</span></div>
    <div class="r5-herr" id="r5-herr"><div class="r5-hub" id="r5-hub">{clawd("ck6", 10)}</div>{herr}</div>
  </div>''', grafica=True)

CSS = """
.r5-fila { display: flex; align-items: center; gap: 28px; position: relative; z-index: 2; }
.r5-t { display: flex; align-items: center; gap: 22px; padding: 30px 40px; border-radius: 28px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .06); }
.r5-tx { display: flex; flex-direction: column; gap: 6px; }
.r5-tx b { font-size: 50px; font-weight: 800; letter-spacing: -.02em; line-height: 1.05; white-space: nowrap; }
.r5-sub { font-size: 24px; font-weight: 600; color: #7a7468; white-space: nowrap; }
.r5-ic { display: grid; place-items: center; }
.r5-ic svg { display: block; }
.r5-sg { display: grid; place-items: center; }
.r5-hash { position: relative; z-index: 1; display: flex; align-items: flex-end; gap: 40px; margin-left: 161px; }
.r5-hash .big { font-size: 130px; line-height: 1; }
.r5-cl { margin-bottom: 8px; }
.r5-cl .clawd, .r5-hub .clawd { display: block; }
.r5-l2 { font-size: 64px; font-weight: 800; letter-spacing: -.02em; }
.r5-herr { position: relative; display: flex; gap: 48px; margin-top: 250px; }
.r5-hub { position: absolute; left: 50%; top: -196px; margin-left: -55px; }
.r5-h { display: flex; align-items: center; gap: 22px; width: 380px; padding: 30px 34px; border-radius: 26px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .06); position: relative; z-index: 2; }
.r5-hi { display: grid; place-items: center; }
.r5-hi svg { display: block; }
.r5-h b { font-size: 50px; font-weight: 800; letter-spacing: -.025em; }
.r5-lines { position: absolute; left: 0; top: 0; z-index: 1; }
"""
escribir("10_reto_dia6", DUR, cuerpo, css_extra=CSS)
