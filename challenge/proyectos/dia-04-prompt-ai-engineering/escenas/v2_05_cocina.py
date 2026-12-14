import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_05 · La cocina de Clawd: "algo rico" contra la comanda completa. Tramo 96.87–159.47 del montaje (62.60 s). Gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048 libre durante toda la escena).
#  0–20   1.ª pasada, plano general: el comensal pide "algo rico", el chef adivina y sirve pescado; burbuja del comensal
#         (alergia · sin pescado) y mueca; el chef no tiene cómo saberlo (? ? ?).
# 20–48   2.ª pasada, con cámara: acercamiento al papel "algo rico" (subrayado ámbar), el chef piensa (✻ Thinking…),
#         la ruleta de platos se detiene en el pescado, dudas: ¿para cuántos? ¿alérgico? ¿pescado?; "tuvo que suponer";
#         vuelta al plano general: el plato que no era y la mueca.
# 48–59.9 El papel se voltea: la comanda completa (Plato · Para · Sin · Preparación) se llena al nombrarla; llega el
#         acompañante; salen dos platos correctos y los comensales sonríen.
# 59.9–   La comanda se vuelve la tarjeta PROMPT (puente a v2_06); queda quieta al final.
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 62.60

# ------------------------------------------------------------------ platos (íconos planos, vista lateral; los de la v1 aprobada)
BASE_PLATO = ('<ellipse cx="80" cy="104" rx="66" ry="6" fill="#e2d9c7"/>'
              '<ellipse cx="80" cy="90" rx="76" ry="18" fill="#ffffff" stroke="#ddd4c3" stroke-width="2.5"/>'
              '<ellipse cx="80" cy="88" rx="52" ry="10" fill="#f1ece2"/>')


def svg_plato(inner, w=195, h=136):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 160 112">{BASE_PLATO}{inner}</svg>'


PEZ = ('<path d="M112 72 L142 52 C146 62 146 82 142 92 Z" fill="#d39a55"/>'
       '<path d="M24 74 C30 54 58 46 82 48 C104 50 116 62 118 74 C114 86 100 96 78 96 C52 96 30 90 24 74Z" fill="#e6b877"/>'
       '<path d="M24 74 C30 58 42 52 52 50 C48 62 48 84 52 95 C38 92 28 86 24 74Z" fill="#d9a35b"/>'
       '<g stroke="#b5773a" stroke-width="3" stroke-linecap="round"><path d="M64 58 L56 84"/><path d="M80 56 L72 88"/><path d="M96 58 L88 88"/></g>'
       '<circle cx="40" cy="70" r="4.2" fill="#fff"/><circle cx="40.6" cy="70.4" r="2.2" fill="#1e2229"/>'
       '<path d="M74 50 C80 40 92 40 98 52" fill="#d39a55"/>'
       '<path d="M118 96 A15 15 0 0 1 148 96 Z" fill="#f4d774" stroke="#e2a535" stroke-width="2.4"/>'
       '<path d="M133 96 L126 85 M133 96 L133 82 M133 96 L140 85" stroke="#e2a535" stroke-width="1.6"/>'
       '<path d="M16 96 C14 86 22 80 30 82 C30 90 24 96 16 96Z" fill="#3f8f6b"/>'
       '<path d="M28 98 C30 88 38 86 44 90 C42 96 36 99 28 98Z" fill="#4fa57d"/>')
CARNE = ('<g stroke-linecap="round"><path d="M22 92 L62 74" stroke="#3f8f6b" stroke-width="6"/><path d="M26 98 L66 80" stroke="#4fa57d" stroke-width="6"/>'
         '<path d="M30 102 L68 86" stroke="#3f8f6b" stroke-width="6"/></g>'
         '<g fill="#2d6b50"><circle cx="62" cy="74" r="4"/><circle cx="66" cy="80" r="4"/><circle cx="68" cy="86" r="4"/></g>'
         '<path d="M58 70 C58 52 76 44 98 46 C120 48 134 58 132 74 C130 88 112 96 92 96 C70 96 58 86 58 70Z" fill="#7c3f22"/>'
         '<path d="M62 68 C62 54 78 48 98 50 C118 52 128 60 127 72 C125 84 110 90 92 90 C72 90 62 82 62 68Z" fill="#9a5230"/>'
         '<g stroke="#5e2e17" stroke-width="3.4" stroke-linecap="round"><path d="M78 56 L70 82"/><path d="M96 54 L88 86"/><path d="M114 58 L106 86"/></g>'
         '<g fill="#f2c96e" stroke="#dcab45" stroke-width="2"><rect x="122" y="80" width="22" height="14" rx="6" transform="rotate(-14 133 87)"/>'
         '<rect x="132" y="90" width="20" height="13" rx="6" transform="rotate(10 142 96)"/></g>'
         '<path d="M90 46 C88 38 94 33 100 35 C100 41 96 46 90 46Z" fill="#3f8f6b"/>')
