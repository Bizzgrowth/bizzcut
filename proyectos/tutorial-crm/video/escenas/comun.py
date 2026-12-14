# Biblioteca común del tutorial de Bizzgrowth CRM (16:9, pantallas de Mac del kit del AI Challenge).
# Cada escena: escenas/NN_nombre.py arma el HTML con estas piezas; escenas/NN_nombre.anim.js lo anima.
# Los tiempos salen de whisper sobre la toma de voz de esa escena (voz/tomas/NN_nombre.w.json): la escena empieza
# VOZ0 s antes de la voz, y en el JS t(i) es el inicio de la palabra i, tf(i) su final.
import html as H
import json
import os
import runpy
import sys

KIT = "/home/dikay/Documentos/bizzcut/challenge/kit"
sys.path.insert(0, os.path.join(KIT, "componentes"))
from componentes import *  # noqa: E402,F403
import componentes as _C  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
TOMAS = os.path.join(RAIZ, "..", "voz", "tomas")
REPO = os.path.join(RAIZ, "..", "repo")
VOZ0 = 0.0   # voz continua: cada escena arranca en el corte (las pausas ya vienen en la toma)
FECHA, HORA = "sáb 12 dic", "19:41"
LOGIN = "Last login: Sat Dec 12 19:36:14 on ttys000"

# Transcript de Claude Code del Día 5 (mismas piezas aprobadas: banner, herramientas, mensaje del usuario, spinner)
_D5 = runpy.run_path("/home/dikay/Documentos/bizzcut/challenge/proyectos/dia-05-orquestacion-agentes/escenas/04_proyecto.py", run_name="d5")
for _k in ("banner", "herr", "usuario", "w", "dot", "spin_block", "CSS_COMUN", "tab", "TABS_R", "editor_md", "armar_vs", "G", "CC",
           "ACCEPT", "md_lineas", "MD_IC", "PANEL_H"):
    globals()[_k] = _D5[_k]


FUENTE_P = os.path.join(RAIZ, "..", "voz", "fuente.txt")       # "api" (voz/tomas) o "web" (voz/tomas_web)


def fuente():
    return open(FUENTE_P).read().strip() if os.path.exists(FUENTE_P) else "final"


def dir_tomas():
    # final = voz/tomas_final (voz definitiva, cortada por voz/montar_voz.py) · api / web = versiones anteriores
    return os.path.join(RAIZ, "..", "voz", "tomas_" + fuente())


REF = os.path.join(RAIZ, "..", "voz", "ref")   # palabras de referencia: los índices t(i) de cada escena cuentan sobre estas


sys.path.insert(0, os.path.join(RAIZ, "..", "voz"))
from alinear import alinear  # noqa: E402


def _palabras(ruta):
    return [[a, b, t.strip()] for sg in json.load(open(ruta)) for a, b, t, _ in sg["w"]]


def toma(nombre):
    """(palabras [[ini, fin, texto]], duración). Los índices de palabra que usan las escenas son SIEMPRE los de la toma de
    referencia (voz/ref: la toma de la API, o el texto si el guion cambió): con otra fuente, sus palabras se alinean por texto con las de referencia y cada
    índice toma el tiempo de su pareja (las que no tienen pareja se interpolan). Así cada clic sigue cayendo en su palabra."""
    ref = _palabras(os.path.join(REF, nombre + ".w.json"))
    d_ = os.path.join(dir_tomas(), nombre)
    dur = json.load(open(d_ + ".json"))["fin"][-1]
    par, _ = alinear(ref, _palabras(d_ + ".w.json"), dur)
    return [[round(a, 3), round(b, 3), ref[i][2]] for i, (a, b) in enumerate(par)], dur


def duracion(nombre, cola=0.0, voz0=VOZ0):
    return round(round((voz0 + toma(nombre)[1] + cola) * 30) / 30, 4)


