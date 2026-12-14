# Personajes y objetos ilustrados de «El profe Arturo» (SVG). Personas inventadas, solo ilustradas.
# Personaje: viewBox 0 0 400 470 · ojos en y 202 (x 164 / 236) · cuello en y ~310 · ids comunes:
#   #v-todo #v-torso #v-cabp > #v-cab · #v-cejaL/R · #v-par .lid (párpados) · #v-cerr (ojos cerrados) · #v-m-<boca>
#   #v-sudor (gota) · #v-glow (luz de pantalla en la cara) · #v-brazo (mano que señala, si brazo=True) · #v-cel (celular en la mano)
BOCAS = ["sonrisa", "feliz", "neutra", "preocupada", "abierta", "o", "dientes", "risa"]

TINTA = "#3b2a22"

# ---------------------------------------------------------------- configuraciones
CFG = {
    "arturo": dict(piel="#c68a5e", piel_hi="#dba47b", piel_sh="#a86e46", mejilla="#e0866a", boca_y=280, ceja="#d9d2c6", ceja2="#b9b0a2",
                   ojo="#2b1b14", gafas="#5a3a24"),
    "panadera": dict(piel="#dda27b", piel_hi="#efbd97", piel_sh="#bf835c", mejilla="#ef8f7a", boca_y=262, ceja="#3a2218", ceja2="#3a2218",
                     ojo="#2b1712", gafas=None),
    "ferretero": dict(piel="#a96c45", piel_hi="#c4865b", piel_sh="#8a5433", mejilla="#c9714f", boca_y=276, ceja="#22160f", ceja2="#22160f",
                      ojo="#1e120c", gafas=None),
    "sofi": dict(piel="#d79a70", piel_hi="#ebb68e", piel_sh="#b87b52", mejilla="#f08f7c", boca_y=258, ceja="#2a1912", ceja2="#2a1912",
                 ojo="#22140e", gafas=None),
}


def _bocas(vid, c, boca):
    y = c["boca_y"]
    lab = "#7e3328"
    d = {
        "sonrisa": f'<path d="M182 {y - 4} Q200 {y + 10} 218 {y - 4}" stroke="{lab}" stroke-width="5.5" stroke-linecap="round" fill="none"/>',
        "feliz": f'<path d="M178 {y - 6} Q200 {y + 24} 222 {y - 6} Z" fill="{lab}"/><path d="M188 {y + 8} Q200 {y + 16} 212 {y + 8} Q200 {y + 3} 188 {y + 8}Z" fill="#e8786e"/>',
        "neutra": f'<path d="M188 {y} L212 {y}" stroke="{lab}" stroke-width="5.5" stroke-linecap="round"/>',
        "preocupada": f'<path d="M183 {y + 3} Q191 {y - 4} 200 {y + 1} Q209 {y + 6} 217 {y - 1}" stroke="{lab}" stroke-width="5" stroke-linecap="round" fill="none"/>',
        "abierta": f'<ellipse cx="200" cy="{y}" rx="12" ry="9" fill="{lab}"/><path d="M191 {y + 4} Q200 {y + 9} 209 {y + 4} Q200 {y + 1} 191 {y + 4}Z" fill="#e8786e"/>',
        "o": f'<ellipse cx="200" cy="{y + 1}" rx="7.5" ry="10" fill="{lab}"/>',
        "dientes": f'<path d="M180 {y - 6} H220 Q222 {y + 8} 210 {y + 9} H190 Q178 {y + 8} 180 {y - 6}Z" fill="#fff" stroke="{lab}" stroke-width="3.5" stroke-linejoin="round"/>'
                   f'<path d="M187 {y - 5} V{y + 8} M194 {y - 5} V{y + 9} M200 {y - 5} V{y + 9} M206 {y - 5} V{y + 9} M213 {y - 5} V{y + 8} M180 {y + 1} H220" stroke="{lab}" stroke-width="1.6" opacity=".55"/>',
        "risa": f'<path d="M174 {y - 8} Q200 {y + 30} 226 {y - 8} Z" fill="{lab}"/><path d="M178 {y - 7} H222 L219 {y - 1} H181Z" fill="#fff"/><path d="M188 {y + 12} Q200 {y + 20} 212 {y + 12} Q200 {y + 6} 188 {y + 12}Z" fill="#e8786e"/>',
    }
    return "".join(f'<g id="{vid}-m-{k}" style="opacity:{1 if k == boca else 0}">{v}</g>' for k, v in d.items())


def _ojos(vid, c, ojos, grande=False, pestanas=False):
    oy = 202
    rx, ry = (9, 11.5) if grande else (7.5, 9.5)
    lids_op = {"abiertos": 0, "cansados": 0.5, "cerrados": 0, "entrecerrados": 0.32}[ojos]
    ab = 0 if ojos == "cerrados" else 1
    pest = ""
    if pestanas:
        pest = (f'<path d="M154 {oy - 6} Q164 {oy - 16} 175 {oy - 8} M155 {oy - 6} L148 {oy - 11} M225 {oy - 8} Q236 {oy - 16} 246 {oy - 6} M245 {oy - 6} L252 {oy - 11}" '
                f'stroke="{c["ojo"]}" stroke-width="3.5" stroke-linecap="round" fill="none"/>')
    return (f'<g id="{vid}-ojos" style="opacity:{ab}">'
            f'<ellipse cx="164" cy="{oy}" rx="{rx}" ry="{ry}" fill="{c["ojo"]}"/><ellipse cx="236" cy="{oy}" rx="{rx}" ry="{ry}" fill="{c["ojo"]}"/>'
            f'<circle cx="167" cy="{oy - 4}" r="2.8" fill="#fff"/><circle cx="239" cy="{oy - 4}" r="2.8" fill="#fff"/>{pest}</g>'
            f'<g id="{vid}-par" fill="{c["piel"]}" style="opacity:{1 if ab else 0}">'
            f'<ellipse class="lid" cx="164" cy="{oy - 1}" rx="{rx + 5}" ry="{ry + 5}" data-l="{lids_op}"/>'
            f'<ellipse class="lid" cx="236" cy="{oy - 1}" rx="{rx + 5}" ry="{ry + 5}" data-l="{lids_op}"/></g>'
            f'<g id="{vid}-cerr" style="opacity:{0 if ab else 1}" stroke="{c["ojo"]}" stroke-width="4.5" fill="none" stroke-linecap="round">'
            f'<path d="M153 {oy + 2} Q164 {oy + 11} 175 {oy + 2}"/><path d="M225 {oy + 2} Q236 {oy + 11} 247 {oy + 2}"/></g>')


def _gafas(vid, color):
    oy = 202
    return (f'<g id="{vid}-gafas" fill="rgba(255,255,255,.12)" stroke="{color}" stroke-width="3.6" stroke-linejoin="round">'
            f'<rect x="134" y="{oy - 20}" width="58" height="40" rx="15"/><rect x="208" y="{oy - 20}" width="58" height="40" rx="15"/>'
            f'<path d="M192 {oy - 4} Q200 {oy - 10} 208 {oy - 4}" fill="none"/>'
            f'<path d="M134 {oy - 8} L110 {oy - 12}" fill="none"/><path d="M266 {oy - 8} L290 {oy - 12}" fill="none"/>'
            f'<path d="M142 {oy - 13} Q150 {oy - 17} 158 {oy - 16}" stroke="#fff" stroke-width="2.6" opacity=".6" fill="none" stroke-linecap="round"/>'
            f'<path d="M216 {oy - 13} Q224 {oy - 17} 232 {oy - 16}" stroke="#fff" stroke-width="2.6" opacity=".6" fill="none" stroke-linecap="round"/></g>')


def _cejas(vid, c, grosor=10):
    return (f'<g id="{vid}-cejaL"><path d="M145 172 Q163 158 184 166" stroke="{c["ceja2"]}" stroke-width="{grosor + 2}" stroke-linecap="round" fill="none"/>'
            f'<path d="M147 170 Q163 158 182 165" stroke="{c["ceja"]}" stroke-width="{grosor - 3}" stroke-linecap="round" fill="none"/></g>'
            f'<g id="{vid}-cejaR"><path d="M216 166 Q237 158 255 172" stroke="{c["ceja2"]}" stroke-width="{grosor + 2}" stroke-linecap="round" fill="none"/>'
            f'<path d="M218 165 Q237 158 253 170" stroke="{c["ceja"]}" stroke-width="{grosor - 3}" stroke-linecap="round" fill="none"/></g>')


def _mano_cel(vid, c, caso="#e8613c", pantalla=False):
    """Mano (abajo a la derecha del personaje, a la altura del pecho) sosteniendo un celular; se ve la espalda del celular."""
    return (f'<g id="{vid}-cel">'
            f'<path d="M262 470 C266 430 274 404 290 388 L322 398 C314 420 310 444 312 470Z" fill="{c["piel"]}"/>'
            f'<g transform="translate(272 300) rotate(-8)">'
            f'<rect x="0" y="0" width="70" height="140" rx="13" fill="{caso}"/><rect x="0" y="0" width="70" height="140" rx="13" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="2"/>'
            f'<rect x="7" y="7" width="30" height="30" rx="9" fill="#000" opacity=".22"/>'
            f'<circle cx="16" cy="16" r="5.5" fill="#1c1c22"/><circle cx="28" cy="28" r="5.5" fill="#1c1c22"/><circle cx="16" cy="16" r="2" fill="#4a5a70"/><circle cx="28" cy="28" r="2" fill="#4a5a70"/>'
            f'<rect x="-2.5" y="30" width="2.5" height="18" rx="1" fill="{caso}"/>'
            f'<path d="M4 6 Q20 2 40 4" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
            f'<path d="M282 404 C280 386 290 376 302 380 L330 392 C344 398 344 414 332 420 L298 428 C288 428 282 418 282 404Z" fill="{c["piel"]}"/>'
            f'<path d="M296 394 L330 400 M294 406 L330 410 M298 418 L326 420" stroke="{c["piel_sh"]}" stroke-width="2.6" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M270 352 C262 362 264 376 276 380 L290 372 Z" fill="{c["piel"]}"/></g>')


