# 04 · «Vamos a construirlo»: los cuatro pasos de un vistazo (GitHub → clonar → instalar con Claude Code → personalizar).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

TERM = ('<svg width="86" height="86" viewBox="0 0 24 24" fill="none" stroke="#1e2229" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="2.5" y="4" width="19" height="16" rx="3"/><path d="M7 10l3 2.5L7 15M12.5 15.5H17"/></svg>')
PINCEL = ('<svg width="86" height="86" viewBox="0 0 24 24" fill="none" stroke="#1e2229" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M12 3a9 9 0 100 18c1.2 0 1.8-.9 1.8-1.8 0-1.4-1.2-1.6-1.2-2.8 0-.9.8-1.6 1.7-1.6H17a4 4 0 004-4C21 6.4 17 3 12 3z"/>'
          '<circle cx="7.5" cy="11" r="1.3" fill="#d9653b" stroke="none"/><circle cx="10" cy="7" r="1.3" fill="#3f8f6b" stroke="none"/>'
          '<circle cx="14.5" cy="7" r="1.3" fill="#e2a535" stroke="none"/></svg>')
GH = GH_FAV.replace('width="14" height="14"', 'width="86" height="86"')
PASOS = [(GH, "Encuéntralo", "en GitHub"), (TERM, "Clónalo", "en tu computador"),
         (clawd("cw", 9), "Instálalo", "con Claude Code"), (PINCEL, "Personalízalo", "marca e IA")]
cards = ""
for k, (ic, a, b) in enumerate(PASOS):
    flecha = '<span class="fl" id="f%d">→</span>' % k if k else ""
    cards += f'{flecha}<div class="paso" id="p{k}"><span class="num">{k + 1}</span><div class="ic">{ic}</div><b>{a}</b><i>{b}</i></div>'
cuerpo = escena("s", 0, duracion("04_construir"), f'<div class="ag"><div class="kicker" id="kk">VAMOS A CONSTRUIRLO</div>'
                f'<div class="h2" id="hh">En cuatro pasos</div><div class="fila">{cards}</div></div>', grafica=True)
CSS = """
.ag { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 30px; }
.h2 { font-size: 84px; margin-bottom: 40px; }
.fila { display: flex; align-items: center; gap: 22px; }
.paso { position: relative; width: 330px; height: 330px; background: #fff; border-radius: 34px; box-shadow: 0 18px 50px rgba(30,34,41,.10), 0 0 0 2px var(--line);
        display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; }
.paso .ic { height: 100px; display: flex; align-items: center; justify-content: center; margin-bottom: 14px; }
.paso b { font-size: 42px; font-weight: 800; letter-spacing: -.02em; } .paso i { font-style: normal; font-size: 28px; font-weight: 600; color: var(--muted); }
.num { position: absolute; left: 22px; top: 20px; width: 52px; height: 52px; border-radius: 50%; background: var(--accent); color: #fff;
       font-size: 28px; font-weight: 800; display: flex; align-items: center; justify-content: center; }
.fl { font-size: 54px; font-weight: 800; color: #c9bfae; }
"""
escribir_escena("04_construir", cuerpo, CSS)
