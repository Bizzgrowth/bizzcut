# Piezas comunes del video de producto de Bizzgrowth Constructora (estilo "grabación de pantalla": Mac real, Safari a
# pantalla completa con el panel real de Constructora Horizonte capturado al 125 %, y un iPhone con el chat de WhatsApp al lado).
# Capturas: capturas/*.png de 3072 px de ancho = 1536 puntos lógicos (la página de Safari mide 1536 x 788).
# Coordenadas: puntos lógicos dentro de la página (CSS de la captura x 1,25).
import html as H
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
os.chdir(RAIZ)
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina, pantalla, menubar, safari, escena, CURSOR, SAFARI_MENUS  # noqa: E402

TIEMPOS = json.load(open(os.path.join(RAIZ, "tiempos.json"), encoding="utf-8"))
FECHA = "dom 13 dic"
HORA = "16:24"
Y = 76            # barra de menú + barra de Safari (puntos lógicos)
E = 1.25          # CSS px de la captura (zoom 125 %) → puntos lógicos
FAV_PANEL = '<img src="assets/favicon.svg" alt="" style="width:14px;height:14px;border-radius:3px"/>'
FAV_GH = ('<svg width="14" height="14" viewBox="0 0 16 16"><path fill="#1f2328" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
          '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 '
          '2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 '
          '2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 '
          '1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')


def L(v):
    """CSS px de la captura → puntos lógicos."""
    return round(v * E, 1)


def img(iid, nombre, top=0, estilo=""):
    return f'<img class="pg" id="{iid}" src="capturas/{nombre}.png" style="top:{top}px;{estilo}" alt=""/>'


def capa(cid, nombre, oculto=False, extra="", z=1):
    """Una captura dentro de la página; lo que se desplaza va en #<cid>-s (con sus recuadros)."""
    return (f'<div class="cap" id="{cid}" style="z-index:{z};{"opacity:0;" if oculto else ""}"><div class="cap-s" id="{cid}-s">'
            f'<img src="capturas/{nombre}.png" alt=""/>{extra}</div></div>')


def tapa(tid, x, y, w, h, color, estilo=""):
    return f'<div id="{tid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{color};z-index:7;{estilo}"></div>'


def recorte(rid, nombre, x, y, w, h, estilo=""):
    """Trozo de una captura en su sitio (x, y, w, h en puntos de la página): para cambiar solo una celda."""
    return (f'<div id="{rid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;z-index:6;{estilo}">'
            f'<img src="capturas/{nombre}.png" style="position:absolute;left:{-x}px;top:{-y}px;width:1536px" alt=""/></div>')


def hl3(hid, x, y, w, h, r=10):
    """Resaltado sutil (uno a la vez): azul de sistema, fino."""
    return f'<div class="hl3" id="{hid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px"></div>'


def mac(pagina_html, dominio="localhost", favicon=FAV_PANEL, extra="", tinte="#f6f6f6"):
    """Mac a pantalla completa con Safari (el panel corre en el equipo: localhost)."""
    return pantalla("cam", menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)
                    + f'<div class="app">{safari("sf", dominio, pagina_html, favicon=favicon, tinte=tinte)}</div>'
                    + CURSOR("cur")) + extra


# ---------------------------------------------------------------- iPhone con WhatsApp (la clienta escribe a la tienda)
SIGNAL = '<svg width="18" height="12" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
WIFI_W = '<svg width="16" height="12" viewBox="0 0 16 12"><path d="M8 11.5l2.2-2.6a3.4 3.4 0 00-4.4 0zM3.4 6.4l1.2 1.4a5.3 5.3 0 016.8 0l1.2-1.4a7.2 7.2 0 00-9.2 0zM1 3.6l1.2 1.4a9 9 0 0111.6 0L15 3.6a10.9 10.9 0 00-14 0z"/></svg>'
BAT_W = '<svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor" opacity=".4"/><rect x="2" y="2" width="17" height="8" rx="1.6"/><path d="M24 4v4a2 2 0 000-4z" opacity=".4"/></svg>'
CHEV_IOS = '<svg width="12" height="20" viewBox="0 0 12 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2L2 10l8 8"/></svg>'
TICKS = '<svg width="16" height="11" viewBox="0 0 16 11"><path d="M1 6l3 3 6-7M6 9l1 1 6-8" stroke="#53bdeb" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'


