# Piezas compartidas de «Las notas de voz de Sebastián» (vertical 1080x1920, 30 fps).
# Tiempos: voz/palabras.json (WordBoundary de edge-tts, frase por frase, verificado con faster-whisper).
# La voz entra en el video a LEAD s. Cada escena es un tramo [t0, t1) del tiempo global; dentro, el tiempo empieza en 0.
#
# REGLA DE CAPAS (lo que falló antes): todo lo que se toca (persona, silla, escritorio, laptop, taza, celular, asiento,
# ventana del bus) vive en UNA sola capa (#<id>-sala) y se mueve junto. Solo el fondo lejano (#<id>-ciudad, lo que se ve
# por la ventana) tiene parallax, y leve. La cámara mueve toda la escena junta, escala máxima 1.06.
import os, sys, json, math, html as H
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina  # noqa: E402

ANCHO, ALTO, FPS = 1080, 1920, 30
LEAD = 0.3
OFF_WB = 0.05     # WordBoundary marca ~50–70 ms antes del arranque audible (medido contra la energía y whisper)
PROY = os.path.dirname(AQUI)
PAL = [dict(p) for p in json.load(open(os.path.join(PROY, "voz", "palabras.json"), encoding="utf-8"))]
for p in PAL:
    p["g0"], p["g1"] = p["t0"] + OFF_WB + LEAD, p["t1"] + OFF_WB + LEAD
FIN_VOZ = PAL[-1]["g1"]
TOTAL = round((FIN_VOZ + 2.2) * FPS) / FPS
ENV = json.load(open(os.path.join(PROY, "voz", "env.json")))   # RMS cada 10 ms (tiempo de voz_raw)


def env_global(t):
    """Nivel de la voz (0–1) en el segundo global t."""
    i = int((t - LEAD) * 100)
    return ENV[i] if 0 <= i < len(ENV) else 0.0


def _n(s):
    import re
    return re.sub(r"[^\wáéíóúñü]", "", s.lower())


def idx(frase, desde=0):
    f = [_n(x) for x in frase.split()]
    for i in range(desde, len(PAL)):
        if [_n(PAL[i + k]["w"]) for k in range(len(f)) if i + k < len(PAL)] == f:
            return i
    raise ValueError("no está: " + frase)


def _corte(i):   # mitad de la pausa antes de la palabra i, en fotogramas exactos
    return round((PAL[i - 1]["g1"] + PAL[i]["g0"]) / 2 * FPS) / FPS


INICIOS = [("01_gancho", 0), ("02_jefa", "Viernes,"), ("03_panico", "Sebastián odia"), ("04_grabador", "Y su grabador"),
           ("05_bus", "Así que,"), ("06_celular", "Bueno, imagínate"), ("07_lunes", "El lunes,"),
           ("08_tutorial", "Entras con"), ("09_sincronia", "Cada pantalla,"), ("10_jefa", "Su jefa lo"),
           ("11_tarjeta", "¿Quieres tutoriales")]
PLAN = {}
_b, _i = [], 0
for _, f in INICIOS:
    if f == 0:
        _b.append(0)
    else:
        _i = idx(f, _i)
        _b.append(_corte(_i))
_b.append(TOTAL)
for k, (nom, _) in enumerate(INICIOS):
    PLAN[nom] = (_b[k], _b[k + 1])


class Beats(dict):
    __getattr__ = dict.__getitem__


class Escena:
    def __init__(self, nombre):
        self.nombre = nombre
        self.t0, self.t1 = PLAN[nombre]
        self.dur = round((self.t1 - self.t0) * FPS) / FPS
        self.sfx = []

    def w(self, frase, fin=False):
        """Tiempo LOCAL en que empieza (o termina, fin=True) la frase dicha (busca desde el inicio de la escena)."""
        i0 = next(i for i, p in enumerate(PAL) if p["g0"] >= self.t0 - 0.05)
        i = idx(frase, i0)
        n = len(frase.split())
        return round((PAL[i + n - 1]["g1"] if fin else PAL[i]["g0"]) - self.t0, 3)

    def palabras(self):
        return [dict(w=p["w"], voz=p["voz"], t0=round(p["g0"] - self.t0, 3), t1=round(p["g1"] - self.t0, 3))
                for p in PAL if self.t0 - 0.01 <= p["g0"] < self.t1]

    def env(self, t0, t1, paso=1 / 30):
        """Niveles de la voz entre los tiempos locales t0 y t1."""
        n = int((t1 - t0) / paso)
        return [env_global(self.t0 + t0 + k * paso) for k in range(n)]

    def s(self, t, fuente, db=-20.0, **kw):
        """Efecto en tiempo local. fuente: 'ui:<familia>/<nombre>' (cc0ui), 'bank:<nombre>' o 'cc0:<nombre>'."""
        self.sfx.append(dict(t=round(t, 3), f=fuente, db=db, **kw))


# ================================================================ paleta (ciudad al atardecer: azules y turquesas, acentos cálidos)
C = dict(
    tinta="#13293d", crema="#fff7ec", navy="#1f4e79", turq="#13a39b", turq2="#0d7f7a", coral="#f2674b", ambar="#ffbe5c",
    naranja="#ff8a3d", cielo1="#3d6fa8", cielo2="#7fb1d6", cielo3="#ffc58c", cielo4="#ff9a6b",
    piel="#c98b62", piel2="#a86c47", pelo="#1d1820",
    pielj="#f1c39d", pielj2="#dc9f78", peloj="#4a2a2c",
    hood="#17a598", hood2="#0f7d77", blazer="#f0714f", blazer2="#c9533a",
)
VOZ_COLOR = {"N": "#1f4e79", "J": "#e2553a", "S": "#0f978f"}


# ================================================================ Sebastián (SVG, viewBox 0 0 400 470; el torso sigue hacia abajo)
def _bocas(vid, boca, cy):
    d = {
        "sonrisa": f'<path d="M181 {cy - 3} Q200 {cy + 14} 219 {cy - 3}" stroke="#6e2a2a" stroke-width="6" stroke-linecap="round" fill="none"/>',
        "feliz": f'<path d="M176 {cy - 6} Q200 {cy + 28} 224 {cy - 6} Z" fill="#6e2a2a"/><path d="M181 {cy - 5} L219 {cy - 5} L217 {cy + 1} L183 {cy + 1}Z" fill="#fff"/><path d="M189 {cy + 10} Q200 {cy + 19} 211 {cy + 10} Q200 {cy + 6} 189 {cy + 10}Z" fill="#e57a6e"/>',
        "neutra": f'<path d="M187 {cy + 3} L213 {cy + 3}" stroke="#6e2a2a" stroke-width="6" stroke-linecap="round"/>',
        "preocupada": f'<path d="M182 {cy + 7} Q191 {cy - 1} 200 {cy + 5} Q209 {cy + 11} 218 {cy + 3}" stroke="#6e2a2a" stroke-width="5.5" stroke-linecap="round" fill="none"/>',
        "abierta": f'<ellipse cx="200" cy="{cy + 3}" rx="13" ry="10" fill="#5e2226"/><path d="M190 {cy + 8} Q200 {cy + 13} 210 {cy + 8} Q200 {cy + 4} 190 {cy + 8}Z" fill="#e57a6e"/>',
        "o": f'<ellipse cx="200" cy="{cy + 4}" rx="8" ry="11" fill="#5e2226"/>',
        "mueca": f'<path d="M176 {cy - 4} L224 {cy - 4} Q224 {cy + 16} 200 {cy + 16} Q176 {cy + 16} 176 {cy - 4}Z" fill="#fff" stroke="#6e2a2a" stroke-width="4.5" stroke-linejoin="round"/>'
                 f'<path d="M176 {cy + 5} L224 {cy + 5} M188 {cy - 4} L188 {cy + 15} M200 {cy - 4} L200 {cy + 16} M212 {cy - 4} L212 {cy + 15}" stroke="#6e2a2a" stroke-width="2.5"/>',
        "ladeada": f'<path d="M184 {cy + 4} Q204 {cy + 10} 221 {cy - 6}" stroke="#6e2a2a" stroke-width="6" stroke-linecap="round" fill="none"/>',
    }
    return "".join(f'<g id="{vid}-m-{k}" style="opacity:{1 if k == boca else 0}">{v}</g>' for k, v in d.items())


BOCAS = ["sonrisa", "feliz", "neutra", "preocupada", "abierta", "o", "mueca", "ladeada"]


def _ojos(vid, ojo_y, xs, color_par, ojos="abiertos"):
    ab = 0 if ojos == "cerrados" else 1
    l = {"abiertos": 0, "cansados": 0.5, "cerrados": 0}[ojos]
    a, b = xs
    return (f'<g id="{vid}-ojos" style="opacity:{ab}">'
            f'<ellipse cx="{a}" cy="{ojo_y}" rx="9.5" ry="12" fill="#1b1418"/><ellipse cx="{b}" cy="{ojo_y}" rx="9.5" ry="12" fill="#1b1418"/>'
            f'<circle cx="{a + 3}" cy="{ojo_y - 5}" r="3.4" fill="#fff"/><circle cx="{b + 3}" cy="{ojo_y - 5}" r="3.4" fill="#fff"/></g>'
            f'<g id="{vid}-par" fill="{color_par}" style="opacity:{ab}">'
            f'<ellipse class="lid" cx="{a}" cy="{ojo_y}" rx="14" ry="16.5" data-l="{l}"/><ellipse class="lid" cx="{b}" cy="{ojo_y}" rx="14" ry="16.5" data-l="{l}"/></g>'
            f'<g id="{vid}-cerr" style="opacity:{1 - ab}" stroke="#1b1418" stroke-width="5" fill="none" stroke-linecap="round">'
            f'<path d="M{a - 12} {ojo_y + 2} Q{a} {ojo_y + 12} {a + 12} {ojo_y + 2}"/><path d="M{b - 12} {ojo_y + 2} Q{b} {ojo_y + 12} {b + 12} {ojo_y + 2}"/></g>')


