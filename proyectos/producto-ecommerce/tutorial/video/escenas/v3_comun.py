# Piezas comunes (las v3 aprobadas del tutorial de CRM): todo es la pantalla de un Mac real (sin láminas, sin fondo crema, sin tarjetas ni píldoras).
# Capturas al 125 % de zoom del navegador (3072 x 1575 px = 1536 x 788 lógicos, el área de página de Safari).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F401,F403

V3 = "v3"   # capturas/v3/...
FECHA3, HORA3 = "lun 14 dic", "9:12"
GH_URL = "github.com/Bizzgrowth/bizzgrowth-ecommerce"


def cap3(cid, ruta, oculto=False, extra="", alto=None):
    """Captura v3 dentro del área de página de Safari (ruta relativa a capturas/)."""
    return capa(cid, ruta, oculto=oculto, extra=extra, alto=alto)


def resalte(rid, x, y, w_, h_):
    """Resaltado sutil (uno a la vez): borde azul de sistema, fino, con un velo muy claro."""
    return f'<div class="hl" id="{rid}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px"></div>'


def rotulo(rid, texto):
    """Rótulo discreto abajo a la izquierda, estilo HUD nativo y neutro."""
    return f'<div class="rot" id="{rid}">{texto}</div>'


def safari3(sid, dominio, capas, favicon=None, menubar_id="m", hora=HORA3):
    return (menubar(menubar_id, "Safari", SAFARI_MENUS, fecha=FECHA3, hora=hora)
            + f'<div class="app" id="{sid}-app">{safari(sid, dominio, capas, favicon=favicon)}</div>')


CSS3 = """
/* Claude Code en la terminal: el texto empieza arriba y, cuando ya no cabe, lo viejo sube (como una terminal real) */
#flow { top: auto !important; bottom: 6px; min-height: calc(100% - 12px); }
/* VS Code con la interfaz al 125 % (window.zoomLevel), como el resto de apps */
.vscode#v { zoom: 1.25; inset: auto; left: 0; top: 0; width: 1228.8px; height: 672px; }
.hl { position: absolute; border: 2px solid rgba(10,132,255,.85); background: rgba(10,132,255,.06); border-radius: 8px; opacity: 0;
      pointer-events: none; z-index: 20; }
.rot { position: absolute; left: 30px; bottom: 28px; z-index: 900; padding: 9px 16px; border-radius: 10px;
       background: rgba(28,28,30,.72); color: #fff; font: 500 21px -apple-system, "SF Pro Text", "Inter", sans-serif;
       letter-spacing: .01em; opacity: 0; backdrop-filter: blur(8px); }
.tip-gh { position: absolute; z-index: 30; padding: 5px 9px; border-radius: 6px; background: #25292e; color: #fff;
          font: 500 15px -apple-system, "Segoe UI", sans-serif; opacity: 0; }
.tip-gh:after { content: ""; position: absolute; left: 50%; bottom: -5px; margin-left: -5px; border: 5px solid transparent;
                border-bottom: 0; border-top-color: #25292e; }
"""


def escribir3(nombre, cuerpo, css=""):
    """Escribe <nombre>.html (cwd = video/) con la ventana de la voz continua que le toca (tiempos.py), las ayudas v3
    (resalte, rótulo, scroll, zoom) y su CSS. En el JS: t(i)/tf(i) inicio/fin de la palabra i de la escena y
    w("palabra", k) el inicio de su k-ésima aparición en la escena (sin tildes ni signos)."""
    import tiempos
    e = tiempos.escenas()[nombre]
    dur = round(e["cuadros"] / 30, 4)
    man_p = os.path.join(RAIZ, "salida", "manifiesto.json")
    man = json.load(open(man_p)) if os.path.exists(man_p) else {}
    man[nombre] = {"ini": e["ini"], "dur": dur, "cuadros": e["cuadros"]}
    json.dump(dict(sorted(man.items())), open(man_p, "w"), indent=1)
    cab = (f"const VOZ0 = 0, DUR = {dur};\nconst PAL = {json.dumps(e['pal'], ensure_ascii=False)};\n"
           "const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];\n"
           "const _n = (s) => s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase().replace(/[^a-z0-9ñ]/g, '');\n"
           "const wi = (x, k = 1) => { let c = 0; for (let i = 0; i < PAL.length; i++) if (_n(PAL[i][2]) === _n(x) && ++c === k) return i; "
           "throw new Error('palabra ' + x + ' #' + k); };\n"
           "const w = (x, k = 1) => PAL[wi(x, k)][0], wf = (x, k = 1) => PAL[wi(x, k)][1];\n")
    anim = "\n".join(open(os.path.join(AQUI, f), encoding="utf-8").read() for f in ("_ayuda.js", "v3_ayuda.js", nombre + ".anim.js"))
    open(os.path.join(AQUI, nombre + ".js"), "w", encoding="utf-8").write(cab + anim)
    escribir(nombre, dur, cuerpo, CSS_BASE + CSS3 + css)
    return dur


# ---------------------------------------------------------------- página de inicio de Safari (Favoritos, con fondo)
_FAVS = [("Apple", "#1d1d1f", ""), ("iCloud", "#3a8ef6", ""), ("GitHub", "#24292f", "gh"), ("YouTube", "#ff0033", "▶"),
         ("Wikipedia", "#ffffff", "W"), ("Google", "#ffffff", "G"), ("LinkedIn", "#0a66c2", "in"), ("Mapas", "#5cb85c", "")]
_GH_SVG = ('<svg width="34" height="34" viewBox="0 0 16 16"><path fill="#fff" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
           '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 '
           '2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 '
           '2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 '
           '1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')
