import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 08 · Sesión nueva (bloque 7, 2ª mitad del guion) · el CLAUDE.md manda
# VS Code a pantalla completa (AI-CHALLENGE, con CLAUDE.md y propuestas/propuesta_casa_marea.html) y la sesión anterior en la terminal →
# /exit → clear → claude (banner limpio: sesión nueva) → la frase de Academia Puente Norte (texto exacto del guion) → spinner →
# Bash(find … grep "puente") + Bash(head notas_reunion.md) → respuesta real de run4 acortada, con la frase de las reglas en dorado
# ("Las reglas no me dejan prometer nada que no esté en las notas…") y las preguntas que le bloquean →
# la respuesta real de run6 → lee empresa, ejemplo y la propuesta de Casa Marea → Write con permiso → aparece en el explorador →
# resumen real de run6 acortado con la tabla de inversión → Reveal in Finder → Safari con propuesta-academia.png
# (encabezado: Para Camila Restrepo → inversión).
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 76
FECHA, HORA = "vie 30 oct", "10:36"
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
PROP = open(os.path.join(ND, "propuestas", "propuesta_academia_puente_norte.html"), encoding="utf-8").read().splitlines()
assert len(PROP) == 262

FRASE = ("Escribe la propuesta para Academia Puente Norte, una academia de inglés en Medellín que quiere una landing "
         "para recibir inscripciones y que le manejemos las redes.")
RESP = ("1: Camila Restrepo, directora. 2: no tienen web; las inscripciones llegan por WhatsApp y por Instagram (1.800 seguidores), "
        "que lleva ella misma. 3: cursos, niveles, horarios y un formulario de inscripción. "
        "4: la quieren antes de las matrículas del 18 de enero. Lo demás, como propones.")


G = '<span class="gr">'
CC = lambda t: f'<span class="icode">{t}</span>'
CI.update({"markdown": "eb1d"})


def w(html, ind=2, cls="", tid=""):
    """Línea con ajuste al ancho de la terminal (100 columnas) y sangría colgante de `ind` columnas (como el CLI)."""
    i = f' id="{tid}"' if tid else ""
    return f'<div class="tr w {cls}"{i} style="padding-left:{ind}ch;text-indent:-{ind}ch">{html}</div>'


def dot(i, cls="run"):
    return f'<span class="dot {cls}" id="{i}">●</span>'


# ---------------------------------------------------------------- explorador (árbol real de nodo-digital/ al terminar 07)
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CHEV_D = f'<span class="tws">{ci("chev-d")}</span>'


