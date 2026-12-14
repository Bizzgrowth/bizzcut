import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 13 · Reto del Día 5, con lo que dice Dayanne en el corte (7:35–7:54): un proyecto que haces paso a paso → divídelo en tareas
# independientes → un agente para cada una → un revisor que valide → comparte cuántos agentes trabajaron a la vez · #Día5
from componentes import *  # noqa: E402,F403

DUR = 19.0
CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
PASOS = [("Un proyecto que haces paso a paso", "#d9653b"),
         ("Divídelo en tareas independientes", "#e2a535"),
         ("Un agente para cada tarea", "#3f8f6b"),
         ("Un revisor que valide el resultado", "#5b7fc7")]
filas = "".join(
    f'<div class="t-row"><div class="t-ph" id="t-ph{k}"><span class="t-pn">{k + 1}</span><i></i></div>'
    f'<div class="t-f" id="t-f{k}"><span class="t-n" style="background:{c}">{k + 1}</span><b>{t}</b>'
    f'<span class="t-ok" id="t-ok{k}">{CHECK}</span></div></div>'
    for k, (t, c) in enumerate(PASOS))

CUERPO = f'''
  <div class="t-col" id="t-col">
    <div class="kicker t-k" id="t-k">RETO DEL DÍA 5</div>
    {filas}
    <div class="t-cmp" id="t-cmp"><span>Comparte cuántos agentes trabajaron a la vez</span><b class="accent">#Día5</b></div>
  </div>
  <div class="t-cl" id="t-cl">{clawd("tk", 14)}</div>
'''

CSS = '''
.t-col { position: absolute; left: 230px; top: 150px; width: 1110px; display: flex; flex-direction: column; gap: 22px; }
.t-k { align-self: flex-start; font-size: 30px; padding: 13px 32px; margin-bottom: 14px; opacity: 0; }
.t-row { position: relative; height: 120px; }
.t-ph { position: absolute; inset: 0; border: 3px dashed #d8cfbf; border-radius: 26px; display: flex; align-items: center; gap: 30px; padding: 0 26px; opacity: 0; }
.t-pn { width: 76px; height: 76px; border-radius: 50%; border: 4px solid #d8cfbf; color: #b9b2a5; display: grid; place-items: center; font: 800 40px var(--font); flex: none; }
.t-ph i { display: block; width: 560px; height: 26px; border-radius: 12px; background: #ece5d8; }
.t-f { position: absolute; inset: 0; display: flex; align-items: center; gap: 30px; height: 120px; padding: 0 34px 0 26px; background: #fff; border: 3px solid var(--line);
  border-radius: 26px; box-shadow: 0 10px 30px rgba(60, 45, 30, .06); opacity: 0; }
.t-n { width: 76px; height: 76px; border-radius: 50%; color: #fff; display: grid; place-items: center; font: 800 42px var(--font); flex: none; }
.t-f b { font: 800 50px var(--font); letter-spacing: -.03em; white-space: nowrap; flex: 1; }
.t-ok { width: 54px; height: 54px; border-radius: 50%; background: #d8cfbf; display: grid; place-items: center; flex: none; }
.t-ok svg { display: block; }
.t-cmp { display: flex; align-items: baseline; gap: 28px; margin-top: 26px; opacity: 0; }
.t-cmp span { font: 700 40px var(--font); color: #5f594f; white-space: nowrap; }
.t-cmp b { font: 800 84px var(--font); letter-spacing: -.03em; }
.t-cl { position: absolute; left: 1500px; top: 330px; opacity: 0; }
.t-cl .clawd { display: block; }
'''

escribir("13_reto", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