_APPLE = '<svg width="30" height="36" viewBox="0 0 17 20"><path fill="#fff" d="M14.1 10.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.3-.9C3.700 4.800 2.100 5.800 1.300 7.300c-1.800 3.100-.5 7.700 1.300 10.200.9 1.200 1.900 2.600 3.200 2.600 1.300-.1 1.800-.8 3.300-.8 1.500 0 2 .8 3.300.8 1.400 0 2.300-1.300 3.100-2.500 1-1.400 1.400-2.800 1.400-2.900-.1 0-2.800-1-2.800-4.100zM11.600 3c.7-.9 1.200-2 1-3.200-1 .1-2.200.7-2.900 1.500-.6.700-1.200 1.900-1 3 1.100.1 2.200-.5 2.900-1.300z"/></svg>'
_NUBE = '<svg width="40" height="28" viewBox="0 0 40 28"><path fill="#fff" d="M31 11.5A10 10 0 0012 8a8 8 0 00-1 15.9h19.5a6.2 6.2 0 00.5-12.4z"/></svg>'
_MAPA = '<svg width="34" height="34" viewBox="0 0 34 34"><path fill="#fff" d="M17 4a9 9 0 00-9 9c0 7 9 17 9 17s9-10 9-17a9 9 0 00-9-9zm0 12.5a3.5 3.5 0 110-7 3.5 3.5 0 010 7z"/></svg>'


def inicio_safari(pid="ini"):
    """Página de inicio de Safari 18: fondo con degradado suave, Favoritos, Visitados con frecuencia e Informe de privacidad."""
    def tile(n, bg, g):
        ic = {"Apple": _APPLE, "iCloud": _NUBE, "GitHub": _GH_SVG, "Mapas": _MAPA}.get(n)
        col = "#111" if bg == "#ffffff" else "#fff"
        fnt = "700 30px Georgia, serif" if n == "Wikipedia" else ("700 30px var(--ui)" if n == "Google" else "800 24px var(--ui)")
        inner = ic or f'<span style="font:{fnt};color:{col}">{g}</span>'
        g_col = ' style="background:conic-gradient(#4285f4 0 25%,#34a853 0 50%,#fbbc05 0 75%,#ea4335 0);-webkit-background-clip:text;color:transparent"' if n == "Google" else ""
        if n == "Google":
            inner = f'<span style="font:{fnt}"{g_col}>G</span>'
        return f'<div class="si-t"><div class="si-i" style="background:{bg}">{inner}</div><span>{n}</span></div>'
    favs = "".join(tile(*f) for f in _FAVS)
    frec = "".join(f'<div class="si-f"><div class="si-fi" style="background:{c}">{l}</div><span>{n}</span></div>' for n, c, l in
                   [("Docker Docs", "#1d63ed", "D"), ("Angular", "#c3002f", "A"), ("NestJS", "#e0234e", "N"), ("Claude", "#d97757", "C")])
    return (f'<div class="si" id="{pid}"><div class="si-col">'
            f'<div class="si-h">Favoritos</div><div class="si-g">{favs}</div>'
            f'<div class="si-h">Visitados con frecuencia</div><div class="si-fr">{frec}</div>'
            '<div class="si-h">Informe de privacidad</div><div class="si-p"><span class="si-sh">'
            '<svg width="22" height="26" viewBox="0 0 22 26"><path d="M11 1l9 3.5v7.2c0 6.2-3.9 11-9 13.3C5.9 22.7 2 17.9 2 11.7V4.5z" fill="#8e8e93"/></svg></span>'
            '<b>38</b><span>En los últimos siete días, Safari ha impedido que 38 rastreadores elaboren tu perfil y ha ocultado tu dirección IP de los rastreadores conocidos.</span></div>'
            '</div></div>')


CSS_INICIO = """
.si { position: absolute; inset: 0; background: radial-gradient(1200px 700px at 20% 10%, #f5d9e6 0%, rgba(245,217,230,0) 60%),
      radial-gradient(1000px 700px at 85% 25%, #d6e4fb 0%, rgba(214,228,251,0) 60%),
      radial-gradient(1200px 800px at 55% 100%, #e3dcf7 0%, rgba(227,220,247,0) 65%), #f3eff4; font-family: var(--ui); }
.si-col { position: absolute; left: 50%; top: 70px; width: 760px; margin-left: -380px; }
.si-h { font: 700 21px var(--ui); color: #1d1d1f; margin: 0 0 16px 4px; }
.si-g { display: grid; grid-template-columns: repeat(8, 1fr); gap: 10px; margin-bottom: 40px; }
.si-t { display: flex; flex-direction: column; align-items: center; gap: 8px; font-size: 13px; color: #3c3c43; }
.si-i { width: 70px; height: 70px; border-radius: 15px; display: flex; align-items: center; justify-content: center;
        box-shadow: 0 1px 3px rgba(0,0,0,.12), 0 0 0 .5px rgba(0,0,0,.08); }
.si-fr { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 40px; }
.si-f { display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 12px; background: rgba(255,255,255,.55);
        font-size: 14px; color: #1d1d1f; box-shadow: 0 0 0 .5px rgba(0,0,0,.06); }
.si-fi { width: 36px; height: 36px; border-radius: 9px; color: #fff; font: 800 17px var(--ui); display: flex; align-items: center; justify-content: center; }
.si-p { display: flex; align-items: center; gap: 14px; padding: 16px 18px; border-radius: 12px; background: rgba(255,255,255,.55);
        font-size: 14px; color: #3c3c43; line-height: 1.35; box-shadow: 0 0 0 .5px rgba(0,0,0,.06); }
.si-p b { font: 700 26px var(--ui); color: #1d1d1f; }
"""


def duracion3(nombre):
    import tiempos
    return round(tiempos.escenas()[nombre]["cuadros"] / 30, 4)
