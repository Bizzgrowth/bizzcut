# 01 · Un solo plano en Safari: se escribe github.com/Bizzgrowth/bizzgrowth-arm, carga la página real del repo (sin sesión),
# scroll lento por el README y sus capturas reales mientras la voz explica qué es; en "Primero, entramos a GitHub…" vuelve
# arriba, clic en Code y copia la URL. En "Reúne… portal, panel y empleado" abre tres imágenes del README en grande (clic →
# vista de imagen a pantalla completa → atrás). Sin zoom de cámara. Capturas reales al 125 % (capturas/v3/gh_full.png, gh_code.png).
from v3 import *  # noqa: F403
T = "v3_github"
DUR = fusion(T, ["01_gancho", "01b_presenta", "01c_que_es", "01d_agenda", "02_github"])
PAG = ('<div class="blank" id="bl"></div>'
       f'<div class="pg" id="gh">{img("ghf", "gh_full")}</div>{img("ghc", "gh_code")}'
       '<div id="copied">Copied!</div>' + hl3("h-rd", 70, 0, 900, 0)
       # imagen del README abierta en grande (vista de imagen de Safari, raw.githubusercontent.com)
       + '<div class="iv" id="iv">' + "".join(f'<img id="iv-{n}" src="assets/readme/{n}.webp" alt=""/>' for n in ("portal", "dashboard", "bandeja")) + '</div>')
CSS = """
.iv { position:absolute; inset:0; background:#fff; display:none; z-index:6; }
.iv img { position:absolute; left:50%; top:0; height:100%; transform:translateX(-50%); display:none; }
#copied { position:absolute; left: 1031px; top: 525px; padding: 6px 11px; border-radius: 7px; background:#25292e; color:#fff;
          font: 600 15px var(--ui); opacity:0; z-index:5; }
#copied:after { content:""; position:absolute; left: 50%; top: -5px; margin-left:-5px; border: 5px solid transparent; border-top:0; border-bottom-color:#25292e; }
"""
cuerpo = escena("s", 0, DUR, mac_safari("", PAG, "7:40 p. m.") + rotulo("r1", 1, "GitHub"))
escribir_v3("01_github", T, cuerpo, css=CSS, dur=DUR)