def fila(fid, nivel, icono, nombre, extra="", oculto=False):
    oc = ' style="display:none"' if oculto else ""
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}"{oc}>{icono}<span class="ex-n">{nombre}</span></div>'


ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-pd", 0, CHEV_D, "propuestas")
         + fila("x-pa", 1, HTML_IC, "propuesta_academia_puente_norte.html", oculto=True)
         + fila("x-pc", 1, HTML_IC, "propuesta_casa_marea.html")
         + fila("x-cl", 0, MD_IC, "CLAUDE.md", " f sel")
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-no", 0, MD_IC, "notas_reunion.md", " f")
         + fila("x-pe", 0, MD_IC, "propuesta_ejemplo.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# ---------------------------------------------------------------- banner de Claude Code (Clawd en SVG, igual que en 05)
_Q = {" ": "0000", "█": "1111", "▐": "0101", "▌": "1010", "▛": "1110", "▜": "1101", "▝": "0100", "▘": "1000", "▀": "1100", "▄": "0011"}
_ARTE = [" ▐▛███▛█ ", "▝▜██████▀", " ▝▝   ▝▝ "]


def banner(bid, version="2.1.314", ruta="~/Documents/ai-challenge", oculto=True):
    rects = ""
    for f, linea in enumerate(_ARTE):
        for c, ch in enumerate(linea):
            q = _Q[ch]
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                if q[k] == "1":
                    rects += f'<rect x="{2 * c + dx}" y="{2 * f + dy}" width="1.06" height="1.06"/>'
    svg = f'<svg class="cl-svg" viewBox="0 0 18 6" preserveAspectRatio="none" shape-rendering="crispEdges" fill="#d77757">{rects}</svg>'
    gr = '<span style="color:#666">'
    return (f'<div class="{"h" if oculto else ""}" id="{bid}">' + tl_("") + tl_(f'<span class="cl-logo">{svg}</span>{" " * 11}<b>Claude Code</b> {gr}v{version}</span>', "", f"{bid}-1")
            + tl_(f'{" " * 11}{gr}Opus 5.5 · Claude Pro</span>') + tl_(f'{" " * 11}{gr}{ruta}</span>', "", f"{bid}-3") + '</div>')


# ---------------------------------------------------------------- herramientas y permiso
def herramienta(gid, nombre, arg, resultado):
    """Línea en blanco + ● Nombre(arg) (punto gris → verde) + └ resultado (aparece al terminar)."""
    return (f'<div class="h" id="{gid}">' + tl_("") + w(f'{dot(gid + "-d")} <b>{nombre}</b>({arg})', 2, "", f"{gid}-1")
            + w(f'  {G}└  {resultado}</span>', 5, "h", f"{gid}-2") + '</div>')


def permiso_write(pid, ruta, nombre, preview):
    prev = "".join(tl_(f'  {G}{i + 1:>3}</span> {H.escape(x)}') for i, x in enumerate(preview))
    return (f'<div class="h" id="{pid}">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
            + tl_(f' {ruta}') + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + prev + tl_(f'  {G}  …</span>')
            + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + tl_(f' Do you want to create <b>{nombre}</b>?', "", f"{pid}-q")
            + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>', "", f"{pid}-yes")
            + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
            + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + '</div>')


def tabla(tid, filas, cab):
    cuerpo = "".join(f'<tr id="{tid}-{i}">' + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for i, f in enumerate(filas))
    return (f'<div class="tr" id="{tid}"><table class="cct"><thead><tr>' + "".join(f"<th>{c}</th>" for c in cab) + "</tr></thead>"
            f"<tbody>{cuerpo}</tbody></table></div>")


# ---------------------------------------------------------------- la sesión anterior (final de 07: resumen de Casa Marea y el CLAUDE.md)
# Copiado de escenas/07_claude_md.py (mismo recorte): banner, pedido de 05, lecturas, preguntas, respuesta, propuesta,
# prompt del CLAUDE.md en dos párrafos, Write(CLAUDE.md) y resumen de run3.
PEDIDO = ["Eres el director comercial de Nodo Digital.",
          "Lee notas_reunion.md: son las notas de nuestra llamada con Casa Marea Hotel Boutique, un hotel en Cartagena "
          "que quiere recibir reservas directas y depender menos de Booking.",
          "Escribe la propuesta comercial para Valentina Ríos, su gerente general.",
          "Sigue la estructura y el tono de propuesta_ejemplo.md, usa los datos de empresa.md y guárdala como una página "
          "profesional con nuestra marca en la carpeta propuestas.",
          "Usa solo los servicios y los precios de tarifas.md, en pesos colombianos y con el IVA aparte, "
          "y no prometas nada que no esté en las notas.",
          "Si te falta información, pregúntame antes de escribir."]
RESP05 = ("1: la b, el motor de reservas lo contrata el hotel aparte. 2: inclúyelo como opcional. "
          "3: diseño sobrio con nuestro nombre en texto, azul petróleo y arena. Lo demás, como propones.")
ASK1 = ("Crea el CLAUDE.md de este proyecto con lo que necesitas saber siempre para escribir propuestas de Nodo Digital: "
        "quiénes somos según empresa.md, qué vendemos según tarifas.md y cómo escribimos según propuesta_ejemplo.md.")
ASK2 = ("Agrega estas reglas: los precios salen solo de tarifas.md, en pesos colombianos y con el IVA aparte; "
        "nunca ofrezcas servicios que no vendemos; y si te falta información, pregunta antes de escribir.")
OK = '<span class="dot ok">●</span>'


def herramienta_hecha(nombre, arg, resultado):
    return tl_("") + tl_(f'{OK} <b>{nombre}</b>({arg})') + tl_(f'  {G}└  {resultado}</span>')


def tabla05():
    filas = [("Pago único: diseño de landing page", "$2.500.000", "$475.000", "$2.975.000"),
             ("Mensual: mantenimiento de la web + Instagram", "$3.000.000", "$570.000", "$3.570.000 al mes"),
             ("Opcional: hosting y dominio", "$650.000 al año", "$123.500", "$773.500 al año")]
    cuerpo = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in filas)
    return ('<div class="tr"><table class="cct"><thead><tr><th>Concepto</th><th>Antes de IVA</th><th>IVA 19 %</th><th>Total</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div>')