def escribir_escena(nombre, cuerpo, css="", cola=0.0, voz0=VOZ0):
    """Escribe <nombre>.html (cwd = video/) con la cabecera de tiempos + escenas/<nombre>.anim.js, y anota la escena
    en salida/manifiesto.json (duración y dónde empieza la voz) para el montaje."""
    pal, d = toma(nombre)
    dur = round(round((voz0 + d + cola) * 30) / 30, 4)   # cuadros enteros: render.js redondea dur·30
    man_p = os.path.join(RAIZ, "salida", "manifiesto.json")
    man = json.load(open(man_p)) if os.path.exists(man_p) else {}
    man[nombre] = {"dur": dur, "voz0": voz0}
    json.dump(dict(sorted(man.items())), open(man_p, "w"), indent=1)
    cab = (f"const VOZ0 = {voz0}, DUR = {dur};\nconst PAL = {json.dumps(pal, ensure_ascii=False)};\n"
           "const t = (i) => VOZ0 + PAL[i][0], tf = (i) => VOZ0 + PAL[i][1];\n")
    anim = (open(os.path.join(AQUI, "_ayuda.js"), encoding="utf-8").read() + "\n"
            + open(os.path.join(AQUI, nombre + ".anim.js"), encoding="utf-8").read())
    open(os.path.join(AQUI, nombre + ".js"), "w", encoding="utf-8").write(cab + anim)
    escribir(nombre, dur, cuerpo, CSS_BASE + css)
    return dur


# ---------------------------------------------------------------- títulos de sección (lámina limpia sobre el papel)
def titulo(tid, kicker, texto):
    return (f'<div class="tit" id="{tid}"><div class="kicker" id="{tid}-k">{kicker}</div>'
            f'<div class="tit-t" id="{tid}-t">{texto}</div></div>')


# ---------------------------------------------------------------- Safari con capturas reales dentro
GH_FAV = ('<svg width="14" height="14" viewBox="0 0 16 16"><path fill="#1f2328" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
          '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 '
          '2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 '
          '2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 '
          '1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')
FAV_BIZZ = '<img src="assets/crm-favicon-bizz.svg" style="width:14px;height:14px" alt=""/>'
FAV_FARO = '<img src="assets/crm-favicon-faro.svg" style="width:14px;height:14px" alt=""/>'
CW_FAV = ('<svg width="14" height="14" viewBox="0 0 16 16"><circle cx="8" cy="8" r="8" fill="#1f93ff"/>'
          '<path d="M5 5.2h6a1 1 0 011 1V10a1 1 0 01-1 1H7.2L5 12.6V6.2a1 1 0 011-1z" fill="#fff"/></svg>')


def capa(cid, img, oculto=False, alto=None, extra="", fijo=None, lado=298, barra=58):
    """Una captura real (1536 px lógicos de ancho) dentro del área de página de Safari (1536 x 788).
    El contenido que se desplaza va en #<cid>-s (con sus recuadros); fijo: captura de alto normal de la misma pantalla,
    cuyo menú lateral (lado px) y barra superior (barra px) quedan quietos encima mientras la página baja."""
    st = "opacity:0;" if oculto else ""
    h = f"height:{alto}px;" if alto else ""
    fj = ""
    if fijo:
        fj = (f'<div class="fijo" style="width:{lado}px;height:788px"><img src="capturas/{fijo}" alt=""/></div>'
              f'<div class="fijo" style="left:{lado}px;width:{1536 - lado}px;height:{barra}px"><img src="capturas/{fijo}" style="margin-left:-{lado}px" alt=""/></div>')
    return (f'<div class="cap" id="{cid}" style="{st}"><div class="cap-s" id="{cid}-s"><img src="capturas/{img}" style="{h}" alt=""/>{extra}</div>'
            f'{fj}</div>')


def caja(bid, x, y, w_, h_, cls=""):
    """Recuadro de foco sobre una captura (coordenadas lógicas de la captura)."""
    return f'<div class="fx {cls}" id="{bid}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px"></div>'


