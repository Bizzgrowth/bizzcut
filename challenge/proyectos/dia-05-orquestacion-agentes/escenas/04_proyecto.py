import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 04 · El proyecto de hoy (bloque 4 del guion, 03:00–04:00) · la carpeta de Aldaba antes de pedir nada.
# VS Code a pantalla completa con AI-CHALLENGE: entrega/ (vacía), brief_hotel.md (versión inicial, 23 líneas) y
# propuesta_aprobada.md (43). Beats: 1 brief → tabla de habitaciones y tarifas · políticas · tono de la marca →
# 2 propuesta → Estado (aprobada + guía de WhatsApp) · Alcance (recuadro en la guía "agregada al aprobar") →
# 3 clic en entrega/: se abre vacía → cierre: el brief otra vez, entero, con recuadro suave (lo que leen todos los agentes).
#
# ESTE ARCHIVO ES TAMBIÉN LA BIBLIOTECA COMÚN DE 05–08 (misma sesión de VS Code + Claude Code): explorador, editor,
# vista previa de Markdown, transcript de Claude Code (run1, run2, run3), Finder, Safari y CSS. Las demás escenas lo cargan
# con runpy (run_name distinto de "__main__"), así la continuidad entre escenas es exacta. La escena 04 se arma al final.
import html as H
import re
import textwrap

from componentes import *  # noqa: E402,F403

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..")
FECHA = "vie 30 oct"
WRAPCOL = 80        # "editor.wordWrap": "wordWrapColumn" a 80, como en el Día 4
PANEL_H = 316       # panel restaurado (editor arriba, terminal abajo)
leer = lambda *r: open(os.path.join(RAIZ, *r), encoding="utf-8").read().splitlines()  # noqa: E731
BRIEF = leer("capturas", "brief_inicial.md")           # la versión que leen los agentes (antes de la corrección)
BRIEF_FIN = leer("aldaba", "brief_hotel.md")           # después de la corrección de run3
PROP = leer("aldaba", "propuesta_aprobada.md")
assert (len(BRIEF), len(BRIEF_FIN), len(PROP)) == (23, 29, 43)
CI.update({"markdown": "eb1d", "preview": "eb2f", "lay-panel-off": "ec01"})

# ================================================================ explorador: el árbol real de la carpeta
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CSS_IC = '<i class="ic-css">#</i>'
# id, nivel, tipo ("d" carpeta / icono), nombre
FILAS = [("x-en", 0, "d", "entrega"),
         ("x-ig", 1, "d", "instagram"), ("x-cal", 2, MD_IC, "calendario_diciembre.md"),
         ("x-wb", 1, "d", "web"), ("x-idx", 2, HTML_IC, "index.html"), ("x-css", 2, CSS_IC, "styles.css"),
         ("x-wa", 1, "d", "whatsapp"), ("x-gu", 2, MD_IC, "guia_respuestas_recepcion.md"),
         ("x-br", 0, MD_IC, "brief_hotel.md"), ("x-pr", 0, MD_IC, "propuesta_aprobada.md")]
TODO = {f[0] for f in FILAS}
RAIZ_VIS = {"x-en", "x-br", "x-pr"}


