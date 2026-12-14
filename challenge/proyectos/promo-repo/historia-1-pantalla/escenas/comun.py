# Piezas comunes de la promo vertical «Nadie grabó esta pantalla» (1080x1920, estilo oscuro premium).
# Cada escena: escenas/NN_nombre.py arma el HTML con estas piezas y llama a escribir_v(nombre, cuerpo, css).
# Los tiempos de la voz son ABSOLUTOS (segundos de voz/voz_bruta.wav); el JS común da T0 y W(k) para pasarlos a la escena.
import json, os, sys, html as H

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(RAIZ, "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina, escena, tl_, LIGHTS  # noqa: E402

PAL = json.load(open(os.path.join(RAIZ, "voz", "palabras.json"), encoding="utf-8"))
ENV = json.load(open(os.path.join(RAIZ, "voz", "envolvente.json")))

# Cortes de escena (s, múltiplos de 1/30). Cada corte cae justo antes de la palabra que abre el beat siguiente.
CORTES = {
    "01_gancho":   (0.0, 13.4),
    "02_persona":  (13.4, 19.6),
    "03_palabras": (19.6, 42.4),
    "04_montaje":  (42.4, 56.8),
    "05_cierre":   (56.8, 67.2),
    "06_tarjeta":  (67.2, 72.6),
}

SC = 1.25          # la .screen del kit: lógicos x1,25 → píxeles reales
USUARIO, HOST = "alex", "MacBook-Pro"      # inventados
PROYECTO = "reservas-nube"
DOMINIO = "reservas-nube.app"

# ------------------------------------------------------------------ fondo oscuro premium
def fondo():
    # partículas deterministas (posición base y velocidad); el JS las desplaza con el tiempo ABSOLUTO (continuidad entre escenas)
    parts = []
    for i in range(46):
        x = (i * 97.31) % 1080
        y = (i * 211.7 + (i % 7) * 133) % 2900
        r = 1.2 + (i * 7 % 5) * 0.45
        a = 0.18 + (i * 13 % 7) * 0.05
        v = 5 + (i * 11 % 9)
        parts.append(f'<i class="pt" data-y="{y:.1f}" data-v="{v}" style="left:{x:.1f}px;top:0;width:{r*2:.1f}px;height:{r*2:.1f}px;opacity:{a:.2f}"></i>')
    return ('<div class="fd"><div class="fd-g1" id="fd-g1"></div><div class="fd-g2" id="fd-g2"></div><div class="fd-grid"></div>'
            f'<div class="fd-pts">{"".join(parts)}</div><div class="fd-vig"></div></div>')


# ------------------------------------------------------------------ subtítulos por palabra (máx. 2 líneas, trozos cortos)
def trozos(palabras, max_chars=24):
    out, cur = [], []
    for i, w in enumerate(palabras):
        if cur:
            largo = sum(len(x["w"]) + 1 for x in cur) + len(w["w"])
            hueco = w["s"] - cur[-1]["e"]
            prev = cur[-1]["w"]
            if largo > max_chars or hueco > 0.32 or prev[-1] in ".?:" or (prev[-1] == "," and len(cur) >= 2):
                out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def subtitulos(nombre, excluir=()):
    t0, t1 = CORTES[nombre]
    ps = [p for p in PAL if p["k"] not in excluir]
    ts = trozos(ps)
    html = []
    for j, tr in enumerate(ts):
        a = tr[0]["s"] - 0.08
        sig = ts[j + 1][0]["s"] - 0.08 if j + 1 < len(ts) else 999
        k_sig = tr[-1]["k"] + 1   # la palabra siguiente de la voz, aunque no lleve subtítulo (p. ej. el lema en grande)
        if k_sig < len(PAL): sig = min(sig, PAL[k_sig]["s"] - 0.12)
        b = min(sig, tr[-1]["e"] + 0.55)
        if b < t0 or a > t1:
            continue
        ws = ""
        for k, w in enumerate(tr):
            nxt = tr[k + 1]["s"] if k + 1 < len(tr) else b
            ws += f'<span class="sw" data-s="{w["s"]}" data-n="{nxt}">{H.escape(w["w"])}</span> '
        html.append(f'<div class="sb" data-a="{a:.3f}" data-b="{b:.3f}"><div class="sb-in">{ws.strip()}</div></div>')
    return f'<div class="subs">{"".join(html)}</div>'


# ------------------------------------------------------------------ onda de voz real (barras de la envolvente, una cada 2 fotogramas)
PX_S = 150   # px por segundo de la tira
def tira_onda(alto=90, color=None, gid="og"):
    color = color or f"url(#{gid})"
    n = len(ENV) // 2
    total = n * 10
    bars = []
    for b in range(n):
        v = max(ENV[2 * b], ENV[min(2 * b + 1, len(ENV) - 1)])
        h = 3 + v * (alto - 6)
        x = total - (b + 1) * 10   # el pasado queda a la derecha: la barra del tiempo τ está en (Ttot-τ)·150
        bars.append(f'<rect x="{x}" y="{(alto - h) / 2:.1f}" width="5" height="{h:.1f}" rx="2.5"/>')
    return (f'<svg class="ot" width="{total}" height="{alto}" viewBox="0 0 {total} {alto}" data-total="{total}">'
            f'<defs><linearGradient id="{gid}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffd29a"/><stop offset="1" stop-color="#ff8a5c"/></linearGradient></defs>'
            f'<g fill="{color}">{"".join(bars)}</g></svg>')


def onda(oid, ancho, alto=90, centro=False):
    """Onda que sale de un punto: centro=False → nace en el borde izquierdo y fluye a la derecha;
    centro=True → nace en el centro y fluye a ambos lados (dos tiras espejo)."""
    if centro:
        mitad = ancho // 2
        return (f'<div class="onda" id="{oid}" style="width:{ancho}px;height:{alto}px">'
                f'<div class="on-l" style="width:{mitad}px"><div class="on-flip">{tira_onda(alto, gid=oid + "g1")}</div></div>'
                f'<div class="on-r" style="left:{mitad}px;width:{ancho - mitad}px">{tira_onda(alto, gid=oid + "g2")}</div></div>')
    return (f'<div class="onda" id="{oid}" style="width:{ancho}px;height:{alto}px">'
            f'<div class="on-r" style="left:0;width:{ancho}px">{tira_onda(alto, gid=oid + "g")}</div></div>')


# ------------------------------------------------------------------ avatar ilustrado (formas simples, sin fotos ni personas reales)
def avatar(aid, px=360):
    h = px * 1.2
    return f'''<svg class="avatar" id="{aid}" width="{px}" height="{h:.0f}" viewBox="0 0 400 480">
<defs>
 <linearGradient id="{aid}-ropa" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5664b8"/><stop offset="1" stop-color="#2c3470"/></linearGradient>
 <linearGradient id="{aid}-piel" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#eab18a"/><stop offset="1" stop-color="#cf8f68"/></linearGradient>
 <radialGradient id="{aid}-luz" cx=".3" cy=".25" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>
<path d="M30 480 C40 405 105 372 160 362 L240 362 C295 372 360 405 370 480 Z" fill="url(#{aid}-ropa)"/>
<path d="M168 362 L200 410 L232 362 Z" fill="#e9e4f5" opacity=".9"/>
<path d="M172 300 h56 v66 q-28 22 -56 0 Z" fill="#c4825d"/>
<ellipse cx="121" cy="236" rx="13" ry="20" fill="#d9976f"/><ellipse cx="279" cy="236" rx="13" ry="20" fill="#d9976f"/>
<ellipse cx="200" cy="226" rx="80" ry="94" fill="url(#{aid}-piel)"/>
<ellipse cx="200" cy="226" rx="80" ry="94" fill="url(#{aid}-luz)"/>
<path d="M118 222 C108 150 150 118 205 120 C262 122 296 160 284 222 C272 190 252 172 226 166 C196 186 150 186 128 176 C122 190 120 205 118 222 Z" fill="#221b29"/>
<path d="M152 205 q18 -9 36 -2" stroke="#221b29" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M212 203 q18 -7 36 2" stroke="#221b29" stroke-width="6" stroke-linecap="round" fill="none"/>
<g id="{aid}-ojos"><ellipse cx="170" cy="234" rx="8" ry="9.5" fill="#221b29"/><ellipse cx="230" cy="234" rx="8" ry="9.5" fill="#221b29"/>
<circle cx="172.5" cy="231" r="2.4" fill="#fff" opacity=".8"/><circle cx="232.5" cy="231" r="2.4" fill="#fff" opacity=".8"/></g>
<ellipse cx="152" cy="262" rx="14" ry="8" fill="#e8846f" opacity=".28"/><ellipse cx="248" cy="262" rx="14" ry="8" fill="#e8846f" opacity=".28"/>
<path d="M196 246 q4 14 -3 20" stroke="#b9775a" stroke-width="3.5" stroke-linecap="round" fill="none"/>
<g transform="translate(200 284)"><rect id="{aid}-boca" x="-19" y="-9" width="38" height="18" rx="9" fill="#7b2e33"/></g>
<circle cx="246" cy="420" r="6" fill="#15121a"/><path d="M246 426 q4 30 -8 54" stroke="#15121a" stroke-width="2" fill="none" opacity=".6"/>
</svg>'''


# ------------------------------------------------------------------ ventanas reales (terminal, Claude Code, navegador) en logicos
def ventana_term(sid, caja, carpeta="~", fs=19):
    cuerpo = terminal(sid, usuario=USUARIO, host=HOST, carpeta=carpeta, oscuro=True, fs=fs, caja=None,
                      ultimo_acceso="Last login: Tue Nov 10 09:41:07 on ttys002")
    return ventana(cuerpo + f'<i class="dimv" id="{sid}-dim"></i>', caja, True, f"{sid}-win")


CODIGO = [
    '<span class="xg">&lt;!doctype html&gt;</span>',
    '<span class="xg">&lt;html</span> <span class="xa">lang</span>=<span class="xs">"es"</span><span class="xg">&gt;</span>',
    '<span class="xg">&lt;head&gt;</span>',
    '  <span class="xg">&lt;meta</span> <span class="xa">charset</span>=<span class="xs">"utf-8"</span><span class="xg">&gt;</span>',
    '  <span class="xg">&lt;title&gt;</span>Reservas · Studio Nube<span class="xg">&lt;/title&gt;</span>',
    '  <span class="xg">&lt;link</span> <span class="xa">rel</span>=<span class="xs">"stylesheet"</span> <span class="xa">href</span>=<span class="xs">"estilos.css"</span><span class="xg">&gt;</span>',
    '<span class="xg">&lt;/head&gt;</span>',
    '<span class="xg">&lt;body&gt;</span>',
    '  <span class="xg">&lt;header</span> <span class="xa">class</span>=<span class="xs">"barra"</span><span class="xg">&gt;</span>Studio Nube<span class="xg">&lt;/header&gt;</span>',
    '  <span class="xg">&lt;main</span> <span class="xa">class</span>=<span class="xs">"reserva"</span><span class="xg">&gt;</span>',
    '    <span class="xg">&lt;h1&gt;</span>Reserva tu sesión<span class="xg">&lt;/h1&gt;</span>',
    '    <span class="xg">&lt;form</span> <span class="xa">id</span>=<span class="xs">"reserva"</span><span class="xg">&gt;</span>',
    '      <span class="xg">&lt;input</span> <span class="xa">name</span>=<span class="xs">"nombre"</span> <span class="xa">required</span><span class="xg">&gt;</span>',
    '      <span class="xg">&lt;select</span> <span class="xa">name</span>=<span class="xs">"servicio"</span><span class="xg">&gt;</span>…<span class="xg">&lt;/select&gt;</span>',
    '      <span class="xg">&lt;input</span> <span class="xa">type</span>=<span class="xs">"date"</span> <span class="xa">name</span>=<span class="xs">"fecha"</span><span class="xg">&gt;</span>',
    '      <span class="xg">&lt;button&gt;</span>Reservar<span class="xg">&lt;/button&gt;</span>',
    '    <span class="xg">&lt;/form&gt;</span>',
    '  <span class="xg">&lt;/main&gt;</span>',
    '  <span class="xg">&lt;script</span> <span class="xa">src</span>=<span class="xs">"reservas.js"</span><span class="xg">&gt;&lt;/script&gt;</span>',
    '<span class="xg">&lt;/body&gt;</span>',
]


def cc_cuerpo(sid, pedido="crea una página de reservas", con_banner=True):
    """Sesión de Claude Code (oscura) con todo oculto: banner, entrada, mensaje, spinner, Write con vista previa, resultado.
    Ids: #<sid>-ban, #<sid>-in (entrada) con #<sid>-pt (texto .tw) y #<sid>-k (caret), #<sid>-u (mensaje enviado),
    #<sid>-sp (spinner), #<sid>-w (⏺ Write), #<sid>-l0..N (líneas de código), #<sid>-r (⎿ Wrote), #<sid>-dep* (publicar)."""
    ban = (f'<div class="cc-ban" id="{sid}-ban"><div class="cc-logo"><span class="cco"> ▐▛███▜▌ </span><br><span class="cco">▝▜█████▛▘</span><br><span class="cco">  ▘▘ ▝▝  </span></div>'
           f'<div><b>Claude Code</b> <span class="ccg">v2.1.310</span><br><span class="ccg">Opus 5.5 · Claude Max</span><br><span class="ccg">~/{PROYECTO}</span></div></div>')
    lineas = "".join(f'<div class="cc-cl" id="{sid}-l{i}"><span class="cln">{i + 1:>2}</span> {c}</div>' for i, c in enumerate(CODIGO))
    return (f'<div class="cc" id="{sid}-cc">{ban if con_banner else ""}'
            f'<div class="cc-u h" id="{sid}-u"><span class="ccg">❯</span> {pedido}</div>'
            f'<div class="cc-t h" id="{sid}-w"><span class="dot">⏺</span> <b>Write</b><span class="ccg">(</span>{PROYECTO}/index.html<span class="ccg">)</span></div>'
            f'<div class="cc-code h" id="{sid}-code">{lineas}</div>'
            f'<div class="cc-r h" id="{sid}-r"><span class="ccg">  ⎿  </span>Wrote <b>84</b> lines to {PROYECTO}/index.html</div>'
            f'<div class="cc-t h" id="{sid}-dep"><span class="dot">⏺</span> <b>Bash</b><span class="ccg">(</span>npm run publicar<span class="ccg">)</span></div>'
            f'<div class="cc-r h" id="{sid}-dep-r"><span class="ccg">  ⎿  </span><span class="ok">✓ En línea:</span> https://{DOMINIO}</div>'
            f'<div class="cc-sp h" id="{sid}-sp"><span class="cco" id="{sid}-sg">✻</span> <span class="cco">Crafting…</span> <span class="ccg">(esc to interrupt)</span></div>'
            f'<div class="cc-in" id="{sid}-in"><div class="cc-in-b"><span class="ccg">❯</span> <span class="tw" id="{sid}-pt">{pedido}</span><span class="cc-k" id="{sid}-k"></span></div>'
            f'<div class="cc-in-h"><span class="ccg">? for shortcuts</span></div></div></div>')


def ventana_cc(sid, caja, pedido="crea una página de reservas"):
    cuerpo = (f'<div class="mterm dk" id="{sid}"><div class="mt-bar">{LIGHTS}<div class="mt-title">{USUARIO} — claude — {PROYECTO}</div></div>'
              f'{cc_cuerpo(sid, pedido)}</div><i class="dimv" id="{sid}-dim"></i>')
    return ventana(cuerpo, caja, True, f"{sid}-win")


LOGO_NUBE = ('<svg width="22" height="22" viewBox="0 0 24 24"><defs><linearGradient id="lgN" x1="0" x2="1"><stop offset="0" stop-color="#7b6cff"/>'
             '<stop offset="1" stop-color="#ff8f6b"/></linearGradient></defs><path d="M7 18h10.5a4.5 4.5 0 00.4-9A6 6 0 006.3 10.2 4 4 0 007 18z" fill="url(#lgN)"/></svg>')


def pagina_reservas(pid, fid, en_linea=False):
    form = formulario_web(fid, "Reserva tu sesión", [
        ("nombre", "Nombre", "Tu nombre", "Valeria Ríos"),
        ("servicio", "Servicio", "Elige un servicio", "Sesión de fotos · 1 h"),
        ("fecha", "Fecha y hora", "dd/mm · hh:mm", "Jueves 14 · 10:00 a. m.")],
        "Reservar", exito=("¡Reserva confirmada!", "Jueves 14 · 10:00 a. m."), acento="108, 92, 255",
        subtitulo="Studio Nube · fotos y retratos")
    badge = (f'<span class="rn-live" id="{pid}-live"><i></i>En línea</span>' if en_linea else "")
    return (f'<div class="rn" id="{pid}"><div class="rn-top">{LOGO_NUBE}<b>Studio Nube</b>{badge}'
            f'<span class="rn-nav"><span>Servicios</span><span>Precios</span></span></div>'
            f'<div class="rn-form">{form}</div></div>')


def ventana_nav(sid, caja, url, pagina_html, titulo="Reservas · Studio Nube"):
    fav = ('<span style="width:16px;height:16px;display:grid;place-items:center">'
           + LOGO_NUBE.replace('width="22" height="22"', 'width="16" height="16"').replace("lgN", f"lgN{sid}") + '</span>')
    return ventana(navegador(sid, url, pagina_html, pestanas=[(titulo, fav)], perfil="A", color_perfil="#6c5cff")
                   + f'<i class="dimv" id="{sid}-dim"></i>', caja, False, f"{sid}-win")


# ------------------------------------------------------------------ CSS común
CSS = r"""
html, body { background: #05070b !important; }
.scene { background: #05070b; }
/* pantalla vertical: la .screen del kit pasa a 864x1536 lógicos (x1,25 = 1080x1920) */
#mundo { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }
#mundo .screen { width: 864px; height: 1536px; }
#mundo .wall { background: none; }
.cursor { width: 26px; height: 38px; }
.cursor svg.c-arrow { width: 26px; height: 38px; }
.cursor svg.c-hand { width: 33px; height: 35px; left: -9px; top: -2px; }
/* fondo */
.fd { position: absolute; inset: 0; overflow: hidden; background: radial-gradient(120% 80% at 50% 38%, #0d1220 0%, #070a11 55%, #04060a 100%); }
.fd-g1 { position: absolute; left: -260px; top: -180px; width: 1100px; height: 1100px; border-radius: 50%;
  background: radial-gradient(circle, rgba(92, 104, 255, .26) 0%, rgba(92, 104, 255, .08) 38%, rgba(92, 104, 255, 0) 68%); }
.fd-g2 { position: absolute; left: 300px; top: 900px; width: 1100px; height: 1100px; border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 128, 84, .17) 0%, rgba(255, 128, 84, .05) 40%, rgba(255, 128, 84, 0) 68%); }
.fd-grid { position: absolute; inset: 0; opacity: .55;
  background-image: linear-gradient(rgba(150, 170, 255, .05) 1px, transparent 1px), linear-gradient(90deg, rgba(150, 170, 255, .05) 1px, transparent 1px);
  background-size: 72px 72px; background-position: 18px 0;
  -webkit-mask-image: radial-gradient(70% 55% at 50% 42%, #000 0%, rgba(0,0,0,.4) 55%, transparent 85%); }
.fd-pts { position: absolute; inset: 0; }
.pt { position: absolute; border-radius: 50%; background: #cfd8ff; box-shadow: 0 0 6px rgba(190, 205, 255, .8); }
.fd-vig { position: absolute; inset: 0; background: radial-gradient(130% 90% at 50% 45%, transparent 55%, rgba(0, 0, 0, .55) 100%); }
/* subtítulos: bloque centrado en la zona segura (x 72–900), base en y 1400 */
.subs { position: absolute; left: 72px; width: 828px; top: 1180px; height: 220px; z-index: 200; pointer-events: none; }
.sb { position: absolute; left: 0; right: 0; bottom: 0; display: flex; justify-content: center; opacity: 0; }
.sb-in { max-width: 790px; text-align: center; font: 800 62px/1.13 var(--font); letter-spacing: -.01em; color: #fff;
  text-shadow: 0 2px 14px rgba(0, 0, 0, .65), 0 0 2px rgba(0, 0, 0, .5); }
.sw { display: inline-block; opacity: 0; }
/* onda */
.onda { position: absolute; }
.on-l, .on-r { position: absolute; top: 0; height: 100%; overflow: hidden; }
.on-l { left: 0; } .on-flip { position: absolute; right: 0; top: 0; height: 100%; width: 100%; transform: scaleX(-1); }
.on-r .ot, .on-flip .ot { position: absolute; left: 0; top: 0; }
.on-r { -webkit-mask-image: linear-gradient(90deg, #000 55%, transparent 100%); }
.on-l { -webkit-mask-image: linear-gradient(270deg, #000 55%, transparent 100%); }
.onda { filter: drop-shadow(0 0 6px rgba(255, 160, 100, .55)); }
/* tarjeta de cámara / avatar */
.cam-card { position: absolute; border-radius: 34px; overflow: hidden;
  background: radial-gradient(90% 70% at 50% 30%, #222b44 0%, #141a2b 60%, #0e1220 100%);
  box-shadow: 0 0 0 1px rgba(255, 255, 255, .09), inset 0 1px 0 rgba(255, 255, 255, .08), 0 40px 90px rgba(0, 0, 0, .55); }
.cam-card .avatar { position: absolute; left: 50%; bottom: 0; transform: translateX(-50%); }
.glass { background: linear-gradient(160deg, rgba(255, 255, 255, .07), rgba(255, 255, 255, .025)); border: 1px solid rgba(255, 255, 255, .1);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .08), 0 30px 70px rgba(0, 0, 0, .45); }
/* píldora de frase */
.pill { position: absolute; left: 0; top: 0; padding: 0 30px; height: 74px; border-radius: 37px; display: flex; align-items: center; gap: 14px;
  font: 600 34px var(--mono); color: #fff3e6; white-space: nowrap; background: linear-gradient(180deg, rgba(255, 170, 110, .22), rgba(255, 130, 80, .12));
  border: 1.5px solid rgba(255, 190, 140, .7); box-shadow: 0 0 30px rgba(255, 140, 80, .45), inset 0 0 18px rgba(255, 170, 110, .18); opacity: 0; z-index: 150; }
.pill i { width: 12px; height: 12px; border-radius: 50%; background: #ffb070; box-shadow: 0 0 12px #ffb070; }
/* Claude Code (oscuro) */
.cc { position: relative; flex: 1; overflow: hidden; padding: 10px 14px; font: 15px/20px var(--mono); color: #e6e6e6; background: #1c1c1e; }
.cc .h { display: none; }
.cco { color: #d77757; } .ccg { color: #8b8b8b; } .cc .ok { color: #4ec97b; }
.cc-ban { display: flex; gap: 16px; align-items: center; padding: 6px 4px 12px; line-height: 19px; }
.cc-logo { font-size: 14px; line-height: 15px; white-space: pre; }
.cc-u { background: #2d2d2f; padding: 5px 8px; margin: 4px 0 8px; color: #f0f0f0; }
.cc-t { margin-top: 8px; } .cc-t b { color: #fff; } .cc-t .dot { color: #4ec97b; }
.cc-r { color: #a5a5a5; white-space: pre; }
.cc-code { margin: 4px 0 2px 26px; padding: 4px 0; border-left: 1px solid #3a3a3c; font-size: 14px; line-height: 19px; }
.cc-cl { white-space: pre; visibility: hidden; padding-left: 8px; }
.cc-cl .cln { color: #6e7681; }
.cc-cl .xg { color: #ef8c6e; } .cc-cl .xa { color: #9ecbff; } .cc-cl .xs { color: #a5d6a7; }
.cc-sp { margin-top: 10px; }
.cc-in { margin-top: 10px; }
.cc-in-b { border-top: 1px solid #5a5a5a; border-bottom: 1px solid #5a5a5a; padding: 5px 0; white-space: pre; color: #f0f0f0; }
.cc-in-h { padding: 4px 2px; font-size: 12.5px; }
.cc-k { display: inline-block; width: .6em; height: 1.15em; vertical-align: -.22em; background: #e6e6e6; opacity: 0; }
/* página de reservas */
.rn { position: absolute; inset: 0; background: linear-gradient(180deg, #f6f4ff 0%, #ffffff 46%); font-family: var(--ui); color: #17152b; }
.rn-top { height: 58px; display: flex; align-items: center; gap: 10px; padding: 0 28px; border-bottom: 1px solid #ece9f6; background: rgba(255,255,255,.8); }
.rn-top b { font-size: 18px; letter-spacing: -.01em; }
.rn-nav { margin-left: auto; display: flex; gap: 20px; font-size: 14px; color: #5c5975; }
.rn-live { display: flex; align-items: center; gap: 7px; margin-left: 12px; padding: 4px 11px; border-radius: 20px; background: #e6f8ee; color: #137a43; font-size: 13px; font-weight: 600; }
.rn-live i { width: 8px; height: 8px; border-radius: 50%; background: #1fb866; box-shadow: 0 0 0 3px rgba(31, 184, 102, .22); }
.rn-hero { padding: 34px 32px 6px; }
.rn-k { font-size: 12.5px; letter-spacing: .14em; color: #6c5cff; font-weight: 700; }
.rn-h { font-size: 38px; line-height: 1.08; font-weight: 700; letter-spacing: -.025em; margin-top: 8px; }
.rn-form { display: flex; justify-content: center; padding: 22px 0 0; }
.rn-form .wf { width: 560px; padding: 22px 30px 24px; }
.rn-form .wf-sub { margin: 4px 0 6px; }
.rn-form .wf-l { margin: 12px 0 5px; }
.rn-form .wf h3 { font-size: 21px; }
.rn-form .wf-in { height: 44px; font-size: 16px; }
.rn-form .wf-ph { line-height: 44px; }
.rn-form .wf-l { font-size: 13.5px; }
.rn-form .wf-btn { height: 46px; font-size: 16px; }
.dimv { position: absolute; inset: 0; background: #05070b; opacity: 0; z-index: 50; pointer-events: none; }
/* wireframes */
.wire { position: absolute; z-index: 30; pointer-events: none; }
.wire svg { position: absolute; inset: 0; overflow: visible; }
.wire rect, .wire line { fill: none; stroke: #9fb4ff; vector-effect: non-scaling-stroke; }
"""

# ------------------------------------------------------------------ JS común (antes del de cada escena)
JS = r"""
const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const at = (x) => Math.max(0, +(x - T0).toFixed(4));        // tiempo absoluto de la voz → tiempo de la escena
const W = (k) => at(PAL[k].s);                              // inicio de la palabra k (en la escena)
const WE = (k) => at(PAL[k].e);
const envA = (t) => { const f = Math.round(t * 30); return ENV[Math.max(0, Math.min(ENV.length - 1, f))] || 0; };   // t absoluto
// Fondo: partículas y luces en función del tiempo ABSOLUTO (las escenas empalman sin saltos)
function fondoV(M) {
  $$(".pt").forEach((p) => {
    const y0 = +p.dataset.y, v = +p.dataset.v;
    M.tl.fromTo(p, { y: y0 - v * T0 - 400 }, { y: y0 - v * (T0 + DUR) - 400, duration: DUR, ease: "none" }, 0);
  });
  const g = (t) => ({ x: Math.sin(t * 0.09) * 60, y: Math.cos(t * 0.07) * 50 });
  M.tl.fromTo("#fd-g1", g(T0), { ...g(T0 + DUR), duration: DUR, ease: "none" }, 0);
  const h = (t) => ({ x: Math.cos(t * 0.08) * 70, y: Math.sin(t * 0.06) * 60 });
  M.tl.fromTo("#fd-g2", h(T0), { ...h(T0 + DUR), duration: DUR, ease: "none" }, 0);
}
// Subtítulos: el trozo aparece con su primera palabra; cada palabra entra al decirla y se resalta mientras suena
function subsV(M) {
  $$(".sb").forEach((b) => {
    const a = +b.dataset.a, z = +b.dataset.b;
    if (a - T0 <= 0) M.tl.set(b, { opacity: 1 }, 0); else M.tl.set(b, { opacity: 1 }, at(a));
    if (z - T0 < DUR) M.tl.to(b, { opacity: 0, duration: 0.06 }, at(z - 0.05));   // se va antes de que entre el trozo siguiente (sin cruce)
    b.querySelectorAll(".sw").forEach((w) => {
      const s = +w.dataset.s, n = +w.dataset.n;
      if (s - T0 - 0.06 <= 0) M.tl.set(w, { opacity: 1, y: 0 }, 0);
      else M.tl.fromTo(w, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.16, ease: "power2.out", immediateRender: false }, at(s - 0.06));
      if (n - T0 > 0) {
        M.tl.set(w, { color: "#ffc46b", textShadow: "0 0 22px rgba(255,170,90,.55), 0 2px 14px rgba(0,0,0,.65)" }, at(s));
        M.tl.set(w, { color: "#ffffff", textShadow: "0 2px 14px rgba(0,0,0,.65), 0 0 2px rgba(0,0,0,.5)" }, at(n));
      }
    });
  });
}
// Onda: la tira se desplaza 150 px/s con el tiempo absoluto; el instante actual queda en el borde de nacimiento
function ondaV(M, oid, t0 = 0, t1 = DUR) {
  $$(`#${oid} .ot`).forEach((svg) => {
    const tot = +svg.dataset.total, PX = 150;
    const x = (t) => -(tot - (T0 + t) * PX);
    M.tl.fromTo(svg, { x: x(t0) }, { x: x(t1), duration: t1 - t0, ease: "none" }, t0);
  });
}
// Boca y parpadeo del avatar, con la envolvente real de la voz
function bocaV(M, aid, t0 = 0, t1 = DUR) {
  for (let t = t0; t < t1; t += 1 / 30) {
    const v = envA(T0 + t);
    M.tl.set(`#${aid}-boca`, { scaleY: 0.22 + 0.9 * Math.min(1, v * 1.15), scaleX: 1 - 0.12 * v, transformOrigin: "50% 50%" }, t);
  }
  for (let t = t0 + 0.9; t < t1; t += 3.1) M.tl.to(`#${aid}-ojos`, { scaleY: 0.1, transformOrigin: "50% 55%", duration: 0.07, yoyo: true, repeat: 1 }, t);
}
// Cámara vertical: lleva el punto lógico p (de la .screen) a (xc, yc) en píxeles reales
const camV = (M, t, s, p, d = 0.9, yc = 800, xc = 486, ease = "power2.inOut") =>
  M.tl.to("#mundo", { scale: s, x: xc - p.x * 1.25 * s, y: yc - p.y * 1.25 * s, duration: d, ease }, t);
const camSet = (M, t, s, p, yc = 800, xc = 486) => M.tl.set("#mundo", { scale: s, x: xc - p.x * 1.25 * s, y: yc - p.y * 1.25 * s }, t);
// Sonido: eventos propios (los mezcla sfx.py con fuentes CC0 verificadas); el motor deja los suyos (clic, escribir, linea…)
const sfx = (M, t, tipo, extra = {}) => M.sonido(t, tipo, extra);
"""


def escribir_v(nombre, cuerpo, css="", subs=True, excluir=(), mundo=True):
    """Escribe <proyecto>/<nombre>.html (1080x1920) con fondo, cuerpo (dentro de #mundo si mundo=True), subtítulos y JS."""
    t0, t1 = CORTES[nombre]
    dur = round(t1 - t0, 4)
    js_pre = (f"const T0 = {t0}, DUR = {dur};\nconst PAL = {json.dumps([{'s': p['s'], 'e': p['e'], 'w': p['w']} for p in PAL], ensure_ascii=False)};\n"
              f"const ENV = {json.dumps(ENV)};\nconst WIRE_FIN = {json.dumps(WIRE_FIN)}, WIRE_ROT = {json.dumps(WIRE_ROT)};\n" + JS)
    js = js_pre + open(os.path.join(AQUI, nombre + ".js"), encoding="utf-8").read()
    if os.environ.get("SUBS") == "0":
        subs = False
    contenido = fondo() + (f'<div id="mundo">{cuerpo}</div>' if mundo else cuerpo) + (subtitulos(nombre, excluir) if subs else "")
    html = pagina("escena", dur, escena("s", 0, dur, contenido), js, CSS + css, 1080, 1920)
    open(os.path.join(RAIZ, nombre + ".html"), "w", encoding="utf-8").write(html)
    print(f"{nombre}.html listo ({dur} s)")


# ------------------------------------------------------------------ wireframes (el gancho se desarma en líneas; la escena 2 arranca igual)
CAJA_TERM = (60, 360, 660, 440)
CAJA_NAV = (60, 320, 660, 560)
CAJA_CC = (60, 320, 660, 610)
# transformación final de los wireframes (capas explotadas en 3D) al cortar de la escena 1 a la 2: x, y, escala
WIRE_FIN = {"w1": (0, -90, 0.78), "w2": (30, 0, 0.74), "w3": (60, 110, 0.70)}
WIRE_ROT = {"rotationX": 12, "rotationY": -16, "transformPerspective": 1600}


def wireframe(wid, caja, kind="term", cls=""):
    x, y, w, h = caja
    tb = 28
    el = [f'<rect class="wr-box" x="0" y="0" width="{w}" height="{h}" rx="10" pathLength="1"/>',
          f'<line class="wr-in" x1="0" y1="{tb}" x2="{w}" y2="{tb}" pathLength="1"/>']
    el += [f'<circle cx="{14 + i * 18}" cy="14" r="5" class="wr-dot"/>' for i in range(3)]
    if kind == "term":
        filas = [(0.55, 0), (0.42, 0), (0.7, 1), (0.36, 1), (0.6, 1), (0.48, 0), (0.3, 1)]
        for i, (f, ind) in enumerate(filas):
            el.append(f'<rect class="wr-bar" x="{16 + ind * 24}" y="{tb + 22 + i * 30}" width="{(w - 40) * f:.0f}" height="10" rx="5"/>')
    elif kind == "nav":
        el.append(f'<rect class="wr-bar" x="{w * 0.18:.0f}" y="{tb + 12}" width="{w * 0.64:.0f}" height="20" rx="10"/>')
        el.append(f'<line class="wr-in" x1="0" y1="{tb + 44}" x2="{w}" y2="{tb + 44}" pathLength="1"/>')
        el.append(f'<rect class="wr-bar" x="28" y="{tb + 76}" width="{w * 0.62:.0f}" height="22" rx="8"/>')
        el.append(f'<rect class="wr-box2" x="{w * 0.12:.0f}" y="{tb + 130}" width="{w * 0.76:.0f}" height="{h - tb - 160:.0f}" rx="12" pathLength="1"/>')
        for i in range(3):
            el.append(f'<rect class="wr-bar" x="{w * 0.18:.0f}" y="{tb + 170 + i * 52}" width="{w * 0.64:.0f}" height="26" rx="7"/>')
    else:  # code
        filas = [(0.3, 0), (0.45, 1), (0.6, 2), (0.5, 2), (0.38, 1), (0.66, 2), (0.42, 3), (0.55, 3), (0.28, 1)]
        for i, (f, ind) in enumerate(filas):
            el.append(f'<rect class="wr-bar" x="{40 + ind * 22}" y="{tb + 22 + i * 28}" width="{(w - 90) * f:.0f}" height="9" rx="4.5"/>')
            el.append(f'<rect class="wr-bar wr-ln" x="14" y="{tb + 22 + i * 28}" width="12" height="9" rx="3"/>')
    return (f'<div class="wire {cls}" id="{wid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(el)}</svg></div>')


CSS += r"""
.wire .wr-box, .wire .wr-box2 { fill: rgba(120, 145, 255, .035); stroke: #a9bbff; stroke-width: 1.4; stroke-dasharray: 1; stroke-dashoffset: 0; }
.wire .wr-in { stroke: rgba(169, 187, 255, .55); stroke-width: 1; stroke-dasharray: 1; }
.wire .wr-dot { fill: none; stroke: rgba(169, 187, 255, .6); stroke-width: 1; }
.wire .wr-bar { fill: rgba(169, 187, 255, .16); stroke: none; }
.wire .wr-ln { fill: rgba(169, 187, 255, .1); }
.wire { filter: drop-shadow(0 0 10px rgba(120, 145, 255, .25)); }
"""


# ------------------------------------------------------------------ tarjeta de cámara con la persona ilustrada (escenas 2, 3 y 5)
CARD = (226, 330, 520, 620)      # px reales: x, y, ancho, alto (centrada en la zona segura)
WAVE = (106, 1010, 760, 110)


def tarjeta_cam(cid, aid="av", px=440, tc="00:00:14"):
    x, y, w, h = CARD
    esq = "".join(f'<i class="tc-e tc-e{k}"></i>' for k in range(4))
    return (f'<div class="tc-glow" id="{cid}-glow"></div>'
            f'<div class="tc-wrap" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="cam-card" id="{cid}-card" style="inset:0">{avatar(aid, px)}'
            f'<div class="tc-rec" id="{cid}-rec"><i></i>REC</div><div class="tc-tc" id="{cid}-tc">{tc}</div></div>'
            f'<div class="tc-esq" id="{cid}-esq">{esq}</div></div>')


CSS += r"""
.tc-wrap { position: absolute; transform-origin: 50% 50%; }
.tc-glow { position: absolute; left: 486px; top: 640px; width: 1100px; height: 1100px; margin: -550px 0 0 -550px; border-radius: 50%;
  background: radial-gradient(circle, rgba(130, 150, 255, .30) 0%, rgba(130, 150, 255, .10) 35%, rgba(130, 150, 255, 0) 65%); opacity: 0; pointer-events: none; }
.tc-rec { position: absolute; left: 26px; top: 24px; display: flex; align-items: center; gap: 10px; font: 600 24px var(--mono); color: #fff; letter-spacing: .08em; opacity: 0; }
.tc-rec i { width: 14px; height: 14px; border-radius: 50%; background: #ff4d4d; box-shadow: 0 0 12px #ff4d4d; }
.tc-tc { position: absolute; right: 26px; top: 24px; font: 500 24px var(--mono); color: rgba(255,255,255,.75); letter-spacing: .06em; opacity: 0; }
.tc-esq { position: absolute; inset: -26px; pointer-events: none; }
.tc-e { position: absolute; width: 64px; height: 64px; border: 0 solid rgba(255, 255, 255, .9); opacity: 0; filter: drop-shadow(0 0 6px rgba(160,180,255,.6)); }
.tc-e0 { left: 0; top: 0; border-left-width: 4px; border-top-width: 4px; border-top-left-radius: 14px; }
.tc-e1 { right: 0; top: 0; border-right-width: 4px; border-top-width: 4px; border-top-right-radius: 14px; }
.tc-e2 { left: 0; bottom: 0; border-left-width: 4px; border-bottom-width: 4px; border-bottom-left-radius: 14px; }
.tc-e3 { right: 0; bottom: 0; border-right-width: 4px; border-bottom-width: 4px; border-bottom-right-radius: 14px; }
"""
