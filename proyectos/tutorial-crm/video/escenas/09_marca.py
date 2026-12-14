# 09 · Paso 4a: personalizarlo con Claude. Cambios reales en el clon local (nunca subidos): marca Faro y paleta verde azulada
# (10 archivos, 40 +/40 −; se muestran líneas reales del diff) + reconstrucción del panel.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

P1 = "adapta la identidad visual a mi empresa, Agencia Faro: nombre, logo y colores (#0f6e63)"


def dif(lineas):
    out = ""
    for n, signo, txt in lineas:
        cls = "dif-q" if signo == "-" else "dif-a"
        out += tl_(f'      <span class="{cls}"> {n:>3} {signo} {H.escape(txt)} </span>')
    return out


def upd(gid, ruta, nombre, resumen, lineas):
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>Update</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  Updated <b>{nombre}</b> with {resumen}') + dif(lineas) + '</div></div>')


# historial real de la sesión (paso 3), visible arriba para que el panel no quede vacío
HIST = (usuario("u0", ["lee el proyecto, instala las dependencias y pon a funcionar el CRM con Docker"], oculto=False)
        + hecho("Read", "README.md", ["Read 210 lines"])
        + hecho("Bash", "./instalar.sh --completo --subred 172.30.240.0/24",
                ["Panel:     http://localhost:3000", "Chatwoot:  http://localhost:3010", '<span class="gr">… +36 lines (ctrl+o to expand)</span>']))
B = (HIST + bloque("x0", tl_("") + w('<span class="dot ok">⏺</span> Listo: el CRM está corriendo con datos de prueba.', 2), oculto=False)
     + usuario("u1", [P1])
     + herramienta("r1", "Read", "docs/personalizar.md", ["Read 88 lines"])
     + upd("e1", "frontend-crm/src/app/core/shared/components/logotipo/logotipo.component.ts", "logotipo.component.ts", "3 additions and 3 removals",
           [(25, "-", 'aria-label="Bizzgrowth CRM"'), (25, "+", 'aria-label="Faro CRM"'),
            (34, "-", '<span class="logotipo__nombre">Bizzgrowth</span>'), (34, "+", '<span class="logotipo__nombre">Faro</span>')])
     + upd("e2", "frontend-crm/src/styles/settings/_colors.scss", "_colors.scss", "20 additions and 20 removals",
           [(30, "-", "$core-primary-primary30: #193364;"), (31, "-", "$core-primary-primary40: #2c4b86;"),
            (30, "+", "$core-primary-primary30: #0a4f47;"), (31, "+", "$core-primary-primary40: #0f6e63;")])
     + herramienta("b1", "Bash", "docker compose up -d --build web", ["Container bizzgrowth-crm-web-1  Started"]))
TRANS = cc_panel(B, prompt=P1)
VS = armar_vs(arbol_repo(extra=[("f", ".env")]), "", tab("tb-rd", "README.md") + TABS_R, TRANS, modo="max").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("09_marca"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="20:06") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + titulo("tt", "PASO 4", "Personalízalo"))
escribir_escena("09_marca", cuerpo, ".dif-q, .dif-a { display: inline-block; min-width: 72ch; }")
