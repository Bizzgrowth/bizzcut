import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 04 · El proyecto de hoy (bloque 4 del guion, 03:00–04:15) · sistema de facturación de Nodo Digital
# VS Code a pantalla completa con la carpeta AI-CHALLENGE (aún sin .claude/): facturas/registro.csv, clientes.csv, empresa.md, tarifas.md.
# Se abren uno por uno con zoom: 1 empresa.md (NIT · Resolución DIAN y rango) → 2 clientes.csv (plazo_dias · retencion)
# → 3 tarifas.md (Servicios · IVA 19 % · Retención 4 %) → 4 facturas/registro.csv (última línea FE-0142; FE-0141 visible) → calma.
# Archivos REALES de nodo-digital/ y capturas/registro_inicial.csv, tal cual. Explorador, pestañas y editor iguales a 05_crear_skill.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 44
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
leer = lambda *r: open(os.path.join(*r), encoding="utf-8").read().splitlines()
EMPRESA = leer(ND, "empresa.md")
CLIENTES = leer(ND, "clientes.csv")
TARIFAS = leer(ND, "tarifas.md")
REGISTRO = leer(AQUI, "..", "capturas", "registro_inicial.csv")
assert (len(EMPRESA), len(CLIENTES), len(TARIFAS), len(REGISTRO)) == (18, 6, 23, 8)
CI.update({"markdown": "eb1d", "folder": "ea83"})


# ================================================================ editor (Markdown con resaltado de VS Code Light Modern), igual que 05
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


def csv_lineas(lineas, eid):
    """CSV en texto plano (VS Code sin extensiones no lo colorea). Los dos últimos campos van en un <span> sin estilo
    (#<eid>-c<n>) solo para poder medirlos con M.medir."""
    out = []
    for i, raw in enumerate(lineas):
        partes = raw.rsplit(",", 2)
        if len(partes) == 3:
            out.append(H.escape(partes[0] + ",", quote=False) + f'<span id="{eid}-c{i + 1}">{H.escape(partes[1] + "," + partes[2], quote=False)}</span>')
        else:
            out.append(H.escape(raw, quote=False))
    return out


def editor_md(eid, ruta, lineas, ancho_ch=144, icono=None, plano=False):
    """Editor de VS Code: migas de pan, números de línea, ajuste de línea (Markdown) y minimapa.
    plano=True: CSV sin resaltado ni ajuste. Líneas #<eid>-l<n> (n desde 1); contenido desplazable #<eid>-code."""
    hl = csv_lineas(lineas, eid) if plano else md_lineas(lineas)
    filas = "".join(f'<div class="ml{" cur" if i == 0 else ""}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span><span class="t">{h or " "}</span></div>'
                    for i, h in enumerate(hl))
    mini = ""
    for raw in lineas:
        if plano:
            raw = raw[:ancho_ch]
        k = max(1, -(-len(raw) // ancho_ch))
        for j in range(k):
            largo = min(len(raw) - j * ancho_ch, ancho_ch)
            ind = len(raw) - len(raw.lstrip()) if j == 0 else 0
            col = "m-mh" if raw.startswith("#") else ""
            mini += f'<i class="{col}" style="margin-left:{ind * .6:.1f}px;width:{max(0, largo) * .6:.1f}px"></i>'
    migas = f'<span class="bc-s">{ci("chev-r")}</span>'.join(f"<span>{p}</span>" for p in ruta[:-1])
    migas += (f'<span class="bc-s">{ci("chev-r")}</span>' if len(ruta) > 1 else "") + f'<span class="bc-f">{icono or ci("markdown", "ic-md")}{ruta[-1]}</span>'
    return (f'<div class="ed2" id="{eid}"><div class="bc">{migas}</div>'
            f'<div class="ed-view"><div class="mdc{" nw" if plano else ""}" id="{eid}-code" style="--wch:{ancho_ch}ch">{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


# ================================================================ explorador (mismo árbol que 05, todavía sin .claude/)
def fila(fid, nivel, icono, nombre, extra=""):
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}">{icono}<span class="ex-n">{nombre}</span></div>'


MD_IC = ci("markdown", "ic-md")
CSV_IC = f'<i class="ci ic-csv">&#x{CI["file"]};</i>'
TW_D = f'<span class="tw2"><i class="ci">&#x{CI["chev-d"]};</i></span>'
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-fa", 0, TW_D, "facturas")
         + fila("x-rg", 1, CSV_IC, "registro.csv")
         + fila("x-cl", 0, CSV_IC, "clientes.csv", " f")
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# un clic abre el archivo en la pestaña de vista previa (cursiva) y reemplaza al anterior, como en VS Code
ARCH = [("em", "empresa.md", MD_IC), ("cl", "clientes.csv", CSV_IC), ("ta", "tarifas.md", MD_IC), ("rg", "registro.csv", CSV_IC)]
TABS = ("".join(f'<div class="v-tab on prev h" id="tb-{k}">{ic}<span>{n}</span><i class="ci tx">&#x{CI["close"]};</i></div>' for k, n, ic in ARCH)
        + f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
EDITOR = (f'<div id="wm4">{WATERMARK}</div><div class="ed-stack">'
          + f'<div class="h" id="w-em">{editor_md("em", ["empresa.md"], EMPRESA)}</div>'
          + f'<div class="h" id="w-cl">{editor_md("cl", ["clientes.csv"], CLIENTES, icono=CSV_IC, plano=True)}</div>'
          + f'<div class="h" id="w-ta">{editor_md("ta", ["tarifas.md"], TARIFAS)}</div>'
          + f'<div class="h" id="w-rg">{editor_md("rg", ["facturas", "registro.csv"], REGISTRO, ancho_ch=200, icono=CSV_IC, plano=True)}</div>'
          + '</div>')

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tw2 { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-r.act { background: #e4e6f1; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ic-md { color: #519aba; font-size: 15px !important; }
.ic-csv { color: #8dc149; font-size: 15px !important; }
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
.mdc.nw .ml .t { white-space: pre; overflow: hidden; }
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
                '<span id="lg-md">{ } Markdown</span><span id="lg-tx" class="h">Plain Text</span></span></span>')

cuerpo = escena("s4", 0, DUR, pantalla("cam4",
    menubar("m4", "Code", VSCODE_MENUS, fecha="mié 28 oct", hora="10:11")
    + f'<div class="app">{VS}</div>'
    + CURSOR("cur4")))
escribir("04_proyecto", DUR, cuerpo, CSS)
