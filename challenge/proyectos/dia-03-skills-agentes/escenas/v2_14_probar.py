import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_14 · Probar la skill (13:40.1–14:12.1 del montaje, 32.0 s). Misma sesión de v2_12 (lo anterior queda arriba).
# Pedido a Clínica Sonríe → Skill(facturar) sola → Read de empresa, clientes, tarifas, registro y plantilla → Write FOL-2026-0017.html
# → anota en el registro → open → resumen con la tabla (retención y total) → la factura en Chrome, recorrida.
from componentes import *  # noqa
from comun3 import *  # noqa
from comun3 import _ico

DUR = 32.0
SKILL = leer(".claude/skills/facturar/SKILL.md").rstrip("\n")
SKILL = SKILL.replace('con `Add-Content -Encoding utf8 -NoNewline` escribiendo la fila seguida de "`n", o con Edit',
                      'con `echo "<fila>" >> facturas/registro.csv` o con Edit')
PEDIDO = ["Factura a ", "Clínica Sonríe la gestión de redes sociales de octubre y tres ", "horas de soporte técnico."]
PROMPT_SKILL = ("Crea una skill llamada facturar. Cuando te pida generar una factura para un cliente, consulta sus datos en clientes.csv. "
                "Utiliza los precios, las reglas de tarifas y los datos de mi empresa. Verifica cuál es el siguiente número de factura, "
                "calcula los impuestos correspondientes y genera una factura profesional con todos los datos. "
                "Guárdala en facturas y actualiza el registro histórico.")


def fila(fid, nivel, nombre, oculto=False, extra=""):
    pad = 10 + nivel * 12 + 16
    return (f'<div class="ar-f{" h" if oculto else ""}{extra}" id="{fid}" style="padding-left:{pad}px">'
            f'{_ico(nombre)}<span>{nombre}</span></div>')


def carpeta(fid, nivel, nombre):
    return (f'<div class="ar-f dir" id="{fid}" style="padding-left:{10 + nivel * 12}px">{ci("chev-d")}<span>{nombre}</span></div>')


SL = '<i class="sl">/</i>'
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>{CARPETA.upper()}</b></div><div class="ar">'
         + carpeta("x-sk", 0, f".claude{SL}skills{SL}facturar")
         + fila("x-pl", 1, "plantilla.html") + fila("x-sm", 1, "SKILL.md", extra=" act")
         + carpeta("x-docs", 0, "docs") + fila("x-ctx", 1, "contexto-inicial.md")
         + carpeta("x-fac", 0, "facturas") + fila("x-f17", 1, "FOL-2026-0017.html", True) + fila("x-reg", 1, "registro.csv")
         + fila("x-cmd", 0, "CLAUDE.md") + fila("x-cli", 0, "clientes.csv") + fila("x-emp", 0, "empresa.md")
         + fila("x-fmd", 0, "Facturacion.md") + fila("x-tar", 0, "tarifas.md")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div>'
         f'<div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')
TABS = tab("tarifas.md", False) + tab("SKILL.md", True)
EDITOR = f'<div class="edw">{md_editor("es", SKILL)}</div>'

C = lambda t: f"<code>{t}</code>"
# lo de v2_12 (queda arriba, desplazado)
ANTES = (cc_user("u1", PROMPT_SKILL, False)
         + cc_txt("x1", f'Voy a revisar los archivos del proyecto ({C("empresa.md")}, {C("clientes.csv")}, {C("tarifas.md")} y el registro) '
                        f'y luego creo la skill {C("facturar")}.', False)
         + cc_tool("r1", "Read", "empresa.md", "Read 20 lines", False) + cc_tool("r2", "Read", "clientes.csv", "Read 7 lines", False)
         + cc_tool("r3", "Read", "tarifas.md", "Read 23 lines", False) + cc_tool("r4", "Read", "facturas/registro.csv", "Read 9 lines", False)
         + cc_txt("x2", "Ahora creo la skill con sus instrucciones y una plantilla HTML profesional.", False)
         + cc_tool("w1", "Write", ".claude/skills/facturar/SKILL.md", "Wrote 91 lines to .claude/skills/facturar/SKILL.md", False)
         + cc_tool("w2", "Write", ".claude/skills/facturar/plantilla.html", "Wrote 138 lines to .claude/skills/facturar/plantilla.html", False)
         + cc_txt("x3", f'Listo. Creé la skill {C("facturar")} en {C(".claude/skills/facturar/")} con dos archivos:'
                        f'<div class="li"><b>SKILL.md</b>: leer {C("empresa.md")}, {C("clientes.csv")}, {C("tarifas.md")} y el registro; calcular subtotal, '
                        f'IVA del 19 %, retención del 4 % si el cliente la aplica y total a pagar; tomar el consecutivo que sigue (hoy, FOL-2026-0017); '
                        f'guardar {C("facturas/&lt;numero&gt;.html")} y anotarla en {C("facturas/registro.csv")}.</div>'
                        f'<div class="li"><b>plantilla.html</b>: la factura lista para imprimir, con los datos de Taller Norte, el cliente, '
                        f'la resolución DIAN, los ítems y los totales.</div>'
                        f'<div class="sp6">Para usarla basta con algo como "Factúrale a Café Alto Bonito el mantenimiento de octubre".</div>', False))