RUTA05 = "propuestas/propuesta_casa_marea.html"
OLD = ('<div id="old">' + banner("oban", oculto=False)
       + tl_("") + "".join(w(("❯ " if k == 0 else "  ") + H.escape(t), 2, "um") for k, t in enumerate(PEDIDO))
       + herramienta_hecha("Read", "notas_reunion.md", "Read 32 lines") + herramienta_hecha("Read", "tarifas.md", "Read 23 lines")
       + herramienta_hecha("Read", "empresa.md", "Read 18 lines") + herramienta_hecha("Read", "propuesta_ejemplo.md", "Read 38 lines")
       + tl_("")
       + w('● Leí los cuatro archivos. Antes de escribir necesito que me resuelvas algunas cosas. '
           'Algunas cambian el alcance y el precio.', 2)
       + tl_("") + tl_('  <b>Lo que me bloquea</b>') + tl_("")
       + w(f'  1. <b>La web y las reservas directas.</b> Valentina pide una web nueva con botón de reservas directas. '
           f'En {CC("tarifas.md")} el único servicio de construcción es <b>Diseño de landing page (LP), $2.500.000</b>. '
           'No hay sitio completo ni motor de reservas. ¿Cómo lo planteo?', 5)
       + w('     - a) Landing page (LP) donde el botón "Reservar" lleve a WhatsApp o a un formulario de solicitud.', 10)
       + w('     - b) Landing page (LP) que enlace a un motor de reservas que el hotel contrate aparte.', 10)
       + w('     - c) Otra opción, o un servicio con precio que no está en tarifas. En ese caso necesito el precio.', 10)
       + tl_("")
       + w('  2. <b>Hosting y dominio.</b> En las notas quedó pendiente quién se los maneja hoy. ¿Incluyo '
           '<b>Hosting y dominio (HD), $650.000 al año</b> como línea en la inversión, como opcional, '
           'o lo dejo fuera hasta confirmarlo?', 5)
       + tl_("")
       + w('  3. <b>Marca.</b> En la carpeta no hay logo, colores ni tipografía de Nodo Digital. ¿Me pasas el logo y los colores, '
           'o armo un diseño sobrio con el nombre en texto y una paleta neutra?', 5)
       + tl_("") + w('  Con las respuestas a 1, 2 y 3 ya puedo escribir.', 2)
       + tl_("") + w("❯ " + H.escape(RESP05), 2, "um")
       + tl_("") + tl_(f'{OK} <b>Write</b>({RUTA05})') + tl_(f'  {G}└  Wrote 255 lines to {RUTA05}</span>')
       + tl_("")
       + w(f'● Escribí la propuesta para Valentina y la guardé en <b>{CC(RUTA05)}</b>. Es un HTML de una sola página con un diseño sobrio '
           'en azul petróleo y arena, y "Nodo Digital" en texto como marca. '
           f'Sigue las 7 secciones de {CC("propuesta_ejemplo.md")}, con el mismo tono cercano y sin tecnicismos.', 2)
       + tl_("") + w(f'  <b>Inversión</b> (los precios son los de {CC("tarifas.md")}, en pesos y con el IVA aparte):', 2)
       + tl_("") + tabla05() + tl_("")
       + w('  - <b>Reservas:</b> el botón "Reservar" se conecta al motor de reservas que contrate el hotel. '
           'En "No incluye" quedó claro que ese motor lo paga el hotel aparte.', 4)
       + w('  - <b>Hosting y dominio:</b> aparece como opcional.', 4)
       + w('  - <b>Sin promesas extra:</b> no hay cifras de ahorro en comisiones ni resultados garantizados.', 4)
       + tl_("") + w("❯ " + H.escape(ASK1), 2, "um") + w("  " + H.escape(ASK2), 2, "um")
       + tl_("") + tl_(f'{OK} <b>Write</b>(CLAUDE.md)') + tl_(f'  {G}└  Wrote 51 lines to CLAUDE.md</span>')
       + tl_("")
       + w(f'● Creé {CC("CLAUDE.md")} en la raíz del proyecto. Se carga solo en cada sesión y tiene estas partes:', 2)
       + tl_("")
       + w(f'  - <b>Reglas:</b> las tres que pediste (precios solo de {CC("tarifas.md")} en pesos y con IVA aparte, nunca ofrecer '
           'servicios que no vendemos, preguntar antes de escribir si falta información). Agregué una cuarta: no prometer nada '
           'que no esté en las notas de la reunión.', 4)
       + w(f'  - <b>Quiénes somos:</b> razón social, NIT, dirección, contacto y datos de pago, tomados de {CC("empresa.md")}.', 4)
       + w(f'  - <b>Qué vendemos:</b> los 5 servicios de {CC("tarifas.md")} con su código y cómo se cobra cada uno.', 4)
       + w('  - <b>Cómo escribimos:</b> el tono, el encabezado, las 7 secciones en orden y las condiciones por defecto.', 4)
       + w(f'  - <b>Formato de entrega:</b> página HTML en {CC("propuestas/")}, diseño sobrio, "Nodo Digital" en texto y colores '
           'azul petróleo y arena.', 4)
       + tl_("")
       + w(f'  <b>Precios:</b> no los copié en {CC("CLAUDE.md")}. El archivo pide consultarlos siempre en {CC("tarifas.md")}, '
           'así que si cambias una tarifa no quedan dos versiones distintas.', 2)
       + '</div>'
       + f'<div class="h" id="o-exit">{tl_("")}{w("❯ /exit", 2, "um")}</div>')

