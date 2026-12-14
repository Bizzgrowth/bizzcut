# 12 · Resultado (capturas reales): antes/después del inicio de sesión (Bizzgrowth → Faro), la asistente Luz publicada, el
# tablero de Faro como centro del negocio, y lo que sigue: modificarlo, agregar funcionalidades, integrar automatizaciones.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

capas = (capa("c1", "antes_00_entrar.png")
         + capa("c2", "despues_00_entrar.png", extra=caja("r1", 66, 160, 168, 86) + caja("r2", 846, 482, 490, 64))
         + capa("c3", "despues_05_ia.png", oculto=True, extra=caja("r3", 596, 424, 442, 48) + caja("r4", 596, 516, 442, 132))
         + capa("c6", "despues_02_inicio_alto.png", oculto=True, fijo="despues_02_inicio.png"))
ETQ = '<div class="etq" id="et1">Antes</div><div class="etq dsp" id="et2">Después</div><div class="corte" id="corte"></div>'
SIG = [("Modifícalo", '<path d="M4 20h4L19 9l-4-4L4 16zM14 6l4 4"/>'),
       ("Agrega funcionalidades", '<path d="M12 5v14M5 12h14"/>'),
       ("Integra automatizaciones", '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>')]
sig = "".join(f'<span class="neg" id="g{k}"><svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#d9653b" stroke-width="1.9" '
              f'stroke-linejoin="round" stroke-linecap="round">{d}</svg>{n}</span>' for k, (n, d) in enumerate(SIG))
cuerpo = escena("s", 0, duracion("12_resultado"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV_FARO) + CURSOR("cur"))
                + ETQ + f'<div class="negs" id="sig">{sig}</div>')
CSS = """
#c2 { clip-path: inset(0 0 0 100%); }
#c6-s img { height: 1500px; }
.etq { position: absolute; top: 150px; padding: 10px 26px; border-radius: 999px; background: #fff; font: 800 30px var(--font); color: var(--ink);
       box-shadow: 0 10px 30px rgba(30,34,41,.14); opacity: 0; z-index: 50; }
#et1 { left: 70px; } #et2 { right: 70px; background: #0f6e63; color: #fff; }
.corte { position: absolute; top: 0; bottom: 0; width: 4px; margin-left: -2px; background: #fff; box-shadow: 0 0 18px rgba(0,0,0,.25); left: 1920px; z-index: 45; }
.negs { position: absolute; left: 0; right: 0; bottom: 70px; display: flex; justify-content: center; gap: 22px; z-index: 50; }
.neg { display: inline-flex; align-items: center; gap: 14px; padding: 16px 32px 16px 24px; border-radius: 999px; background: #fff;
       font: 800 34px var(--font); color: var(--ink); box-shadow: 0 14px 40px rgba(30,34,41,.16), 0 0 0 2px var(--line); opacity: 0; }
"""
escribir_escena("12_resultado", cuerpo, CSS)
