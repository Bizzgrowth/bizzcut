"""Componentes web del kit: claude.ai (chat, herramientas, aprobación, Settings → Connectors), Google (cuentas y permisos),
Google Calendar, Gmail e íconos de apps. Van dentro de safari(...) a pantalla completa (página de 1536x788 lógicos).

Textos de interfaz en el idioma real de cada producto (claude.ai y Google en inglés, como los documenta Anthropic).
Se importa solo desde componentes.py (from componentes import * ya los trae).
"""
from componentes import burst, ci, CI

# ------------------------------------------------------------------ íconos de apps (planos, reconocibles)
def marca(nombre, px=32):
    """Ícono de app: gmail, gcal, gdrive, notion, slack, claude."""
    s = px
    if nombre == "gmail":
        return (f'<svg class="mk" width="{s}" height="{s}" viewBox="0 0 48 48"><rect x="2" y="8" width="44" height="32" rx="5" fill="#fff" stroke="#e3e3e3"/>'
                '<path d="M6 14v22h7V22l11 8 11-8v14h7V14l-18 13z" fill="#ea4335"/><path d="M6 14l18 13 18-13" fill="none" stroke="#c5221f" stroke-width="1"/>'
                '<path d="M6 36h7V22L6 17z" fill="#4285f4"/><path d="M42 36h-7V22l7-5z" fill="#34a853"/></svg>')
    if nombre == "gcal":
        return (f'<svg class="mk" width="{s}" height="{s}" viewBox="0 0 48 48"><rect x="4" y="4" width="40" height="40" rx="6" fill="#fff" stroke="#dadce0"/>'
                '<rect x="4" y="4" width="40" height="11" rx="6" fill="#4285f4"/><rect x="4" y="10" width="40" height="5" fill="#4285f4"/>'
                '<text x="24" y="37" text-anchor="middle" font-family="SF" font-weight="700" font-size="19" fill="#1a73e8">31</text></svg>')
    if nombre == "gdrive":
        return (f'<svg class="mk" width="{s}" height="{s}" viewBox="0 0 48 48"><path d="M17 6h14l14 24H31z" fill="#fbbc04"/>'
                '<path d="M17 6L3 30l7 12 14-24z" fill="#34a853"/><path d="M10 42h28l7-12H17z" fill="#4285f4"/></svg>')
    if nombre == "notion":
        return (f'<svg class="mk" width="{s}" height="{s}" viewBox="0 0 48 48"><rect x="5" y="5" width="38" height="38" rx="7" fill="#fff" stroke="#1f1f1f" stroke-width="2.5"/>'
                '<text x="24" y="35" text-anchor="middle" font-family="Serif" font-weight="500" font-size="26" fill="#1f1f1f">N</text></svg>')
    if nombre == "slack":
        return (f'<svg class="mk" width="{s}" height="{s}" viewBox="0 0 48 48"><g stroke-linecap="round" stroke-width="7">'
                '<path d="M18 8v14" stroke="#36c5f0"/><path d="M26 30h14" stroke="#2eb67d"/><path d="M30 18H8" stroke="#ecb22e" opacity="0"/>'
                '<path d="M8 26h14" stroke="#e01e5a"/><path d="M30 26v14" stroke="#ecb22e"/><path d="M26 18h14" stroke="#2eb67d" opacity="0"/>'
                '<path d="M30 8v10" stroke="#2eb67d"/><path d="M18 30v10" stroke="#e01e5a" opacity="0"/><path d="M8 18h10" stroke="#36c5f0"/>'
                '<path d="M18 40v-8" stroke="#ecb22e" opacity="0"/></g></svg>')
    if nombre == "claude":
        return f'<span class="mk mk-claude" style="width:{s}px;height:{s}px">{burst(int(s * .66), "#fff")}</span>'
    return ""


# ------------------------------------------------------------------ claude.ai
CW_RECIENTES = ["Plan de contenido de noviembre", "Correo para proveedores", "Ideas para el lanzamiento", "Resumen de la reunión"]


def claude_web(sid, contenido, recientes=CW_RECIENTES, plan="Pro plan"):
    """Interfaz de claude.ai: barra lateral real + área principal (contenido = claude_chat(...) o claude_ajustes(...))."""
    rec = "".join(f'<div class="cw-rec">{r}</div>' for r in recientes)
    return (f'<div class="cwa" id="{sid}"><aside class="cw-side"><div class="cw-logo">{burst(18, "#d97757")}<span>Claude</span></div>'
            f'<div class="cw-new"><span class="cw-plus">+</span>New chat</div>'
            f'<div class="cw-nav"><span>Chats</span><span>Projects</span><span>Artifacts</span></div>'
            f'<div class="cw-rh">Recents</div>{rec}'
            f'<div class="cw-user"><span class="cw-av">D</span><div><b>Dayanne</b><em>{plan}</em></div></div></aside>'
            f'<main class="cw-main">{contenido}</main></div>')


