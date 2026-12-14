import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 03 · Orquestación en 1 minuto (bloque 3 del guion, 01:30–03:00). Gráfica, la cocina de Clawd (estilo Días 3–4) en noche de banquete.
#  0–10     Llega la comanda del banquete (100 personas: entradas, plato fuerte, postres); el jefe no cocina solo: entran tres cocineros.
# 10–29     El jefe reparte un ticket a cada uno; los tres cocinan a la vez (✻ como en Claude Code); el jefe prueba cada plato
#           en el pase (✓) y solo entonces sale a la mesa.
# 30–52     "En tu IA": Orquestador · el jefe (reparte: líneas a los tres tickets) · Agentes · los cocineros · Revisor · prueba antes de servir.
# 53–76     La regla: "Solo se reparte lo que no depende entre sí" + línea de tiempo: uno detrás de otro → a la vez (el postre no
#           espera a la entrada) y cocinar → servir (eso sí depende). Calma al final.
from componentes import *  # noqa: E402,F403

DUR = 76

# ------------------------------------------------------------------ platos (íconos planos, vista lateral, como los de los Días 3–4)
BASE_PLATO = ('<ellipse cx="80" cy="104" rx="66" ry="6" fill="#e2d9c7"/>'
              '<ellipse cx="80" cy="90" rx="76" ry="18" fill="#ffffff" stroke="#ddd4c3" stroke-width="2.5"/>'
              '<ellipse cx="80" cy="88" rx="52" ry="10" fill="#f1ece2"/>')
ENTRADA = ('<path d="M34 86 C30 70 42 58 56 60 C58 48 74 42 86 50 C96 40 116 46 118 60 C132 60 138 76 128 86 Z" fill="#4fa57d"/>'
           '<path d="M44 84 C44 72 54 66 64 70 C68 60 82 58 88 66 C98 60 110 66 110 78 Z" fill="#3f8f6b"/>'
           '<path d="M60 64 C64 56 72 54 78 58" fill="none" stroke="#2d6b50" stroke-width="2.4" stroke-linecap="round"/>'
           '<path d="M96 58 C102 54 110 56 112 62" fill="none" stroke="#2d6b50" stroke-width="2.4" stroke-linecap="round"/>'
           '<circle cx="62" cy="76" r="9" fill="#d9653b"/><circle cx="62" cy="76" r="5" fill="#ec8a5f"/>'
           '<circle cx="100" cy="74" r="8" fill="#d9653b"/><circle cx="100" cy="74" r="4.4" fill="#ec8a5f"/>'
           '<rect x="78" y="70" width="10" height="9" rx="2" fill="#fff8e6" transform="rotate(-12 83 74)"/>'
           '<rect x="114" y="78" width="8" height="8" rx="2" fill="#fff8e6"/><rect x="44" y="78" width="8" height="8" rx="2" fill="#fff8e6"/>')
FUERTE = ('<g stroke-linecap="round"><path d="M22 92 L62 74" stroke="#3f8f6b" stroke-width="6"/><path d="M26 98 L66 80" stroke="#4fa57d" stroke-width="6"/>'
          '<path d="M30 102 L68 86" stroke="#3f8f6b" stroke-width="6"/></g>'
          '<g fill="#2d6b50"><circle cx="62" cy="74" r="4"/><circle cx="66" cy="80" r="4"/><circle cx="68" cy="86" r="4"/></g>'
          '<path d="M58 70 C58 52 76 44 98 46 C120 48 134 58 132 74 C130 88 112 96 92 96 C70 96 58 86 58 70Z" fill="#7c3f22"/>'
          '<path d="M62 68 C62 54 78 48 98 50 C118 52 128 60 127 72 C125 84 110 90 92 90 C72 90 62 82 62 68Z" fill="#9a5230"/>'
          '<g stroke="#5e2e17" stroke-width="3.4" stroke-linecap="round"><path d="M78 56 L70 82"/><path d="M96 54 L88 86"/><path d="M114 58 L106 86"/></g>'
          '<g fill="#f2c96e" stroke="#dcab45" stroke-width="2"><rect x="122" y="80" width="22" height="14" rx="6" transform="rotate(-14 133 87)"/>'
          '<rect x="132" y="90" width="20" height="13" rx="6" transform="rotate(10 142 96)"/></g>')
