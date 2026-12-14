import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 09 · Tres reglas (bloque 8, segunda parte, a cámara). Gráfica de apoyo para pantalla dividida, solo palabras clave:
#  0–11   Clawd director y su equipo (tres Clawd); "3 REGLAS" con tres renglones vacíos.
# 11–34   1 Brief compartido (brief_hotel.md → web · Instagram · WhatsApp) · 2 Tareas independientes, cada una con su carpeta
#         (entrega/web, entrega/instagram, entrega/whatsapp) · 3 Tú apruebas y revisas (Plan ✓ → Revisión ✓).
# 34–42   El equipo trabaja; remate "Tú diriges"; saltan. Calma.
from componentes import *  # noqa: E402,F403

DUR = 42

S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'


def ico_web(px):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><rect x="5" y="8" width="38" height="32" rx="5" {S}/>'
            f'<path d="M5 17h38" {S}/><circle cx="11" cy="12.6" r="1.6" fill="currentColor"/><circle cx="16.5" cy="12.6" r="1.6" fill="currentColor"/>'
            f'<path d="M12 25h16M12 31h10" {S}/></svg>')


def ico_ig(px):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><rect x="7" y="7" width="34" height="34" rx="10" {S}/>'
            f'<circle cx="24" cy="24" r="8" {S}/><circle cx="34" cy="14" r="2.1" fill="currentColor"/></svg>')


def ico_wa(px):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><path d="M24 6a18 18 0 0 0-15.6 27L6 42l9.3-2.4A18 18 0 1 0 24 6z" {S}/>'
            f'<path d="M17.5 15.5c-1.2 1.2-1.6 3.2-.4 5.6 1.8 3.6 5.2 7 8.8 8.8 2.4 1.2 4.4.8 5.6-.4l.8-.8-3.6-3-2 1.4c-1.8-.8-3.4-2.4-4.2-4.2l1.4-2-3-3.6z" '
            f'fill="currentColor"/></svg>')


FOLDER = ('<svg width="40" height="34" viewBox="0 0 48 40"><path d="M3 8a4 4 0 0 1 4-4h11l5 5h18a4 4 0 0 1 4 4v20a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4Z" '
          'fill="currentColor"/></svg>')
DOC = ('<svg width="96" height="116" viewBox="0 0 96 116"><path d="M8 4h58l26 26v78a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V8a4 4 0 0 1 4-4z" fill="#fff" '
       'stroke="#d9653b" stroke-width="4"/><path d="M66 4v22a4 4 0 0 0 4 4h22" fill="none" stroke="#d9653b" stroke-width="4"/>'
       '<path d="M20 48h52M20 62h52M20 76h36M20 90h46" stroke="#e8d8cc" stroke-width="6" stroke-linecap="round"/></svg>')
CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FL = ('<svg width="54" height="30" viewBox="0 0 70 36"><path d="M4 18H58M46 6l14 12-14 12" fill="none" stroke="#c9bfae" '
      'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

AG = [("Web", ico_web, "#d9653b", "#f8e3d8"), ("Instagram", ico_ig, "#c98a17", "#fbeed3"), ("WhatsApp", ico_wa, "#3f8f6b", "#e2efe7")]

V1 = (f'<div class="r-v1"><div class="r-doc" id="r-doc">{DOC}<span>brief_hotel.md</span></div>'
      f'<div class="r-fl" id="r-fl1">{FL}</div><div class="r-ags">'
      + "".join(f'<span class="r-ag" id="r-ag{k}" style="color:{c};background:{s}">{f(46)}</span>' for k, (n, f, c, s) in enumerate(AG))
      + '</div></div>')
CARPETAS = ["entrega/web", "entrega/instagram", "entrega/whatsapp"]
V2 = ('<div class="r-v2">' + "".join(f'<div class="r-fd" id="r-fd{k}"><span style="color:{c}">{FOLDER}</span>{d}</div>'
                                     for k, (d, (n, f, c, s)) in enumerate(zip(CARPETAS, AG))) + '</div>')
V3 = (f'<div class="r-v3"><div class="r-ch" id="r-ch0"><span class="r-ok" id="r-ok0">{CHECK}</span>Plan</div>'
      f'<div class="r-ch" id="r-ch1"><span class="r-ok" id="r-ok1">{CHECK}</span>Revisión</div></div>')

REGLAS = [("1", "Brief compartido", "", "#d9653b", V1),
          ("2", "Tareas independientes", "cada una con su carpeta", "#e2a535", V2),
          ("3", "Tú apruebas y revisas", "", "#3f8f6b", V3)]
cards = ""
for k, (n, t, sub, c, vis) in enumerate(REGLAS):
    sub_html = f'<span class="r-sub">{sub}</span>' if sub else ""
    cards += (f'<div class="r-row" style="top:{112 + k * 262}px">'
              f'<div class="r-ph" id="r-ph{k}"><span class="r-pn">{n}</span><i></i></div>'
              f'<div class="r-card" id="r-c{k}" style="--c:{c}"><span class="r-n" style="background:{c}">{n}</span>'
              f'<div class="r-tx"><b>{t}</b>{sub_html}</div>{vis}</div></div>')

team = "".join(f'<div class="r-tm" id="r-tm{k}" style="left:{95 + k * 130}px">{clawd(f"tm{k}", 10)}</div>' for k in range(3))
LINEAS = ('<svg class="r-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="r-ln{k}" d="" fill="none" stroke="#d9653b" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 11"/>' for k in range(3))
          + '</svg>')