def _brazo(vid, c, manga="#f5eedd"):
    """Antebrazo que entra desde abajo y mano que señala con el índice. Gira alrededor del codo (330 560)."""
    sh = c["piel_sh"]
    return (f'<g id="{vid}-brazoT"><g transform="translate(330 560)"><g id="{vid}-brazo"><g transform="translate(-330 -560)">'
            f'<path d="M306 600 L298 372 Q318 358 340 370 L356 600Z" fill="{c["piel"]}"/>'
            f'<path d="M312 560 L306 400" stroke="{sh}" stroke-width="3" opacity=".35" fill="none"/>'
            f'<path d="M294 372 C290 346 298 330 318 328 C338 326 348 338 346 356 C344 374 332 382 316 382 C304 382 296 380 294 372Z" fill="{c["piel"]}"/>'
            f'<path d="M311 336 L311 280 C311 268 327 268 327 280 L327 336Z" fill="{c["piel"]}" stroke="{sh}" stroke-width="2.4"/>'
            f'<path d="M313 286 Q319 282 325 286" stroke="{sh}" stroke-width="2" fill="none" opacity=".7"/>'
            f'<path d="M298 352 C290 344 294 332 306 334 L318 344 Z" fill="{c["piel"]}" stroke="{sh}" stroke-width="2.2"/>'
            f'<path d="M326 346 Q336 344 342 350 M324 360 Q336 358 342 364" stroke="{sh}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".75"/>'
            f'</g></g></g></g>')


def persona(vid, quien="arturo", ancho=400, boca="sonrisa", ojos="abiertos", brazo=False, cel=False, estilo="", sudor=False, cel_caso="#e8613c"):
    c = CFG[quien]
    al = ancho * 470 / 400
    P, PH, PS = c["piel"], c["piel_hi"], c["piel_sh"]
    grad = (f'<radialGradient id="{vid}-skin" cx="45%" cy="38%" r="70%"><stop offset="0" stop-color="{PH}"/><stop offset=".62" stop-color="{P}"/>'
            f'<stop offset="1" stop-color="{PS}"/></radialGradient>')
    atras = pelo = extra = barba = bigote = ropa = ""
    cara = "M200 98 C260 98 290 142 290 200 C290 260 252 300 200 300 C148 300 110 260 110 200 C110 142 140 98 200 98Z"
    orejas = f'<ellipse cx="108" cy="212" rx="14" ry="21" fill="{PS}"/><ellipse cx="292" cy="212" rx="14" ry="21" fill="{PS}"/>' \
             f'<path d="M104 202 Q100 214 108 224" stroke="{P}" stroke-width="4" fill="none"/><path d="M296 202 Q300 214 292 224" stroke="{P}" stroke-width="4" fill="none"/>'
    grande = pest = False
    cejas_g = 10
    if quien == "arturo":
        cara = "M200 94 C264 94 296 140 296 200 C296 264 256 306 200 306 C144 306 104 264 104 200 C104 140 136 94 200 94Z"
        pelo = (f'<path d="M108 168 C96 182 96 212 106 232 C110 214 118 198 130 188 C124 180 116 174 108 168Z" fill="#e9e5dd"/>'
                f'<path d="M292 168 C304 182 304 212 294 232 C290 214 282 198 270 188 C276 180 284 174 292 168Z" fill="#e9e5dd"/>'
                f'<path d="M112 176 C104 190 104 206 108 220 M288 176 C296 190 296 206 292 220" stroke="#c9c2b6" stroke-width="3" fill="none"/>'
                f'<ellipse cx="166" cy="124" rx="26" ry="11" fill="#fff" opacity=".22" transform="rotate(-18 166 124)"/>'
                f'<path d="M160 136 Q200 124 240 136 M168 148 Q200 139 232 148" stroke="{PS}" stroke-width="3" fill="none" opacity=".45" stroke-linecap="round"/>')
        atras = f'<path d="M110 180 C102 230 112 270 140 292 L150 210 Z M290 180 C298 230 288 270 260 292 L250 210 Z" fill="#d8d2c6"/>'
        bigote = (f'<path d="M200 252 C188 245 168 247 158 264 C170 275 188 271 200 262 C212 271 230 275 242 264 C232 247 212 245 200 252Z" fill="#ece7de" stroke="#c4bbac" stroke-width="2.5"/>'
                  f'<path d="M172 260 L178 266 M184 256 L188 264 M216 256 L212 264 M228 260 L222 266" stroke="#c4bbac" stroke-width="2" stroke-linecap="round"/>')
        extra = (f'<path d="M130 210 L122 206 M131 217 L123 218 M270 210 L278 206 M269 217 L277 218" stroke="{PS}" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>'
                 f'<path d="M158 248 Q150 266 158 284 M242 248 Q250 266 242 284" stroke="{PS}" stroke-width="3" fill="none" opacity=".45" stroke-linecap="round"/>')
        ropa = (f'<path d="M172 286 L172 330 Q200 348 228 330 L228 286Z" fill="{PS}"/>'
                f'<path d="M30 470 C34 378 92 328 200 320 C308 328 366 378 370 470Z" fill="url(#{vid}-cam)"/>'
                f'<path d="M170 320 L200 372 L230 320Z" fill="{P}"/>'
                f'<path d="M154 318 L200 374 L178 312Z M246 318 L200 374 L222 312Z" fill="#fbf7ec" stroke="#d9cdb4" stroke-width="2.4" stroke-linejoin="round"/>'
                f'<path d="M118 384 V470 M136 378 V470 M264 378 V470 M282 384 V470" stroke="#dccfb3" stroke-width="3"/>'
                f'<rect x="246" y="402" width="52" height="46" rx="5" fill="none" stroke="#dccfb3" stroke-width="3"/>'
                f'<rect x="264" y="384" width="8" height="26" rx="3" fill="#2f6db0"/><rect x="265" y="384" width="2.4" height="20" fill="#c9ced6"/>'
                f'<circle cx="200" cy="398" r="4" fill="#d9cdb4"/><circle cx="200" cy="428" r="4" fill="#d9cdb4"/><circle cx="200" cy="458" r="4" fill="#d9cdb4"/>')
        grad += (f'<linearGradient id="{vid}-cam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f1e2"/><stop offset="1" stop-color="#e6dbc3"/></linearGradient>')
        cejas_g = 12
    elif quien == "panadera":
        cara = "M200 100 C256 100 286 144 286 200 C286 256 250 296 200 296 C150 296 114 256 114 200 C114 144 144 100 200 100Z"
        atras = (f'<path d="M112 190 C104 240 116 280 138 296 L146 200Z M288 190 C296 240 284 280 262 296 L254 200Z" fill="#3d2418"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#3d2418"/>' for x, y in [(112, 214), (116, 240), (124, 264), (288, 214), (284, 240), (276, 264)]))
        pelo = (f'<path d="M110 190 C100 108 150 72 200 72 C252 72 302 108 290 190 C276 150 244 126 200 126 C156 126 124 150 110 190Z" fill="#d8463b"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".9"/>' for x, y in [(150, 100), (186, 88), (222, 90), (256, 104), (130, 140), (170, 116), (236, 118), (272, 146), (204, 108)])
                + f'<path d="M282 132 C306 120 318 132 312 150 C304 144 294 142 286 148Z M286 146 C306 154 310 172 296 180 C292 170 288 160 280 154Z" fill="#c23a30"/>'
                f'<path d="M126 176 C130 160 146 146 162 140" stroke="#3d2418" stroke-width="9" fill="none" stroke-linecap="round"/>')
        extra = (f'<circle cx="108" cy="240" r="9" fill="none" stroke="#e7b440" stroke-width="3.5"/><circle cx="292" cy="240" r="9" fill="none" stroke="#e7b440" stroke-width="3.5"/>'
                 f'<ellipse cx="262" cy="250" rx="13" ry="7" fill="#fff" opacity=".55"/>')
        ropa = (f'<path d="M176 280 L176 324 Q200 340 224 324 L224 280Z" fill="{PS}"/>'
                f'<path d="M40 470 C44 382 98 332 200 324 C302 332 356 382 360 470Z" fill="#f2a93b"/>'
                f'<path d="M168 324 Q200 352 232 324" stroke="#d98f22" stroke-width="8" fill="none"/>'
                f'<path d="M136 470 L144 372 Q200 362 256 372 L264 470Z" fill="#fffaf1" stroke="#eadfcb" stroke-width="2.5"/>'
                f'<path d="M146 372 L166 330 M254 372 L234 330" stroke="#fffaf1" stroke-width="10" stroke-linecap="round"/>'
                f'<rect x="176" y="404" width="48" height="34" rx="5" fill="none" stroke="#eadfcb" stroke-width="2.5"/>'
                f'<circle cx="214" cy="430" r="5" fill="#f1e6d2"/><circle cx="168" cy="452" r="7" fill="#f1e6d2"/>')
        pest = True
        cejas_g = 8
    elif quien == "ferretero":
        cara = "M200 98 C264 98 294 142 294 202 C294 264 254 304 200 304 C146 304 106 264 106 202 C106 142 136 98 200 98Z"
        atras = f'<path d="M108 190 C104 220 108 240 116 252 L130 200Z M292 190 C296 220 292 240 284 252 L270 200Z" fill="#2a1c16"/>'
        pelo = (f'<path d="M110 176 C112 190 116 200 122 210 L130 176Z M290 176 C288 190 284 200 278 210 L270 176Z" fill="#9a948c"/>'
                f'<path d="M104 178 C98 106 150 78 200 78 C252 78 304 106 296 178Z" fill="#2f6aa3"/>'
                f'<path d="M150 92 Q200 80 250 92" stroke="#25578a" stroke-width="4" fill="none"/>'
                f'<rect x="178" y="112" width="44" height="30" rx="7" fill="#f2b544"/><path d="M188 132 L200 120 L212 132" stroke="#2f6aa3" stroke-width="4" fill="none" stroke-linejoin="round"/>'
                f'<path d="M96 172 Q200 144 304 172 Q312 190 294 192 Q200 170 106 192 Q88 190 96 172Z" fill="#25578a"/>'
                f'<g transform="translate(286 150) rotate(62)"><rect x="-4" y="-46" width="9" height="62" rx="2" fill="#f2c94c"/><path d="M-4 16 L0.5 28 L5 16Z" fill="#e8c9a0"/><rect x="-4" y="-46" width="9" height="8" fill="#e8613c"/></g>')
        barba = (f'<path d="M110 222 C114 282 156 314 200 314 C244 314 286 282 290 222 C280 262 248 290 200 290 C152 290 120 262 110 222Z" fill="#2f2019"/>'
                 f'<path d="M200 288 C188 288 176 284 168 280 C176 300 188 306 200 306 C212 306 224 300 232 280 C224 284 212 288 200 288Z" fill="#2f2019"/>')
        bigote = f'<path d="M200 254 C188 248 172 250 164 264 C176 270 190 266 200 260 C210 266 224 270 236 264 C228 250 212 248 200 254Z" fill="#2f2019"/>'
        ropa = (f'<path d="M172 290 L172 330 Q200 346 228 330 L228 290Z" fill="{PS}"/>'
                f'<path d="M30 470 C34 378 92 328 200 320 C308 328 366 378 370 470Z" fill="#4f7fb0"/>'
                f'<path d="M156 318 L200 360 L176 312Z M244 318 L200 360 L224 312Z" fill="#3f6d9c"/>'
                f'<path d="M200 360 V470" stroke="#3f6d9c" stroke-width="4"/>'
                f'<rect x="110" y="396" width="56" height="50" rx="5" fill="none" stroke="#3f6d9c" stroke-width="3.5"/><rect x="234" y="396" width="56" height="50" rx="5" fill="none" stroke="#3f6d9c" stroke-width="3.5"/>'
                f'<path d="M110 412 H166 M234 412 H290" stroke="#3f6d9c" stroke-width="3"/>'
                f'<rect x="246" y="380" width="7" height="24" rx="2" fill="#e8613c"/>')
        cejas_g = 11
    elif quien == "sofi":
        cara = "M200 104 C254 104 282 146 282 200 C282 254 248 292 200 292 C152 292 118 254 118 200 C118 146 146 104 200 104Z"
        atras = f'<path d="M108 200 C88 120 140 74 200 74 C262 74 314 120 292 200 C304 260 300 330 318 380 L250 380 L250 230 L150 230 L150 380 L82 380 C100 330 96 260 108 200Z" fill="#2b1a14"/>'
        pelo = (f'<path d="M116 196 C108 128 148 92 204 92 C258 92 292 128 286 192 C270 150 236 124 196 120 C178 146 146 168 116 196Z" fill="#2b1a14"/>'
                f'<path d="M156 108 C176 100 200 98 222 102" stroke="#4a3026" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>')
        extra = (f'<circle cx="116" cy="236" r="10" fill="none" stroke="#e7b440" stroke-width="3.5"/><circle cx="284" cy="236" r="10" fill="none" stroke="#e7b440" stroke-width="3.5"/>')
        ropa = (f'<path d="M178 276 L178 320 Q200 334 222 320 L222 276Z" fill="{PS}"/>'
                f'<path d="M40 470 C44 382 98 330 200 322 C302 330 356 382 360 470Z" fill="#3fb0a0"/>'
                f'<path d="M150 330 Q200 372 250 330" stroke="#33978a" stroke-width="16" fill="none" stroke-linecap="round"/>'
                f'<path d="M184 360 V420 M216 360 V420" stroke="#fff6e8" stroke-width="4" stroke-linecap="round"/><circle cx="184" cy="424" r="5" fill="#fff6e8"/><circle cx="216" cy="424" r="5" fill="#fff6e8"/>')
        grande = pest = True
        cejas_g = 8
    nariz = f'<path d="M200 208 C194 226 186 238 192 246 C198 252 208 250 214 244" stroke="{PS}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    if quien in ("panadera", "sofi"):
        nariz = f'<path d="M200 212 Q194 230 202 236" stroke="{PS}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    mej = f'<ellipse cx="146" cy="240" rx="17" ry="9" fill="{c["mejilla"]}" opacity=".38"/><ellipse cx="254" cy="240" rx="17" ry="9" fill="{c["mejilla"]}" opacity=".38"/>'
    gaf = _gafas(vid, c["gafas"]) if c["gafas"] else ""
    sud = (f'<path id="{vid}-sudor" d="M292 136 C298 148 302 156 302 162 A10 10 0 0 1 282 162 C282 156 286 148 292 136Z" fill="#c9ecff" stroke="#86bfe0" stroke-width="2" style="opacity:{1 if sudor else 0}"/>')
    glw = (f'<radialGradient id="{vid}-glw" cx="50%" cy="55%" r="55%"><stop offset="0" stop-color="#d7ecff" stop-opacity=".5"/><stop offset="1" stop-color="#d7ecff" stop-opacity="0"/></radialGradient>')
    ropa = ropa.replace(" 470Z", " 600Z").replace("V470", "V600").replace(" 470 ", " 600 ")
    brz = _brazo(vid, c) if brazo else ""
    celh = _mano_cel(vid, c, cel_caso) if cel else ""
    return f'''<svg id="{vid}" class="persona" viewBox="0 0 400 470" width="{ancho}" height="{al:.0f}" style="overflow:visible;{estilo}">
<defs>{grad}{glw}</defs>
<g id="{vid}-todo">
<g id="{vid}-torso">{ropa}</g>
<g id="{vid}-cabp"><g id="{vid}-cab">
 {atras}{orejas}
 <path d="{cara}" fill="url(#{vid}-skin)"/>
 {barba}{mej}{extra}{pelo}
 {_cejas(vid, c, cejas_g)}
 {_ojos(vid, c, ojos, grande, pest)}
 {nariz}{_bocas(vid, c, boca)}{bigote}{gaf}{sud}
 <ellipse id="{vid}-glow" cx="200" cy="215" rx="125" ry="115" fill="url(#{vid}-glw)" style="opacity:0;mix-blend-mode:screen"/>
</g></g>
{brz}{celh}
</g>
</svg>'''


