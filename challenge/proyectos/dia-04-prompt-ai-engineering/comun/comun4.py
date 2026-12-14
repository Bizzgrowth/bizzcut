# Piezas compartidas del Día 4 v2 (apoyos que encajan con lo que Dayanne grabó el 31 oct 2026).
# Uso en una escena:  from comun4 import *   (después del import del kit)
# - VS Code **oscuro** (Dark Modern, como el de su Mac, igual que el Día 3 publicado), carpeta "BizzGrowth"
# - Chrome claro · barra de menú en español, "vie 30 oct"
# - Claude Code en la terminal oscura: cc_user / cc_tool / cc_txt (textos reales: capturas/corridas/v2_runN.txt)
# - Propuestas reales (capturas de las páginas que generó Claude): pagina_img()
# - Colores de las cinco piezas del prompt: PIEZA
import html as H
import os

from componentes import ci, LIGHTS, menubar, vscode, tl_, spinner  # noqa: F401

FECHA, HORA = "vie 30 oct", "3:12 p. m."
CODE_MENUS = ["Archivo", "Editar", "Selección", "Ver", "Ir", "Ejecutar", "Terminal", "Ventana", "Ayuda"]
CHROME_MENUS = ["Archivo", "Edición", "Visualización", "Historial", "Favoritos", "Perfiles", "Pestaña", "Ventana", "Ayuda"]
CARPETA = "BizzGrowth"
RUTA = "~/Documents/BizzGrowth"
DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bizzgrowth")

# Paleta de las gráficas (fondo #f6f3ec, tinta #1e2229) y acentos del día
ACENTO, LILA = "#5a63e8", "#eceeff"          # periwinkle BizzGrowth, oscurecido para fondo claro
VERDE, ROJO, AMBAR, CLAWD = "#3f8f6b", "#d6336c", "#d98a1c", "#d77757"
# una pieza, un color (los mismos de la v1 del Día 4)
PIEZA = {"rol": ("Rol", "#d9653b"), "contexto": ("Contexto", "#3f8f6b"), "tarea": ("Tarea", "#7a5aa6"),
         "formato": ("Formato", "#2b7a8c"), "limites": ("Límites", "#5a6270"), "ejemplo": ("Ejemplo", "#b0893a"),
         "oro": ("", "#e2a535")}

# Capturas reales (3072 px de ancho = 1536 lógicos ×2, página completa)
PROPUESTA_CM = "assets/bg_propuesta-casa-marea.png"     # 3072 × 13694
PROPUESTA_AC = "assets/bg_propuesta-academia.png"
PROPUESTA_RAPIDA = "assets/propuesta-rapida.png"       # vista previa de markdown de la propuesta "rápida" (run0)


def leer(rel):
    return open(os.path.join(DATOS, rel), encoding="utf-8").read()


def barra(sid, app="Code"):
    return menubar(sid, app, CODE_MENUS if app == "Code" else CHROME_MENUS, fecha=FECHA, hora=HORA)


# ================================================================ VS Code oscuro
def vscode_dk(sid, explorer_html, editor_html, tabs_html="", panel_html=None, panel_h=300, maxed=False):
    return vscode(sid, explorer_html, editor_html, tabs_html, panel_html, panel_h, maxed, title=CARPETA).replace(
        'class="vscode"', 'class="vscode dk"', 1)


def _ico(nombre):
    if nombre.endswith(".md"):
        return '<i class="fic md">M↓</i>'
    if nombre.endswith(".csv"):
        return '<i class="fic csv">▦</i>'
    if nombre.endswith(".html"):
        return '<i class="fic htm">&lt;&gt;</i>'
    return '<i class="fic">•</i>'


