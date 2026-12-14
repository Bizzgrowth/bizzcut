import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 04 · El proyecto de hoy (bloque 4 del guion, 03:10–04:20) · la carpeta de Nodo Digital antes de pedir la propuesta de Casa Marea.
# VS Code a pantalla completa con la carpeta AI-CHALLENGE (aún SIN propuestas/ ni CLAUDE.md): empresa.md, notas_reunion.md,
# propuesta_ejemplo.md y tarifas.md. Se abren en el orden del guion, cada uno con su zoom:
# 1 notas_reunion.md (14 habitaciones · Getsemaní → 70 % Booking · 18 % + la frase de Valentina → 15 de diciembre
#   → "unos 8 millones" con el pendiente del dominio y el hosting a la vista, sin resaltarlo)
# → 2 tarifas.md (tabla de servicios) → 3 empresa.md (vistazo) → 4 propuesta_ejemplo.md + OUTLINE de VS Code con los
#   encabezados 1. Resumen … 7. Siguientes pasos → calma.
# Archivos REALES de nodo-digital/, tal cual. Explorador, pestañas y editor iguales al 04_proyecto del Día 3.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 45
WRAPCOL = 80   # VS Code con "editor.wordWrap": "wordWrapColumn" y "editor.wordWrapColumn": 80 (ajuste real; número solo en el 1.er renglón)
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
leer = lambda *r: open(os.path.join(*r), encoding="utf-8").read().splitlines()
NOTAS = leer(ND, "notas_reunion.md")
TARIFAS = leer(ND, "tarifas.md")
EMPRESA = leer(ND, "empresa.md")
EJEMPLO = leer(ND, "propuesta_ejemplo.md")
assert (len(NOTAS), len(TARIFAS), len(EMPRESA), len(EJEMPLO)) == (32, 23, 18, 38)
CI.update({"markdown": "eb1d", "folder": "ea83", "symbol-string": "eb8d"})


# ================================================================ editor (Markdown con resaltado de VS Code Light Modern), igual que el Día 3
def md_inline(e):
    e = re.sub(r"`([^`]+)`", r'<span class="m-raw">`\1`</span>', e)
    e = re.sub(r"\*\*([^*]+)\*\*", r'<span class="m-b">**\1**</span>', e)
    return e


def md_lineas(lineas):
    out = []
    for raw in lineas:
        e = H.escape(raw, quote=False)
        if raw.startswith("#"):
            out.append(f'<span class="m-h">{e}</span>')
            continue
        m = re.match(r"^(\s*)(- |\d+\. |&gt; )(.*)$", e)
        if m:
            out.append(f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}')
            continue
        out.append(md_inline(e))
    return out


