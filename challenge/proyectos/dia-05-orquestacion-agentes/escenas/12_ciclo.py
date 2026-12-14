import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 12 · El ciclo: un agente ejecuta, otro revisa y tú decides (apoyo del montaje, 6:44–7:00 del corte de Dayanne).
#  0.3   un agente produce entregables (web · Instagram · WhatsApp) → "Ejecutar"
#  8.2   "procesos de validación": entra el revisor con la lupa
# 11.9   el ciclo completo: Ejecuta → Revisa → Tú decides, con la vuelta punteada
from componentes import *  # noqa: E402,F403

DUR = 16.5
S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
LUPA = (f'<svg width="64" height="64" viewBox="0 0 48 48"><circle cx="20" cy="20" r="12" {S}/><path d="M29 29l12 12" {S}/>'
        f'<path d="M14.5 20.5l4 4 7-8" {S}/></svg>')
TU = (f'<svg width="64" height="64" viewBox="0 0 48 48"><circle cx="24" cy="16" r="8" {S}/>'
      f'<path d="M8 42c1.5-9 8-14 16-14s14.5 5 16 14" {S}/></svg>')
FL = ('<svg width="90" height="40" viewBox="0 0 90 40"><path d="M6 20H78M64 7l15 13-15 13" fill="none" stroke="#c9bfae" '
      'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

ENT = [("Web", "#d9653b", "#f8e3d8"), ("Instagram", "#c98a17", "#fbeed3"), ("WhatsApp", "#3f8f6b", "#e2efe7")]
salida = "".join(f'<span class="c-e" id="c-e{k}" style="color:{c};background:{bg}">{n}</span>' for k, (n, c, bg) in enumerate(ENT))

CUERPO = f'''
  <div class="c-fila" id="c-fila">
    <div class="c-n" id="c-n0"><div class="c-vis c-vis0">{clawd("c0", 12)}<div class="c-sal">{salida}</div></div>
      <b>Un agente <span>ejecuta</span></b></div>
    <div class="c-fl" id="c-fl0">{FL}</div>
    <div class="c-n" id="c-n1"><div class="c-vis"><span class="c-ic" style="color:#c98a17;background:#fbeed3">{LUPA}</span>{clawd("c1", 12)}</div>
      <b>Otro <span>revisa</span></b></div>
    <div class="c-fl" id="c-fl1">{FL}</div>
    <div class="c-n c-tu" id="c-n2"><div class="c-vis"><span class="c-ic c-ictu" id="c-ictu">{TU}</span><span class="c-ok" id="c-ok">{CHECK}</span></div>
      <b>Tú <span>decides</span></b></div>
  </div>
  <svg class="c-vuelta" id="c-vuelta" width="1920" height="1080" viewBox="0 0 1920 1080">
    <path id="c-ln" d="" fill="none" stroke="#d9653b" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 11"/>
  </svg>
  <div class="kicker c-k" id="c-k">VALIDAR ES PARTE DEL PROCESO</div>
'''

CSS = '''
.c-k { position: absolute; left: 50%; top: 56px; transform: translateX(-50%); font-size: 30px; padding: 13px 32px; opacity: 0; white-space: nowrap; }
.c-fila { position: absolute; left: 0; top: 270px; width: 1920px; display: flex; justify-content: center; align-items: center; gap: 26px; }
.c-n { width: 470px; height: 400px; background: #fff; border: 3px solid var(--line); border-radius: 30px; box-shadow: 0 10px 30px rgba(60, 45, 30, .07);
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 34px; opacity: 0; }
.c-n b { font: 800 50px var(--font); letter-spacing: -.03em; white-space: nowrap; }
.c-n b span { color: var(--accent); }
.c-vis { height: 170px; display: flex; align-items: flex-end; justify-content: center; gap: 20px; position: relative; }
.c-vis .clawd { display: block; }
.c-sal { display: flex; flex-direction: column; gap: 8px; margin-left: 10px; }
.c-e { font: 800 24px var(--font); padding: 8px 16px; border-radius: 12px; opacity: 0; white-space: nowrap; }
.c-ic { width: 104px; height: 104px; border-radius: 26px; display: grid; place-items: center; align-self: center; }
.c-ic svg { display: block; }
.c-ictu { width: 150px; height: 150px; border-radius: 50%; color: #fff; background: var(--accent); }
.c-ictu svg { width: 88px; height: 88px; }
.c-ok { position: absolute; right: -16px; bottom: 6px; width: 56px; height: 56px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  border: 4px solid #fff; opacity: 0; }
.c-ok svg { display: block; }
.c-fl { opacity: 0; }
.c-fl svg { display: block; }
.c-vuelta { position: absolute; left: 0; top: 0; pointer-events: none; }
'''

escribir("12_ciclo", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