# ================================================================ objetos (todos con sombra de contacto)
def sombra(cx, cy, rx, ry, op=0.28):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#3a1f10" opacity="{op}" filter="url(#blur6)"/>'


DEFS_COMUNES = ('<defs><filter id="blur6" x="-30%" y="-200%" width="160%" height="500%"><feGaussianBlur stdDeviation="6"/></filter>'
                '<filter id="blur3" x="-30%" y="-200%" width="160%" height="500%"><feGaussianBlur stdDeviation="3"/></filter>'
                '<linearGradient id="g-alu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9dde4"/><stop offset=".55" stop-color="#c2c8d1"/><stop offset="1" stop-color="#a9b0bb"/></linearGradient>'
                '<linearGradient id="g-alu2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                '<radialGradient id="g-scr" cx=".5" cy="1" r=".8"><stop offset="0" stop-color="#e3f1ff" stop-opacity=".55"/><stop offset="1" stop-color="#e3f1ff" stop-opacity="0"/></radialGradient>'
                '</defs>')


def laptop_espalda(lid, cx, base_y, w=372):
    """Laptop vista desde atrás (la tapa hacia la cámara), con bisagra, base y patas. cx: centro; base_y: donde apoya.
    #lid-tapa (se cierra con scaleY desde la bisagra), #lid-luz (brillo de pantalla por encima de la tapa)."""
    h = w * 0.66
    x0, x1 = cx - w / 2, cx + w / 2
    yb = base_y - 16          # borde inferior de la tapa (bisagra)
    yt = yb - h
    tapa = (f'M{x0 + 16} {yt} H{x1 - 16} Q{x1 - 3} {yt} {x1 - 2} {yt + 13} L{x1 + 3} {yb - 10} Q{x1 + 4} {yb} {x1 - 8} {yb} '
            f'H{x0 + 8} Q{x0 - 4} {yb} {x0 - 3} {yb - 10} L{x0 + 2} {yt + 13} Q{x0 + 3} {yt} {x0 + 16} {yt}Z')
    return (f'<g id="{lid}">'
            f'<ellipse id="{lid}-luz" cx="{cx}" cy="{yt + 10}" rx="{w * 0.75}" ry="{h * 0.55}" fill="url(#g-scr)"/>'
            f'{sombra(cx, base_y + 2, w * 0.56, 11, 0.32)}'
            f'<rect x="{x0 - 6}" y="{yb - 2}" width="{w + 12}" height="15" rx="5" fill="#a7acb5"/>'
            f'<rect x="{x0 - 6}" y="{yb + 9}" width="{w + 12}" height="4" rx="2" fill="#7f848d"/>'
            f'<rect x="{x0 + 14}" y="{yb + 12}" width="22" height="4" rx="2" fill="#2b2b30"/><rect x="{x1 - 36}" y="{yb + 12}" width="22" height="4" rx="2" fill="#2b2b30"/>'
            f'<g id="{lid}-tapa" style="transform-origin:{cx}px {yb}px">'
            f'<path d="{tapa}" fill="url(#g-alu)"/>'
            f'<path d="{tapa}" fill="url(#g-alu2)"/>'
            f'<path d="{tapa}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>'
            f'<path d="M{x0 + 18} {yt + 3} H{x1 - 18}" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity=".9"/>'
            f'<rect x="{x0 + 20}" y="{yb - 9}" width="{w - 40}" height="7" rx="3.5" fill="#5d626b"/>'
            f'<g transform="translate({cx + w * 0.26} {yt + h * 0.62}) rotate(-10)"><rect x="-38" y="-17" width="76" height="34" rx="17" fill="#2bb3a3"/>'
            f'<text y="7" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="17" fill="#fff8ee">1 + 1</text></g>'
            f'<g transform="translate({cx - w * 0.28} {yt + h * 0.32}) rotate(8)"><circle r="20" fill="#f7b538"/><path d="M-8 1 L-2 8 L10 -6" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
            f'</g></g>')


