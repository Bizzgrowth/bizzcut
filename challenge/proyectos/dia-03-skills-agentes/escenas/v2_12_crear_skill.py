import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_12 · Crear la skill (12:30.4–13:26.8 del montaje, 56.43 s)
# Puente: Folio en Chrome → VS Code oscuro con Claude Code en la terminal → se escribe el prompt de la skill (al ritmo de su voz)
# → Read de los 4 archivos → Write SKILL.md y plantilla.html → aparece .claude/skills/facturar → se abre SKILL.md
# → zoom a name/description → los pasos (qué y cómo ejecutar).
from componentes import *  # noqa
from comun3 import *  # noqa
from comun3 import _ico

DUR = 56.43
SKILL = leer(".claude/skills/facturar/SKILL.md").rstrip("\n")
# su Mac: la línea del Paso 7 que nombraba PowerShell muestra el equivalente de macOS (mismo número de líneas)
SKILL = SKILL.replace('con `Add-Content -Encoding utf8 -NoNewline` escribiendo la fila seguida de "`n", o con Edit',
                      'con `echo "<fila>" >> facturas/registro.csv` o con Edit')
assert len(SKILL.split("\n")) == 91

# prompt limpio (MAPA), partido en los tramos que ella dice
PROMPT = ["Crea una skill llamada facturar. ",
          "Cuando te pida generar una factura para un cliente, consulta sus datos en clientes.csv. ",
          "Utiliza los precios, las reglas de tarifas y los datos de mi empresa. ",
          "Verifica cuál es el siguiente número de factura, calcula los impuestos correspondientes y genera una factura profesional con todos los datos. ",
          "Guárdala en facturas y actualiza el registro histórico."]


# ---------------------------------------------------------------- explorador (carpetas compactas como VS Code)
def fila(fid, nivel, nombre, oculto=False, extra=""):
    pad = 10 + nivel * 12 + 16
    return (f'<div class="ar-f{" h" if oculto else ""}{extra}" id="{fid}" style="padding-left:{pad}px">'
            f'{_ico(nombre)}<span>{nombre}</span></div>')


def carpeta(fid, nivel, nombre, abierta=True, oculto=False):
    pad = 10 + nivel * 12
    chev = (f'<span id="{fid}-cr" class="{"h" if abierta else ""}">{ci("chev-r")}</span>'
            f'<span id="{fid}-cd" class="{"" if abierta else "h"}">{ci("chev-d")}</span>')
    return (f'<div class="ar-f dir{" h" if oculto else ""}" id="{fid}" style="padding-left:{pad}px">{chev}'
            f'<span>{nombre}</span></div>')


SL = '<i class="sl">/</i>'
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>{CARPETA.upper()}</b></div><div class="ar">'
         + carpeta("x-sk", 0, f".claude{SL}skills{SL}facturar", abierta=False, oculto=True)
         + fila("x-pl", 1, "plantilla.html", True) + fila("x-sm", 1, "SKILL.md", True)
         + carpeta("x-docs", 0, "docs") + fila("x-ctx", 1, "contexto-inicial.md")
         + carpeta("x-fac", 0, "facturas") + fila("x-reg", 1, "registro.csv")
         + fila("x-cmd", 0, "CLAUDE.md") + fila("x-cli", 0, "clientes.csv") + fila("x-emp", 0, "empresa.md")
         + fila("x-fmd", 0, "Facturacion.md") + fila("x-tar", 0, "tarifas.md", extra=" act")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div>'
         f'<div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

TABS = tab("tarifas.md", True, "tbT") + tab("SKILL.md", False, "tbS").replace('class="v-tab"', 'class="v-tab h"', 1)
EDITOR = (f'<div class="edw" id="edT">{md_editor("et", leer("tarifas.md").rstrip(chr(10)))}</div>'
          f'<div class="edw h" id="edS"><div class="skw" id="sk-scroll">{md_editor("es", SKILL)}</div></div>')

# ---------------------------------------------------------------- Claude Code (run1 adaptado a Taller Norte, acortado)
C = lambda t: f"<code>{t}</code>"
PROMPT_TXT = "".join(PROMPT)
ENTRADA = (f'<div class="ccin" id="in"><div class="ccin-b"><span class="ccg">❯</span> '
           f'<span id="in-ph" class="ccg">Try "how does &lt;filepath&gt; work?"</span>'
           + "".join(f'<span class="tw" id="p{k}">{t}</span>' for k, t in enumerate(PROMPT))
           + '<span class="caret" id="in-c"></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')
SPIN = (f'<div class="ccspin h" id="spl">{spinner("sp", "<span id=sp-a>Thinking…</span><span id=sp-b class=h>Crafting…</span>")}'
        f' <span class="ccg">(esc to interrupt)</span></div>')