PASTA = ('<path d="M30 89 C31 60 52 42 80 42 C108 42 129 60 130 89 C112 95 48 95 30 89Z" fill="#f2cd78"/>'
         '<g fill="none" stroke="#dcab45" stroke-width="2.6" stroke-linecap="round">'
         '<path d="M38 82 C46 70 58 66 66 74 C72 80 84 80 90 72"/><path d="M70 88 C78 80 92 78 102 84 C108 88 116 86 122 80"/>'
         '<path d="M42 70 C48 58 60 54 70 58"/><path d="M96 60 C106 56 116 62 120 72"/></g>'
         '<path d="M52 60 C56 48 70 42 82 42 C96 42 108 48 110 58 C104 66 96 62 88 66 C80 70 70 64 62 68 C56 70 52 66 52 60Z" fill="#d9653b"/>'
         '<circle cx="74" cy="58" r="4" fill="#b84a26"/><circle cx="94" cy="54" r="3.5" fill="#b84a26"/>'
         '<path d="M80 44 C78 34 86 28 94 30 C94 38 88 44 80 44Z" fill="#3f8f6b"/>')

# ------------------------------------------------------------------ mobiliario (vista lateral)
MESA = ('<svg width="390" height="220" viewBox="0 0 390 220">'
        '<rect x="30" y="44" width="18" height="176" rx="4" fill="#cdb894"/><rect x="342" y="44" width="18" height="176" rx="4" fill="#cdb894"/>'
        '<rect x="0" y="0" width="390" height="22" rx="7" fill="#cdb894"/>'
        f'<rect x="8" y="22" width="374" height="50" fill="{LILA}"/><rect x="8" y="64" width="374" height="8" fill="{ACENTO}"/></svg>')
BANCO = ('<svg width="255" height="150" viewBox="0 0 180 130" preserveAspectRatio="none">'
         '<rect x="22" y="14" width="14" height="116" rx="4" fill="#cdb894"/><rect x="144" y="14" width="14" height="116" rx="4" fill="#cdb894"/>'
         '<rect x="28" y="80" width="124" height="9" rx="3" fill="#dccdb4"/>'
         '<rect x="0" y="0" width="180" height="22" rx="8" fill="#d9653b"/><rect x="0" y="15" width="180" height="7" rx="3" fill="#b8532e"/></svg>')


def caras(sufijo, w=253, h=184):
    """Gestos del comensal sobre clawd(px) sin gorro (viewBox 11 x 8): mueca y sonrisa."""
    return (f'<svg class="e05-cara" width="{w}" height="{h}" viewBox="0 0 11 8" shape-rendering="crispEdges">'
            f'<g id="e05-meh{sufijo}" fill="#1e2229" opacity="0"><rect x="3.4" y="4.55" width="1.05" height=".5"/><rect x="4.45" y="4.2" width="1.05" height=".5"/>'
            f'<rect x="5.5" y="4.55" width="1.05" height=".5"/><rect x="6.55" y="4.2" width="1.05" height=".5"/></g>'
            f'<g id="e05-son{sufijo}" fill="#1e2229" opacity="0"><rect x="3.5" y="4.05" width=".6" height=".55"/><rect x="4.1" y="4.5" width="2.8" height=".55"/>'
            f'<rect x="6.9" y="4.05" width=".6" height=".55"/></g></svg>')


CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ burbuja del comensal (1.ª pasada): alergia · sin pescado
I_ALERGIA = ('<svg width="124" height="124" viewBox="0 0 48 48"><path d="M24 5 L45 41 H3 Z" fill="#fdf1dc" stroke="#d98a1c" stroke-width="3.4" '
             'stroke-linejoin="round"/><path d="M24 18 v11" stroke="#d98a1c" stroke-width="4" stroke-linecap="round"/>'
             '<circle cx="24" cy="35" r="2.6" fill="#d98a1c"/></svg>')
