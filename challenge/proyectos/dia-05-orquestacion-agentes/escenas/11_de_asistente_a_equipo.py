import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 11 · De un asistente a un equipo (apoyo del montaje, 0:44–1:04 del corte de Dayanne).
#  0.0   AI CHALLENGE · DÍA 5
#  2.9   lo que ya sabes: Instrucciones · Tu negocio · Contexto (CLAUDE.md)
# 10.8   sube de nivel: un solo asistente
# 15.6   se vuelve un equipo: director + tres agentes
from componentes import *  # noqa: E402,F403

DUR = 20.0
S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
ICO_PROMPT = (f'<svg width="58" height="58" viewBox="0 0 48 48"><rect x="5" y="8" width="38" height="32" rx="6" {S}/>'
              f'<path d="M13 20l6 4-6 4M23 29h11" {S}/></svg>')
ICO_NEGOCIO = (f'<svg width="58" height="58" viewBox="0 0 48 48"><path d="M7 20h34v20a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2z" {S}/>'
               f'<path d="M5 20l4-12h30l4 12M19 42V30h10v12" {S}/></svg>')
ICO_CTX = (f'<svg width="58" height="58" viewBox="0 0 48 48"><path d="M11 4h18l10 10v28a2 2 0 0 1-2 2H11a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z" {S}/>'
           f'<path d="M29 4v10h10M16 24h16M16 31h16M16 38h10" {S}/></svg>')
CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

YA = [("Instrucciones", "le dices qué hacer", ICO_PROMPT, "#d9653b", "#f8e3d8"),
      ("Tu negocio", "le enseñas cómo trabajas", ICO_NEGOCIO, "#c98a17", "#fbeed3"),
      ("Contexto", "archivos que recuerdan", ICO_CTX, "#3f8f6b", "#e2efe7")]
tarjetas = "".join(
    f'<div class="e-t" id="e-t{k}"><span class="e-ic" style="color:{c};background:{bg}">{ic}</span>'
    f'<div class="e-tx"><b>{t}</b><span>{sub}</span></div><span class="e-ok" id="e-ok{k}">{CHECK}</span></div>'
    for k, (t, sub, ic, c, bg) in enumerate(YA))

equipo = "".join(f'<div class="e-ag" id="e-ag{k}">{clawd(f"ea{k}", 11)}</div>' for k in range(3))
LINEAS = ('<svg class="e-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="e-ln{k}" d="" fill="none" stroke="#d9653b" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 11"/>' for k in range(3))
          + '</svg>')

CUERPO = f'''
  <div class="kicker e-k" id="e-k">AI CHALLENGE · DÍA 5</div>
  <div class="e-col" id="e-col">
    <div class="e-h" id="e-h">Lo que ya sabes</div>
    {tarjetas}
  </div>
  <div class="e-der" id="e-der">
    <div class="e-lab" id="e-lab1">Un asistente</div>
    <div class="e-lab e-lab2" id="e-lab2">Un <span>equipo</span></div>
    {LINEAS}
    <div class="e-dir" id="e-dir">{clawd("ed", 18)}</div>
    {equipo}
  </div>
'''

CSS = '''
.e-k { position: absolute; left: 50%; top: 58px; transform: translateX(-50%); font-size: 30px; padding: 13px 32px; opacity: 0; }
.e-col { position: absolute; left: 120px; top: 190px; width: 760px; display: flex; flex-direction: column; gap: 26px; }
.e-h { font: 800 44px var(--font); letter-spacing: -.02em; color: #6b6458; margin-bottom: 4px; opacity: 0; }
.e-t { display: flex; align-items: center; gap: 28px; height: 150px; padding: 0 34px 0 28px; background: #fff; border: 3px solid var(--line);
  border-radius: 28px; box-shadow: 0 10px 30px rgba(60, 45, 30, .06); opacity: 0; }
.e-ic { width: 96px; height: 96px; border-radius: 24px; display: grid; place-items: center; flex: none; }
.e-ic svg { display: block; }
.e-tx { display: flex; flex-direction: column; gap: 4px; flex: 1; }
.e-tx b { font: 800 56px var(--font); letter-spacing: -.03em; line-height: 1.02; white-space: nowrap; }
.e-tx span { font: 700 30px var(--font); color: #7a7468; white-space: nowrap; }
.e-ok { width: 54px; height: 54px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; flex: none; opacity: 0; }
.e-ok svg { display: block; }
.e-der { position: absolute; left: 960px; top: 0; width: 960px; height: 1080px; }
.e-lab { position: absolute; left: 0; width: 960px; top: 150px; text-align: center; font: 800 84px var(--font); letter-spacing: -.035em; opacity: 0; }
.e-lab span { color: var(--accent); }
.e-lines { position: absolute; left: -960px; top: 0; z-index: 1; pointer-events: none; }
.e-dir { position: absolute; left: 380px; top: 285px; z-index: 3; opacity: 0; }
.e-dir .clawd, .e-ag .clawd { display: block; }
.e-ag { position: absolute; top: 575px; z-index: 3; opacity: 0; }
#e-ag0 { left: 200px; } #e-ag1 { left: 425px; } #e-ag2 { left: 650px; }
'''

escribir("11_de_asistente_a_equipo", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