def sebastian(vid, ancho=400, boca="sonrisa", brazo=None, ojos="abiertos", audifonos=True, estilo="", cel_pantalla=False):
    """Sebastián de frente (busto). Ids: #vid-cabp > #vid-cab (cabeza), #vid-torso, #vid-par (párpados .lid), #vid-cejaL/R,
    #vid-m-<boca>, #vid-sudor (gota), #vid-glow (luz de pantalla en la cara), #vid-brazo (brazo con celular si brazo="cel")."""
    al = ancho * 470 / 400
    oy = 198
    brz = ""
    if brazo == "cel":   # su brazo derecho (a nuestra izquierda) sube con el celular frente a la boca
        brz = (f'<g id="{vid}-brazo">'
               f'<path d="M30 660 C52 570 104 460 146 374 L200 396 C166 476 124 580 112 660 Z" fill="url(#{vid}-hd)"/>'
               f'<path d="M64 600 C88 530 118 466 150 404" stroke="{C["hood2"]}" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>'
               f'<path d="M142 370 L202 394 L194 414 L134 390Z" fill="{C["hood2"]}"/>'
               f'<g transform="translate(14 76)">'
               f'<g transform="rotate(-10 170 262)">'
               f'<rect x="140" y="196" width="62" height="122" rx="13" fill="#1d2633"/>'
               f'<rect x="143" y="199" width="56" height="116" rx="11" fill="{"#2b3a4d" if not cel_pantalla else "#dfe9ee"}"/>'
               f'<rect x="150" y="206" width="22" height="30" rx="7" fill="#141a22"/><circle cx="156" cy="214" r="4.2" fill="#3a4a5e"/><circle cx="166" cy="228" r="4.2" fill="#3a4a5e"/>'
               f'<path d="M146 300 L196 300" stroke="#fff" stroke-opacity=".08" stroke-width="3"/></g>'
               f'<path d="M136 318 C130 290 140 262 160 256 C168 254 176 258 178 266 L182 290 C190 292 196 300 194 312 C192 326 178 334 162 334 C148 334 140 328 136 318Z" fill="url(#{vid}-sk)"/>'
               f'<path d="M150 270 C160 266 170 268 176 276 M146 284 C158 280 170 282 178 290 M146 298 C158 294 170 296 180 304" stroke="{C["piel2"]}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
               f'</g></g>')
    if brazo == "taza":   # su brazo derecho sube con el café; la taza queda junto a su cara, por encima de la laptop
        brz = (f'<g id="{vid}-brazo">'
               f'<path d="M-6 660 C-4 560 14 440 40 330 L104 340 C90 440 80 560 78 660 Z" fill="url(#{vid}-hd)"/>'
               f'<path d="M30 600 C36 520 46 440 62 360" stroke="{C["hood2"]}" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>'
               f'<path d="M36 322 L106 332 L102 352 L32 342Z" fill="{C["hood2"]}"/>'
               f'<g id="{vid}-tz"><g id="{vid}-tzv" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".75"><path d="M52 186 C42 172 62 164 52 148"/><path d="M76 186 C66 172 86 164 76 148"/></g>'
               f'<path d="M108 226 C134 226 134 264 106 264" stroke="{C["coral"]}" stroke-width="11" fill="none"/>'
               f'<path d="M24 198 L112 198 L104 288 C103 296 96 300 88 300 L48 300 C40 300 33 296 32 288 Z" fill="{C["coral"]}"/>'
               f'<path d="M36 208 L44 288" stroke="#fff" stroke-width="6" opacity=".3" stroke-linecap="round"/>'
               f'<ellipse cx="68" cy="198" rx="44" ry="9" fill="#4a2c1e"/></g>'
               f'<path d="M30 292 C26 270 40 252 60 250 C76 248 92 256 96 270 C100 286 96 310 80 322 C64 332 40 326 32 312Z" fill="url(#{vid}-sk)"/>'
               f'<path d="M58 262 C70 262 82 268 88 278 M54 278 C68 278 80 284 88 294" stroke="{C["piel2"]}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
               f'</g>')
    aud = ""
    if audifonos:
        aud = (f'<path d="M128 336 C146 380 254 380 272 336" stroke="#283241" stroke-width="11" fill="none" stroke-linecap="round"/>'
               f'<g transform="rotate(-24 132 338)"><ellipse cx="132" cy="338" rx="21" ry="27" fill="#283241"/><ellipse cx="132" cy="338" rx="13" ry="18" fill="{C["naranja"]}"/></g>'
               f'<g transform="rotate(24 268 338)"><ellipse cx="268" cy="338" rx="21" ry="27" fill="#283241"/><ellipse cx="268" cy="338" rx="13" ry="18" fill="{C["naranja"]}"/></g>')
    return f'''<svg id="{vid}" class="per" viewBox="0 0 400 470" width="{ancho}" height="{al:.0f}" style="overflow:visible;{estilo}">
<defs>
 <radialGradient id="{vid}-sk" cx="45%" cy="38%" r="70%"><stop offset="0" stop-color="#dba27a"/><stop offset=".65" stop-color="{C["piel"]}"/><stop offset="1" stop-color="#b07250"/></radialGradient>
 <linearGradient id="{vid}-hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1fb6a8"/><stop offset="1" stop-color="{C["hood2"]}"/></linearGradient>
 <linearGradient id="{vid}-hr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c2530"/><stop offset="1" stop-color="#141016"/></linearGradient>
 <radialGradient id="{vid}-gw" cx="50%" cy="60%" r="55%"><stop offset="0" stop-color="#c8f1ff" stop-opacity=".6"/><stop offset="1" stop-color="#c8f1ff" stop-opacity="0"/></radialGradient>
</defs>
<g id="{vid}-todo">
<g id="{vid}-torso">
 <path d="M20 640 C22 384 84 320 200 314 C316 320 378 384 380 640 Z" fill="url(#{vid}-hd)"/>
 <path d="M70 430 C78 404 92 384 108 372 M330 430 C322 404 308 384 292 372" stroke="{C["hood2"]}" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>
 <path d="M126 336 C134 300 266 300 274 336 C262 372 138 372 126 336Z" fill="{C["hood2"]}"/>
 <path d="M178 262 L178 330 Q200 346 222 330 L222 262 Z" fill="{C["piel2"]}"/>
 <path d="M176 324 L200 362 L224 324 Q200 334 176 324Z" fill="#f4efe6"/>
 <path d="M144 330 Q200 372 256 330" stroke="#0b6a65" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>
 <path d="M180 352 L174 424 M220 352 L226 424" stroke="#f4efe6" stroke-width="5" stroke-linecap="round"/>
 <rect x="168" y="420" width="11" height="18" rx="4" fill="#d8d2c6"/><rect x="221" y="420" width="11" height="18" rx="4" fill="#d8d2c6"/>
 {aud}
</g>
<g id="{vid}-cabp"><g id="{vid}-cab">
 <circle cx="108" cy="204" r="17" fill="{C["piel2"]}"/><circle cx="292" cy="204" r="17" fill="{C["piel2"]}"/>
 <path d="M200 92 C260 92 292 134 292 194 C292 254 254 298 200 298 C146 298 108 254 108 194 C108 134 140 92 200 92Z" fill="url(#{vid}-sk)"/>
 <ellipse cx="144" cy="240" rx="17" ry="9" fill="#d9705e" opacity=".35"/><ellipse cx="256" cy="240" rx="17" ry="9" fill="#d9705e" opacity=".35"/>
 <path d="M104 190 C94 122 132 70 198 66 C244 62 290 86 300 136 C304 156 302 174 296 190 C290 164 276 146 258 136 C244 154 212 160 184 150 C166 164 138 168 120 162 C112 170 106 180 104 190Z" fill="url(#{vid}-hr)"/>
 <path d="M178 74 C190 40 232 38 246 58 C226 54 206 60 192 78Z" fill="url(#{vid}-hr)"/>
 <path d="M140 96 C164 80 196 76 226 82" stroke="#4a3f4d" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>
 <path d="M106 186 L112 220 L118 186Z M294 186 L288 220 L282 186Z" fill="#241d27"/>
 <path id="{vid}-cejaL" d="M144 164 Q164 153 186 161" stroke="#1d1820" stroke-width="8.5" stroke-linecap="round" fill="none"/>
 <path id="{vid}-cejaR" d="M214 161 Q236 153 256 164" stroke="#1d1820" stroke-width="8.5" stroke-linecap="round" fill="none"/>
 {_ojos(vid, oy, (165, 235), C["piel"], ojos)}
 <path d="M200 208 Q190 230 204 234" stroke="#9a5f3e" stroke-width="4.5" fill="none" stroke-linecap="round"/>
 {_bocas(vid, boca, 252)}
 <path id="{vid}-sudor" d="M298 120 C292 134 286 142 286 150 C286 158 292 163 298 163 C304 163 310 158 310 150 C310 142 304 134 298 120Z" fill="#8fd3f0" stroke="#5fb4dc" stroke-width="2" style="opacity:0"/>
 <ellipse id="{vid}-glow" cx="200" cy="210" rx="120" ry="110" fill="url(#{vid}-gw)" style="opacity:0;mix-blend-mode:screen"/>
</g></g>
{brz}
</g>
</svg>'''