def arbol(vis=RAIZ_VIS, abierta=True, clases=None):
    """Explorador. vis: filas visibles (las demás quedan ocultas para aparecer luego). abierta: entrega/ desplegada.
    clases: {id: "sel"|"act"} estado de selección inicial. Las carpetas llevan los dos chevrones (#id-cr, #id-cd)."""
    clases = clases or {}
    out = ""
    for fid, niv, tipo, nombre in FILAS:
        oc = '' if fid in vis else ' style="display:none"'
        extra = f' {clases[fid]}' if fid in clases else ""
        if tipo == "d":
            ab = abierta or fid != "x-en"
            chev = (f'<span class="tws" id="{fid}-cr"{" style=display:none" if ab else ""}>{ci("chev-r")}</span>'
                    f'<span class="tws" id="{fid}-cd"{"" if ab else " style=display:none"}>{ci("chev-d")}</span>')
            out += f'<div class="ex-r d{niv}{extra}" id="{fid}"{oc}>{chev}<span class="ex-n">{nombre}</span></div>'
        else:
            out += f'<div class="ex-r f{niv}{extra}" id="{fid}"{oc}>{tipo}<span class="ex-n">{nombre}</span></div>'
    return (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
            f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
            f'<div class="ex-tree">{out}</div>'
            f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


# ================================================================ editor de Markdown (resaltado de VS Code Light Modern, igual que el Día 4)
def md_inline(e):
    e = re.sub(r"`([^`]+)`", r'<span class="m-raw">`\1`</span>', e)
    e = re.sub(r"\*\*([^*]+)\*\*", r'<span class="m-b">**\1**</span>', e)
    return e


def md_lineas(lineas):
    out = []
    for raw in lineas:
        e = H.escape(raw, quote=False)
        if raw.startswith("#"):
            out.append(f'<span class="m-h">{md_inline(e)}</span>')
            continue
        if raw.startswith("|"):
            out.append(re.sub(r"\|", '<span class="m-li">|</span>', e))
            continue
        m = re.match(r"^(\s*)(- |\d+\. )(.*)$", e)
        if m:
            out.append(f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}')
            continue
        out.append(md_inline(e))
    return out


def editor_md(eid, nombre, lineas, ancho_ch=WRAPCOL):
    """Editor: migas, números de línea, ajuste a 80 columnas y minimapa. Líneas #<eid>-l<n>; contenido #<eid>-code;
    recuadro de foco #<eid>-box (dentro del contenido, se mueve con él)."""
    filas = "".join(f'<div class="ml{" cur" if i == 0 else ""}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span><span class="t">{h or " "}</span></div>'
                    for i, h in enumerate(md_lineas(lineas)))
    mini = ""
    for raw in lineas:
        k = max(1, -(-len(raw) // ancho_ch))
        for j in range(k):
            largo = min(len(raw) - j * ancho_ch, ancho_ch)
            ind = len(raw) - len(raw.lstrip()) if j == 0 else 0
            col = "m-mh" if raw.startswith("#") else ""
            mini += f'<i class="{col}" style="margin-left:{ind * .6:.1f}px;width:{max(0, largo) * .6:.1f}px"></i>'
    return (f'<div class="ed2" id="{eid}"><div class="bc"><span class="bc-f">{MD_IC}{nombre}</span></div>'
            f'<div class="ed-view"><div class="mdc" id="{eid}-code" style="--wch:{ancho_ch}ch"><div class="fbox" id="{eid}-box"></div>{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


def tab(tid, nombre, icono=MD_IC, prev=True, oculto=False, activa=True):
    st = ' style="display:none"' if oculto else ""
    return (f'<div class="v-tab{" on" if activa else ""}{" prev" if prev else ""}" id="{tid}"{st}>{icono}<span>{nombre}</span>'
            f'<i class="ci tx">&#x{CI["close"]};</i></div>')


TABS_R = f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>'


# ================================================================ vista previa de Markdown (capturas reales de la vista previa)
def preview_md(pid, img, cajas=()):
    """Pestaña "Preview …": la captura (1536 lógicos de ancho, columna de 900 centrada) centrada en el área del editor.
    cajas: [(id, left, top, w, h)] en coordenadas de la imagen (lógicas) → recuadros de foco y puntos de medida."""
    cj = "".join(f'<div class="pvbox" id="{i}" style="left:{l}px;top:{t}px;width:{w_}px;height:{h_}px"></div>' for i, l, t, w_, h_ in cajas)
    return f'<div class="pv" id="{pid}"><div class="pv-pg" id="{pid}-pg"><img src="{img}" alt=""/>{cj}</div></div>'


# ================================================================ Claude Code: piezas del transcript
G = '<span class="gr">'
CC = lambda t: f'<span class="icode">{t}</span>'  # noqa: E731


def w(html, ind=2, cls="", tid=""):
    """Línea con ajuste a 100 columnas y sangría colgante de `ind` columnas (como el CLI)."""
    i = f' id="{tid}"' if tid else ""
    return f'<div class="tr w {cls}"{i} style="padding-left:{ind}ch;text-indent:-{ind}ch">{html}</div>'


def dot(i, ok=False):
    return f'<span class="dot {"ok" if ok else "run"}" id="{i}">⏺</span>'


_Q = {" ": "0000", "█": "1111", "▐": "0101", "▌": "1010", "▛": "1110", "▜": "1101", "▝": "0100", "▘": "1000", "▀": "1100", "▄": "0011"}
_ARTE = [" ▐▛███▛█ ", "▝▜██████▀", " ▝▝   ▝▝ "]


def banner(version="2.1.314", ruta="~/Documents/ai-challenge"):
    rects = ""
    for f, linea in enumerate(_ARTE):
        for c, ch in enumerate(linea):
            q = _Q[ch]
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                if q[k] == "1":
                    rects += f'<rect x="{2 * c + dx}" y="{2 * f + dy}" width="1.06" height="1.06"/>'
    svg = f'<svg class="cl-svg" viewBox="0 0 18 6" preserveAspectRatio="none" shape-rendering="crispEdges" fill="#d77757">{rects}</svg>'
    gr = '<span style="color:#666">'
    return ('<div id="ban">' + tl_("") + tl_(f'<span class="cl-logo">{svg}</span>{" " * 11}<b>Claude Code</b> {gr}v{version}</span>', "", "ban-1")
            + tl_(f'{" " * 11}{gr}Opus 5.5 · Claude Pro</span>') + tl_(f'{" " * 11}{gr}{ruta}</span>') + '</div>')


def herr(gid, nombre, arg, resultado, hecho=False, oculto=True):
    """⏺ Nombre(arg) (gris → verde) + ⎿ resultado (#gid-2, aparece al terminar)."""
    return (f'<div class="{"h" if oculto else ""}" id="{gid}">' + tl_("") + tl_(f'{dot(gid + "-d", hecho)} <b>{nombre}</b>({arg})', "", f"{gid}-1")
            + tl_(f'  {G}⎿  {resultado}</span>', "" if hecho else "h", f"{gid}-2") + '</div>')


def agente(gid, desc, pasos, hecho, oculto=True, final=False):
    """Fila de un agente: ⏺ Agent(desc) + ⎿ estado. pasos: textos de cada herramienta real (#gid-s0…); hecho: 'Done (…)'.
    final=True: ya terminado desde el principio (historial)."""
    est = "".join(f'<span class="h" id="{gid}-s{k}">{p}</span>' for k, p in enumerate(pasos))
    if final:
        return (f'<div id="{gid}">' + tl_("") + tl_(f'{dot(gid + "-d", True)} <b>Agent</b>({desc})', "", f"{gid}-1")
                + tl_(f'  {G}⎿  {hecho}</span>', "", f"{gid}-2") + '</div>')
    return (f'<div class="{"h" if oculto else ""}" id="{gid}">' + tl_("") + tl_(f'{dot(gid + "-d")} <b>Agent</b>({desc})', "", f"{gid}-1")
            + tl_(f'  {G}⎿  <span id="{gid}-st">{est}<span class="h" id="{gid}-ok">{hecho}</span></span></span>', "", f"{gid}-2") + '</div>')


def usuario(uid, lineas, oculto=True):
    """Mensaje ya enviado (fondo gris), una línea por párrafo."""
    return (f'<div class="{"h" if oculto else ""}" id="{uid}">' + tl_("")
            + "".join(w(("❯ " if k == 0 else "  ") + H.escape(t), 2, "um") for k, t in enumerate(lineas)) + '</div>')


def spin_block(textos, timer=False):
    """Spinner real con sus verbos (#sp-a, #sp-b…). timer=True: contador de tiempo (#sp-tm) como en el CLI."""
    vs = "".join(f'<span id="sp-{chr(97 + k)}"{"" if k == 0 else " class=h"}>{t}</span>' for k, t in enumerate(textos))
    tm = '<span class="gr">(<span id="sp-tm">0s</span> · esc to interrupt)</span>' if timer else '<span class="gr">(esc to interrupt)</span>'
    return f'<div class="h" id="t-spin">{tl_("")}' + tl_(spinner("sp", vs + " " + tm)) + '</div>'


ACCEPT = '  <span style="color:#7a5aa6">⏵⏵ accept edits on</span> <span style="color:#8a8a8a">(shift+tab to cycle)</span>'


def entrada(cuerpo):
    """Caja del prompt. cuerpo: líneas internas (la vacía #in-vacio va primero)."""
    return ('<div id="inw">' + tl_("") + '<div class="cc-in" id="t-in">'
            + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
            + tl_('❯ <span class="caret"></span>', "", "in-vacio") + cuerpo
            + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_(ACCEPT) + '</div></div>')


# ---------------------------------------------------------------- run1 · el pedido (texto exacto del guion, bloque 5), una idea por línea
PEDIDO = ["Aldaba aprobó la propuesta. Organiza la entrega con agentes en paralelo.",
          "Lee brief_hotel.md y propuesta_aprobada.md.",
          "Lanza tres agentes a la vez: uno que construya la landing con el botón de reservas y el de WhatsApp en entrega/web, "
          "otro que arme el calendario de Instagram de diciembre en entrega/instagram y otro que escriba la guía de respuestas "
          "de WhatsApp para recepción en entrega/whatsapp.",
          "Antes de lanzarlos, muéstrame el plan.",
          "Cuando terminen, pásale todo a un revisor que compare los tres entregables con el brief y me diga si algo no cuadra."]
# la línea 3 partida en tramos (cada tramo se escribe y se marca por separado): (id, texto, marca)
TRAMOS3 = [("3a", "Lanza ", None), ("3v", "tres agentes a la vez", "vez"), ("3b", ": ", None),
           ("3t1", "uno que construya la landing con el botón de reservas y el de WhatsApp", "tar"), ("3c", " en ", None),
           ("3c1", "entrega/web", "car"), ("3d", ", ", None),
           ("3t2", "otro que arme el calendario de Instagram de diciembre", "tar"), ("3e", " en ", None),
           ("3c2", "entrega/instagram", "car"), ("3f", " y ", None),
           ("3t3", "otro que escriba la guía de respuestas de WhatsApp para recepción", "tar"), ("3g", " en ", None),
           ("3c3", "entrega/whatsapp", "car"), ("3h", ".", None)]
assert "".join(t for _, t, _ in TRAMOS3) == PEDIDO[2]

# ---------------------------------------------------------------- run1 · lecturas y plan (respuesta real, acortada)
LEE = (herr("rd1", "Read", "brief_hotel.md", "Read 23 lines") + herr("rd2", "Read", "propuesta_aprobada.md", "Read 43 lines")
       + herr("rd3", "Bash", "find entrega", "entrega"))
LEE_HECHO = (herr("rd1", "Read", "brief_hotel.md", "Read 23 lines", True, False) + herr("rd2", "Read", "propuesta_aprobada.md", "Read 43 lines", True, False)
             + herr("rd3", "Bash", "find entrega", "entrega", True, False))


def tabla_caja(cab, filas, anchos, tid):
    """Tabla de Markdown como la dibuja el CLI (caracteres de caja), con ajuste de línea dentro de cada celda."""
    def borde(a, b, c):
        return a + b.join("─" * (n + 2) for n in anchos) + c

    def fila(celdas, negrita0=True, rid=""):
        partes = [textwrap.wrap(c, n) or [""] for c, n in zip(celdas, anchos)]
        alto = max(len(p) for p in partes)
        out = ""
        for k in range(alto):
            cel = []
            for j, (p, n) in enumerate(zip(partes, anchos)):
                txt = p[k] if k < len(p) else ""
                pad = " " * (n - len(txt))
                txt = H.escape(txt)
                if j == 0 and negrita0 and txt:
                    txt = f"<b>{txt}</b>"
                cel.append(f" {txt}{pad} ")
            out += tl_("  │" + "│".join(cel) + "│")
        return f'<div id="{rid}">{out}</div>' if rid else out
    out = tl_("  " + borde("┌", "┬", "┐")) + fila(cab, rid=f"{tid}-cab") + tl_("  " + borde("├", "┼", "┤"))
    for k, f in enumerate(filas):
        out += fila(f, rid=f"{tid}-f{k}")
        out += tl_("  " + (borde("├", "┼", "┤") if k < len(filas) - 1 else borde("└", "┴", "┘")))
    return f'<div id="{tid}">{out}</div>'


PLAN_TABLA = tabla_caja(
    ["Agente", "Carpeta", "Entregable"],
    [["Web", "entrega/web/", "Landing en HTML/CSS (index.html + styles.css), pensada primero para celular. Máximo 5 secciones: "
      "portada, habitaciones y tarifas, qué incluye, políticas, y ubicación y contacto. Botón \"Reservar\" y botón flotante de "
      "WhatsApp. Azul petróleo y arena; le habla al huésped de tú."],
     ["Instagram", "entrega/instagram/", "calendario_diciembre.md: publicaciones fecha por fecha con formato (post, carrusel o reel), "
      "texto, hashtags y una indicación de foto. Arranca con el relanzamiento de la cuenta y empuja la reserva directa."],
     ["WhatsApp", "entrega/whatsapp/", "guia_respuestas_recepcion.md: respuestas listas para copiar sobre precios, disponibilidad, "
      "qué incluye, niños, mascotas, cancelación, ubicación, cómo reservar directo y reclamos. Trae una guía corta de tono."]],
    [9, 18, 62], "p-tb")


def plan(oculto=True):
    return (f'<div class="{"h" if oculto else ""}" id="plan">' + tl_("")
            + w(f'⏺ Ya leí los dos documentos. {CC("entrega/")} está vacía. Este es el plan; no lanzo nada hasta que me des el visto bueno.', 2, "", "p-0")
            + tl_("") + tl_('  <b>Plan</b>', "", "p-h") + tl_("")
            + w('  <b>Fase 1: tres agentes en paralelo.</b> Cada uno recibe los dos documentos completos y escribe solo en su carpeta.', 2, "", "p-f1")
            + tl_("") + PLAN_TABLA + tl_("")
            + w('  <b>Fase 2: revisor.</b> Cuando terminen los tres, un cuarto agente compara cada entregable con el brief y la propuesta: '
                'precios, políticas, datos de contacto, tono y que los tres digan lo mismo entre sí. Devuelve una lista de lo que no cuadra, '
                'con archivo y línea. No corrige nada: te paso el informe y tú decides.', 2, "", "p-f2")
            + tl_("") + tl_('  <b>Lo que les voy a indicar de entrada</b> (dime si no estás de acuerdo)', "", "p-lh") + tl_("")
            + w('  Los documentos dejan algunos huecos. <span class="mk-v" id="p-idea">Para que los tres agentes no los resuelvan cada uno a su manera</span>, '
                'les daré estas reglas:', 2, "", "p-li")
            + tl_("")
            + w('  1. <b>El enlace de "Reservar" no existe todavía.</b> El hotel aún no contrata el motor de reservas: el botón lleva un enlace '
                'provisional marcado en el código. La web no puede seguir enlazando a Booking.', 5, "", "p-r1")
            + w('  2. <b>Solo hay tarifas de temporada alta (15 dic – 15 ene).</b> Nadie inventa precios: para otras fechas, se consulta por WhatsApp.', 5, "", "p-r2")
            + w('  3. <b>Niños.</b> La suite es para "2 adultos + 1 niño", pero el hotel solo recibe mayores de 12 años. Los tres dirán '
                '"1 niño mayor de 12 años".', 5, "", "p-r3")
            + w('  4. <b>Fotos.</b> Web e Instagram dejan espacios marcados para fotos del hotel; nada de fotos de banco.', 5, "", "p-r4")
            + w('  5. <b>Idioma y datos.</b> Todo en español y con los precios en pesos del brief. No se agregan datos que no estén en los '
                'documentos (check-in, parqueadero, traslados, correo).', 5, "", "p-r5")
            + tl_("") + w('  ¿Lo lanzo así?', 2, "", "p-q") + '</div>')


# ---------------------------------------------------------------- run2 · "Dale." → tres agentes a la vez (tiempos reales: agentes_run2/TIEMPOS.md)
DALE = "Dale."
AG = [  # id, descripción real, herramientas reales (rutas relativas), Done con los números reales
    ("ag-w", "Construir landing Aldaba",
     ["Bash(ls -R | head -50 &amp;&amp; cat brief_hotel.md propuesta_aprobada.md)", "Bash(mkdir -p entrega/web &amp;&amp; python3 -c \"import urllib.parse…\")",
      "Bash(python3 -c \"import urllib.parse…\")", "Write(entrega/web/index.html)", "Write(entrega/web/styles.css)",
      "Bash(cd entrega/web &amp;&amp; grep -ic booking index.html…)"], "Done (6 tool uses · 1m 36s)"),
    ("ag-i", "Calendario Instagram diciembre",
     ["Bash(ls -R | head -50 &amp;&amp; cat brief_hotel.md propuesta_aprobada.md &amp;&amp; cal 12 2026)", "Bash(python3 -c \"import datetime…\")",
      "Bash(mkdir -p entrega/instagram)", "Write(entrega/instagram/calendario_diciembre.md)"], "Done (4 tool uses · 2m 35s)"),
    ("ag-a", "Guía WhatsApp recepción",
     ["Bash(ls -R &amp;&amp; cat brief_hotel.md propuesta_aprobada.md)", "Bash(mkdir -p entrega/whatsapp)",
      "Write(entrega/whatsapp/guia_respuestas_recepcion.md)", "Bash(cd entrega/whatsapp &amp;&amp; sed -i 's/plantilla 3\\.14/…')"], "Done (4 tool uses · 1m 20s)"),
]
# segundos reales desde 17:52:07 en que arranca cada herramienta (agentes_run2/*.jsonl) y en que termina cada agente
AG_T = {"ag-w": ([2, 8, 11, 47, 77, 81], 96), "ag-i": ([11, 13, 41, 149], 164), "ag-a": ([20, 26, 80, 83], 98)}
AG_INI = {"ag-w": 0, "ag-i": 9, "ag-a": 18}
TXT_LANCE = ('⏺ Lancé los tres agentes en paralelo: web, Instagram y WhatsApp. Cada uno tiene los dos documentos y las cinco reglas '
             'que acordamos. Cuando terminen los tres, le paso todo al revisor y te traigo su informe.')
TXT_WEB = '⏺ Terminó el agente de la web; faltan Instagram y WhatsApp. Cuando acaben los dos, lanzo al revisor.'
TXT_WA = '⏺ La guía de WhatsApp ya está lista. Solo falta el calendario de Instagram; cuando termine, lanzo al revisor.'


def equipo(final=False):
    """Las tres filas de Agent + los avisos del orquestador. final=True: todo terminado (historial de 07 y 08)."""
    out = "".join(agente(g, d, p, h, final=final) for g, d, p, h in AG)
    vis = "" if final else "h"
    out += f'<div class="{vis}" id="t-lan">{tl_("")}{w(TXT_LANCE, 2)}</div>'
    out += f'<div class="{vis}" id="t-web">{tl_("")}{w(TXT_WEB, 2)}</div>'
    out += f'<div class="{vis}" id="t-wa">{tl_("")}{w(TXT_WA, 2)}</div>'
    return out


# los tres listos + el revisor (run2), acortado
def listos(oculto=True):
    return (f'<div class="{"h" if oculto else ""}" id="t-ok">' + tl_("")
            + w('⏺ Los tres entregables están listos:', 2)
            + w(f'  - <b>Web:</b> {CC("entrega/web/index.html")} y {CC("entrega/web/styles.css")}.', 4)
            + w(f'  - <b>Instagram:</b> {CC("entrega/instagram/calendario_diciembre.md")}, con 19 publicaciones.', 4)
            + w(f'  - <b>WhatsApp:</b> {CC("entrega/whatsapp/guia_respuestas_recepcion.md")}, con 14 respuestas listas para recepción.', 4)
            + tl_("") + w('  Ya lancé al revisor. Va a comparar los tres archivos con el brief, la propuesta y las reglas que acordamos, y también '
                          'entre sí. No va a modificar nada.', 2) + '</div>')


REV = ("ag-r", "Revisar entregables contra brief",
       ["Bash(find . -type f | head -50 &amp;&amp; cat -n brief_hotel.md propuesta_aprobada.md)", "Bash(cd entrega &amp;&amp; cat -n web/index.html)",
        "Bash(cd entrega &amp;&amp; cat -n web/styles.css)", "Bash(cd entrega &amp;&amp; cat -n instagram/calendario_diciembre.md)",
        "Bash(cd entrega &amp;&amp; cat -n whatsapp/guia_respuestas_recepcion.md; cal 12 2026; cal 1 2027)",
        "Bash(cd entrega &amp;&amp; sed -n 106,215p whatsapp/guia_respuestas_recepcion.md…)",
        "Bash(cd entrega &amp;&amp; grep -rniE \"booking|usted|desde 12|…\")"], "Done (7 tool uses · 2m 00s)")


# ---------------------------------------------------------------- run2 · informe del orquestador con lo del revisor (acortado, real)
def informe(oculto=True):
    return (f'<div class="{"h" if oculto else ""}" id="inf">' + tl_("")
            + w('⏺ Los tres entregables cuadran con el brief en lo esencial: la misma dirección, teléfono, Instagram, habitaciones, precios, '
                'fechas de temporada y políticas, y ninguno lleva a Booking. El revisor no encontró nada grave, pero sí cosas que corregir '
                'antes de publicar.', 2, "", "i-0")
            + tl_("") + tl_('  <b>Lo que no cuadra</b>', "", "i-h") + tl_("")
            + w('  1. <b>El calendario empieza antes del lanzamiento.</b> Pone 7 publicaciones entre el 1 y el 12 de diciembre, pero en la '
                'propuesta el manejo de Instagram empieza "desde el lanzamiento".', 5, "", "i-1")
            + f'<div id="i-2">'
            + w('  2. <b>Instagram y la guía no dicen lo mismo sobre cómo se reserva.</b>', 5)
            + w('     - Instagram promete "reserva directo por WhatsApp" como si el proceso estuviera resuelto. La guía dice que recepción '
                'todavía no sabe cómo confirmar una reserva sin el sistema de reservas.', 7)
            + '</div>'
            + w('  3. <b>Estadías entre temporadas.</b> Las tarifas solo valen del 15 de diciembre al 15 de enero, y la guía no explica qué '
                'hacer con una estadía que empieza antes o termina después.', 5, "", "i-3")
            + w('  4. <b>Un dato inventado.</b> Instagram dice que las suites tienen "terraza propia"; el brief solo dice "Suite con terraza".', 5, "", "i-4")
            + tl_("") + tl_('  <b>Lo que tiene que decidir el hotel o Nodo Digital</b>', "", "i-dh")
            + w('  - Cómo se cierra una reserva por WhatsApp: pago, anticipo y confirmación.', 4, "", "i-d1")
            + w('  - La fecha de lanzamiento y el sistema de reservas.', 4, "", "i-d2")
            + tl_("") + w('  ¿Hago las correcciones de los puntos 3 y 4? Los puntos 1 y 2 dependen de lo que decidan Valentina y el equipo.', 2, "", "i-q")
            + '</div>')


# ---------------------------------------------------------------- run3 · la corrección en una línea (prompt real) y la segunda revisión
CORRIGE = ("Mientras no haya motor, las reservas se cierran por WhatsApp: anticipo del 50 % por transferencia y recepción confirma "
           "por escrito. La suite tiene terraza, sin decir que es privada. Agrega esto al brief y corrige lo que no cuadre. "
           "Después pásaselo otra vez al revisor.")
# ediciones reales de run3 (líneas añadidas y quitadas: diff entre capturas/entrega_run2 y aldaba/entrega)
EDITS = [("up1", "brief_hotel.md", "Updated brief_hotel.md with 6 additions"),
         ("up2", "entrega/whatsapp/guia_respuestas_recepcion.md", "Updated guia_respuestas_recepcion.md with 58 additions and 10 removals"),
         ("up3", "entrega/web/index.html", "Updated index.html with 11 additions and 9 removals"),
         ("up4", "entrega/instagram/calendario_diciembre.md", "Updated calendario_diciembre.md with 14 additions and 12 removals")]
REV2 = ("ag-r2", "Segunda revisión contra brief",
        ["Bash(find . -type f | head -50 &amp;&amp; cat -n brief_hotel.md propuesta_aprobada.md)", "Bash(cat -n web/index.html)",
         "Bash(cat -n web/styles.css)", "Bash(cat -n instagram/calendario_diciembre.md)", "Bash(cat -n whatsapp/guia_respuestas_recepcion.md)",
         "Bash(cal 12 2026; cd entrega &amp;&amp; grep -o 'href=\"[^\"]*\"' web/index.html…)", "Bash(python3 -I -c \"import calendar,datetime…\")"],
        "Done (7 tool uses · 2m 06s)")
TXT_CORR = ('⏺ Agregué tus dos decisiones al brief y corregí lo que no cuadraba en los tres entregables. El revisor está haciendo la '
            'segunda pasada; te paso su informe cuando termine.')


def final_run3(oculto=True):
    return (f'<div class="{"h" if oculto else ""}" id="fin3">' + tl_("")
            + w('⏺ En la segunda revisión no salió nada grave: el revisor considera que se puede presentar a Valentina después de unos '
                'retoques menores. <span class="mk-ok" id="f3-ok">Los datos, precios, políticas y la forma de reservar coinciden con el brief '
                'y dicen lo mismo en la web, Instagram y WhatsApp.</span> Ninguno lleva a Booking y la suite nunca aparece como "privada" '
                'o "propia".', 2, "", "f3-0")
            + tl_("") + tl_('  <b>Lo menor que encontró</b>', "", "f3-h")
            + w('  1. <b>Detalles del hotel que el brief no menciona.</b> Las indicaciones de grabación dan por hecho una aldaba en la '
                'puerta, un patio y una terraza arriba.', 5, "", "f3-1")
            + w('  2. <b>Café.</b> La indicación de grabación del desayuno todavía dice "café sirviéndose".', 5, "", "f3-2")
            + tl_("") + w('  ¿Hago los arreglos menores? El 1 depende de lo que confirme el hotel.', 2, "", "f3-q") + '</div>')


# ================================================================ VS Code armado (botones reales de panel)
def armar_vs(arbol_html, editor_html, tabs_html, trans_html=None, modo="rest"):
    """modo: "sin" (sin panel) · "rest" (panel restaurado) · "max" (panel maximizado) · "cerrado" (panel oculto, se abre con
    el botón Toggle Panel de la barra de título). Botones: #p-max/#p-min (Maximize/Restore), #p-x (cerrar),
    #tg-on/#tg-off (Toggle Panel encendido/apagado)."""
    if modo == "sin":
        vs = vscode("v", arbol_html, editor_html, tabs_html)
        abierto = False
    else:
        vs = vscode("v", arbol_html, editor_html, tabs_html, panel_html=trans_html, panel_h=PANEL_H, maxed=(modo == "max"))
        vs = vs.replace("<em>zsh</em>", "<em>claude</em>")
        viejo = ci("chev-d" if modo == "max" else "chev-u") + ci("close") + '</span></div><div class="term"'
        assert viejo in vs
        vs = vs.replace(viejo, f'<span id="p-max" class="pmx{" h" if modo == "max" else ""}">{ci("chev-u")}</span>'
                        f'<span id="p-min" class="pmx{"" if modo == "max" else " h"}">{ci("chev-d")}</span>'
                        f'<span id="p-x" class="pmx">{ci("close")}</span></span></div><div class="term"', 1)
        if modo == "cerrado":
            vs = vs.replace(f'id="v-panel" style="height:{PANEL_H}px"', f'id="v-panel" style="height:{PANEL_H}px;display:none"', 1)
        abierto = modo != "cerrado"
    lp = ci("lay-panel")
    assert lp in vs
    vs = vs.replace(lp, f'<span id="tg-on" class="pmx{"" if abierto else " h"}">{lp}</span>'
                    f'<span id="tg-off" class="pmx{" h" if abierto else ""}">{ci("lay-panel-off")}</span>', 1)
    vs = vs.replace('<span class="st-r" id="v-str"></span>',
                    '<span class="st-r" id="v-str"><span id="st-ed">Ln 1, Col 1&nbsp;&nbsp;&nbsp;Spaces: 2&nbsp;&nbsp;&nbsp;UTF-8'
                    '&nbsp;&nbsp;&nbsp;LF&nbsp;&nbsp;&nbsp;{ } Markdown</span></span>')
    return vs


# ================================================================ menús contextuales reales del Explorer, Finder y Safari
CTX_ARCHIVO = ["Open to the Side|⌃↩", "Open With...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
               "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
               "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"]           # Reveal in Finder = -i2
CTX_MD = ["Open to the Side|⌃↩", "Open With...|", "Open Preview|⇧⌘V", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
          "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
          "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"]                # Open Preview = -i2

_CH = '<svg width="8" height="5" viewBox="0 0 8 5" fill="none" stroke="#7a7a7a" stroke-width="1.3"><path d="M1 1l3 3 3-3"/></svg>'
_ST = 'fill="none" stroke="#5f5f5f" stroke-width="1.3"'
FD_BOTONES = (f'<span class="fdb"><svg width="17" height="17" viewBox="0 0 17 17" {_ST}><rect x="1" y="1" width="6" height="6" rx="1.3"/>'
              '<rect x="10" y="1" width="6" height="6" rx="1.3"/><rect x="1" y="10" width="6" height="6" rx="1.3"/><rect x="10" y="10" width="6" height="6" rx="1.3"/></svg>' + _CH + '</span>'
              f'<span class="fdb"><svg width="19" height="17" viewBox="0 0 19 17" {_ST}><rect x="1" y="1" width="4.5" height="4.5" rx="1"/>'
              '<rect x="7.25" y="1" width="4.5" height="4.5" rx="1"/><rect x="13.5" y="1" width="4.5" height="4.5" rx="1"/><path d="M1 8.5h17"/>'
              '<rect x="1" y="11.5" width="4.5" height="4.5" rx="1"/><rect x="7.25" y="11.5" width="4.5" height="4.5" rx="1"/></svg>' + _CH + '</span>'
              + SHARE
              + f'<svg width="18" height="17" viewBox="0 0 18 17" {_ST}><path d="M1.5 3.2v4.7l8 7.7 6.6-6.6-7.7-8H3.7a2.2 2.2 0 00-2.2 2.2z"/><circle cx="5.2" cy="5.2" r="1.3"/></svg>'
              + f'<svg width="20" height="20" viewBox="0 0 20 20" {_ST}><circle cx="10" cy="10" r="8.3"/>'
              '<circle cx="6.2" cy="10" r="1" fill="#5f5f5f" stroke="none"/><circle cx="10" cy="10" r="1" fill="#5f5f5f" stroke="none"/>'
              '<circle cx="13.8" cy="10" r="1" fill="#5f5f5f" stroke="none"/></svg>')
CSS_DOC = ('<svg width="64" height="78" viewBox="0 0 64 78"><path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#cfcfcf" stroke-width="1.5"/>'
           '<path d="M43 1v15a3 3 0 003 3h15" fill="#f1f1f1" stroke="#cfcfcf" stroke-width="1.5"/>'
           '<path d="M14 30h30M14 36h22M18 42h24M18 48h16M14 54h8" stroke="#9aa7b8" stroke-width="2.2" stroke-linecap="round"/>'
           '<text x="31" y="68" text-anchor="middle" font-family="SF" font-weight="700" font-size="9" fill="#8a8a8a">CSS</text></svg>')

# ================================================================ CSS común (05–08 lo extienden)
CSS_COMUN = """
#v .v-side { width: 290px; }
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.d0 { padding-left: 4px; } .ex-r.d1 { padding-left: 12px; }
.ex-r.f0 { padding-left: 22px; } .ex-r.f1 { padding-left: 30px; } .ex-r.f2 { padding-left: 38px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ex-r.act { background: #e4e6f1; }
.ic-md { color: #519aba; font-size: 15px !important; }
.ic-css { font: 700 14px/16px var(--mono); color: #519aba; width: 16px; text-align: center; font-style: normal; }
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.term .w { white-space: pre-wrap; width: 100ch; overflow-wrap: anywhere; }
.term .um { background: #ececec; }
#flow { position: relative; }
#flow .tr { position: relative; z-index: 3; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
.pmx { display: inline-flex; } .pmx.h { display: none; }
.v-lay .pmx .ci { font-size: inherit; }
/* editor */
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tab:not(.on) { background: #f8f8f8; color: #6b6b6b; }
.v-tab.on { background: #fff; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
.ic-pv { color: #519aba; font-size: 15px !important; }
.ed-stack, .ed-stack > div { position: absolute; inset: 0; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 2px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.bc .ic-md { font-size: 13px !important; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; position: relative; z-index: 2; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.ml.cur .n { color: #171184; }
.ml .t { width: var(--wch); white-space: pre-wrap; overflow-wrap: anywhere; }
.m-h { color: #800000; font-weight: 700; } .m-b { color: #000080; font-weight: 700; } .m-raw { color: #800000; }
.m-h .m-raw { color: #800000; }
.m-li { color: #0451a5; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.mm i.m-mh { background: #b46a6a; }
.st-r { display: flex; gap: 18px; }
/* foco: recuadro suave (borde 2 px del acento + fondo al 8 %) */
.fbox { position: absolute; left: 0; top: 0; width: 0; height: 0; opacity: 0; border: 2px solid #d9653b;
        background: rgba(217,101,59,.08); border-radius: 6px; pointer-events: none; z-index: 1; }
.fbox.ok { border-color: #3f8f6b; background: rgba(63,143,107,.08); }
.fbox.am { border-color: #e2a535; background: rgba(226,165,53,.10); }
/* marcas dentro de una respuesta de Claude: resaltado que se dibuja de izquierda a derecha (--p de 0 a 100) */
.mk-v, .mk-ok, .mk-am { --p: 0; background-repeat: no-repeat; background-size: calc(var(--p) * 1%) 100%;
       -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.mk-v, .mk-ok { background-image: linear-gradient(rgba(63,143,107,.22), rgba(63,143,107,.22)); }
.mk-am { background-image: linear-gradient(rgba(226,165,53,.30), rgba(226,165,53,.30)); }
#fbox { border-radius: 4px; }
/* vista previa de Markdown */
.pv { position: absolute; inset: 0; background: #fff; overflow: hidden; }
.pv-pg { position: absolute; left: 50%; top: 0; width: 1536px; margin-left: -768px; }
.pv-pg img { width: 1536px; display: block; }
.pvbox { position: absolute; border: 2px solid #d9653b; background: rgba(217,101,59,.08); border-radius: 6px; opacity: 0; }
/* menús, Finder, Safari */
.macmenu { opacity: 0; background: #f6f6f6; z-index: 20; }
.fdb { display: inline-flex; align-items: center; gap: 5px; }
.finder .fd-r { gap: 20px; }
.finder .fd-item { width: 132px; }
.finder .fd-item span { word-break: break-all; }
"""


# ================================================================ escena 04
if __name__ == "__main__":
    DUR = 41
    TABS = (tab("tb-br", "brief_hotel.md", oculto=True) + tab("tb-pr", "propuesta_aprobada.md", oculto=True) + TABS_R)
    EDITOR = (f'<div id="wm4">{WATERMARK}</div><div class="ed-stack">'
              f'<div class="h" id="w-br">{editor_md("br", "brief_hotel.md", BRIEF)}</div>'
              f'<div class="h" id="w-pr">{editor_md("pr", "propuesta_aprobada.md", PROP)}</div></div>')
    VS = armar_vs(arbol(abierta=False), EDITOR, TABS, modo="sin").replace('<div class="v-tabs">', '<div class="v-tabs h" id="tabs4">')
    VS = VS.replace('<span id="st-ed">', '<span id="st-ed" class="h">')
    cuerpo = escena("s4", 0, DUR, pantalla("cam",
        menubar("m4", "Code", VSCODE_MENUS, fecha=FECHA, hora="11:40")
        + f'<div class="app">{VS}</div>'
        + CURSOR("cur")))
    CSS = CSS_COMUN + """
#wm4 { position: absolute; inset: 0; }
.v-tabs.h { display: none; }
#st-ed.h { display: none; }
"""
    escribir("04_proyecto", DUR, cuerpo, CSS)