POSTRE = ('<path d="M52 90 L60 54 C62 48 98 48 100 54 L108 90 Z" fill="#f2cd78"/>'
          '<path d="M60 54 C62 48 98 48 100 54 L101 60 C96 66 92 58 88 64 C84 70 78 60 74 66 C70 72 64 62 59.4 60 Z" fill="#b5652a"/>'
          '<path d="M52 90 L108 90 C114 92 118 94 116 96 L44 96 C42 94 46 92 52 90Z" fill="#c9773a"/>'
          '<path d="M66 72 L64 84" stroke="#ffe39c" stroke-width="3" stroke-linecap="round"/>'
          '<path d="M80 52 C78 42 86 37 93 39 C93 46 88 51 80 52Z" fill="#3f8f6b"/>'
          '<path d="M80 52 C72 46 66 48 64 53 C70 56 76 55 80 52Z" fill="#4fa57d"/>'
          '<circle cx="124" cy="92" r="5" fill="#d9653b"/><circle cx="134" cy="94" r="4" fill="#d9653b"/>')
COMIDA = [ENTRADA, FUERTE, POSTRE]
MESA = ('<svg width="300" height="170" viewBox="0 0 300 170">'
        '<rect x="24" y="40" width="14" height="130" rx="4" fill="#cdb894"/><rect x="262" y="40" width="14" height="130" rx="4" fill="#cdb894"/>'
        '<rect x="0" y="0" width="300" height="18" rx="6" fill="#cdb894"/>'
        '<rect x="6" y="18" width="288" height="40" fill="#f8e3d8"/><rect x="6" y="52" width="288" height="6" fill="#d9653b"/></svg>')
CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
LINK = ('<svg width="34" height="34" viewBox="0 0 48 48"><path d="M20 28l8-8" fill="none" stroke="currentColor" stroke-width="4.4" stroke-linecap="round"/>'
        '<path d="M22 14l4-4a8.5 8.5 0 0 1 12 12l-4 4M26 34l-4 4a8.5 8.5 0 0 1-12-12l4-4" fill="none" stroke="currentColor" stroke-width="4.4" stroke-linecap="round"/></svg>')

# ------------------------------------------------------------------ estaciones (centros de los cocineros)
XS = [920, 1260, 1600]
PLATOS = [("Entradas", "#d9653b", "#f8e3d8"), ("Plato fuerte", "#e2a535", "#fbeed3"), ("Postres", "#3f8f6b", "#e2efe7")]
INK = ["#ffffff", "#3a2a05", "#ffffff"]

com_lineas = "".join(f'<div class="o-cl" id="o-cl{k}"><i style="background:{c}"></i><span>{n}</span><b>×100</b></div>'
                     for k, (n, c, s) in enumerate(PLATOS))
COMANDA = (f'<div class="o-com" id="o-com"><i class="o-pin"></i><div class="o-k">COMANDA · BANQUETE</div>'
           f'<div class="o-cien">100 personas</div>{com_lineas}</div>')

tickets = "".join(
    f'<div class="o-tk" id="o-tk{k}" style="left:{x + 90 - 135}px;--c:{c};--s:{s}"><i class="o-pin" style="background:{c}"></i>'
    f'<div class="o-tn">{n}</div><div class="o-tq">×100</div><div class="o-tb"><i id="o-tbf{k}" style="background:{c}"></i></div></div>'
    for k, (x, (n, c, s)) in enumerate(zip(XS, PLATOS)))
# destinos de los tickets (para medir) y los platos en cada estación
platos = "".join(
    f'<div class="o-pk" id="o-pk{k}" style="left:{x + 70}px"><svg width="184" height="129" viewBox="0 0 160 112">{BASE_PLATO}'
    f'<g id="o-food{k}">{COMIDA[k]}</g></svg><span class="o-ok" id="o-ok{k}">{CHECK}</span></div>'
    for k, x in enumerate(XS))
