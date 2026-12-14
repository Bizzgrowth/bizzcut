#!/usr/bin/env python3
"""Componentes del kit de videos de soporte del AI Challenge.

Todo lo que funcionó en el Día 1, listo para reutilizar:
  macOS (barra de menú, menús, cursor, ventanas), VS Code (Light/Dark Modern), Safari 18, navegador genérico estilo Chrome,
  Finder y diálogos, terminal viva (app Terminal y terminal integrada) y capturas reales de Claude Code,
  formularios web, Clawd (mascota pixel de Claude Code), íconos de apps.

Escala: las escenas de apps se arman en una pantalla lógica de 1536x864 (macOS real) que se escala x1.25 a 1080p.
Los textos en inglés de las apps (VS Code, Claude Code) se dejan en inglés, igual que en la vida real.

Uso desde el build.py de un día:
    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
    from componentes import *
"""
import html as H
import json
import os

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# las capturas reales de Claude Code se leen de ./capturas del proyecto (nuevo_dia.sh las copia)
CAP = os.environ.get("KIT_CAPTURAS") or os.path.join(os.getcwd(), "capturas")

# ---------------------------------------------------------------- iconos
CI = {"files": "eaf0", "search": "ea6d", "scm": "ea68", "debug": "eb91", "ext": "eae6", "account": "eb99",
      "gear": "eb51", "chev-d": "eab4", "chev-r": "eab6", "chev-u": "eab7", "chev-l": "eab5", "new-file": "ea7f",
      "new-folder": "ea80", "refresh": "eb37", "collapse": "eac5", "close": "ea76", "terminal": "ea85",
      "add": "ea60", "split": "eb56", "trash": "ea81", "ellipsis": "ea7c", "error": "ea87", "warning": "ea6c",
      "bell": "eaa2", "remote": "eb3a", "folder-opened": "eaf7", "clone": "eb3e", "file-code": "eae9",
      "arrow-l": "ea9b", "arrow-r": "ea9c", "lay-left": "ebf3", "lay-panel": "ebf2", "lay-right": "ebf4",
      "shield": "eb53", "copilot": "ec1e", "check": "eab2", "file": "ea7b", "max": "eab7"}


def ci(name, cls=""):
    return f'<i class="ci {cls}">&#x{CI[name]};</i>'


LIGHTS = '<div class="lights"><span class="r"></span><span class="y"></span><span class="g"></span></div>'
HAND = ('<path d="M8.6 1.2c-1 0-1.8.8-1.8 1.8v8.3l-1.3-1.4c-.7-.8-1.9-.8-2.6-.1-.7.7-.7 1.8-.1 2.5l4.4 5.6c1 1.3 2.6 2.1 4.3 2.1h2.3'
        'c3 0 5.4-2.4 5.4-5.4v-4.7c0-1-.8-1.7-1.7-1.7-.4 0-.8.1-1.1.4-.2-.8-.9-1.4-1.7-1.4-.5 0-.9.2-1.2.5-.3-.7-.9-1.1-1.7-1.1-.4 0-.7.1-1 .3V3'
        'c0-1-.8-1.8-1.8-1.8z" fill="#fff" stroke="#000" stroke-width="1.1" stroke-linejoin="round"/>'
        '<path d="M10.4 12.6v3.6M13.2 12.6v3.6M16 12.6v3.6" stroke="#000" stroke-width=".9" stroke-linecap="round"/>')


def CURSOR(i):
    """Cursor de macOS. Flecha por defecto; la mano (#<id>-h) se muestra con M.mano() sobre enlaces web."""
    return (f'<div class="cursor" id="{i}"><svg class="c-arrow" id="{i}-a" viewBox="0 0 17 25" width="17" height="25">'
            '<path d="M1.5 1.5v19.2l4.6-4.4 3 6.8 3.1-1.3-3-6.7h6.3z" fill="#000" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/></svg>'
            f'<svg class="c-hand" id="{i}-h" viewBox="0 0 22 23" width="22" height="23">{HAND}</svg></div>')


APPLE = ('<svg width="14" height="17" viewBox="0 0 24 28"><path d="M19.6 14.9c0-3.3 2.7-4.9 2.8-5-1.5-2.2-3.9-2.5-4.7-2.6-2-.2-3.9 1.2-4.9 1.2s-2.6-1.2-4.2-1.1C6.4 7.4 4.4 8.6 3.3 10.5c-2.3 4-.6 9.9 1.6 13.1 1.1 1.6 2.4 3.4 4.1 3.3 1.6-.1 2.3-1.1 4.2-1.1s2.5 1.1 4.2 1 2.8-1.6 3.8-3.2c1.2-1.8 1.7-3.6 1.7-3.7-.1 0-3.3-1.3-3.3-5zM16.5 5.2c.9-1.1 1.5-2.6 1.3-4.1-1.3.1-2.8.9-3.7 1.9-.8.9-1.5 2.4-1.3 3.9 1.4.1 2.8-.7 3.7-1.7z" fill="#1d1d1f"/></svg>')
WIFI = '<svg width="16" height="12" viewBox="0 0 16 12"><path d="M8 11.5l2.2-2.6a3.4 3.4 0 00-4.4 0zM3.4 6.4l1.2 1.4a5.3 5.3 0 016.8 0l1.2-1.4a7.2 7.2 0 00-9.2 0zM1 3.6l1.2 1.4a9 9 0 0111.6 0L15 3.6a10.9 10.9 0 00-14 0z" fill="#1d1d1f"/></svg>'
BATT = '<svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="#1d1d1f" opacity=".45"/><rect x="2" y="2" width="16" height="8" rx="1.6" fill="#1d1d1f"/><path d="M24 4v4a2 2 0 000-4z" fill="#1d1d1f" opacity=".45"/></svg>'
CODE_ICON = '<img class="code-ico" src="assets/code-icon.png" alt="" />'


def app_icon(kind, size):
    """Íconos de app estilo macOS (squircle)."""
    if kind == "code":
        return f'<div class="appico" style="width:{size}px;height:{size}px;background:#fff"><img src="assets/code-icon.png" style="width:66%;height:66%" alt=""/></div>'
    if kind == "terminal":
        return (f'<div class="appico" style="width:{size}px;height:{size}px;background:linear-gradient(#f2f2f2,#d9d9d9)">'
                f'<div style="position:absolute;inset:11% 9% 13%;border-radius:9%;background:#232323;font:600 {int(size*.2)}px var(--mono);color:#e8e8e8;padding:12% 10%">&gt;_</div></div>')
    if kind == "claude":
        return f'<div class="appico" style="width:{size}px;height:{size}px;background:#d97757">{burst(int(size*.62), "#fff")}</div>'