def editor_md(eid, ruta, lineas, ancho_ch=144, icono=None):
    """Editor de VS Code: migas de pan, números de línea, ajuste de línea y minimapa.
    Líneas #<eid>-l<n> (n desde 1); contenido desplazable #<eid>-code."""
    hl = md_lineas(lineas)
    filas = "".join(f'<div class="ml{" cur" if i == 0 else ""}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span><span class="t">{h or " "}</span></div>'
                    for i, h in enumerate(hl))
    mini = ""
    for raw in lineas:
        k = max(1, -(-len(raw) // ancho_ch))
        for j in range(k):
            largo = min(len(raw) - j * ancho_ch, ancho_ch)
            ind = len(raw) - len(raw.lstrip()) if j == 0 else 0
            col = "m-mh" if raw.startswith("#") else ""
            mini += f'<i class="{col}" style="margin-left:{ind * .6:.1f}px;width:{max(0, largo) * .6:.1f}px"></i>'
    migas = f'<span class="bc-s">{ci("chev-r")}</span>'.join(f"<span>{p}</span>" for p in ruta[:-1])
    migas += (f'<span class="bc-s">{ci("chev-r")}</span>' if len(ruta) > 1 else "") + f'<span class="bc-f">{icono or ci("markdown", "ic-md")}{ruta[-1]}</span>'
    return (f'<div class="ed2" id="{eid}"><div class="bc">{migas}</div>'
            f'<div class="ed-view"><div class="mdc" id="{eid}-code" style="--wch:{ancho_ch}ch">{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


# ================================================================ explorador: los cuatro archivos (sin propuestas/ ni CLAUDE.md)
def fila(fid, icono, nombre):
    return f'<div class="ex-r n0 f" id="{fid}">{icono}<span class="ex-n">{nombre}</span></div>'


MD_IC = ci("markdown", "ic-md")
# OUTLINE real de VS Code para un Markdown: el H1 con sus H2 colgando, ícono de símbolo de texto
TITULO = EJEMPLO[0].lstrip("# ").strip()
H2 = [l[3:].strip() for l in EJEMPLO if l.startswith("## ")]
assert len(H2) == 7 and H2[0] == "1. Resumen" and H2[-1] == "7. Siguientes pasos"
SYM = ci("symbol-string", "ic-sym")
OUTLINE = (f'<div class="ol-b h" id="ol4">'
           f'<div class="ol-r o0" id="ol4-h1"><span class="tw2">{ci("chev-d")}</span>{SYM}<span class="ol-n">{H.escape(TITULO)}</span></div>'
           + "".join(f'<div class="ol-r o1" id="ol4-{i + 1}">{SYM}<span class="ol-n">{H.escape(t)}</span></div>' for i, t in enumerate(H2))
           + '</div>')
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-em", MD_IC, "empresa.md")
         + fila("x-no", MD_IC, "notas_reunion.md")
         + fila("x-ej", MD_IC, "propuesta_ejemplo.md")
         + fila("x-ta", MD_IC, "tarifas.md")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec" id="ol4-sec"><span id="ol4-cr">{ci("chev-r")}</span><span id="ol4-cd" class="h">{ci("chev-d")}</span>'
         f'<b>OUTLINE</b><span class="ex-act h" id="ol4-act">{ci("collapse")}{ci("ellipsis")}</span></div>'
         f'{OUTLINE}<div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# un clic abre el archivo en la pestaña de vista previa (cursiva) y reemplaza al anterior, como en VS Code
ARCH = [("no", "notas_reunion.md", NOTAS), ("ta", "tarifas.md", TARIFAS), ("em", "empresa.md", EMPRESA), ("ej", "propuesta_ejemplo.md", EJEMPLO)]
TABS = ("".join(f'<div class="v-tab on prev h" id="tb-{k}">{MD_IC}<span>{n}</span><i class="ci tx">&#x{CI["close"]};</i></div>' for k, n, _ in ARCH)
        + f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
EDITOR = (f'<div id="wm4">{WATERMARK}</div><div class="ed-stack">'
          + "".join(f'<div class="h" id="w-{k}">{editor_md(k, [n], L, ancho_ch=WRAPCOL)}</div>' for k, n, L in ARCH)
          + '</div>')

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; }
.ex-r .ci { font-size: 16px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ic-md { color: #519aba; font-size: 15px !important; }
#ol4-sec .h { display: none; }
.ol-b { height: 236px; border-bottom: 1px solid #e5e5e5; padding-top: 1px; }
.ol-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; overflow: hidden; }
.ol-r.o0 { padding-left: 4px; } .ol-r.o1 { padding-left: 30px; }
.ol-r .tw2 { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ol-r .ci { font-size: 16px; }
.ol-n { overflow: hidden; text-overflow: ellipsis; }
.ic-sym { color: #424242; font-size: 15px !important; }
.v-tabs.h { display: none; }
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
#wm4 { position: absolute; inset: 0; }
.ed-stack { position: absolute; inset: 0; }
.ed-stack > div { position: absolute; inset: 0; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 2px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc .ci { font-size: 12px; } .bc-s { display: inline-flex; padding: 0 1px; color: #8a8a8a; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.ml.cur .n { color: #171184; }
.ml .t { width: var(--wch); white-space: pre-wrap; overflow-wrap: anywhere; }
.m-h { color: #800000; font-weight: 700; } .m-b { color: #000080; font-weight: 700; } .m-raw { color: #800000; }
.m-li { color: #0451a5; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.mm i.m-mh { background: #b46a6a; }
#st4 { display: none; gap: 22px; }
"""

VS = vscode("v4", ARBOL, EDITOR, TABS).replace('<div class="v-tabs">', '<div class="v-tabs h" id="tabs4">')
VS = VS.replace('<span class="st-r" id="v4-str"></span>',
                '<span class="st-r" id="v4-str"><span class="h" id="st4"><span>Ln 1, Col 1</span><span>Spaces: 2</span><span>UTF-8</span><span>LF</span>'
                '<span>{ } Markdown</span></span></span>')

cuerpo = escena("s4", 0, DUR, pantalla("cam4",
    menubar("m4", "Code", VSCODE_MENUS, fecha="vie 30 oct", hora="9:12")
    + f'<div class="app">{VS}</div>'
    + CURSOR("cur4")))
escribir("04_proyecto", DUR, cuerpo, CSS)
