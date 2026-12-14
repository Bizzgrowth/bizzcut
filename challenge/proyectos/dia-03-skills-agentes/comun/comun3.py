# Piezas compartidas del Día 3 v2 (apoyos que encajan con lo que Dayanne grabó el 30 oct 2026).
# Uso en una escena:  from comun3 import *   (después del import del kit)
# - VS Code **oscuro** (Dark Modern, como el de su Mac), carpeta "Facturación - Marketing"
# - Chrome claro (ella usa Chrome, no Safari) · barra de menú en español, "vie 30 oct"
# - Folio · Taller Norte: réplica de la plataforma que Claude le construyó (sidebar azul noche, fondo lila, títulos serif)
# - factura(): la factura que genera la skill, con el mismo diseño de Folio
# - Claude Code en la terminal oscura: cc_user / cc_tool / cc_txt
import html as H
import os

from componentes import ci, LIGHTS, menubar, vscode, tl_, spinner  # noqa: F401

FECHA, HORA = "vie 30 oct", "4:52 p. m."
CODE_MENUS = ["Archivo", "Editar", "Selección", "Ver", "Ir", "Ejecutar", "Terminal", "Ventana", "Ayuda"]
CHROME_MENUS = ["Archivo", "Edición", "Visualización", "Historial", "Favoritos", "Perfiles", "Pestaña", "Ventana", "Ayuda"]
CARPETA = "Facturación - Marketing"
RUTA = "~/Documents/Facturación - Marketing"
DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "folio-datos")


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
        return '<i class="fi md">M↓</i>'
    if nombre.endswith(".csv"):
        return '<i class="fi csv">▦</i>'
    if nombre.endswith(".html"):
        return '<i class="fi htm">&lt;&gt;</i>'
    return '<i class="fi">•</i>'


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


# ================================================================ Folio · Taller Norte
NAV = [("Dashboard", "dash", "▦"), ("VENTAS", None, None), ("Facturas", "fac", "▤"), ("Cotizaciones", "cot", "▢"),
       ("Recurrentes", "rec", "↻"), ("CONTACTOS", None, None), ("Clientes", "cli", "◎"), ("Productos", "pro", "◇"),
       ("ANÁLISIS", None, None), ("Informe", "inf", "◔"), ("Actividad", "act", "∿"), ("SISTEMA", None, None),
       ("Bandeja de salida", "ban", "✉")]


def folio(sid, activo, main_html):
    nav = ""
    for etiqueta, k, ic in NAV:
        if k is None:
            nav += f'<div class="fo-sec">{etiqueta}</div>'
        else:
            nav += f'<div class="fo-nav{" on" if k == activo else ""}" id="{sid}-n-{k}"><i>{ic}</i>{etiqueta}</div>'
    return (f'<div class="folio" id="{sid}"><aside class="fo-side"><div class="fo-logo"><i>F</i><div><b>Folio</b>'
            f'<span>Taller Norte</span></div></div><div class="fo-search">⌕&nbsp; Buscar<em>⌘K</em></div>{nav}</aside>'
            f'<main class="fo-main" id="{sid}-main">{main_html}</main></div>')


def pesos(n):
    return "$ " + f"{n:,}".replace(",", ".")


CHIP = {"borrador": ("○", "Borrador"), "enviada": ("●", "Enviada"), "pagada": ("✓", "Pagada"),
        "vencida": ("◆", "Vencida"), "parcial": ("◐", "Pago parcial"), "anulada": ("⊘", "Anulada")}


def chip(estado):
    g, t = CHIP[estado]
    return f'<span class="fo-chip {estado}">{g} {t}</span>'


