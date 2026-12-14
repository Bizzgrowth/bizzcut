# 10 · Paso 4: adaptarlo con Claude, cambios reales en el clon local (nunca subidos): marca Faro y paleta verde azulada
# (10 archivos, 40 +/40 −; se muestran las líneas reales del diff) + reconstrucción de web; luego la IA: PATCH de la sección
# «comportamiento» (nombre Luz, identidad de Agencia Faro) y publicación (versión 2).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

P1 = "cámbiale el nombre a Agencia Faro y ponle mis colores (#0f6e63)"
P2 = "ajusta el agente de IA para mi agencia de marketing: que se llame Luz"


def dif(lineas):
    out = ""
    for n, signo, txt in lineas:
        cls = "dif-q" if signo == "-" else "dif-a"
        out += tl_(f'      <span class="{cls}"> {n:>3} {signo} {H.escape(txt)} </span>')
    return out


def upd(gid, ruta, nombre, resumen, lineas):
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>Update</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  Updated <b>{nombre}</b> with {resumen}') + dif(lineas) + '</div></div>')


B = (bloque("x0", tl_("") + w('<span class="dot ok">⏺</span> Listo: el CRM está corriendo con datos de prueba.', 2), oculto=False)
     + usuario("u1", [P1])
     + herramienta("r1", "Read", "docs/personalizar.md", ["Read 88 lines"])
     + upd("e1", "frontend-crm/src/app/core/shared/components/logotipo/logotipo.component.ts", "logotipo.component.ts", "3 additions and 3 removals",
           [(25, "-", 'aria-label="Bizzgrowth CRM"'), (25, "+", 'aria-label="Faro CRM"'),
            (34, "-", '<span class="logotipo__nombre">Bizzgrowth</span>'), (34, "+", '<span class="logotipo__nombre">Faro</span>')])
     + upd("e2", "frontend-crm/src/styles/settings/_colors.scss", "_colors.scss", "20 additions and 20 removals",
           [(30, "-", "$core-primary-primary30: #193364;"), (31, "-", "$core-primary-primary40: #2c4b86;"),
            (30, "+", "$core-primary-primary30: #0a4f47;"), (31, "+", "$core-primary-primary40: #0f6e63;")])
     + herramienta("b1", "Bash", "docker compose up -d --build web", ["Container bizzgrowth-crm-web-1  Started"])
     + claude_texto("x1", f"Listo: el panel ya dice <b>Faro CRM</b> y usa tu verde azulado. Cambié 10 archivos (logo, favicon, título, manifiesto y paleta) y reconstruí el panel.")
     + usuario("u2", [P2])
     + herramienta("p1", "Bash", 'curl -s -X PATCH localhost:4000/api/ia/secciones/comportamiento -d \'{"valor":{"nombreAsistente":"Luz",…}}\'',
                   ['{"clave":"comportamiento","estado":"borrador","revision":2,…}'])
     + herramienta("p2", "Bash", "curl -s -X POST localhost:4000/api/ia/publicar", ['{"version":2,…}'])
     + claude_texto("x2", "Publicado. La asistente ahora se llama <b>Luz</b> y se presenta como la asistente virtual de Agencia Faro: estrategia de marca, redes sociales y lanzamientos."))
TRANS = cc_panel(B)
VS = armar_vs(arbol_repo(extra=[("f", ".env")]), "", tab("tb-rd", "README.md") + TABS_R, TRANS, modo="max").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("10_adaptar", 0.9, 1.4), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="20:06") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + titulo("tt", "PASO 4", "Hazlo tuyo"))
CSS = ".dif-q, .dif-a { display: inline-block; min-width: 72ch; }\n#in-tx { }"
escribir_escena("10_adaptar", cuerpo, CSS, cola=0.9, voz0=1.4)