# ================================================================ la jefa (SVG, viewBox 0 0 400 560)
def jefa(jid, ancho=400, boca="neutra", tablet=False, ojos="abiertos", estilo=""):
    """La jefa de pie (cabeza a cintura). Ids como sebastian(); #jid-tab (brazos con tablet, se puede bajar)."""
    al = ancho * 560 / 400
    oy = 176
    tab = ""
    if tablet:
        tab = (f'<g id="{jid}-tab">'
               f'<path d="M54 600 C60 520 84 470 122 450 L164 484 C134 504 116 540 112 600Z" fill="url(#{jid}-bz)"/>'
               f'<path d="M346 600 C340 520 316 470 278 450 L236 484 C266 504 284 540 288 600Z" fill="url(#{jid}-bz)"/>'
               f'<g transform="rotate(-6 200 452)"><rect x="116" y="376" width="168" height="124" rx="12" fill="#b9c4cc"/>'
               f'<rect x="116" y="376" width="168" height="124" rx="12" fill="none" stroke="#8d99a3" stroke-width="3"/>'
               f'<circle cx="200" cy="388" r="3.5" fill="#6d7880"/></g>'
               f'<path d="M112 470 C112 452 126 442 142 446 C156 450 162 464 158 478 C154 492 140 498 126 494 C116 490 112 482 112 470Z" fill="{C["pielj"]}"/>'
               f'<path d="M288 470 C288 452 274 442 258 446 C244 450 238 464 242 478 C246 492 260 498 274 494 C284 490 288 482 288 470Z" fill="{C["pielj"]}"/>'
               f'</g>')
    return f'''<svg id="{jid}" class="per" viewBox="0 0 400 560" width="{ancho}" height="{al:.0f}" style="overflow:visible;{estilo}">
<defs>
 <radialGradient id="{jid}-sk" cx="45%" cy="38%" r="70%"><stop offset="0" stop-color="#f8d4b4"/><stop offset=".65" stop-color="{C["pielj"]}"/><stop offset="1" stop-color="#dfa47f"/></radialGradient>
 <linearGradient id="{jid}-bz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6845f"/><stop offset="1" stop-color="{C["blazer2"]}"/></linearGradient>
 <linearGradient id="{jid}-hr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a3a38"/><stop offset="1" stop-color="#3a1f22"/></linearGradient>
</defs>
<g id="{jid}-todo">
<g id="{jid}-torso">
 <path d="M30 900 C32 420 90 330 200 322 C310 330 368 420 370 900 Z" fill="url(#{jid}-bz)"/>
 <path d="M164 326 L200 470 L236 326 Q200 318 164 326Z" fill="#fbf3e6"/>
 <path d="M150 330 L200 470 L170 486 L132 360Z M250 330 L200 470 L230 486 L268 360Z" fill="{C["blazer2"]}"/>
 <path d="M178 254 L178 334 Q200 350 222 334 L222 254 Z" fill="{C["pielj2"]}"/>
 <path d="M176 328 Q200 352 224 328" stroke="#fbf3e6" stroke-width="10" fill="none"/>
 <circle cx="200" cy="378" r="7" fill="{C["ambar"]}"/>
 <circle cx="206" cy="560" r="6" fill="{C["blazer2"]}"/><circle cx="206" cy="610" r="6" fill="{C["blazer2"]}"/>
 <path d="M84 388 C52 430 40 540 40 900 L104 900 C100 720 104 580 122 470 C116 440 102 408 84 388Z" fill="#e2603f"/>
 <path d="M316 388 C348 430 360 540 360 900 L296 900 C300 720 296 580 278 470 C284 440 298 408 316 388Z" fill="#e2603f"/>
 <path d="M122 470 C104 580 100 720 104 900 M278 470 C296 580 300 720 296 900" stroke="#b9472f" stroke-width="5" fill="none" opacity=".8"/>
 <path d="M60 470 C56 520 54 600 54 700" stroke="#ff9a78" stroke-width="5" fill="none" opacity=".45" stroke-linecap="round"/>
</g>
<g id="{jid}-cabp"><g id="{jid}-cab">
 <path d="M96 196 C88 110 140 60 202 60 C266 60 316 110 304 200 C300 236 300 262 312 282 C276 294 240 290 214 276 L186 276 C160 290 124 294 88 282 C100 262 100 236 96 196Z" fill="url(#{jid}-hr)"/>
 <circle cx="112" cy="190" r="14" fill="{C["pielj2"]}"/><circle cx="288" cy="190" r="14" fill="{C["pielj2"]}"/>
 <circle cx="110" cy="214" r="6" fill="{C["ambar"]}"/><circle cx="290" cy="214" r="6" fill="{C["ambar"]}"/>
 <path d="M200 86 C256 86 286 126 286 180 C286 238 250 276 200 276 C150 276 114 238 114 180 C114 126 144 86 200 86Z" fill="url(#{jid}-sk)"/>
 <ellipse cx="148" cy="222" rx="16" ry="8" fill="#ee8f7a" opacity=".4"/><ellipse cx="252" cy="222" rx="16" ry="8" fill="#ee8f7a" opacity=".4"/>
 <path d="M110 176 C106 108 154 74 206 76 C262 78 298 116 290 172 C270 150 250 136 230 132 C210 150 170 144 150 130 C132 140 118 156 110 176Z" fill="url(#{jid}-hr)"/>
 <path d="M226 132 C250 150 270 162 290 172 C292 150 286 126 270 108Z" fill="#7a4644" opacity=".55"/>
 <path id="{jid}-cejaL" d="M146 150 Q164 142 182 148" stroke="#3a1f22" stroke-width="6.5" stroke-linecap="round" fill="none"/>
 <path id="{jid}-cejaR" d="M218 148 Q236 142 254 150" stroke="#3a1f22" stroke-width="6.5" stroke-linecap="round" fill="none"/>
 {_ojos(jid, oy, (165, 235), C["pielj"], ojos)}
 <g fill="rgba(255,255,255,.12)" stroke="{C["navy"]}" stroke-width="4.5"><rect x="138" y="156" width="56" height="40" rx="13"/><rect x="206" y="156" width="56" height="40" rx="13"/>
 <path d="M194 172 Q200 166 206 172" fill="none"/><path d="M138 170 L118 164 M262 170 L282 164" fill="none"/></g>
 <path d="M200 194 Q192 212 204 216" stroke="#c98563" stroke-width="4" fill="none" stroke-linecap="round"/>
 {_bocas(jid, boca, 234)}
 <path d="M178 228 Q200 222 222 228" stroke="#c4504b" stroke-width="0" fill="none"/>
</g></g>
{tab}
</g>
</svg>'''


# ================================================================ objetos (se dibujan en la capa de la sala, quietos)
def taza(tid, x, y, color, escala=1.0, vapor=True):
    """Taza con vapor (#tid-vap). x, y: centro de la base (sombra de contacto incluida)."""
    vp = (f'<g id="{tid}-vap" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6">'
          f'<path d="M36 30 C28 20 44 14 36 2"/><path d="M54 32 C46 20 62 14 54 0"/></g>') if vapor else ""
    return (f'<svg id="{tid}" viewBox="0 0 100 110" width="{90 * escala:.0f}" style="position:absolute;left:{x - 45 * escala:.0f}px;top:{y - 101 * escala:.0f}px;overflow:visible">'
            f'{vp}<ellipse cx="46" cy="104" rx="42" ry="7" fill="#0a1a26" opacity=".28"/>'
            f'<path d="M76 54 C98 54 98 84 74 84" stroke="{color}" stroke-width="9" fill="none"/>'
            f'<path d="M12 40 L80 40 L74 96 C73 102 68 104 62 104 L30 104 C24 104 19 102 18 96 Z" fill="{color}"/>'
            f'<path d="M20 48 L28 96" stroke="#fff" stroke-width="5" opacity=".3" stroke-linecap="round"/>'
            f'<ellipse cx="46" cy="40" rx="34" ry="7" fill="#4a2c1e"/><ellipse cx="46" cy="40" rx="34" ry="7" fill="none" stroke="{color}" stroke-width="3"/></svg>')


def maceta(x, y, escala=1.0):
    """Cactus en maceta (base en x, y)."""
    return (f'<svg viewBox="0 0 120 170" width="{120 * escala:.0f}" style="position:absolute;left:{x - 60 * escala:.0f}px;top:{y - 164 * escala:.0f}px;overflow:visible">'
            f'<ellipse cx="60" cy="164" rx="50" ry="8" fill="#0a1a26" opacity=".28"/>'
            f'<path d="M50 100 C46 60 50 30 60 24 C70 30 74 60 70 100Z" fill="#3f9a6e"/><path d="M60 30 L60 98" stroke="#2f7a55" stroke-width="3"/>'
            f'<path d="M48 84 C34 84 30 70 32 56 C40 56 44 66 48 72Z" fill="#3f9a6e"/><path d="M72 76 C86 74 90 60 88 48 C80 48 76 58 72 64Z" fill="#3f9a6e"/>'
            f'<circle cx="60" cy="22" r="6" fill="{C["coral"]}"/>'
            f'<path d="M22 100 L98 100 L90 160 C89 164 86 166 82 166 L38 166 C34 166 31 164 30 160Z" fill="{C["ambar"]}"/>'
            f'<rect x="18" y="94" width="84" height="14" rx="4" fill="#f2a83c"/></svg>')


def reloj(rid, cx, cy, r):
    """Reloj de pared; manecillas #rid-h y #rid-m (rotan desde el centro)."""
    tics = "".join(f'<rect x="{-3 if k % 3 == 0 else -1.6}" y="{-r + 12}" width="{6 if k % 3 == 0 else 3.2}" height="{16 if k % 3 == 0 else 9}" rx="2" fill="#24384a" transform="rotate({k * 30})"/>' for k in range(12))
    return (f'<svg id="{rid}" viewBox="{-r - 20} {-r - 20} {2 * r + 40} {2 * r + 40}" width="{2 * r + 40}" style="position:absolute;left:{cx - r - 20}px;top:{cy - r - 20}px;overflow:visible">'
            f'<circle cx="6" cy="12" r="{r + 6}" fill="#0a1a26" opacity=".18"/>'
            f'<circle r="{r + 7}" fill="{C["navy"]}"/>'
            f'<circle r="{r - 3}" fill="#fffaf2"/>'
            f'{tics}'
            f'<g id="{rid}-h"><rect x="-6" y="{-r * 0.5}" width="12" height="{r * 0.58}" rx="6" fill="#13293d"/></g>'
            f'<g id="{rid}-m"><rect x="-4" y="{-r * 0.8}" width="8" height="{r * 0.88}" rx="4" fill="#13293d"/></g>'
            f'<circle r="8" fill="{C["coral"]}"/><circle r="3.5" fill="#fffaf2"/></svg>')


def calendario(cid, x, y, w=170, dia="VIE", num="13"):
    """Calendario de pared con hojas que pasan: #cid-h<k> (ids por hoja, la de arriba al final)."""
    hojas = [("VIE", "13", C["navy"]), ("SÁB", "14", C["navy"]), ("DOM", "15", C["navy"]), ("LUN", "16", C["coral"])]
    hh = ""
    for k, (d, n, col) in reversed(list(enumerate(hojas))):
        hh += (f'<div class="calh" id="{cid}-h{k}" style="position:absolute;left:0;top:34px;width:{w}px;height:{w - 6}px;background:#fffdf8;border-radius:0 0 10px 10px;'
               f'box-shadow:0 2px 0 #e9e1d3;transform-origin:50% 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
               f'<b style="font:800 {w * 0.2:.0f}px Jakarta;color:{col};letter-spacing:.06em">{d}</b>'
               f'<b style="font:800 {w * 0.42:.0f}px/1 Jakarta;color:#13293d">{n}</b></div>')
    return (f'<div id="{cid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w + 28}px;filter:drop-shadow(4px 8px 0 rgba(10,26,38,.14))">'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:40px;background:{C["coral"]};border-radius:10px 10px 0 0"></div>'
            f'{hh}<i style="position:absolute;left:{w * 0.28:.0f}px;top:-8px;width:10px;height:26px;border-radius:5px;background:#24384a"></i>'
            f'<i style="position:absolute;left:{w * 0.68:.0f}px;top:-8px;width:10px;height:26px;border-radius:5px;background:#24384a"></i></div>')