I_SINPEZ = ('<svg width="155" height="124" viewBox="0 0 60 48"><path d="M8 24 C14 12 30 10 40 16 L52 8 C54 16 54 32 52 40 L40 32 C30 38 14 36 8 24Z" '
            'fill="#f3e2c6" stroke="#8a7f6e" stroke-width="3" stroke-linejoin="round"/><circle cx="17" cy="22" r="2.4" fill="#1e2229"/>'
            '<path d="M6 42 L54 6" stroke="#1e2229" stroke-width="4.4" stroke-linecap="round"/></svg>')
PENS = ('<div class="e05-pens" id="e05-pens"><i class="e05-pc a"></i><i class="e05-pc b"></i>'
        f'<div class="e05-pi" id="e05-pi0">{I_ALERGIA}<span>alergia</span></div>'
        f'<div class="e05-pi" id="e05-pi1">{I_SINPEZ}<span>sin pescado</span></div></div>')

# ------------------------------------------------------------------ burbuja del chef (2.ª pasada): piensa y adivina
BURB = ('<div class="e05-burb" id="e05-burb"><i class="e05-pc c"></i><i class="e05-pc d"></i>'
        f'<div class="e05-spw" id="e05-spw">{spinner("e05-sp", "Thinking…")}</div>'
        f'<div class="e05-sl" id="e05-s0">{svg_plato(PEZ, 224, 157)}</div>'
        f'<div class="e05-sl" id="e05-s1">{svg_plato(CARNE, 224, 157)}</div>'
        f'<div class="e05-sl" id="e05-s2">{svg_plato(PASTA, 224, 157)}</div></div>')
DUDAS = [("¿para cuántos?", 450), ("¿alérgico?", 536), ("¿pescado?", 622)]
dudas = "".join(f'<div class="e05-tag" id="e05-t{k}" style="top:{y}px"><i>?</i><span>{txt}</span></div>' for k, (txt, y) in enumerate(DUDAS))
PREG = "".join(f'<b class="e05-q" id="e05-q{k}" style="left:{x}px;top:{y}px;font-size:{s}px">?</b>'
               for k, (x, y, s) in enumerate([(60, 252, 96), (160, 222, 124), (282, 258, 90)]))

# ------------------------------------------------------------------ papel "algo rico" → comanda → tarjeta PROMPT
NOTA = '<div class="e05-nota" id="e05-nota"><i class="e05-pin"></i><span class="e05-nt">algo rico<i class="e05-sub" id="e05-sub"></i></span></div>'
CAMPOS = [("Plato:", "lomo a la parrilla"), ("Para:", "2 personas"), ("Sin:", "pescado (alergia)"), ("Preparación:", "término medio")]
campos = "".join(f'<div class="e05-cf"><div class="e05-cv" id="e05-c{k}"><span>{a}</span><b>{b}</b></div></div>' for k, (a, b) in enumerate(CAMPOS))
COMANDA = f'<div class="e05-com" id="e05-com"><i class="e05-pin"></i><div class="e05-k">COMANDA · MESA 4</div>{campos}</div>'
ANCHOS = [470, 580, 400, 520, 440]
filas = "".join(f'<div class="e05-pr"><span class="e05-pn"></span><i style="width:{w}px"></i></div>' for w in ANCHOS)
TARJETA = (f'<div class="e05-card" id="e05-card"><i class="e05-pin a"></i>'
           f'<div class="e05-ck"><span class="e05-cg">❯</span>PROMPT</div>{filas}</div>')

TITULOS = [("e05-h0", 'Un <em>restaurante</em>'), ("e05-h1", 'El chef <em>adivina</em>'),
           ("e05-h2", 'Instrucciones <em>completas</em>'), ("e05-h3", 'Con la <em>IA</em>: el <em>prompt</em>')]
titulos = "".join(f'<div class="e05-t" id="{i}">{h}</div>' for i, h in TITULOS)

