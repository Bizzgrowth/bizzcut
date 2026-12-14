# Escena 05 · Momento wow. Bloque del guion: 5 · Momento wow (04:15 – 05:45)
# Safari a pantalla completa: claude.ai (prompt → Calendar → aprobar evento → Gmail → aprobar borrador → respuesta)
# → pestaña Google Calendar (aparece "Llamada con Carlos") → pestaña Gmail (borrador → se abre).
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa: E402,F403

DUR = 26
FECHA = "mar 27 oct"   # hoy martes → "mañana" = miércoles 28

PROMPT = ("Revisa mi calendario de mañana, búscame un espacio libre de 30 minutos y agenda una llamada con Carlos. "
          "Después déjame listo un correo para él confirmándole la hora.")

FAV = {"claude": burst(14, "#d97757"), "gcal": marca("gcal", 14), "gmail": marca("gmail", 14)}
TABS_INFO = [("claude", "Claude"), ("gcal", "Google Calendar – Week of October 26, 2026"),
             ("gmail", "Drafts – dayanne@gmail.com – Gmail")]


def pestanas(activa, pid):
    """Barra de pestañas de Safari (diseño "Separada"): va pegada arriba de la página."""
    t = "".join(f'<div class="sf-tab{" on" if k == activa else ""}" id="{pid}-{k}"><span class="sf-tfav">{FAV[k]}</span>'
                f'<span class="sf-tt">{n}</span></div>' for k, n in TABS_INFO)
    return f'<div class="sf-tabs">{t}</div>'


def con_pestanas(activa, pid, html):
    return pestanas(activa, pid) + f'<div class="sf-pg">{html}</div>'


# ---------------------------------------------------------------- 1 · claude.ai
MSGS = (cw_usuario("m-u", PROMPT)
        + cw_herramienta("m-t1", "gcal", "Searched Google Calendar events")
        + cw_claude("m-a1", "<p>Mañana tu primer espacio libre de 30 minutos es a las 10:00. Creo la reunión:</p>")
        + cw_aprobacion("m-p1", "gcal", "Google Calendar", "create_event", "Llamada con Carlos · mié 28 oct · 10:00–10:30")
        + cw_herramienta("m-t2", "gcal", "Created event in Google Calendar")
        + cw_aprobacion("m-p2", "gmail", "Gmail", "create_draft", "Para: Carlos · Asunto: Llamada de mañana")
        + cw_herramienta("m-t3", "gmail", "Created draft in Gmail")
        + cw_claude("m-a2", "<p>Listo. Agendé la <b>llamada con Carlos</b> para mañana, miércoles 28, de <b>10:00 a 10:30</b>, "
                            "y te dejé un <b>borrador en Gmail</b> confirmándole la hora. Solo tienes que revisarlo y enviarlo.</p>")
        + f'<div class="cw-think h" id="m-think">{burst(24, "#d97757")}</div>')

GREET = f'<div class="cw-greet" id="c-greet">{burst(30, "#d97757")}<span>Good morning, Dayanne</span></div>'
CHAT = claude_web("cw", claude_chat("c", MSGS, PROMPT, titulo='<span id="c-tit">Agendar llamada con Carlos</span>')
                   .replace('<div class="cw-msgs"', GREET + '<div class="cw-msgs"', 1)
                   .replace('<span class="tw"', '<span class="cw-ph h" id="c-ph2">Reply to Claude…</span><span class="tw"', 1))

# ---------------------------------------------------------------- 2 · Google Calendar
CAL = google_calendar("cal", [("MON", 26), ("TUE", 27), ("WED", 28), ("THU", 29), ("FRI", 30)], [
    (None, 0, 9, 10, "Equipo semanal", "#039be5", False),
    (None, 1, 11, 12, "Plan de contenido", "#7986cb", False),
    (None, 2, 9, 9.75, "Revisión de facturas", "#7986cb", False),
    ("ev", 2, 10, 10.5, "Llamada con Carlos", "#d9653b", True),
    (None, 2, 12, 13, "Almuerzo", "#33b679", False),
    (None, 3, 9.5, 10.5, "Grabación clase", "#039be5", False),
    (None, 4, 13, 14, "Revisión semanal", "#33b679", False),
])

# ---------------------------------------------------------------- 3 · Gmail (Drafts) + borrador abierto
GM = gmail("gm", [
    ("d1", "Draft", "Carlos", "Llamada de mañana", "Hola Carlos, te confirmo nuestra llamada para mañana miércoles a las 10:00…", "9:42 AM", True),
    (None, "Draft", "Proveedores", "Pedido de noviembre", "Hola, les escribo para confirmar las cantidades del pedido…", "Oct 26", False),
    (None, "Draft", "Equipo", "Ideas para el lanzamiento", "Les comparto la lista que armamos ayer para revisarla el jueves…", "Oct 23", False),
], contadores={"Inbox": 12, "Drafts": 3})

