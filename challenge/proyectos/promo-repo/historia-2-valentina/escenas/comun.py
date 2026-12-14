# Piezas compartidas de «Las 6 horas de Valentina» (vertical 1080x1920).
# Tiempos: la voz (voz/palabras.json, tiempos de whisper corregidos con el guion) entra en el video a LEAD s.
# Cada escena es un tramo [t0, t1) del tiempo global; dentro de la escena el tiempo empieza en 0.
import os, sys, json, math, html as H
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina  # noqa: E402

ANCHO, ALTO, FPS = 1080, 1920, 30
LEAD = 0.3
PROY = os.path.dirname(AQUI)
PAL = [dict(p) for p in json.load(open(os.path.join(PROY, "voz", "palabras.json"), encoding="utf-8"))]
for p in PAL:
    p["g0"], p["g1"] = p["t0"] + LEAD, p["t1"] + LEAD
FIN_VOZ = PAL[-1]["g1"]
TOTAL = round((FIN_VOZ + 2.4) * FPS) / FPS


def _n(s):
    import re
    return re.sub(r"[^\wáéíóúñü]", "", s.lower())


def idx(frase, desde=0):
    """Índice de la primera palabra de `frase` en el guion (a partir de `desde`)."""
    f = [_n(x) for x in frase.split()]
    for i in range(desde, len(PAL)):
        if [_n(PAL[i + k]["w"]) for k in range(len(f)) if i + k < len(PAL)] == f:
            return i
    raise ValueError("no está: " + frase)


def _corte(i):   # mitad de la pausa antes de la palabra i, en fotogramas exactos
    return round((PAL[i - 1]["g1"] + PAL[i]["g0"]) / 2 * FPS) / FPS


INICIOS = [("01_gancho", 0), ("02_dolor", "Zoom aquí"), ("03_madrugada", "El reloj no"), ("04_grabo", "Una noche"),
           ("05_pantallas", "Y sus palabras"), ("06_manana", "A la mañana"), ("07_dormir", "Valentina volvió"),
           ("08_tarjeta", "¿Quieres editar")]
PLAN = {}
_b = [0 if f == 0 else _corte(idx(f)) for _, f in INICIOS] + [TOTAL]
for k, (nom, _) in enumerate(INICIOS):
    PLAN[nom] = (_b[k], _b[k + 1])


class Beats(dict):
    """dict con acceso por atributo (B.seis)."""
    __getattr__ = dict.__getitem__


class Escena:
    """Tramo de una escena: tiempos locales de las palabras y colector de efectos de sonido."""
    def __init__(self, nombre):
        self.nombre = nombre
        self.t0, self.t1 = PLAN[nombre]
        self.dur = round((self.t1 - self.t0) * FPS) / FPS
        self.sfx = []

    def w(self, frase, desde_global=0.0, fin=False):
        """Tiempo LOCAL en que empieza (o termina, fin=True) la frase dicha."""
        i0 = next(i for i, p in enumerate(PAL) if p["g0"] >= max(desde_global, self.t0 - 0.05))
        i = idx(frase, i0)
        n = len(frase.split())
        return round((PAL[i + n - 1]["g1"] if fin else PAL[i]["g0"]) - self.t0, 3)

    def palabras(self):
        return [dict(w=p["w"], t0=round(p["g0"] - self.t0, 3), t1=round(p["g1"] - self.t0, 3))
                for p in PAL if self.t0 - 0.01 <= p["g0"] < self.t1]

    def s(self, t, fuente, db=-20.0, **kw):
        """Efecto de sonido en tiempo local. fuente: 'ui:<familia>/<nombre>' (cc0ui), 'bank:<nombre>' o 'cc0:<nombre>'."""
        self.sfx.append(dict(t=round(t, 3), f=fuente, db=db, **kw))


# ================================================================ paleta
C = dict(
    tinta="#2a1f33", crema="#fff6e8", terracota="#e0663f", mostaza="#f2b544", teal="#2f8f8a", rosa="#ee8f7a",
    piel="#f3bd94", piel2="#e3a07a", pelo="#3a2232", pelo2="#5a3a4c", sueter="#f2b544", sueter2="#dc9a2c",
    madera="#b9784e", madera2="#8a5236", madera3="#5f3626",
)


# ================================================================ Valentina (SVG, viewBox 0 0 400 470)
BOCAS = ["sonrisa", "feliz", "neutra", "cansada", "abierta", "o", "bostezo"]


