# 09 · Cierre: el repositorio es open source; enlace en la descripción.
from comun import *  # noqa: F403
T, OFF = "09_cierre", 0
DUR = voz(T, OFF)
CSS = """
#ci { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; gap: 40px; }
#ci img { width: 520px; }
#os { display:flex; gap: 14px; }
#os span { padding: 12px 26px; border-radius: 999px; background:#e3ece8; color:#2f6b55; font: 800 44px var(--font); }
#gh { display:flex; align-items:center; gap: 18px; padding: 22px 34px; border-radius: 20px; background:#fff; border:1px solid #e4ded2;
      box-shadow: 0 14px 44px rgba(60,45,30,.10); font: 700 46px var(--mono); color:#1e2229; }
#gh svg { flex:none; }
#ln { font: 700 44px var(--font); color:#6b7078; }
#ay { font: 700 40px var(--font); color:#1e2229; letter-spacing:-.02em; } #ay b { color:#1e2229; display:inline-block; }

#ci { gap: 54px; } #ci img { width: 860px; }
#os span { font-size: 54px; padding: 16px 38px; }
#gh { font-size: 64px; padding: 30px 46px; } #gh svg { width: 64px; height: 64px; }
#ln { font-size: 54px; }
"""
GH = '<svg width="44" height="44" viewBox="0 0 16 16" fill="#1e2229"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'
cuerpo = escena("s", 0, DUR, f'''<div id="ci"><img id="lg" src="assets/arm-logo-color.svg" alt=""/>
<div id="os"><span>Open source</span><span>Licencia Apache 2.0</span></div>
<div id="gh">{GH}<span>github.com/<span id="g1">Bizzgrowth/bizzgrowth-arm</span></span></div>
<div id="ln">↓ Enlace en la descripción</div></div>''', grafica=True)
escribir_escena("09_cierre", T, OFF, cuerpo, css=CSS, dur=DUR)
