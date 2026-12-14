# 08 · La asistente: el pedido (documentos según el trámite, nunca opinar, pasar a un contador) → ia-restrepo.mjs real
# (comportamiento, conocimiento por trámite) → IA › Comportamiento en el panel: «Nunca hacer» y cuándo pasar a una persona.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc_ab import *  # noqa: F403
from marcas import *  # noqa: F403

P1 = ("Enséñale a la asistente qué documentos pedir según el trámite, y que nunca opine sobre un caso: si le preguntan "
      "algo de fondo, que pase la conversación a un contador")
B = (HIST_INSTALA
     + usuario("u1", [P1])
     + upd("e1", "scripts/ia-restrepo.mjs", "", "", verbo="Write", hecho_txt="Wrote 97 lines to <b>ia-restrepo.mjs</b>")
     + bloque("e1x", dif([(40, "+", "nuncaHacer: 'Nunca opinas sobre un caso ni das asesoría tributaria…',"),
                          (42, "+", "'Pregunta algo de fondo sobre su caso: si tiene que declarar…',"),
                          (76, "+", "['documentos-renta', …, 'Para la renta de persona natural: cédula, RUT…'],"),
                          (78, "+", "['documentos-nomina', …], ['documentos-sas', …],")]))
     + herramienta("b1", "Bash", "node scripts/ia-restrepo.mjs && node scripts/sincronizar-ia.mjs",
                   ["Datos del negocio… Comportamiento… Conocimiento… Publicar… Listo."]))
VS, _ = vs_cc(B, P1)
capas = capa("c0", "restrepo/ia_comportamiento_alto.png", alto=alto_de("restrepo/ia_comportamiento_alto.png"),
             extra=resalte("hn", *caja_campo("comp_nunca")) + resalte("ht", *caja_campo("comp_pasar")),
             fijo="restrepo/ia_comportamiento.png", lado=LADO_R, barra=BARRA_R)
cuerpo = escena("s", 0, dur_de("08_asistente"), pantalla("cam",
    f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="9:13")}</div>'
    + f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="9:13")}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + f'<div class="app" id="a-sf" style="opacity:0">{safari("sf", "localhost:3000/panel/ia/comportamiento", capas, favicon=FAV_RC)}</div>'
    + CURSOR("cur")))
escribir_t("08_asistente", cuerpo, CSS_CC)
