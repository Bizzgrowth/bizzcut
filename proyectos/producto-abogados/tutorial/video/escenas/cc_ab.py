# Piezas de la sesión de Claude Code del tutorial (VS Code con el repo de Bizzgrowth Abogados).
from comun import *  # noqa: F403
import html as H

OK = '<span style="color:#3fa96b">✔</span>'
FS = "frontend-crm/src/styles/"
FA = "frontend-crm/public/assets/"


def dif(lineas):
    return "".join(tl_(f'      <span class="{"dif-q" if s == "-" else "dif-a"}"> {n:>3} {s} {H.escape(tx)} </span>') for n, s, tx in lineas)


def upd(gid, ruta, nombre, resumen, lineas=(), verbo="Update", hecho_txt=None):
    r = hecho_txt or f'Updated <b>{nombre}</b> with {resumen}'
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>{verbo}</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  {r}') + dif(lineas) + '</div></div>')


HIST_INSTALA = (usuario("u0", ["Instala este proyecto con Docker, con el estudio de ejemplo, su asistente y el simulador de "
                               "WhatsApp. Luego dime cómo entro"], oculto=False)
                + hecho("Read", "README.md", ["Read 142 lines"])
                + hecho("Bash", "./instalar.sh --completo --simulador --subred 10.86.0.0/24", ["<b>Bizzgrowth CRM está en marcha</b>"])
                + hecho("Bash", "node scripts/datos-vega.mjs && node scripts/ia-vega.mjs && node scripts/sincronizar-ia.mjs", ["Listo."])
                + bloque("x0", tl_("") + w('<span class="dot ok">⏺</span> Listo: Bizzgrowth Abogados está corriendo con el estudio de ejemplo. '
                                           'Panel en <span class="icode">http://localhost:3000</span>; usuarios y contraseñas en '
                                           '<span class="icode">.env</span>.', 2), oculto=False))


def segundo_prompt(trans, texto, n=2):
    """Añade una segunda línea de entrada (#in-tx{n} con #tw-p{n}) a la caja del prompt de cc_panel."""
    fila = (f'<div class="tr w h" id="in-tx{n}" style="padding-left:2ch;text-indent:-2ch">❯ <span class="tw" id="tw-p{n}">'
            f'{H.escape(texto)}</span><span class="caret"></span></div>')
    i = trans.index('id="in-tx"')
    j = trans.index("</div>", i) + len("</div>")
    return trans[:j] + fila + trans[j:]


CSS_CC = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
.dif-q, .dif-a { display: inline-block; min-width: 64ch; }
"""


def vs_cc(bloques, prompt, editor_nombre="README.md", editor_lineas=None, modo="max"):
    trans = cc_panel(bloques, prompt=prompt, ruta="~/bizzgrowth-abogados").replace("bizzgrowth-crm %", "bizzgrowth-abogados %")
    ed = editor_md("rd", editor_nombre, editor_lineas or readme_ab())
    return vs_ab(arbol_ab(sel=editor_nombre), ed, tab("tb-rd", editor_nombre) + TABS_R, trans, modo=modo), trans