def claude_chat(sid, mensajes_html, composer_texto="", placeholder="How can I help you today?", titulo=""):
    """Conversación + composer. mensajes_html: concatenación de cw_usuario / cw_claude / cw_herramienta / cw_aprobacion.
    El texto del composer va en un span .tw (#<sid>-tw) para escribirlo con M.type; #<sid>-ph es el placeholder."""
    tit = f'<div class="cw-title">{titulo}</div>' if titulo else ""
    return (f'<div class="cw-chat" id="{sid}">{tit}<div class="cw-msgs" id="{sid}-msgs">{mensajes_html}</div>'
            f'<div class="cw-composer" id="{sid}-comp"><div class="cw-input"><span class="cw-ph" id="{sid}-ph">{placeholder}</span>'
            f'<span class="tw" id="{sid}-tw">{composer_texto}</span><span class="icaret" id="{sid}-car"></span></div>'
            f'<div class="cw-tools"><span class="cw-tb">+</span><span class="cw-tb">{ci("settings-gear" if False else "gear")}</span>'
            f'<span class="cw-model">Opus 5.5 <i class="ci">&#x{CI["chev-d"]};</i></span><span class="cw-send" id="{sid}-send">'
            f'<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M8 13V3M3.5 7.5L8 3l4.5 4.5"/></svg></span></div></div></div>')


def cw_usuario(mid, texto, oculto=True):
    return f'<div class="cw-u{" h" if oculto else ""}" id="{mid}"><div class="cw-ub">{texto}</div></div>'


def cw_claude(mid, html, oculto=True):
    """Respuesta de Claude (serif, como claude.ai). html puede incluir <p> y <b>."""
    return f'<div class="cw-a{" h" if oculto else ""}" id="{mid}">{html}</div>'


def cw_herramienta(mid, app, texto, oculto=True):
    """Bloque de uso de herramienta (colapsado), p. ej. cw_herramienta('t1', 'gcal', 'Searched Google Calendar events')."""
    return (f'<div class="cw-tool{" h" if oculto else ""}" id="{mid}">{marca(app, 18)}<span>{texto}</span>'
            f'<i class="ci cw-chev">&#x{CI["chev-r"]};</i></div>')


def cw_aprobacion(mid, app, nombre_app, herramienta, detalle, oculto=True):
    """Tarjeta real de aprobación ("Claude wants to use …"). Botón #<mid>-allow (Allow once)."""
    return (f'<div class="cw-perm{" h" if oculto else ""}" id="{mid}"><div class="cw-ph1">{marca(app, 20)}<b>Claude wants to use <code>{herramienta}</code> from {nombre_app}</b></div>'
            f'<div class="cw-pdet">{detalle}</div><div class="cw-pbtn"><span class="cw-b2">Deny</span><span class="cw-b2">Always allow</span>'
            f'<span class="cw-b1" id="{mid}-allow">Allow once</span></div></div>')


def claude_ajustes(sid, conectores, seccion="Connectors"):
    """Settings de claude.ai con la sección Connectors. conectores: [(clave, marca, nombre, descripcion)].
    Por conector: botón #<sid>-<clave>-btn ("Connect") y estado #<sid>-<clave>-ok ("Connected", oculto)."""
    nav = "".join(f'<div class="cs-n{" on" if n == seccion else ""}">{n}</div>' for n in ["General", "Account", "Privacy", "Billing", "Capabilities", "Connectors"])
    filas = "".join(
        f'<div class="cs-row"><span class="cs-ic">{marca(m, 30)}</span><div class="cs-t"><b>{n}</b><span>{d}</span></div>'
        f'<span class="cs-btn" id="{sid}-{k}-btn">Connect</span><span class="cs-ok h" id="{sid}-{k}-ok">{ci("check")} Connected</span></div>'
        for k, m, n, d in conectores)
    return (f'<div class="cs" id="{sid}"><div class="cs-head">Settings</div><div class="cs-body"><div class="cs-nav">{nav}</div>'
            f'<div class="cs-main"><div class="cs-h">Connectors</div><div class="cs-sub">Allow Claude to reference other apps and services for more context.</div>'
            f'<div class="cs-list">{filas}</div><div class="cs-browse">Browse connectors</div></div></div></div>')


# ------------------------------------------------------------------ Google (inicio de sesión y permisos)
GOOGLE = ('<span class="gg-logo"><b style="color:#4285f4">G</b><b style="color:#ea4335">o</b><b style="color:#fbbc04">o</b>'
          '<b style="color:#4285f4">g</b><b style="color:#34a853">l</b><b style="color:#ea4335">e</b></span>')


def google_cuentas(sid, nombre="Dayanne", correo="dayanne@gmail.com", app="Claude"):
    """"Choose an account" de Google. Fila de la cuenta: #<sid>-acc."""
    return (f'<div class="gg" id="{sid}"><div class="gg-card"><div class="gg-l">{GOOGLE}<h1>Choose an account</h1><p>to continue to <b class="gg-app">{app}</b></p></div>'
            f'<div class="gg-r"><div class="gg-acc" id="{sid}-acc"><span class="gg-av">{nombre[0]}</span><div><b>{nombre}</b><span>{correo}</span></div></div>'
            f'<div class="gg-acc gg-other"><span class="gg-av gg-av2">+</span><div><b>Use another account</b></div></div></div></div>'
            f'<div class="gg-foot">English (United States)<span>Help · Privacy · Terms</span></div></div>')


