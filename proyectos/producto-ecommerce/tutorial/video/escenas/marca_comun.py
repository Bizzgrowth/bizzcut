# Piezas compartidas de las escenas de la marca (05 a 09): diffs, Update y el explorador con datos-rivera/.
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403


def dif(lineas):
    return "".join(tl_(f'      <span class="{"dif-q" if s == "-" else "dif-a"}"> {n:>3} {s} {H.escape(tx)} </span>') for n, s, tx in lineas)


def upd(gid, ruta, nombre, resumen, lineas=()):
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>Update</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  Updated <b>{nombre}</b> with {resumen}') + dif(lineas) + '</div></div>')


def arbol_rivera(sel):
    a = arbol_repo(extra=[("d", "datos-rivera")])
    hijos = [("d", "fotos"), ("f", "catalogo-calzado-rivera.xlsx"), ("f", "logo-calzado-rivera.svg")]
    ic = {".xlsx": '<i class="ic-x">X</i>', ".svg": '<i class="ic-svg">◇</i>'}
    h = ""
    for tipo, n in hijos:
        cls = " act" if n == sel else ""
        if tipo == "d":
            h += f'<div class="ex-r d1{cls}"><span class="tws">{ci("chev-r")}</span><span class="ex-n">{n}</span></div>'
        else:
            h += f'<div class="ex-r f1{cls}" id="x-{n.split(".")[0]}">{ic[os.path.splitext(n)[1]]}<span class="ex-n">{n}</span></div>'
    viejo = f'<div class="ex-r d0" id="x-datos-rivera"><span class="tws">{ci("chev-r")}</span><span class="ex-n">datos-rivera</span></div>'
    assert viejo in a
    return a.replace(viejo, viejo.replace(ci("chev-r"), ci("chev-d")) + h)



CSS_MARCA = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
.dif-q, .dif-a { display: inline-block; min-width: 70ch; }
.img-pv { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: #fff; }
.img-pv img { width: 430px; }
.ex-r.d1 { padding-left: 30px; } .ex-r.f1 { padding-left: 46px; }
.ic-x { font: 700 11px/16px var(--ui); color: #1d6f42; width: 16px; text-align: center; font-style: normal; }
.ic-svg { font: 700 13px/16px var(--ui); color: #c58a1b; width: 16px; text-align: center; font-style: normal; }
"""


def vs_marca(trans, editor, tabs, sel, modo="rest"):
    return armar_vs(arbol_rivera(sel), editor, tabs, trans, modo=modo).replace("<span>ai-challenge</span>", "<span>bizzgrowth-ecommerce</span>")


def _lineas(ruta):
    return sum(1 for _ in open(os.path.join(RAIZ, "..", "marca", ruta)))


LINEAS_DATOS = _lineas("scripts/datos-rivera.mjs")   # largo real del script de la copia local
LINEAS_IA = _lineas("scripts/ia-rivera.mjs")
_st = open(os.path.join(RAIZ, "..", "registro", "stock_tenis_blancos_40.json")).read()
TBC40 = next(v["disponibles"] for p in json.loads(_st[_st.index("{"):])["productos"] for v in p["variantes"] if v["sku"] == "TBC-BLA-40")