def burst(s, color):
    """Logo de Claude: estallido de rayos irregulares."""
    rays = [(0, 1.0), (30, .78), (58, .95), (90, .82), (118, 1.0), (150, .74), (180, .96), (208, .8), (238, 1.0),
            (270, .76), (300, .93), (330, .84)]
    lines = "".join(f'<line x1="50" y1="50" x2="50" y2="{50 - 44 * l:.1f}" transform="rotate({a} 50 50)"/>' for a, l in rays)
    return f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><g stroke="{color}" stroke-width="9.5" stroke-linecap="round">{lines}</g></svg>'


def clawd(cid, px, hat=False, eyes="#1e2229", color="#d77757"):
    """Clawd, la mascota de Claude Code (tomada del arte real del CLI)."""
    top = -5 if hat else 0
    h = 8 - top
    body = (f'<rect x="1" y="0" width="9" height="2"/><rect x="0" y="2" width="2" height="1"/><rect x="3" y="2" width="5" height="1"/>'
            f'<rect x="9" y="2" width="2" height="1"/><rect x="0" y="3" width="11" height="1"/><rect x="1" y="4" width="9" height="2"/>')
    hat_svg = ""
    if hat:
        hat_svg = (f'<g id="{cid}-hat" stroke="#cfc6b6" stroke-width=".16">'
                   f'<rect x="1.2" y="-4.6" width="3" height="2.4" rx=".9" fill="#fff"/><rect x="6.8" y="-4.6" width="3" height="2.4" rx=".9" fill="#fff"/>'
                   f'<rect x="3.2" y="-5.2" width="4.6" height="3" rx="1" fill="#fff"/>'
                   f'<rect x="2.4" y="-2.6" width="6.2" height="2.6" fill="#fff"/><rect x="2.4" y="-1.1" width="6.2" height="1.1" fill="#efe9de"/></g>')
    return (f'<svg class="clawd" id="{cid}" width="{11 * px}" height="{h * px}" viewBox="0 {top} 11 {h}" shape-rendering="crispEdges">'
            f'{hat_svg}<g id="{cid}-b" fill="{color}">{body}</g>'
            f'<g id="{cid}-e" fill="{eyes}"><rect x="2" y="2" width="1" height="1"/><rect x="8" y="2" width="1" height="1"/></g>'
            f'<g id="{cid}-la" fill="{color}"><rect x="1" y="6" width="1" height="2"/><rect x="7" y="6" width="1" height="2"/></g>'
            f'<g id="{cid}-lb" fill="{color}"><rect x="3" y="6" width="1" height="2"/><rect x="9" y="6" width="1" height="2"/></g></svg>')


def spinner(sid, text):
    glyphs = "".join(f'<b class="sg" id="{sid}-g{k}">{g}</b>' for k, g in enumerate("·✢✳✶✻✽"))
    return f'<div class="spin" id="{sid}"><span class="sgw">{glyphs}</span><span id="{sid}-t">{text}</span></div>'


# ---------------------------------------------------------------- macOS
def menubar(sid, app, items, fecha="sáb 24 oct", hora="9:41", oscuro=False):
    """Barra de menú de macOS (translúcida, como la real). fecha/hora: lo que muestra el reloj (usa un día hábil si el
    video habla de "mañana"). oscuro=True: barra del modo oscuro."""
    its = "".join(f'<span class="mi" id="{sid}-m{k}">{it}</span>' for k, it in enumerate(items))
    return (f'<div class="menubar{" dk" if oscuro else ""}"><span class="mi apple">{APPLE}</span><span class="mi b" id="{sid}-app">{app}</span>{its}'
            f'<span class="mb-r">{WIFI}{BATT}<span>{fecha}&nbsp;&nbsp;{hora}</span></span></div>')


VSCODE_MENUS = ["File", "Edit", "Selection", "View", "Go", "Run", "Terminal", "Window", "Help"]
SAFARI_MENUS = ["Archivo", "Edición", "Visualización", "Historial", "Marcadores", "Ventana", "Ayuda"]
FINDER_MENUS = ["Archivo", "Edición", "Visualización", "Ir", "Ventana", "Ayuda"]
NAVEGADOR_MENUS = ["Archivo", "Edición", "Visualización", "Historial", "Favoritos", "Perfiles", "Pestaña", "Ventana", "Ayuda"]
TERMINAL_MENUS = ["Shell", "Edición", "Visualización", "Ventana", "Ayuda"]


def macmenu(mid, left, items):
    rows = ""
    for k, it in enumerate(items):
        if it == "-":
            rows += '<hr/>'
        else:
            label, key = (it + "|").split("|")[:2]
            rid = f' id="{mid}-i{k}"'
            rows += f'<div class="mm-i"{rid}><span>{label}</span><span class="k">{key}</span></div>'
    return f'<div class="macmenu" id="{mid}" style="left:{left}px">{rows}</div>'