def folio_dashboard(sid):
    kpis = [("Facturado del mes", 6085950, "Facturas emitidas este mes, sin borradores ni anuladas."),
            ("Cobrado", 2266100, "Pagos recibidos este mes."),
            ("Por cobrar", 8319150, "Saldo de facturas enviadas y con pago parcial."),
            ("Vencidas", 3791700, "4 facturas por $ 3.791.700")]
    cards = "".join(f'<div class="fo-kpi{" rojo" if k == 3 else ""}" id="{sid}-k{k}"><small>{a}</small><b>{pesos(v)}</b><span>{c}</span></div>'
                    for k, (a, v, c) in enumerate(kpis))
    fact = [0, 0, 0, 0, 0, 0, 0, 2.1, 4.6, 2.4, 2.9, 1.8, 6.1]
    cob = [0, 0, 0, 0, 0, 0, 0, 1.2, 3.9, 2.2, 1.7, 1.2, 2.3]
    meses = ["nov", "dic", "ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct"]
    barras = "".join(f'<div class="fo-mes"><div class="fo-bb"><i style="height:{fact[i + 1] * 30}px"></i><i class="c" style="height:{cob[i + 1] * 30}px"></i></div>'
                     f'<span>{m}</span></div>' for i, m in enumerate(meses))
    return (f'<div class="fo-head"><div><div class="fo-kick">Octubre de 2026</div><h1>Dashboard</h1></div>'
            f'<span class="fo-btn" id="{sid}-nueva">＋ Nueva factura</span></div><div class="fo-kpis">{cards}</div>'
            f'<h2>Últimos 12 meses</h2><p class="fo-p">Lo facturado y lo cobrado, mes a mes.</p>'
            f'<div class="fo-chart"><div class="fo-ley"><i></i>Facturado <i class="c"></i>Cobrado</div><div class="fo-bars">{barras}</div></div>')


FACTURAS_FOLIO = [("", "Clínica Los Robles", "borrador", "30 oct 2026", "29 nov 2026", 2070600),
                  ("FOL-2026-0016", "Imprenta Senda", "enviada", "29 oct 2026", "13 nov 2026", 886550),
                  ("", "Estudio Lumen", "borrador", "28 oct 2026", "12 nov 2026", 963900),
                  ("FOL-2026-0015", "Logística Río Claro", "enviada", "27 oct 2026", "26 nov 2026", 546250),
                  ("FOL-2026-0014", "Imprenta Senda", "pagada", "26 oct 2026", "10 nov 2026", 565250)]


def folio_facturas(sid, filas=FACTURAS_FOLIO, nuevas=()):
    """Lista de facturas. nuevas: filas que aparecen arriba después (#<sid>-nv<k>, clase h)."""
    def fila(r, fid, oculto=False):
        num = r[0] or '<em>Sin número</em>'
        return (f'<div class="fo-tr{" h" if oculto else ""}" id="{fid}"><span class="num">{num}</span><b>{r[1]}</b>{chip(r[2])}'
                f'<span>{r[3]}</span><span>{r[4]}</span><b class="tot">{pesos(r[5])}</b></div>')
    cuerpo = "".join(fila(r, f"{sid}-nv{k}", True) for k, r in enumerate(nuevas))
    cuerpo += "".join(fila(r, f"{sid}-f{k}") for k, r in enumerate(filas))
    filtros = "".join(f'<span class="fo-fl{" on" if t == "Todas" else ""}">{t}</span>'
                      for t in ["Todas", "○ Borrador", "● Enviada", "◐ Pago parcial", "◆ Vencida", "✓ Pagada", "⊘ Anulada"])
    return (f'<div class="fo-head"><div><h1>Facturas</h1><p class="fo-p" id="{sid}-cuenta">18 facturas</p></div>'
            f'<span class="fo-btn">＋ Nueva factura</span></div><div class="fo-fls">{filtros}</div>'
            f'<div class="fo-tabla"><div class="fo-th"><span>NÚMERO</span><span>CLIENTE</span><span>ESTADO</span><span>EMISIÓN</span>'
            f'<span>VENCIMIENTO</span><span class="tot">TOTAL</span></div>{cuerpo}</div>')


