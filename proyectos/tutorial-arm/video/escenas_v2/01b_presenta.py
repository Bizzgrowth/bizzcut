# 01b · Presentación: lámina limpia con el nombre del proyecto (sin presentadora ni marca en la narración).
from comun import *  # noqa: F403
T, OFF = "01b_presenta", 0
DUR = voz(T, OFF)
CSS = """
#lam { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:34px; }
#lam img { width: 760px; }
#lam .sub { font: 600 48px var(--font); color:#4a5060; letter-spacing:-.01em; }
#lam .chips { display:flex; gap:16px; }
#lam .sub2 { font: 700 34px var(--font); color:#2f6b55; }
#lam .chip { padding: 14px 32px; border-radius: 999px; background:#fff; border:1px solid #e4ded2; font: 700 44px var(--font); color:#1c3259; }
#lt { position:absolute; left: 90px; bottom: 90px; display:flex; align-items:center; gap:18px; padding: 18px 30px 18px 20px; background:#fff; border-radius: 18px;
      box-shadow: 0 10px 40px rgba(60,45,30,.10); border:1px solid #ece6da; }
#lt .av { width: 58px; height: 58px; border-radius: 50%; background:#d9653b; color:#fff; display:grid; place-items:center; font: 800 26px var(--font); }
#lt b { display:block; font: 800 30px var(--font); color:#1e2229; } #lt span { font: 600 22px var(--font); color:#6b7078; }
"""
cuerpo = escena("s", 0, DUR, f'''
<div id="lam"><img id="lg" src="assets/arm-logo-color.svg" alt=""/>
  <div class="sub" id="sb">Tu inmobiliaria con un Empleado IA en WhatsApp</div>
  <div class="chips" id="ch"><span class="chip" id="c1">Open source</span><span class="chip" id="c2">GitHub</span><span class="chip" id="c3">Claude Code</span></div></div>''', grafica=True)
escribir_escena("01b_presenta", T, OFF, cuerpo, css=CSS, dur=DUR)