COMPOSE = (f'<div class="gm-cw" id="gm-cw"><div class="gm-cwh"><span>Llamada de mañana</span><span class="gm-cwi">'
           f'<i>&#8211;</i><i>&#8599;</i><i>&#10005;</i></span></div>'
           f'<div class="gm-cwf"><span class="gm-cwl">To</span><span class="gm-chip"><span class="gm-cav">C</span>Carlos</span></div>'
           f'<div class="gm-cwf"><span>Llamada de mañana</span></div>'
           f'<div class="gm-cwb" id="gm-body"><p>Hola Carlos,</p><p>Te confirmo nuestra llamada para mañana, <b>miércoles 28 de octubre, de 10:00 a 10:30</b>. '
           f'Ya te llegó la invitación al calendario.</p><p>¡Hablamos mañana!</p><p>Dayanne</p></div>'
           f'<div class="gm-cwfoot"><span class="gm-send">Send</span><span class="gm-saved">Draft saved</span></div></div>')

menus = menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA)
cuerpo = pantalla("cam",
    menus
    + f'<div class="app" id="a-chat">{safari("sf1", "claude.ai", con_pestanas("claude", "t1", CHAT), favicon=FAV["claude"])}</div>'
    + f'<div class="app" id="a-cal" style="opacity:0">{safari("sf2", "calendar.google.com", con_pestanas("gcal", "t2", CAL), favicon=FAV["gcal"])}</div>'
    + f'<div class="app" id="a-gm" style="opacity:0">{safari("sf3", "mail.google.com", con_pestanas("gmail", "t3", GM + COMPOSE), favicon=FAV["gmail"])}</div>'
    + CURSOR("cur"))

CSS = """
/* pestañas de Safari */
.sf-tabs { position: absolute; left: 0; right: 0; top: 0; height: 30px; display: flex; background: #e3e3e3; border-bottom: 1px solid #d0d0d0; }
.sf-tab { flex: 1; min-width: 0; display: flex; align-items: center; justify-content: center; gap: 7px; padding: 0 16px; font-size: 12px; color: #6a6a6a;
  border-left: 1px solid #d0d0d0; }
.sf-tab:first-child { border-left: 0; }
.sf-tab.on { background: #f6f6f6; color: #1d1d1f; }
.sf-tfav { display: flex; } .sf-tfav svg, .sf-tfav .mk { width: 14px; height: 14px; }
.sf-tt { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.sf-pg { position: absolute; left: 0; right: 0; top: 30px; bottom: 0; overflow: hidden; }
/* claude.ai: saludo de chat nuevo, título y "pensando" */
.cw-greet { position: absolute; left: 0; right: 0; top: 250px; display: flex; justify-content: center; align-items: center; gap: 14px;
  font-family: "Serif"; font-size: 38px; font-weight: 500; color: #3d3d3a; letter-spacing: -.01em; }
.cw-title { min-height: 46px; text-align: center; font-weight: 500; }
.cw-think { align-self: flex-start; margin-top: 2px; }
.cw-think svg { display: block; }
.cw-u .cw-ub { max-width: 600px; }
.cw-b1.on { background: #4a4946; }
/* Google Calendar: el día de hoy es martes 27 (el componente marca siempre la primera columna) */
#cal .gc-dh.hoy span { color: #70757a; }
#cal .gc-dh.hoy b { background: none; color: #3c4043; width: auto; height: auto; display: block; }
#cal .gc-dh:nth-child(2) span { color: #1a73e8; }
#cal .gc-dh:nth-child(2) b { background: #1a73e8; color: #fff; border-radius: 50%; width: 44px; height: 44px; display: grid; place-items: center; }
#ev { flex-direction: row; align-items: center; gap: 6px; padding: 0 8px; white-space: nowrap; }
#ev span { font-size: 11px; }
/* Gmail: fila del borrador resaltada + ventana del borrador abierto */
.gm-row.sel { background: #c2dbff; }
.gm-cw { position: absolute; right: 24px; bottom: 0; width: 560px; background: #fff; border-radius: 12px 12px 0 0;
  box-shadow: 0 6px 30px rgba(0,0,0,.22); font-family: var(--ui); font-size: 14px; color: #1f1f1f; opacity: 0; overflow: hidden; }
.gm-cwh { display: flex; justify-content: space-between; align-items: center; background: #f2f6fc; padding: 10px 16px; font-size: 14px; font-weight: 600; }
.gm-cwi { display: flex; gap: 16px; color: #444; font-weight: 400; } .gm-cwi i { font-style: normal; }
.gm-cwf { display: flex; align-items: center; gap: 10px; margin: 0 16px; padding: 9px 0; border-bottom: 1px solid #ececec; }
.gm-cwl { color: #5f6368; }
.gm-chip { display: inline-flex; align-items: center; gap: 6px; padding: 2px 10px 2px 2px; border: 1px solid #dadce0; border-radius: 999px; font-size: 13px; }
.gm-cav { width: 20px; height: 20px; border-radius: 50%; background: #0b8043; color: #fff; display: grid; place-items: center; font-size: 11px; font-weight: 600; }
.gm-cwb { padding: 14px 16px 10px; min-height: 210px; line-height: 1.55; } .gm-cwb p { margin-bottom: 12px; }
.gm-cwfoot { display: flex; align-items: center; gap: 14px; padding: 10px 16px 14px; }
.gm-send { background: #0b57d0; color: #fff; font-weight: 600; padding: 9px 24px; border-radius: 999px; }
.gm-saved { font-size: 12px; color: #5f6368; }
"""

escribir("05_demo", DUR, escena("s", 0, DUR, cuerpo), css_extra=CSS)