# ================================================================ factura que genera la skill (página en Chrome)
def factura(fid, numero, cliente, nit, ciudad, items, subtotal, iva, ret, total, emision="30 de octubre de 2026",
            vence="29 de noviembre de 2026", plazo="30 días", sello=None):
    """items: [(concepto, cantidad, unitario, valor)] — #<fid>-it<k>, #<fid>-tot, #<fid>-num, #<fid>-res."""
    filas = "".join(f'<div class="fx-it" id="{fid}-it{k}"><span>{c}</span><span>{q}</span><span>{pesos(u)}</span><b>{pesos(v)}</b></div>'
                    for k, (c, q, u, v) in enumerate(items))
    retl = f'<div class="fx-row" id="{fid}-ret"><span>Retención en la fuente (4 %)</span><span>− {pesos(ret)}</span></div>' if ret else ""
    s = f'<div class="fx-sello" id="{fid}-sello">{sello}</div>' if sello else ""
    return (f'<div class="fx" id="{fid}">{s}<div class="fx-top"><div class="fx-em"><i>F</i><div><b>Taller Norte S.A.S.</b>'
            f'<span>Agencia de marketing digital · NIT 901.458.372-1</span><span>Carrera 43A # 7-50, of. 802 · Medellín</span></div></div>'
            f'<div class="fx-n"><small>FACTURA ELECTRÓNICA DE VENTA</small><b id="{fid}-num">{numero}</b></div></div>'
            f'<div class="fx-meta"><div class="fx-cli"><small>FACTURAR A</small><b>{cliente}</b><span>NIT {nit} · {ciudad}</span></div>'
            f'<div class="fx-fe"><div><small>Emisión</small><span>{emision}</span></div><div><small>Vencimiento</small><span>{vence}</span></div>'
            f'<div><small>Plazo</small><span>{plazo}</span></div></div></div>'
            f'<div class="fx-tab"><div class="fx-th"><span>CONCEPTO</span><span>CANT.</span><span>VALOR UNITARIO</span><span>VALOR</span></div>{filas}</div>'
            f'<div class="fx-tots" id="{fid}-tots"><div class="fx-row"><span>Subtotal</span><span>{pesos(subtotal)}</span></div>'
            f'<div class="fx-row"><span>IVA (19 %)</span><span>{pesos(iva)}</span></div>{retl}'
            f'<div class="fx-total" id="{fid}-tot"><span>Total a pagar</span><b>{pesos(total)}</b></div></div>'
            f'<div class="fx-res" id="{fid}-res">Resolución DIAN 18764072345891 del 15 de enero de 2026 · rango FOL-2026-0001 a FOL-2026-0500'
            f'<br/>Pago: Bancolombia, ahorros 245-873190-12 · facturacion@tallernorte.co</div></div>')


# Las tres facturas del día (cifras verificadas: subtotal + IVA 19 % − retención 4 % si el cliente la aplica)
F17 = dict(numero="FOL-2026-0017", cliente="Clínica Sonríe S.A.S.", nit="900.123.456-8", ciudad="Medellín",
           items=[("Gestión de redes sociales · octubre 2026", "1 mes", 1800000, 1800000),
                  ("Soporte técnico · 3 horas", "3 h", 95000, 285000)],
           subtotal=2085000, iva=396150, ret=83400, total=2397750)
F18_ERR = dict(numero="FOL-2026-0018", cliente="Clínica Sonríe S.A.S.", nit="900.123.456-8", ciudad="Medellín",
               items=[("Mantenimiento mensual del sitio web · octubre 2026", "1 mes", 1200000, 1200000),
                      ("Hosting y dominio · renovación oct 2026 a sep 2027", "1 año", 650000, 650000)],
               subtotal=1850000, iva=351500, ret=74000, total=2127500)
F18_OK = dict(numero="FOL-2026-0018", cliente="Clínica Sonríe S.A.S.", nit="900.123.456-8", ciudad="Medellín",
              items=[("Hosting y dominio · renovación oct 2026 a sep 2027", "1 año", 650000, 650000)],
              subtotal=650000, iva=123500, ret=26000, total=747500)


