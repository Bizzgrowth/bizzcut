#!/usr/bin/env python3
"""Día 1 · Tu stack IA — genera index.html (v3).

Escenas de app a pantalla completa (macOS, 1536x864 lógicos escalados x1.25 a 1080p).
Pantallas de Claude Code tomadas de capturas reales (cc_*.json, Claude Code v2.1.310).
Ejecutar: python3 build.py
"""
import html as H
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(ROOT, "captures")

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
CURSOR = lambda i: (f'<div class="cursor" id="{i}"><svg viewBox="0 0 17 25" width="17" height="25">'
                    '<path d="M1.5 1.5v19.2l4.6-4.4 3 6.8 3.1-1.3-3-6.7h6.3z" fill="#000" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/></svg></div>')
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
def menubar(sid, app, items):
    its = "".join(f'<span class="mi" id="{sid}-m{k}">{it}</span>' for k, it in enumerate(items))
    return (f'<div class="menubar"><span class="mi apple">{APPLE}</span><span class="mi b" id="{sid}-app">{app}</span>{its}'
            f'<span class="mb-r">{WIFI}{BATT}<span>sáb 24 oct&nbsp;&nbsp;9:41</span></span></div>')


VSCODE_MENUS = ["File", "Edit", "Selection", "View", "Go", "Run", "Terminal", "Window", "Help"]
SAFARI_MENUS = ["Archivo", "Edición", "Visualización", "Historial", "Marcadores", "Ventana", "Ayuda"]
FINDER_MENUS = ["Archivo", "Edición", "Visualización", "Ir", "Ventana", "Ayuda"]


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
def explorer(state, files=()):
    head = f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
    if state == "none":
        return head + (f'<div class="ex-sec">{ci("chev-d")}<b>NO FOLDER OPENED</b></div>'
                       '<div class="ex-empty"><p>You have not yet opened a folder.</p>'
                       '<div class="vbtn" id="SID-openfolder">Open Folder</div>'
                       '<p>Opening a folder will close all currently open editors. To keep them open, add a folder instead.</p>'
                       '<p>You can clone a repository locally.</p><div class="vbtn">Clone Repository</div></div>'
                       f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')
    rows = "".join(f'<div class="ex-f" id="SID-f-{n.split(".")[0]}"><i class="ci ic-html">&#x{CI["file-code"]};</i>{n}</div>' for n in files)
    return head + (f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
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


def vscode(sid, explorer_html, editor_html, tabs_html="", panel_html=None, panel_h=300, maxed=False, title="ai-challenge"):
    tabs = f'<div class="v-tabs">{tabs_html}</div>' if tabs_html else ""
    panel = ""
    if panel_html is not None:
        st = "flex:1" if maxed else f"height:{panel_h}px"
        panel = (f'<div class="v-panel" id="{sid}-panel" style="{st}"><div class="p-h"><span>PROBLEMS</span><span>OUTPUT</span><span>DEBUG CONSOLE</span>'
                 f'<span class="on">TERMINAL</span><span>PORTS</span><span class="p-r">{ci("terminal")}<em>zsh</em>{ci("add")}{ci("chev-d", "sm")}{ci("split")}{ci("trash")}{ci("ellipsis")}'
                 f'{ci("chev-d" if maxed else "chev-u")}{ci("close")}</span></div><div class="term" id="{sid}-term">{panel_html}</div></div>')
    edst = "display:none" if maxed else ""
    out = (f'<div class="vscode" id="{sid}">'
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


def safari(sid, domain, page_html, dl=False):
    dlb = f'<span class="sf-dl" id="{sid}-dl">{DLICON}<svg class="ring" viewBox="0 0 22 22"><circle id="{sid}-ring" cx="11" cy="11" r="9.5" fill="none" stroke="#0a7aff" stroke-width="2" stroke-dasharray="59.7" stroke-dashoffset="59.7" transform="rotate(-90 11 11)"/></svg></span>' if dl else ""
    return (f'<div class="safari" id="{sid}"><div class="sf-bar">{LIGHTS}<span class="sf-ic">{SIDEBAR}</span><span class="sf-nav">{CHEVL}{CHEVR}</span>'
            f'<div class="sf-addr" id="{sid}-addr"><span id="{sid}-dom">{domain}</span>{RELOAD}</div>'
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
    data = json.load(open(os.path.join(CAP, name + ".json")))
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


PROMPT = '<span class="zp">dayanne@MacBook-Pro ai-challenge %</span>'
CARET = '<span class="caret"></span>'

# ================================================================= ESCENAS
S = []

# ---------------- 01 · HOOK (0–14) · Clawd: responde vs ejecuta
FILES = [("PDF", "f1", -250, 40, -8), ("JPG", "f2", -140, 70, 6), ("MP4", "f3", -30, 30, -4), ("PDF", "f2", 80, 76, 9),
         ("JPG", "f1", 190, 36, -7), ("PDF", "f3", -200, 150, 5), ("MP4", "f1", -80, 160, -10), ("JPG", "f2", 40, 150, 4),
         ("PDF", "f3", 160, 156, -5)]


def doc(kind, did, x, y, r):
    col = {"PDF": "#d9653b", "JPG": "#3f8f6b", "MP4": "#b98a1f"}[kind]
    return (f'<div class="doc" id="{did}" style="left:{x}px;top:{y}px" data-r="{r}"><svg width="64" height="78" viewBox="0 0 64 78">'
            f'<path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#d8d0c2" stroke-width="2"/>'
            f'<path d="M43 1v15a3 3 0 003 3h15" fill="#f1ece3" stroke="#d8d0c2" stroke-width="2"/></svg><b style="background:{col}">{kind}</b></div>')


def pile(prefix):
    return "".join(doc(k, f"{prefix}{i}", x, y, r) for i, (k, _, x, y, r) in enumerate(FILES))


def big_folder(fid, label, color, n):
    return (f'<div class="bfold" id="{fid}"><svg width="150" height="118" viewBox="0 0 20 16"><path d="M1 3a2 2 0 012-2h4.6l1.8 2H17a2 2 0 012 2v9a2 2 0 01-2 2H3a2 2 0 01-2-2z" fill="{color}" opacity=".75"/>'
            f'<path d="M1 5.5h18V14a2 2 0 01-2 2H3a2 2 0 01-2-2z" fill="{color}"/></svg><span>{label}</span><em id="{fid}-n">{n}</em></div>')


S.append(f'''
<section id="s1" class="clip scene paper" data-start="0" data-duration="14" data-track-index="0">
  <div class="hookA" id="hA">
    <div class="chat">
      <div class="hq" id="h-q">¿Cómo organizo los archivos de mi computadora?</div>
      <div class="hans" id="h-a"><div class="a-ic">{burst(26, "#d97757")}</div><div>
        <p id="h-a0">Puedes organizarlos así:</p>
        <p id="h-a1">1. Crea una carpeta por tipo: PDFs, Imágenes, Videos.</p>
        <p id="h-a2">2. Mueve cada archivo a su carpeta.</p>
        <p id="h-a3">3. Repítelo cada semana.</p></div></div>
      <div class="composer" id="h-comp"><span class="ph" id="h-ph">¿En qué te ayudo hoy?</span><span class="tw" id="h-type">¿Cómo organizo los archivos de mi computadora?</span><span class="send"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M8 13V3M3.5 7.5L8 3l4.5 4.5"/></svg></span></div>
    </div>
    <div class="pileA" id="h-pileA">{pile("pa")}<div class="slow-f" id="h-slowf">{folder_svg(60, "#c9c1b2")}</div>{CURSOR("cur1")}</div>
    <div class="hlabel" id="h-lA">Responde</div>
  </div>
  <div class="hookB" id="hB">
    {spinner("h-spin", '<span id="h-t1">Thinking…</span><span id="h-t2" class="h">Organizing files…</span>')}
    <div class="clawd-wrap" id="h-cw">{clawd("ck1", 22)}</div>
    <div class="pileB">{pile("pb")}</div>
    <div class="folders">{big_folder("hf0", "PDFs", "#d9653b", 4)}{big_folder("hf1", "Imágenes", "#3f8f6b", 3)}{big_folder("hf2", "Videos", "#c9962a", 2)}</div>
    <div class="hlabel acc" id="h-lB">Ejecuta</div>
  </div>
</section>''')

# ---------------- 02 · BIENVENIDA (14–21)
S.append(f'''
<section id="s2" class="clip scene paper" data-start="14" data-duration="7" data-track-index="0">
  <div class="layer" id="s2-a" style="gap:30px">
    <div class="kicker" id="s2-k">AI CHALLENGE · 30 DÍAS</div>
    <div class="big" id="s2-t">Día 1 · <span class="accent">Tu stack IA</span></div>
    <div class="days-wrap"><div class="days" id="s2-days">{"".join(f'<div class="day" id="d{k}">{k}</div>' for k in range(1, 31))}</div>
      <div class="clawd-day" id="s2-cw">{clawd("ck2", 9)}</div></div>
  </div>
</section>''')

# ---------------- 03 · TU STACK (21–35)
st_cards = [("c0", app_icon("code", 150), "IDE", "VS Code", "Mesa de trabajo"),
            ("c1", app_icon("terminal", 150), "Terminal", "zsh", "Los fogones"),
            ("c2", app_icon("claude", 150), "App", "Claude", "El teléfono"),
            ("c3", f'<div class="chef">{clawd("ck3", 14, hat=True)}</div>', "LLM", "Claude", "El chef")]
cards_html = "".join(f'<div class="st" id="{i}"><div class="st-ic">{ic}</div><div class="st-t">{t}</div><div class="st-s">{s}</div><div class="st-a" id="{i}-a">{a}</div></div>'
                     for i, ic, t, s, a in st_cards)
S.append(f'''
<section id="s3" class="clip scene paper" data-start="21" data-duration="14" data-track-index="0">
  <div class="layer" id="s3-a">
    <div class="st-row">{cards_html}</div>
    <div class="st-groups"><div class="grp g-on" id="g0"><i></i><span>Construir</span></div><div class="grp g-off" id="g1"><i></i><span>Conversar</span></div><div class="grp g-none"></div></div>
  </div>
</section>''')

# ---------------- 04 · DESCARGA VS CODE (35–49)
VSS_PAGE = '<img class="shot" id="vss-img" src="assets/vscode-site.png" alt=""/><div class="hot" id="vss-btn" style="left:593px;top:334px;width:350px;height:52px"></div>'
DL_POP = (f'<div class="dlpop" id="s4-pop"><div class="dl-r">{app_icon("code", 34).replace("appico", "appico sm")}<div class="dl-t"><b>VSCode-darwin-universal.zip</b>'
          f'<div class="dl-bar"><i id="s4-bar"></i></div><span id="s4-dls">215,4 MB</span></div></div></div>')
FINDER = (f'<div class="finder" id="s4-finder"><div class="fd-bar">{LIGHTS}<span class="fd-nav">{CHEVL}{CHEVR}</span><b><span id="s4-tt1">Descargas</span><span id="s4-tt2" class="h">Aplicaciones</span></b>'
          f'<span class="fd-r"><svg width="16" height="14" viewBox="0 0 16 14" fill="#5f5f5f"><rect width="4" height="4" rx="1"/><rect x="6" width="4" height="4" rx="1"/><rect x="12" width="4" height="4" rx="1"/><rect y="6" width="4" height="4" rx="1"/><rect x="6" y="6" width="4" height="4" rx="1"/><rect x="12" y="6" width="4" height="4" rx="1"/></svg>{SHARE}'
          f'<svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="#5f5f5f" stroke-width="1.5"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg></span></div>'
          f'<div class="fd-body">{finder_sidebar("Descargas", "s4")}<div class="fd-main"><div class="fd-item" id="s4-app">{app_icon("code", 72)}<span>Visual Studio Code</span></div></div></div></div>')
S.append(f'''
<section id="s4" class="clip scene" data-start="35" data-duration="14" data-track-index="0">
  <div class="cam" id="cam4"><div class="screen">
    <div class="wall"></div>
    {menubar("s4", "Safari", SAFARI_MENUS)}
    <div class="app">{safari("sf4", "code.visualstudio.com", VSS_PAGE, dl=True)}</div>
    {DL_POP}
    <div id="s4-mbf">{menubar("s4f", "Finder", FINDER_MENUS)}</div>
    <div class="app" id="s4-fapp">{FINDER}</div>
    <div class="ghost" id="s4-ghost">{app_icon("code", 72)}</div>
    {CURSOR("cur4")}
  </div></div>
</section>''')

# ---------------- 05 · CARPETA + TERMINAL (49–65)
OPEN_PANEL = (f'<div class="mdlg openp" id="s5-open"><div class="op-bar"><span class="fd-nav">{CHEVL}{CHEVR}</span>'
              f'<span class="op-path">{folder_svg(16)}Documentos <i class="ci">&#x{CI["chev-d"]};</i></span>'
              f'<span class="op-search"><svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="#8a8a8a" stroke-width="1.6"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg>Buscar</span></div>'
              f'<div class="op-body">{finder_sidebar("Documentos", "s5")}<div class="op-list"><div class="op-hd"><span>Nombre</span><span>Fecha de modificación</span></div>'
              f'<div class="op-r">{folder_svg()}<span>Facturas 2026</span><em>12 oct 2026, 10:14</em></div>'
              f'<div class="op-r">{folder_svg()}<span>Fotos del negocio</span><em>3 oct 2026, 18:02</em></div>'
              f'<div class="op-r" id="s5-newrow">{folder_svg()}<span>ai-challenge</span><em>Hoy, 9:42</em></div></div></div>'
              f'<div class="op-foot"><span class="mbtn" id="s5-nf">Nueva carpeta</span><span style="flex:1"></span><span class="mbtn">Cancelar</span><span class="mbtn pri" id="s5-abrir">Abrir</span></div></div>')
NEWF = (f'<div class="mdlg newf" id="s5-nd"><div class="nf-l">Nombre de la nueva carpeta:</div><div class="nf-in"><span class="nf-ph" id="s5-ph">carpeta sin título</span>'
        f'<span class="tw" id="s5-name">ai-challenge</span><span class="icaret"></span></div><div class="nf-b"><span class="mbtn">Cancelar</span><span class="mbtn pri" id="s5-crear">Crear</span></div></div>')
TRUST = (f'<div class="vdlg" id="s5-trust"><div class="vd-ic">{ci("shield")}</div><div class="vd-c"><b>Do you trust the authors of the files in this folder?</b>'
         f'<p>Code provides features that may automatically execute files in this folder.</p><p>If you don\'t trust the authors of these files, we recommend to continue in restricted mode as the files may be malicious. See <span class="lnk">our docs</span> to learn more.</p>'
         f'<label><span class="cb"></span>Trust the authors of all files in the parent folder \'Documentos\'</label>'
         f'<div class="vd-b"><div class="vbtn big" id="s5-yes"><b>Yes, I trust the authors</b><span>Trust folder and enable all features</span></div>'
         f'<div class="vbtn big sec"><b>No, I don\'t trust the authors</b><span>Browse folder in restricted mode</span></div></div></div></div>')
S.append(f'''
<section id="s5" class="clip scene" data-start="49" data-duration="16" data-track-index="0">
  <div class="cam" id="cam5"><div class="screen">
    <div class="wall"></div>
    {menubar("s5", "Code", VSCODE_MENUS)}
    <div class="app" id="s5-a1">{vscode("v5a", explorer("none"), WELCOME, f'<div class="v-tab on">{CODE_ICON}Welcome{ci("close")}</div>')}</div>
    <div class="app" id="s5-a2">{vscode("v5b", explorer("folder"), WELCOME, f'<div class="v-tab on">{CODE_ICON}Welcome{ci("close")}</div>', panel_html=tl_(PROMPT + " " + CARET), panel_h=250)}</div>
    <div class="dim" id="s5-dim"></div>
    {OPEN_PANEL}{NEWF}{TRUST}
    {macmenu("s5-tm", 0, ["New Terminal|⌃⇧`", "Split Terminal|⌘\\", "-", "Run Task...|", "Run Build Task...|⇧⌘B", "-", "Configure Tasks...|"])}
    {CURSOR("cur5")}
  </div></div>
</section>''')

# ---------------- 06 · INSTALAR CLAUDE CODE (65–83)
INSTALL_CMD = "curl -fsSL https://claude.ai/install.sh | bash"
PATH_CMD = "echo 'export PATH=\"$HOME/.local/bin:$PATH\"' &gt;&gt; ~/.zshrc &amp;&amp; source ~/.zshrc"
INSTALL = (tl_(f'{PROMPT} <span class="paste" id="i-c1">{INSTALL_CMD}</span><span class="caret" id="i-k1"></span>')
           + tl_("Setting up Claude Code...", "h", "i-o0")
           + tl_("Checking installation status...", "h", "i-o1")
           + tl_("Installing Claude Code native build latest...", "h", "i-o2")
           + tl_("Setting up launcher and shell integration...", "h", "i-o3")
           + '<div class="h" id="i-o4">'
           + tl_("") + tl_('<span style="color:#2c7a39">✔ Claude Code successfully installed!</span>')
           + tl_("") + tl_("  Version: 2.1.310") + tl_("") + tl_("  Location: ~/.local/bin/claude") + tl_("") + tl_("") + tl_("  Next: Run claude --help to get started")
           + tl_("") + tl_('<span style="color:#966c1e">⚠ Setup notes:</span>')
           + tl_('  ● Native installation exists but ~/.local/bin is not in your PATH. Run:') + tl_("")
           + tl_(f'    {PATH_CMD}') + tl_("") + tl_("") + tl_("✅ Installation complete!") + tl_("") + '</div>'
           + tl_(f'{PROMPT} <span class="paste" id="i-c2">{PATH_CMD}</span><span class="caret" id="i-k2"></span>', "h", "i-p2")
           + tl_(f'{PROMPT} <span class="caret"></span>', "h", "i-p3"))
OS_CARDS = "".join(f'<div class="os{" on" if i == 0 else ""}" id="os{i}"><div class="os-l"><b>{n}</b><span>{w}</span></div><code>{c}</code></div>'
                   for i, (n, w, c) in enumerate([("macOS", "Terminal", INSTALL_CMD), ("Linux", "Terminal", INSTALL_CMD),
                                                   ("Windows", "PowerShell", "irm https://claude.ai/install.ps1 | iex")]))
S.append(f'''
<section id="s6" class="clip scene" data-start="65" data-duration="18" data-track-index="0">
  <div class="cam" id="cam6"><div class="screen">
    <div class="wall"></div>
    {menubar("s6", "Code", VSCODE_MENUS)}
    <div class="app">{vscode("v6", explorer("folder"), WELCOME, f'<div class="v-tab on">{CODE_ICON}Welcome{ci("close")}</div>', panel_html=INSTALL, panel_h=560)}</div>
  </div></div>
  <div class="paperbg" id="s6-p"><div class="layer" id="s6-a" style="gap:44px">
    <div class="h2">Instala <span class="accent">Claude Code</span></div>
    <div class="os-col">{OS_CARDS}</div>
  </div></div>
</section>''')

# ---------------- 07 · LOGIN (83–106)
CODE = "Tq8mKx3vR7LpZ2nWc9YbHf4sJd6Ga1Ue5Xo0Ni#7Fh2Kq9LmP4zXc8VbN3sRt"
SUBS_PATH = (("/tmp/claude-1000/-home-dikay-Documentos-ai-challenge/4daadc4d-e72a-47a2-ad38-43af01517f9f/scratchpad/ai-challenge", "~/ai-challenge"),)
T_THEME0 = term_screen("cc_01_start", (0, 38))
T_THEME1 = term_screen("cc_02_down", (0, 38))
T_LOGIN = term_screen("cc_03_after_theme", (0, 26))
T_URL = term_screen("cc_04_after_enter2", (0, 26))
T_URL = T_URL.replace("Paste code here if prompted &gt;", f'Paste code here if prompted &gt; <span class="paste" id="l-code">{CODE}</span><span class="caret"></span>')
T_OK = tl_("") + tl_('<span style="color:#2c7a39">Login successful. Press <b>Enter</b> to continue…</span>')
T_SEC = (tl_("") + tl_(' <b>Security notes:</b>') + tl_("") + tl_(" 1. Claude can make mistakes")
         + tl_('    <span style="color:#666">You should always review Claude\'s responses, especially when</span>')
         + tl_('    <span style="color:#666">running code.</span>') + tl_("")
         + tl_(" 2. Due to prompt injection risks, only use it with code you trust")
         + tl_('    <span style="color:#666">For more details see:</span>') + tl_('    <span style="color:#666">https://code.claude.com/docs/en/security</span>') + tl_("")
         + tl_(' <span style="color:#666">Press <b>Enter</b> to continue…</span>'))
RULE = "─" * 160
T_TRUST = (tl_("") + tl_(f'<span style="color:#966c1e">{RULE}</span>') + tl_(' <b style="color:#966c1e">Accessing workspace:</b>') + tl_("")
           + tl_(' <b>/Users/dayanne/Documents/ai-challenge</b>') + tl_("")
           + tl_(" Quick safety check: Is this a project you created or one you trust? (Like your own code, a well-known open source project, or work from your team).")
           + tl_(" If not, take a moment to review what's in this folder first.") + tl_("")
           + tl_(" Claude Code'll be able to read, edit, and execute files here.") + tl_("")
           + tl_(' <span style="color:#666">Security guide</span>') + tl_("")
           + tl_('   No, exit', "", "l-no") + tl_('<span style="color:#5769f7"> ❯ Yes, I trust this folder</span>', "", "l-yes") + tl_("")
           + tl_(' <span style="color:#666">Enter to confirm · Esc to cancel</span>'))
BANNER = (tl_("") + tl_('<span style="color:#d77757"> ▐▛███▛█ </span>  <b>Claude Code</b> <span style="color:#666">v2.1.310</span>')
          + tl_('<span style="color:#d77757">▝▜██████▀</span>  <span style="color:#666">Opus 5.5 · Claude Pro</span>')
          + tl_('<span style="color:#d77757"> ▝▝   ▝▝ </span>  <span style="color:#666">~/Documents/ai-challenge</span>'))


def input_box(inner, iid="", hint="? for shortcuts"):
    i = f' id="{iid}"' if iid else ""
    return (f'<div class="cc-in"{i}>' + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_(inner)
            + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_(f'  <span style="color:#666">{hint}</span>') + '</div>')


LOGIN = (tl_(f'{PROMPT} <span class="tw" id="l-cl">claude</span><span class="caret" id="l-k0"></span>', "", "l-p0")
         + f'<div class="scr h" id="l-s1">{T_THEME0}</div><div class="scr h" id="l-s2">{T_THEME1}</div>'
         + f'<div class="scr h" id="l-s3">{T_LOGIN}</div><div class="scr h" id="l-s4">{T_URL}<div class="h" id="l-ok">{T_OK}</div></div>'
         + f'<div class="scr h" id="l-s5">{T_SEC}</div><div class="scr h" id="l-s6">{T_TRUST}</div>'
         + f'<div class="scr h full" id="l-s7">{BANNER}<div style="flex:1"></div>{input_box(chr(10094) + " " + "<span style=\"color:#8a8a8a\">Try &quot;crea una página web para mi negocio&quot;</span>")}</div>')
AUTH_PAGE = (f'<div class="cai"><div class="cai-top">{burst(22, "#d97757")}<span class="cai-w">Claude</span></div>'
             f'<div class="cai-card" id="l-auth"><div class="cai-logos"><span class="cai-lg">{burst(26, "#fff")}</span><span class="cai-dots">· · ·</span><span class="cai-lg term">&gt;_</span></div>'
             f'<h1>Claude Code would like to connect to your Claude account</h1>'
             f'<div class="cai-acc"><span class="av">D</span><div><b>Dayanne</b><span>Claude Pro</span></div></div>'
             f'<div class="cai-l"><p>This will allow Claude Code to:</p><p>{ci("check")} Access your Claude profile</p><p>{ci("check")} Use Claude with your subscription</p></div>'
             f'<div class="cai-btn" id="l-authorize">Authorize</div><div class="cai-btn2">Decline</div></div>'
             f'<div class="cai-card" id="l-codecard"><h1>Authentication Code</h1><p class="cai-p">Paste this into Claude Code to finish signing in:</p>'
             f'<div class="cai-code">{CODE}</div><div class="cai-btn" id="l-copy"><span id="l-cp1">Copy Code</span><span id="l-cp2">{ci("check")} Copied</span></div></div></div>')
S.append(f'''
<section id="s7" class="clip scene" data-start="83" data-duration="23" data-track-index="0">
  <div class="cam" id="cam7"><div class="screen">
    <div class="wall"></div>
    <div id="s7-mbc">{menubar("s7c", "Code", VSCODE_MENUS)}</div>
    <div class="app">{vscode("v7", explorer("folder"), "", "", panel_html=LOGIN, maxed=True)}</div>
    <div id="s7-mbs">{menubar("s7s", "Safari", SAFARI_MENUS)}</div>
    <div class="app" id="s7-sf">{safari("sf7", '<span id="dom1">claude.com</span><span id="dom2" class="h">platform.claude.com</span>', AUTH_PAGE)}</div>
    {CURSOR("cur7")}
  </div></div>
</section>''')

# ---------------- 08 · DEMO (106–129)
ASK = "Crea una página web para mi negocio. Me llamo Laura y hago repostería. Que se vea moderna y tenga un botón de WhatsApp."
HTML_SRC = [
    ('<span class="k">&lt;!DOCTYPE</span> <span class="a">html</span><span class="k">&gt;</span>'),
    ('<span class="k">&lt;html</span> <span class="a">lang</span>=<span class="s">"es"</span><span class="k">&gt;</span>'),
    ('<span class="k">&lt;head&gt;</span>'),
    ('  <span class="k">&lt;meta</span> <span class="a">charset</span>=<span class="s">"UTF-8"</span><span class="k">&gt;</span>'),
    ('  <span class="k">&lt;title&gt;</span>Dulce Laura · Repostería artesanal<span class="k">&lt;/title&gt;</span>'),
    ('  <span class="k">&lt;style&gt;</span>'),
    ('    <span class="k">:root</span> { <span class="a">--crema</span>: <span class="s">#fff8f1</span>; <span class="a">--cacao</span>: <span class="s">#5b3a29</span>; }'),
    ('    <span class="k">body</span> { <span class="a">margin</span>: <span class="s">0</span>; <span class="a">font-family</span>: <span class="s">system-ui</span>; }'),
    ('    <span class="k">.hero</span> { <span class="a">padding</span>: <span class="s">96px 8%</span>; <span class="a">background</span>: <span class="s">var(--crema)</span>; }'),
    ('    <span class="k">.btn-wa</span> { <span class="a">background</span>: <span class="s">#25d366</span>; <span class="a">border-radius</span>: <span class="s">999px</span>; }'),
    ('  <span class="k">&lt;/style&gt;</span>'),
    ('<span class="k">&lt;/head&gt;</span>'),
    ('<span class="k">&lt;body&gt;</span>'),
    ('  <span class="k">&lt;section</span> <span class="a">class</span>=<span class="s">"hero"</span><span class="k">&gt;</span>'),
    ('    <span class="k">&lt;h1&gt;</span>Postres hechos a mano, con amor.<span class="k">&lt;/h1&gt;</span>'),
    ('    <span class="k">&lt;a</span> <span class="a">class</span>=<span class="s">"btn-wa"</span> <span class="a">href</span>=<span class="s">"https://wa.me/..."</span><span class="k">&gt;</span>Escríbeme por WhatsApp<span class="k">&lt;/a&gt;</span>'),
]
CODE_ED = '<div class="code">' + "".join(f'<div class="cl"><span class="ln">{i + 1}</span><span>{l}</span></div>' for i, l in enumerate(HTML_SRC)) + '</div>'
PERM_PREVIEW = "".join(tl_(f'  <span style="color:#8a8a8a">{i + 1:>2}</span> {H.escape(x)}') for i, x in enumerate(
    ['<!DOCTYPE html>', '<html lang="es">', '<head>', '  <meta charset="UTF-8">', '  <title>Dulce Laura · Repostería artesanal</title>']))
DEMO = (BANNER
        + tl_(f'<span class="umsg">❯ {ASK}</span>', "h", "d-u")
        + tl_("", "h", "d-sp0")
        + tl_('● Voy a crear la página de tu negocio en un solo archivo, index.html.', "h", "d-r0")
        + tl_("", "h", "d-sp1")
        + tl_('<span id="d-dot" style="color:#8a8a8a">●</span> <b>Write</b>(index.html)', "h", "d-r1")
        + f'<div class="h" id="d-perm">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
        + tl_(' index.html') + tl_(f'<span style="color:#afafaf"> {"╌" * 120}</span>') + PERM_PREVIEW + tl_('  <span style="color:#8a8a8a"> …</span>')
        + tl_(f'<span style="color:#afafaf"> {"╌" * 120}</span>') + tl_(' Do you want to create <b>index.html</b>?')
        + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>') + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
        + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + '</div>'
        + tl_('  <span style="color:#8a8a8a">└  Wrote 142 lines to index.html</span>', "h", "d-r2")
        + tl_("", "h", "d-sp2")
        + tl_('● Listo. Creé <b>index.html</b> con tu página: portada, botón de WhatsApp y tus productos.', "h", "d-r3")
        + tl_('  Ábrela en tu navegador para verla.', "h", "d-r4")
        + '<div style="flex:1"></div>'
        + f'<div class="h" id="d-spin">{tl_(spinner("d-sp", "Thinking… <span style=\"color:#8a8a8a\">(esc to interrupt)</span>"))}</div>'
        + input_box(f'❯ <span class="tw" id="d-ask">{ASK}</span><span class="caret"></span>', "d-in"))
SITE = ('<div class="site" id="site"><div class="s-nav"><b>Dulce Laura</b><span>Inicio</span><span>Productos</span><span>Pedidos</span><span class="s-cta">Haz tu pedido</span></div>'
        '<div class="s-hero"><div class="s-hl"><div class="s-k">REPOSTERÍA ARTESANAL · BOGOTÁ</div><h1>Postres hechos a mano, con amor.</h1>'
        '<p>Tortas, cupcakes y mesas dulces por encargo para tus momentos especiales.</p>'
        '<div class="s-wa" id="s-wa"><svg width="22" height="22" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 00-8.7 15l-1.3 5 5.1-1.3A10 10 0 1012 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.2.5.1.6 0l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.1.1.7-.1 1.3z"/></svg>Escríbeme por WhatsApp</div></div>'
        '<div class="s-img"><div class="s-plate"></div><div class="s-cake"><i></i><i></i><i></i></div></div></div>'
        '<div class="s-sec"><h2>Lo más pedido</h2><div class="s-cards">'
        '<div><span class="s-dot" style="background:#f6c9b0"></span><b>Tortas de celebración</b><p>Desde $85.000 · 12 porciones</p></div>'
        '<div><span class="s-dot" style="background:#f3d9a4"></span><b>Cupcakes surtidos</b><p>Cajas de 6 y 12 unidades</p></div>'
        '<div><span class="s-dot" style="background:#cfe5d6"></span><b>Mesas dulces</b><p>Para cumpleaños y eventos</p></div></div></div>'
        '<div class="s-foot"><div><b>Dulce Laura</b><p>Repostería artesanal hecha en casa · Bogotá</p></div><div><p>Pedidos con 48 horas de anticipación</p><p>WhatsApp +57 300 123 4567 · @dulcelaura</p></div></div></div>')
HTML_DOC = ('<svg width="64" height="78" viewBox="0 0 64 78"><path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#cfcfcf" stroke-width="1.5"/>'
            '<path d="M43 1v15a3 3 0 003 3h15" fill="#f1f1f1" stroke="#cfcfcf" stroke-width="1.5"/><circle cx="31" cy="40" r="12" fill="none" stroke="#2b8bf5" stroke-width="2.4"/>'
            '<path d="M36 35l-3.5 7.5L26 46l3.5-7.5z" fill="#ff5f57"/><text x="31" y="68" text-anchor="middle" font-family="SF" font-weight="700" font-size="9" fill="#8a8a8a">HTML</text></svg>')
F8 = (f'<div class="finder"><div class="fd-bar">{LIGHTS}<span class="fd-nav">{CHEVL}{CHEVR}</span><b>ai-challenge</b>'
      f'<span class="fd-r"><svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="#5f5f5f" stroke-width="1.5"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg></span></div>'
      f'<div class="fd-body">{finder_sidebar("Documentos", "s8f")}<div class="fd-main"><div class="fd-item" id="s8-html">{HTML_DOC}<span>index.html</span></div></div></div></div>')
CTX = macmenu("s8-ctx", 0, ["New File...|", "New Folder...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-", "Find in Folder...|⌥⇧F", "-",
                            "Cut|⌘X", "Copy|⌘C", "-", "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])
S.append(f'''
<section id="s8" class="clip scene" data-start="106" data-duration="23" data-track-index="0">
  <div class="cam" id="cam8"><div class="screen">
    <div class="wall"></div>
    <div id="s8-mbc">{menubar("s8c", "Code", VSCODE_MENUS)}</div>
    <div class="app" id="s8-v1">{vscode("v8", explorer("folder", ["index.html"]), '<div class="ed-stack"><div id="v8-wm">' + WATERMARK + '</div><div id="v8-code">' + CODE_ED + '</div></div>', f'<div class="v-tab on" id="v8-tab"><i class="ci ic-html">&#x{CI["file-code"]};</i>index.html{ci("close")}</div>', panel_html=DEMO, panel_h=520)}</div>
    {CTX}
    <div id="s8-mbf">{menubar("s8f", "Finder", FINDER_MENUS)}</div>
    <div class="app" id="s8-fd">{F8}</div>
    <div id="s8-mbs">{menubar("s8s", "Safari", SAFARI_MENUS)}</div>
    <div class="app" id="s8-sf">{safari("sf8", "file:///Users/dayanne/Documents/ai-challenge/index.html", SITE)}</div>
    {CURSOR("cur8")}
  </div></div>
</section>''')

# ---------------- 09 · RETO + DÍA 2 (129–139)
S.append(f'''
<section id="s9" class="clip scene paper" data-start="129" data-duration="10" data-track-index="0">
  <div class="layer" id="s9-a" style="gap:46px">
    <div class="kicker">RETO DEL DÍA 1</div>
    <div class="todo-wrap"><div class="todo">
      <div class="todo-row" id="t0"><div class="box"><div class="fill" id="f0">{ci("check")}</div></div>Instala tu stack</div>
      <div class="todo-row" id="t1"><div class="box"><div class="fill" id="f1">{ci("check")}</div></div>Crea tu página con un prompt</div>
      <div class="todo-row" id="t2"><div class="box"><div class="fill" id="f2">{ci("check")}</div></div>Comparte tu captura&nbsp;<span class="accent">#Día1</span></div>
    </div><div class="todo-cl" id="s9-cw">{clawd("ck9", 11)}</div></div>
  </div>
  <div class="layer" id="s9-b" style="gap:28px">
    <div class="kicker ghostk">PRÓXIMA CLASE</div>
    <div class="big" id="s9-l1" style="font-size:140px">Día 2</div>
    <div class="sub" id="s9-l2">Conectores, <span class="accent">MCP</span> y APIs</div>
  </div>
</section>''')

# ---------------- 10 · PROMO (139–141)
S.append(f'''
<section id="s10" class="clip scene paper" data-start="139" data-duration="2" data-track-index="0" data-hold>
  <div class="promo">
    <div class="pr-l"><div class="kicker">AI CHALLENGE · 30 DÍAS</div><div class="big pr-d">Día 1</div><div class="big pr-t">Tu stack <span class="accent">IA</span></div>
      <div class="sub" style="text-align:left">VS Code · Terminal · Claude Code</div></div>
    <div class="pr-r">{clawd("ck10", 30)}</div>
  </div>
</section>''')

css = open(os.path.join(ROOT, "style.css")).read()
js = open(os.path.join(ROOT, "timeline.js")).read()
open(os.path.join(ROOT, "index.html"), "w").write(f'''<!doctype html>
<html lang="es" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>Día 1 · Tu stack IA</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
{css}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="141" data-width="1920" data-height="1080">
{"".join(S)}
</div>
<script>
{js}
</script>
</body>
</html>
''')
print("index.html listo")