def valentina(vid, ancho=400, boca="sonrisa", brazo=False, gafas=True, ojos="abiertos", estilo=""):
    """Personaje: cabeza (#vid-cabp > #vid-cab), torso (#vid-torso), párpados (#vid-par, scaleY 0→1 para parpadear),
    ojos cerrados (#vid-cerr), bocas #vid-m-<nombre> (una visible), brazo apoyado (#vid-brazo), brillo de pantalla (#vid-glow)."""
    al = ancho * 470 / 400
    def bocas():
        d = {
            "sonrisa": f'<path d="M181 251 Q200 268 219 251" stroke="#8a3436" stroke-width="5.5" stroke-linecap="round" fill="none"/>',
            "feliz": f'<path d="M177 247 Q200 280 223 247 Z" fill="#8a3436"/><path d="M188 262 Q200 272 212 262 Q200 258 188 262Z" fill="#e8786e"/>',
            "neutra": f'<path d="M187 257 L213 257" stroke="#8a3436" stroke-width="5.5" stroke-linecap="round"/>',
            "cansada": f'<path d="M183 259 Q191 253 200 259 Q209 265 217 259" stroke="#8a3436" stroke-width="5" stroke-linecap="round" fill="none"/>',
            "abierta": f'<ellipse cx="200" cy="256" rx="12" ry="9" fill="#7a2c33"/><path d="M191 260 Q200 265 209 260 Q200 257 191 260Z" fill="#e8786e"/>',
            "o": f'<ellipse cx="200" cy="257" rx="7.5" ry="10" fill="#7a2c33"/>',
            "bostezo": f'<ellipse cx="200" cy="262" rx="14" ry="20" fill="#7a2c33"/><ellipse cx="200" cy="274" rx="9" ry="6" fill="#e8786e"/>',
        }
        return "".join(f'<g id="{vid}-m-{k}" style="opacity:{1 if k == boca else 0}">{v}</g>' for k, v in d.items())
    ojo_y = 202
    lids_op = {"abiertos": 0, "cansados": 0.55, "cerrados": 0}[ojos]
    ab = 0 if ojos == "cerrados" else 1
    brz = ""
    if brazo:   # antebrazo que sube desde abajo a la izquierda y mano bajo la mejilla
        brz = (f'<g id="{vid}-brazo"><path d="M38 470 C52 404 84 344 120 300 L166 318 C140 360 120 420 116 470 Z" fill="url(#{vid}-sue)"/>'
               f'<path d="M98 330 C110 318 124 308 138 302" stroke="{C["sueter2"]}" stroke-width="5" fill="none" opacity=".6"/>'
               f'<path d="M112 296 C112 272 134 258 156 262 C176 266 186 284 182 302 C178 320 158 330 138 326 C122 322 112 312 112 296Z" fill="{C["piel"]}"/>'
               f'<path d="M150 268 C162 270 172 278 176 290" stroke="{C["piel2"]}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
               f'<path d="M146 278 C158 281 166 288 170 298" stroke="{C["piel2"]}" stroke-width="3.5" fill="none" stroke-linecap="round"/></g>')
    gf = ""
    if gafas:
        gf = (f'<g id="{vid}-gafas" fill="rgba(255,255,255,.10)" stroke="{C["pelo"]}" stroke-width="4.5">'
              f'<circle cx="164" cy="{ojo_y}" r="27"/><circle cx="236" cy="{ojo_y}" r="27"/>'
              f'<path d="M191 {ojo_y - 2} Q200 {ojo_y - 8} 209 {ojo_y - 2}" fill="none"/>'
              f'<path d="M137 {ojo_y - 4} L117 {ojo_y - 10}" fill="none"/><path d="M263 {ojo_y - 4} L283 {ojo_y - 10}" fill="none"/>'
              f'<path d="M150 {ojo_y - 16} Q158 {ojo_y - 21} 166 {ojo_y - 20}" stroke="#fff" stroke-width="3" opacity=".55" fill="none" stroke-linecap="round"/>'
              f'<path d="M222 {ojo_y - 16} Q230 {ojo_y - 21} 238 {ojo_y - 20}" stroke="#fff" stroke-width="3" opacity=".55" fill="none" stroke-linecap="round"/></g>')
    return f'''<svg id="{vid}" class="val" viewBox="0 0 400 470" width="{ancho}" height="{al:.0f}" style="overflow:visible;{estilo}">
<defs>
 <radialGradient id="{vid}-skin" cx="45%" cy="38%" r="70%"><stop offset="0" stop-color="#f9cfab"/><stop offset=".65" stop-color="{C["piel"]}"/><stop offset="1" stop-color="#e2a07c"/></radialGradient>
 <linearGradient id="{vid}-sue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7c35a"/><stop offset="1" stop-color="{C["sueter2"]}"/></linearGradient>
 <linearGradient id="{vid}-hair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4b2c40"/><stop offset="1" stop-color="#2b1826"/></linearGradient>
 <radialGradient id="{vid}-glw" cx="50%" cy="60%" r="55%"><stop offset="0" stop-color="#bcd7ff" stop-opacity=".55"/><stop offset="1" stop-color="#bcd7ff" stop-opacity="0"/></radialGradient>
</defs>
<g id="{vid}-todo">
<g id="{vid}-torso">
 <path d="M96 196 C92 250 102 304 128 330 L272 330 C298 304 308 250 304 196 Z" fill="url(#{vid}-hair)"/>
 <path d="M176 258 L176 322 Q200 338 224 322 L224 258 Z" fill="{C["piel2"]}"/>
 <path d="M34 470 C38 372 92 318 200 312 C308 318 362 372 366 470 Z" fill="url(#{vid}-sue)"/>
 <path d="M156 318 Q200 362 244 318" stroke="{C["sueter2"]}" stroke-width="12" fill="none" stroke-linecap="round"/>
 <path d="M92 400 C100 380 112 366 126 356 M308 400 C300 380 288 366 274 356" stroke="{C["sueter2"]}" stroke-width="4" fill="none" opacity=".5"/>
 <circle cx="248" cy="392" r="10" fill="{C["teal"]}" opacity=".9"/><circle cx="248" cy="392" r="4" fill="#fff6e8"/>
</g>
<g id="{vid}-cabp"><g id="{vid}-cab">
 <circle cx="200" cy="58" r="40" fill="url(#{vid}-hair)"/>
 <path d="M168 80 Q200 70 232 80" stroke="{C["terracota"]}" stroke-width="9" fill="none" stroke-linecap="round"/>
 <path d="M100 196 C94 104 150 66 200 66 C250 66 306 104 300 196 C296 214 288 226 278 232 L122 232 C112 226 104 214 100 196Z" fill="url(#{vid}-hair)"/>
 <circle cx="114" cy="206" r="15" fill="{C["piel2"]}"/><circle cx="286" cy="206" r="15" fill="{C["piel2"]}"/>
 <path d="M200 94 C262 94 290 138 290 196 C290 258 250 294 200 294 C150 294 110 258 110 196 C110 138 138 94 200 94Z" fill="url(#{vid}-skin)"/>
 <ellipse cx="146" cy="240" rx="17" ry="9" fill="{C["rosa"]}" opacity=".45"/><ellipse cx="254" cy="240" rx="17" ry="9" fill="{C["rosa"]}" opacity=".45"/>
 <path d="M106 192 C102 120 150 84 204 86 C258 86 300 122 294 186 C280 154 254 132 226 124 C216 146 186 156 150 154 C132 164 116 176 106 192Z" fill="url(#{vid}-hair)"/>
 <path d="M150 104 C170 94 196 92 220 96" stroke="{C["pelo2"]}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>
 <path id="{vid}-cejaL" d="M148 168 Q164 159 181 165" stroke="{C["pelo"]}" stroke-width="6" stroke-linecap="round" fill="none"/>
 <path id="{vid}-cejaR" d="M219 165 Q236 159 252 168" stroke="{C["pelo"]}" stroke-width="6" stroke-linecap="round" fill="none"/>
 <g id="{vid}-ojos" style="opacity:{ab}">
  <ellipse cx="164" cy="{ojo_y}" rx="9" ry="12" fill="#2a1b26"/><ellipse cx="236" cy="{ojo_y}" rx="9" ry="12" fill="#2a1b26"/>
  <circle cx="167" cy="{ojo_y - 5}" r="3.2" fill="#fff"/><circle cx="239" cy="{ojo_y - 5}" r="3.2" fill="#fff"/>
 </g>
 <g id="{vid}-par" fill="{C["piel"]}" style="opacity:{1 if ab else 0}">
  <ellipse class="lid" cx="164" cy="{ojo_y}" rx="13" ry="16" data-l="{lids_op}"/>
  <ellipse class="lid" cx="236" cy="{ojo_y}" rx="13" ry="16" data-l="{lids_op}"/>
 </g>
 <g id="{vid}-cerr" style="opacity:{0 if ab else 1}" stroke="#2a1b26" stroke-width="4.5" fill="none" stroke-linecap="round">
  <path d="M152 204 Q164 214 176 204"/><path d="M224 204 Q236 214 248 204"/>
 </g>
 <path d="M200 214 Q193 230 203 234" stroke="#d58a66" stroke-width="4" fill="none" stroke-linecap="round"/>
 {gf}
 {bocas()}
 <ellipse id="{vid}-glow" cx="200" cy="210" rx="120" ry="110" fill="url(#{vid}-glw)" style="opacity:0;mix-blend-mode:screen"/>
</g></g>
{brz}
</g>
</svg>'''