# ---------------------------------------------------------------- VS Code
def explorer(state, files=(), carpeta="AI-CHALLENGE"):
    """Explorer de VS Code. state: "none" (sin carpeta, con botón Open Folder) o "folder"."""
    head = f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
    if state == "none":
        return head + (f'<div class="ex-sec">{ci("chev-d")}<b>NO FOLDER OPENED</b></div>'
                       '<div class="ex-empty"><p>You have not yet opened a folder.</p>'
                       '<div class="vbtn" id="SID-openfolder">Open Folder</div>'
                       '<p>Opening a folder will close all currently open editors. To keep them open, add a folder instead.</p>'
                       '<p>You can clone a repository locally.</p><div class="vbtn">Clone Repository</div></div>'
                       f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')
    rows = "".join(f'<div class="ex-f" id="SID-f-{n.split(".")[0]}"><i class="ci ic-html">&#x{CI["file-code"]};</i>{n}</div>' for n in files)
    return head + (f'<div class="ex-sec on">{ci("chev-d")}<b>{carpeta}</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
                   f'<div class="ex-files">{rows}</div>'
                   f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


WELCOME = (f'<div class="welcome"><div class="wl"><div class="w-t">Visual Studio Code</div><div class="w-s">Editing evolved</div>'
           f'<div class="w-h">Start</div><div class="w-l">{ci("new-file")}New File...</div><div class="w-l">{ci("folder-opened")}Open...</div>'
           f'<div class="w-l">{ci("clone")}Clone Git Repository...</div><div class="w-l">{ci("remote")}Connect to...</div>'
           f'<div class="w-h">Recent</div><div class="w-p">You have no recent folders, <span class="lnk">open a folder</span> to start.</div></div>'
           f'<div class="wr"><div class="w-h">Walkthroughs</div>'
           f'<div class="w-card"><b>Get started with VS Code</b><span>Customize your editor, learn the basics, and start coding</span></div>'
           f'<div class="w-card"><b>Learn the Fundamentals</b></div><div class="w-card"><b>Get Started with Copilot</b></div></div></div>')
WATERMARK = ('<div class="wm"><img src="assets/code-icon.png" alt=""/><div class="wm-k">'
             '<span>Show All Commands</span><b>⇧ ⌘ P</b><span>Go to File</span><b>⌘ P</b><span>Find in Files</span><b>⇧ ⌘ F</b>'
             '<span>Toggle Terminal</span><b>⌃ `</b></div></div>')


def vscode(sid, explorer_html, editor_html, tabs_html="", panel_html=None, panel_h=300, maxed=False, title="ai-challenge", oscuro=False):
    """VS Code a pantalla completa (Light Modern; oscuro=True → Dark Modern). panel_html: contenido de la terminal
    integrada (#<sid>-term): filas tl_(...) de siempre o una terminal viva terminal_vivo(...) animada con M.terminal."""
    tabs = f'<div class="v-tabs">{tabs_html}</div>' if tabs_html else ""
    panel = ""
    if panel_html is not None:
        st = "flex:1" if maxed else f"height:{panel_h}px"
        panel = (f'<div class="v-panel" id="{sid}-panel" style="{st}"><div class="p-h"><span>PROBLEMS</span><span>OUTPUT</span><span>DEBUG CONSOLE</span>'
                 f'<span class="on">TERMINAL</span><span>PORTS</span><span class="p-r">{ci("terminal")}<em>zsh</em>{ci("add")}{ci("chev-d", "sm")}{ci("split")}{ci("trash")}{ci("ellipsis")}'
                 f'{ci("chev-d" if maxed else "chev-u")}{ci("close")}</span></div><div class="term" id="{sid}-term">{panel_html}</div></div>')
    edst = "display:none" if maxed else ""
    out = (f'<div class="vscode{" dk" if oscuro else ""}" id="{sid}">'
           f'<div class="v-title">{LIGHTS}<span class="v-nav">{ci("arrow-l")}{ci("arrow-r")}</span>'
           f'<div class="v-cc">{ci("search")}<span>{title}</span></div><span class="v-lay">{ci("copilot")}{ci("lay-left")}{ci("lay-panel")}{ci("lay-right")}</span></div>'
           f'<div class="v-body"><div class="v-act"><span class="on">{ci("files")}</span>{ci("search")}{ci("scm")}{ci("debug")}{ci("ext")}'
           f'<div class="v-act-b">{ci("account")}{ci("gear")}</div></div>'
           f'<div class="v-side">{explorer_html}</div>'
           f'<div class="v-main"><div class="v-ed" style="{edst}">{tabs}<div class="v-edc">{editor_html}</div></div>{panel}</div></div>'
           f'<div class="v-status"><span class="st-remote">{ci("remote")}</span><span>{ci("error")} 0 {ci("warning")} 0</span>'
           f'<span class="st-r" id="{sid}-str"></span>{ci("bell")}</div></div>')
    return out.replace("SID", sid)


# ---------------------------------------------------------------- Safari / Finder
SHARE = '<svg width="15" height="18" viewBox="0 0 15 18" fill="none" stroke="#5f5f5f" stroke-width="1.4"><path d="M7.5 1v11M4 4.5L7.5 1 11 4.5M5 7H2v10h11V7h-3"/></svg>'
PLUS = '<svg width="14" height="14" viewBox="0 0 14 14" stroke="#5f5f5f" stroke-width="1.5"><path d="M7 1v12M1 7h12"/></svg>'
TABS = '<svg width="18" height="16" viewBox="0 0 18 16" fill="none" stroke="#5f5f5f" stroke-width="1.4"><rect x="1" y="4" width="12" height="11" rx="2"/><path d="M5 1h10a2 2 0 012 2v9"/></svg>'
SIDEBAR = '<svg width="20" height="15" viewBox="0 0 20 15" fill="none" stroke="#5f5f5f" stroke-width="1.4"><rect x=".7" y=".7" width="18.6" height="13.6" rx="3"/><path d="M7 1v13"/></svg>'
CHEVL = '<svg width="10" height="16" viewBox="0 0 10 16" fill="none" stroke="#5f5f5f" stroke-width="1.8" stroke-linecap="round"><path d="M8 2L2 8l6 6"/></svg>'
CHEVR = '<svg width="10" height="16" viewBox="0 0 10 16" fill="none" stroke="#c2c2c2" stroke-width="1.8" stroke-linecap="round"><path d="M2 2l6 6-6 6"/></svg>'
RELOAD = '<svg width="13" height="13" viewBox="0 0 14 14" fill="none" stroke="#6f6f6f" stroke-width="1.4"><path d="M12 7a5 5 0 11-1.5-3.6M12 1.5V4H9.5"/></svg>'
DLICON = '<svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="#0a7aff" stroke-width="1.5"><circle cx="9" cy="9" r="7.5" opacity=".25"/><path d="M9 4.5v8M5.5 9.5L9 13l3.5-3.5"/></svg>'


PAGEMENU = '<svg width="16" height="13" viewBox="0 0 16 13" fill="none" stroke="#6f6f6f" stroke-width="1.3"><rect x=".7" y=".7" width="14.6" height="11.6" rx="2"/><path d="M4 4.5h8M4 6.5h8M4 8.5h5"/></svg>'


def safari(sid, domain, page_html, dl=False, tinte="#f6f6f6", favicon=None):
    """Safari 18 a pantalla completa.
    domain: texto del campo de dirección (puede ser HTML con spans para cambiarlo en el tiempo).
    dl: muestra el botón de descargas con anillo de progreso (#<sid>-dl, #<sid>-ring).
    tinte: color de la barra (Safari la tiñe con el color de la página).
    favicon: HTML pequeño (img/svg de 14px) junto al dominio.
    Barra de carga: #<sid>-load (animar con M.cargar). Escribir una dirección y cargar: M.navegar(sid, t, "dominio/ruta", {...})."""
    dlb = f'<span class="sf-dl" id="{sid}-dl">{DLICON}<svg class="ring" viewBox="0 0 22 22"><circle id="{sid}-ring" cx="11" cy="11" r="9.5" fill="none" stroke="#0a7aff" stroke-width="2" stroke-dasharray="59.7" stroke-dashoffset="59.7" transform="rotate(-90 11 11)"/></svg></span>' if dl else ""
    fav = f'<span class="sf-fav">{favicon}</span>' if favicon else ""
    return (f'<div class="safari" id="{sid}"><div class="sf-bar" style="background:{tinte}">{LIGHTS}<span class="sf-ic">{SIDEBAR}</span><span class="sf-nav">{CHEVL}{CHEVR}</span>'
            f'<div class="sf-addr" id="{sid}-addr"><span class="sf-pm">{PAGEMENU}</span>{fav}<span id="{sid}-dom">{domain}</span>'
            f'<span class="a-dom2" id="{sid}-dom2"></span>{RELOAD}{campo_direccion(sid, domain)}'
            f'<i class="sf-load" id="{sid}-load"></i></div>'
            f'<span class="sf-r">{dlb}{SHARE}{PLUS}{TABS}</span></div><div class="sf-page" id="{sid}-page">{page_html}</div></div>')


def folder_svg(w=20, color="#56a6f2"):
    return (f'<svg width="{w}" height="{int(w * .8)}" viewBox="0 0 20 16"><path d="M1 3a2 2 0 012-2h4.6l1.8 2H17a2 2 0 012 2v9a2 2 0 01-2 2H3a2 2 0 01-2-2z" fill="{color}"/>'
            f'<path d="M1 5.5h18V14a2 2 0 01-2 2H3a2 2 0 01-2-2z" fill="#7cbcf7"/></svg>')


SB_ICONS = {"AirDrop": '<svg viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.3"><circle cx="8" cy="8" r="6.5"/><circle cx="8" cy="8" r="3.5"/><circle cx="8" cy="8" r=".8" fill="#0a7aff"/></svg>',
            "Recientes": '<svg viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.3"><circle cx="8" cy="8" r="6.5"/><path d="M8 4v4l3 2"/></svg>',
            "Aplicaciones": '<svg viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.3"><path d="M3 14L8 2l5 12M5 10h6"/></svg>',
            "Escritorio": '<svg viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.3"><rect x="1.5" y="2.5" width="13" height="9" rx="1.5"/><path d="M5 14.5h6"/></svg>',
            "Documentos": '<svg viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.3"><path d="M3.5 1.5h6l3 3v10h-9z"/><path d="M9.5 1.5v3h3"/></svg>',
            "Descargas": '<svg viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.3"><circle cx="8" cy="8" r="6.5"/><path d="M8 4.5v6M5.5 8.5L8 11l2.5-2.5"/></svg>'}


def finder_sidebar(sel, sid):
    rows = "".join(f'<div class="fs-i{" on" if n == sel else ""}" id="{sid}-sb-{k}">{SB_ICONS[n]}{n}</div>' for k, n in enumerate(SB_ICONS))
    return f'<div class="fs"><div class="fs-h">Favoritos</div>{rows}<div class="fs-h" style="margin-top:14px">Ubicaciones</div><div class="fs-i">{SB_ICONS["Escritorio"]}MacBook Pro</div></div>'


# ---------------------------------------------------------------- terminal (capturas reales)
COLMAP = {"ffc107": "#966c1e", "b1b9f9": "#5769f7", "999999": "#666666", "888888": "#8a8a8a"}


def term_screen(name, rows=None, subs=()):
    data = json.load(open(os.path.join(CAP, name + ".json"), encoding="utf-8"))
    if rows:
        data = data[rows[0]:rows[1]]
    out = []
    for r in data:
        n = len(r)
        while n and r[n - 1][0] == " ":
            n -= 1
        line, cur, buf = "", None, ""
        for ch, fg, bold in r[:n]:
            if (fg, bold) != cur:
                if buf:
                    line += tspan(cur, buf)
                cur, buf = (fg, bold), ""
            buf += ch
        if buf:
            line += tspan(cur, buf)
        for a, b in subs:
            line = line.replace(a, b)
        out.append(f'<div class="tr">{line or "&nbsp;"}</div>')
    return "".join(out)


def tspan(key, txt):
    fg, bold = key
    txt = H.escape(txt).replace("⏺", "●").replace("⎿", "└")
    st = []
    if fg != "default":
        st.append("color:" + COLMAP.get(fg, "#" + fg))
    if bold:
        st.append("font-weight:700")
    return f'<span style="{";".join(st)}">{txt}</span>' if st else txt


def tl_(txt, cls="", tid=""):
    i = f' id="{tid}"' if tid else ""
    return f'<div class="tr {cls}"{i}>{txt or "&nbsp;"}</div>'


def prompt(usuario="dayanne", carpeta="ai-challenge"):
    """Prompt de zsh en macOS."""
    return f'<span class="zp">{usuario}@MacBook-Pro {carpeta} %</span>'


PROMPT = prompt()
CARET = '<span class="caret"></span>'


# ---------------------------------------------------------------- terminal viva (M.terminal la anima)
LAST_LOGIN = "Last login: Mon Nov  9 09:41:07 on ttys000"


def terminal_vivo(tid, usuario="dayanne", host="MacBook-Pro", carpeta="~", fs=12, tema="vs", oscuro=False,
                  login=None, pad=(20, 4), titulo_id=""):
    """Área de terminal VIVA: vacía en el HTML; M.terminal(tid) la llena en el navegador con la rejilla real
    (alto de línea 1,32 × fs, avance 0,602 em, corte duro en la columna, scroll por filas enteras, caret de bloque).
    tema: "vs" (terminal integrada de VS Code) o "mac" (app Terminal). Va dentro de vscode(panel_html=...) o de terminal()."""
    attrs = {"user": usuario, "host": host, "dir": carpeta, "fs": fs, "padx": pad[0], "pady": pad[1]}
    if login:
        attrs["login"] = login
    if titulo_id:
        attrs["titulo"] = titulo_id
    data = " ".join(f'data-{k}="{H.escape(str(v), quote=True)}"' for k, v in attrs.items())
    return f'<div class="tm {tema}{" dk" if oscuro else ""}" id="{tid}" {data}></div>'


def ventana(contenido, caja, oscuro=False, wid=""):
    """Ventana flotante de macOS (borde fino + sombra en dos capas; en oscuro, aro interior) sobre el fondo de pantalla.
    caja=(x, y, ancho, alto) en puntos lógicos de la pantalla (1536x864). Sirve para vscode/safari/navegador/finder/terminal."""
    x, y, w, h = caja
    i = f' id="{wid}"' if wid else ""
    return f'<div class="ventana{" dk" if oscuro else ""}"{i} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{contenido}</div>'


def terminal(sid, usuario="dayanne", host="MacBook-Pro", carpeta="~", oscuro=False, ultimo_acceso=LAST_LOGIN, fs=13, caja=None):
    """App Terminal de macOS: barra de título "usuario — -zsh — 80×24" (M.terminal pone las columnas y filas reales),
    primera línea "Last login: … on ttys000" (ultimo_acceso=None la quita) y prompt de zsh.
    caja=(x, y, w, h): ventana flotante sobre el fondo; None = ocupa la app entera (meterla en <div class="app">).
    La terminal viva es #<sid>-tm:  const T = M.terminal("<sid>-tm"); T.ejecutar("npm test", [...], 1.0)."""
    cuerpo = (f'<div class="mterm{" dk" if oscuro else ""}" id="{sid}"><div class="mt-bar">{LIGHTS}'
              f'<div class="mt-title" id="{sid}-title">{usuario} — -zsh — 80×24</div></div>'
              + terminal_vivo(f"{sid}-tm", usuario, host, carpeta, fs, "mac", oscuro, ultimo_acceso, (8, 6), f"{sid}-title")
              + '</div>')
    return ventana(cuerpo, caja, oscuro, f"{sid}-win") if caja else cuerpo


# ---------------------------------------------------------------- campo de dirección y navegador genérico
def _texto_plano(html_txt):
    import re
    return H.unescape(re.sub(r"<[^>]+>", "", str(html_txt))).strip()


def campo_direccion(sid, url_actual):
    """Capa enfocada del campo de dirección (#<sid>-in): la URL vieja seleccionada, la nueva se escribe encima.
    La anima M.navegar(sid, t, url). Va dentro de safari() y navegador() (no hace falta llamarla a mano)."""
    u = _texto_plano(url_actual)
    full = u if u.startswith("http") or not u else "https://" + u
    return (f'<div class="a-in" id="{sid}-in" data-url="{H.escape(full, quote=True)}"><span class="fld"><span class="fi">'
            f'<span class="tx" id="{sid}-tx"></span><span class="icaret"></span></span></span></div>')


NV_ICO = {
    "back": '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#474747" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 8H3M7.5 3.5L3 8l4.5 4.5"/></svg>',
    "fwd": '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#b4b6bc" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h10M8.5 3.5L13 8l-4.5 4.5"/></svg>',
    "reload": '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#474747" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13.2 8A5.2 5.2 0 1 1 11.6 4.3M13 1.8v3.4H9.6"/></svg>',
    "lock": '<svg width="12" height="14" viewBox="0 0 12 14" fill="none"><rect x="1.2" y="6" width="9.6" height="7" rx="1.8" fill="#5f6368"/><path d="M3.3 6.2V4.4a2.7 2.7 0 0 1 5.4 0v1.8" stroke="#5f6368" stroke-width="1.5"/></svg>',
    "star": '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#5f6368" stroke-width="1.4" stroke-linejoin="round"><path d="M8 1.8l1.9 3.9 4.3.6-3.1 3 .7 4.3L8 11.6l-3.8 2 .7-4.3-3.1-3 4.3-.6z"/></svg>',
    "menu": '<svg width="16" height="16" viewBox="0 0 16 16" fill="#474747"><circle cx="8" cy="3.2" r="1.4"/><circle cx="8" cy="8" r="1.4"/><circle cx="8" cy="12.8" r="1.4"/></svg>',
    "x": '<svg width="10" height="10" viewBox="0 0 10 10" stroke="#5f6368" stroke-width="1.4" stroke-linecap="round"><path d="M2 2l6 6M8 2L2 8"/></svg>',
    "plus": '<svg width="14" height="14" viewBox="0 0 14 14" stroke="#474747" stroke-width="1.5" stroke-linecap="round"><path d="M7 2v10M2 7h10"/></svg>',
    "globe": '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#5f6368" stroke-width="1.2"><circle cx="8" cy="8" r="6.4"/><path d="M1.6 8h12.8M8 1.6c2 2 2.6 4.2 2.6 6.4S10 12.4 8 14.4C6 12.4 5.4 10.2 5.4 8S6 3.6 8 1.6z"/></svg>',
    "search": '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#5f6368" stroke-width="1.6" stroke-linecap="round"><circle cx="6.8" cy="6.8" r="4.8"/><path d="M10.4 10.4L14 14"/></svg>',
}


def favicon_letra(letra, color="#5b3fd9"):
    """Favicon genérico: círculo de color con una letra (para pestañas de sitios propios o inventados)."""
    return (f'<span style="width:16px;height:16px;border-radius:50%;background:{color};color:#fff;font:700 10px var(--ui);'
            f'display:grid;place-items:center">{letra}</span>')


def navegador(sid, url, pagina_html, pestanas=None, activa=0, perfil="D", color_perfil="#7c5cd6"):
    """Navegador genérico estilo Chrome (sin logos ni marcas) a pantalla completa: pestañas con favicon, título y cierre,
    pestaña activa, botón +, atrás/adelante/recargar, barra con candado, estrella y avatar de perfil.
    url: lo que muestra la barra (dominio y ruta, sin https://; puede ser "" en una pestaña nueva).
    pestanas: [(titulo, favicon_html | None), ...] (por defecto una con el dominio); la activa lleva #<sid>-tt y #<sid>-fav.
    Ids: #<sid>-url (barra), #<sid>-dom (texto), #<sid>-load (barra de carga), #<sid>-page (página).
    Escribir una dirección y cargar: M.navegar(sid, t, "dominio/ruta", { sale: "#pag1", entra: "#pag2", titulo: "…" })."""
    u = _texto_plano(url)
    pestanas = pestanas or [(u.split("/")[0] or "Nueva pestaña", None)]
    tabs = ""
    for k, (tt, fav) in enumerate(pestanas):
        on = k == activa
        ids = (f' id="{sid}-tt"', f' id="{sid}-fav"') if on else ("", "")
        tabs += (f'<div class="nv-tab{" on" if on else ""}"><span class="nv-fav"{ids[1]}>{fav or NV_ICO["globe"]}</span>'
                 f'<span class="nv-tt"{ids[0]}>{tt}</span><span class="nv-x">{NV_ICO["x"]}</span></div>')
    if "/" in u:
        d, r = u.split("/", 1)
        txt = f'{d}<span class="nv-path">/{r}</span>'
    else:
        txt = u or '<span class="nv-path">Busca o escribe una dirección web</span>'
    lock = (f'<span class="nv-lock" id="{sid}-lock"><span class="nv-ic"{"" if u else " hidden"}>{NV_ICO["lock"]}</span>'
            f'<span class="nv-ic"{" hidden" if u else ""}>{NV_ICO["search"]}</span></span>')
    return (f'<div class="navegador" id="{sid}"><div class="nv-top">{LIGHTS}{tabs}<span class="nv-plus">{NV_ICO["plus"]}</span></div>'
            f'<div class="nv-bar"><span class="nv-btn">{NV_ICO["back"]}</span><span class="nv-btn">{NV_ICO["fwd"]}</span>'
            f'<span class="nv-btn">{NV_ICO["reload"]}</span>'
            f'<div class="nv-url" id="{sid}-addr">{lock}<span class="nv-dom" id="{sid}-dom">{txt}</span>'
            f'<span class="nv-dom a-dom2" id="{sid}-dom2"></span><span class="nv-star">{NV_ICO["star"]}</span>{campo_direccion(sid, u)}</div>'
            f'<span class="nv-av" style="background:{color_perfil}">{perfil}</span><span class="nv-btn">{NV_ICO["menu"]}</span>'
            f'<i class="nv-load" id="{sid}-load"></i></div>'
            f'<div class="nv-page" id="{sid}-page">{pagina_html}</div></div>')


def navegador_inicio(pid="inicio", atajos=(("Correo", "#d9653b"), ("Agenda", "#3f8f6b"), ("Docs", "#5b6ee1"), ("Notas", "#e2a535"))):
    """Pestaña nueva genérica (buscador y atajos de colores, sin marcas). Va como pagina_html de navegador()."""
    a = "".join(f'<div class="nv-atajo"><b style="background:{c}">{n[0]}</b>{n}</div>' for n, c in atajos)
    return (f'<div class="nv-inicio" id="{pid}"><div class="nv-busca">{NV_ICO["search"]}Busca o escribe una dirección web</div>'
            f'<div class="nv-atajos">{a}</div></div>')


def formulario_web(fid, titulo, campos, boton, exito=("¡Listo!", ""), subtitulo="", acento="91, 63, 217"):
    """Formulario web realista: anillo de foco, botón que se ocupa con spinner y estado de éxito.
    campos: [(clave, etiqueta, placeholder, valor), ...] → campo #<fid>-<clave> (el valor se escribe con M.campo).
    Botón #<fid>-btn; éxito #<fid>-ok. Animar: M.campo("#<fid>-<clave>", t) y M.enviar("<fid>", t).
    acento: color del botón y del foco como "r, g, b"."""
    cs = ""
    for clave, etiqueta, ph, valor in campos:
        cs += (f'<label class="wf-l">{etiqueta}</label><div class="wf-in" id="{fid}-{clave}"><span class="wf-ph">{ph}</span>'
               f'<span class="fld"><span class="fi"><span class="tw" id="{fid}-{clave}-tx">{H.escape(valor)}</span>'
               f'<span class="icaret"></span></span></span><i class="wf-ring"></i></div>')
    sub = f'<p class="wf-sub">{subtitulo}</p>' if subtitulo else ""
    ok_t, ok_s = exito
    check = ('<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" '
             'stroke-linejoin="round"><path d="M6.5 13.5l4.5 4.5 8.5-9.5"/></svg>')
    return (f'<div class="wf" id="{fid}" style="--wf-ac:{acento}"><h3>{titulo}</h3>{sub}{cs}'
            f'<div class="wf-btn" id="{fid}-btn"><span class="wf-lbl" id="{fid}-lbl">{boton}</span>'
            f'<span class="wf-busy" id="{fid}-busy"><i class="wf-spin" id="{fid}-spin"></i>Enviando…</span></div>'
            f'<div class="wf-ok" id="{fid}-ok"><i id="{fid}-check">{check}</i><b>{ok_t}</b><span>{ok_s}</span></div></div>')



# ================================================================ macOS · diálogos y Finder
def finder(sid, titulo, sidebar_sel, contenido_html, titulo2=None):
    """Finder a pantalla completa. Si titulo2 existe, queda oculto (#<sid>-t2) para cambiar de carpeta con M.on/M.off."""
    t = f'<span id="{sid}-t1">{titulo}</span>' + (f'<span id="{sid}-t2" class="h">{titulo2}</span>' if titulo2 else "")
    return (f'<div class="finder" id="{sid}"><div class="fd-bar">{LIGHTS}<span class="fd-nav">{CHEVL}{CHEVR}</span><b>{t}</b>'
            f'<span class="fd-r"><svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="#5f5f5f" stroke-width="1.5"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg></span></div>'
            f'<div class="fd-body">{finder_sidebar(sidebar_sel, sid)}<div class="fd-main" style="position:relative;padding:0">{contenido_html}</div></div></div>')


def finder_iconos(vid, items, oculto=False):
    """Vista de íconos. items: [(id, icono_html, nombre), ...]."""
    its = "".join(f'<div class="fd-item" id="{i}">{ic}<span>{n}</span></div>' for i, ic, n in items)
    return f'<div class="fv{" h" if oculto else ""}" id="{vid}" style="padding:26px 30px;display:flex;gap:20px;flex-wrap:wrap;align-content:flex-start">{its}</div>'


def finder_lista(vid, filas, oculto=False):
    """Vista de lista. filas: [(id|None, icono_html, nombre, fecha, tamaño, tipo), ...]."""
    rows = "".join(f'<div class="ls-r"{f" id={chr(34)}{i}{chr(34)}" if i else ""}><span class="ls-n">{ic}{n}</span><span>{fe}</span><span>{ta}</span><span>{ti}</span></div>'
                   for i, ic, n, fe, ta, ti in filas)
    return (f'<div class="fv{" h" if oculto else ""}" id="{vid}"><div class="ls-hd"><span class="ls-n">Nombre</span><span>Fecha de modificación</span>'
            f'<span>Tamaño</span><span>Tipo</span></div>{rows}</div>')


def mini_icono(color):
    """Ícono de app de 15px para listas de Finder."""
    return f'<span class="mini-ic" style="background:{color}"></span>'


HTML_DOC = ('<svg width="64" height="78" viewBox="0 0 64 78"><path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#cfcfcf" stroke-width="1.5"/>'
            '<path d="M43 1v15a3 3 0 003 3h15" fill="#f1f1f1" stroke="#cfcfcf" stroke-width="1.5"/><circle cx="31" cy="40" r="12" fill="none" stroke="#2b8bf5" stroke-width="2.4"/>'
            '<path d="M36 35l-3.5 7.5L26 46l3.5-7.5z" fill="#ff5f57"/><text x="31" y="68" text-anchor="middle" font-family="SF" font-weight="700" font-size="9" fill="#8a8a8a">HTML</text></svg>')


def dialogo_abrir(sid, carpeta, filas, nueva=None):
    """Panel "Abrir" de macOS (Documentos…). filas: [nombre, fecha]. nueva: (nombre, fecha) fila oculta (#<sid>-newrow)
    que aparece al crear la carpeta. Botones: #<sid>-nf (Nueva carpeta), #<sid>-abrir."""
    rows = "".join(f'<div class="op-r">{folder_svg()}<span>{n}</span><em>{f}</em></div>' for n, f in filas)
    if nueva:
        rows += f'<div class="op-r" id="{sid}-newrow">{folder_svg()}<span>{nueva[0]}</span><em>{nueva[1]}</em></div>'
    return (f'<div class="mdlg openp" id="{sid}"><div class="op-bar"><span class="fd-nav">{CHEVL}{CHEVR}</span>'
            f'<span class="op-path">{folder_svg(16)}{carpeta} <i class="ci">&#x{CI["chev-d"]};</i></span>'
            f'<span class="op-search"><svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="#8a8a8a" stroke-width="1.6"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg>Buscar</span></div>'
            f'<div class="op-body">{finder_sidebar(carpeta, sid)}<div class="op-list"><div class="op-hd"><span>Nombre</span><span>Fecha de modificación</span></div>{rows}</div></div>'
            f'<div class="op-foot"><span class="mbtn" id="{sid}-nf">Nueva carpeta</span><span style="flex:1"></span><span class="mbtn">Cancelar</span><span class="mbtn pri" id="{sid}-abrir">Abrir</span></div></div>')


def dialogo_nueva_carpeta(sid, nombre):
    """Hoja "Nueva carpeta". El nombre se escribe con M.type('#<sid>-name'); placeholder #<sid>-ph; botón #<sid>-crear."""
    return (f'<div class="mdlg newf" id="{sid}"><div class="nf-l">Nombre de la nueva carpeta:</div><div class="nf-in"><span class="nf-ph" id="{sid}-ph">carpeta sin título</span>'
            f'<span class="tw" id="{sid}-name">{nombre}</span><span class="icaret"></span></div><div class="nf-b"><span class="mbtn">Cancelar</span><span class="mbtn pri" id="{sid}-crear">Crear</span></div></div>')


def dialogo_confianza_vscode(sid, carpeta_padre="Documentos"):
    """Diálogo real de VS Code "Do you trust the authors…". Botón #<sid>-yes."""
    return (f'<div class="vdlg" id="{sid}"><div class="vd-ic">{ci("shield")}</div><div class="vd-c"><b>Do you trust the authors of the files in this folder?</b>'
            f'<p>Code provides features that may automatically execute files in this folder.</p><p>If you don\'t trust the authors of these files, we recommend to continue in restricted mode as the files may be malicious. See <span class="lnk">our docs</span> to learn more.</p>'
            f'<label><span class="cb"></span>Trust the authors of all files in the parent folder \'{carpeta_padre}\'</label>'
            f'<div class="vd-b"><div class="vbtn big" id="{sid}-yes"><b>Yes, I trust the authors</b><span>Trust folder and enable all features</span></div>'
            f'<div class="vbtn big sec"><b>No, I don\'t trust the authors</b><span>Browse folder in restricted mode</span></div></div></div></div>')


def aviso_app_internet(sid, app="Visual Studio Code", icono=None, navegador="Safari", hora="9:41"):
    """Aviso de macOS (Gatekeeper) al abrir una app descargada. Botón #<sid>-open."""
    icono = icono or app_icon("code", 64)
    return (f'<div class="gk" id="{sid}">{icono}<b>“{app}” es una app descargada de Internet. ¿Seguro que quieres abrirla?</b>'
            f'<p>{navegador} descargó esta app hoy a las {hora}. Apple la analizó y no detectó software malicioso.</p>'
            f'<div class="gk-b"><span class="mbtn">Cancelar</span><span class="mbtn pri" id="{sid}-open">Abrir</span></div></div>')


FIND_IC = '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.8"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg>'


def popover_descargas(sid, nombre, tamano, icono=None):
    """Popover de descargas de Safari: barra #<sid>-bar (animar scaleX), textos #<sid>-s1/#<sid>-s2, lupa #<sid>-find."""
    icono = icono or app_icon("code", 34).replace("appico", "appico sm")
    return (f'<div class="dlpop" id="{sid}"><div class="dl-r">{icono}<div class="dl-t"><b>{nombre}</b>'
            f'<div class="dl-bar" id="{sid}-barw"><i id="{sid}-bar"></i></div><span id="{sid}-s1">Descargando… {tamano}</span><span id="{sid}-s2" class="h">{tamano} · Completado</span></div>'
            f'<span class="pop-find" id="{sid}-find">{FIND_IC}</span></div></div>')


def menu_contextual_explorer(sid):
    """Menú de clic derecho sobre un archivo del Explorer de VS Code. "Reveal in Finder" = #<sid>-i2.
    Posicionarlo en JS antes de medir (ver M.posicionarJunto)."""
    return macmenu(sid, 0, ["New File...|", "New Folder...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-", "Find in Folder...|⌥⇧F", "-",
                            "Cut|⌘X", "Copy|⌘C", "-", "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])


# ================================================================ Claude Code (texto real v2.1.310)
RULE = "─" * 160
INSTALL_CMD = "curl -fsSL https://claude.ai/install.sh | bash"
INSTALL_CMD_WIN = "irm https://claude.ai/install.ps1 | iex"
PATH_CMD = "echo 'export PATH=\"$HOME/.local/bin:$PATH\"' &gt;&gt; ~/.zshrc &amp;&amp; source ~/.zshrc"


def salida_instalador(pid="i"):
    """Salida REAL de install.sh + `claude install` en un Mac nuevo (incluye el aviso del PATH).
    Bloques: #<pid>-o0..o3 (líneas de progreso) y #<pid>-o4 (resultado). Mostrar con M.on."""
    return (tl_("Setting up Claude Code...", "h", f"{pid}-o0") + tl_("Checking installation status...", "h", f"{pid}-o1")
            + tl_("Installing Claude Code native build latest...", "h", f"{pid}-o2") + tl_("Setting up launcher and shell integration...", "h", f"{pid}-o3")
            + f'<div class="h" id="{pid}-o4">' + tl_("") + tl_('<span style="color:#2c7a39">✔ Claude Code successfully installed!</span>')
            + tl_("") + tl_("  Version: 2.1.310") + tl_("") + tl_("  Location: ~/.local/bin/claude") + tl_("") + tl_("") + tl_("  Next: Run claude --help to get started")
            + tl_("") + tl_('<span style="color:#966c1e">⚠ Setup notes:</span>')
            + tl_('  ● Native installation exists but ~/.local/bin is not in your PATH. Run:') + tl_("")
            + tl_(f'    {PATH_CMD}') + tl_("") + tl_("") + tl_("✅ Installation complete!") + tl_("") + '</div>')


def notas_seguridad():
    return (tl_("") + tl_(' <b>Security notes:</b>') + tl_("") + tl_(" 1. Claude can make mistakes")
            + tl_('    <span style="color:#666">You should always review Claude\'s responses, especially when</span>')
            + tl_('    <span style="color:#666">running code.</span>') + tl_("")
            + tl_(" 2. Due to prompt injection risks, only use it with code you trust")
            + tl_('    <span style="color:#666">For more details see:</span>') + tl_('    <span style="color:#666">https://code.claude.com/docs/en/security</span>') + tl_("")
            + tl_(' <span style="color:#666">Press <b>Enter</b> to continue…</span>'))


def confianza_claude(ruta="/Users/dayanne/Documents/ai-challenge", pid="l"):
    """Pantalla real "Accessing workspace" (Yes, I trust this folder seleccionado)."""
    return (tl_("") + tl_(f'<span style="color:#966c1e">{RULE}</span>') + tl_(' <b style="color:#966c1e">Accessing workspace:</b>') + tl_("")
            + tl_(f' <b>{ruta}</b>') + tl_("")
            + tl_(" Quick safety check: Is this a project you created or one you trust? (Like your own code, a well-known open source project, or work from your team).")
            + tl_(" If not, take a moment to review what's in this folder first.") + tl_("")
            + tl_(" Claude Code'll be able to read, edit, and execute files here.") + tl_("")
            + tl_(' <span style="color:#666">Security guide</span>') + tl_("")
            + tl_('   No, exit', "", f"{pid}-no") + tl_('<span style="color:#5769f7"> ❯ Yes, I trust this folder</span>', "", f"{pid}-yes") + tl_("")
            + tl_(' <span style="color:#666">Enter to confirm · Esc to cancel</span>'))


def banner_claude(modelo="Opus 5.5", plan="Claude Pro", ruta="~/Documents/ai-challenge", version="2.1.310"):
    """Banner real de inicio de Claude Code (Clawd compacto)."""
    return (tl_("") + tl_(f'<span style="color:#d77757"> ▐▛███▛█ </span>  <b>Claude Code</b> <span style="color:#666">v{version}</span>')
            + tl_(f'<span style="color:#d77757">▝▜██████▀</span>  <span style="color:#666">{modelo} · {plan}</span>')
            + tl_(f'<span style="color:#d77757"> ▝▝   ▝▝ </span>  <span style="color:#666">{ruta}</span>'))


def input_box(inner, iid="", hint="? for shortcuts"):
    """Caja del prompt de Claude Code (reglas arriba/abajo, como el renderer de pantalla completa)."""
    i = f' id="{iid}"' if iid else ""
    return (f'<div class="cc-in"{i}>' + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_(inner)
            + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_(f'  <span style="color:#666">{hint}</span>') + '</div>')


def permiso_crear(pid, archivo, preview):
    """Permiso real de Claude Code para crear un archivo. preview: lista de líneas (texto plano)."""
    prev = "".join(tl_(f'  <span style="color:#8a8a8a">{i + 1:>2}</span> {H.escape(x)}') for i, x in enumerate(preview))
    return (f'<div class="h" id="{pid}">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
            + tl_(f' {archivo}') + tl_(f'<span style="color:#afafaf"> {"╌" * 120}</span>') + prev + tl_('  <span style="color:#8a8a8a"> …</span>')
            + tl_(f'<span style="color:#afafaf"> {"╌" * 120}</span>') + tl_(f' Do you want to create <b>{archivo}</b>?')
            + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>') + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
            + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + '</div>')


# ================================================================ piezas gráficas (escenas sobre fondo liso)
DOCS_DEFAULT = [("PDF", -250, 40, -8), ("JPG", -140, 70, 6), ("MP4", -30, 30, -4), ("PDF", 80, 76, 9),
                ("JPG", 190, 36, -7), ("PDF", -200, 150, 5), ("MP4", -80, 160, -10), ("JPG", 40, 150, 4), ("PDF", 160, 156, -5)]


def doc(kind, did, x, y, r):
    """Ícono de archivo (PDF/JPG/MP4) con rotación r en data-r."""
    col = {"PDF": "#d9653b", "JPG": "#3f8f6b", "MP4": "#b98a1f"}.get(kind, "#6b7078")
    return (f'<div class="doc" id="{did}" style="left:{x}px;top:{y}px" data-r="{r}"><svg width="64" height="78" viewBox="0 0 64 78">'
            f'<path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#d8d0c2" stroke-width="2"/>'
            f'<path d="M43 1v15a3 3 0 003 3h15" fill="#f1ece3" stroke="#d8d0c2" stroke-width="2"/></svg><b style="background:{col}">{kind}</b></div>')


def pile(prefix, docs=DOCS_DEFAULT):
    """Montón de archivos desordenados."""
    return "".join(doc(k, f"{prefix}{i}", x, y, r) for i, (k, x, y, r) in enumerate(docs))


def big_folder(fid, label, color, n=""):
    """Carpeta grande con contador (#<fid>-n)."""
    return (f'<div class="bfold" id="{fid}"><svg width="150" height="118" viewBox="0 0 20 16"><path d="M1 3a2 2 0 012-2h4.6l1.8 2H17a2 2 0 012 2v9a2 2 0 01-2 2H3a2 2 0 01-2-2z" fill="{color}" opacity=".75"/>'
            f'<path d="M1 5.5h18V14a2 2 0 01-2 2H3a2 2 0 01-2-2z" fill="{color}"/></svg><span>{label}</span><em id="{fid}-n">{n}</em></div>')


# ================================================================ armado de escenas y página
def pantalla(cam_id, contenido):
    """Pantalla de Mac (1536x864 lógicos, x1.25) dentro de una cámara animable (#cam_id)."""
    return f'<div class="cam" id="{cam_id}"><div class="screen"><div class="wall"></div>{contenido}</div></div>'


def escena(sid, inicio, dur, contenido, grafica=False, extra=""):
    """Clip de HyperFrames. grafica=True → fondo liso del challenge (sin puntos)."""
    return f'<section id="{sid}" class="clip scene{" paper" if grafica else ""}" data-start="{inicio}" data-duration="{dur}" data-track-index="0"{extra}>{contenido}</section>'


def pagina(cid, dur, cuerpo, timeline_js, css_extra="", ancho=1920, alto=1080, alfa=False):
    """HTML completo con el CSS del kit, GSAP, el motor y el timeline del día (todo inline).
    ancho/alto: 1920x1080 (clases) o 1080x1920 (capas de reels). alfa=True: fondo transparente (render.js --alfa)."""
    # Un día ya entregado puede congelar su versión del kit (kit_congelado/base.css y motor.js en la carpeta del día)
    # para que los cambios del kit no le muevan el aspecto al volver a renderizar.
    cong = lambda f, *r: f if os.path.exists(f) else os.path.join(KIT, *r)
    css = open(cong(os.path.join("kit_congelado", "base.css"), "estilos", "base.css"), encoding="utf-8").read()
    css += f"\nhtml, body {{ width: {ancho}px; height: {alto}px; }}\n"
    if alfa:
        css += "html, body, .scene, .paper { background: transparent !important; }\n"
    css += css_extra
    motor = open(cong(os.path.join("kit_congelado", "motor.js"), "motor", "motor.js"), encoding="utf-8").read()
    # GSAP en línea (misma versión que el CDN): la escena no depende de la red ni del DNS al renderizar
    _g = os.path.join(KIT, "recursos", "gsap-3.14.2.min.js")
    gsap_tag = ("<script>" + open(_g, encoding="utf-8").read() + "</script>") if os.path.exists(_g) \
        else '<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>'
    return f'''<!doctype html>
<html lang="es" data-resolution="{'portrait' if alto > ancho else 'landscape'}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={ancho}, height={alto}" />
<title>{cid}</title>
{gsap_tag}
<style>
{css}
</style>
</head>
<body>
<div id="root" data-composition-id="{cid}" data-start="0" data-duration="{dur}" data-width="{ancho}" data-height="{alto}">
{cuerpo}
</div>
<script>
{motor}
{timeline_js}
</script>
</body>
</html>
'''


def escribir(nombre, dur, cuerpo, css_extra="", ancho=1920, alto=1080, alfa=False):
    """Escribe <proyecto>/<nombre>.html con la escena y su coreografía escenas/<nombre>.js (cid "escena", t desde 0).
    Se llama desde escenas/<nombre>.py; el directorio de trabajo es la raíz del proyecto del día."""
    js = open(os.path.join("escenas", nombre + ".js"), encoding="utf-8").read()
    open(nombre + ".html", "w", encoding="utf-8").write(pagina("escena", dur, cuerpo, js, css_extra, ancho, alto, alfa))
    print(f"{nombre}.html listo ({dur} s)")


# componentes web (claude.ai, Google, Calendar, Gmail, íconos de apps)
from componentes_web import *  # noqa: E402,F401,F403
