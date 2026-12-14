import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_06 · El comando para abrir Claude Code (3:36.0–3:52.2 del montaje, 16.2 s). Va sobre su toma de pantalla.
#  0     VS Code oscuro recién abierto en "Facturación - Marketing" (Welcome), zoom al explorador
#  4.45  "abrimos la terminal, command J": se abre el panel de la terminal (zsh)
#  8.2   "nuestro Claude": se escribe claude · 10.3 "--dangerously-skip-permissions" con zoom grande que sigue al texto
# 12.0   "le decimos que sí": Enter → "Accessing workspace" con "Yes, I trust this folder"
# 13.4   "sí confiamos en esta carpeta": Enter → arranca Claude Code (banner + caja con "bypass permissions on")
# Esquina de Dayanne: abajo izquierda (x ≤ 420, y ≥ 670 libre).
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 16.2
RUTA_ABS = "/Users/dayanne/Documents/Facturación - Marketing"

ARB = arbol("x", [(0, "docs/", "docs"), (1, "contexto-inicial.md", "ctx"), (0, "CLAUDE.md", "cmd"), (0, "Facturacion.md", "fmd")])
TABS = f'<div class="v-tab on"><img class="tbi" src="assets/code-icon.png" alt=""/>Welcome{ci("close")}</div>'

PR = '<span class="zp2">dayanne@MacBook-Pro Facturación - Marketing %</span>'
CMD = (f'<div class="tr" id="ln">{PR} <span id="cmd"><span class="tw" id="c1">claude</span>'
       f'<span class="tw" id="c2"> --dangerously-skip-permissions</span></span><span class="caret" id="car"></span></div>')

AM, AZ, GR = "#ffc107", "#b1b9f9", "#8b8b8b"
REGLA = "─" * 400
TRUST = (f'<div id="tr" class="h">'
         + tl_(f'<span style="color:{AM}">{REGLA}</span>', "rg")
         + tl_(f' <b style="color:{AM}">Accessing workspace:</b>') + tl_("")
         + tl_(f' <b>{RUTA_ABS}</b>') + tl_("")
         + tl_(" Quick safety check: Is this a project you created or one you trust? (Like your own code, a well-known")
         + tl_(" open source project, or work from your team). If not, take a moment to review what's in this folder first.")
         + tl_("")
         + tl_(" Claude Code'll be able to read, edit, and execute files here.") + tl_("")
         + tl_(f' <span style="color:{GR}">Security guide</span>') + tl_("")
         + tl_('   No, exit', "", "tr-no")
         + tl_(f'<span style="color:{AZ}"> ❯ Yes, I trust this folder</span>', "", "tr-yes") + tl_("")
         + tl_(f' <span style="color:{GR}">Enter to confirm · Esc to cancel</span>')
         + '</div>')
CC = f'<div id="cc" class="h">{cc_banner()}{cc_input("in")}</div>'
TERM = f'<div id="flow">{CMD}{TRUST}{CC}</div>'

VS = vscode_dk("v", ARB, f'<div class="wlc">{WELCOME}</div>', TABS, TERM, panel_h=590)
CUERPO = escena("s", 0, DUR, pantalla("cam", barra("b", "Code") + app(VS)))

CSS_PROPIO = r"""
#v-term.term { font-size:14px; line-height:19px; padding:8px 20px; }
#v-term .tr { min-height:19px; }
#v-term .tr.wr { white-space:pre-wrap; }
#v-term .tr.rg { overflow:hidden; }
#v-panel { overflow:hidden; }
#tr { max-width:1000px; }
.zp2 { color:#cccccc; }
#car { width:8px; height:16px; vertical-align:-3px; }
#in-c { width:8px; height:15px; vertical-align:-3px; }
#v-term .ccin-h { font-size:13px; }
#v-term .ccin-b { padding:5px 0; }
/* Welcome en tema oscuro */
.wlc { position:absolute; inset:0; overflow:hidden; }
.dk .w-t { color:#e7e7e7; } .dk .w-s { color:#9d9d9d; } .dk .w-h { color:#e7e7e7; }
.dk .w-l { color:#4daafc; } .dk .w-p { color:#9d9d9d; } .dk .lnk { color:#4daafc; }
.dk .w-card { background:#252526; border-color:#2b2b2b; } .dk .w-card b { color:#e7e7e7; } .dk .w-card span { color:#9d9d9d; }
.tbi { width:14px; height:14px; margin-right:6px; }
#x-cmd.sel, #x-fmd.sel { background:#04395e; }
"""

escribir("v2_06_comando", DUR, CUERPO, css_extra=CSS3 + CSS_PROPIO)
