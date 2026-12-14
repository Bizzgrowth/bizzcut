# 09 · Reto del Día 3 (tu documento de cada semana/mes → skill → agente que lo revisa, #Día3) → mañana: Día 4 · Prompt and AI engineering. Con Clawd.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa

DUR = 11.0
FLECHA = ('<svg width="64" height="34" viewBox="0 0 70 36"><path d="M4 18H58M46 6l14 12-14 12" fill="none" stroke="#d9653b" '
          'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
# factura: hoja con esquina doblada, renglones y total (sin caricatura: trazo plano como los codicons)
FACTURA = ('<svg class="r3-doc" width="64" height="64" viewBox="0 0 48 48"><path d="M11 4h18l10 10v30H11z" fill="#fff" stroke="#e2a535" '
           'stroke-width="3.2" stroke-linejoin="round"/><path d="M29 4v10h10" fill="none" stroke="#e2a535" stroke-width="3.2" stroke-linejoin="round"/>'
           '<path d="M17 21h16M17 27h16M17 33h9" stroke="#e2a535" stroke-width="3" stroke-linecap="round"/>'
           '<path d="M28 37h5" stroke="#d9653b" stroke-width="3.4" stroke-linecap="round"/></svg>')


def tile(i, icono, txt, sub):
    return (f'<div class="r3-t" id="r3-t{i}"><span class="r3-ic">{icono}</span>'
            f'<div class="r3-tx"><b>{txt}</b><span class="r3-sub">{sub}</span></div></div>')


cuerpo = escena("s9", 0, DUR, f'''
  <div class="layer" id="s9-a" style="gap:64px">
    <div class="kicker" id="s9-k">RETO DEL DÍA 3</div>
    <div class="r3-fila">
      {tile(0, FACTURA, "Tu documento", "cada semana o cada mes")}
      <div class="r3-sg" id="r3-s0">{FLECHA}</div>
      {tile(1, f'<span style="color:#d9653b">{ci("file-code")}</span>', "Skill", "SKILL.md")}
      <div class="r3-sg" id="r3-s1">{FLECHA}</div>
      {tile(2, f'<span style="color:#3f8f6b">{ci("check")}</span>', "Agente", "lo revisa")}
    </div>
    <div class="r3-hash"><div class="big accent" id="s9-h">#Día3</div><div class="r3-cl" id="s9-cw">{clawd("ck9", 11)}</div></div>
  </div>
  <div class="layer" id="s9-b" style="gap:28px">
    <div class="kicker ghostk" id="s9-bk">MAÑANA</div>
    <div class="r3-d4"><div class="r3-cl2" id="s9-cw2">{clawd("ck9b", 13)}</div><div class="big" id="s9-l1" style="font-size:150px">Día 4</div></div>
    <div class="sub" id="s9-l2"><span class="accent">Prompt</span> and AI engineering</div>
  </div>''', grafica=True)

CSS = """
.r3-fila { display: flex; align-items: center; gap: 28px; position: relative; z-index: 2; }   /* Clawd cae por detrás de las tarjetas */
.r3-t { display: flex; align-items: center; gap: 22px; padding: 30px 42px; border-radius: 28px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .06); }
.r3-tx { display: flex; flex-direction: column; gap: 6px; }
.r3-tx b { font-size: 50px; font-weight: 800; letter-spacing: -.02em; line-height: 1.05; white-space: nowrap; }
.r3-sub { font-size: 24px; font-weight: 600; color: #7a7468; white-space: nowrap; }
.r3-ic { display: grid; place-items: center; }
.r3-ic .ci { font-size: 58px; }
.r3-sg { display: grid; place-items: center; }
.r3-hash { position: relative; z-index: 1; display: flex; align-items: flex-end; gap: 40px; margin-left: 161px; }   /* compensa a Clawd: "#Día3" queda centrado */
.r3-hash .big { font-size: 130px; line-height: 1; }
.r3-cl { margin-bottom: 8px; }
.r3-d4 { display: flex; align-items: flex-end; gap: 48px; margin-right: 191px; }   /* compensa a Clawd: "Día 4" queda centrado */
.r3-d4 .big { line-height: 1; }
"""
escribir("09_reto_dia4", DUR, cuerpo, css_extra=CSS)
