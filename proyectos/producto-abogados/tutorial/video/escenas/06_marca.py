# 06 · Marca y nombres con Claude Code (cambios reales en la copia local del repo, rama restrepo-contadores, nunca subida):
# el pedido de la voz → logo, paleta y fuente, negocio.json (Expedientes → Procesos, Audiencias y plazos → Vencimientos),
# reconstruye el panel → segundo pedido: las etapas → datos-restrepo.mjs → el tablero real de Procesos con la marca nueva.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc_ab import *  # noqa: F403
from marcas import *  # noqa: F403

P1 = ("Cambia la marca a Restrepo Contadores, con este logo [Image #1] y estos colores: azul #1E4A78 y verde #23856B. "
      "Lo que dice expedientes, llámalo procesos, y lo que dice audiencias, vencimientos")
P2 = "Las etapas son otras: documentos recibidos, en revisión, declaración presentada, pago confirmado"
B = (HIST_INSTALA
     + usuario("u1", [P1])
     + upd("e1", FA + "marca-restrepo.svg", "", "", verbo="Write", hecho_txt="Wrote 7 lines to <b>marca-restrepo.svg</b>")
     + upd("e2", FS + "settings/_restrepo.scss", "", "", verbo="Write",
           hecho_txt="Wrote 148 lines to <b>_restrepo.scss</b>: paleta azul y verde, Manrope")
     + upd("e3", FA + "negocio.json", "negocio.json", "17 additions and 17 removals",
           [(3, "-", '"nombre": "Vega & Andrade Abogados",'), (3, "+", '"nombre": "Restrepo Contadores",'),
            (20, "-", '"/panel/pipeline-asesoras": "Expedientes",'), (20, "+", '"/panel/pipeline-asesoras": "Procesos",'),
            (31, "-", '"PANEL.SEGUIMIENTO": "Audiencias y plazos",'), (31, "+", '"PANEL.SEGUIMIENTO": "Vencimientos",')])
     + herramienta("b1", "Bash", "docker compose up -d --build web", ["Container restrepo-web-1  Started"])
     + claude_texto("x1", "Listo: el panel ya es <b>Restrepo Contadores</b>, con su logo, la paleta azul y verde y Manrope. "
                    "Expedientes ahora es Procesos y Audiencias y plazos, Vencimientos.")
     + usuario("u2", [P2])
     + upd("e4", "scripts/datos-restrepo.mjs", "datos-restrepo.mjs", "4 additions and 4 removals",
           [(81, "+", "{ nombre: 'Documentos recibidos', color: '#5b6b7e' },"), (82, "+", "{ nombre: 'En revisión', color: '#a3650f' },"),
            (83, "+", "{ nombre: 'Declaración presentada', color: '#1e4a78' },"), (84, "+", "{ nombre: 'Pago confirmado', color: '#23856b' },")])
     + herramienta("b2", "Bash", "node scripts/datos-restrepo.mjs", ["Pipeline… Clientes… Listo."]))
VS, TRANS = vs_cc(B, P1)
VS = VS.replace(TRANS, segundo_prompt(TRANS, P2))
capas = cap3("c0", "restrepo/procesos.png", extra=resalte("hc", *R_COLS))
cuerpo = escena("s", 0, dur_de("06_marca"), pantalla("cam",
    f'<div id="mb-q">{menubar("mq", "Finder", FINDER_MENUS, fecha=FECHA_T, hora="9:08")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="9:08")}</div>'
    + f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="9:12")}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + f'<div class="app" id="a-sf" style="opacity:0">{safari("sf", "localhost:3000/panel/pipeline-asesoras", capas, favicon=FAV_RC)}</div>'
    + CURSOR("cur")))
escribir_t("06_marca", cuerpo, CSS_CC + CSS_MARCA)
