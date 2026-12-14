import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 08 · El revisor (bloque 8 del guion, 1.ª parte, 09:00–10:30) · sigue de 07 (11:58): la guía en vista previa, panel cerrado.
# Clic en Toggle Panel → la terminal vuelve (el revisor sigue trabajando) → clic en Maximize Panel Size → Agent(Revisar
# entregables contra brief) → Done (7 tool uses · 2m 00s) → informe real de run2 (acortado): "Lo que no cuadra", recuadro ámbar
# en el 2 (Instagram y la guía no dicen lo mismo sobre cómo se reserva) → comparación editorial con dos recortes grandes de las
# capturas reales: Instagram (calendario_diciembre.md, línea 126) frente a la guía (guia_respuestas_recepcion.md, línea 205),
# "cada uno lo resolvió a su manera" en ámbar → se escribe la corrección real de run3 → Update del brief y de los tres
# entregables (líneas reales del diff) → Agent(Segunda revisión contra brief) → Done (7 tool uses · 2m 06s) → "En la segunda
# revisión no salió nada grave… coinciden con el brief y dicen lo mismo en la web, Instagram y WhatsApp" (marca verde,
# zoom sostenido) → remate: clic en brief_hotel.md → las líneas nuevas de cómo se reserva, con recuadro verde.
import html as H
import runpy

_C = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "04_proyecto.py"), run_name="d5_comun")
globals().update({k: v for k, v in _C.items() if not k.startswith("__")})

DUR = 56
HORA = "11:58"
IMG_CAL = "assets/calendario-instagram-v1.png"
IMG_GU = "assets/guia-whatsapp-v1.png"

# ---------------------------------------------------------------- transcript (historial de 05–07 + lo nuevo)
REV_ID, REV_D, REV_P, REV_H = REV
R2_ID, R2_D, R2_P, R2_H = REV2
EDITS_HTML = "".join(herr(i, "Update", ruta, res) for i, ruta, res in EDITS)
ENTRADA = entrada(w(f'❯ <span class="tw" id="tw-corr">{H.escape(CORRIGE)}</span><span class="caret"></span>', 2, "h", "in-corr"))
SPIN = spin_block(["Orchestrating…", "Thinking…", "Updating…", "Reviewing…"]).replace('class="h" id="t-spin"', 'id="t-spin"')
TRANS = ('<div id="flow"><div class="fbox am" id="fbox"></div>' + banner() + usuario("u1", PEDIDO, oculto=False) + LEE_HECHO + plan(oculto=False)
         + usuario("u2", [DALE], oculto=False) + equipo(final=True) + listos(oculto=False) + agente(REV_ID, REV_D, REV_P, REV_H, oculto=False)
         + informe() + usuario("u3", [CORRIGE]) + EDITS_HTML + agente(R2_ID, R2_D, R2_P, R2_H)
         + f'<div class="h" id="t-corr">{tl_("")}{w(TXT_CORR, 2)}</div>' + final_run3() + SPIN + ENTRADA + '</div>')

# ---------------------------------------------------------------- editor: la guía en vista previa (como termina 07) y el brief ya corregido
PV_IC = ci("preview", "ic-pv")
EDITOR = ('<div class="ed-stack">'
          f'<div class="h" id="w-br">{editor_md("brf", "brief_hotel.md", BRIEF_FIN)}</div>'
          f'<div id="w-gu">{preview_md("pv-gu", IMG_GU)}</div></div>')
TABS = (tab("tb-br", "brief_hotel.md", activa=False) + tab("tb-gu", "Preview guia_respuestas_recepcion.md", PV_IC) + TABS_R)
VS = armar_vs(arbol(TODO, abierta=True, clases={"x-gu": "sel"}), EDITOR, TABS, TRANS, modo="cerrado")


# ---------------------------------------------------------------- comparación editorial: dos recortes grandes de las capturas reales
K = 1.95   # px reales por px lógico de la captura (texto de la vista previa ≈ 14 lógicos → ≈ 27 px)


def recorte(img, x0, x1, y0, y1, marcas):
    w_, h_ = (x1 - x0) * K, (y1 - y0) * K
    ms = "".join(f'<i class="mkx" id="{mid}" style="left:{(xa - x0) * K:.1f}px;top:{(ya - y0) * K:.1f}px;'
                 f'width:{(xb - xa) * K:.1f}px;height:{(yb - ya) * K:.1f}px"></i>' for mid, xa, ya, xb, yb in marcas)
    return (f'<div class="rcx" style="width:{w_:.1f}px;height:{h_:.1f}px;background-image:url({img});'
            f'background-size:{1536 * K:.1f}px auto;background-position:{-x0 * K:.1f}px {-y0 * K:.1f}px">{ms}</div>')


# Instagram: el copy de la publicación 5 (blockquote, líneas 4346–4474) · la guía: la nota interna de 3.9 (5443–5516)
REC_IG = recorte(IMG_CAL, 318, 1218, 4336, 4484, [("mk-ig", 334, 4453, 937, 4478)])
REC_GU = recorte(IMG_GU, 318, 1218, 5434, 5524, [("mk-gu", 316, 5495, 712, 5520)])
COMPARA = ('<div class="cmp" id="cmp"><div class="cmp-in">'
           '<div class="cab" id="cab-ig"><b>Instagram</b><span>entrega/instagram/calendario_diciembre.md · línea 126</span></div>'
           f'<div class="tile" id="t-ig">{REC_IG}</div>'
           '<div class="medio"><span class="pill" id="pill">cada uno lo resolvió a su manera</span></div>'
           '<div class="cab" id="cab-gu"><b>WhatsApp</b><span>entrega/whatsapp/guia_respuestas_recepcion.md · línea 205</span></div>'
           f'<div class="tile" id="t-gu">{REC_GU}</div>'
           '<div class="pie" id="pie">brief_hotel.md no decía cómo se cierra una reserva</div>'
           '</div></div>')

cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CURSOR("cur")) + COMPARA)

CSS = CSS_COMUN + """
#u1, #plan, #u2, #t-ok { display: block; }
.term .um { background: #ececec; }
/* comparación */
.cmp { position: absolute; inset: 0; background: var(--ground); opacity: 0; z-index: 40; }
.cmp-in { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; }
.cab { width: 1755px; display: flex; align-items: baseline; gap: 22px; margin-bottom: 14px; padding-left: 4px; }
.cab b { font: 800 40px var(--font); color: var(--ink); letter-spacing: -.01em; }
.cab span { font: 22px var(--mono); color: #6b7078; }
.tile { border-radius: 14px; overflow: hidden; box-shadow: 0 0 0 1px rgba(60,45,30,.12), 0 8px 24px rgba(60,45,30,.07); background: #fff; }
.rcx { position: relative; background-repeat: no-repeat; }
.mkx { position: absolute; border-radius: 5px; background: rgba(226,165,53,.30); border-bottom: 3px solid #e2a535;
       mix-blend-mode: multiply; transform-origin: 0 50%; transform: scaleX(0); }
.medio { height: 150px; display: flex; align-items: center; justify-content: center; }
.pill { padding: 8px 26px 10px; border-radius: 999px; background: #fdf1d8; border: 2px solid #e2a535; color: #8f5c00;
        font: 800 30px var(--font); opacity: 0; }
.pie { margin-top: 40px; font: 700 28px var(--font); color: #5a5f68; opacity: 0; }
.pie::before { content: ""; display: inline-block; width: 12px; height: 12px; border-radius: 50%; background: #e2a535; margin-right: 14px; vertical-align: 3px; }
"""
escribir("08_revisor", DUR, cuerpo, css_extra=CSS)