def taza(tid, x, y, color="#2bb3a3", escala=1.0):
    """Taza de peltre (café de olla) sobre la mesa, con vapor (#tid-vap). x, y: centro de la base."""
    s = escala
    return (f'<g id="{tid}" transform="translate({x} {y}) scale({s})">'
            f'{sombra(0, 2, 60, 8, 0.3)}'
            f'<g id="{tid}-vap" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5">'
            f'<path d="M-14 -92 C-24 -104 -6 -112 -16 -128"/><path d="M8 -94 C-2 -108 16 -116 6 -134"/></g>'
            f'<path d="M34 -62 C64 -62 64 -24 32 -24" stroke="{color}" stroke-width="10" fill="none"/>'
            f'<path d="M-42 -76 L42 -76 L36 -6 C35 0 30 2 24 2 L-24 2 C-30 2 -35 0 -36 -6 Z" fill="{color}"/>'
            f'<path d="M-42 -76 L42 -76 L41 -66 L-41 -66Z" fill="#fff" opacity=".85"/>'
            f'<path d="M-30 -58 L-26 -10" stroke="#fff" stroke-width="6" opacity=".25" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-76" rx="42" ry="8" fill="#4a2a18"/><ellipse cx="0" cy="-76" rx="42" ry="8" fill="none" stroke="#fff" stroke-width="3"/>'
            f'<circle cx="18" cy="-40" r="4" fill="#fff" opacity=".7"/><circle cx="-6" cy="-30" r="3" fill="#fff" opacity=".6"/></g>')


def frutero(fid, x, y, escala=1.0):
    """Frutero de barro con plátanos, mangos y limones. x, y: centro de la base."""
    return (f'<g id="{fid}" transform="translate({x} {y}) scale({escala})">'
            f'{sombra(0, 2, 130, 12, 0.3)}'
            f'<path d="M-40 -150 C-70 -190 -40 -230 -6 -214 C-30 -200 -36 -176 -20 -150Z" fill="#f2c230"/>'
            f'<path d="M-6 -152 C-24 -196 6 -236 40 -214 C12 -204 4 -180 14 -152Z" fill="#f7cf3d"/>'
            f'<path d="M-6 -214 C-2 -222 4 -224 8 -222" stroke="#6b4a1e" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="-78" cy="-120" r="36" fill="#f08a3c"/><path d="M-100 -136 C-90 -150 -70 -152 -60 -146" stroke="#fff" stroke-width="5" opacity=".35" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-74" cy="-124" rx="34" ry="30" fill="#e5533a" opacity=".45"/>'
            f'<circle cx="70" cy="-122" r="34" fill="#f7b538"/><ellipse cx="80" cy="-130" rx="22" ry="18" fill="#e5533a" opacity=".5"/>'
            f'<path d="M66 -156 C70 -168 80 -172 88 -170" stroke="#4e9a5b" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-16" cy="-108" r="22" fill="#7cc04e"/><circle cx="22" cy="-104" r="22" fill="#68b043"/>'
            f'<circle cx="-22" cy="-114" r="6" fill="#fff" opacity=".3"/>'
            f'<path d="M-130 -96 C-126 -30 -70 0 0 0 C70 0 126 -30 130 -96 Z" fill="#c8643a"/>'
            f'<path d="M-130 -96 C-126 -30 -70 0 0 0 C70 0 126 -30 130 -96 Z" fill="none" stroke="#a54d2a" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-96" rx="130" ry="16" fill="#d9774a"/><ellipse cx="0" cy="-96" rx="122" ry="11" fill="#7a3a1e" opacity=".35"/>'
            f'<path d="M-118 -66 Q0 -40 118 -66" stroke="#f6d29a" stroke-width="6" fill="none"/>'
            + "".join(f'<circle cx="{-96 + k * 24}" cy="{-50 + abs(k - 4) * 2.5}" r="5" fill="#f6d29a"/>' for k in range(9))
            + '</g>')


def calculadora(cid, x, y, escala=1.0):
    """Calculadora de escritorio vieja (de contador), acostada sobre la mesa (vista en perspectiva)."""
    teclas = "".join(f'<rect x="{-46 + i * 24}" y="{-30 + j * 11}" width="19" height="8" rx="2.5" fill="{"#e8613c" if (i == 3 and j == 3) else "#6d655c"}"/>'
                     for i in range(4) for j in range(4))
    return (f'<g id="{cid}" transform="translate({x} {y}) scale({escala})">{sombra(0, 4, 72, 9, 0.3)}'
            f'<path d="M-58 -78 H58 L66 0 H-66Z" fill="#e9dfcb"/><path d="M-66 0 H66 V8 H-66Z" fill="#c7bba3"/>'
            f'<path d="M-50 -72 H50 L52 -50 H-52Z" fill="#9fb59a"/><text x="44" y="-55" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="16" font-weight="600" fill="#2d3a2c">1.987</text>'
            f'<g transform="translate(0 2) scale(1 1)">{teclas}</g></g>')


def cuaderno(cid, x, y, escala=1.0, rot=-6):
    return (f'<g id="{cid}" transform="translate({x} {y}) rotate({rot}) scale({escala})">{sombra(0, 4, 110, 10, 0.25)}'
            f'<path d="M-104 -60 H104 L112 0 H-112Z" fill="#2f6db0"/><path d="M-98 -64 H98 L104 -4 H-104Z" fill="#fffaf0"/>'
            + "".join(f'<path d="M{-90 + k * 1} {-52 + k * 9} H{90 - k * 1}" stroke="#bcd0e3" stroke-width="2"/>' for k in range(6))
            + '<path d="M-2 -64 L-2 -4" stroke="#e1d6c3" stroke-width="3"/>'
            '<g transform="translate(30 -30) rotate(-14)"><rect x="-70" y="-5" width="130" height="10" rx="5" fill="#f2c94c"/><path d="M60 -5 L76 0 L60 5Z" fill="#e8c9a0"/><rect x="-70" y="-5" width="12" height="10" rx="3" fill="#e8613c"/></g></g>')


def planta(pid, x, y, escala=1.0):
    """Planta de hojas grandes (se mece: .hoja con data-o = pivote). x, y: base de los tallos."""
    hojas = ""
    specs = [(-70, -300, -38), (-20, -360, -10), (40, -330, 18), (90, -250, 42), (-110, -210, -60), (10, -230, 4), (70, -180, 30)]
    for k, (hx, hy, r) in enumerate(specs):
        col = ["#4e9a5b", "#3f8a4e", "#5aa866"][k % 3]
        hojas += (f'<g class="hoja" data-o="{x} {y}"><path d="M0 0 Q{hx * 0.4} {hy * 0.5} {hx} {hy}" stroke="#3a7a46" stroke-width="5" fill="none"/>'
                  f'<g transform="translate({hx} {hy}) rotate({r})"><path d="M0 0 C-46 -20 -50 -96 0 -132 C50 -96 46 -20 0 0Z" fill="{col}"/>'
                  f'<path d="M0 -6 L0 -120" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>'
                  f'<path d="M0 -40 L-22 -60 M0 -64 L22 -84 M0 -88 L-18 -104" stroke="#fff" stroke-opacity=".18" stroke-width="2.5"/></g></g>')
    return f'<g id="{pid}" transform="translate({x} {y}) scale({escala})">{hojas}</g>'


# ---------------------------------------------------------------- celular (proporciones reales ~ 71 x 147 mm)
def celular_frente(pid, w, pantalla_html, marco="#1d1d22", sombra_css="0 30px 60px rgba(40,20,5,.35)", lw=390):
    """Celular de frente: cuerpo redondeado, bisel fino, isla para la cámara, botones laterales. La pantalla es una
    'pantalla lógica' de lw x lw*2.07 px (#pid-scr) escalada al ancho útil."""
    h = w * 2.07
    bz = w * 0.04
    sw, sh = w - 2 * bz, h - 2 * bz
    k = sw / lw
    return (f'<div class="cel" id="{pid}" style="width:{w:.0f}px;height:{h:.0f}px;border-radius:{w * 0.15:.0f}px;background:{marco};box-shadow:{sombra_css}, inset 0 0 0 {max(2, w * 0.008):.1f}px #4a4a52;">'
            f'<i class="cel-bt" style="left:-{w * 0.012:.1f}px;top:{h * 0.2:.0f}px;height:{h * 0.05:.0f}px"></i>'
            f'<i class="cel-bt" style="left:-{w * 0.012:.1f}px;top:{h * 0.28:.0f}px;height:{h * 0.09:.0f}px"></i>'
            f'<i class="cel-bt" style="left:-{w * 0.012:.1f}px;top:{h * 0.39:.0f}px;height:{h * 0.09:.0f}px"></i>'
            f'<i class="cel-bt" style="right:-{w * 0.012:.1f}px;top:{h * 0.3:.0f}px;height:{h * 0.13:.0f}px"></i>'
            f'<div class="cel-scr" style="left:{bz:.1f}px;top:{bz:.1f}px;width:{sw:.1f}px;height:{sh:.1f}px;border-radius:{w * 0.115:.0f}px">'
            f'<div id="{pid}-scr" style="position:absolute;left:0;top:0;width:{lw}px;height:{lw * sh / sw:.0f}px;transform:scale({k:.5f});transform-origin:0 0;overflow:hidden">{pantalla_html}</div>'
            f'<i class="cel-isla" style="width:{sw * 0.3:.0f}px;height:{sw * 0.085:.0f}px;top:{sw * 0.03:.0f}px;margin-left:-{sw * 0.15:.0f}px"></i>'
            f'<i class="cel-brillo"></i></div></div>')


CSS_CEL = """
.cel { position: absolute; }
.cel-bt { position: absolute; width: 4px; border-radius: 2px; background: #2c2c32; }
.cel-scr { position: absolute; overflow: hidden; background: #000; }
.cel-isla { position: absolute; left: 50%; border-radius: 40px; background: #050507; z-index: 5; }
.cel-brillo { position: absolute; inset: 0; background: linear-gradient(120deg, rgba(255,255,255,.10) 0%, rgba(255,255,255,0) 35%); pointer-events: none; z-index: 6; }
"""


