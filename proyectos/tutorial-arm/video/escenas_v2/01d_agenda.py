# 01d · "Vamos a construirlo": título con los cuatro pasos del recorrido.
from comun import *  # noqa: F403
T, OFF = "01d_agenda", 0
DUR = voz(T, OFF)
CSS = """
#ag { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; gap: 56px; }
#ag h1 { margin:0; font: 800 110px var(--font); letter-spacing:-.04em; color:#1e2229; }
#pasos { display:flex; align-items:center; gap: 12px; }
.ps { padding: 14px 26px; border-radius: 999px; background:#fff; border:1px solid #e4ded2; box-shadow: 0 10px 30px rgba(60,45,30,.08);
      display:flex; align-items:center; gap: 14px; font: 800 44px var(--font); color:#1e2229; }
.ps i { width: 54px; height: 54px; border-radius:50%; background:#1c3259; color:#fff; display:grid; place-items:center; font: 800 30px var(--font); font-style:normal; }
.fl { font: 800 40px var(--font); color:#c9c1b2; }

#ag h1 { font-size: 130px; } #ag { gap: 70px; }
#pasos { gap: 28px; } .fl { display:none; }
.ps { flex-direction: column; justify-content: center; width: 400px; height: 330px; border-radius: 32px; gap: 26px; font-size: 52px; text-align:center; padding: 20px; }
.ps i { width: 110px; height: 110px; font-size: 58px; }
"""
P = [("GitHub", 1), ("Clonar", 2), ("Instalar con Claude", 3), ("Personalizar", 4)]
pasos = '<span class="fl">→</span>'.join(f'<div class="ps" id="p{n}"><i>{n}</i>{t}</div>' for t, n in P)
cuerpo = escena("s", 0, DUR, f'<div id="ag"><h1 id="h">Vamos a construirlo</h1><div id="pasos">{pasos}</div></div>', grafica=True)
escribir_escena("01d_agenda", T, OFF, cuerpo, css=CSS)
