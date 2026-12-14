# v3 · 09 · Paso 4: personalizar con Claude Code. Cambios reales en el clon local (nunca subidos; registro/v3_cambios.md):
# el pedido → archivos que toca con su diff real (paleta, tipografía, logotipo, menú, campo nuevo) → reconstruye → resumen.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

P1 = "adapta todo el CRM a Agencia Faro, nuestra agencia de marketing: nombre, logo, colores, tipografía, menú, etapas y servicios"


def dif(lineas):
    return "".join(tl_(f'      <span class="{"dif-q" if s == "-" else "dif-a"}"> {n:>3} {s} {H.escape(tx)} </span>') for n, s, tx in lineas)


def upd(gid, ruta, nombre, resumen, lineas=()):
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>Update</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  Updated <b>{nombre}</b> with {resumen}') + dif(lineas) + '</div></div>')


HIST = (usuario("u0", ["lee el proyecto, instala las dependencias y pon a funcionar el CRM con Docker"], oculto=False)
        + hecho("Read", "README.md", ["Read 210 lines"])
        + bloque("x01", tl_("") + w('<span class="dot ok">⏺</span> Requisitos: Docker con Compose v2 y openssl. Corro el instalador con el perfil completo.', 2), oculto=False)
        + tl_("") + tl_('<span class="dot err">⏺</span> <b>Bash</b>(./instalar.sh --completo)')
        + salida(['<span class="t-err">failed to create network bizzgrowth-crm_default: all predefined address pools</span>',
                  '<span class="t-err">have been fully subnetted</span>'])
        + bloque("x02", tl_("") + w('<span class="dot ok">⏺</span> Docker se quedó sin rangos de red libres. Le doy una subred propia y vuelvo a correrlo.', 2), oculto=False)
        + hecho("Bash", "./instalar.sh --completo --subred 172.30.240.0/24",
                ["<b>Bizzgrowth CRM está en marcha</b>", "Panel:     http://localhost:3000", "Chatwoot:  http://localhost:3010"]))
FS = "frontend-crm/src/styles/settings/"
B = (HIST
     + usuario("u1", [P1])
     + upd("e1", FS + "_colors.scss", "_colors.scss", "51 additions and 43 removals",
           [(27, "+", "$faro-coral: #ee6a49;"), (32, "+", "$faro-arena: #f7f4ee;"),
            (39, "-", "$core-primary-primary40: #2c4b86;"), (39, "+", "$core-primary-primary40: #0f6e63;")])
     + upd("e2", FS + "_typography.scss", "_typography.scss", "3 additions and 3 removals",
           [(7, "-", '$font-family: "Open Sans", sans-serif;'), (7, "+", '$font-family: "Plus Jakarta Sans", sans-serif;')])
     + upd("e3", "frontend-crm/src/app/core/shared/components/logotipo/logotipo.component.ts", "logotipo.component.ts", "17 additions and 11 removals")
     + upd("e4", "frontend-crm/src/app/core/layout/main-layout/main-layout.component.ts", "main-layout.component.ts", "6 additions and 6 removals",
           [(154, "-", "texto: 'Pipeline'"), (154, "+", "texto: 'Embudo comercial'"), (179, "-", "texto: 'Inventario'")])
     + herramienta("w1", "Write", "backend/sql/002_presupuesto_pauta.sql", ["Wrote 6 lines: campo «presupuesto mensual de pauta» del prospecto"])
     + herramienta("b1", "Bash", "docker compose up -d --build api web", ["Container bizzgrowth-crm-web-1  Started"])
     + claude_texto("x1", "Listo: el panel ya es <b>Agencia Faro</b>. 53 archivos: logo de faro, paleta verde petróleo y coral, "
                    "Plus Jakarta Sans, menú de agencia sin Inventario y el campo nuevo «Presupuesto mensual de pauta». "
                    "Por la API: embudo de 6 etapas (Nuevo prospecto → Cliente activo) y 6 servicios de la agencia."))
TRANS = cc_panel(B, prompt=P1)
VS = armar_vs(arbol_repo(), "", tab("tb-rd", "README.md") + TABS_R, TRANS, modo="max").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
if __name__ == "__main__":
    capas = cap3("c0", "v3/antes/05_agenda.png")
    cuerpo = escena("s", 0, duracion("v3_09_personalizar"), pantalla("cam",
        f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="0:20")}</div>'
        + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="0:20")}</div>'
        + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAV_BIZZ)}</div>'
        + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
        + rotulo("rot", "Paso 4 · Personalizar con Claude Code"))
    CSS = """
    #v-term { zoom: 1.2; padding: 4px 12px; }
    #v-term .w { width: auto !important; }
    #flow { left: 12px; right: 12px; }
    .dif-q, .dif-a { display: inline-block; min-width: 62ch; }
    """
    escribir3("v3_09_personalizar", cuerpo, CSS)