cocineros = "".join(f'<div class="o-cw o-ck" id="o-c{k}" style="left:{x - 66}px">{clawd(f"ck{k}", 12, hat=True)}'
                    f'<div class="o-sp">{spinner(f"sp{k}", "")}</div></div>' for k, x in enumerate(XS))
mesa_slots = "".join(f'<i class="o-ms" id="o-ms{k}" style="left:{55 + k * 95 - 41}px"></i>' for k in range(3))
LINEAS = ('<svg class="o-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="o-ln{k}" d="" fill="none" stroke="#d9653b" stroke-width="4.5" stroke-linecap="round" stroke-dasharray="2 13"/>' for k in range(3))
          + '</svg>')


def rol(rid, palabra, sub, color, extra=""):
    return (f'<div class="o-rol" id="{rid}" style="--rc:{color};{extra}"><b>{palabra}</b><span>{sub}</span></div>')


# ------------------------------------------------------------------ la regla y la línea de tiempo
TX0, U = 560, 340            # inicio de las pistas y px por unidad de tiempo
LARGO = [1.0, 1.6, 1.1]      # entradas · plato fuerte · postres
W = [U * l for l in LARGO]


def barra(bid, k, left, top, h, txt=None):
    n, c, s = PLATOS[k]
    return (f'<div class="o-bar" id="{bid}" style="left:{left:.0f}px;top:{top}px;width:{W[k] - 6:.0f}px;height:{h}px;background:{c};color:{INK[k]}">'
            f'<b>{txt or n}</b></div>')


fila_a, x = "", TX0
for k in range(3):
    fila_a += barra(f"o-a{k}", k, x, 300, 112)
    x += W[k]
LANES = [468, 566, 664]
fila_b = "".join(barra(f"o-b{k}", k, TX0, y, 88) for k, y in enumerate(LANES))
# fila C: cocinar → servir (eso sí depende)
COC_W, SER_W = W[1], 300
fila_c = (f'<div class="o-bar" id="o-cc" style="left:{TX0}px;top:818px;width:{COC_W - 6:.0f}px;height:112px;background:#e2a535;color:#3a2a05"><b>Cocinar</b></div>'
          f'<div class="o-bar srv" id="o-sv" style="left:{TX0 + COC_W:.0f}px;top:818px;width:{SER_W}px;height:112px"><b>Servir</b></div>'
          f'<span class="o-link" id="o-link" style="left:{TX0 + COC_W - 33:.0f}px;top:841px">{LINK}</span>')

CUERPO = f'''
  <!-- cocina -->
  <div class="o-k1" id="o-kitchen">
    <div class="o-counter"></div>
    <div class="o-mesa" id="o-mesa">{MESA}{mesa_slots}<span class="o-tent" id="o-tent">100</span></div>
    {COMANDA}
    {tickets}
    {LINEAS}
    {platos}
    <div class="o-cw" id="o-chef">{clawd("chef", 16, hat=True)}</div>
    {cocineros}
    <i class="o-pase" id="o-pase"></i>
    <div class="kicker o-ia" id="o-ia">EN TU IA</div>
    {rol("o-r0", "Orquestador", "el jefe", "#d9653b", "left:362px;top:340px;width:420px")}
    {rol("o-r1", "Agentes", "los cocineros", "#b07a12", "left:1100px;top:230px;width:500px")}
    {rol("o-r2", "Revisor", "prueba antes de servir", "#3f8f6b", "left:16px;top:588px;width:376px")}
  </div>

  <!-- la regla -->
  <div class="o-regla" id="o-regla"><div class="o-rk">LA REGLA</div><div class="o-rt">Solo se reparte lo que <span>no depende</span> entre sí</div></div>
  <div class="o-tl" id="o-tl">
    <div class="o-rl" id="o-rlA" style="top:304px">Uno detrás<br>de otro</div>
    <div class="o-rl verde" id="o-rlB" style="top:582px">A la vez</div>
    <div class="o-rl ambar" id="o-rlC" style="top:846px">Si depende</div>
    <i class="o-eje" style="top:288px;height:136px"></i><i class="o-eje" style="top:456px;height:308px"></i><i class="o-eje" id="o-ejeC" style="top:806px;height:136px"></i>
  </div>
  {fila_a}{fila_b}{fila_c}
  <i class="o-fin a" id="o-finA" style="left:{TX0 + sum(W)}px"></i>
  <i class="o-fin b" id="o-finB" style="left:{TX0 + W[1]}px"></i>
  <div class="o-tag verde" id="o-tagP" style="left:{TX0 + W[2] + 20:.0f}px;top:{LANES[2] + 14}px">{CHECK}no depende</div>
  <div class="o-tag ambar" id="o-tagS" style="left:{TX0 + COC_W + SER_W + 26:.0f}px;top:844px">{LINK}depende</div>
  <div class="o-cw" id="o-chef2">{clawd("chef2", 12, hat=True)}</div>
'''