CUERPO = f'''
  <div class="e05-cam" id="e05-cam">
    <div class="e05-counter" id="e05-counter"></div>
    <div class="e05-mesa" id="e05-mesa">{MESA}</div>
    <div class="e05-banco" id="e05-bancoL" style="left:515px">{BANCO}</div>
    <div class="e05-banco" id="e05-bancoR" style="left:1160px">{BANCO}</div>

    {NOTA}
    {COMANDA}
    {TARJETA}

    <div class="e05-cw" id="e05-chef">{clawd("e05-ck", 30, hat=True)}</div>
    <div class="e05-cw" id="e05-dinA">{clawd("e05-da", 23)}{caras("A")}</div>
    <div class="e05-cw" id="e05-dinB">{clawd("e05-db", 23)}{caras("B")}</div>

    <div class="e05-pk" id="e05-pez" style="left:962px">{svg_plato(PEZ)}</div>
    <div class="e05-pk" id="e05-pez2" style="left:962px">{svg_plato(PEZ)}</div>
    <div class="e05-pk" id="e05-res1" style="left:770px">{svg_plato(CARNE)}</div>
    <div class="e05-pk" id="e05-res2" style="left:965px">{svg_plato(CARNE)}</div>
    <div class="e05-sup" id="e05-sup">tuvo que suponer</div>

    {PREG}
    {PENS}
    {BURB}
    {dudas}

    <!-- puntos de referencia (solo para medir) -->
    <i class="e05-ref" id="e05-a-der" style="left:455px;top:740px"></i>
    <i class="e05-ref" id="e05-a-dinA" style="left:1288px;top:714px"></i>
  </div>

  <div class="e05-head" id="e05-head"><div class="e05-kick">PROMPT ENGINEERING</div><div class="e05-tw">{titulos}</div></div>
'''