def celular_espalda_svg(x, y, w, color="#2bb3a3", rot=0):
    """Espalda del celular (módulo de cámaras arriba a la izquierda), para cuando la pantalla mira hacia el personaje."""
    h = w * 2.07
    r = w * 0.15
    m = w * 0.36
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>'
            f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#000" stroke-opacity=".2" stroke-width="{w * 0.02}"/>'
            f'<rect x="{-w / 2 + w * 0.025}" y="{-h + w * 0.025}" width="{w * 0.95}" height="{h - w * 0.05}" rx="{r * 0.9}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="{w * 0.012}"/>'
            f'<rect x="{-w / 2 + w * 0.08}" y="{-h + w * 0.08}" width="{m}" height="{m}" rx="{m * 0.28}" fill="#000" opacity=".18"/>'
            f'<circle cx="{-w / 2 + w * 0.08 + m * 0.3}" cy="{-h + w * 0.08 + m * 0.3}" r="{m * 0.2}" fill="#18181d"/>'
            f'<circle cx="{-w / 2 + w * 0.08 + m * 0.7}" cy="{-h + w * 0.08 + m * 0.7}" r="{m * 0.2}" fill="#18181d"/>'
            f'<circle cx="{-w / 2 + w * 0.08 + m * 0.3}" cy="{-h + w * 0.08 + m * 0.3}" r="{m * 0.09}" fill="#3d5574"/>'
            f'<circle cx="{-w / 2 + w * 0.08 + m * 0.7}" cy="{-h + w * 0.08 + m * 0.7}" r="{m * 0.09}" fill="#3d5574"/>'
            f'<circle cx="{-w / 2 + w * 0.08 + m * 0.72}" cy="{-h + w * 0.08 + m * 0.26}" r="{m * 0.07}" fill="#fff4c8"/>'
            f'<rect x="{w / 2 - 1}" y="{-h + h * 0.3}" width="{w * 0.025}" height="{h * 0.13}" rx="1" fill="{color}"/>'
            f'<path d="M{-w * 0.3} {-h + w * 0.04} Q0 {-h + w * 0.01} {w * 0.3} {-h + w * 0.04}" stroke="#fff" stroke-opacity=".3" stroke-width="{w * 0.03}" fill="none" stroke-linecap="round"/>'
            f'</g>')


def papel_picado(pid, y=150, n=9, x0=-20, x1=1100):
    """Guirnalda de papel picado (se mece: cada banderita es .band con pivote arriba)."""
    cols = ["#e8613c", "#2bb3a3", "#f7b538", "#d9468f", "#6fa8dc", "#8cc98a"]
    paso = (x1 - x0) / n
    out = f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y + 46} {x1} {y}" stroke="#7a5236" stroke-width="3" fill="none"/>'
    for k in range(n):
        cx = x0 + paso * (k + 0.5)
        t = (cx - x0) / (x1 - x0)
        cy = y + 46 * 4 * t * (1 - t) * 0.5 * 2 * 0.5 + 0
        cy = y + 2 * 46 * t * (1 - t)
        w = paso * 0.78
        col = cols[k % len(cols)]
        hoyos = (f'<circle cx="{-w * 0.22}" cy="38" r="6" fill="#f7d6a0"/><circle cx="{w * 0.22}" cy="38" r="6" fill="#f7d6a0"/>'
                 f'<path d="M0 22 l8 14 l-8 14 l-8 -14z" fill="#f7d6a0"/><rect x="{-w * 0.3}" y="64" width="{w * 0.6}" height="6" rx="3" fill="#f7d6a0"/>')
        out += (f'<g class="band" data-o="{cx:.0f} {cy:.0f}"><g transform="translate({cx:.0f} {cy:.0f})">'
                f'<path d="M{-w / 2} 0 H{w / 2} V78 ' + " ".join(f'L{w / 2 - (i + 0.5) * w / 6} {86 if i % 2 == 0 else 78}' for i in range(6)) + f' L{-w / 2} 78Z" fill="{col}"/>'
                f'{hoyos}</g></g>')
    return f'<g id="{pid}">{out}</g>'


# ================================================================ la sala de Arturo (todo en UNA capa .set)
PAL_HORA = {
    "tarde": dict(pared1="#f7d6a0", pared2="#efc07f", zocalo="#4fa99d", zocalo2="#3e9186", cielo1="#86ccec", cielo2="#ffe2ac",
                  sol="#fff1b8", luz=0.42, marco="#8a5a3c", madera1="#c0834f", madera2="#8f5732", casas=1.0, noche=0.0),
    "noche": dict(pared1="#d9a57a", pared2="#c48a63", zocalo="#3c8a80", zocalo2="#2f746b", cielo1="#1f2550", cielo2="#5a4a86",
                  sol="#ffd27a", luz=0.0, marco="#6e4630", madera1="#a86f43", madera2="#74452a", casas=0.55, noche=1.0),
}


def _vista_calle(rid, p, x, y, w, h):
    """Lo que se ve por la ventana: cielo, sol o luna, casas de colores del barrio, buganvilia y cables (grupo .lejos)."""
    noche = p["noche"]
    casas = ""
    cols = ["#ef8aa0", "#f6c453", "#6fa8dc", "#8cc98a", "#f19a5b", "#b79be0"]
    cx = x - 20
    for k, cw in enumerate([120, 90, 130, 100, 110, 120]):
        ch = 150 + (k * 37) % 60
        top = y + h - ch
        col = cols[k % len(cols)]
        casas += f'<rect x="{cx}" y="{top}" width="{cw - 4}" height="{ch + 20}" fill="{col}"/>'
        casas += f'<rect x="{cx - 4}" y="{top - 10}" width="{cw + 4}" height="12" fill="#fff" opacity=".55"/>'
        for j in range(2):
            ventana_on = "#ffd77a" if noche and (k + j) % 2 == 0 else "#2d4b66"
            casas += f'<rect x="{cx + 16 + j * (cw - 56)}" y="{top + 30}" width="26" height="36" rx="4" fill="{ventana_on}" opacity=".85"/>'
        if k % 2 == 0:
            casas += f'<rect x="{cx + cw / 2 - 18}" y="{top + ch - 66}" width="36" height="86" rx="18" fill="#7a4a2e"/>'
        cx += cw
    bug = "".join(f'<circle cx="{x + 30 + i * 22}" cy="{y + h - 150 + (i * 13) % 26}" r="{14 + (i % 3) * 4}" fill="{"#d9468f" if i % 3 else "#e866a6"}"/>' for i in range(8))
    bug += "".join(f'<circle cx="{x + 34 + i * 26}" cy="{y + h - 128 + (i * 7) % 18}" r="7" fill="#4e9a5b"/>' for i in range(6))
    astro = (f'<circle cx="{x + w * 0.66}" cy="{y + h * 0.42}" r="110" fill="url(#{rid}-solg)"/><circle cx="{x + w * 0.66}" cy="{y + h * 0.42}" r="38" fill="{p["sol"]}"/>'
             if not noche else
             f'<circle cx="{x + w * 0.7}" cy="{y + h * 0.25}" r="70" fill="url(#{rid}-solg)"/><circle cx="{x + w * 0.7}" cy="{y + h * 0.25}" r="26" fill="#fbecc0"/>'
             + "".join(f'<circle cx="{x + 30 + (k * 71) % (w - 40)}" cy="{y + 30 + (k * 43) % 200}" r="{1.5 + k % 2}" fill="#fff" opacity=".8"/>' for k in range(14)))
    nubes = ("" if noche else
             f'<g class="nube" fill="#fff" opacity=".9"><ellipse cx="{x + 90}" cy="{y + 80}" rx="56" ry="17"/><ellipse cx="{x + 122}" cy="{y + 68}" rx="34" ry="19"/>'
             f'<ellipse cx="{x + 250}" cy="{y + 150}" rx="44" ry="13"/><ellipse cx="{x + 274}" cy="{y + 141}" rx="26" ry="14"/></g>')
    cables = f'<path d="M{x - 20} {y + 210} Q{x + w / 2} {y + 250} {x + w + 20} {y + 200}" stroke="#3b2a22" stroke-width="2.5" fill="none" opacity=".6"/>' \
             f'<path d="M{x - 20} {y + 232} Q{x + w / 2} {y + 268} {x + w + 20} {y + 226}" stroke="#3b2a22" stroke-width="2" fill="none" opacity=".5"/>'
    farol = (f'<rect x="{x + w - 70}" y="{y + 190}" width="8" height="{h}" fill="#3b3a40"/><path d="M{x + w - 66} {y + 196} q30 -10 40 6" stroke="#3b3a40" stroke-width="6" fill="none"/>'
             f'<rect x="{x + w - 38}" y="{y + 198}" width="22" height="14" rx="4" fill="{"#ffe39a" if noche else "#d9d4c4"}"/>'
             + (f'<circle cx="{x + w - 27}" cy="{y + 214}" r="60" fill="url(#{rid}-solg)"/>' if noche else ""))
    return (f'<g class="lejos">'
            f'<rect x="{x - 40}" y="{y - 40}" width="{w + 80}" height="{h + 80}" fill="url(#{rid}-cielo)"/>{astro}{nubes}{cables}'
            f'<g opacity="{p["casas"]}">{casas}</g>{bug}{farol}</g>')


def sala(rid, persona_html, hora="tarde", laptop=True, sobre_mesa="", px=280, py=440, pw=520, base_lap=1188, frutero_on=True, celular_mesa=""):
    """Sala-comedor de Arturo: pared, ventana con el barrio, cuadros, planta, la mesa con mantel y, encima, laptop,
    frutero, taza, calculadora y cuaderno. TODO en #rid (una sola capa .set): la cámara mueve el conjunto.
    persona_html va detrás de la mesa en (px, py) con ancho pw."""
    p = PAL_HORA[hora]
    wx, wy, ww, wh = 92, 322, 340, 500     # vidrio de la ventana
    luz = p["luz"]
    rayos = "".join(f'<path d="M{wx + 40 + k * 80} {wy} L{wx + 420 + k * 160} 1350 L{wx + 470 + k * 160} 1350 L{wx + 80 + k * 80} {wy}Z" fill="#fff4cf" opacity="{0.045 + (k % 2) * 0.03}"/>' for k in range(4)) if luz else ""
    pared = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
{DEFS_COMUNES}
<defs>
 <linearGradient id="{rid}-pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["pared1"]}"/><stop offset="1" stop-color="{p["pared2"]}"/></linearGradient>
 <linearGradient id="{rid}-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["cielo1"]}"/><stop offset="1" stop-color="{p["cielo2"]}"/></linearGradient>
 <radialGradient id="{rid}-solg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6cf" stop-opacity=".9"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></radialGradient>
 <radialGradient id="{rid}-lamp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffc678" stop-opacity=".55"/><stop offset="1" stop-color="#ffc678" stop-opacity="0"/></radialGradient>
 <clipPath id="{rid}-vclip"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="6"/></clipPath>