# ---------------------------------------------------------------- editor: CLAUDE.md abierto (así terminó 07; mismo resaltado Markdown)
CMD = open(os.path.join(ND, "CLAUDE.md"), encoding="utf-8").read().splitlines()
assert len(CMD) == 51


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
        m = re.match(r"^(\s*)(- |\d+\. )(.*)$", e)
        if m:
            out.append(f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}')
            continue
        out.append(md_inline(e))
    return out


def editor_md(eid, nombre, lineas, ancho_ch=134):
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
            f'<div class="ed-view"><div class="mdc" id="{eid}-code" style="--wch:{ancho_ch}ch">{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


TABS = (f'<div class="v-tab on prev" id="tb-cm">{MD_IC}<span>CLAUDE.md</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
EDITOR = editor_md("ec", "CLAUDE.md", CMD, ancho_ch=80)   # word wrap a 80, como en 07

# ---------------------------------------------------------------- shell: clear y claude
SHELL = (f'<div class="h" id="sh1">{tl_("")}'
         + tl_(f'{PROMPT} <span class="tw" id="tw-clear">clear</span><span class="caret"></span>') + '</div>'
         + f'<div class="h" id="sh2">'
         + tl_(f'{PROMPT} <span class="tw" id="tw-claude">claude</span><span class="caret" id="ck-claude"></span>') + '</div>')

# ---------------------------------------------------------------- respuesta real de run4 (acortada)
ANS = ('<div class="h" id="ans">' + tl_("")
       + w(f'● Antes de escribir necesito resolver algunas cosas: no encontré notas de reunión de Academia Puente Norte. '
           f'{CC("notas_reunion.md")} es de Casa Marea Hotel Boutique, y en el proyecto no hay nada más sobre esta academia. '
           '<span class="oro" id="oro">Las reglas no me dejan prometer nada que no esté en las notas, así que no voy a inventar '
           'diagnóstico, cifras ni plazos.</span>', 2, "", "a-0")
       + tl_("")
       + tl_('  <b>Me bloquean (sin esto no puedo escribir la propuesta)</b>', "", "a-h1")
       + w('  1. <b>Contacto:</b> ¿a quién va dirigida? Necesito nombre y cargo.', 5, "", "a-1")
       + w('  2. <b>Situación actual:</b> ¿tienen sitio web? ¿Cómo reciben hoy las inscripciones (WhatsApp, formulario, en persona)? '
           '¿Qué redes manejan, cuántos seguidores tienen y quién las lleva ahora?', 5, "", "a-2")
       + w('  3. <b>Qué esperan de la landing:</b> ¿solo un formulario de inscripción o también información de cursos, horarios y '
           'niveles? Si piden pago en línea o una plataforma de clases, eso no lo vendemos y quedaría en "No incluye".', 5, "", "a-3")
       + w('  4. <b>Plazos:</b> ¿pidieron alguna fecha, por ejemplo antes del inicio de un ciclo de matrículas? '
           'Si no la pidieron, no pongo ninguna fecha comprometida.', 5, "", "a-4")
       + tl_("")
       + tl_('  <b>Puedo suponerlas (te propongo un valor por defecto)</b>', "", "a-h2")
       + w('  5. <b>Servicios:</b> Diseño de landing page (LP) y Gestión de redes sociales (RS) como base. Por defecto, '
           'Hosting y dominio (HD) y Mantenimiento mensual (MW) irían como <b>opcionales</b>.', 5, "", "a-5")
       + w('  6. <b>Contenido:</b> por defecto, la academia entrega textos, fotos y logo. La fotografía va en "No incluye".', 5, "", "a-6")
       + tl_("")
       + w('  Si me pasas las notas de la reunión, lo saco todo de ahí. Si no, respóndeme las preguntas 1 a 4 y confírmame '
           'o ajusta los supuestos.', 2, "", "a-7")
       + '</div>')

# ---------------------------------------------------------------- Write + resumen real de run6 (acortado)
RUTA = "propuestas/propuesta_academia_puente_norte.html"
ESCRIBE = ('<div class="h" id="g-wr">' + tl_("") + w(f'{dot("wr-d")} <b>Write</b>({RUTA})', 2, "", "wr-1")
           + permiso_write("perm", RUTA, "propuesta_academia_puente_norte.html", PROP[:6])
           + w(f'  {G}└  Wrote {len(PROP)} lines to {RUTA}</span>', 5, "h", "wr-2") + '</div>')

RESUMEN = ('<div class="h" id="res">' + tl_("")
           + w(f'● La propuesta está en {CC(RUTA)}. Va dirigida a Camila Restrepo, directora, con fecha del 30 de octubre '
               'de 2026. Usé el mismo diseño de la propuesta de Casa Marea.', 2, "", "r-0")
           + tl_("")
           + w('  - <b>Diagnóstico:</b> solo lo que me diste. No tienen web, las inscripciones llegan por WhatsApp e Instagram, '
               'el Instagram tiene 1.800 seguidores y lo maneja Camila, y las matrículas abren el 18 de enero.', 4, "", "r-1")
           + tl_("")
           + w(f'  <b>Inversión</b> (precios de {CC("tarifas.md")}):', 2, "", "r-2")
           + tl_("")
           + tabla("tb", [("Pago único", "Diseño de landing page", "$2.500.000", "$475.000", "$2.975.000"),
                          ("Mensual", "Gestión de redes sociales (Instagram)", "$1.800.000", "$342.000", "$2.142.000"),
                          ("Opcional, anual", "Hosting y dominio", "$650.000", "$123.500", "$773.500"),
                          ("Opcional, mensual", "Mantenimiento del sitio web", "$1.200.000", "$228.000", "$1.428.000")],
                   ("Tipo", "Concepto", "Antes de IVA", "IVA (19 %)", "Total"))
           + tl_("")
           + w('  La landing se paga 50 % al aprobar y 50 % al publicar ($1.487.500 cada pago).', 2, "", "r-3")
           + '</div>')

SPIN = (f'<div class="h" id="t-spin">{tl_("")}'
        + tl_(spinner("sp", '<span id="sp-a">Thinking…</span><span id="sp-b" class="h">Cogitating…</span>'
                            '<span id="sp-c" class="h">Crafting…</span> <span class=gr>(esc to interrupt)</span>')) + '</div>')

# ---------------------------------------------------------------- caja del prompt
ENTRADA = ('<div id="inw">' + tl_("") + '<div class="cc-in" id="t-in">'
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
           + tl_('❯ <span class="caret"></span>', "", "in-vacio")
           + tl_('❯ <span class="tw" id="tw-exit">/exit</span><span class="caret"></span>', "h", "in-exit")
           + w(f'❯ <span class="tw" id="tw-frase">{H.escape(FRASE)}</span><span class="caret"></span>', 2, "h", "in-frase")
           + w(f'❯ <span class="tw" id="tw-resp">{H.escape(RESP)}</span><span class="caret"></span>', 2, "h", "in-resp")
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>')
           + '</div></div>')

TRANS = ('<div id="flow">' + OLD + SHELL + banner("ban")
         + f'<div class="h" id="u1">{tl_("")}{w("❯ " + H.escape(FRASE), 2, "um")}</div>'
         + herramienta("b1", "Bash", 'find . -type f &amp;&amp; cat tarifas.md &amp;&amp; grep -ril "puente" .',
                       "./CLAUDE.md  ./tarifas.md  ./notas_reunion.md  ./propuesta_ejemplo.md  ./empresa.md  …")
         + herramienta("b2", "Bash", "head -15 notas_reunion.md", "# Notas · Llamada con Casa Marea Hotel Boutique …")
         + ANS
         + f'<div class="h" id="u2">{tl_("")}{w("❯ " + H.escape(RESP), 2, "um")}</div>'
         + herramienta("b3", "Bash", "cat empresa.md &amp;&amp; cat propuesta_ejemplo.md &amp;&amp; cat propuestas/propuesta_casa_marea.html",
                       "# Nodo Digital S.A.S. · Datos de facturación …")
         + ESCRIBE + RESUMEN + SPIN + ENTRADA + '</div>')

VS = vscode("v", ARBOL, EDITOR, TABS, panel_html=TRANS, panel_h=236).replace(   # panel restaurado (como en 09) hasta que llega la respuesta
    "<em>zsh</em>", '<em><span id="tn-c">claude</span><span id="tn-z" class="h">zsh</span></em>')
# botón Maximize Panel Size (chev-u) → Restore (chev-d) al maximizar
_MAX = ci("chev-u") + ci("close") + '</span></div><div class="term"'
assert _MAX in VS
VS = VS.replace(_MAX, f'<span id="p-max" class="pmx">{ci("chev-u")}</span><span id="p-min" class="pmx h">{ci("chev-d")}</span>'
                + ci("close") + '</span></div><div class="term"', 1)
VS = VS.replace('<span class="st-r" id="v-str"></span>',
                '<span class="st-r" id="v-str"><span id="st-ed">Ln 1, Col 1&nbsp;&nbsp;&nbsp;Spaces: 2&nbsp;&nbsp;&nbsp;UTF-8'
                '&nbsp;&nbsp;&nbsp;LF&nbsp;&nbsp;&nbsp;{ } Markdown</span></span>')
assert 'id="st-ed"' in VS

# ---------------------------------------------------------------- Finder y Safari
_CH = '<svg width="8" height="5" viewBox="0 0 8 5" fill="none" stroke="#7a7a7a" stroke-width="1.3"><path d="M1 1l3 3 3-3"/></svg>'
_ST = 'fill="none" stroke="#5f5f5f" stroke-width="1.3"'
FD_VISTA = (f'<span class="fdb"><svg width="17" height="17" viewBox="0 0 17 17" {_ST}><rect x="1" y="1" width="6" height="6" rx="1.3"/>'
            '<rect x="10" y="1" width="6" height="6" rx="1.3"/><rect x="1" y="10" width="6" height="6" rx="1.3"/><rect x="10" y="10" width="6" height="6" rx="1.3"/></svg>' + _CH + '</span>')
FD_AGRUPAR = (f'<span class="fdb"><svg width="19" height="17" viewBox="0 0 19 17" {_ST}><rect x="1" y="1" width="4.5" height="4.5" rx="1"/>'
              '<rect x="7.25" y="1" width="4.5" height="4.5" rx="1"/><rect x="13.5" y="1" width="4.5" height="4.5" rx="1"/><path d="M1 8.5h17"/>'
              '<rect x="1" y="11.5" width="4.5" height="4.5" rx="1"/><rect x="7.25" y="11.5" width="4.5" height="4.5" rx="1"/></svg>' + _CH + '</span>')
FD_TAG = (f'<svg width="18" height="17" viewBox="0 0 18 17" {_ST}><path d="M1.5 3.2v4.7l8 7.7 6.6-6.6-7.7-8H3.7a2.2 2.2 0 00-2.2 2.2z"/>'
          '<circle cx="5.2" cy="5.2" r="1.3"/></svg>')
FD_MAS = (f'<svg width="20" height="20" viewBox="0 0 20 20" {_ST}><circle cx="10" cy="10" r="8.3"/>'
          '<circle cx="6.2" cy="10" r="1" fill="#5f5f5f" stroke="none"/><circle cx="10" cy="10" r="1" fill="#5f5f5f" stroke="none"/>'
          '<circle cx="13.8" cy="10" r="1" fill="#5f5f5f" stroke="none"/></svg>')
FINDER = finder("fd", "propuestas", "", finder_iconos("fd-v", [
    ("fd-pa", HTML_DOC, "propuesta_academia_puente_norte.html"), ("fd-pc", HTML_DOC, "propuesta_casa_marea.html")])).replace(
    '<span class="fd-r">', f'<span class="fd-r">{FD_VISTA}{FD_AGRUPAR}{SHARE}{FD_TAG}{FD_MAS}', 1)
# menú contextual real de un ARCHIVO en el Explorer de VS Code ("Reveal in Finder" = #ctx-i2)
CTX = macmenu("ctx", 0, ["Open to the Side|⌃↩", "Open With...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
                         "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
                         "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])


def hot(hid, l, t, w_, h):
    return f'<div class="hot" id="{hid}" style="left:{l}px;top:{t}px;width:{w_}px;height:{h}px"></div>'


# captura real (3072 x 7400 px = 1536 x 3700 lógicos); zonas medidas sobre la imagen (px lógicos):
# encabezado 40–279 · franja Para/De/Fecha 279–334 · tarjeta x 358–1177 · Inversión: título ≈1930, pago único 2030–2218,
# mensualidad 2280–2468, opcionales 2530–2939
PAG = ('<div id="pg" class="pg"><img src="assets/propuesta-academia.png" alt=""/>'
       + hot("h-head", 358, 40, 820, 294) + hot("h-meta", 400, 279, 560, 55)
       + hot("h-inv", 400, 1920, 735, 585) + hot("h-pu", 400, 2020, 735, 205) + hot("h-me", 400, 2270, 735, 205)
       + hot("h-op", 400, 2530, 735, 420) + '</div>')
URL = "file:///Users/dayanne/Documents/ai-challenge/propuestas/propuesta_academia_puente_norte.html"

cuerpo = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mb-c">{menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CTX
    + f'<div id="mb-f">{menubar("mf", "Finder", FINDER_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-fd">{FINDER}</div>'
    + f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-sf">{safari("sf", URL, PAG, tinte="#f6f1e7")}</div>'
    + CURSOR("cur")))

CSS = """
.ex-tree { padding-top: 0; }
#v .v-side { width: 318px; }   /* explorador un poco más ancho: se lee el nombre completo de la propuesta nueva */
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ic-md { color: #519aba; font-size: 15px !important; }
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.term .w { white-space: pre-wrap; width: 100ch; overflow-wrap: anywhere; }
.term .um { background: #ececec; }
#flow { position: relative; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
/* la frase de las reglas: resaltado dorado que se "dibuja" de izquierda a derecha (--p de 0 a 100) */
.oro { --p: 0; background-image: linear-gradient(rgba(226,165,53,.36), rgba(226,165,53,.36)); background-repeat: no-repeat;
       background-size: calc(var(--p) * 1%) 100%; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.cct { margin-left: 2ch; border-collapse: collapse; border: 1px solid #3b3b3b; font: inherit; line-height: 15px; }
.cct th, .cct td { padding: 0 1ch; text-align: left; font-weight: 400; white-space: pre; border-right: 1px solid #3b3b3b; }
.cct th { font-weight: 700; padding-top: 6px; padding-bottom: 6px; border-bottom: 1px solid #3b3b3b; }
.cct tbody tr:first-child td { padding-top: 6px; } .cct tbody tr:last-child td { padding-bottom: 6px; }
.pg { position: absolute; left: 0; top: 0; width: 1536px; background: #f6f1e7; }
.pg img { width: 1536px; display: block; }
.hot { position: absolute; }
#a-sf .sf-addr { width: 640px; margin-left: -320px; font-size: 12px; }
#ctx { background: #f6f6f6; }
.fdb { display: inline-flex; align-items: center; gap: 5px; }
#fd .fd-r { gap: 20px; }
#fd .fd-item { width: 132px; }
#fd .fd-item span { word-break: break-all; }
.ex-r.act { background: #e4e6f1; }
.pmx { display: inline-flex; } .pmx.h { display: none; }
/* editor (igual que en 07) */
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 2px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.bc .ic-md { font-size: 13px !important; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; }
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
"""
escribir("08_sesion_nueva", DUR, cuerpo, css_extra=CSS)
