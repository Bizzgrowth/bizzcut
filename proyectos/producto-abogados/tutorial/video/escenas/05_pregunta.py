# 05 · «¿Y si mi estudio no es de abogados?»: el panel de Vega (honorarios) → la marca del estudio de ejemplo →
# Finder con la carpeta del estudio contable (logo, colores, servicios, equipo) → Vista rápida del logo de Restrepo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403
from marcas import *  # noqa: F403

TXT_IC = ('<svg width="58" height="72" viewBox="0 0 64 78"><path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#cfcfcf" stroke-width="1.5"/>'
          '<path d="M43 1v15a3 3 0 003 3h15" fill="#f1f1f1" stroke="#cfcfcf" stroke-width="1.5"/>'
          + "".join(f'<rect x="10" y="{28 + k * 7}" width="{38 if k % 3 else 30}" height="2.6" rx="1.3" fill="#c4c4c4"/>' for k in range(6))
          + '<text x="31" y="72" text-anchor="middle" font-family="SF" font-weight="700" font-size="8" fill="#8a8a8a">TXT</text></svg>')
THUMB = f'<div class="thumb">{lockup(0.36, "lk-t")}</div>'
ITEMS = [("f-logo", THUMB, "logo-restrepo.svg"), ("f-col", TXT_IC, "colores.txt"),
         ("f-serv", TXT_IC, "servicios y precios.txt"), ("f-eq", TXT_IC, "equipo y horarios.txt")]
FINDER = finder("fd", "Restrepo Contadores", "Documentos", finder_iconos("fv", ITEMS))
QL = (f'<div id="ql"><div class="ql-bar">{LIGHTS}<b>logo-restrepo.svg</b></div>'
      f'<div class="ql-body">{lockup(1.35, "lk-q")}</div></div>')
capas = cap3("c0", "vega/pagos.png")
cuerpo = escena("s", 0, dur_de("05_pregunta"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="9:07")}</div>'
    + f'<div id="mb-f" style="opacity:0">{menubar("mf", "Finder", FINDER_MENUS, fecha=FECHA_T, hora="9:07")}</div>'
    + f'<div class="app" id="a-sf">{safari("sf", "localhost:3000/panel/pagos", capas, favicon=FAV_VEGA)}</div>'
    + f'<div class="app" id="a-fd" style="opacity:0">{FINDER}</div>' + QL + CURSOR("cur")))
CSS = CSS_MARCA + """
.thumb{width:150px;height:96px;background:#fff;border:1px solid #e1e1e1;border-radius:6px;display:grid;place-items:center;box-shadow:0 1px 3px rgba(0,0,0,.08)}
#fv .fd-item{width:170px;height:150px;justify-content:flex-end;font-size:13px}
#fv{padding:40px 46px !important;gap:34px !important}
#ql{position:absolute;left:338px;top:150px;width:860px;height:560px;background:#fff;border-radius:12px;opacity:0;z-index:20;
    box-shadow:0 0 0 .5px rgba(0,0,0,.25),0 30px 80px rgba(0,0,0,.35);overflow:hidden;display:flex;flex-direction:column}
.ql-bar{height:44px;display:flex;align-items:center;gap:14px;padding:0 16px;background:#f3f3f3;border-bottom:1px solid #e0e0e0;font-size:14px}
.ql-bar b{flex:1;text-align:center;margin-right:60px;font-weight:600}
.ql-body{flex:1;display:grid;place-items:center;background:#f4f6f8}
"""
escribir_t("05_pregunta", cuerpo, CSS)