</defs>
<rect width="1080" height="1920" fill="url(#{rid}-pared)"/>
<rect x="0" y="860" width="1080" height="260" fill="{p["zocalo"]}"/><rect x="0" y="852" width="1080" height="14" rx="4" fill="{p["zocalo2"]}"/>
{''.join(f'<path d="M{k * 90} 870 V1110" stroke="{p["zocalo2"]}" stroke-width="3" opacity=".5"/>' for k in range(1, 12))}
<polygon points="470,340 800,410 800,870 470,850" fill="#fff3c9" opacity="{luz * 0.8}"/>
<path d="M630 372 L630 860 M470 590 L800 640" stroke="{p["pared2"]}" stroke-width="12" opacity="{luz * 0.9}"/>
<g clip-path="url(#{rid}-vclip)">{_vista_calle(rid, p, wx, wy, ww, wh)}</g>
<rect x="{wx - 22}" y="{wy - 22}" width="{ww + 44}" height="{wh + 44}" rx="12" fill="none" stroke="{p["marco"]}" stroke-width="22"/>
<path d="M{wx + ww / 2} {wy} V{wy + wh} M{wx} {wy + wh * 0.46} H{wx + ww}" stroke="{p["marco"]}" stroke-width="12"/>
<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="5"/>
<path d="M{wx + 20} {wy + 30} L{wx + 70} {wy + 10} M{wx + 30} {wy + 70} L{wx + 120} {wy + 30}" stroke="#fff" stroke-width="5" opacity=".35" stroke-linecap="round"/>
<rect x="{wx - 40}" y="{wy + wh + 14}" width="{ww + 80}" height="24" rx="6" fill="{p["marco"]}"/><rect x="{wx - 40}" y="{wy + wh + 14}" width="{ww + 80}" height="7" rx="3" fill="#fff" opacity=".2"/>
<g>{''.join(f'<rect x="{6 if s == 0 else wx + ww + 42}" y="{wy - 20 + i * 44}" width="46" height="34" rx="4" fill="#2bb3a3" opacity=".95"/>' for s in (0, 1) for i in range(12))}
<rect x="2" y="{wy - 26}" width="54" height="{wh + 52}" rx="6" fill="none" stroke="#21877b" stroke-width="6"/>
<rect x="{wx + ww + 38}" y="{wy - 26}" width="54" height="{wh + 52}" rx="6" fill="none" stroke="#21877b" stroke-width="6"/></g>
<g transform="translate(640 386)">
 <rect x="-8" y="-8" width="176" height="210" rx="8" fill="#6e4630"/><rect x="6" y="6" width="148" height="182" rx="3" fill="#fbe8c8"/>
 <rect x="18" y="18" width="124" height="120" fill="#9ecbe0"/><circle cx="60" cy="80" r="20" fill="#c68a5e"/><path d="M30 138 C34 104 86 104 90 138Z" fill="#f5eedd"/>
 <circle cx="104" cy="88" r="16" fill="#dda27b"/><path d="M80 138 C84 112 124 112 128 138Z" fill="#e8613c"/><path d="M88 74 C96 60 116 62 120 80 C112 72 98 70 88 74Z" fill="#3d2418"/>
 <text x="80" y="170" text-anchor="middle" font-family="serif" font-style="italic" font-size="17" fill="#6e4630">1987</text>
</g>
<g transform="translate(850 420) rotate(2)">
 <rect x="-6" y="-6" width="172" height="128" rx="6" fill="#b08a3e"/><rect x="4" y="4" width="152" height="108" fill="#fffaf0"/>
 <text x="80" y="38" text-anchor="middle" font-family="serif" font-size="13" fill="#6e4630" letter-spacing="2">DIPLOMA</text>
 <text x="80" y="64" text-anchor="middle" font-family="serif" font-style="italic" font-size="17" fill="#3b2a22">Contador Público</text>
 <path d="M30 82 H130 M40 92 H120" stroke="#d6c7a8" stroke-width="2"/><circle cx="128" cy="96" r="10" fill="#e8613c" opacity=".85"/>
</g>
<path d="M720 380 L 812 370 M850 410 L896 360 L942 410" stroke="#6e4630" stroke-width="2" fill="none" opacity=".5"/>
{f'<ellipse cx="760" cy="520" rx="260" ry="260" fill="url(#{rid}-lamp)"/>' if p["noche"] else ""}
{planta(rid + "-planta", 985, 1090, 1.0)}
{papel_picado(rid + "-pp", 150, 9)}
</svg>'''
    lap = laptop_espalda(rid + "-lap", 540, base_lap, 344) if laptop else ""
    mesa = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs>
 <linearGradient id="{rid}-mesa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["madera1"]}"/><stop offset="1" stop-color="{p["madera2"]}"/></linearGradient>
 <linearGradient id="{rid}-mantel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaa543"/><stop offset="1" stop-color="#d48a2c"/></linearGradient>
 <pattern id="{rid}-pliegue" width="120" height="600" patternUnits="userSpaceOnUse"><rect width="120" height="600" fill="none"/><path d="M60 0 C54 200 66 400 60 600" stroke="#b8701f" stroke-width="10" opacity=".35" fill="none"/></pattern>
</defs>
<path d="M-20 1084 H1100 L1100 1262 H-20Z" fill="url(#{rid}-mesa)"/>
<path d="M-20 1084 H1100" stroke="#fff" stroke-opacity=".25" stroke-width="4"/>
<polygon points="300,1090 660,1090 760,1262 420,1262" fill="#fff4cf" opacity="{luz * 0.35}"/>
<rect x="-20" y="1258" width="1120" height="560" fill="url(#{rid}-mantel)"/>
<rect x="-20" y="1258" width="1120" height="560" fill="url(#{rid}-pliegue)"/>
<rect x="-20" y="1258" width="1120" height="16" fill="#b8701f" opacity=".5"/>
{''.join(f'<g transform="translate({k * 108 + 14} 1318)"><circle r="16" fill="#d9468f"/><circle r="7" fill="#f7d6a0"/><path d="M-34 0 C-26 -12 -20 -12 -16 0 C-20 12 -26 12 -34 0Z M16 0 C20 -12 26 -12 34 0 C26 12 20 12 16 0Z" fill="#2bb3a3"/></g>' for k in range(11))}
<path d="M-20 1350 H1100" stroke="#fff6e6" stroke-width="4" stroke-dasharray="10 8" opacity=".7"/>
<rect x="-20" y="1700" width="1120" height="26" fill="#2bb3a3"/><rect x="-20" y="1734" width="1120" height="14" fill="#d9468f"/><rect x="-20" y="1756" width="1120" height="20" fill="#fff6e6"/>
{''.join(f'<path d="M{k * 40 - 20} 1776 l20 30 l20 -30" fill="#d48a2c"/>' for k in range(29))}
<rect x="-20" y="1800" width="1120" height="140" fill="#b9573a"/>
{''.join(f'<rect x="{k * 120 - 40}" y="1806" width="116" height="116" fill="none" stroke="#f4d3b0" stroke-width="3" opacity=".6"/><circle cx="{k * 120 + 18}" cy="1864" r="30" fill="none" stroke="#f4d3b0" stroke-width="3" opacity=".5"/>' for k in range(11))}
<rect x="-20" y="1800" width="1120" height="40" fill="#3a1f10" opacity=".35"/>
{frutero(rid + "-fru", 196, 1214, 0.95) if frutero_on else ""}
{calculadora(rid + "-calc", 888, 1150, 0.95)}
{taza(rid + "-taza", 792, 1236, "#2bb3a3", 0.95)}
{celular_mesa}
{lap}
{sobre_mesa}
</svg>'''
    rayos_svg = f'<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;pointer-events:none;mix-blend-mode:screen">{rayos}</svg>' if rayos else ""
    viñeta = ("radial-gradient(120% 80% at 50% 40%, rgba(40,20,30,0) 50%, rgba(40,20,30,.45) 100%)" if p["noche"]
              else "radial-gradient(130% 90% at 50% 42%, rgba(120,60,20,0) 60%, rgba(120,60,20,.18) 100%)")
    return f'''<div class="mundo" id="{rid}-m"><div class="set" id="{rid}">
 <div class="capa">{pared}</div>
 <div class="capa"><div id="{rid}-per" style="position:absolute;left:{px}px;top:{py}px;width:{pw}px">{persona_html}</div></div>
 <div class="capa">{mesa}</div>
 {rayos_svg}
</div><div style="position:absolute;inset:0;background:{viñeta};pointer-events:none"></div></div>'''


# ================================================================ panes
def concha(x, y, s=1.0, col="#f5b9c4"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 C-30 -26 30 -26 30 0Z" fill="#e3a35e"/>'
            f'<path d="M-27 -2 C-27 -24 27 -24 27 -2Z" fill="{col}"/>'
            f'<path d="M-18 -18 L10 -4 M-4 -22 L22 -8 M-24 -8 L0 -20 M-10 -4 L18 -18" stroke="#000" stroke-opacity=".12" stroke-width="2.5"/></g>')


def baguette(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 -6 C-60 -18 60 -18 60 -6 C60 6 -60 6 -60 -6Z" fill="#d79a52"/>'
            f'<path d="M-40 -12 L-28 -2 M-14 -13 L-2 -2 M12 -13 L24 -2 M36 -12 L46 -3" stroke="#f3cf93" stroke-width="4" stroke-linecap="round"/></g>')


def hogaza(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-16" rx="34" ry="22" fill="#c98543"/>'
            f'<path d="M-16 -26 Q0 -34 16 -26" stroke="#f0c783" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="-8" cy="-26" rx="12" ry="5" fill="#fff" opacity=".15"/></g>')


def cachito(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 -4 C-30 -30 30 -30 34 -4 C22 -14 -22 -14 -34 -4Z" fill="#e0a052"/>'
            f'<path d="M-14 -22 L-10 -10 M0 -25 L0 -12 M14 -22 L10 -10" stroke="#b9772f" stroke-width="3" stroke-linecap="round"/></g>')