def telefono(pid, pantallas, x, y, escala=1.0, hora="16:24"):
    """iPhone de 390 x 844 (pantalla) con marco fino y Dynamic Island."""
    return (f'<div class="phone" id="{pid}" style="left:{x}px;top:{y}px;transform:scale({escala})">'
            f'<div class="ph-btn b1"></div><div class="ph-btn b2"></div><div class="ph-btn b3"></div><div class="ph-btn b4"></div>'
            f'<div class="ph-scr-w"><div class="ph-island"></div>{pantallas}'
            f'<div class="ph-status"><span>{hora}</span><span class="ph-si">{SIGNAL}{WIFI_W}{BAT_W}</span></div>'
            f'<div class="ph-home"></div></div></div>')


def wa_chat(sid, nombre, mensajes, avatar="assets/avatar_horizonte.svg", oculto=False):
    """Chat de WhatsApp (iOS) de la clienta con la tienda. mensajes: [(id, 'in'|'out', html, hora)] o
    [(id, 'foto', ruta, hora)]; 'out' = lo que escribe la clienta, 'in' = la asistente de la tienda.
    Los mensajes empiezan ocultos (display:none): se muestran con M.on(#id) y empujan hacia arriba a los anteriores."""
    burb = ""
    for mid, lado, txt, hora in mensajes:
        if lado == "audio":   # nota de voz enviada (txt = duración «0:42»)
            barras = "".join(f'<i style="height:{h}px"></i>' for h in (6,10,16,9,20,14,22,12,8,18,24,15,10,19,13,7,16,21,11,9,17,12,6,14,20,10,8,13))
            burb += (f'<div class="wa-m out wa-aud" id="{mid}"><span class="wa-play">▶</span><span class="wa-ondas">{barras}</span>'
                     f'<span class="wa-adur">{txt}</span><span class="wa-hr">{hora}{TICKS}</span></div>')
            continue
        if lado == "fotos":   # fotos enviadas (txt = [rutas])
            imgs = "".join(f'<img src="{r}" alt=""/>' for r in txt)
            burb += (f'<div class="wa-m out wa-fotos" id="{mid}">{imgs}<span class="wa-hr wa-hr-f">{hora}{TICKS}</span></div>')
            continue
        if lado == "doc":     # documento recibido (txt = (nombre, detalle))
            burb += (f'<div class="wa-m in wa-doc" id="{mid}"><span class="wa-pdf">PDF</span><span class="wa-dn"><b>{txt[0]}</b>'
                     f'<i>{txt[1]}</i></span><span class="wa-hr">{hora}</span></div>')
            continue
        if lado == "foto":
            burb += (f'<div class="wa-m in wa-foto" id="{mid}"><img src="{txt}" alt=""/>'
                     f'<span class="wa-hr wa-hr-f">{hora}</span></div>')
            continue
        tk = TICKS if lado == "out" else ""
        burb += (f'<div class="wa-m {lado}" id="{mid}"><span class="wa-tx">{txt}</span>'
                 f'<span class="wa-hr">{hora}{tk}</span></div>')
    return (f'<div class="ph-scr wa-chat" id="{sid}" style="{"opacity:0" if oculto else ""}">'
            f'<div class="wc-top"><span class="wc-back">{CHEV_IOS}</span><img class="wc-av" src="{avatar}" alt=""/>'
            f'<span class="wc-n"><b>{nombre}</b><i id="{sid}-st">Cuenta de empresa</i></span>'
            '<span class="wc-ic"><svg width="24" height="18" viewBox="0 0 24 18" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="1" y="2" width="15" height="14" rx="3"/><path d="M16 7l7-4v12l-7-4z"/></svg>'
            '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#007aff" stroke-width="1.8"><path d="M4 2h3l2 5-2 1.5a11 11 0 005 5L13.5 11l5 2v3a2 2 0 01-2 2A15 15 0 012 4a2 2 0 012-2z"/></svg></span></div>'
            f'<div class="wc-body" id="{sid}-body"><div class="wc-fecha">Hoy</div>{burb}'
            f'<div class="wa-m in wa-typing" id="{sid}-typ"><i></i><i></i><i></i></div></div>'
            '<div class="wc-bar"><span class="wc-plus">+</span><span class="wc-in"></span>'
            '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="2" y="5" width="18" height="13" rx="3"/><circle cx="11" cy="11.5" r="3.5"/></svg>'
            '<svg width="18" height="22" viewBox="0 0 18 22" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="5" y="1" width="8" height="13" rx="4"/><path d="M2 10a7 7 0 0014 0M9 17v4"/></svg></div></div>')