CUERPO = f'''
  <div class="r-blk" id="r-blk">
  <div class="kicker r-k" id="r-k">3 REGLAS</div>
  {LINEAS}
  <div class="r-dir" id="r-dir">{clawd("dir", 20)}</div>
  {team}
  {cards}
  </div>
  <div class="r-fin" id="r-fin">Tú <span>diriges</span></div>
'''

CSS = '''
.r-k { position: absolute; left: 560px; top: 30px; font-size: 30px; padding: 13px 32px; opacity: 0; }
.r-dir { position: absolute; left: 170px; top: 330px; z-index: 3; opacity: 0; }
.r-dir .clawd, .r-tm .clawd { display: block; }
.r-tm { position: absolute; top: 690px; z-index: 3; opacity: 0; }
.r-lines { position: absolute; left: 0; top: 0; z-index: 1; }
.r-blk { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; }
.r-row { position: absolute; left: 560px; width: 1300px; height: 236px; }
.r-ph { position: absolute; inset: 0; border: 3px dashed #d8cfbf; border-radius: 28px; display: flex; align-items: center; gap: 30px; padding: 0 36px; opacity: 0; }
.r-pn { width: 112px; height: 112px; border-radius: 50%; border: 4px solid #d8cfbf; color: #b9b2a5; display: grid; place-items: center; font: 800 56px var(--font); flex: none; }
.r-ph i { display: block; width: 600px; height: 30px; border-radius: 13px; background: #ece5d8; }
.r-card { position: absolute; inset: 0; display: flex; align-items: center; gap: 34px; padding: 0 40px 0 36px; background: #fff; border: 3px solid var(--line);
  border-radius: 28px; box-shadow: 0 10px 30px rgba(60, 45, 30, .07); opacity: 0; }
.r-n { width: 112px; height: 112px; border-radius: 50%; color: #fff; display: grid; place-items: center; font: 800 60px var(--font); flex: none; }
.r-card:nth-child(n) .r-n { }
#r-c1 .r-n { color: #3a2a05; }
.r-tx { display: flex; flex-direction: column; gap: 6px; }
.r-tx b { font: 800 74px var(--font); letter-spacing: -.035em; line-height: 1.02; white-space: nowrap; }
.r-sub { font: 700 40px var(--font); color: #6b6458; white-space: nowrap; }
#r-c1 .r-tx b { font-size: 62px; }
/* visuales */
.r-v1, .r-v2, .r-v3 { margin-left: auto; display: flex; align-items: center; gap: 18px; }
.r-doc { display: flex; flex-direction: column; align-items: center; gap: 4px; }
.r-doc svg { display: block; width: 96px; height: 116px; }
.r-doc span { font: 600 26px "DejaVu Sans Mono", Menlo, monospace; color: #5a5f68; }
.r-fl svg { display: block; }
.r-ags { display: flex; flex-direction: column; gap: 8px; }
.r-ag { width: 64px; height: 64px; border-radius: 16px; display: grid; place-items: center; }
.r-ag svg { display: block; }
.r-v2 { flex-direction: column; align-items: flex-start; gap: 8px; }
.r-fd { display: flex; align-items: center; gap: 14px; height: 64px; padding: 0 20px 0 14px; border-radius: 14px; background: #f6f2ea;
  font: 600 28px "DejaVu Sans Mono", Menlo, monospace; color: #2a2d33; white-space: nowrap; }
.r-fd svg { display: block; }
.r-v3 { flex-direction: column; align-items: flex-start; gap: 12px; }
.r-ch { display: flex; align-items: center; gap: 16px; height: 84px; padding: 0 32px 0 12px; border-radius: 999px; background: #f6f2ea;
  font: 800 42px var(--font); letter-spacing: -.02em; white-space: nowrap; }
.r-ok { width: 62px; height: 62px; border-radius: 50%; background: #d8cfbf; display: grid; place-items: center; flex: none; }
.r-ok svg { display: block; }
.r-fin { position: absolute; left: 560px; width: 1300px; top: 912px; text-align: center; font: 800 120px var(--font); letter-spacing: -.04em;
  line-height: 1; opacity: 0; }
.r-fin span { color: var(--accent); }
'''

escribir("09_tres_reglas", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