def canasta(x, y, w=150, contenido=""):
    return (f'<g transform="translate({x} {y})">{contenido}<path d="M{-w / 2} -26 H{w / 2} L{w / 2 - 12} 10 H{-w / 2 + 12}Z" fill="#b5803f"/>'
            + "".join(f'<path d="M{-w / 2 + 10 + k * 16} -24 L{-w / 2 + 14 + k * 16} 8" stroke="#8f5f2a" stroke-width="3"/>' for k in range(int(w / 16)))
            + f'<path d="M{-w / 2} -26 H{w / 2}" stroke="#d9a35e" stroke-width="6" stroke-linecap="round"/></g>')


def panaderia(rid, persona_html, sobre_mostrador="", px=290, py=470, pw=500):
    """Panadería del barrio (mostrador con vitrina). Todo en una capa .set."""
    tiles = "".join(f'<path d="M0 {y} H1080" stroke="#ead6b6" stroke-width="2"/>' for y in range(0, 1120, 64)) + \
            "".join(f'<path d="M{x} 0 V1120" stroke="#ead6b6" stroke-width="2"/>' for x in range(0, 1080, 64))
    talavera = "".join(f'<g transform="translate({x} 985)"><rect x="-30" y="-30" width="60" height="60" fill="#fdf8ee"/><circle r="17" fill="none" stroke="#2f6aa3" stroke-width="5"/>'
                       f'<path d="M0 -26 L0 26 M-26 0 L26 0" stroke="#2f6aa3" stroke-width="3"/><circle r="6" fill="#f7b538"/></g>' for x in range(30, 1110, 60))
    estante = lambda y: f'<rect x="60" y="{y}" width="960" height="18" rx="4" fill="#9c6a3e"/><rect x="60" y="{y + 18}" width="960" height="8" fill="#000" opacity=".12"/>'
    est1 = (canasta(150, 452, 170, baguette(-20, -28, 0.9, -12) + baguette(20, -30, 0.9, 10) + baguette(0, -22, 0.95, -2))
            + canasta(930, 452, 160, hogaza(-34, -14, 0.9) + hogaza(30, -16, 0.95) + hogaza(0, -26, 0.8))
            + "".join(concha(250 + k * 66, 452, 0.9, ["#f5b9c4", "#f7e1a8", "#8a5a3a"][k % 3]) for k in range(2))
            + "".join(concha(760 + k * 66, 452, 0.9, ["#8a5a3a", "#f5b9c4", "#f7e1a8"][k % 3]) for k in range(2)))
    est2 = ("".join(cachito(120 + k * 74, 652, 0.95) for k in range(3)) + "".join(cachito(770 + k * 74, 652, 0.95) for k in range(3)))
    fondo = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{DEFS_COMUNES}
<rect width="1080" height="1120" fill="#fbf1df"/>{tiles}
<rect x="0" y="950" width="1080" height="70" fill="#fdf8ee"/>{talavera}
<polygon points="1080,260 760,300 700,1100 1080,1100" fill="#fff5d6" opacity=".45"/>
<g transform="translate(540 270)"><rect x="-330" y="-62" width="660" height="124" rx="16" fill="#8a5a3c"/><rect x="-318" y="-50" width="636" height="100" rx="10" fill="#f6e3c3"/>
<text y="20" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" fill="#6b3d22">Panadería La Espiga</text>
<path d="M-300 -66 L-280 -120 M300 -66 L280 -120" stroke="#6b4a33" stroke-width="5"/></g>
{estante(470)}{est1}{estante(670)}{est2}
</svg>'''
    vitrina_panes = ("".join(concha(160 + k * 80, 1260, 1.1, ["#f5b9c4", "#f7e1a8", "#8a5a3a"][k % 3]) for k in range(10))
                     + "".join(cachito(170 + k * 92, 1380, 1.05) for k in range(9)))
    frente = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<rect x="-10" y="1110" width="1100" height="30" rx="6" fill="#a8703f"/><rect x="-10" y="1110" width="1100" height="8" rx="4" fill="#d29a62"/>
<rect x="20" y="1140" width="1040" height="290" fill="#e8f4f4" opacity=".55"/>
<rect x="20" y="1290" width="1040" height="8" fill="#c9a679"/><rect x="20" y="1410" width="1040" height="8" fill="#c9a679"/>
{vitrina_panes}
<rect x="20" y="1140" width="1040" height="290" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>
<polygon points="90,1144 190,1144 110,1430 30,1430" fill="#fff" opacity=".22"/><polygon points="240,1144 270,1144 190,1430 160,1430" fill="#fff" opacity=".22"/>
<rect x="-10" y="1430" width="1100" height="170" fill="#9c6a3e"/><rect x="-10" y="1430" width="1100" height="10" fill="#6b4224"/>
{''.join(f'<rect x="{x}" y="1462" width="200" height="110" rx="8" fill="none" stroke="#7d5230" stroke-width="5"/>' for x in (40, 300, 560, 820))}
<rect x="-10" y="1600" width="1100" height="330" fill="#d9b48a"/>
{''.join(f'<path d="M{x} 1600 L{x * 1.3 - 160} 1930" stroke="#c49b70" stroke-width="3"/>' for x in range(0, 1200, 120))}
<path d="M-10 1700 H1090 M-10 1820 H1090" stroke="#c49b70" stroke-width="3"/>
<rect x="-10" y="1600" width="1100" height="30" fill="#3a1f10" opacity=".25"/>
{sobre_mostrador}
</svg>'''
    return f'''<div class="mundo" id="{rid}-m"><div class="set" id="{rid}">
 <div class="capa">{fondo}</div>
 <div class="capa"><div id="{rid}-per" style="position:absolute;left:{px}px;top:{py}px;width:{pw}px">{persona_html}</div></div>
 <div class="capa">{frente}</div>
</div><div style="position:absolute;inset:0;background:radial-gradient(130% 90% at 50% 42%, rgba(120,60,20,0) 60%, rgba(120,60,20,.16) 100%);pointer-events:none"></div></div>'''


def ferreteria(rid, persona_html, sobre_mostrador="", px=290, py=470, pw=500):
    """Ferretería del barrio: tablero de herramientas, cajoncitos de tornillos y mostrador de madera. Una capa .set."""
    hoyos = "".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#8a6038"/>' for x in range(100, 990, 34) for y in range(400, 900, 34))
    herr = (
        '<g transform="translate(170 520) rotate(-20)"><rect x="-8" y="0" width="16" height="150" rx="6" fill="#c0392b"/><rect x="-40" y="-26" width="80" height="30" rx="6" fill="#5d6670"/></g>'
        '<g transform="translate(300 480)"><path d="M-12 0 h24 v130 a12 12 0 0 1 -24 0z" fill="#7f8a96"/><circle cy="-4" r="24" fill="none" stroke="#7f8a96" stroke-width="16"/><rect x="-10" y="-34" width="20" height="24" fill="#b98a5a"/></g>'
        '<g transform="translate(780 470) rotate(12)"><path d="M0 0 L150 0 L150 60 L30 60 Z" fill="#c9ced6"/><rect x="-50" y="-4" width="60" height="70" rx="14" fill="#e8613c"/>'
        + "".join(f'<path d="M{40 + k * 12} 60 l6 10 l6 -10" fill="#c9ced6"/>' for k in range(9)) + '</g>'
        '<g transform="translate(900 640) rotate(-30)"><rect x="-6" y="0" width="12" height="90" rx="3" fill="#a9b0bb"/><rect x="-14" y="-70" width="28" height="74" rx="8" fill="#f7b538"/></g>'
        '<g transform="translate(160 760)"><circle r="40" fill="#f7b538"/><circle r="16" fill="#5d4a2a"/><rect x="30" y="-8" width="40" height="16" fill="#e9e1c8"/></g>'
        '<g transform="translate(880 790) rotate(18)"><path d="M-8 0 C-20 40 -14 80 -24 120 M8 0 C20 40 14 80 24 120" stroke="#2bb3a3" stroke-width="16" stroke-linecap="round" fill="none"/><circle r="14" fill="#5d6670"/></g>')
    cajones = ""
    for i in range(3):
        for j in range(5):
            cajones += (f'<rect x="{x0}" y="{y0}" width="64" height="40" rx="4" fill="#3f6d9c"/>'.replace("{x0}", "")) if False else ""
    def cajonera(x, y):
        out = f'<rect x="{x - 8}" y="{y - 8}" width="{3 * 70 + 10}" height="{5 * 46 + 10}" rx="8" fill="#2f5f8f"/>'
        for i in range(3):
            for j in range(5):
                xx, yy = x + i * 70, y + j * 46
                out += (f'<rect x="{xx}" y="{yy}" width="64" height="40" rx="4" fill="#4f7fb0"/><rect x="{xx + 12}" y="{yy + 8}" width="40" height="12" rx="2" fill="#fff8ee"/>'
                        f'<rect x="{xx + 24}" y="{yy + 26}" width="16" height="6" rx="3" fill="#cfd8e3"/>')
        return out
    fondo = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{DEFS_COMUNES}
<rect width="1080" height="1120" fill="#ecd7b0"/><rect y="940" width="1080" height="180" fill="#8cc98a"/><rect y="934" width="1080" height="12" fill="#6fa86d"/>
<g transform="translate(540 270)"><rect x="-340" y="-60" width="680" height="120" rx="12" fill="#2f6aa3"/><rect x="-326" y="-46" width="652" height="92" rx="6" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>
<text y="20" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="54" fill="#fff8ee">Ferretería El Tornillo</text></g>
<rect x="80" y="380" width="920" height="540" rx="10" fill="#c79a66"/>{hoyos}{herr}
{cajonera(-150, 960)}{cajonera(990, 960)}
<polygon points="0,300 260,330 300,1100 0,1100" fill="#fff5d6" opacity=".35"/>
</svg>'''
    frente = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<rect x="-10" y="1110" width="1100" height="34" rx="6" fill="#8a5a36"/><rect x="-10" y="1110" width="1100" height="9" rx="4" fill="#b98250"/>
<rect x="-10" y="1144" width="1100" height="470" fill="#a8703f"/>
{''.join(f'<path d="M-10 {y} H1090" stroke="#8a5a36" stroke-width="4"/>' for y in range(1210, 1610, 66))}
{''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#6b4224"/>' for x in (40, 1040) for y in range(1180, 1600, 66))}
<rect x="-10" y="1610" width="1100" height="320" fill="#b9b3a8"/><rect x="-10" y="1610" width="1100" height="30" fill="#3a1f10" opacity=".25"/>
{''.join(f'<path d="M{x} 1610 L{x * 1.25 - 130} 1930" stroke="#a49d91" stroke-width="3"/>' for x in range(0, 1200, 150))}
{sobre_mostrador}
</svg>'''
    return f'''<div class="mundo" id="{rid}-m"><div class="set" id="{rid}">
 <div class="capa">{fondo}</div>
 <div class="capa"><div id="{rid}-per" style="position:absolute;left:{px}px;top:{py}px;width:{pw}px">{persona_html}</div></div>
 <div class="capa">{frente}</div>
</div><div style="position:absolute;inset:0;background:radial-gradient(130% 90% at 50% 42%, rgba(120,60,20,0) 60%, rgba(120,60,20,.16) 100%);pointer-events:none"></div></div>'''