# run2 adaptado a Taller Norte y FOL-2026-0017 (acortado; cifras del MAPA)
TABLA = ('<table class="cct2"><tr class="th"><td>Concepto</td><td>Valor</td></tr>'
         '<tr><td>Subtotal</td><td>$2.085.000</td></tr><tr><td>IVA (19 %)</td><td>$396.150</td></tr>'
         '<tr id="t-ret"><td>Retención en la fuente (4 %)</td><td>− $83.400</td></tr>'
         '<tr id="t-tot"><td><b>Total a pagar</b></td><td><b>$2.397.750</b></td></tr></table>')
RESUMEN = ('<div id="y3-0">Factura emitida: <b>FOL-2026-0017</b> a Clínica Sonríe S.A.S.</div>'
           '<div class="li"><b>Fecha:</b> 30 de octubre de 2026. <b>Vencimiento:</b> 29 de noviembre de 2026 (30 días).</div>'
           '<div class="li">Gestión de redes sociales · octubre 2026: 1 mes × $1.800.000 = $1.800.000</div>'
           '<div class="li">Soporte técnico · 3 horas: 3 × $95.000 = $285.000</div>'
           + TABLA +
           f'<div id="y3-f">Guardada en {C("facturas/FOL-2026-0017.html")} y anotada en el registro como pendiente.</div>'
           f'<div>El cliente aplica retención ({C("clientes.csv")}), por eso se descontó el 4 %.</div>')
ENTRADA = (f'<div class="ccin" id="in"><div class="ccin-b"><span class="ccg">❯</span> '
           + "".join(f'<span class="tw" id="p{k}">{t}</span>' for k, t in enumerate(PEDIDO))
           + '<span class="caret" id="in-c"></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')
SPIN = (f'<div class="ccspin h" id="spl">{spinner("sp", "<span id=sp-a>Thinking…</span><span id=sp-b class=h>Crafting…</span>")}'
        f' <span class="ccg">(esc to interrupt)</span></div>')
FLOW = (f'<div id="flow">{cc_banner()}' + ANTES
        + cc_user("u2", "".join(PEDIDO))
        + cc_txt("y1", f'Voy a usar la skill {C("facturar")} para la factura de Clínica Sonríe.')
        + cc_tool("k1", "Skill", "facturar", "Successfully loaded skill")
        + cc_tool("q1", "Read", "empresa.md", "Read 20 lines")
        + cc_tool("q2", "Read", "clientes.csv", "Read 7 lines")
        + cc_tool("q3", "Read", "tarifas.md", "Read 23 lines")
        + cc_tool("q4", "Read", "facturas/registro.csv", "Read 9 lines")
        + cc_tool("q5", "Read", ".claude/skills/facturar/plantilla.html", "Read 138 lines")
        + cc_txt("y2", "Cálculos: subtotal $2.085.000, IVA $396.150, retención $83.400, total $2.397.750. Número: <b>FOL-2026-0017</b>.")
        + cc_tool("wf", "Write", "facturas/FOL-2026-0017.html", "Wrote 151 lines to facturas/FOL-2026-0017.html")
        + cc_tool("ur", "Update", "facturas/registro.csv", "Updated facturas/registro.csv with 1 addition")
        + cc_tool("bo", "Bash", "open facturas/FOL-2026-0017.html", "(No content)")
        + cc_txt("y3", RESUMEN)
        + SPIN + ENTRADA + '</div>')

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=540)
URL = "file:///Users/dayanne/Documents/Facturación - Marketing/facturas/FOL-2026-0017.html"
CH = chrome("ch", URL, factura("fx", **F17), "FOL-2026-0017.html", None)
CUERPO = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mbC">{barra("bC", "Chrome")}</div><div id="mbV">{barra("bV", "Code")}</div>'
    f'<div class="app" id="aV">{VS}</div><div class="app" id="aC">{CH}</div>'))

CSS_PROPIO = r"""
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
#es .cl > span:last-child { white-space:pre-wrap; width:82ch; }
.ccx table.cct2 { margin:8px 0 6px; } .ccx table.cct2 td { border-color:#5a5a5a; padding:1px 12px; }
.ccx table.cct2 td:last-child { text-align:right; } .ccx table.cct2 tr.th td { color:#bdbdbd; font-weight:700; }
"""

escribir("v2_14_probar", DUR, CUERPO, css_extra=CSS3 + CSS_PROPIO)