# ================================================================ cuarto (capas con parallax)
def taza(tid, x, y, color, escala=1.0):
    """Taza de café con vapor (#tid-vap). x, y: centro de la base."""
    return (f'<svg id="{tid}" class="taza" viewBox="0 0 100 110" width="{90 * escala:.0f}" style="position:absolute;left:{x - 45 * escala:.0f}px;top:{y - 99 * escala:.0f}px;overflow:visible">'
            f'<g id="{tid}-vap" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".55">'
            f'<path d="M36 30 C28 20 44 14 36 2"/><path d="M54 32 C46 20 62 14 54 0"/></g>'
            f'<ellipse cx="46" cy="104" rx="38" ry="6" fill="#000" opacity=".22"/>'
            f'<path d="M76 54 C98 54 98 84 74 84" stroke="{color}" stroke-width="9" fill="none"/>'
            f'<path d="M12 40 L80 40 L74 96 C73 102 68 104 62 104 L30 104 C24 104 19 102 18 96 Z" fill="{color}"/>'
            f'<path d="M20 48 L28 96" stroke="#fff" stroke-width="5" opacity=".28" stroke-linecap="round"/>'
            f'<ellipse cx="46" cy="40" rx="34" ry="7" fill="#5b3424"/><ellipse cx="46" cy="40" rx="34" ry="7" fill="none" stroke="{color}" stroke-width="3"/></svg>')


def reloj(rid, cx, cy, r):
    """Reloj de pared; manecillas #rid-h y #rid-m (rotan alrededor del centro del SVG)."""
    tics = "".join(f'<rect x="{-3 if k % 3 == 0 else -1.6}" y="{-r + 14}" width="{6 if k % 3 == 0 else 3.2}" height="{18 if k % 3 == 0 else 10}" rx="2" fill="#3a2a35" transform="rotate({k * 30})"/>' for k in range(12))
    return (f'<svg id="{rid}" viewBox="{-r - 20} {-r - 20} {2 * r + 40} {2 * r + 40}" width="{2 * r + 40}" style="position:absolute;left:{cx - r - 20}px;top:{cy - r - 20}px;overflow:visible">'
            f'<circle cx="8" cy="14" r="{r + 6}" fill="#000" opacity=".18"/>'
            f'<circle r="{r + 8}" fill="{C["terracota"]}"/><circle r="{r + 8}" fill="none" stroke="#b44c2e" stroke-width="3"/>'
            f'<circle r="{r - 4}" fill="#fff6e6"/><circle r="{r - 4}" fill="none" stroke="#000" stroke-opacity=".08" stroke-width="8"/>'
            f'{tics}<text y="{r * 0.42}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{r * 0.15:.0f}" fill="#c9b9a6" letter-spacing="2">CASA</text>'
            f'<g id="{rid}-h"><rect x="-6" y="{-r * 0.5}" width="12" height="{r * 0.58}" rx="6" fill="#2a1f33"/></g>'
            f'<g id="{rid}-m"><rect x="-4" y="{-r * 0.78}" width="8" height="{r * 0.86}" rx="4" fill="#2a1f33"/></g>'
            f'<circle r="9" fill="{C["terracota"]}"/><circle r="4" fill="#fff6e6"/></svg>')


