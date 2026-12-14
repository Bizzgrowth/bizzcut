# 06 · Antes → después, a pantalla completa y en la misma pantalla: Safari con dos pestañas (portal y ficha). Cada una se
# ve primero como sale del repo (Andina Propiedades, tema azul por defecto) y se recarga con los cambios reales hechos por
# Claude Code en el clon local (Ceiba Propiedades: logo, paleta, tipografía, textos, filtros y franja de marca). Capturas
# al 125 %: v3a_antes_* (antes) y v3_* (después). La cabecera del portal es fija (sticky): se superpone arriba al hacer scroll.
from v3 import *  # noqa: F403
T = "06_portal"
DUR = voz(T, 0)
FAV_A = '<img id="fva" src="assets/arm-favicon.svg" style="width:15px;height:15px;display:block" alt=""/>'
FAV_C = '<img src="assets/ceiba-logo.svg" style="width:15px;height:15px;border-radius:4px;display:block" alt=""/>'
HDR = 81   # alto de la cabecera fija (pt lógicos)


def cab(cid, nombre):
    return (f'<div class="cab" id="{cid}"><img src="{V3}/{nombre}.png" alt=""/></div>')


def tabtx(i, a, d):
    return f'<span class="tt" id="t{i}a">{a}</span><span class="tt" id="t{i}d" style="display:none">{d}</span>'


TABS = ('<div class="tabs"><div class="tab on" id="tb1"><span class="fv" id="f1a">' + FAV_A.replace('id="fva" ', '') + '</span>'
        '<span class="fv" id="f1d" style="display:none">' + FAV_C + '</span>' + tabtx(1, "Inmuebles de Andina Propiedades", "Inmuebles en el Valle de Aburrá · Ceiba Propiedades") + '</div>'
        '<div class="tab" id="tb2"><span class="fv" id="f2a">' + FAV_A.replace('id="fva" ', '') + '</span>'
        '<span class="fv" id="f2d" style="display:none">' + FAV_C + '</span>' + tabtx(2, "Penthouse dúplex en El Poblado · Andina Propiedades", "Penthouse dúplex en El Poblado · Ceiba Propiedades") + '</div></div>')
PAG = (TABS
       + '<div class="vp" id="vp1"><div class="pg" id="p1">' + img("p1a", "v3a_antes_portal") + img("p1d", "v3_portal") + '</div>'
       + cab("c1a", "v3a_antes_portal") + cab("c1d", "v3_portal") + '</div>'
       + '<div class="vp" id="vp2"><div class="pg" id="p2">' + img("p2a", "v3a_antes_ficha") + img("p2d", "v3_ficha") + '</div>'
       + cab("c2a", "v3a_antes_ficha") + cab("c2d", "v3_ficha") + '</div>'
       + '<div class="blank" id="bl" style="top:30px"></div>'
       + hl3("h-nom", 12, 38, 250, 64, 10) + hl3("h-band", 1012, 0, 488, 62, 10) + hl3("h-wa", 1020, 0, 424, 66))
CSS = f"""
.tabs {{ position:absolute; left:0; right:0; top:0; height:30px; background:#e9e9eb; border-bottom:1px solid #d6d6d6; display:flex; gap:1px; padding:0 8px; z-index:3; }}
.tab {{ flex:1; display:flex; align-items:center; justify-content:center; gap:7px; font: 500 12.5px var(--ui); color:#5f5f62; border-radius:7px 7px 0 0; white-space:nowrap; overflow:hidden; }}
.tab.on {{ background:#fff; color:#1d1d1f; box-shadow: 0 0 0 1px #d6d6d6; }}
.vp {{ position:absolute; left:0; right:0; top:30px; bottom:0; overflow:hidden; background:#fff; }}
.cab {{ position:absolute; left:0; right:0; top:0; height:{HDR}px; overflow:hidden; z-index:2; }}
.cab img {{ position:absolute; left:0; top:0; width:1536px; }}
#vp2 {{ display:none; }} #bl {{ opacity:0; z-index:4; }} .hl3 {{ z-index:5; }}
"""
cuerpo = escena("s", 0, DUR, mac_safari("localhost", PAG, "8:07 p. m.")
                + rotulo("ra", 0, "Antes") + rotulo("rd", 0, "Después"))
escribir_v3("06_portal", T, cuerpo, css=CSS)