def fijo(fid, nombre, oculto=False):
    """Barra lateral y barra superior fijas del panel (de la captura corta) sobre una captura alta que se desplaza."""
    return (f'<div id="{fid}" style="position:absolute;left:0;top:0;width:1536px;height:788px;z-index:6;pointer-events:none;{"opacity:0;" if oculto else ""}">'
            + recorte(fid + "-l", nombre, 0, 0, 370, 788) + recorte(fid + "-t", nombre, 370, 0, 1166, 76) + '</div>')


def pdf_capa(cid, nombre, extra="", oculto=True):
    """El PDF abierto en Safari: fondo gris y la página centrada (980 puntos de ancho)."""
    return (f'<div class="cap" id="{cid}" style="z-index:9;{"opacity:0;" if oculto else ""}"><div class="cap-s" id="{cid}-s" style="height:1500px;background:#8a8a8a">'
            f'<img src="capturas/{nombre}.png" style="position:absolute;left:278px;top:24px;width:980px;box-shadow:0 3px 14px rgba(0,0,0,.35)" alt=""/>'
            f'{extra}</div></div>')


# ---------------------------------------------------------------- los chats (textos reales del CRM donde los hay)
# Franjas libres (martes 15: 9:00, 10:00, 12:00), reserva apartada, borrador P-0133 ($1672.10), preguntas, total aprobado
# ($2149.35, orden #7): respuestas reales de la API del CRM (registro/flujo_*.json).
PH_X, PH_Y, PH_S = 24, 70, 1.0   # el iPhone cabe entero sobre la barra lateral (borde en x = 462 px)
CHAT_GABY = [
    ("g1", "out", "Hola, buenas tardes. Quiero remodelar el baño de mi departamento en Cumbayá, mide más o menos 2 x 2,5 m. ¿Cuánto me costaría?", "16:05"),
    ("g2", "in", "¡Hola, Gabriela! Gracias por escribir a Constructora Horizonte. Un baño de ese tamaño, con piso, cerámica de pared y "
                 "sanitarios nuevos, suele estar entre <b>$1,800 y $2,500</b>. Para darle el precio exacto le ofrecemos una "
                 "<b>visita técnica gratis</b>. ¿Le queda bien el martes 15 a las 9:00, 10:00 o 12:00?", "16:05"),
    ("g3", "out", "El martes a las 10:00 está perfecto 👍", "16:06"),
    ("g4", "in", "Listo ✅ Su visita técnica quedó apartada para el <b>martes 15 de diciembre a las 10:00</b>. "
                 "En un momento el equipo se la confirma.", "16:06"),
]
CHAT_MAESTRO = [
    ("b1", "audio", "0:38", "16:18"),
    ("b2", "fotos", ["assets/bano_antes_1.jpg", "assets/bano_antes_2.jpg"], "16:18"),
    ("b3", "in", "Armé el borrador del baño de la Sra. López. Me faltan dos datos para cerrarlo.<br><br>"
                 "<b>Borrador P-0133</b> · Gabriela López · Remodelación de baño<br>"
                 "• G03 Demolición de azulejo o cerámica de muro: 18 m² = $108<br>"
                 "• P03 Suministro de cerámica de muro 30x60: 20 m² = $320<br>"
                 "• P04 Colocación de cerámica en muro: 20 m² = $300<br>• …<br>"
                 "Subtotal $1454.00 + IVA 15 % $218.10 = <b>Total $1672.10</b><br><br>"
                 "Preguntas:<br>• ¿Quién pone el WC y la regadera, ustedes o la clienta?<br>"
                 "• ¿Cuántos metros cuadrados tiene el plafón?", "16:19"),
    ("b4", "out", "El WC y la regadera los pone Horizonte, gama media. El plafón es de 5 metros cuadrados.", "16:20"),
    ("b5", "out", "Aprobar", "16:20"),
    ("b6", "in", "Listo, presupuesto <b>P-0133</b> por <b>$2149.35</b> creado (orden #7).", "16:20"),
]
CHAT_OBRA = [
    ("o1", "fotos", ["assets/tarrajeo.jpg", "assets/bloques.jpg", "assets/silo.jpg"], "16:08"),
    ("o2", "out", "Parte de hoy, Casa Los Pinos: se terminó el tarrajeo del segundo piso, pero paramos a media tarde por falta "
                  "de cemento. Quedan 2 sacos y necesitamos 20. Fuimos 6.", "16:08"),
    ("o3", "in", "Anotado ✅ Parte del domingo 13 en Casa Los Pinos.", "16:08"),
]