def cuarto(rid, valentina_html="", sobre_escritorio="", tapas=True, dia=0.0, valx=540, valy=530, valw=500, dy=120):
    """Cuarto ilustrado en capas: #rid-c0 fondo (pared, ventana, reloj, repisa) · #rid-c1 Valentina · #rid-c2 escritorio
    (lámpara, laptop de espaldas, tazas) · #rid-c3 primer plano (hojas). Versión de día encima con opacidad `dia`
    (#rid-dia, #rid-cdia, #rid-sol, #rid-rayos). La luz de la lámpara: #rid-lamp; brillo de la pantalla: #rid-scrglow."""
    est = "".join(f'<circle cx="{150 + (k * 73) % 320}" cy="{340 + (k * 47) % 200}" r="{1.4 + (k % 3) * 0.7}" fill="#fff" opacity="{0.4 + (k % 4) * 0.15}"/>' for k in range(18))
    edif = ""
    xs = [130, 168, 196, 240, 270, 318, 350, 398, 430, 462]
    hs = [90, 140, 70, 160, 110, 80, 150, 100, 130, 75]
    for k, (x, h) in enumerate(zip(xs, hs)):
        w = (xs[k + 1] - x) if k + 1 < len(xs) else 30
        edif += f'<rect x="{x}" y="{740 - h}" width="{w - 3}" height="{h}" fill="#2b2652"/>'
        for j in range(int(h // 26)):
            for i in range(int((w - 6) // 14)):
                if (k * 7 + j * 3 + i * 5) % 4 == 0:
                    edif += f'<rect x="{x + 5 + i * 14}" y="{740 - h + 10 + j * 26}" width="6" height="9" fill="#ffcf7a" opacity=".85"/>'
    edif_d = "".join(f'<rect x="{x}" y="{740 - h}" width="{((xs[k + 1] - x) if k + 1 < len(xs) else 30) - 3}" height="{h}" fill="#e7b9a6" opacity=".8"/>' for k, (x, h) in enumerate(zip(xs, hs)))
    libros = ""
    bx = 628
    for k, (w, h, col) in enumerate([(26, 92, "#2f8f8a"), (20, 80, "#e0663f"), (30, 100, "#f2b544"), (18, 74, "#7d5ba6"), (24, 88, "#fff1d8"), (28, 96, "#c94f3c")]):
        libros += f'<rect x="{bx}" y="{648 - h}" width="{w}" height="{h}" rx="3" fill="{col}"/><rect x="{bx + 4}" y="{648 - h + 12}" width="{w - 8}" height="5" fill="#000" opacity=".15"/>'
        bx += w + 3
    libros += f'<rect x="{bx + 6}" y="{648 - 70}" width="22" height="94" rx="3" fill="#3d7059" transform="rotate(14 {bx + 17} 648)"/>'
    fondo = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs>
 <linearGradient id="{rid}-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#352a52"/><stop offset=".55" stop-color="#46375f"/><stop offset="1" stop-color="#3a2d50"/></linearGradient>
 <linearGradient id="{rid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#191840"/><stop offset="1" stop-color="#3d3a78"/></linearGradient>
 <radialGradient id="{rid}-lampg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffc072" stop-opacity=".55"/><stop offset=".5" stop-color="#ffb35c" stop-opacity=".18"/><stop offset="1" stop-color="#ffb35c" stop-opacity="0"/></radialGradient>
 <radialGradient id="{rid}-moong" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff2c8" stop-opacity=".45"/><stop offset="1" stop-color="#fff2c8" stop-opacity="0"/></radialGradient>
 <pattern id="{rid}-rayas" width="54" height="54" patternUnits="userSpaceOnUse"><rect width="27" height="54" fill="#fff" opacity=".035"/></pattern>
</defs>
<rect width="1080" height="1920" fill="url(#{rid}-wall)"/>
<rect width="1080" height="1920" fill="url(#{rid}-rayas)"/>
<rect x="0" y="930" width="1080" height="14" fill="#000" opacity=".12"/>
<rect x="110" y="292" width="390" height="470" rx="20" fill="#6b4a3a"/>
<rect x="130" y="312" width="350" height="430" rx="8" fill="url(#{rid}-sky)"/>
{est}
<circle cx="392" cy="402" r="90" fill="url(#{rid}-moong)"/>
<circle cx="392" cy="402" r="34" fill="#fbe9b7"/><circle cx="380" cy="394" r="7" fill="#e9d29a"/><circle cx="402" cy="414" r="5" fill="#e9d29a"/>
{edif}
<rect x="300" y="312" width="10" height="430" fill="#6b4a3a"/><rect x="130" y="518" width="350" height="10" fill="#6b4a3a"/>
<rect x="130" y="312" width="350" height="430" rx="8" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="6"/>
<rect x="92" y="752" width="426" height="24" rx="8" fill="#82594a"/><rect x="92" y="752" width="426" height="7" rx="3" fill="#a07563"/>
<path d="M70 268 C120 262 150 266 172 272 C160 420 150 600 156 800 C126 808 96 806 70 800 Z" fill="#c8613f"/>
<path d="M98 280 C96 440 96 620 104 796 M132 276 C128 440 126 620 132 800" stroke="#a84a2e" stroke-width="7" fill="none" opacity=".7"/>
<path d="M540 268 C490 262 460 266 438 272 C450 420 460 600 454 800 C484 808 514 806 540 800 Z" fill="#c8613f"/>
<path d="M512 280 C514 440 514 620 506 796 M478 276 C482 440 484 620 478 800" stroke="#a84a2e" stroke-width="7" fill="none" opacity=".7"/>
<rect x="56" y="256" width="500" height="16" rx="8" fill="#5a3a2c"/>
<g transform="translate(176 662)"><path d="M0 0 h64 l-8 92 h-48 z" fill="#d9653b"/><rect x="-4" y="-6" width="72" height="12" rx="4" fill="#b44c2e"/>
<path d="M32 -4 C10 -40 -12 -50 -24 -44 C-8 -30 6 -18 24 -6Z M32 -4 C40 -50 60 -70 76 -66 C64 -44 52 -26 38 -6Z M30 -6 C24 -60 30 -86 40 -96 C48 -70 44 -40 36 -6Z" fill="#3d7059"/></g>
<rect x="600" y="648" width="410" height="18" rx="5" fill="#82594a"/><rect x="600" y="648" width="410" height="6" rx="3" fill="#a07563"/>
{libros}
<g transform="translate(880 588)"><path d="M0 0 h70 l-8 60 h-54 z" fill="#fff1d8"/><path d="M8 8 h54" stroke="#e0663f" stroke-width="5"/>
<path d="M14 0 C0 30 -10 70 -6 110 M30 0 C26 40 30 80 22 130 M54 0 C64 34 70 60 66 96" stroke="#3d7059" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M-6 110 c-8 -6 -10 -16 -4 -22 c8 6 8 14 4 22Z M22 130 c-9 -5 -12 -15 -6 -21 c8 5 9 13 6 21Z M66 96 c8 -6 10 -16 4 -22 c-8 6 -8 14 -4 22Z M2 56 c-9 -4 -13 -13 -8 -20 c9 4 10 12 8 20Z" fill="#4f8a6c"/>
<path d="M10 0 C-10 -24 -4 -40 8 -46 C14 -30 20 -16 22 0Z M40 0 C44 -30 60 -40 72 -38 C66 -22 56 -10 48 0Z" fill="#3d7059"/></g>
<ellipse id="{rid}-lamp" cx="260" cy="900" rx="420" ry="380" fill="url(#{rid}-lampg)"/>
</svg>'''
    # versión de día (encima, opacidad animable)
    rayos = "".join(f'<path d="M{150 + k * 90} 300 L{560 + k * 190} 1500 L{640 + k * 190} 1500 L{200 + k * 90} 300Z" fill="#fff4cf" opacity="{0.10 + (k % 2) * 0.05}"/>' for k in range(4))
    nubes = ('<g fill="#fff" opacity=".85"><ellipse cx="200" cy="380" rx="50" ry="16"/><ellipse cx="232" cy="370" rx="34" ry="18"/>'
             '<ellipse cx="410" cy="450" rx="44" ry="13"/><ellipse cx="436" cy="442" rx="26" ry="14"/></g>')
    fdia = f'''<div id="{rid}-dia" style="position:absolute;inset:0;opacity:{dia}"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs>
 <linearGradient id="{rid}-walld" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f9e3cc"/><stop offset=".6" stop-color="#f5d3b4"/><stop offset="1" stop-color="#eec4a2"/></linearGradient>
 <linearGradient id="{rid}-skyd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6d8f0"/><stop offset=".75" stop-color="#ffe6bf"/><stop offset="1" stop-color="#ffd09a"/></linearGradient>
 <radialGradient id="{rid}-solg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3c4" stop-opacity=".9"/><stop offset="1" stop-color="#ffe39a" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1080" height="1920" fill="url(#{rid}-walld)"/>
<rect x="0" y="930" width="1080" height="14" fill="#8a5236" opacity=".12"/>
<rect x="110" y="292" width="390" height="470" rx="20" fill="#9a6b52"/>
<rect x="130" y="312" width="350" height="430" rx="8" fill="url(#{rid}-skyd)"/>
<g id="{rid}-sol"><circle cx="240" cy="560" r="110" fill="url(#{rid}-solg)"/><circle cx="240" cy="560" r="40" fill="#ffd66b"/></g>
{nubes}{edif_d}
<rect x="300" y="312" width="10" height="430" fill="#9a6b52"/><rect x="130" y="518" width="350" height="10" fill="#9a6b52"/>
<rect x="92" y="752" width="426" height="24" rx="8" fill="#b88a72"/>
<path d="M70 268 C120 262 150 266 172 272 C160 420 150 600 156 800 C126 808 96 806 70 800 Z" fill="#e88a5e"/>
<path d="M540 268 C490 262 460 266 438 272 C450 420 460 600 454 800 C484 808 514 806 540 800 Z" fill="#e88a5e"/>
<rect x="56" y="256" width="500" height="16" rx="8" fill="#8a5a44"/>
<g transform="translate(176 662)"><path d="M0 0 h64 l-8 92 h-48 z" fill="#e0663f"/><rect x="-4" y="-6" width="72" height="12" rx="4" fill="#c4553a"/>
<path d="M32 -4 C10 -40 -12 -50 -24 -44 C-8 -30 6 -18 24 -6Z M32 -4 C40 -50 60 -70 76 -66 C64 -44 52 -26 38 -6Z M30 -6 C24 -60 30 -86 40 -96 C48 -70 44 -40 36 -6Z" fill="#4f9a76"/></g>
<rect x="600" y="648" width="410" height="18" rx="5" fill="#b88a72"/>
{libros}
<g transform="translate(880 588)"><path d="M0 0 h70 l-8 60 h-54 z" fill="#fff6e8"/><path d="M8 8 h54" stroke="#e0663f" stroke-width="5"/>
<path d="M14 0 C0 30 -10 70 -6 110 M30 0 C26 40 30 80 22 130 M54 0 C64 34 70 60 66 96" stroke="#4f9a76" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M10 0 C-10 -24 -4 -40 8 -46 C14 -30 20 -16 22 0Z M40 0 C44 -30 60 -40 72 -38 C66 -22 56 -10 48 0Z" fill="#4f9a76"/></g>
<g id="{rid}-rayos">{rayos}</g>
</svg></div>'''
    reloj_html = reloj(f"{rid}-rel", 772, 420, 112)
    # escritorio
    esc = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs>
 <linearGradient id="{rid}-desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5236"/><stop offset="1" stop-color="#55301f"/></linearGradient>
 <linearGradient id="{rid}-lid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3e6ec"/><stop offset="1" stop-color="#b7bcc7"/></linearGradient>
 <radialGradient id="{rid}-pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd08a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd08a" stop-opacity="0"/></radialGradient>
 <radialGradient id="{rid}-sg" cx=".5" cy="1" r=".75"><stop offset="0" stop-color="#cfe2ff" stop-opacity=".2"/><stop offset="1" stop-color="#cfe2ff" stop-opacity="0"/></radialGradient>
</defs>
<g transform="translate(0 {dy})"><ellipse id="{rid}-scrglow" cx="540" cy="760" rx="460" ry="300" fill="url(#{rid}-sg)"/>
<rect x="0" y="1048" width="1080" height="872" fill="url(#{rid}-desk)"/>
<path d="M0 1010 L1080 1010 L1080 1052 L0 1052 Z" fill="{C["madera"]}"/>
<rect x="0" y="1010" width="1080" height="7" fill="#d39466"/>
<rect x="0" y="1052" width="1080" height="10" fill="#000" opacity=".18"/>
<path d="M60 1180 H1020 M60 1500 H1020" stroke="#000" stroke-opacity=".12" stroke-width="4"/>
<rect x="470" y="1300" width="140" height="18" rx="9" fill="#3c2016" opacity=".55"/>
<ellipse id="{rid}-pool2" cx="250" cy="1030" rx="230" ry="40" fill="url(#{rid}-pool)"/>
<g id="{rid}-lampara">
 <ellipse cx="180" cy="1018" rx="74" ry="14" fill="#000" opacity=".2"/>
 <path d="M120 1016 Q180 990 240 1016 Z" fill="#2f8f8a"/><rect x="118" y="1006" width="124" height="12" rx="6" fill="#2a7c78"/>
 <path d="M180 1004 L150 880 L244 806" stroke="#2a7c78" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <circle cx="150" cy="880" r="11" fill="#2f8f8a"/>
 <path d="M206 760 L300 740 L330 850 L236 870 Z" fill="#2f8f8a" transform="rotate(-8 268 805)"/>
 <ellipse cx="290" cy="862" rx="52" ry="14" fill="#fff1c9" transform="rotate(-20 290 862)"/>
</g>
{'' if not tapas else f"""<g id="{rid}-laptop">
 <path d="M318 1010 L762 1010 L776 1024 L304 1024 Z" fill="#9aa0ac"/>
 <rect x="332" y="790" width="416" height="226" rx="16" fill="url(#{rid}-lid)"/>
 <rect x="332" y="790" width="416" height="226" rx="16" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
 <circle cx="540" cy="900" r="16" fill="#fff" opacity=".45"/>
 <g transform="translate(398 850) rotate(-12)"><path d="M0 -20 L6 -6 L21 -6 L9 3 L13 18 L0 9 L-13 18 L-9 3 L-21 -6 L-6 -6Z" fill="{C['mostaza']}"/></g>
 <g transform="translate(676 950) rotate(8)"><rect x="-34" y="-16" width="68" height="32" rx="16" fill="{C['terracota']}"/><text y="7" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="18" fill="#fff6e8">hola</text></g>
</g>"""}
{sobre_escritorio}
</g></svg>'''
    hojas = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<g fill="#2c4f42"><path d="M-80 1920 C-40 1700 60 1560 210 1500 C170 1660 90 1800 40 1920Z"/><path d="M-40 1920 C40 1760 160 1680 300 1680 C220 1780 140 1860 110 1920Z" fill="#355f4f"/></g>
<g fill="#2c4f42"><path d="M1160 1920 C1120 1720 1030 1600 900 1560 C930 1720 1000 1830 1040 1920Z"/><path d="M1120 1920 C1060 1800 960 1740 840 1750 C910 1830 980 1880 1000 1920Z" fill="#355f4f"/></g>
</svg>'''
    return f'''<div class="mundo" id="{rid}">
 <div class="capa" id="{rid}-c0" data-p="0.55">{fondo}{fdia}{reloj_html}</div>
 <div class="capa" id="{rid}-c1" data-p="0.8"><div id="{rid}-val" style="position:absolute;left:{valx - valw / 2:.0f}px;top:{valy}px;width:{valw}px">{valentina_html}</div></div>
 <div class="capa" id="{rid}-c2" data-p="1">{esc}</div>
 <div class="capa" id="{rid}-c3" data-p="1.35">{hojas}</div>
 <div id="{rid}-noche" style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 45%, rgba(20,14,40,0) 55%, rgba(20,14,40,.45) 100%);pointer-events:none"></div>
</div>'''


# ================================================================ laptop de frente (pantalla con apps reales)
def laptop_frente(lid, pantalla_html, lw=960, lh=540, fondo_noche=True, extra="", cuaderno=True):
    """Laptop de frente que llena el ancho: pantalla en x 40–1040, y 290–852 (1000x562 px). Dentro, una 'pantalla lógica'
    de lw×lh (#lid-scr, escalada) con su cámara (#lid-cam) para hacer zoom. Teclado y escritorio abajo."""
    k = 1000 / lw
    wall = ("linear-gradient(180deg,#2e2547 0%,#3e3058 60%,#33284a 100%)" if fondo_noche
            else "linear-gradient(180deg,#f8e2ca 0%,#f3cfae 100%)")
    teclas = ""
    for fila in range(4):
        y = 892 + fila * 26
        x0 = 120 + fila * 8
        n = 14 - (fila == 3) * 0
        for i in range(n):
            w = (840 - fila * 16) / n
            teclas += f'<rect x="{x0 + i * w + 3:.1f}" y="{y}" width="{w - 6:.1f}" height="20" rx="4" fill="#2a2a30"/>'
    return f'''<div class="lapf" id="{lid}">
 <div style="position:absolute;inset:0;background:{wall}"></div>
 <div id="{lid}-amb" style="position:absolute;left:-200px;top:120px;width:1480px;height:1000px;background:radial-gradient(closest-side, rgba(170,200,255,{.32 if fondo_noche else .18}), rgba(170,200,255,0));"></div>
 <svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
  <defs><linearGradient id="{lid}-dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5236"/><stop offset="1" stop-color="#4f2c1d"/></linearGradient>
  <linearGradient id="{lid}-deck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d5d9e0"/><stop offset="1" stop-color="#aeb3be"/></linearGradient></defs>
  <rect x="0" y="1000" width="1080" height="920" fill="url(#{lid}-dk)"/>
  <rect x="0" y="1000" width="1080" height="8" fill="#c7895c" opacity=".7"/>
  <path d="M60 868 L1020 868 L1078 1012 L2 1012 Z" fill="url(#{lid}-deck)"/>
  <path d="M2 1012 L1078 1012 L1074 1024 L6 1024 Z" fill="#8f95a1"/>
  {teclas}
  <rect x="400" y="1000" width="280" height="6" rx="3" fill="#000" opacity=".1"/>
  {CUADERNO if cuaderno else ""}
  <rect x="22" y="262" width="1036" height="612" rx="26" fill="#17161c"/>
  <rect x="22" y="262" width="1036" height="612" rx="26" fill="none" stroke="#3a3942" stroke-width="3"/>
  <circle cx="540" cy="276" r="4" fill="#33323a"/>
  <rect x="22" y="854" width="1036" height="20" rx="6" fill="#26252c"/>
  {extra}
 </svg>
 <div class="pscr" id="{lid}-p" style="position:absolute;left:40px;top:290px;width:1000px;height:562px;overflow:hidden;border-radius:6px;background:#000">
  <div class="lcam" id="{lid}-cam" style="position:absolute;left:0;top:0;width:1000px;height:562px;transform-origin:0 0">
   <div class="lscr" id="{lid}-scr" style="position:absolute;left:0;top:0;width:{lw}px;height:{lh}px;transform:scale({k:.5f});transform-origin:0 0;overflow:hidden;font-family:var(--ui);color:#1d1d1f">{pantalla_html}</div>
  </div>
  <div style="position:absolute;inset:0;background:linear-gradient(125deg, rgba(255,255,255,.07) 0%, rgba(255,255,255,0) 38%);pointer-events:none"></div>
 </div>
</div>'''


CUADERNO = ('<g transform="translate(700 1150) rotate(6)"><ellipse cx="6" cy="92" rx="150" ry="16" fill="#000" opacity=".18"/>'
            '<rect x="-140" y="-82" width="280" height="168" rx="10" fill="#e9dcc7"/><rect x="-134" y="-86" width="134" height="168" rx="8" fill="#fff8ee"/>'
            '<rect x="0" y="-86" width="134" height="168" rx="8" fill="#fffaf2"/><rect x="-3" y="-86" width="6" height="168" fill="#e0d2bb"/>'
            + "".join(f'<rect x="-118" y="{-60 + k * 22}" width="{96 - (k % 3) * 18}" height="5" rx="2.5" fill="#b9c9d9"/><rect x="16" y="{-60 + k * 22}" width="{100 - (k % 2) * 30}" height="5" rx="2.5" fill="#b9c9d9"/>' for k in range(6))
            + '<path d="M24 50 C40 30 60 66 80 42 C92 30 104 50 112 40" stroke="#e0663f" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<g transform="translate(-40 34) rotate(-28)"><rect x="-90" y="-7" width="170" height="14" rx="7" fill="#f2b544"/><rect x="58" y="-7" width="22" height="14" fill="#e6e1d6"/>'
            '<path d="M80 -7 L102 0 L80 7Z" fill="#f1d3a8"/><path d="M95 -2 L102 0 L95 2Z" fill="#2a1f33"/><rect x="-90" y="-7" width="14" height="14" rx="4" fill="#e0663f"/></g></g>')

FONDO_MAC = ('<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 20% 10%, #f6c9a0 0%, #e9967a 38%, #8d5a8a 75%, #4a3a6e 100%)"></div>'
             '<div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 80% 90%, rgba(255,220,170,.5), rgba(255,220,170,0))"></div>')


def barra_mac(app="Finder", menus=("Archivo", "Edición", "Visualización", "Ventana", "Ayuda"), hora="3:07", fecha="mar 10 nov", oscuro=False):
    """Barra de menús de macOS en la pantalla lógica (24 px)."""
    col = "#f4f4f6" if oscuro else "#1d1d1f"
    bg = "rgba(28,26,36,.55)" if oscuro else "rgba(246,240,236,.62)"
    ms = "".join(f'<span>{m}</span>' for m in menus)
    return (f'<div style="position:absolute;left:0;right:0;top:0;height:24px;display:flex;align-items:center;gap:18px;padding:0 14px;'
            f'background:{bg};backdrop-filter:blur(20px);font:500 13px var(--ui);color:{col};z-index:40">'
            f'<span style="display:flex">{APPLE.replace("#1d1d1f", col)}</span><b style="font-weight:700">{app}</b>{ms}'
            f'<span style="margin-left:auto;display:flex;gap:14px;align-items:center">{WIFI.replace("#1d1d1f", col)}{BATT.replace("#1d1d1f", col)}'
            f'<span>{fecha}  {hora}</span></span></div>')


# ================================================================ subtítulos
def trozos(palabras, max_chars=19, max_pal=4):
    """Agrupa palabras en trozos cortos (cortes en la puntuación)."""
    out, cur = [], []
    for p in palabras:
        txt = " ".join(x["w"] for x in cur + [p])
        if cur and (len(txt) > max_chars or len(cur) >= max_pal):
            out.append(cur); cur = []
        cur.append(p)
        if p["w"][-1] in ",.?!…»":
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def subtitulos(esc, max_chars=19):
    """HTML de los subtítulos de la escena y su JSON (tiempos locales). Abajo en y 1400, dentro de x 72–900."""
    ts = trozos(esc.palabras(), max_chars)
    datos, html_ = [], ""
    for k, tr in enumerate(ts):
        t_in = max(0, tr[0]["t0"] - 0.08)
        sig = ts[k + 1][0]["t0"] - 0.08 if k + 1 < len(ts) else esc.dur
        t_out = min(sig, tr[-1]["t1"] + 0.45, esc.dur)
        spans = "".join(f'<span class="sw" id="sb{k}-{j}">{H.escape(p["w"])}</span> ' for j, p in enumerate(tr))
        html_ += f'<div class="sbt" id="sb{k}"><div class="sbp">{spans.strip()}</div></div>'
        datos.append(dict(i=t_in, o=t_out, w=[[p["t0"], p["t1"]] for p in tr], pegado=sig - t_out < 0.02))
    return f'<div class="subs">{html_}</div>', datos


CSS_COMUN = """
html, body { background: #2a2140; }
.mundo, .lapf { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.capa { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 540px 800px; }
.subs { position: absolute; left: 72px; top: 1150px; width: 828px; height: 250px; z-index: 200; pointer-events: none; }
.sbt { position: absolute; left: 0; right: 0; bottom: 0; display: flex; justify-content: center; opacity: 0; }
.sbp { max-width: 800px; padding: 12px 26px 16px; border-radius: 28px; background: rgba(255, 248, 236, .95);
  box-shadow: 0 10px 30px rgba(20, 10, 30, .28), 0 0 0 2px rgba(42, 31, 51, .06);
  font: 800 58px/1.16 Jakarta, sans-serif; color: #2a1f33; text-align: center; letter-spacing: -.01em; }
.sw { display: inline-block; padding: 0 8px; margin: 0 -4px; border-radius: 14px; }
.txt { font-family: Jakarta, sans-serif; }
"""

CSS_EDITOR = """
.ed { position:absolute; left:0; right:0; top:24px; bottom:0; background:#1d1c22; font-family:var(--ui); color:#d8d6de; overflow:hidden; }
.ed-tb { height:30px; display:flex; align-items:center; padding:0 12px; background:#28272e; border-bottom:1px solid #34333b; position:relative; }
.ed-tt { position:absolute; left:0; right:0; text-align:center; font-size:12.5px; font-weight:600; color:#bdbbc4; }
.ed-exp { margin-left:auto; position:relative; font-size:11.5px; font-weight:600; background:#4f8cff; color:#fff; padding:4px 12px; border-radius:6px; }
.ed-prev { position:absolute; left:10px; top:40px; width:600px; height:338px; overflow:hidden; background:#000; border-radius:4px; box-shadow:0 0 0 1px #34333b; }
.ed-insp { position:absolute; left:620px; top:40px; right:10px; height:338px; background:#24232a; border-radius:6px; padding:8px 12px; font-size:12px; }
.ed-h { font-size:10.5px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:#8d8b96; margin:10px 0 6px; }
.ed-row { display:flex; align-items:center; gap:8px; height:28px; border-bottom:1px solid #2e2d35; }
.ed-row > span { flex:1; color:#bdbbc4; }
.ed-row b { font-weight:600; color:#fff; background:#1b1a20; padding:3px 8px; border-radius:5px; min-width:58px; text-align:right; position:relative; }
.ed-row b .h { display:none; }
.kf { width:10px; height:10px; transform:rotate(45deg); border:1.5px solid #8d8b96; display:inline-block; margin:0 4px; }
.kf.on { background:#f2b544; border-color:#f2b544; }
.tg { width:30px; min-width:30px !important; height:16px; border-radius:8px; background:#3d3c45 !important; padding:0 !important; }
.tg i { position:absolute; left:2px; top:2px; width:12px; height:12px; border-radius:50%; background:#d8d6de; }
.ed-tl { position:absolute; left:0; right:0; top:386px; bottom:0; background:#18171c; border-top:1px solid #34333b; }
.ed-tools { height:24px; display:flex; align-items:center; gap:6px; padding:0 10px; font-size:11px; }
.tool { width:24px; height:18px; display:grid; place-items:center; border-radius:4px; }
.tool.on { background:#3a3946; }
.tc { margin-left:14px; font-family:var(--mono); color:#f2b544; font-size:11.5px; }
.tc2 { margin-left:auto; color:#8d8b96; }
.ed-ruler { position:relative; height:14px; border-bottom:1px solid #2c2b33; font-size:9px; color:#6f6d78; }
.ed-ruler span { position:absolute; top:1px; }
.ed-kfrow { position:relative; height:14px; }
.kd { position:absolute; top:2px; width:9px; height:9px; margin-left:-4.5px; transform:rotate(45deg); background:#f2b544; opacity:0; }
.ed-tracks { position:relative; height:76px; }
.seg { position:absolute; top:0; height:76px; display:flex; flex-direction:column; gap:3px; }
.sv { height:34px; border-radius:4px; position:relative; overflow:hidden; box-shadow:inset 0 0 0 1px rgba(255,255,255,.18);
  background-image:linear-gradient(90deg, rgba(255,255,255,.10) 1px, transparent 1px) !important; background-size:44px 100% !important; }
.sv span { position:absolute; left:6px; top:4px; font-size:10px; font-weight:600; color:#fff; white-space:nowrap; }
.sa { height:36px; border-radius:4px; background:#233a3a; display:flex; align-items:center; gap:1px; padding:0 3px; overflow:hidden; box-shadow:inset 0 0 0 1px rgba(255,255,255,.08); }
.sa i { width:3px; flex:none; background:#5fd0c4; border-radius:1px; }
#ed-A .sa { background:#2c2848; } #ed-A .sa i { background:#a99bf2; }
#ed-C .sa { background:#3f2b22; } #ed-C .sa i { background:#f0a37c; }
.ed-ph { position:absolute; top:24px; bottom:0; left:0; width:2px; background:#ff4d4d; }
.ed-ph i { position:absolute; left:-5px; top:0; width:12px; height:10px; background:#ff4d4d; clip-path:polygon(0 0,100% 0,50% 100%); }
.estatico .tw .c { display:inline !important; }
.estatico .wf-ph { display:none; }
.mos { display:grid; grid-template-columns:repeat(13, 1fr); width:100%; height:100%; }
.mos i { display:block; }
#rc { transform-origin:0 0; }
"""

PRELUDIO = r"""
// ---------- ayudas de la historia (tiempos locales) ----------
function Escena(fn, op = {}) {
  Motor.iniciar("escena", (M) => { fn(M); H_.init(M); H_.subs(M, SUBS); }, Object.assign({ sonido: false }, op));
}
const H_ = {
  // punto local (en px sin escalar) de un elemento dentro de un contenedor escalado
  LP(sel, cont, ax = 0.5, ay = 0.5) {
    const c = document.querySelector(cont), e = document.querySelector(sel);
    if (!c || !e) throw new Error("LP: falta " + (c ? sel : cont));
    const rc = c.getBoundingClientRect(), re = e.getBoundingClientRect(), k = rc.width / c.offsetWidth;
    return { x: (re.left - rc.left + re.width * ax) / k, y: (re.top - rc.top + re.height * ay) / k };
  },
  respira(M, id, dur) {
    const n = Math.max(1, Math.floor(dur / 1.7));
    M.tl.fromTo(`#${id}-torso`, { scaleY: 1 }, { scaleY: 1.014, transformOrigin: "50% 100%", duration: 1.7, ease: "sine.inOut", yoyo: true, repeat: n }, 0);
    M.tl.fromTo(`#${id}-cab`, { rotation: -1.2, y: 0 }, { rotation: 1.4, y: 2.5, svgOrigin: "200 300", duration: 2.3, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 2.3)) }, 0);
  },
  init(M) {   // párpados: escala desde su borde de arriba, con el nivel inicial de cada personaje
    document.querySelectorAll(".lid").forEach((l) => M.tl.set(l, { scaleY: +l.dataset.l || 0, transformOrigin: "50% 0%" }, 0));
  },
  parpadea(M, id, t, queda = null) {
    const l = document.querySelector(`#${id}-par .lid`), q = queda ?? (+l.dataset.l || 0);
    M.tl.to(`#${id}-par .lid`, { scaleY: 1, transformOrigin: "50% 0%", duration: 0.07, ease: "power1.in" }, t);
    M.tl.to(`#${id}-par .lid`, { scaleY: q, transformOrigin: "50% 0%", duration: 0.09, ease: "power1.out" }, t + 0.1);
  },
  parpadeos(M, id, t0, t1, extra = []) {
    for (let t = t0, k = 0; t < t1; k++, t += 2.4 + 1.3 * Math.abs(Math.sin(k * 1.9 + 0.7))) H_.parpadea(M, id, t);
    extra.forEach((t) => H_.parpadea(M, id, t));
  },
  boca(M, id, nombre, t) {
    ["sonrisa", "feliz", "neutra", "cansada", "abierta", "o", "bostezo"].forEach((b) => M.tl.set(`#${id}-m-${b}`, { opacity: b === nombre ? 1 : 0 }, t));
  },
  // habla: alterna bocas con ritmo determinista entre t0 y t1 y termina en `queda`
  habla(M, id, t0, t1, queda = "sonrisa") {
    const seq = ["abierta", "neutra", "o", "abierta", "sonrisa", "abierta", "o", "neutra"];
    let t = t0, k = 0;
    while (t < t1 - 0.06) { H_.boca(M, id, seq[k % seq.length], t); t += 0.09 + 0.07 * Math.abs(Math.sin(k * 2.3 + 1.1)); k++; }
    H_.boca(M, id, queda, t1);
  },
  // cámara del cuarto: cada capa se mueve según su factor de parallax (data-p)
  camCuarto(M, rid, t, d, { s = 1, x = 0, y = 0 } = {}, ease = "power2.inOut") {
    document.querySelectorAll(`#${rid} .capa`).forEach((c) => {
      const p = +c.dataset.p;
      M.tl.to(c, { scale: 1 + (s - 1) * p, x: x * p, y: y * p, duration: d, ease }, t);
    });
  },
  setCuarto(M, rid, { s = 1, x = 0, y = 0 } = {}) {
    document.querySelectorAll(`#${rid} .capa`).forEach((c) => {
      const p = +c.dataset.p;
      M.tl.set(c, { scale: 1 + (s - 1) * p, x: x * p, y: y * p }, 0);
    });
  },
  // zoom dentro de la pantalla de la laptop: punto (fx, fy) en px lógicos de la pantalla, escala s
  zoomPantalla(M, lid, t, d, s, fx, fy, ease = "power2.inOut") {
    const scr = document.getElementById(`${lid}-scr`), k = 1000 / scr.offsetWidth;
    let x = 500 - fx * k * s, y = 281 - fy * k * s;
    x = Math.min(0, Math.max(1000 - 1000 * s, x)); y = Math.min(0, Math.max(562 - 562 * s, y));
    M.tl.to(`#${lid}-cam`, { scale: s, x, y, duration: d, ease }, t);
  },
  reloj(M, rid, t, d, deHoras, aHoras, ease = "power2.inOut") {   // horas decimales (3.0 = 3:00)
    M.tl.fromTo(`#${rid}-h`, { rotation: deHoras * 30 }, { rotation: aHoras * 30, svgOrigin: "0 0", duration: d, ease, immediateRender: false }, t);
    M.tl.fromTo(`#${rid}-m`, { rotation: deHoras * 360 }, { rotation: aHoras * 360, svgOrigin: "0 0", duration: d, ease, immediateRender: false }, t);
  },
  relojFijo(M, rid, horas) {
    M.tl.set(`#${rid}-h`, { rotation: horas * 30, svgOrigin: "0 0" }, 0);
    M.tl.set(`#${rid}-m`, { rotation: horas * 360, svgOrigin: "0 0" }, 0);
  },
  vapor(M, tid, dur) {
    M.tl.fromTo(`#${tid}-vap path`, { y: 4, opacity: 0.2 }, { y: -8, opacity: 0.7, duration: 1.4, stagger: 0.5, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 1.4)) }, 0);
  },
  // subtítulos: el trozo entra al decirse su primera palabra; la palabra actual se resalta
  subs(M, datos) {
    datos.forEach((d, k) => {
      const el = `#sb${k}`;
      M.tl.fromTo(el, { opacity: 0, y: 16, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "power3.out", immediateRender: false }, d.i);
      if (d.pegado) M.tl.set(el, { opacity: 0 }, d.o);
      else M.tl.to(el, { opacity: 0, duration: 0.14, ease: "power1.in" }, d.o - 0.14);
      d.w.forEach(([a, b], j) => {
        const w = `#sb${k}-${j}`;
        const fin = j + 1 < d.w.length ? d.w[j + 1][0] : d.o;
        M.tl.set(w, { backgroundColor: "#e0663f", color: "#fff8ee" }, Math.max(d.i, a - 0.02));
        if (j + 1 < d.w.length) M.tl.set(w, { backgroundColor: "rgba(224,102,63,0)", color: "#2a1f33" }, fin - 0.02);
      });
    });
  },
};
"""


def generar(esc, cuerpo, js, css="", beats=None, subs=True, max_chars=19):
    """Escribe <proyecto>/<nombre>.html y escenas/<nombre>.sfx.json."""
    sub_html, sub_datos = subtitulos(esc, max_chars) if subs else ("", [])
    pre = (PRELUDIO + f"\nconst B = {json.dumps(beats or {})};\nconst SUBS = {json.dumps(sub_datos)};\nconst DUR = {esc.dur};\n")
    js_full = pre + js
    html_ = f'<section id="s" class="clip scene" data-start="0" data-duration="{esc.dur}" data-track-index="0">{cuerpo}{sub_html}</section>'
    doc = pagina("escena", esc.dur, html_, js_full, CSS_COMUN + css, ANCHO, ALTO)
    open(os.path.join(PROY, esc.nombre + ".html"), "w", encoding="utf-8").write(doc)
    json.dump(dict(t0=esc.t0, dur=esc.dur, sfx=esc.sfx), open(os.path.join(AQUI, esc.nombre + ".sfx.json"), "w"), indent=1)
    print(f"{esc.nombre}.html listo ({esc.dur} s · global {esc.t0:.2f}–{esc.t1:.2f})")


if __name__ == "__main__":
    for k, v in PLAN.items():
        print(k, v, round(v[1] - v[0], 2))
    print("TOTAL", TOTAL)