CSS = '''
.o-k1 { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; }
.o-counter { position: absolute; left: 380px; top: 830px; width: 1500px; height: 260px; background: #f0e8db; border-top: 20px solid #dccdb4; border-radius: 14px 14px 0 0; }
.o-mesa { position: absolute; left: 40px; top: 830px; width: 300px; height: 230px; }
.o-mesa svg { display: block; }
.o-ms { position: absolute; top: 0; width: 82px; height: 2px; }
.o-tent { position: absolute; left: 112px; top: 76px; width: 76px; height: 46px; border-radius: 8px; background: #fff; border: 3px solid var(--line);
  display: grid; place-items: center; font: 800 28px var(--font); color: #8a7f6e; opacity: 0; }
.o-cw { position: absolute; z-index: 5; }
.o-cw .clawd { display: block; }
#o-chef { left: 398px; top: 622px; }
.o-ck { top: 674px; opacity: 0; }
.o-sp { position: absolute; left: 0; right: 0; top: -66px; display: flex; justify-content: center; }
.o-sp .spin { font-size: 46px; color: #d77757; }
.o-sp .sgw { width: 34px; height: 54px; }
.o-pase { position: absolute; left: 680px; top: 830px; width: 2px; height: 2px; }
.o-pk { position: absolute; top: 701px; width: 184px; height: 129px; opacity: 0; z-index: 6; }
.o-pk svg { display: block; }
.o-ok { position: absolute; right: -10px; top: -14px; width: 52px; height: 52px; border-radius: 50%; background: var(--green);
  display: grid; place-items: center; opacity: 0; box-shadow: 0 0 0 4px var(--ground); }
.o-ok svg { display: block; }
/* papeles */
.o-pin { position: absolute; left: 50%; top: -13px; width: 26px; height: 26px; margin-left: -13px; border-radius: 50%; background: var(--sun); box-shadow: inset 0 -4px 0 rgba(0,0,0,.18); }
.o-com { position: absolute; left: 420px; top: 44px; width: 600px; padding: 30px 38px 22px; background: #fff; border: 3px solid var(--line);
  border-radius: 22px; box-shadow: 0 6px 0 #ebe4d6; opacity: 0; z-index: 3; }
.o-k { font: 800 21px var(--font); letter-spacing: .16em; color: #a8451f; }
.o-cien { margin: 6px 0 10px; padding-bottom: 14px; border-bottom: 3px dashed #e4ddcf; font: 800 72px var(--font); letter-spacing: -.035em; line-height: 1.05; }
.o-cl { display: flex; align-items: center; gap: 18px; height: 58px; padding: 0 12px; border-radius: 14px; font: 700 40px var(--font); }
.o-cl i { width: 18px; height: 18px; border-radius: 50%; flex: none; }
.o-cl b { margin-left: auto; font-weight: 800; color: #8a7f6e; }
.o-tk { position: absolute; top: 440px; width: 270px; padding: 24px 24px 22px; background: #fff; border: 3px solid var(--line); border-top: 8px solid var(--c);
  border-radius: 18px; box-shadow: 0 5px 0 #ebe4d6; opacity: 0; z-index: 3; }
.o-tn { font: 800 38px var(--font); letter-spacing: -.025em; line-height: 1.05; white-space: nowrap; }
.o-tq { margin-top: 2px; font: 700 26px var(--font); color: #8a7f6e; }
.o-tb { margin-top: 14px; height: 14px; border-radius: 7px; background: #efe9de; overflow: hidden; }
.o-tb i { display: block; height: 100%; border-radius: 7px; transform-origin: 0 50%; transform: scaleX(0); }
.o-lines { position: absolute; left: 0; top: 0; z-index: 2; }
/* roles */
.o-ia { position: absolute; left: 50%; top: 58px; transform: translateX(-50%); font-size: 30px; padding: 13px 32px; opacity: 0; }
.o-rol { position: absolute; padding: 18px 26px 20px; background: #fff; border: 3px solid var(--rc); border-radius: 22px; text-align: center;
  box-shadow: 0 10px 30px rgba(60, 45, 30, .08); opacity: 0; z-index: 7; }
.o-rol b { display: block; font: 800 54px var(--font); letter-spacing: -.035em; line-height: 1.05; color: var(--rc); }
.o-rol span { display: block; margin-top: 4px; font: 700 34px var(--font); color: var(--ink); white-space: nowrap; }
#o-r2 b { font-size: 50px; }
#o-r2 span { font-size: 28px; }
/* la regla */
.o-regla { position: absolute; left: 120px; width: 1480px; top: 46px; padding: 26px 40px 30px; background: #fff; border: 3px solid var(--line);
  border-radius: 26px; box-shadow: 0 10px 30px rgba(60, 45, 30, .07); text-align: center; opacity: 0; }
.o-rk { font: 800 22px var(--font); letter-spacing: .16em; color: #a8451f; }
.o-rt { margin-top: 6px; font: 800 62px var(--font); letter-spacing: -.03em; white-space: nowrap; }
.o-rt span { color: var(--green); }
.o-tl { position: absolute; inset: 0; opacity: 0; }
.o-rl { position: absolute; left: 120px; width: 420px; font: 800 48px/1.08 var(--font); color: #5a5f68; letter-spacing: -.02em; }
.o-rl.verde { color: var(--green); }
.o-rl.ambar { color: #b07a12; }
.o-eje { position: absolute; left: 552px; width: 4px; background: #d6cebf; }
.o-bar { position: absolute; border-radius: 16px; display: flex; align-items: center; padding: 0 22px; overflow: hidden; white-space: nowrap;
  clip-path: inset(0% 100% 0% 0% round 16px); }
.o-bar b { font: 800 42px var(--font); letter-spacing: -.015em; }
.o-bar.srv { background: #fff; border: 4px dashed #c9a24c; color: #7a5410; padding-left: 52px; }
.o-link { position: absolute; width: 66px; height: 66px; border-radius: 50%; background: #fff; border: 3px solid #c9a24c; color: #b07a12;
  display: grid; place-items: center; opacity: 0; z-index: 4; }
.o-link svg { display: block; }
.o-fin { position: absolute; width: 0; border-left: 5px dashed; margin-left: -2px; opacity: 0; }
.o-fin.a { top: 288px; height: 136px; border-color: #c9a24c; }
.o-fin.b { top: 456px; height: 308px; border-color: var(--green); }
.o-tag { position: absolute; display: flex; align-items: center; gap: 12px; height: 60px; padding: 0 26px 0 12px; border-radius: 999px;
  font: 800 38px var(--font); white-space: nowrap; opacity: 0; }
.o-tag svg { width: 38px; height: 38px; display: block; }
.o-tag.verde { background: #e2efe7; color: #2d6b50; }
.o-tag.verde svg path { stroke: #2d6b50; }
.o-tag.ambar { background: #fbeed3; color: #7a5410; height: 64px; }
#o-chef2 { left: 1660px; top: 80px; opacity: 0; }
#o-rlC, #o-ejeC { opacity: 0; }
'''

escribir("03_orquestacion", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