def fono(chat, mensajes, hora="16:24"):
    return telefono("ph", wa_chat(chat, "Constructora Horizonte", mensajes), PH_X, PH_Y, PH_S, hora=hora)


CSS = """
.wall { background: linear-gradient(150deg, #a9bedf 0%, #c9b8dc 45%, #e9c9b5 100%) !important; }
.pg { position:absolute; left:0; top:0; width:1536px; display:block; }
.cap { position:absolute; left:0; top:0; width:1536px; }
.cap img { display:block; width:1536px; }
.cap-s { position:relative; }
.hl3 { position:absolute; box-shadow: 0 0 0 3px rgba(10,122,255,.8), 0 0 0 9px rgba(10,122,255,.14); background: rgba(10,122,255,.04);
       opacity:0; pointer-events:none; z-index:8; }
/* iPhone */
.phone { position:absolute; width:414px; height:868px; border-radius:68px; background:#1d1d1f; padding:12px; transform-origin:0 0; z-index:40;
         box-shadow: 0 0 0 2px #3a3a3c, 0 50px 110px rgba(0,0,0,.35), 0 16px 36px rgba(0,0,0,.22); }
.ph-btn { position:absolute; background:#2c2c2e; border-radius:3px; width:4px; }
.ph-btn.b1 { left:-4px; top:170px; height:34px; } .ph-btn.b2 { left:-4px; top:225px; height:62px; }
.ph-btn.b3 { left:-4px; top:300px; height:62px; } .ph-btn.b4 { right:-4px; top:250px; height:96px; }
.ph-scr-w { position:relative; width:390px; height:844px; border-radius:56px; overflow:hidden; background:#fff; font-family: var(--ui); }
.ph-island { position:absolute; left:50%; top:11px; width:124px; height:36px; margin-left:-62px; border-radius:20px; background:#000; z-index:9; }
.ph-status { position:absolute; left:0; right:0; top:0; height:54px; display:flex; align-items:center; justify-content:space-between;
             padding:4px 34px 0 46px; font:600 17px var(--ui); color:#000; z-index:8; }
.ph-si { display:flex; gap:6px; align-items:center; } .ph-si svg { fill: currentColor; }
.ph-home { position:absolute; left:50%; bottom:8px; width:140px; height:5px; margin-left:-70px; border-radius:3px; background:#111; z-index:9; }
.ph-scr { position:absolute; inset:0; }
.wa-chat { background:#efe7de; }
.wc-top { position:absolute; left:0; right:0; top:0; height:104px; padding-top:54px; background:#f6f6f6; border-bottom:1px solid #ddd;
          display:flex; align-items:center; gap:10px; padding-left:10px; padding-right:16px; z-index:5; }
.wc-back { color:#007aff; display:inline-flex; }
.wc-av { width:38px; height:38px; border-radius:19px; object-fit:cover; }
.wc-n { display:flex; flex-direction:column; flex:1; } .wc-n b { font:600 16px var(--ui); color:#000; } .wc-n i { font-style:normal; font-size:12.5px; color:#667781; }
.wc-ic { display:flex; gap:22px; align-items:center; }
.wc-body { position:absolute; left:0; right:0; top:104px; bottom:84px; padding:12px; display:flex; flex-direction:column; gap:7px;
           justify-content:flex-end; overflow:hidden; }
.wc-fecha { align-self:center; background:#fff; color:#54656f; font-size:12.5px; padding:4px 10px; border-radius:8px; margin-bottom:6px; box-shadow:0 1px .5px rgba(0,0,0,.13); }
.wa-m { max-width:80%; padding:7px 10px 6px; border-radius:10px; font-size:16px; line-height:1.34; color:#111b21; position:relative;
        box-shadow:0 1px .5px rgba(0,0,0,.13); display:none; flex-shrink:0; }
.wa-m.in { align-self:flex-start; background:#fff; border-top-left-radius:3px; }
.wa-m.out { align-self:flex-end; background:#d9fdd3; border-top-right-radius:3px; }
.wa-m b { font-weight:600; }
.wa-hr { float:right; margin:6px 0 -4px 10px; font-size:11px; color:#667781; display:inline-flex; gap:3px; align-items:center; }
.wa-foto { padding:3px; width:228px; }
.wa-foto img { display:block; width:222px; height:250px; object-fit:cover; border-radius:8px; }
.wa-hr-f { position:absolute; right:10px; bottom:8px; color:#fff; text-shadow:0 1px 2px rgba(0,0,0,.5); margin:0; }
.wa-aud { display:none; align-items:center; gap:10px; width:262px; padding:9px 10px 7px; }
.wa-play { width:30px; height:30px; border-radius:15px; background:#5f6b73; color:#fff; font-size:12px; display:flex; align-items:center; justify-content:center; flex-shrink:0; }
.wa-ondas { display:flex; align-items:center; gap:2px; height:26px; flex:1; } .wa-ondas i { width:3px; border-radius:2px; background:#7c8b94; display:block; }
.wa-adur { font-size:12px; color:#667781; position:absolute; left:52px; bottom:4px; }
.wa-aud .wa-hr { position:absolute; right:10px; bottom:4px; margin:0; }
.wa-fotos { padding:3px; width:250px; display:none; }
.wa-fotos img { display:inline-block; width:120px; height:150px; object-fit:cover; border-radius:7px; margin:1px; vertical-align:top; }
.wa-doc { display:none; width:262px; }
.wa-doc .wa-pdf { display:inline-flex; width:38px; height:46px; border-radius:5px; background:#e5484d; color:#fff; font:700 12px var(--ui); align-items:center; justify-content:center; vertical-align:middle; margin-right:10px; }
.wa-doc .wa-dn { display:inline-flex; flex-direction:column; vertical-align:middle; max-width:180px; } .wa-dn b { font-size:14.5px; font-weight:600; } .wa-dn i { font-style:normal; font-size:12px; color:#667781; }
.wa-typing { padding:12px 14px; } .wa-typing i { display:inline-block; width:8px; height:8px; border-radius:4px; background:#9aa3a8; margin:0 2px; }
.wc-bar { position:absolute; left:0; right:0; bottom:0; height:84px; background:#f6f6f6; border-top:1px solid #ddd; display:flex; align-items:flex-start;
          gap:12px; padding:10px 14px 0; }
.wc-plus { color:#007aff; font-size:30px; line-height:30px; }
.wc-in { flex:1; height:34px; border-radius:17px; background:#fff; border:1px solid #ddd; }
"""