CSS_PROPIO = '''
.e05-cam { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; will-change: transform; }
/* encabezado (fuera de la cámara) */
.e05-head { position: absolute; left: 96px; top: 44px; z-index: 30; }
.e05-kick { display: inline-flex; padding: 12px 26px; border-radius: 999px; background: #eceeff; color: #4a52c9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.e05-tw { position: relative; height: 112px; margin-top: 14px; }
.e05-t { position: absolute; left: 0; top: 0; opacity: 0; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.04;
  color: var(--ink); white-space: nowrap; }
.e05-t em { font-style: normal; color: #5a63e8; }
#e05-h0 { opacity: 1; }
/* cocina */
.e05-counter { position: absolute; left: 0; top: 740px; width: 515px; height: 360px; background: #f0e8db; border-top: 22px solid #dccdb4;
  border-radius: 0 16px 0 0; z-index: 3; }
.e05-mesa { position: absolute; left: 770px; top: 820px; width: 390px; height: 220px; z-index: 3; }
.e05-banco { position: absolute; top: 890px; width: 255px; height: 150px; z-index: 3; }
.e05-mesa svg, .e05-banco svg, .e05-pk svg, .e05-sl svg { display: block; }
.e05-cw { position: absolute; z-index: 5; }
.e05-cw .clawd { display: block; }
#e05-chef { left: 30px; top: 350px; z-index: 2; }
#e05-dinA { left: 1161px; top: 706px; }
#e05-dinB { left: 516px; top: 706px; opacity: 0; z-index: 4; }
.e05-cara { position: absolute; left: 0; top: 0; }
.e05-pk { position: absolute; top: 684px; width: 195px; height: 136px; opacity: 0; z-index: 6; transform-origin: 50% 100%; }
.e05-ref { position: absolute; width: 2px; height: 2px; visibility: hidden; }
/* papel en el pase */
.e05-pin { position: absolute; left: 50%; top: -15px; width: 30px; height: 30px; margin-left: -15px; border-radius: 50%; background: var(--sun);
  box-shadow: inset 0 -4px 0 #b7811c; }
#e05-com .e05-pin { left: 60%; }
.e05-pin.a { background: #5a63e8; box-shadow: inset 0 -4px 0 #3b43b8; }
.e05-nota { position: absolute; left: 620px; top: 240px; width: 440px; height: 200px; background: #fff; border: 2px solid #ebe5da; border-radius: 26px;
  box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 24px 46px -20px rgba(62,44,140,.22); display: grid; place-items: center; z-index: 4; opacity: 0; }
.e05-nt { position: relative; font: 800 88px var(--font); letter-spacing: -.035em; color: var(--ink); line-height: 1; }
.e05-sub { position: absolute; left: -4px; right: -4px; bottom: -16px; height: 9px; border-radius: 5px; background: #d98a1c; transform: scaleX(0);
  transform-origin: 0 50%; }
.e05-q { position: absolute; font-family: var(--font); font-weight: 800; color: #d98a1c; line-height: 1; opacity: 0; z-index: 8; text-shadow: 0 4px 0 #f6f3ec; }
/* burbujas de pensamiento */
.e05-pens, .e05-burb { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 40px; opacity: 0; z-index: 8;
  box-shadow: 0 24px 46px -22px rgba(62,44,140,.25); }
.e05-pens { left: 1080px; top: 330px; width: 540px; height: 300px; display: flex; align-items: center; justify-content: center; gap: 30px; }
.e05-pc { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 50%; }
.e05-pc.a { left: 170px; top: 312px; width: 30px; height: 30px; }
.e05-pc.b { left: 192px; top: 350px; width: 18px; height: 18px; }
.e05-pi { display: flex; flex-direction: column; align-items: center; gap: 10px; opacity: 0; }
.e05-pi svg { display: block; }
.e05-pi span { font: 800 40px var(--font); letter-spacing: -.02em; color: var(--ink); white-space: nowrap; }
.e05-burb { left: 60px; top: 118px; width: 400px; height: 220px; }
.e05-pc.c { left: 306px; top: 216px; width: 24px; height: 24px; }
.e05-pc.d { left: 324px; top: 240px; width: 14px; height: 14px; }
.e05-spw { position: absolute; inset: 0; display: grid; place-items: center; }
.e05-spw .spin { font: 500 40px var(--mono); gap: 14px; color: #d77757; }
.e05-spw .sgw { width: 26px; height: 44px; }
.e05-sl { position: absolute; left: 88px; top: 28px; opacity: 0; }
/* dudas del chef */
.e05-tag { position: absolute; left: 574px; display: flex; align-items: center; gap: 14px; padding: 10px 24px 10px 12px; border-radius: 999px;
  background: #fff; border: 2px solid #f0dcb8; box-shadow: 0 14px 28px -16px rgba(120,80,20,.35); opacity: 0; z-index: 8; white-space: nowrap; }
.e05-tag i { width: 50px; height: 50px; border-radius: 50%; background: #d98a1c; color: #fff; font: 800 32px var(--font); font-style: normal;
  display: grid; place-items: center; }
.e05-tag span { font: 800 36px var(--font); letter-spacing: -.02em; color: var(--ink); }
.e05-sup { position: absolute; left: 360px; top: 556px; padding: 5px 11px; border-radius: 10px; background: #d98a1c; color: #fff;
  font: 800 21px var(--font); white-space: nowrap; opacity: 0; z-index: 8; }
/* comanda */
.e05-com { position: absolute; left: 1170px; top: 242px; width: 700px; padding: 30px 44px 12px; background: #fff; border: 2px solid #ebe5da;
  border-radius: 28px; box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 24px 46px -20px rgba(62,44,140,.22); opacity: 0; z-index: 7; transform-origin: 0 0; }
.e05-k { font: 800 24px var(--font); letter-spacing: .16em; color: #a8451f; padding-bottom: 14px; border-bottom: 3px dashed #e4ddcf; }
.e05-cf { height: 78px; border-bottom: 2px solid #efe9de; display: flex; align-items: center; }
.e05-cf:last-child { border-bottom: 0; }
.e05-cv { display: flex; align-items: baseline; gap: 16px; opacity: 0; white-space: nowrap; }
.e05-cv span { font: 700 33px var(--font); color: #8a7f6e; }
.e05-cv b { font: 800 48px var(--font); letter-spacing: -.025em; color: var(--ink); }
/* tarjeta PROMPT */
.e05-card { position: absolute; left: 540px; top: 252px; width: 860px; padding: 34px 48px 26px; background: #fff; border: 2px solid #ebe5da;
  border-radius: 30px; box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 24px 46px -20px rgba(62,44,140,.25); opacity: 0; z-index: 7; transform-origin: 0 0; }
.e05-ck { display: flex; align-items: center; gap: 16px; font: 800 34px var(--font); letter-spacing: .18em; color: #4a52c9; padding-bottom: 18px;
  border-bottom: 3px dashed #e6e3f3; }
.e05-cg { font: 700 38px var(--mono); letter-spacing: 0; color: #5a63e8; }
.e05-pr { display: flex; align-items: center; gap: 28px; height: 98px; }
.e05-pn { width: 56px; height: 56px; flex: none; border-radius: 50%; border: 3px solid #dcd8ea; }
.e05-pr i { display: block; height: 26px; border-radius: 13px; background: #efedf6; }
'''

escribir("v2_05_cocina", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS4 + CSS_PROPIO)