def laptop_trasera(lid, x, y, w=420, pegatinas=True):
    """Laptop abierta vista por detrás, apoyada en el escritorio. (x, y) = centro de la base. Tapa de aluminio con bisel,
    bisagra y base en perspectiva; sombra de contacto. Glow de pantalla hacia arriba: #lid-glow."""
    h = w * 0.64
    st = ""
    if pegatinas:
        st = (f'<g transform="translate({w * 0.22:.0f} {h * 0.30:.0f}) rotate(-12)"><rect x="-34" y="-20" width="68" height="40" rx="10" fill="{C["coral"]}"/>'
              f'<text x="0" y="8" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="20" fill="#fff">dev</text></g>'
              f'<g transform="translate({w * 0.74:.0f} {h * 0.62:.0f}) rotate(8)"><circle r="26" fill="{C["ambar"]}"/><path d="M-10 -2 L-2 8 L12 -10" stroke="#13293d" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
              f'<g transform="translate({w * 0.66:.0f} {h * 0.24:.0f}) rotate(-4)"><rect x="-30" y="-14" width="60" height="28" rx="14" fill="{C["turq"]}"/>'
              f'<text x="0" y="7" text-anchor="middle" font-family="JBMono" font-size="17" fill="#fff">{{ }}</text></g>')
    return (f'<svg id="{lid}" viewBox="-20 -60 {w + 40} {h + 110}" width="{w + 40}" style="position:absolute;left:{x - w / 2 - 20:.0f}px;top:{y - h - 60 - 14:.0f}px;overflow:visible">'
            f'<defs><linearGradient id="{lid}-al" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e7ecf0"/><stop offset=".55" stop-color="#cdd5dc"/><stop offset="1" stop-color="#b4bec8"/></linearGradient>'
            f'<radialGradient id="{lid}-gl" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="#d7f4ff" stop-opacity=".55"/><stop offset="1" stop-color="#d7f4ff" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse id="{lid}-glow" cx="{w / 2}" cy="-10" rx="{w * 0.62}" ry="60" fill="url(#{lid}-gl)" opacity=".0"/>'
            f'<ellipse cx="{w / 2}" cy="{h + 22}" rx="{w * 0.6}" ry="14" fill="#0a1a26" opacity=".32"/>'
            f'<path d="M{-14} {h + 4} L{w + 14} {h + 4} L{w + 8} {h + 20} L{-8} {h + 20} Z" fill="#9aa5b0"/>'
            f'<path d="M{-14} {h + 4} L{w + 14} {h + 4} L{w + 12} {h + 8} L{-12} {h + 8} Z" fill="#c6ced6"/>'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="16" fill="url(#{lid}-al)"/>'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="16" fill="none" stroke="#a3adb7" stroke-width="2.5"/>'
            f'<rect x="{w * 0.08:.0f}" y="{h - 4:.0f}" width="{w * 0.84:.0f}" height="10" rx="5" fill="#8e99a4"/>'
            f'<circle cx="{w / 2}" cy="{h * 0.47:.0f}" r="{w * 0.05:.0f}" fill="#fff" opacity=".55"/>'
            f'<path d="M10 14 L{w * 0.45:.0f} 14" stroke="#fff" stroke-width="3" opacity=".5" stroke-linecap="round"/>'
            f'{st}</svg>')