def caja_tornillos(x, y):
    return (f'<g transform="translate({x} {y})">{sombra(0, 2, 90, 9, 0.3)}<path d="M-80 -60 H80 L86 0 H-86Z" fill="#c9ced6"/><path d="M-86 0 H86 V8 H-86Z" fill="#9aa1ab"/>'
            + "".join(f'<rect x="{-70 + (k * 23) % 140}" y="{-52 + (k * 13) % 44}" width="16" height="5" rx="2" fill="#7f8a96" transform="rotate({(k * 37) % 180} {-62 + (k * 23) % 140} {-50 + (k * 13) % 44})"/>' for k in range(22))
            + '</g>')


def flexometro(x, y):
    return (f'<g transform="translate({x} {y})">{sombra(0, 2, 50, 7, 0.3)}<rect x="-44" y="-62" width="88" height="62" rx="16" fill="#f7b538"/><circle cx="0" cy="-31" r="18" fill="#3b2a22"/>'
            f'<rect x="40" y="-14" width="70" height="12" fill="#f2e6a8"/><path d="M50 -14 v6 M60 -14 v4 M70 -14 v6 M80 -14 v4 M90 -14 v6 M100 -14 v4" stroke="#3b2a22" stroke-width="1.6"/></g>')


def registradora(x, y):
    return (f'<g transform="translate({x} {y})">{sombra(0, 2, 100, 9, 0.3)}<path d="M-90 -80 H90 L100 0 H-100Z" fill="#c8643a"/><rect x="-60" y="-140" width="120" height="66" rx="8" fill="#a54d2a"/>'
            f'<rect x="-46" y="-128" width="92" height="30" rx="4" fill="#2d3a2c"/><text x="38" y="-106" text-anchor="end" font-family="JetBrains Mono" font-size="20" fill="#9fe39a">0.00</text>'
            + "".join(f'<rect x="{-70 + i * 30}" y="{-66 + j * 20}" width="22" height="14" rx="4" fill="#f6e3c3"/>' for i in range(5) for j in range(3)) + '</g>')


def pov_celular(rid, persona_html, px=90, py=250, pw=900, hora="tarde"):
    """Lo que ve la cámara del celular apoyado en el frutero: Arturo de frente, de pecho para arriba, y detrás su sala.
    Fondo, planta y persona en una sola capa .set."""
    p = PAL_HORA[hora]
    fondo = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{DEFS_COMUNES}
<defs><linearGradient id="{rid}-pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["pared1"]}"/><stop offset="1" stop-color="{p["pared2"]}"/></linearGradient>
<linearGradient id="{rid}-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["cielo1"]}"/><stop offset="1" stop-color="{p["cielo2"]}"/></linearGradient>
<radialGradient id="{rid}-solg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6cf" stop-opacity=".9"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></radialGradient>
<clipPath id="{rid}-vc"><rect x="-60" y="420" width="300" height="640" rx="6"/></clipPath></defs>
<rect width="1080" height="1920" fill="url(#{rid}-pared)"/>
<rect x="0" y="1180" width="1080" height="740" fill="{p["zocalo"]}"/><rect x="0" y="1170" width="1080" height="18" fill="{p["zocalo2"]}"/>
<g clip-path="url(#{rid}-vc)">{_vista_calle(rid, p, -60, 420, 300, 640)}</g>
<rect x="-80" y="400" width="340" height="680" rx="12" fill="none" stroke="{p["marco"]}" stroke-width="26"/>
<path d="M90 420 V1060" stroke="{p["marco"]}" stroke-width="14"/>
<rect x="282" y="390" width="58" height="700" rx="6" fill="#2bb3a3"/>{''.join(f'<path d="M286 {410 + i * 44} H336" stroke="#21877b" stroke-width="5"/>' for i in range(15))}
<polygon points="260,400 700,500 700,1170 260,1100" fill="#fff3c9" opacity="{p["luz"] * 0.7}"/>
<g transform="translate(830 420)"><rect x="-8" y="-8" width="220" height="260" rx="10" fill="#6e4630"/><rect x="8" y="8" width="188" height="228" fill="#fbe8c8"/><rect x="24" y="24" width="156" height="150" fill="#9ecbe0"/></g>
{planta(rid + "-planta", 1020, 1300, 1.5)}
{papel_picado(rid + "-pp", 60, 6, -40, 1120)}
</svg>'''
    return f'''<div class="mundo" id="{rid}-m"><div class="set" id="{rid}">
 <div class="capa" style="filter:blur(3px)">{fondo}</div>
 <div class="capa"><div id="{rid}-per" style="position:absolute;left:{px}px;top:{py}px;width:{pw}px">{persona_html}</div></div>
</div><div style="position:absolute;inset:0;background:radial-gradient(130% 90% at 50% 40%, rgba(120,60,20,0) 55%, rgba(120,60,20,.22) 100%);pointer-events:none"></div></div>'''


def mano_arriba(mid, piel="#c68a5e", piel_sh="#a86e46", manga="#f5eedd"):
    """Mano de Arturo vista desde el otro lado del celular: antebrazo que baja desde arriba y yemas que asoman sobre el
    borde superior del celular (origen = centro del borde superior del celular)."""
    dedos = "".join(f'<path d="M{x - 17} -60 L{x - 17} 4 Q{x} {26} {x + 17} 4 L{x + 17} -60Z" fill="{piel}" stroke="{piel_sh}" stroke-width="3"/>'
                    f'<path d="M{x - 9} 0 Q{x} 8 {x + 9} 0" stroke="#f3d2bb" stroke-width="3" fill="none" opacity=".7"/>' for x in (-66, -22, 22, 66))
    return (f'<g id="{mid}"><path d="M-110 -900 L-96 -70 Q0 -40 96 -70 L110 -900Z" fill="{piel}"/>'
            f'<path d="M-120 -900 L-112 -380 Q0 -350 112 -380 L120 -900Z" fill="{manga}"/><path d="M-112 -380 Q0 -350 112 -380" stroke="#d9cdb4" stroke-width="5" fill="none"/>'
            f'<path d="M-104 -120 Q0 -96 104 -120 L98 -50 Q0 -30 -98 -50Z" fill="{piel_sh}" opacity=".5"/>{dedos}'
            f'<path d="M-150 40 C-160 0 -150 -60 -120 -80 L-96 -40 C-110 -10 -116 30 -112 70Z" fill="{piel}" stroke="{piel_sh}" stroke-width="3"/></g>')


def mano_sostiene(mid, x, y, w, piel="#dda27b", piel_sh="#bf835c", manga="#f2a93b", harina=False):
    """Mano izquierda que sostiene un celular de frente (x, y: esquina superior izquierda del celular; w: su ancho).
    Devuelve (detras, delante): la palma va detrás del celular; pulgar y yemas, delante."""
    h = w * 2.07
    bx, by = x, y + h * 0.52
    detras = (f'<g id="{mid}-d"><path d="M{bx + w * 0.1} {y + h + 600} L{bx + w * 0.05} {by + h * 0.38} C{bx + w * 0.1} {by + h * 0.12} {bx + w * 0.9} {by + h * 0.1} {bx + w * 1.02} {by + h * 0.3} L{bx + w * 1.1} {y + h + 600}Z" fill="{piel}"/>'
              f'<path d="M{bx - w * 0.02} {y + h + 600} L{bx + w * 0.02} {y + h + 180} Q{bx + w * 0.6} {y + h + 140} {bx + w * 1.16} {y + h + 190} L{bx + w * 1.2} {y + h + 600}Z" fill="{manga}"/></g>')
    dedos = ""
    for k in range(4):
        fy = by - h * 0.05 + k * w * 0.2
        dedos += (f'<path d="M{x + w - 6} {fy} C{x + w + w * 0.1} {fy - 4} {x + w + w * 0.12} {fy + w * 0.16} {x + w - 6} {fy + w * 0.17}Z" fill="{piel}" stroke="{piel_sh}" stroke-width="3"/>')
    ty = by + h * 0.16
    pulgar = (f'<path d="M{x - w * 0.09} {ty + w * 0.5} C{x - w * 0.11} {ty + w * 0.2} {x - w * 0.06} {ty} {x + w * 0.02} {ty - w * 0.02} '
              f'C{x + w * 0.08} {ty - w * 0.03} {x + w * 0.1} {ty + w * 0.04} {x + w * 0.06} {ty + w * 0.1} C{x + w * 0.03} {ty + w * 0.16} {x + w * 0.02} {ty + w * 0.3} {x + w * 0.02} {ty + w * 0.5}Z" '
              f'fill="{piel}" stroke="{piel_sh}" stroke-width="3"/>'
              f'<path d="M{x - w * 0.01} {ty + w * 0.02} q{w * 0.04} -{w * 0.01} {w * 0.07} {w * 0.03}" stroke="#f3d2bb" stroke-width="4" fill="none" opacity=".6"/>')
    hz = ("".join(f'<circle cx="{x + w * (0.02 + (k * 37) % 20 / 100)}" cy="{by + h * (0.02 + (k * 53) % 30 / 100)}" r="{2 + k % 3}" fill="#fff" opacity=".8"/>' for k in range(9))
          if harina else "")
    delante = f'<g id="{mid}-f">{dedos}{pulgar}{hz}</g>'
    return detras, delante