def prelude(take, dur):
    pal = json.dumps(TIEMPOS[take]["pal"], ensure_ascii=False)
    txt = json.dumps(TIEMPOS[take].get("texto", ""), ensure_ascii=False)
    return f"""
const DUR = {dur};
const PAL = {pal};
const TXT = {txt}, FIN = {TIEMPOS[take]["fin"]};
const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → final de la palabra. */
function w(q, k = 1, fin = false) {{
  const qq = _n(q); let c = 0;
  for (const p of PAL) {{ if (_n(p[2]).startsWith(qq)) {{ c++; if (c === k) return fin ? p[1] : p[0]; }} }}
  throw new Error("palabra no encontrada: " + q + " #" + k);
}}
/** Un solo resaltado sutil a la vez. */
function marcar(tl, sel, t0, t1) {{
  tl.fromTo(sel, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, t0);
  if (t1 != null) tl.to(sel, {{ opacity: 0, duration: 0.35 }}, t1);
}}
/** Cambio de estado de la interfaz: lo que sale desaparece y lo que entra aparece en el mismo instante. */
function estado(tl, sale, entra, t) {{ tl.set(entra, {{ opacity: 1 }}, t); if (sale) tl.set(sale, {{ opacity: 0 }}, t + 0.02); }}
/** Punto de pantalla desde coordenadas de la página (suma la barra de Safari). */
const pt = (x, y) => ({{ x, y: y + {Y} }});
/** Un mensaje del chat: «escribiendo…» y luego la burbuja (in), o la burbuja de la clienta (out). */
function msgIn(M, chat, id, t, esc = 0.9) {{ M.on(`#${{chat}}-typ`, t - esc, "block"); M.off(`#${{chat}}-typ`, t); M.on(`#${{id}}`, t, "block"); M.sonido(t, "respuesta"); }}
/** Zoom suave hacia un punto de la página (mismo encuadre que M.cam), animado o de golpe. */
function marco(s, px, py) {{ return {{ scale: s, x: Math.min(0, Math.max(1920 - 1920 * s, 960 - px * 1.25 * s)), y: Math.min(0, Math.max(1080 - 1080 * s, 540 - (py + {Y}) * 1.25 * s)) }}; }}
function zoom(M, t, s, px, py, d = 1.1) {{ M.tl.to("#cam", {{ ...marco(s, px, py), duration: d, ease: "power2.inOut" }}, t); }}
function zoomYa(M, t, s, px, py) {{ M.tl.set("#cam", marco(s, px, py), t); }}
function desZoom(M, t, d = 1.0) {{ M.tl.to("#cam", {{ scale: 1, x: 0, y: 0, duration: d, ease: "power2.inOut" }}, t); }}
/** Desplaza una captura alta (y en puntos de la página). */
function bajar(M, sels, t, y, d = 1.2) {{ [].concat(sels).forEach((s) => M.tl.to(s, {{ y: -y, duration: d, ease: "sine.inOut" }}, t)); }}
function bajarYa(M, sels, t, y) {{ [].concat(sels).forEach((s) => M.tl.set(s, {{ y: -y }}, t)); }}
function msgOut(M, id, t) {{ M.on(`#${{id}}`, t, "block"); M.sonido(t, "envio", {{ db: -8 }}); }}
"""


def escribir(nombre, cuerpo, css=""):
    dur = TIEMPOS[nombre]["dur"]
    js = open(os.path.join(AQUI, nombre + ".js"), encoding="utf-8").read()
    open(nombre + ".html", "w", encoding="utf-8").write(pagina("escena", dur, cuerpo, prelude(nombre, dur) + js, CSS + css))
    os.makedirs(os.path.join(RAIZ, "meta"), exist_ok=True)
    json.dump({"take": nombre, "dur": dur}, open(os.path.join(RAIZ, "meta", nombre + ".json"), "w"))
    print(f"{nombre}.html listo ({dur} s)")


def pantalla_escena(nombre, pagina_html, extra="", css="", dominio="localhost", favicon=FAV_PANEL, tinte="#f6f6f6"):
    dur = TIEMPOS[nombre]["dur"]
    escribir(nombre, escena("s", 0, dur, mac(pagina_html, dominio, favicon, extra, tinte)), css=css)