# ================================================================ oficina (capas: ciudad lejana + sala con todo lo que se toca)
def ciudad(cid, luz="tarde", ancho=1080, alto=1100, top=0):
    """Ciudad latinoamericana al atardecer (o de mañana): cielo, sol, cerros y edificios con ventanas encendidas.
    Va en su propia capa (#cid), detrás de la pared con la ventana."""
    tarde = luz == "tarde"
    cielo = ([("0", "#2f5f98"), (".42", "#6f9fcc"), (".72", "#ffc48d"), ("1", "#ff9a6b")] if tarde
             else [("0", "#5aa7e0"), (".6", "#a9d6f2"), ("1", "#e6f4f8")])
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in cielo)
    sol = (f'<circle cx="760" cy="{alto * 0.64:.0f}" r="70" fill="#ffe2a8"/><circle cx="760" cy="{alto * 0.64:.0f}" r="110" fill="#ffd28a" opacity=".35"/>' if tarde
           else f'<circle cx="250" cy="{alto * 0.2:.0f}" r="60" fill="#fff6d6" opacity=".9"/>')
    nubes = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * 0.22:.0f}" fill="{"#ffd9b8" if tarde else "#ffffff"}" opacity="{.55 if tarde else .85}"/>'
                    for x, y, rx in [(220, alto * 0.33, 130), (330, alto * 0.36, 90), (820, alto * 0.24, 150), (690, alto * 0.27, 80)])
    cerro1 = "#5d7fb0" if tarde else "#8fb6d6"
    cerro2 = "#46699c" if tarde else "#7aa3c6"
    hz = alto * 0.80
    cerros = (f'<path d="M0 {hz - 120} C120 {hz - 220} 220 {hz - 260} 330 {hz - 190} C420 {hz - 140} 500 {hz - 230} 620 {hz - 250} C760 {hz - 270} 860 {hz - 170} 1080 {hz - 210} L1080 {hz} L0 {hz}Z" fill="{cerro1}" opacity=".85"/>'
              f'<path d="M0 {hz - 60} C160 {hz - 140} 300 {hz - 110} 420 {hz - 150} C560 {hz - 190} 700 {hz - 120} 860 {hz - 150} C960 {hz - 170} 1020 {hz - 140} 1080 {hz - 150} L1080 {hz} L0 {hz}Z" fill="{cerro2}"/>')
    edif = ""
    x = -10
    k = 0
    col = ["#24486e", "#2b5680", "#1f3f63", "#30618a"] if tarde else ["#7b9bb8", "#8eaac2", "#6d8eac", "#9bb5ca"]
    while x < ancho + 20:
        w = 50 + (k * 37) % 70
        h = 90 + (k * 53) % 210
        c = col[k % 4]
        edif += f'<rect x="{x}" y="{hz - h + 60}" width="{w}" height="{h + 400}" fill="{c}"/>'
        if (k % 3) == 1:
            edif += f'<rect x="{x + w / 2 - 2}" y="{hz - h + 40}" width="4" height="22" fill="{c}"/>'
        for j in range(int(h // 24)):
            for i in range(int((w - 10) // 14)):
                if (k * 7 + j * 3 + i * 5) % 5 < (2 if tarde else 1):
                    edif += f'<rect x="{x + 7 + i * 14}" y="{hz - h + 72 + j * 24}" width="7" height="10" fill="{"#ffd68a" if tarde else "#d8eaf5"}" opacity="{.9 if tarde else .7}"/>'
        x += w + 4
        k += 1
    return (f'<div class="capa-ciudad" id="{cid}" style="position:absolute;left:0;top:{top}px;width:{ancho}px;height:{alto}px">'
            f'<svg viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" style="position:absolute;left:0;top:0">'
            f'<defs><linearGradient id="{cid}-sky" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient></defs>'
            f'<rect width="{ancho}" height="{alto}" fill="url(#{cid}-sky)"/>{sol}{nubes}{cerros}{edif}</svg></div>')


# Ventana de la oficina (en coordenadas de la escena): la pared tiene un hueco aquí
VENT = (330, 140, 1040, 900)   # x0, y0, x1, y1
DESK = 1262                    # borde de arriba del escritorio de la oficina


def oficina(oid, personas="", luz="tarde", escritorio="", sobre="", fondo_extra="", detras=""):
    """Oficina: #oid-mundo (cámara) > #oid-ciudad (lejos, parallax leve) + #oid-sala (pared con ventana, reloj, calendario,
    silla, personas, escritorio y lo que está encima: TODO junto). personas: HTML de los personajes (van detrás del escritorio).
    escritorio: HTML extra sobre el escritorio (laptop, taza…); sobre: extra encima de todo dentro de la sala."""
    x0, y0, x1, y1 = VENT
    tarde = luz == "tarde"
    pared = "#cfe2df" if not tarde else "#bcd6d6"
    pared2 = "#b9d2cf" if not tarde else "#a6c6c8"
    marco = "#f7f3ea"
    # pared con hueco (evenodd)
    hueco = f'M{x0} {y0} L{x1} {y0} L{x1} {y1} L{x0} {y1} Z'
    D = DESK
    luz_pared = (f'<path d="M120 960 L400 880 L500 {D} L100 {D}Z" fill="#ffb978" opacity=".22"/>' if tarde else
                 f'<path d="M120 960 L400 880 L500 {D} L100 {D}Z" fill="#fff7d6" opacity=".25"/>')
    mull = (f'<rect x="{(x0 + x1) / 2 - 7}" y="{y0}" width="14" height="{y1 - y0}" fill="{marco}"/>'
            f'<rect x="{x0}" y="{y0 + (y1 - y0) * 0.55:.0f}" width="{x1 - x0}" height="12" fill="{marco}"/>')
    persiana = "".join(f'<rect x="{x0 - 6}" y="{y0 - 8 + k * 13}" width="{x1 - x0 + 12}" height="10" rx="3" fill="#eef1ec"/><rect x="{x0 - 6}" y="{y0 + k * 13}" width="{x1 - x0 + 12}" height="2" fill="#c9d0c9"/>' for k in range(5))
    pizarra = (f'<div style="position:absolute;left:60px;top:250px;width:230px;height:150px;background:#fbfbf8;border-radius:10px;box-shadow:0 0 0 7px #dfe5e2, 6px 10px 0 7px rgba(10,26,38,.10)">'
               f'<i style="position:absolute;left:18px;top:20px;width:52px;height:46px;background:{C["ambar"]};transform:rotate(-5deg)"></i>'
               f'<i style="position:absolute;left:84px;top:28px;width:52px;height:46px;background:#9fe0d6;transform:rotate(4deg)"></i>'
               f'<i style="position:absolute;left:150px;top:18px;width:52px;height:46px;background:#ffb3a3;transform:rotate(-2deg)"></i>'
               f'<i style="position:absolute;left:20px;top:92px;width:150px;height:7px;border-radius:4px;background:{C["navy"]};opacity:.5"></i>'
               f'<i style="position:absolute;left:20px;top:112px;width:110px;height:7px;border-radius:4px;background:{C["navy"]};opacity:.3"></i></div>')
    sala = f'''
<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs><linearGradient id="{oid}-pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{pared}"/><stop offset="1" stop-color="{pared2}"/></linearGradient>
 <linearGradient id="{oid}-top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d2a8"/><stop offset="1" stop-color="#e2b884"/></linearGradient>
 <linearGradient id="{oid}-fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a5a70"/><stop offset="1" stop-color="#1c4255"/></linearGradient>
 </defs>
 <path d="M0 0 L1080 0 L1080 1920 L0 1920 Z {hueco}" fill="url(#{oid}-pd)" fill-rule="evenodd"/>
 {luz_pared}
 <rect x="{x0 - 16}" y="{y0 - 16}" width="{x1 - x0 + 32}" height="16" fill="{marco}"/>
 <rect x="{x0 - 16}" y="{y1}" width="{x1 - x0 + 32}" height="22" fill="{marco}"/><rect x="{x0 - 26}" y="{y1 + 18}" width="{x1 - x0 + 52}" height="12" rx="4" fill="#e6e0d2"/>
 <rect x="{x0 - 16}" y="{y0}" width="16" height="{y1 - y0}" fill="{marco}"/><rect x="{x1}" y="{y0}" width="16" height="{y1 - y0}" fill="{marco}"/>
 {mull}{persiana}
 <rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#fff" opacity=".06"/>
 <path d="M{x0 + 40} {y0 + 30} L{x0 + 150} {y0 + 30} L{x0 + 60} {y1 - 40} L{x0 - 0} {y1 - 40}Z" fill="#fff" opacity=".07"/>
</svg>
{fondo_extra}{detras}
<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs><linearGradient id="{oid}-sil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4656"/><stop offset="1" stop-color="#232c38"/></linearGradient></defs>
 <!-- silla (respaldo) detrás de Sebastián -->
 <path d="M196 910 C196 820 300 792 540 792 C780 792 884 820 884 910 L896 {D} L184 {D} Z" fill="url(#{oid}-sil)"/>
 <path d="M226 920 C226 842 320 818 540 818 C760 818 854 842 854 920" stroke="#4b596b" stroke-width="9" fill="none" opacity=".7"/>
</svg>
{personas}
<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
 <path d="M-20 {D} L1100 {D} L1100 {D + 54} L-20 {D + 54} Z" fill="url(#{oid}-top)"/>
 <rect x="-20" y="{D}" width="1120" height="6" fill="#fbe6c6"/>
 <rect x="-20" y="{D + 54}" width="1120" height="16" fill="#c99a68"/>
 <rect x="-20" y="{D + 70}" width="1120" height="800" fill="url(#{oid}-fr)"/>
 <rect x="-20" y="{D + 70}" width="1120" height="26" fill="#0f2c3a" opacity=".35"/>
 <rect x="60" y="{D + 150}" width="440" height="230" rx="14" fill="#fff" opacity=".05"/><rect x="580" y="{D + 150}" width="440" height="230" rx="14" fill="#fff" opacity=".05"/>
 <rect x="220" y="{D + 250}" width="120" height="14" rx="7" fill="#e9d2a8" opacity=".55"/><rect x="740" y="{D + 250}" width="120" height="14" rx="7" fill="#e9d2a8" opacity=".55"/>
</svg>
{escritorio}{sobre}'''
    return (f'<div class="mundo" id="{oid}-mundo">'
            f'{ciudad(oid + "-ciudad", luz, 1080, y1 + 60, 0)}'
            f'<div class="sala" id="{oid}-sala">{sala}</div></div>')


def repisa(x, y, w=250):
    libros = ""
    bx = x + 14
    for k, (bw, bh, col) in enumerate([(24, 86, C["turq"]), (20, 74, C["coral"]), (28, 92, C["ambar"]), (18, 70, C["navy"]), (24, 82, "#fff1d8")]):
        libros += f'<div style="position:absolute;left:{bx - x}px;top:{-bh}px;width:{bw}px;height:{bh}px;border-radius:3px;background:{col};box-shadow:inset 0 10px 0 rgba(0,0,0,.08)"></div>'
        bx += bw + 3
    trofeo = (f'<svg viewBox="0 0 60 80" width="60" style="position:absolute;left:{w - 80}px;top:-80px"><path d="M12 6 L48 6 L46 30 C44 44 36 50 30 50 C24 50 16 44 14 30Z" fill="{C["ambar"]}"/>'
              f'<rect x="26" y="50" width="8" height="14" fill="#e0a43a"/><rect x="14" y="64" width="32" height="12" rx="3" fill="{C["navy"]}"/></svg>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:14px;border-radius:4px;background:#f7f3ea;box-shadow:0 8px 0 rgba(10,26,38,.12)">'
            f'{libros}{trofeo}</div>')


def escena_oficina(oid, luz="tarde", seb_boca="sonrisa", jefa_html="", sobre="", fondo_extra="", escritorio_extra="", cal=True, brazo=None):
    """La oficina de Sebastián armada: reloj (#oid-rj), calendario (#oid-cal), repisa, Sebastián (#oid-seb) en su silla,
    laptop por detrás (#oid-lap), taza (#oid-taza) y cactus. Todo en #oid-sala (una sola capa)."""
    seb = f'<div id="{oid}-sebw" style="position:absolute;left:110px;top:223px;width:860px">{sebastian(oid + "-seb", 860, boca=seb_boca, brazo=brazo)}</div>'
    fondo = (calendario(oid + "-cal", 58, 290, 170) if cal else "") + reloj(oid + "-rj", 142, 650, 64) + fondo_extra
    esc = (laptop_trasera(oid + "-lap", 540, DESK + 14, 600) + taza(oid + "-taza", 150, DESK + 50, C["coral"], 1.45) + maceta(946, DESK + 56, 1.3)
           + escritorio_extra)
    return oficina(oid, personas=seb, luz=luz, escritorio=esc, sobre=sobre, fondo_extra=fondo, detras=jefa_html)


def plano_jefa(pid, jefa_html, luz="tarde"):
    """Plano medio de la jefa (otro ángulo de la misma oficina): pared con ventana (ciudad lejana, parallax leve),
    pizarra con notas y planta; la jefa grande al centro. #pid-mundo > #pid-ciudad + #pid-sala."""
    x0, y0, x1, y1 = 300, 170, 1080, 1000
    tarde = luz == "tarde"
    pared, pared2 = ("#bcd6d6", "#a6c6c8") if tarde else ("#cfe2df", "#b9d2cf")
    marco = "#f7f3ea"
    hueco = f'M{x0} {y0} L{x1} {y0} L{x1} {y1} L{x0} {y1} Z'
    sala = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs><linearGradient id="{pid}-pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{pared}"/><stop offset="1" stop-color="{pared2}"/></linearGradient></defs>
 <path d="M0 0 L1080 0 L1080 1920 L0 1920 Z {hueco}" fill="url(#{pid}-pd)" fill-rule="evenodd"/>
 <rect x="{x0 - 18}" y="{y0 - 18}" width="{x1 - x0 + 40}" height="18" fill="{marco}"/><rect x="{x0 - 18}" y="{y0}" width="18" height="{y1 - y0}" fill="{marco}"/>
 <rect x="{x0 - 18}" y="{y1}" width="{x1 - x0 + 40}" height="24" fill="{marco}"/>
 <rect x="{(x0 + x1) / 2 - 8:.0f}" y="{y0}" width="16" height="{y1 - y0}" fill="{marco}"/><rect x="{x0}" y="{y0 + 470}" width="{x1 - x0}" height="14" fill="{marco}"/>
 <path d="M{x0 + 50} {y0 + 30} L{x0 + 180} {y0 + 30} L{x0 + 70} {y1 - 40} L{x0 - 0} {y1 - 40}Z" fill="#fff" opacity=".08"/>
 <rect x="-10" y="1150" width="330" height="34" rx="6" fill="#f1d2a8"/><rect x="-10" y="1184" width="320" height="760" fill="#2a5a70"/>
 <rect x="-10" y="1184" width="320" height="20" fill="#0f2c3a" opacity=".3"/><rect x="40" y="1260" width="220" height="8" rx="4" fill="#fff" opacity=".12"/>
</svg>
<div style="position:absolute;left:40px;top:300px;width:210px;height:300px;background:#fbfbf8;border-radius:12px;box-shadow:0 0 0 8px #dfe5e2, 8px 12px 0 8px rgba(10,26,38,.10)">
 <i style="position:absolute;left:22px;top:26px;width:70px;height:62px;background:{C["ambar"]};transform:rotate(-5deg)"></i>
 <i style="position:absolute;left:112px;top:36px;width:70px;height:62px;background:#9fe0d6;transform:rotate(4deg)"></i>
 <i style="position:absolute;left:30px;top:120px;width:70px;height:62px;background:#ffb3a3;transform:rotate(3deg)"></i>
 <i style="position:absolute;left:24px;top:220px;width:150px;height:9px;border-radius:5px;background:{C["navy"]};opacity:.45"></i>
 <i style="position:absolute;left:24px;top:246px;width:100px;height:9px;border-radius:5px;background:{C["navy"]};opacity:.3"></i></div>
{maceta(150, 1156, 1.5)}
{jefa_html}'''
    return (f'<div class="mundo" id="{pid}-mundo">{ciudad(pid + "-ciudad", luz, 1080, y1 + 60, 0)}'
            f'<div class="sala" id="{pid}-sala">{sala}</div></div>')


# ================================================================ bus (capas: ciudad que pasa + interior del bus que se mece junto)
BVENT = (40, 300, 1040, 930)


def bus(bid, persona="", sobre=""):
    """Interior de bus al atardecer. #bid-mundo > #bid-fuera (ciudad que pasa: #bid-f0 lejos, #bid-f1 medio, #bid-f2 postes)
    + #bid-sala (ventana, pared, tubo, asiento, Sebastián: todo junto; se mece como bloque)."""
    x0, y0, x1, y1 = BVENT
    hz = y1 - 40

    def tira(sid, ancho, gen):
        return f'<div class="tira" id="{sid}" style="position:absolute;left:0;top:0;width:{ancho}px;height:1100px">{gen}</div>'
    # lejos: cerros y torres (dos copias para desplazar sin cortes)
    lejos = ""
    for rep in range(2):
        ox = rep * 1600
        lejos += (f'<path d="M{ox} {hz - 200} C{ox + 200} {hz - 330} {ox + 380} {hz - 300} {ox + 560} {hz - 250} C{ox + 760} {hz - 200} {ox + 900} {hz - 340} {ox + 1100} {hz - 300} '
                  f'C{ox + 1300} {hz - 260} {ox + 1450} {hz - 220} {ox + 1600} {hz - 200} L{ox + 1600} {hz} L{ox} {hz}Z" fill="#4c6aa0"/>')
        for k in range(22):
            bx = ox + k * 73
            bh = 120 + (k * 61) % 190
            lejos += f'<rect x="{bx}" y="{hz - bh}" width="64" height="{bh + 300}" fill="{["#2b4a7a", "#34568a", "#264270"][k % 3]}"/>'
            for j in range(int(bh // 26)):
                for i in range(4):
                    if (k * 5 + j * 3 + i * 7) % 4 == 0:
                        lejos += f'<rect x="{bx + 6 + i * 14}" y="{hz - bh + 12 + j * 26}" width="7" height="10" fill="#ffd68a" opacity=".9"/>'
    medio = ""
    for rep in range(2):
        ox = rep * 1400
        for k in range(10):
            bx = ox + k * 140
            bh = 260 + (k * 83) % 220
            c = ["#1d3558", "#22406a", "#183050"][k % 3]
            medio += f'<rect x="{bx}" y="{hz + 40 - bh}" width="128" height="{bh + 300}" fill="{c}"/>'
            for j in range(int(bh // 34)):
                for i in range(4):
                    on = (k * 3 + j * 5 + i * 11) % 5 < 2
                    medio += f'<rect x="{bx + 10 + i * 29}" y="{hz + 40 - bh + 16 + j * 34}" width="18" height="20" rx="2" fill="{"#ffcf7a" if on else "#2d4d78"}" opacity="{.95 if on else .8}"/>'
            if k % 3 == 0:
                medio += f'<rect x="{bx + 20}" y="{hz + 40 - bh - 30}" width="88" height="30" rx="4" fill="{C["coral"]}"/>'
    postes = ""
    for rep in range(2):
        ox = rep * 1200
        for k in range(3):
            px = ox + 120 + k * 400
            postes += (f'<rect x="{px}" y="{y0 - 40}" width="22" height="{y1 - y0 + 200}" fill="#0f1d30"/>'
                       f'<path d="M{px + 11} {y0 + 10} C{px + 11} {y0 - 40} {px + 120} {y0 - 40} {px + 150} {y0}" stroke="#0f1d30" stroke-width="14" fill="none"/>'
                       f'<ellipse cx="{px + 150}" cy="{y0 + 4}" rx="22" ry="8" fill="#ffe7a8"/><ellipse cx="{px + 150}" cy="{y0 + 30}" rx="50" ry="40" fill="#ffe7a8" opacity=".14"/>'
                       f'<ellipse cx="{px + 300}" cy="{hz + 30}" rx="120" ry="90" fill="#2e6b5a"/>')
    fuera = (f'<div class="capa-ciudad" id="{bid}-fuera" style="position:absolute;left:0;top:0;width:1080px;height:1100px;overflow:hidden">'
             f'<svg viewBox="0 0 1080 1100" width="1080" height="1100" style="position:absolute;left:0;top:0">'
             f'<defs><linearGradient id="{bid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26457a"/><stop offset=".45" stop-color="#5f7fb8"/><stop offset=".78" stop-color="#ffab7a"/><stop offset="1" stop-color="#ff8c66"/></linearGradient></defs>'
             f'<rect width="1080" height="1100" fill="url(#{bid}-sky)"/><circle cx="520" cy="{hz - 150}" r="60" fill="#ffd8a0" opacity=".9"/></svg>'
             + tira(f"{bid}-f0", 3200, f'<svg viewBox="0 0 3200 1100" width="3200" height="1100">{lejos}</svg>')
             + tira(f"{bid}-f1", 2800, f'<svg viewBox="0 0 2800 1100" width="2800" height="1100">{medio}</svg>')
             + tira(f"{bid}-f2", 2400, f'<svg viewBox="0 0 2400 1100" width="2400" height="1100">{postes}</svg>')
             + '</div>')
    hueco = f'M{x0 + 30} {y0} L{x1 - 30} {y0} Q{x1} {y0} {x1} {y0 + 30} L{x1} {y1 - 30} Q{x1} {y1} {x1 - 30} {y1} L{x0 + 30} {y1} Q{x0} {y1} {x0} {y1 - 30} L{x0} {y0 + 30} Q{x0} {y0} {x0 + 30} {y0}Z'
    tela = "".join(f'<path d="M{300 + (k % 6) * 80} {640 + (k // 6) * 70} l14 -14 l14 14 l-14 14z" fill="#3f78c4" opacity=".55"/>' for k in range(36))
    sala = f'''
<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs><linearGradient id="{bid}-pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#245768"/><stop offset="1" stop-color="#173d4b"/></linearGradient>
 <linearGradient id="{bid}-as" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2e64b0"/><stop offset="1" stop-color="#1f4b8a"/></linearGradient></defs>
 <path d="M0 0 L1080 0 L1080 1920 L0 1920 Z {hueco}" fill="url(#{bid}-pd)" fill-rule="evenodd"/>
 <rect x="0" y="0" width="1080" height="150" fill="#e9e4d8"/><rect x="0" y="150" width="1080" height="14" fill="#c8c1b2"/>
 <rect x="0" y="210" width="1080" height="22" rx="11" fill="#c9ced3"/><rect x="0" y="212" width="1080" height="6" rx="3" fill="#fff" opacity=".5"/>
 <path d="{hueco}" fill="none" stroke="#0e2630" stroke-width="22"/>
 <path d="{hueco}" fill="none" stroke="#3b6b7a" stroke-width="4" opacity=".7" transform="translate(0 -6)"/>
 <rect x="{x0}" y="{(y0 + y1) / 2 - 8:.0f}" width="{x1 - x0}" height="0" fill="#0e2630"/>
 <path d="M{x0 + 60} {y0 + 20} L{x0 + 220} {y0 + 20} L{x0 + 80} {y1 - 20} L{x0 - 0} {y1 - 20}Z" fill="#fff" opacity=".07"/>
 <rect x="0" y="{y1 + 11}" width="1080" height="40" fill="#123440"/>
 <!-- respaldo del asiento (detrás de Sebastián) -->
 <path d="M250 1960 L262 660 C264 610 300 580 360 578 L720 578 C780 580 816 610 818 660 L830 1960 Z" fill="url(#{bid}-as)"/>
 {tela}
 <path d="M262 660 C264 610 300 580 360 578 L720 578 C780 580 816 610 818 660" stroke="#5b8fd6" stroke-width="8" fill="none" opacity=".8"/>
 <rect x="330" y="540" width="420" height="80" rx="30" fill="#e4e8ec"/><rect x="330" y="540" width="420" height="20" rx="10" fill="#fff" opacity=".5"/>
 <!-- tubo vertical -->
 <rect x="930" y="0" width="34" height="1920" fill="{C["ambar"]}"/><rect x="936" y="0" width="8" height="1920" fill="#fff" opacity=".45"/><rect x="956" y="0" width="8" height="1920" fill="#c98a1e" opacity=".5"/>
 <rect x="922" y="1040" width="50" height="70" rx="8" fill="#e8b34a"/>
</svg>
{persona}
{sobre}'''
    return (f'<div class="mundo" id="{bid}-mundo">{fuera}<div class="sala" id="{bid}-sala">{sala}</div></div>')


def mochila(x, y, w=560):
    """Mochila sobre las piernas (x, y = centro arriba). Va en la misma capa que Sebastián."""
    h = w * 0.62
    return (f'<svg viewBox="0 0 560 350" width="{w}" style="position:absolute;left:{x - w / 2:.0f}px;top:{y:.0f}px;overflow:visible">'
            f'<path d="M30 60 C30 20 60 0 110 0 L450 0 C500 0 530 20 530 60 L540 330 C540 344 528 352 514 352 L46 352 C32 352 20 344 20 330Z" fill="#e2683f"/>'
            f'<path d="M30 60 C30 20 60 0 110 0 L450 0 C500 0 530 20 530 60 L532 120 L28 120Z" fill="#f07b50"/>'
            f'<rect x="90" y="150" width="380" height="150" rx="26" fill="#cc5531"/><rect x="90" y="150" width="380" height="16" rx="8" fill="#b4472a"/>'
            f'<rect x="250" y="140" width="60" height="22" rx="6" fill="#ffd27a"/>'
            f'<path d="M110 8 L110 120 M450 8 L450 120" stroke="#b4472a" stroke-width="10"/>'
            f'<path d="M28 116 L532 116" stroke="#ffd27a" stroke-width="5" stroke-dasharray="14 10"/></svg>')


# ================================================================ planos inserto: laptop de frente (pantalla real, nítida)
def laptop_frente(lid, pantalla_html, lw=680, fondo="oficina", extra=""):
    """Plano inserto de laptop de frente: la pantalla ocupa x 36–1044 (1008 px), y 250–880. Bisel negro fino, cámara,
    bisagra, base de aluminio en perspectiva con teclado y trackpad, escritorio debajo. Pantalla lógica de lw px de ancho
    (16:10) escalada sin perder nitidez: #lid-scr. Nada se escala después: la cámara de la escena no entra aquí."""
    SX, SY, SW, SH = 36, 250, 1008, 630
    k = SW / lw
    lh = round(SH / k)
    bg = ("linear-gradient(180deg,#bcd6d6 0%,#a8c8c9 60%,#9cbfc0 100%)" if fondo == "oficina"
          else "linear-gradient(180deg,#d9e9ee 0%,#c4dde4 100%)")
    teclas = ""
    filas = 5
    for f in range(filas):
        ya = 930 + f * 26
        yb = ya + 21
        ka = 0.86 + f * 0.035
        kb = ka + 0.028
        n = 14
        for i in range(n):
            u0, u1 = (i + 0.08) / n, (i + 0.92) / n
            if f == 4 and 4 <= i <= 9:
                if i != 4:
                    continue
                u0, u1 = 4.08 / n, 9.92 / n
            xa0, xa1 = 540 + (u0 - 0.5) * 880 * ka, 540 + (u1 - 0.5) * 880 * ka
            xb0, xb1 = 540 + (u0 - 0.5) * 880 * kb, 540 + (u1 - 0.5) * 880 * kb
            teclas += f'<path d="M{xa0:.1f} {ya} L{xa1:.1f} {ya} L{xb1:.1f} {yb} L{xb0:.1f} {yb}Z" fill="#26272c"/>'
    return f'''<div class="lapf" id="{lid}">
 <div style="position:absolute;inset:0;background:{bg}"></div>
 <div style="position:absolute;left:-100px;top:150px;width:1280px;height:900px;background:radial-gradient(closest-side, rgba(220,245,255,.55), rgba(220,245,255,0))"></div>
 <svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
  <defs><linearGradient id="{lid}-dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d2a8"/><stop offset="1" stop-color="#d6a672"/></linearGradient>
  <linearGradient id="{lid}-deck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe4ea"/><stop offset="1" stop-color="#b9c0c9"/></linearGradient>
  <linearGradient id="{lid}-fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a5a70"/><stop offset="1" stop-color="#1c4255"/></linearGradient></defs>
  <rect x="0" y="1040" width="1080" height="160" fill="url(#{lid}-dk)"/>
  <rect x="0" y="1040" width="1080" height="6" fill="#fbe6c6"/>
  <rect x="0" y="1200" width="1080" height="16" fill="#c99a68"/>
  <rect x="0" y="1216" width="1080" height="720" fill="url(#{lid}-fr)"/>
  <rect x="0" y="1216" width="1080" height="24" fill="#0f2c3a" opacity=".35"/>
  <ellipse cx="540" cy="1086" rx="560" ry="26" fill="#0a1a26" opacity=".28"/>
  <path d="M86 900 L994 900 L1060 1072 L20 1072 Z" fill="url(#{lid}-deck)"/>
  <path d="M20 1072 L1060 1072 L1054 1086 L26 1086 Z" fill="#8f97a2"/>
  <path d="M470 1086 L610 1086 L606 1080 L474 1080Z" fill="#7b838e"/>
  {teclas}
  <path d="M390 1068 L690 1068 L680 1040 L400 1040Z" fill="#aeb6c0" opacity="0"/>
  <path d="M398 1060 L682 1060 L676 1072 L404 1072Z" fill="#c9d0d8"/>
  <rect x="{SX - 22}" y="{SY - 24}" width="{SW + 44}" height="{SH + 54}" rx="26" fill="#121317"/>
  <rect x="{SX - 22}" y="{SY - 24}" width="{SW + 44}" height="{SH + 54}" rx="26" fill="none" stroke="#9aa3ad" stroke-width="3"/>
  <circle cx="540" cy="{SY - 12}" r="4.5" fill="#2a2c33"/><circle cx="540" cy="{SY - 12}" r="1.8" fill="#4a5a70"/>
  <path d="M{SX - 22} {SY + SH + 30} L{SX + SW + 22} {SY + SH + 30} L{SX + SW + 40} {SY + SH + 44} L{SX - 40} {SY + SH + 44}Z" fill="#3a3d45"/>
  <rect x="{SX + 360}" y="{SY + SH + 8}" width="{SW - 720}" height="14" rx="7" fill="#1e2026"/>
  {extra}
 </svg>
 <div class="pscr" id="{lid}-p" style="position:absolute;left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;overflow:hidden;border-radius:6px;background:#000">
  <div class="lscr" id="{lid}-scr" style="position:absolute;left:0;top:0;width:{lw}px;height:{lh}px;transform:scale({k:.6f});transform-origin:0 0;overflow:hidden;font-family:var(--ui);color:#1d1d1f">{pantalla_html}</div>
  <div style="position:absolute;inset:0;background:linear-gradient(125deg, rgba(255,255,255,.06) 0%, rgba(255,255,255,0) 38%);pointer-events:none"></div>
 </div>
</div>'''


# ================================================================ plano inserto: celular en la mano
def celular(cid, pantalla_html, x=486, y=250, w=500):
    """Celular grande en la mano (x = centro, y = borde de arriba). Marco con bordes redondeados, botones laterales,
    isla en la pantalla. Pantalla lógica 360 de ancho: #cid-scr. La mano y el celular son un solo grupo (#cid)."""
    h = round(w * 2.06)
    b = 15
    sw, sh = w - 2 * b, h - 2 * b
    lw = 360
    k = sw / lw
    lh = round(sh / k)
    left = x - w / 2
    return f'''<div id="{cid}" style="position:absolute;left:{left:.0f}px;top:{y}px;width:{w}px;height:{h}px;transform-origin:50% 90%">
 <div style="position:absolute;left:-30px;top:30px;width:{w + 60}px;height:{h}px;border-radius:90px;background:rgba(5,15,25,.35);filter:blur(30px)"></div>
 <i style="position:absolute;left:-7px;top:{h * 0.2:.0f}px;width:8px;height:70px;border-radius:4px;background:#5f6b78"></i>
 <i style="position:absolute;left:-7px;top:{h * 0.2 + 90:.0f}px;width:8px;height:70px;border-radius:4px;background:#5f6b78"></i>
 <i style="position:absolute;right:-7px;top:{h * 0.26:.0f}px;width:8px;height:110px;border-radius:4px;background:#5f6b78"></i>
 <div style="position:absolute;inset:0;border-radius:78px;background:linear-gradient(135deg,#7d8a98,#3d4652 40%,#59636f);box-shadow:inset 0 0 0 3px #9aa6b3"></div>
 <div style="position:absolute;left:5px;top:5px;right:5px;bottom:5px;border-radius:74px;background:#0b0d10"></div>
 <div class="cscr" id="{cid}-p" style="position:absolute;left:{b}px;top:{b}px;width:{sw}px;height:{sh}px;border-radius:64px;overflow:hidden;background:#000">
  <div id="{cid}-scr" style="position:absolute;left:0;top:0;width:{lw}px;height:{lh}px;transform:scale({k:.6f});transform-origin:0 0;overflow:hidden;font-family:var(--ui);color:#1d1d1f">{pantalla_html}</div>
  <div style="position:absolute;left:50%;top:22px;width:{sw * 0.3:.0f}px;height:{sw * 0.085:.0f}px;margin-left:-{sw * 0.15:.0f}px;border-radius:30px;background:#000;z-index:5"></div>
  <div style="position:absolute;inset:0;background:linear-gradient(120deg, rgba(255,255,255,.08) 0%, rgba(255,255,255,0) 35%);pointer-events:none;z-index:6"></div>
 </div>
 <svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position:absolute;left:0;top:0;overflow:visible;pointer-events:none">
  <path d="M{w * 0.98:.0f} {h * 0.62:.0f} C{w * 1.08:.0f} {h * 0.62:.0f} {w * 1.1:.0f} {h * 0.70:.0f} {w * 1.04:.0f} {h * 0.74:.0f} L{w * 0.98:.0f} {h * 0.76:.0f}Z" fill="{C["piel"]}"/>
  <path d="M{w * 0.99:.0f} {h * 0.62:.0f} C{w * 1.04:.0f} {h * 0.63:.0f} {w * 1.06:.0f} {h * 0.66:.0f} {w * 1.05:.0f} {h * 0.69:.0f}" stroke="{C["piel2"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M{-w * 0.02:.0f} {h * 0.70:.0f} C{-w * 0.10:.0f} {h * 0.70:.0f} {-w * 0.12:.0f} {h * 0.75:.0f} {-w * 0.05:.0f} {h * 0.78:.0f} L{w * 0.01:.0f} {h * 0.79:.0f}Z" fill="{C["piel"]}"/>
  <path d="M{-w * 0.02:.0f} {h * 0.79:.0f} C{-w * 0.10:.0f} {h * 0.79:.0f} {-w * 0.12:.0f} {h * 0.84:.0f} {-w * 0.05:.0f} {h * 0.87:.0f} L{w * 0.01:.0f} {h * 0.88:.0f}Z" fill="{C["piel"]}"/>
  <path d="M{-w * 0.06:.0f} {h * 0.88:.0f} C{-w * 0.12:.0f} {h * 0.94:.0f} {-w * 0.08:.0f} {h * 1.08:.0f} {w * 0.1:.0f} {h * 1.14:.0f} L{w * 0.9:.0f} {h * 1.16:.0f} C{w * 1.06:.0f} {h * 1.06:.0f} {w * 1.1:.0f} {h * 0.9:.0f} {w * 1.0:.0f} {h * 0.84:.0f} L{w * 0.96:.0f} {h * 0.97:.0f} C{w * 0.7:.0f} {h * 1.02:.0f} {w * 0.3:.0f} {h * 1.02:.0f} {w * 0.04:.0f} {h * 0.97:.0f}Z" fill="{C["piel"]}"/>
  <path d="M{w * 0.2:.0f} {h * 1.06:.0f} C{w * 0.4:.0f} {h * 1.09:.0f} {w * 0.6:.0f} {h * 1.09:.0f} {w * 0.8:.0f} {h * 1.06:.0f}" stroke="{C["piel2"]}" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>
  <path d="M{-w * 0.04:.0f} {h * 1.1:.0f} L{-w * 0.16:.0f} {h * 1.9:.0f} L{w * 1.16:.0f} {h * 1.9:.0f} L{w * 1.04:.0f} {h * 1.12:.0f} C{w * 0.7:.0f} {h * 1.18:.0f} {w * 0.3:.0f} {h * 1.18:.0f} {-w * 0.04:.0f} {h * 1.1:.0f}Z" fill="url(#{cid}-mg)"/>
  <defs><linearGradient id="{cid}-mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1fb6a8"/><stop offset="1" stop-color="{C["hood2"]}"/></linearGradient></defs>
 </svg>
</div>'''


# ================================================================ macOS dentro de los insertos (pantalla lógica pequeña, letra grande)
FONDO_MAC = ('<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 20% 10%, #9fd3e0 0%, #5fa3c9 40%, #2f5f98 75%, #1f3f6e 100%)"></div>'
             '<div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 80% 95%, rgba(255,190,140,.55), rgba(255,190,140,0))"></div>')


def barra_mac(app="Finder", menus=("Archivo", "Edición", "Visualización", "Ventana", "Ayuda"), hora="6:04", fecha="vie 13 nov", h=22, fs=12):
    ms = "".join(f'<span>{m}</span>' for m in menus)
    return (f'<div style="position:absolute;left:0;right:0;top:0;height:{h}px;display:flex;align-items:center;gap:14px;padding:0 12px;'
            f'background:rgba(246,246,248,.7);backdrop-filter:blur(20px);font:500 {fs}px var(--ui);color:#1d1d1f;z-index:40;white-space:nowrap">'
            f'<span style="display:flex">{APPLE}</span><b style="font-weight:700">{app}</b>{ms}'
            f'<span style="margin-left:auto;display:flex;gap:10px;align-items:center">{WIFI}{BATT}<span>{fecha}  {hora}</span></span></div>')


BEACHBALL = ('<svg viewBox="0 0 40 40" width="26" height="26"><defs><clipPath id="bbc"><circle cx="20" cy="20" r="18"/></clipPath></defs>'
             '<g clip-path="url(#bbc)">' + "".join(
                 f'<path d="M20 20 L{20 + 30 * math.cos(math.radians(a)):.1f} {20 + 30 * math.sin(math.radians(a)):.1f} A30 30 0 0 1 {20 + 30 * math.cos(math.radians(a + 60)):.1f} {20 + 30 * math.sin(math.radians(a + 60)):.1f}Z" fill="{c}"/>'
                 for a, c in zip(range(0, 360, 60), ["#ff3b30", "#ff9500", "#ffcc00", "#34c759", "#007aff", "#af52de"]))
             + '</g><circle cx="20" cy="20" r="18" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="1.5"/>'
             '<circle cx="14" cy="13" r="7" fill="#fff" opacity=".35"/></svg>')

# ================================================================ onda de nota de voz
def onda(n, sem=1.0, alto=40, niveles=None, ancho_barra=4, gap=3, color="#0f978f", cls="ob"):
    """Barras de una nota de voz. niveles (0–1) = de la voz real; si no, una forma determinista."""
    out = ""
    for k in range(n):
        v = niveles[min(len(niveles) - 1, int(k * len(niveles) / n))] if niveles else abs(math.sin(k * 0.61 + sem) * math.sin(k * 0.23 + sem * 2.1)) * 0.9 + 0.1
        out += f'<i class="{cls}" style="height:{max(4, alto * v):.0f}px;width:{ancho_barra}px;margin-right:{gap}px;background:{color}"></i>'
    return out


# ================================================================ subtítulos (como en Valentina: trozo cortito, palabra actual resaltada)
ENLACE = {"de", "del", "un", "una", "el", "la", "los", "las", "a", "al", "su", "tu", "y", "en", "que", "con", "por", "para", "lo", "se", "ni", "no", "te", "cómo"}


JUNTOS = {("fin", "de"), ("de", "semana"), ("nuevo", "pedido"), ("notas", "de"), ("de", "voz"), ("le", "das"), ("primer", "día"), ("tu", "voz")}


def trozos(palabras, max_chars=21, max_pal=4):
    out, cur = [], []
    for p in palabras:
        txt = " ".join(x["w"] for x in cur + [p])
        if cur and (len(txt) > max_chars or len(cur) >= max_pal or p["voz"] != cur[-1]["voz"]):
            # no cortar después de una palabra de enlace («un fin de | semana»): se pasa al trozo siguiente
            lleva = []
            sig = p
            while len(cur) > 1 and p["voz"] == cur[-1]["voz"] and cur[-1]["w"][-1] not in ",.?!…:" and (
                    _n(cur[-1]["w"]) in ENLACE or (_n(cur[-1]["w"]), _n(sig["w"])) in JUNTOS):
                sig = cur.pop()
                lleva.insert(0, sig)
            out.append(cur); cur = lleva
        cur.append(p)
        if p["w"][-1] in ",.?!…:":
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def subtitulos(esc, max_chars=21, top=1150):
    """HTML de los subtítulos (abajo, base en y top+250, dentro de x 72–900) y su JSON. Color del resaltado según quién habla."""
    ts = trozos(esc.palabras(), max_chars)
    datos, html_ = [], ""
    for k, tr in enumerate(ts):
        t_in = max(0, tr[0]["t0"] - 0.08)
        sig = ts[k + 1][0]["t0"] - 0.08 if k + 1 < len(ts) else esc.dur
        t_out = min(sig, tr[-1]["t1"] + 0.45, esc.dur)
        voz = tr[0]["voz"]
        spans = "".join(f'<span class="sw" id="sb{k}-{j}">{H.escape(p["w"])}</span> ' for j, p in enumerate(tr))
        icono = ('<span class="sb-mic"><svg width="26" height="26" viewBox="0 0 24 24"><rect x="8" y="2" width="8" height="13" rx="4" fill="#fff"/>'
                 '<path d="M5 11a7 7 0 0014 0M12 18v4" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></span>') if voz == "S" else ""
        html_ += f'<div class="sbt" id="sb{k}"><div class="sbp v{voz}">{icono}{spans.strip()}</div></div>'
        datos.append(dict(i=t_in, o=t_out, c=VOZ_COLOR[voz], w=[[p["t0"], p["t1"]] for p in tr], pegado=sig - t_out < 0.02))
    return f'<div class="subs" style="top:{top}px">{html_}</div>', datos


CSS_COMUN = """
html, body { background: #13293d; }
.mundo, .lapf { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; transform-origin: 540px 900px; }
.sala, .capa-ciudad { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 540px 700px; }
.subs { position: absolute; left: 72px; width: 828px; height: 250px; z-index: 200; pointer-events: none; }
.sbt { position: absolute; left: 0; right: 0; bottom: 0; display: flex; justify-content: center; opacity: 0; }
.sbp { max-width: 820px; padding: 12px 26px 16px; border-radius: 28px; background: rgba(255, 248, 236, .96);
  box-shadow: 0 10px 30px rgba(10, 26, 38, .30), 0 0 0 2px rgba(19, 41, 61, .06);
  font: 800 58px/1.16 Jakarta, sans-serif; color: #13293d; text-align: center; letter-spacing: -.01em; }
.sb-mic { display: inline-grid; place-items: center; width: 50px; height: 50px; border-radius: 50%; background: #0f978f; vertical-align: 4px; margin-right: 12px; }
.sw { display: inline-block; padding: 0 8px; margin: 0 -4px; border-radius: 14px; }
.txt { font-family: Jakarta, sans-serif; }
.ob { display: inline-block; border-radius: 3px; flex: none; }
.chip { position: absolute; display: flex; align-items: center; gap: 14px; padding: 14px 24px; border-radius: 22px; background: #fff7ec;
  box-shadow: 0 12px 30px rgba(10, 26, 38, .25); font: 800 36px Jakarta; color: #13293d; white-space: nowrap; }
"""

PRELUDIO = r"""
// ---------- ayudas de la historia (tiempos locales) ----------
function Escena(fn, op = {}) {
  Motor.iniciar("escena", (M) => { H_.init(M); fn(M); H_.subs(M, SUBS); }, Object.assign({ sonido: false }, op));
}
const H_ = {
  // punto local (px sin escalar) de un elemento dentro de un contenedor escalado
  LP(sel, cont, ax = 0.5, ay = 0.5) {
    const c = document.querySelector(cont), e = document.querySelector(sel);
    if (!c || !e) throw new Error("LP: falta " + (c ? sel : cont));
    const rc = c.getBoundingClientRect(), re = e.getBoundingClientRect(), k = rc.width / c.offsetWidth;
    return { x: (re.left - rc.left + re.width * ax) / k, y: (re.top - rc.top + re.height * ay) / k };
  },
  respira(M, id, dur, amp = 0.012) {
    const n = Math.max(1, Math.floor(dur / 1.7));
    M.tl.fromTo(`#${id}-torso`, { scaleY: 1 }, { scaleY: 1 + amp, transformOrigin: "50% 100%", duration: 1.7, ease: "sine.inOut", yoyo: true, repeat: n }, 0);
    M.tl.fromTo(`#${id}-cab`, { rotation: -1.2, y: 0 }, { rotation: 1.3, y: 2.5, svgOrigin: "200 300", duration: 2.3, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 2.3)) }, 0);
  },
  init(M) {
    document.querySelectorAll(".lid").forEach((l) => M.tl.set(l, { scaleY: +l.dataset.l || 0, transformOrigin: "50% 0%" }, 0));
  },
  parpadea(M, id, t, queda = null) {
    const l = document.querySelector(`#${id}-par .lid`), q = queda ?? (+l.dataset.l || 0);
    M.tl.to(`#${id}-par .lid`, { scaleY: 1, transformOrigin: "50% 0%", duration: 0.07, ease: "power1.in" }, t);
    M.tl.to(`#${id}-par .lid`, { scaleY: q, transformOrigin: "50% 0%", duration: 0.09, ease: "power1.out" }, t + 0.1);
  },
  parpadeos(M, id, t0, t1, extra = [], queda = null) {
    for (let t = t0, k = 0; t < t1 - 0.3; k++, t += 2.3 + 1.3 * Math.abs(Math.sin(k * 1.9 + 0.7))) H_.parpadea(M, id, t, queda);
    extra.forEach((t) => H_.parpadea(M, id, t, queda));
  },
  boca(M, id, nombre, t) {
    ["sonrisa", "feliz", "neutra", "preocupada", "abierta", "o", "mueca", "ladeada"].forEach((b) => M.tl.set(`#${id}-m-${b}`, { opacity: b === nombre ? 1 : 0 }, t));
  },
  habla(M, id, t0, t1, queda = "sonrisa") {
    const seq = ["abierta", "neutra", "o", "abierta", "sonrisa", "abierta", "o", "neutra"];
    let t = t0, k = 0;
    while (t < t1 - 0.06) { H_.boca(M, id, seq[k % seq.length], t); t += 0.09 + 0.07 * Math.abs(Math.sin(k * 2.3 + 1.1)); k++; }
    H_.boca(M, id, queda, t1);
  },
  // cejas: "preocupadas" (puntas de adentro arriba), "arriba" (sorpresa), "normal"
  cejas(M, id, modo, t, d = 0.18) {
    const v = { normal: [0, 0, 0], preocupadas: [-12, 12, -4], arriba: [0, 0, -12], enojo: [10, -10, 3] }[modo];
    M.tl.to(`#${id}-cejaL`, { rotation: v[1], y: v[2], svgOrigin: "165 160", duration: d, ease: "power2.out" }, t);
    M.tl.to(`#${id}-cejaR`, { rotation: v[0], y: v[2], svgOrigin: "235 160", duration: d, ease: "power2.out" }, t);
  },
  sudor(M, id, t, dur = 1.6) {
    M.tl.fromTo(`#${id}-sudor`, { opacity: 0, y: -6 }, { opacity: 1, y: 0, duration: 0.2, ease: "power2.out", immediateRender: false }, t);
    M.tl.to(`#${id}-sudor`, { y: 26, opacity: 0, duration: 0.5, ease: "power2.in" }, t + dur);
  },
  // cámara de la escena: TODO junto (#mundo). La ciudad lejana solo compensa un poco la escala (parallax leve).
  cam(M, mundo, t, d, s = 1, x = 0, y = 0, ease = "sine.inOut") {
    M.tl.to(`#${mundo}-mundo`, { scale: s, x, y, duration: d, ease }, t);
    const cc = document.querySelector(`#${mundo}-mundo > .capa-ciudad`);
    if (cc) M.tl.to(cc, { scale: (1 + (s - 1) * 0.5) / s, x: -x * 0.35, duration: d, ease }, t);
  },
  camSet(M, mundo, s = 1, x = 0, y = 0) {
    M.tl.set(`#${mundo}-mundo`, { scale: s, x, y }, 0);
    const cc = document.querySelector(`#${mundo}-mundo > .capa-ciudad`);
    if (cc) M.tl.set(cc, { scale: (1 + (s - 1) * 0.5) / s, x: -x * 0.35 }, 0);
  },
  reloj(M, rid, t, d, deH, aH, ease = "power2.inOut") {
    M.tl.fromTo(`#${rid}-h`, { rotation: deH * 30 }, { rotation: aH * 30, svgOrigin: "0 0", duration: d, ease, immediateRender: false }, t);
    M.tl.fromTo(`#${rid}-m`, { rotation: deH * 360 }, { rotation: aH * 360, svgOrigin: "0 0", duration: d, ease, immediateRender: false }, t);
  },
  relojFijo(M, rid, h) {
    M.tl.set(`#${rid}-h`, { rotation: h * 30, svgOrigin: "0 0" }, 0);
    M.tl.set(`#${rid}-m`, { rotation: h * 360, svgOrigin: "0 0" }, 0);
  },
  vapor(M, tid, dur) {
    M.tl.fromTo(`#${tid}-vap path`, { y: 4, opacity: 0.2 }, { y: -8, opacity: 0.75, duration: 1.4, stagger: 0.5, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 1.4)) }, 0);
  },
  // subtítulos: el trozo entra al decirse su primera palabra; la palabra actual se resalta con el color de quien habla
  subs(M, datos) {
    datos.forEach((d, k) => {
      const el = `#sb${k}`;
      M.tl.fromTo(el, { opacity: 0, y: 16, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "power3.out", immediateRender: false }, d.i);
      if (d.pegado) M.tl.set(el, { opacity: 0 }, d.o);
      else M.tl.to(el, { opacity: 0, duration: 0.14, ease: "power1.in" }, d.o - 0.14);
      d.w.forEach(([a, b], j) => {
        const w = `#sb${k}-${j}`;
        const fin = j + 1 < d.w.length ? d.w[j + 1][0] : d.o;
        M.tl.set(w, { backgroundColor: d.c, color: "#fff8ee" }, Math.max(d.i, a - 0.02));
        if (j + 1 < d.w.length) M.tl.set(w, { backgroundColor: "rgba(0,0,0,0)", color: "#13293d" }, fin - 0.02);
      });
    });
  },
};
"""


def generar(esc, cuerpo, js, css="", beats=None, subs=True, max_chars=21, subs_top=1150):
    """Escribe <proyecto>/<nombre>.html y escenas/<nombre>.sfx.json."""
    sub_html, sub_datos = subtitulos(esc, max_chars, subs_top) if subs else ("", [])
    pre = (PRELUDIO + f"\nconst B = {json.dumps(beats or {})};\nconst SUBS = {json.dumps(sub_datos)};\nconst DUR = {esc.dur};\n")
    html_ = f'<section id="s" class="clip scene" data-start="0" data-duration="{esc.dur}" data-track-index="0">{cuerpo}{sub_html}</section>'
    doc = pagina("escena", esc.dur, html_, pre + js, CSS_COMUN + css, ANCHO, ALTO)
    open(os.path.join(PROY, esc.nombre + ".html"), "w", encoding="utf-8").write(doc)
    json.dump(dict(t0=esc.t0, dur=esc.dur, sfx=esc.sfx), open(os.path.join(AQUI, esc.nombre + ".sfx.json"), "w"), indent=1)
    print(f"{esc.nombre}.html listo ({esc.dur} s · global {esc.t0:.2f}–{esc.t1:.2f})")


if __name__ == "__main__":
    for k, v in PLAN.items():
        print(k, f"{v[0]:.3f}–{v[1]:.3f}", round(v[1] - v[0], 2))
    print("TOTAL", TOTAL)