def google_permisos(sid, permisos, nombre="Dayanne", correo="dayanne@gmail.com", app="Claude"):
    """Pantalla de permisos de Google. permisos: [(marca, texto)]. Botón #<sid>-ok ("Continue")."""
    items = "".join(f'<div class="gg-pi">{marca(m, 22)}<span>{t}</span></div>' for m, t in permisos)
    return (f'<div class="gg" id="{sid}"><div class="gg-card"><div class="gg-l">{GOOGLE}<h1>{app} wants access to your Google Account</h1>'
            f'<div class="gg-chip"><span class="gg-av gg-sm">{nombre[0]}</span>{correo}</div></div>'
            f'<div class="gg-r"><p class="gg-w">When you allow this access, {app} will be able to:</p>{items}'
            f'<p class="gg-small">Make sure you trust {app}. You can always see or remove access in your Google Account.</p>'
            f'<div class="gg-btns"><span class="gg-cancel">Cancel</span><span class="gg-ok" id="{sid}-ok">Continue</span></div></div></div>'
            f'<div class="gg-foot">English (United States)<span>Help · Privacy · Terms</span></div></div>')


# ------------------------------------------------------------------ Google Calendar (vista semanal)
def google_calendar(sid, dias, eventos, horas=range(8, 15), mes="October 2026", hoy=0):
    """dias: [("MON", 26), ...]; eventos: [(id|None, índice_día, hora_inicio, hora_fin, título, color, oculto)].
    Horas en decimal (10.5 = 10:30). Un evento oculto (#id) aparece con M.pop."""
    h0, n = horas[0], len(list(horas))
    cab = "".join(f'<div class="gc-dh{" hoy" if i == hoy else ""}"><span>{d}</span><b>{num}</b></div>' for i, (d, num) in enumerate(dias))
    filas = "".join(f'<div class="gc-hr"><span>{h % 12 or 12} {"AM" if h < 12 else "PM"}</span></div>' for h in horas)
    evs = ""
    for eid, di, a, b, tit, col, oculto in eventos:
        top, alto = (a - h0) * 52, (b - a) * 52 - 3
        hh = lambda x: f"{int(x)}:{int(round((x % 1) * 60)):02d}"
        i = f' id="{eid}"' if eid else ""
        evs += (f'<div class="gc-ev"{i} style="left:calc({di} * var(--col) + 2px);top:{top}px;height:{alto}px;background:{col};{"opacity:0" if oculto else ""}">'
                f'<b>{tit}</b><span>{hh(a)} – {hh(b)}</span></div>')
    return (f'<div class="gc" id="{sid}"><div class="gc-top">{marca("gcal", 30)}<span class="gc-name">Calendar</span><span class="gc-today">Today</span>'
            f'<span class="gc-arr">‹ ›</span><span class="gc-mes">{mes}</span><span class="gc-week">Week ▾</span></div>'
            f'<div class="gc-body"><div class="gc-left"><div class="gc-create">＋ Create</div></div><div class="gc-grid" style="--n:{len(dias)}">'
            f'<div class="gc-dhs">{cab}</div><div class="gc-cols"><div class="gc-hrs">{filas}</div><div class="gc-area" style="height:{n * 52}px">'
            f'{"".join(f"<i style=left:calc({k}*var(--col))></i>" for k in range(1, len(dias)))}{evs}</div></div></div></div></div>')


# ------------------------------------------------------------------ Gmail (borradores)
def gmail(sid, filas, carpeta="Drafts", contadores=None):
    """Bandeja de Gmail. filas: [(id|None, etiqueta, de, asunto, extracto, hora, oculto)]."""
    cont = contadores or {"Inbox": 12, "Drafts": 1}
    nav = "".join(f'<div class="gm-n{" on" if n == carpeta else ""}"><span>{n}</span><em>{cont.get(n, "")}</em></div>'
                  for n in ["Inbox", "Starred", "Snoozed", "Sent", "Drafts"])
    rows = ""
    for rid, et, de, asu, ext, hora, oculto in filas:
        i = f' id="{rid}"' if rid else ""
        rows += (f'<div class="gm-row"{i} style="{"opacity:0" if oculto else ""}"><span class="gm-cb"></span><span class="gm-de">'
                 f'{f"<em>{et}</em>" if et else ""}{de}</span><span class="gm-txt"><b>{asu}</b> – {ext}</span><span class="gm-h">{hora}</span></div>')
    return (f'<div class="gm" id="{sid}"><div class="gm-top">{marca("gmail", 30)}<span class="gm-name">Gmail</span>'
            f'<span class="gm-search">{ci("search")} Search mail</span><span class="gm-av">D</span></div>'
            f'<div class="gm-body"><div class="gm-left"><div class="gm-compose">✎ Compose</div>{nav}</div>'
            f'<div class="gm-list"><div class="gm-tb">{carpeta}</div>{rows}</div></div></div>')