def arbol(sid, items, carpeta=CARPETA):
    """Explorador con subcarpetas. items: (nivel, nombre, id) — nombre terminado en "/" = carpeta abierta.
    Cada fila es #<sid>-<id>; para que aparezca después, ponle clase "h" con el 4.º elemento: (nivel, nombre, id, True)."""
    filas = ""
    for it in items:
        nivel, nombre, fid = it[:3]
        oculto = " h" if len(it) > 3 and it[3] else ""
        pad = 10 + nivel * 12
        if nombre.endswith("/"):
            filas += (f'<div class="ar-f dir{oculto}" id="{sid}-{fid}" style="padding-left:{pad}px">'
                      f'{ci("chev-d")}<span>{nombre[:-1]}</span></div>')
        else:
            filas += (f'<div class="ar-f{oculto}" id="{sid}-{fid}" style="padding-left:{pad + 16}px">'
                      f'{_ico(nombre)}<span>{nombre}</span></div>')
    return (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
            f'<div class="ex-sec on">{ci("chev-d")}<b>{carpeta.upper()}</b></div>'
            f'<div class="ar">{filas}</div>'
            f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div>'
            f'<div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


def tab(nombre, on=False, tid=""):
    i = f' id="{tid}"' if tid else ""
    return f'<div class="v-tab{" on" if on else ""}"{i}>{_ico(nombre)}{nombre}{ci("close")}</div>'


def md_editor(eid, texto, desde=1):
    """Editor de Markdown con resaltado sencillo (títulos, negritas, código, tablas). #<eid>-L<n> = línea n."""
    filas = ""
    for k, ln in enumerate(texto.split("\n"), start=desde):
        x = H.escape(ln)
        if x.startswith("#"):
            x = f'<span class="mh">{x}</span>'
        elif x.startswith("---") or x.startswith("|"):
            x = f'<span class="mt">{x}</span>'
        else:
            import re
            x = re.sub(r"\*\*(.+?)\*\*", r'<span class="mb">**\1**</span>', x)
            x = re.sub(r"`(.+?)`", r'<span class="mc">`\1`</span>', x)
            x = re.sub(r"^(\s*)(- |\d+\. )", r'\1<span class="ml">\2</span>', x)
            x = re.sub(r"^(name|description|tools|model):", r'<span class="mk">\1</span>:', x)
        filas += f'<div class="cl" id="{eid}-L{k}"><span class="ln">{k}</span><span>{x or " "}</span></div>'
    return f'<div class="code md" id="{eid}">{filas}</div>'


def csv_editor(eid, texto):
    filas = ""
    cols = ["#9cdcfe", "#ce9178", "#dcdcaa", "#4ec9b0", "#c586c0", "#d7ba7d", "#569cd6", "#b5cea8", "#f48771", "#9cdcfe", "#ce9178"]
    for k, ln in enumerate(texto.strip().split("\n"), start=1):
        partes = ln.split(",")
        x = '<span class="cm">,</span>'.join(f'<span style="color:{cols[i % len(cols)]}">{H.escape(p)}</span>' for i, p in enumerate(partes))
        filas += f'<div class="cl" id="{eid}-L{k}"><span class="ln">{k}</span><span>{x}</span></div>'
    return f'<div class="code md" id="{eid}">{filas}</div>'


# ================================================================ Claude Code (terminal oscura)
def cc_banner(version="2.1.310", modelo="Opus 5.5 · Claude Max"):
    return (tl_("") + tl_(f'<span class="cco"> ▐▛███▛█ </span>  <b>Claude Code</b> <span class="ccg">v{version}</span>')
            + tl_(f'<span class="cco">▝▜██████▀</span>  <span class="ccg">{modelo}</span>')
            + tl_(f'<span class="cco"> ▝▝   ▝▝ </span>  <span class="ccg">{RUTA}</span>') + tl_(""))


def cc_user(uid, texto, oculto=True):
    """Mensaje del usuario ya enviado (fondo gris como el CLI)."""
    return f'<div class="ccu{" h" if oculto else ""}" id="{uid}"><span class="ccg">❯</span> {texto}</div>'


def cc_tool(tid, nombre, arg, res=None, oculto=True, punto="verde"):
    """⏺ Herramienta(arg) + ⎿ resultado. #<tid> (línea) y #<tid>-r (resultado, aparece aparte)."""
    r = (f'<div class="ccr{" h" if oculto else ""}" id="{tid}-r"><span class="ccg">  ⎿  </span>{res}</div>') if res else ""
    return (f'<div class="cct{" h" if oculto else ""}" id="{tid}"><span class="dot {punto}">⏺</span> <b>{nombre}</b>'
            f'<span class="ccg">(</span>{arg}<span class="ccg">)</span></div>{r}')


def cc_txt(tid, html, oculto=True):
    """⏺ Texto de respuesta de Claude (puede llevar <b>, <code>, listas con <div class='li'>)."""
    return f'<div class="ccx{" h" if oculto else ""}" id="{tid}"><span class="dot blanco">⏺</span><div>{html}</div></div>'


def cc_input(iid, inner="", hint='<span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span>'):
    return (f'<div class="ccin" id="{iid}"><div class="ccin-b"><span class="ccg">❯</span> <span id="{iid}-t">{inner}</span>'
            f'<span class="caret" id="{iid}-c"></span></div><div class="ccin-h">{hint}</div></div>')


# ================================================================ Chrome
def chrome(sid, url, page_html, pestana="Folio", fav="F"):
    favi = f'<i class="ch-fav">{fav}</i>' if fav else ""
    return (f'<div class="chrome" id="{sid}"><div class="ch-top">{LIGHTS}<div class="ch-tab">{favi}<span id="{sid}-tt">{pestana}</span>'
            f'<span class="ch-x">✕</span></div><span class="ch-plus">+</span></div>'
            f'<div class="ch-bar"><span class="ch-nav">←&nbsp;&nbsp;→&nbsp;&nbsp;↻</span><div class="ch-url" id="{sid}-url">'
            f'<span class="ch-i">ⓘ</span><span id="{sid}-dom">{url}</span></div><span class="ch-star">☆</span>'
            f'<span class="ch-av">D</span></div><div class="ch-page" id="{sid}-page">{page_html}</div></div>')





def pagina_img(pid, src, ancho=1920):
    """Página real (captura) dentro de Chrome: #<pid> se desplaza con tl.to("#<pid>", {y: -px}).
    La captura es de 1536 px lógicos; aquí se pinta a `ancho` (escala = ancho/1536 por px lógico)."""
    return f'<div class="pimg-w"><img class="pimg" id="{pid}" src="{src}" style="width:{ancho}px"/></div>'


def marca_ambar(mid, x, y, w, h, etiqueta="tuvo que suponer"):
    """Recuadro ámbar suave con etiqueta (nunca rojo: no se culpa a nadie). Coordenadas en px del contenedor."""
    return (f'<div class="mamb" id="{mid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<span>{etiqueta}</span></div>')


def marca_verde(mid, x, y, w, h, etiqueta=""):
    e = f"<span>{etiqueta}</span>" if etiqueta else ""
    return f'<div class="mver" id="{mid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{e}</div>'


CSS4 = r"""
/* ---------- VS Code Dark Modern ---------- */
.ccx.h, .ar-f.h, .v-tab.h, .cct.h, .ccr.h, .ccu.h, .fo-tr.h, .fx-it.h { display:none; }
.vscode.dk { background:#1f1f1f; color:#cccccc; }
.dk .v-title { background:#181818; border-bottom-color:#2b2b2b; }
.dk .v-cc { background:#262626; border-color:#3c3c3c; color:#cccccc; }
.dk .v-nav, .dk .v-lay { color:#9d9d9d; }
.dk .v-act { background:#181818; border-right-color:#2b2b2b; color:#868686; }
.dk .v-act > span.on { color:#d7d7d7; box-shadow: inset 2px 0 0 #0078d4; }
.dk .v-side { background:#181818; border-right-color:#2b2b2b; color:#cccccc; }
.dk .ex-h, .dk .ex-act { color:#9d9d9d; } .dk .ex-sec { color:#cccccc; }
.dk .ex-bottom, .dk .ex-bottom .ex-sec { border-color:#2b2b2b; }
.dk .v-tabs { background:#181818; border-bottom-color:#2b2b2b; }
.dk .v-tab { color:#9d9d9d; border-right-color:#2b2b2b; background:#181818; }
.dk .v-tab.on { background:#1f1f1f; color:#ffffff; box-shadow: inset 0 1px 0 #0078d4; }
.dk .v-edc { background:#1f1f1f; }
.dk .code { color:#cccccc; } .dk .ln { color:#6e7681; }
.dk .v-panel { background:#181818; border-top-color:#2b2b2b; }
.dk .p-h { color:#9d9d9d; } .dk .p-h .on { color:#e7e7e7; box-shadow: 0 1px 0 #0078d4; } .dk .p-r { color:#9d9d9d; }
.dk .term { color:#cccccc; background:#181818; font-size:12.5px; line-height:16px; }
.dk .caret { background:#cccccc; }
.dk .v-status { background:#181818; border-top-color:#2b2b2b; color:#9d9d9d; }
.ar-f { height:22px; display:flex; align-items:center; gap:6px; font-size:13px; color:#cccccc; white-space:nowrap; }
.ar-f.dir .ci { font-size:14px; color:#c5c5c5; margin-right:-2px; }
.ar-f.sel { background:#04395e; box-shadow: inset 0 0 0 1px #0078d4; }
.ar-f.nuevo { background:rgba(115,201,145,.14); }
.fic { font-style:normal; font-size:10px; font-weight:700; width:16px; text-align:center; font-family:var(--ui); }
.fic.md { color:#519aba; } .fic.csv { color:#89b34a; } .fic.htm { color:#e37933; }
.code.md { padding-top:6px; font-size:13px; line-height:20px; }
.code.md .cl { white-space:pre; }
.code.md .cl.hl { background:rgba(255,213,79,.13); box-shadow: inset 3px 0 0 #ffd54f; }
.mh { color:#569cd6; font-weight:700; } .mb { color:#e2c08d; font-weight:700; } .mc { color:#ce9178; }
.ml { color:#6796e6; } .mt { color:#808080; } .mk { color:#9cdcfe; } .cm { color:#808080; }
/* Claude Code */
.cco { color:#d77757; } .ccg { color:#8b8b8b; } .ccbp { color:#e06c75; }
.ccu { background:#2d2d2d; padding:3px 6px; margin:8px 0 6px; white-space:pre-wrap; color:#e6e6e6; }
.cct, .ccr { white-space:pre-wrap; } .cct { margin-top:8px; } .cct b { color:#ffffff; }
.ccr { color:#9d9d9d; }
.ccx { display:flex; gap:8px; margin-top:8px; white-space:normal; color:#dddddd; line-height:18px; }
.ccx > div { flex:1; } .ccx b { color:#fff; } .ccx code { color:#b9a6ff; font-family:var(--mono); }
.ccx .li { padding-left:14px; text-indent:-14px; } .ccx .li::before { content:"- "; color:#8b8b8b; }
.ccx table { border-collapse:collapse; margin:6px 0; } .ccx td { border:1px solid #555; padding:1px 10px; white-space:nowrap; }
.dot.verde { color:#4eba65; } .dot.blanco { color:#e6e6e6; } .dot.rojo { color:#e5534b; } .dot.gris { color:#8b8b8b; }
.ccin { margin-top:10px; } .ccin-b { border-top:1px solid #5a5a5a; border-bottom:1px solid #5a5a5a; padding:4px 0; white-space:pre-wrap; color:#e6e6e6; }
.ccin-h { padding:3px 2px; font-size:11.5px; }
.dk .spin { color:#d77757; }
/* ---------- Chrome claro ---------- */
.chrome { position:absolute; inset:0; background:#fff; display:flex; flex-direction:column; font-family:var(--ui); }
.ch-top { height:38px; flex:none; background:#e8eaf3; display:flex; align-items:flex-end; padding:0 10px; gap:8px; position:relative; }
.ch-top .lights { position:absolute; left:12px; top:13px; }
.ch-tab { margin-left:74px; width:236px; height:30px; background:#fff; border-radius:9px 9px 0 0; display:flex; align-items:center; gap:8px; padding:0 12px; font-size:12px; color:#1f1f1f; }
.ch-fav { font-style:normal; font-family:var(--ui); font-weight:700; background:linear-gradient(135deg,#8f9dff,#5bd0ff) !important; color:#06070b !important; width:16px; height:16px; border-radius:50%; background:#5a63e8; color:#fff; font-size:10px; display:grid; place-items:center; }
.ch-x { margin-left:auto; color:#6b6b6b; font-size:10px; } .ch-plus { color:#555; margin-bottom:8px; }
.ch-bar { height:40px; flex:none; display:flex; align-items:center; gap:14px; padding:0 12px; border-bottom:1px solid #e3e3e8; }
.ch-nav { color:#5f6368; font-size:14px; letter-spacing:2px; }
.ch-url { flex:1; height:30px; border-radius:15px; background:#eef0f7; display:flex; align-items:center; gap:10px; padding:0 14px; font-size:13.5px; color:#1f1f1f; }
.ch-i { color:#5f6368; } .ch-star { color:#5f6368; }
.ch-av { width:24px; height:24px; border-radius:50%; background:#8e6bd8; color:#fff; font-size:12px; display:grid; place-items:center; }
.ch-page { flex:1; position:relative; overflow:hidden; }
/* ---------- páginas reales ---------- */
.pimg-w { position:absolute; inset:0; overflow:hidden; background:#07080c; }
.pimg { position:absolute; left:0; top:0; display:block; will-change:transform; }
.mamb, .mver { position:absolute; border-radius:10px; opacity:0; pointer-events:none; }
.mamb { border:3px solid #d98a1c; background:rgba(217,138,28,.10); }
.mver { border:3px solid #3f8f6b; background:rgba(63,143,107,.10); }
.mamb span, .mver span { position:absolute; left:-3px; top:-34px; font:700 18px var(--font); color:#fff; padding:4px 12px; border-radius:8px; white-space:nowrap; }
.mamb span { background:#d98a1c; } .mver span { background:#3f8f6b; }
/* nota "prompts en la descripción" */
.pdesc { position:absolute; right:60px; top:50px; z-index:30; display:flex; align-items:center; gap:16px; padding:12px 14px 12px 20px;
  background:#fff; border:2px solid #e6e0f7; border-radius:22px; box-shadow:0 18px 36px -20px rgba(62,44,140,.35); opacity:0;
  font-family:var(--font); white-space:nowrap; }
.pdesc svg { display:block; }
.pdesc-t { display:flex; flex-direction:column; line-height:1.1; }
.pdesc-t b { font:800 26px var(--font); color:#1e2229; letter-spacing:-.01em; }
.pdesc-t span { font:600 21px var(--font); color:#6b6480; }
.pdesc-fl { width:46px; height:46px; border-radius:14px; background:#5a63e8; display:grid; place-items:center; }
.pdesc.barra { position:static; margin-left:auto; padding:8px 10px 8px 16px; border-radius:16px; box-shadow:none; }
.pdesc.barra .pdesc-t b { font-size:22px; } .pdesc.barra .pdesc-t span { font-size:18px; } .pdesc.barra .pdesc-fl { width:38px; height:38px; border-radius:11px; }
"""



def app(html):
    """Ventana debajo de la barra de menú (top 24 px)."""
    return f'<div class="app">{html}</div>'


def nota_desc(nid="pdesc", barra=False):
    """Etiqueta: los prompts completos están en la descripción del video (aparece con tl en cada escena)."""
    doc = ('<svg width="30" height="38" viewBox="0 0 30 40"><path d="M2 0h18l10 10v28a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2z" fill="#5a63e8"/>'
           '<path d="M20 0v8a2 2 0 0 0 2 2h8z" fill="#b8bdff"/><path d="M7 19h16M7 24h16M7 29h11" stroke="#fff" stroke-width="2.4"/></svg>')
    fl = ('<svg width="24" height="24" viewBox="0 0 24 24"><path d="M12 4v15M5.5 12.5L12 19l6.5-6.5" fill="none" stroke="#fff" '
          'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return (f'<div class="pdesc{" barra" if barra else ""}" id="{nid}">{doc}<div class="pdesc-t"><b>Prompts completos</b>'
            f'<span>en la descripción</span></div><span class="pdesc-fl">{fl}</span></div>')