RESUMEN = (f'Listo. Creé la skill {C("facturar")} en {C(".claude/skills/facturar/")} con dos archivos:'
           f'<div class="li"><b>SKILL.md</b>: leer {C("empresa.md")}, {C("clientes.csv")}, {C("tarifas.md")} y el registro; calcular subtotal, '
           f'IVA del 19 %, retención del 4 % si el cliente la aplica y total a pagar; tomar el consecutivo que sigue (hoy, FOL-2026-0017); '
           f'guardar {C("facturas/&lt;numero&gt;.html")} y anotarla en {C("facturas/registro.csv")}.</div>'
           f'<div class="li"><b>plantilla.html</b>: la factura lista para imprimir, con los datos de Taller Norte, el cliente, '
           f'la resolución DIAN, los ítems y los totales.</div>'
           f'<div class="sp6">Para usarla basta con algo como "Factúrale a Café Alto Bonito el mantenimiento de octubre".</div>')
# final de la sesión anterior (Claude acaba de terminar Folio): la caja del prompt queda abajo, como en una sesión larga
ANTES = (cc_user("u0", "Sigue con la fase 4 del TABLERO y avísame cuando Folio esté listo para probarlo.", False)
         + cc_tool("b0", "Bash", "npm test", "42 passed (3.1s)", False)
         + cc_tool("e0", "Update", "TABLERO.md", "Updated TABLERO.md with 6 additions and 2 removals", False)
         + cc_tool("e1", "Update", "BITACORA.md", "Updated BITACORA.md with 9 additions", False)
         + cc_txt("x0", f'Fase 4 terminada. Folio corre en {C("http://localhost:3020")}:'
                        '<div class="li">Dashboard con lo facturado, cobrado, por cobrar y vencido del mes.</div>'
                        '<div class="li">Facturas, cotizaciones y recurrentes, con sus estados y filtros.</div>'
                        f'<div class="li">Clientes y servicios leídos de {C("clientes.csv")} y {C("tarifas.md")}.</div>'
                        'BITÁCORA y TABLERO quedaron al día.', False))
FLOW = (f'<div id="flow">{cc_banner()}' + ANTES
        + cc_user("u1", PROMPT_TXT)
        + cc_txt("x1", f'Voy a revisar los archivos del proyecto ({C("empresa.md")}, {C("clientes.csv")}, {C("tarifas.md")} y el registro) '
                       f'y luego creo la skill {C("facturar")}.')
        + cc_tool("r1", "Read", "empresa.md", "Read 20 lines")
        + cc_tool("r2", "Read", "clientes.csv", "Read 7 lines")
        + cc_tool("r3", "Read", "tarifas.md", "Read 23 lines")
        + cc_tool("r4", "Read", "facturas/registro.csv", "Read 9 lines")
        + cc_txt("x2", "Ahora creo la skill con sus instrucciones y una plantilla HTML profesional.")
        + cc_tool("w1", "Write", ".claude/skills/facturar/SKILL.md", "Wrote 91 lines to .claude/skills/facturar/SKILL.md")
        + cc_tool("w2", "Write", ".claude/skills/facturar/plantilla.html", "Wrote 138 lines to .claude/skills/facturar/plantilla.html")
        + cc_txt("x3", RESUMEN)
        + SPIN + ENTRADA + '</div>')

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=540)
CH = chrome("ch", "localhost:3020", folio("fo", "dash", folio_dashboard("fo")))
CUERPO = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mbC">{barra("bC", "Chrome")}</div><div id="mbV">{barra("bV", "Code")}</div>'
    f'<div class="app" id="aV">{VS}</div><div class="app" id="aC">{CH}</div>' + CURSOR("cur")))

CSS_PROPIO = r"""
/* terminal un punto más grande (se lee a ≥20 px con zoom 1,25) */
#v-term.term { font-size:14px; line-height:18px; padding:6px 20px; }
#flow { position:relative; }
#v .h, #flow .h, #in .h { display:none; }
#v-term .ccin-h { font-size:12.5px; }
#v-term .ccu { margin:10px 0 6px; }
#v-term .ccx { line-height:18px; }
.ccspin { margin-top:10px; display:flex; gap:6px; align-items:center; }
.sp6 { margin-top:6px; }
.sl { font-style:normal; color:#8b8b8b; margin:0 2px; }
.ar-f.act { background:#37373d; }
.ar-f.dir .ci { font-size:14px; }
.edw { position:absolute; inset:0; overflow:hidden; }
.skw { position:absolute; left:0; right:0; top:0; }
/* SKILL.md con ajuste de línea (Markdown) a 78 columnas: el texto queda a la izquierda, lejos de la esquina de Dayanne */
#es .cl > span:last-child { white-space:pre-wrap; width:82ch; }
#es .cl.hl { background:rgba(255,213,79,.12); box-shadow: inset 3px 0 0 #ffd54f; }
"""

escribir("v2_12_crear_skill", DUR, CUERPO, css_extra=CSS3 + CSS_PROPIO)
