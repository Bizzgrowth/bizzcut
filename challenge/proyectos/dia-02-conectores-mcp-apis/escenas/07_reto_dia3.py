# 07 · Reto del Día 2 (checklist con #Día2) → próxima clase: Día 3 · Skills y Agentes
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa

DUR = 10
fila = lambda i, txt: f'<div class="todo-row" id="t{i}"><div class="box"><div class="fill" id="f{i}">{ci("check")}</div></div>{txt}</div>'
cuerpo = escena("s9", 0, DUR, f'''
  <div class="layer" id="s9-a" style="gap:46px">
    <div class="kicker">RETO DEL DÍA 2</div>
    <div class="todo-wrap"><div class="todo">
      {fila(0, f'Conecta dos herramientas <span class="r-ic">{marca("gmail", 40)}{marca("gcal", 40)}</span>')}
      {fila(1, "Pídele una tarea real")}
      {fila(2, 'Comparte tu resultado&nbsp;<span class="accent">#Día2</span>')}
    </div><div class="todo-cl" id="s9-cw">{clawd("ck9", 11)}</div></div>
  </div>
  <div class="layer" id="s9-b" style="gap:28px">
    <div class="kicker ghostk">PRÓXIMA CLASE</div>
    <div class="big" id="s9-l1" style="font-size:140px">Día 3</div>
    <div class="sub" id="s9-l2"><span class="accent">Skills</span> y Agentes</div>
  </div>''', grafica=True)
CSS = ".r-ic { display: inline-flex; gap: 10px; margin-left: 18px; vertical-align: middle; }"
escribir("07_reto_dia3", DUR, cuerpo, css_extra=CSS)