CSS3 = r"""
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
.fi { font-style:normal; font-size:10px; font-weight:700; width:16px; text-align:center; font-family:var(--ui); }
.fi.md { color:#519aba; } .fi.csv { color:#89b34a; } .fi.htm { color:#e37933; }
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
.ch-fav { font-style:italic; font-family:"Serif",serif; font-weight:500; width:16px; height:16px; border-radius:50%; background:#5b3fd9; color:#fff; font-size:10px; display:grid; place-items:center; }
.ch-x { margin-left:auto; color:#6b6b6b; font-size:10px; } .ch-plus { color:#555; margin-bottom:8px; }
.ch-bar { height:40px; flex:none; display:flex; align-items:center; gap:14px; padding:0 12px; border-bottom:1px solid #e3e3e8; }
.ch-nav { color:#5f6368; font-size:14px; letter-spacing:2px; }
.ch-url { flex:1; height:30px; border-radius:15px; background:#eef0f7; display:flex; align-items:center; gap:10px; padding:0 14px; font-size:13.5px; color:#1f1f1f; }
.ch-i { color:#5f6368; } .ch-star { color:#5f6368; }
.ch-av { width:24px; height:24px; border-radius:50%; background:#8e6bd8; color:#fff; font-size:12px; display:grid; place-items:center; }
.ch-page { flex:1; position:relative; overflow:hidden; }
/* ---------- Folio ---------- */
.folio { position:absolute; inset:0; display:flex; font-family:var(--ui); color:#151229; }
.fo-side { width:212px; flex:none; background:linear-gradient(180deg,#2c3553,#28344a); color:#c9cfe0; padding:16px 12px; font-size:13.5px; }
.fo-logo { display:flex; align-items:center; gap:10px; padding:4px 8px 18px; }
.fo-logo i { width:30px; height:30px; border-radius:50%; background:#5b3fd9; color:#fff; font-family:"Serif",serif; font-style:italic; font-size:17px; display:grid; place-items:center; }
.fo-logo b { display:block; color:#fff; font-family:"Serif",serif; font-weight:500; font-size:19px; line-height:1.1; }
.fo-logo span { font-size:11px; color:#aab2c8; }
.fo-search { background:rgba(255,255,255,.07); border-radius:8px; padding:8px 10px; font-size:12.5px; color:#aab2c8; display:flex; margin-bottom:14px; }
.fo-search em { margin-left:auto; font-style:normal; font-size:11px; }
.fo-sec { font-size:10.5px; letter-spacing:.12em; color:#8d97b3; margin:14px 10px 6px; }
.fo-nav { display:flex; align-items:center; gap:10px; padding:7px 10px; border-radius:8px; color:#d4d9e8; }
.fo-nav i { font-style:normal; width:16px; text-align:center; color:#aab2c8; }
.fo-nav.on { background:#3a3b7e; color:#fff; box-shadow: inset 3px 0 0 #8b6cff; }
.fo-main { flex:1; position:relative; overflow:hidden; background:linear-gradient(135deg,#f7f6fe 0%,#fbfaff 45%,#f3effd 100%); padding:30px 36px; }
.fo-head { display:flex; align-items:flex-start; justify-content:space-between; margin-bottom:22px; }
.fo-kick { font-family:var(--mono); font-size:12px; color:#6b6880; letter-spacing:.06em; }
.fo-main h1 { font-family:"Serif",serif; font-weight:500; font-size:40px; letter-spacing:-.01em; margin:2px 0 0; color:#151229; }
.fo-main h2 { font-family:"Serif",serif; font-weight:500; font-size:23px; margin:24px 0 2px; }
.fo-p { font-size:13.5px; color:#4b4860; margin:4px 0 0; }
.fo-btn { background:#5b3fd9; color:#fff; border-radius:9px; padding:10px 16px; font-size:13.5px; font-weight:600; box-shadow:0 6px 16px rgba(91,63,217,.25); }
.fo-kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; }
.fo-kpi { background:#fff; border-radius:12px; border:1px solid #e7e3f6; border-top:3px solid #623fe5; padding:14px 16px; box-shadow:0 4px 14px rgba(40,30,90,.06); }
.fo-kpi small { font-size:12.5px; color:#3d3a52; } .fo-kpi b { display:block; font-family:var(--mono); font-size:21px; font-weight:400; margin:8px 0 6px; color:#151229; }
.fo-kpi span { font-size:11.5px; color:#5d5a72; line-height:1.4; display:block; }
.fo-kpi.rojo { border-top-color:#d6336c; } .fo-kpi.rojo b { color:#c2255c; }
.fo-chart { background:#fff; border:1px solid #e7e3f6; border-radius:12px; margin-top:12px; padding:14px 18px; }
.fo-ley { font-size:12px; color:#3d3a52; display:flex; align-items:center; gap:6px; }
.fo-ley i { width:10px; height:10px; border-radius:3px; background:#5b3fd9; margin-left:8px; } .fo-ley i.c { background:#a891f5; }
.fo-bars { display:flex; align-items:flex-end; gap:18px; height:200px; padding-top:16px; }
.fo-mes { flex:1; display:flex; flex-direction:column; align-items:center; gap:6px; font-size:11px; color:#6b6880; }
.fo-bb { display:flex; align-items:flex-end; gap:3px; height:180px; } .fo-bb i { width:14px; background:#5b3fd9; border-radius:3px 3px 0 0; } .fo-bb i.c { background:#a891f5; }
.fo-fls { display:flex; gap:8px; margin-bottom:16px; }
.fo-fl { border:1px solid #cfc8ec; border-radius:16px; padding:5px 12px; font-size:12.5px; color:#2c2945; background:#fff; }
.fo-fl.on { background:#5b3fd9; color:#fff; border-color:#5b3fd9; }
.fo-tabla { background:#fff; border:1px solid #e7e3f6; border-radius:12px; overflow:hidden; }
.fo-th, .fo-tr { display:grid; grid-template-columns:170px 1fr 140px 120px 130px 130px; align-items:center; padding:0 18px; }
.fo-th { height:38px; font-size:10.5px; letter-spacing:.1em; color:#4b4860; background:#faf9ff; border-bottom:1px solid #ece8f8; }
.fo-tr { height:46px; border-bottom:1px solid #f0edf8; font-size:13.5px; }
.fo-tr .num { font-family:var(--mono); font-size:13px; } .fo-tr em { color:#6b6880; }
.fo-tr .tot, .fo-th .tot { text-align:right; font-family:var(--mono); font-weight:600; }
.fo-tr.nueva { background:#f3efff; box-shadow: inset 3px 0 0 #623fe5; }
.fo-chip { font-size:11px; border-radius:10px; padding:2px 9px; justify-self:start; }
.fo-chip.borrador { border:1px dashed #9a96ad; color:#4b4860; } .fo-chip.enviada { background:#ebe7ff; color:#4a33c4; }
.fo-chip.pagada { background:#ede8fb; color:#6b5bb5; } .fo-chip.vencida { background:#fde7ef; color:#b0245a; }
/* ---------- Factura (diseño Folio) ---------- */
.fx { position:relative; width:900px; margin:28px auto; background:#fff; border-radius:14px; box-shadow:0 10px 40px rgba(40,30,90,.10); border:1px solid #ece8f8; padding:38px 46px; font-family:var(--ui); color:#151229; overflow:hidden; }
.fx::before { content:""; position:absolute; left:0; right:0; top:0; height:5px; background:linear-gradient(90deg,#5b3fd9,#a891f5); }
.fx-top { display:flex; justify-content:space-between; align-items:flex-start; }
.fx-em { display:flex; gap:12px; } .fx-em i { width:40px; height:40px; border-radius:50%; background:#5b3fd9; color:#fff; font-family:"Serif",serif; font-style:italic; font-size:22px; display:grid; place-items:center; }
.fx-em b { display:block; font-family:"Serif",serif; font-weight:500; font-size:22px; } .fx-em span { display:block; font-size:12px; color:#5d5a72; line-height:1.5; }
.fx-n { text-align:right; } .fx-n small { font-size:10.5px; letter-spacing:.12em; color:#6b6880; } .fx-n b { display:block; font-family:var(--mono); font-size:26px; color:#4a33c4; font-weight:600; margin-top:4px; }
.fx-meta { display:flex; justify-content:space-between; margin:30px 0 22px; padding:18px 20px; background:#faf9ff; border-radius:10px; }
.fx-meta small { display:block; font-size:10.5px; letter-spacing:.1em; color:#6b6880; margin-bottom:4px; }
.fx-cli b { font-size:17px; display:block; } .fx-cli span { font-size:12.5px; color:#4b4860; }
.fx-fe { display:flex; gap:28px; font-size:13px; } .fx-fe span { font-weight:600; }
.fx-th, .fx-it { display:grid; grid-template-columns:1fr 80px 140px 140px; padding:10px 6px; }
.fx-th { font-size:10.5px; letter-spacing:.1em; color:#6b6880; border-bottom:2px solid #ece8f8; }
.fx-it { font-size:14px; border-bottom:1px solid #f0edf8; } .fx-it span:nth-child(n+2), .fx-it b, .fx-th span:nth-child(n+2) { text-align:right; font-family:var(--mono); }
.fx-it b { font-weight:600; }
.fx-it.mal { background:#fde7ef; box-shadow: inset 3px 0 0 #d6336c; }
.fx-tots { width:380px; margin:16px 0 0 auto; font-size:14px; }
.fx-row { display:flex; justify-content:space-between; padding:6px 6px; } .fx-row span:last-child { font-family:var(--mono); }
.fx-total { display:flex; justify-content:space-between; align-items:center; margin-top:8px; padding:12px 14px; background:#5b3fd9; color:#fff; border-radius:10px; }
.fx-total b { font-family:var(--mono); font-size:20px; }
.fx-res { margin-top:26px; font-size:11.5px; color:#6b6880; line-height:1.6; border-top:1px solid #ece8f8; padding-top:12px; }
.fx-sello { position:absolute; right:60px; top:150px; transform:rotate(-12deg); border:4px solid #d6336c; color:#d6336c; font-weight:800; font-size:30px; letter-spacing:.08em; padding:6px 18px; border-radius:10px; opacity:0; }
/* nota "prompts en la descripción" */
.pdesc { position:absolute; right:60px; top:50px; z-index:30; display:flex; align-items:center; gap:16px; padding:12px 14px 12px 20px;
  background:#fff; border:2px solid #e6e0f7; border-radius:22px; box-shadow:0 18px 36px -20px rgba(62,44,140,.35); opacity:0;
  font-family:var(--font); white-space:nowrap; }
.pdesc svg { display:block; }
.pdesc-t { display:flex; flex-direction:column; line-height:1.1; }
.pdesc-t b { font:800 26px var(--font); color:#1e2229; letter-spacing:-.01em; }
.pdesc-t span { font:600 21px var(--font); color:#6b6480; }
.pdesc-fl { width:46px; height:46px; border-radius:14px; background:#5b3fd9; display:grid; place-items:center; }
.pdesc.barra { position:static; margin-left:auto; padding:8px 10px 8px 16px; border-radius:16px; box-shadow:none; }
.pdesc.barra .pdesc-t b { font-size:22px; } .pdesc.barra .pdesc-t span { font-size:18px; } .pdesc.barra .pdesc-fl { width:38px; height:38px; border-radius:11px; }
"""


def app(html):
    """Ventana debajo de la barra de menú (top 24 px)."""
    return f'<div class="app">{html}</div>'


def nota_desc(nid="pdesc", barra=False):
    """Etiqueta: los prompts completos están en la descripción del video (aparece con tl en cada escena)."""
    doc = ('<svg width="30" height="38" viewBox="0 0 30 40"><path d="M2 0h18l10 10v28a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2z" fill="#5b3fd9"/>'
           '<path d="M20 0v8a2 2 0 0 0 2 2h8z" fill="#b9abff"/><path d="M7 19h16M7 24h16M7 29h11" stroke="#fff" stroke-width="2.4"/></svg>')
    fl = ('<svg width="24" height="24" viewBox="0 0 24 24"><path d="M12 4v15M5.5 12.5L12 19l6.5-6.5" fill="none" stroke="#fff" '
          'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return (f'<div class="pdesc{" barra" if barra else ""}" id="{nid}">{doc}<div class="pdesc-t"><b>Prompts completos</b>'
            f'<span>en la descripción</span></div><span class="pdesc-fl">{fl}</span></div>')