def safari_mac(sid, dominio, capas, favicon=None, menubar_id="m"):
    return (menubar(menubar_id, "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)
            + f'<div class="app" id="{sid}-app">{safari(sid, dominio, capas, favicon=favicon)}</div>')


# ---------------------------------------------------------------- VS Code con el repo real
RAIZ_REPO = [("d", ".github"), ("d", "agente-ia"), ("d", "backend"), ("d", "contratos"), ("d", "docs"), ("d", "e2e"),
             ("d", "frontend-crm"), ("d", "meta-simulador"), ("d", "ops"), ("d", "scripts"), ("f", ".dockerignore"),
             ("f", ".env.example"), ("f", ".gitignore"), ("f", ".gitleaks.toml"), ("f", "AVISOS-DE-TERCEROS.md"),
             ("f", "CONTRIBUTING.md"), ("f", "docker-compose.yml"), ("f", "instalar.sh"), ("f", "LICENSE"), ("f", "README.md"),
             ("f", "SECURITY.md")]
IC_ARCH = {".md": ('<i class="ci ic-md">&#x' + CI.get("markdown", "eb1d") + ';</i>'), ".yml": '<i class="ic-y">!</i>',
           ".sh": '<i class="ic-sh">$</i>'}


def arbol_repo(extra=(), sel=None, carpeta="BIZZGROWTH-CRM"):
    """Explorador con la raíz real del clon. extra: filas adicionales [(tipo, nombre)] (p. ej. .env tras instalar)."""
    filas = list(RAIZ_REPO)
    for e in extra:
        filas.append(e)
    filas.sort(key=lambda f: (f[0] != "d", f[1].lower()))
    out = ""
    for tipo, nombre in filas:
        rid = "x-" + nombre.replace(".", "_")
        cls = " act" if nombre == sel else ""
        if tipo == "d":
            out += f'<div class="ex-r d0{cls}" id="{rid}"><span class="tws">{ci("chev-r")}</span><span class="ex-n">{nombre}</span></div>'
        else:
            ext = os.path.splitext(nombre)[1]
            ic = IC_ARCH.get(ext, f'<i class="ci ic-g">&#x{CI.get("file", "eb60")};</i>')
            out += f'<div class="ex-r f0{cls}" id="{rid}">{ic}<span class="ex-n">{nombre}</span></div>'
    return (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
            f'<div class="ex-sec on">{ci("chev-d")}<b>{carpeta}</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
            f'<div class="ex-tree">{out}</div>'
            f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


def readme_lineas(n=60):
    return open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()[:n]


def tl(html, cls="", tid=""):
    return tl_(html, cls, tid)


def bloque(bid, html, oculto=True):
    return f'<div class="{"h" if oculto else ""}" id="{bid}">{html}</div>'


def salida(lineas, color="#8a8a8a", ind=5):
    """Líneas de resultado de una herramienta (⎿ en la primera), en gris."""
    out = ""
    for k, l in enumerate(lineas):
        pre = "  ⎿  " if k == 0 else "     "
        out += tl_(f'<span style="color:{color}">{pre}</span>{l}')
    return out


def claude_texto(tid, html, ind=2):
    return bloque(tid, tl_("") + w(f'<span class="dot ok">⏺</span> {html}', ind))


def herramienta(gid, nombre, arg, lineas, mas=None):
    """⏺ Nombre(arg) + líneas de resultado (#gid-r). mas: '… +N lines (ctrl+o to expand)'."""
    res = salida(lineas + ([f'<span class="gr">{mas}</span>'] if mas else []))
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>{nombre}</b>({arg})')
            + f'<div class="h" id="{gid}-r">{res}</div></div>')


def caja_prompt(iid, texto_id):
    """Caja del prompt de Claude Code con un texto .tw que se escribe."""
    return (f'<div id="{iid}">' + tl_("") + '<div class="cc-in">' + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
            + f'<div class="tr w" style="padding-left:2ch;text-indent:-2ch">❯ <span class="tw" id="{texto_id}"></span><span class="caret" id="{iid}-k"></span></div>'
            + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>') + '</div></div>')


def cc_panel(bloques, prompt_tw="tw-p", zsh=None, ruta="~/bizzgrowth-crm", prompt=""):
    """Contenido del panel TERMINAL con Claude Code: #flow anclado abajo (lo nuevo empuja lo viejo hacia arriba, como el CLI).
    zsh: línea del prompt de zsh con «claude» escribiéndose (#tw-cl) antes del banner (#ban oculto hasta arrancar)."""
    z = ""
    if zsh:
        z = ('<div id="zsh">' + tl_(f'<span class="zp">dayanne@MacBook-Pro bizzgrowth-crm %</span> <span class="tw" id="tw-cl">claude</span>'
                                    '<span class="caret" id="zk"></span>') + '</div>')
    ban = banner(ruta=ruta).replace('<div id="ban">', f'<div id="ban"{" class=h" if zsh else ""}>')
    entrada_ = ('<div id="inw"' + (' class="h"' if zsh else '') + '>' + tl_("") + '<div class="cc-in">' + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
                + tl_('❯ <span class="caret" id="ik0"></span>', "", "in-vacio")
                + f'<div class="tr w h" id="in-tx" style="padding-left:2ch;text-indent:-2ch">❯ <span class="tw" id="{prompt_tw}">{H.escape(prompt)}</span><span class="caret"></span></div>'
                + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>') + '</div></div>')
    return '<div id="flow">' + z + ban + bloques + spin_block(["Thinking…", "Running…", "Working…"]) + entrada_ + '</div>'


def dato(texto):
    return f'<span class="icode">{texto}</span>'


# ---------------------------------------------------------------- teléfono (ilustrativo): moderno, sin logos
def telefono(pid, pantallas, x, y, escala=1.0):
    """Teléfono de 390 x 844 (pantalla) con marco fino y Dynamic Island. pantallas: html de capas .ph-scr."""
    return (f'<div class="phone" id="{pid}" style="left:{x}px;top:{y}px;transform:scale({escala})">'
            f'<div class="ph-btn b1"></div><div class="ph-btn b2"></div><div class="ph-btn b3"></div><div class="ph-btn b4"></div>'
            f'<div class="ph-scr-w"><div class="ph-island"></div>{pantallas}'
            f'<div class="ph-status"><span>9:41</span><span class="ph-si">{SIGNAL}{WIFI_W}{BAT_W}</span></div>'
            f'<div class="ph-home"></div></div></div>')


SIGNAL = '<svg width="18" height="12" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
WIFI_W = '<svg width="16" height="12" viewBox="0 0 16 12"><path d="M8 11.5l2.2-2.6a3.4 3.4 0 00-4.4 0zM3.4 6.4l1.2 1.4a5.3 5.3 0 016.8 0l1.2-1.4a7.2 7.2 0 00-9.2 0zM1 3.6l1.2 1.4a9 9 0 0111.6 0L15 3.6a10.9 10.9 0 00-14 0z"/></svg>'
BAT_W = '<svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor" opacity=".4"/><rect x="2" y="2" width="17" height="8" rx="1.6"/><path d="M24 4v4a2 2 0 000-4z" opacity=".4"/></svg>'
WA_VERDE = "#25d366"
CHEV_IOS = '<svg width="12" height="20" viewBox="0 0 12 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2L2 10l8 8"/></svg>'
LAPTOP = ('<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#54656f" stroke-width="1.6"><rect x="4" y="5" width="16" height="11" rx="1.5"/>'
          '<path d="M2 19h20"/></svg>')


def wa_dispositivos(sid, vinculado=False):
    """WhatsApp (iOS) › Ajustes › Dispositivos vinculados."""
    disp = (f'<div class="wa-sec" id="{sid}-lista" style="{"" if vinculado else "display:none"}"><div class="wa-sec-t">ESTADO DEL DISPOSITIVO</div>'
            f'<div class="wa-cel"><span class="wa-ic">{LAPTOP}</span><span class="wa-dv"><b>Bizzgrowth CRM</b><i>Activo ahora</i></span></div>'
            '<div class="wa-nota">Toca un dispositivo para cerrar sesión.</div></div>')
    return (f'<div class="ph-scr wa-ios" id="{sid}">'
            f'<div class="wa-nav"><span class="wa-back">{CHEV_IOS}<span>Ajustes</span></span></div>'
            '<div class="wa-h1">Dispositivos vinculados</div>'
            '<div class="wa-ilus"><svg width="210" height="120" viewBox="0 0 210 120"><rect x="20" y="20" width="120" height="78" rx="8" fill="#dff5e8"/>'
            '<rect x="28" y="28" width="104" height="62" rx="4" fill="#fff"/><rect x="10" y="100" width="140" height="8" rx="4" fill="#bfe9d1"/>'
            '<rect x="150" y="38" width="44" height="78" rx="9" fill="#25d366"/><rect x="155" y="46" width="34" height="58" rx="3" fill="#fff"/>'
            '<circle cx="60" cy="59" r="12" fill="#25d366"/><path d="M54 59l4 4 8-8" stroke="#fff" stroke-width="3" fill="none"/></svg></div>'
            '<div class="wa-txt">Usa WhatsApp en navegadores web, computadoras y otros dispositivos.</div>'
            f'<div class="wa-btn" id="{sid}-btn">Vincular un dispositivo</div>'
            + disp + '</div>')


def _fila_ios(rid, color, glifo, texto, ultimo=False):
    return (f'<div class="io-row" id="{rid}"><span class="io-ic" style="background:{color}">{glifo}</span><span class="io-t">{texto}</span>'
            f'<span class="io-ch">›</span>{"" if ultimo else '<i class="io-sep"></i>'}</div>')


def wa_ajustes(sid):
    """WhatsApp (iOS) › pestaña Ajustes, con la fila «Dispositivos vinculados» (#<sid>-dv)."""
    G = lambda d: f'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
    estrella = G('<path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-3-5.4 3 1.1-6L3.2 9.4l6.1-.8z"/>')
    compu = G('<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>')
    llave = G('<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2 2"/>')
    candado = G('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>')
    burbuja = G('<path d="M4 5h16v11H9l-5 4z"/>')
    campana = G('<path d="M6 16V11a6 6 0 0112 0v5l2 2H4zM10 20a2 2 0 004 0"/>')
    tabs = "".join(f'<span class="io-tab{" on" if n == "Ajustes" else ""}"><i></i>{n}</span>' for n in ("Novedades", "Llamadas", "Comunidades", "Chats", "Ajustes"))
    return (f'<div class="ph-scr wa-ios" id="{sid}">'
            '<div class="io-h1">Ajustes</div>'
            '<div class="io-buscar">Buscar</div>'
            '<div class="io-grp"><div class="io-perfil"><span class="io-av">AF</span><span class="io-pn"><b>Agencia Faro</b><i>Disponible</i></span></div></div>'
            '<div class="io-grp">' + _fila_ios(f"{sid}-st", "#f7b500", estrella, "Mensajes destacados")
            + _fila_ios(f"{sid}-dv", "#21c063", compu, "Dispositivos vinculados", True) + '</div>'
            '<div class="io-grp">' + _fila_ios(f"{sid}-c", "#007aff", llave, "Cuenta") + _fila_ios(f"{sid}-p", "#00a3e0", candado, "Privacidad")
            + _fila_ios(f"{sid}-ch", "#25d366", burbuja, "Chats") + _fila_ios(f"{sid}-n", "#ff3b30", campana, "Notificaciones", True) + '</div>'
            f'<div class="io-tabs">{tabs}</div></div>')


def wa_escaner(sid, qr_img):
    """Cámara de WhatsApp apuntando a la pantalla de la Mac (el QR real de la captura) con el recuadro de escaneo."""
    return (f'<div class="ph-scr wa-cam" id="{sid}" style="opacity:0">'
            f'<div class="cam-vista" id="{sid}-vista"><div class="cam-pant"><img src="capturas/{qr_img}" alt=""/></div></div>'
            '<div class="cam-velo"></div>'
            f'<div class="cam-top"><span class="cam-x">✕</span><span>Escanea el código QR</span></div>'
            f'<div class="cam-marco" id="{sid}-marco"><i class="c1"></i><i class="c2"></i><i class="c3"></i><i class="c4"></i></div>'
            f'<div class="cam-ok" id="{sid}-ok"><svg width="64" height="64" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#25d366"/>'
            '<path d="M19 33l9 9 17-18" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            '<span>Vinculando…</span></div>'
            '<div class="cam-pie">Apunta tu teléfono a la pantalla para escanear el código QR.</div></div>')


WA_FONDO = "#efe7de"
TICKS = '<svg width="16" height="11" viewBox="0 0 16 11"><path d="M1 6l3 3 6-7M6 9l1 1 6-8" stroke="#53bdeb" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'


def wa_chat(sid, nombre, mensajes, oculto=True):
    """Chat de WhatsApp (iOS). mensajes: [(id, 'in'|'out', texto, hora)]; 'out' = lo que escribe la dueña del teléfono."""
    burb = ""
    for mid, lado, txt, hora in mensajes:
        tk = TICKS if lado == "out" else ""
        burb += (f'<div class="wa-m {lado}" id="{mid}"><span class="wa-tx">{H.escape(txt)}</span>'
                 f'<span class="wa-hr">{hora}{tk}</span></div>')
    return (f'<div class="ph-scr wa-chat" id="{sid}" style="{"opacity:0" if oculto else ""}">'
            f'<div class="wc-top"><span class="wc-back">{CHEV_IOS}</span><span class="wc-av">{nombre[0]}</span>'
            f'<span class="wc-n"><b>{nombre}</b><i id="{sid}-st">en línea</i></span>'
            '<span class="wc-ic"><svg width="24" height="18" viewBox="0 0 24 18" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="1" y="2" width="15" height="14" rx="3"/><path d="M16 7l7-4v12l-7-4z"/></svg>'
            '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#007aff" stroke-width="1.8"><path d="M4 2h3l2 5-2 1.5a11 11 0 005 5L13.5 11l5 2v3a2 2 0 01-2 2A15 15 0 012 4a2 2 0 012-2z"/></svg></span></div>'
            f'<div class="wc-body" id="{sid}-body"><div class="wc-fecha">Hoy</div>{burb}'
            f'<div class="wa-m in wa-typing" id="{sid}-typ"><i></i><i></i><i></i></div></div>'
            '<div class="wc-bar"><span class="wc-plus">+</span><span class="wc-in"></span>'
            '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="2" y="5" width="18" height="13" rx="3"/><circle cx="11" cy="11.5" r="3.5"/></svg>'
            '<svg width="18" height="22" viewBox="0 0 18 22" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="5" y="1" width="8" height="13" rx="4"/><path d="M2 10a7 7 0 0014 0M9 17v4"/></svg></div></div>')


CSS_BASE = CSS_COMUN + """
/* títulos de sección */
.tit { position: absolute; inset: 0; z-index: 60; background: var(--ground); display: flex; flex-direction: column;
       align-items: center; justify-content: center; gap: 34px; }
.tit-t { font-size: 104px; font-weight: 800; letter-spacing: -.035em; line-height: 1.05; text-align: center; color: var(--ink); }
/* capturas reales dentro de Safari */
.sf-page { background: #fff; }
.cap { position: absolute; left: 0; top: 0; width: 1536px; }
.cap img { display: block; width: 1536px; }
.cap-s { position: relative; }
.fijo { position: absolute; top: 0; left: 0; overflow: hidden; }
.fijo img { width: 1536px; height: 788px; }
.fx { position: absolute; border: 2.5px solid #d9653b; background: rgba(217,101,59,.07); border-radius: 9px; opacity: 0;
      box-shadow: 0 0 0 4px rgba(217,101,59,.12); pointer-events: none; }
.fx.ok { border-color: #3f8f6b; background: rgba(63,143,107,.07); box-shadow: 0 0 0 4px rgba(63,143,107,.12); }
/* explorador del repo */
.ex-tree { padding-top: 0; }
.ic-y { font: 700 13px/16px var(--mono); color: #a074c4; width: 16px; text-align: center; font-style: normal; }
.ic-sh { font: 700 12px/16px var(--mono); color: #4d9375; width: 16px; text-align: center; font-style: normal; }
.ic-g { color: #6d8086; font-size: 15px !important; }
.ex-r.f0 { padding-left: 22px; }
/* terminal de Claude Code */
#flow { position: absolute !important; left: 20px; right: 20px; bottom: 6px; }
.dot.err { color: #c7362f; }
.term .w { width: 104ch; }
.t-err { color: #c7362f; } .t-ok { color: #2c7a39; } .t-dim { color: #8a8a8a; }
.dif-a { background: #e3f4e5; color: #1f6b2c; } .dif-q { background: #fbe4e2; color: #a2362f; }
.hl-l { background: rgba(217,101,59,.14); box-shadow: inset 3px 0 0 #d9653b; }
/* teléfono (ilustrativo) */
.phone { position: absolute; width: 414px; height: 868px; border-radius: 68px; background: #1d1d1f; padding: 12px;
         box-shadow: 0 0 0 2px #3a3a3c, 0 40px 90px rgba(40,30,20,.28), 0 12px 30px rgba(40,30,20,.18); transform-origin: 50% 50%; z-index: 40; }
.ph-btn { position: absolute; background: #2c2c2e; border-radius: 3px; width: 4px; }
.ph-btn.b1 { left: -4px; top: 170px; height: 34px; } .ph-btn.b2 { left: -4px; top: 225px; height: 62px; }
.ph-btn.b3 { left: -4px; top: 300px; height: 62px; } .ph-btn.b4 { right: -4px; top: 250px; height: 96px; }
.ph-scr-w { position: relative; width: 390px; height: 844px; border-radius: 56px; overflow: hidden; background: #fff; font-family: var(--ui); }
.ph-island { position: absolute; left: 50%; top: 11px; width: 124px; height: 36px; margin-left: -62px; border-radius: 20px; background: #000; z-index: 9; }
.ph-status { position: absolute; left: 0; right: 0; top: 0; height: 54px; display: flex; align-items: center; justify-content: space-between;
             padding: 4px 34px 0 46px; font: 600 17px var(--ui); color: #000; z-index: 8; }
.ph-si { display: flex; gap: 6px; align-items: center; } .ph-si svg { fill: currentColor; }
.ph-home { position: absolute; left: 50%; bottom: 8px; width: 140px; height: 5px; margin-left: -70px; border-radius: 3px; background: #111; z-index: 9; }
.ph-scr { position: absolute; inset: 0; }
.wa-ios { background: #f2f2f7; padding-top: 54px; }
.io-h1 { font: 700 32px var(--ui); color: #000; padding: 8px 18px 8px; }
.io-buscar { margin: 0 16px 14px; height: 36px; border-radius: 10px; background: #e3e3e8; color: #8a8a8e; font-size: 17px; display: flex; align-items: center; padding-left: 34px; }
.io-grp { margin: 0 16px 18px; background: #fff; border-radius: 12px; overflow: hidden; }
.io-perfil { display: flex; align-items: center; gap: 14px; padding: 12px 14px; }
.io-av { width: 58px; height: 58px; border-radius: 50%; background: #0f6e63; color: #fff; font: 700 21px var(--ui); display: flex; align-items: center; justify-content: center; }
.io-pn { display: flex; flex-direction: column; gap: 2px; } .io-pn b { font: 600 19px var(--ui); color: #000; } .io-pn i { font-style: normal; font-size: 15px; color: #8a8a8e; }
.io-row { position: relative; height: 46px; display: flex; align-items: center; gap: 14px; padding: 0 14px; background: #fff; }
.io-ic { width: 30px; height: 30px; border-radius: 7px; display: flex; align-items: center; justify-content: center; }
.io-t { flex: 1; font-size: 17px; color: #000; } .io-ch { color: #c4c4c7; font-size: 24px; }
.io-sep { position: absolute; left: 58px; right: 0; bottom: 0; height: 1px; background: #e5e5ea; }
.io-tabs { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: rgba(248,248,248,.96); border-top: 1px solid #ddd; display: flex; justify-content: space-around; padding-top: 8px; }
.io-tab { display: flex; flex-direction: column; align-items: center; gap: 4px; font-size: 10.5px; color: #8a8a8e; }
.io-tab i { width: 26px; height: 24px; border-radius: 7px; background: #c7c7cc; } .io-tab.on { color: #1d9e55; } .io-tab.on i { background: #1d9e55; }
.wa-nav { height: 44px; display: flex; align-items: center; padding: 0 10px; color: #007aff; font-size: 17px; }
.wa-back { display: inline-flex; align-items: center; gap: 6px; }
.wa-h1 { font: 700 30px var(--ui); color: #000; padding: 2px 18px 6px; letter-spacing: -.01em; }
.wa-ilus { display: flex; justify-content: center; padding: 18px 0 8px; }
.wa-txt { font-size: 15px; color: #3c3c43; text-align: center; padding: 4px 34px 18px; line-height: 1.35; }
.wa-btn { margin: 0 18px; height: 50px; border-radius: 25px; background: #21c063; color: #fff; font: 600 17px var(--ui);
          display: flex; align-items: center; justify-content: center; }
.wa-sec { margin-top: 26px; }
.wa-sec-t { font-size: 13px; color: #6d6d72; padding: 0 34px 6px; }
.wa-cel { margin: 0 18px; background: #fff; border-radius: 12px; display: flex; align-items: center; gap: 12px; padding: 12px 14px; }
.wa-ic { width: 46px; height: 46px; border-radius: 23px; background: #f0f2f5; display: flex; align-items: center; justify-content: center; }
.wa-dv { display: flex; flex-direction: column; gap: 3px; } .wa-dv b { font: 600 17px var(--ui); color: #000; } .wa-dv i { font-style: normal; font-size: 14px; color: #21c063; }
.wa-nota { font-size: 13px; color: #6d6d72; padding: 8px 34px; }
.wa-cam { background: #000; overflow: hidden; }
.cam-vista { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; }
.cam-pant { width: 560px; height: 560px; background: #fdfdfd; display: flex; align-items: center; justify-content: center;
            transform: perspective(900px) rotateX(6deg) rotateY(-8deg); filter: blur(.4px) saturate(.9) brightness(.92); }
.cam-pant img { width: 300px; height: 300px; }
.cam-velo { position: absolute; inset: 0; background: radial-gradient(ellipse at center, rgba(0,0,0,0) 40%, rgba(0,0,0,.55) 100%); }
.cam-top { position: absolute; left: 0; right: 0; top: 54px; height: 50px; display: flex; align-items: center; justify-content: center;
           color: #fff; font: 600 17px var(--ui); }
.cam-x { position: absolute; left: 20px; font-size: 20px; }
.cam-marco { position: absolute; left: 70px; top: 247px; width: 250px; height: 250px; }
.cam-marco i { position: absolute; width: 42px; height: 42px; border: 5px solid #fff; }
.cam-marco .c1 { left: 0; top: 0; border-right: 0; border-bottom: 0; border-radius: 14px 0 0 0; }
.cam-marco .c2 { right: 0; top: 0; border-left: 0; border-bottom: 0; border-radius: 0 14px 0 0; }
.cam-marco .c3 { left: 0; bottom: 0; border-right: 0; border-top: 0; border-radius: 0 0 0 14px; }
.cam-marco .c4 { right: 0; bottom: 0; border-left: 0; border-top: 0; border-radius: 0 0 14px 0; }
.cam-ok { position: absolute; left: 0; right: 0; top: 330px; display: flex; flex-direction: column; align-items: center; gap: 14px;
          color: #fff; font: 600 18px var(--ui); opacity: 0; }
.cam-pie { position: absolute; left: 40px; right: 40px; bottom: 70px; color: #fff; text-align: center; font-size: 15px; line-height: 1.35; opacity: .9; }
.wa-chat { background: #efe7de; }
.wc-top { position: absolute; left: 0; right: 0; top: 0; height: 104px; padding-top: 54px; background: #f6f6f6; border-bottom: 1px solid #ddd;
          display: flex; align-items: center; gap: 10px; padding-left: 10px; padding-right: 16px; z-index: 5; }
.wc-back { color: #007aff; display: inline-flex; }
.wc-av { width: 38px; height: 38px; border-radius: 19px; background: #0f6e63; color: #fff; display: flex; align-items: center; justify-content: center; font: 700 17px var(--ui); }
.wc-n { display: flex; flex-direction: column; flex: 1; } .wc-n b { font: 600 16px var(--ui); color: #000; } .wc-n i { font-style: normal; font-size: 12.5px; color: #667781; }
.wc-ic { display: flex; gap: 22px; align-items: center; }
.wc-body { position: absolute; left: 0; right: 0; top: 104px; bottom: 84px; padding: 12px 12px; display: flex; flex-direction: column; gap: 6px;
           justify-content: flex-end; overflow: hidden; }
.wc-fecha { align-self: center; background: #fff; color: #54656f; font-size: 12.5px; padding: 4px 10px; border-radius: 8px; margin-bottom: 6px; box-shadow: 0 1px .5px rgba(0,0,0,.13); }
.wa-m { max-width: 78%; padding: 7px 10px 6px; border-radius: 10px; font-size: 15.5px; line-height: 1.32; color: #111b21; position: relative;
        box-shadow: 0 1px .5px rgba(0,0,0,.13); display: none; }
.wa-m.in { align-self: flex-start; background: #fff; border-top-left-radius: 3px; }
.wa-m.out { align-self: flex-end; background: #d9fdd3; border-top-right-radius: 3px; }
.wa-hr { float: right; margin: 6px 0 -4px 10px; font-size: 11px; color: #667781; display: inline-flex; gap: 3px; align-items: center; }
.wa-typing { padding: 12px 14px; } .wa-typing i { display: inline-block; width: 8px; height: 8px; border-radius: 4px; background: #9aa3a8; margin: 0 2px; }
.wc-bar { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #f6f6f6; border-top: 1px solid #ddd; display: flex; align-items: flex-start;
          gap: 12px; padding: 10px 14px 0; }
.wc-plus { color: #007aff; font-size: 30px; line-height: 30px; }
.wc-in { flex: 1; height: 34px; border-radius: 17px; background: #fff; border: 1px solid #ddd; }
"""


def hecho(nombre, arg, lineas):
    """Herramienta ya terminada (visible desde el inicio): historial de la misma sesión de Claude Code."""
    return tl_("") + tl_(f'<span class="dot ok">⏺</span> <b>{nombre}</b>({arg})') + salida(lineas)
