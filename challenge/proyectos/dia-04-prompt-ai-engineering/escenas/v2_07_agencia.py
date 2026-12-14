import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_07 · La agencia y el cliente · tramo 210.60–261.00 del montaje · 50.40 s
# Esquina de Dayanne: BR → TR en 27.30 (BR: x 1420–1888, y 698–1048 · TR: x 1420–1888, y 32–382). Ahí no va nada importante.
#  Gráfica (0–27.30, fondo liso; la columna derecha baja se deja libre):
#   0–6.5    "nuestra agencia… tú y yo somos socios… automatizaciones e inteligencia artificial": tarjeta BizzGrowth + socios Tú / Yo
#   6.5–10.3 "nos acaba de llegar un cliente nuevo, es un hotel en Cartagena": entra la tarjeta de Casa Marea
#  10.3–19.2 "el hotel tiene un problema": web antigua (12.1) · reservas por Booking (~70 %, 13.6/15.2) · comisiones (~18 %, 15.9)
#  19.2–27.3 lo que quiere: web nueva (20.45) · reservas directas (21.4) · agente de IA (23.6) para Instagram y WhatsApp (26.4)
#  VS Code oscuro (27.30–50.40, el mismo de v2_08: carpeta BizzGrowth con sus 4 archivos y Claude Code esperando abajo):
#   29.8 "una carpeta con nuestros cuatro documentos": zoom al explorador, el puntero recorre la carpeta y los 4 archivos
#   cada archivo se abre (vista previa) al nombrarlo, con su línea clave resaltada y ✓ en el explorador:
#   notas_reunion.md (34.0) · tarifas.md (35.5) · empresa.md (36.8) · propuesta_ejemplo.md (38.5, ✓ en "aprobada")
#   41–50.4 "la IA no debería adivinar…": vista quieta de los 4 archivos marcados ✓ (vuelve a notas_reunion.md, como abre v2_08)
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 50.40
CORTE = 27.30

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FLECHA_IZQ = ('<svg width="40" height="40" viewBox="0 0 30 30"><path d="M25 15H7M14 7l-8 8 8 8" fill="none" stroke="#fff" stroke-width="3.6" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>')

I_PERSONA = '<circle cx="24" cy="16" r="8"/><path d="M8 42c1.5-9 7.6-14 16-14s14.5 5 16 14"/>'
I_HOTEL = ('<path d="M9 42V15l15-8 15 8v27"/><path d="M4 42h40"/><path d="M20 42v-9h8v9"/>'
           '<path d="M16 20h3M29 20h3M16 27h3M29 27h3"/>')
I_PIN = '<path d="M24 43s-13-12.2-13-22a13 13 0 0 1 26 0c0 9.8-13 22-13 22z"/><circle cx="24" cy="21" r="5"/>'
I_CAMA = '<path d="M5 38V11M5 31h38v7M43 31v-7a6 6 0 0 0-6-6H21v13"/><circle cx="13" cy="23" r="4"/>'
I_WEB = '<rect x="5" y="8" width="38" height="31" rx="4"/><path d="M5 16h38"/><path d="M10 12h.1M14 12h.1M18 12h.1"/><path d="M20 32l-4-4 4-4M28 24l4 4-4 4"/>'
I_AGENTE = ('<path d="M8 9h32a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H22l-9 7v-7H8a3 3 0 0 1-3-3V12a3 3 0 0 1 3-3z"/>'
            '<path d="M24 14l1.8 4.2L30 20l-4.2 1.8L24 26l-1.8-4.2L18 20l4.2-1.8z"/>')
I_AUTO = '<circle cx="12" cy="12" r="5"/><circle cx="36" cy="36" r="5"/><path d="M17 12h11a8 8 0 0 1 0 16H20a8 8 0 0 0 0 16"/>'
I_CAL = '<rect x="7" y="10" width="34" height="31" rx="5"/><path d="M7 19h34M16 6v8M32 6v8"/>'
I_CAL_OK = I_CAL + '<path d="M17 30l5 5 9-9"/>'
I_MONEDAS = ('<ellipse cx="20" cy="12" rx="12" ry="5"/><path d="M8 12v8c0 2.8 5.4 5 12 5s12-2.2 12-5v-8"/>'
             '<path d="M8 20v8c0 2.8 5.4 5 12 5"/><path d="M37 26v15M31 35l6 6 6-6"/>')
I_LENTO = '<path d="M13 6h22M13 42h22M16 6c0 9 16 11 16 18S16 33 16 42M32 6c0 9-16 11-16 18s16 9 16 18"/>'
I_IG = '<rect x="7" y="7" width="34" height="34" rx="10"/><circle cx="24" cy="24" r="8"/><circle cx="34" cy="14" r="1.2"/>'
I_WA = ('<path d="M24 6a18 18 0 0 0-15.4 27.3L6 42l9-2.5A18 18 0 1 0 24 6z"/>'
        '<path d="M17.5 16.5c0 8 6 14 14 14l2-4-4.5-2-2 2.2c-2.4-1.1-4.6-3.3-5.7-5.7l2.2-2-2-4.5z"/>')


def logo(px, cls=""):
    return f'<span class="e07-logo {cls}" style="width:{px}px;height:{px}px;font-size:{round(px * 0.66)}px;border-radius:{round(px * 0.26)}px">B</span>'


def av(cls, px):
    return f'<span class="e07-av {cls}" style="width:{px}px;height:{px}px">{ico(I_PERSONA, round(px * 0.56), 3.4)}</span>'


# ================================================================ encabezado (kicker + título)
KICKERS = [("e07-k0", "EL CASO"), ("e07-k1", "CASA MAREA")]
TITULOS = [("e07-t0", 'Nuestra <em>agencia</em>'), ("e07-t1", 'Un cliente <em>nuevo</em>'),
           ("e07-t2", 'El <em class="amb">problema</em>'), ("e07-t3", 'Lo que <em class="ver">quiere</em>')]
HEAD = ('<div class="e07-head"><div class="e07-kw">'
        + "".join(f'<span class="e07-k" id="{i}">{t}</span>' for i, t in KICKERS)
        + '</div><div class="e07-tw">' + "".join(f'<div class="e07-t" id="{i}">{h}</div>' for i, h in TITULOS) + '</div></div>')

# ================================================================ 1 · nuestra agencia (0–6.5)
SERV = [("Sitios web", I_WEB), ("Agentes de IA", I_AGENTE), ("Automatizaciones", I_AUTO)]
servs = "".join(f'<div class="e07-sv" id="e07-sv{k}"><span class="e07-ic">{ico(p, 44)}</span><b>{n}</b></div>' for k, (n, p) in enumerate(SERV))
AGENCIA = f'''<div class="e07-card" id="e07-ag">
  {logo(236)}
  <div class="e07-agx"><b class="e07-agn">BizzGrowth</b>
    <span class="e07-agt">Agencia de <em id="e07-em0">automatizaciones</em> e <em id="e07-em1">IA</em></span></div>
  <div class="e07-svs">{servs}</div>
</div>'''
SOCIOS = f'''<div class="e07-slot" id="e07-sl0"></div><div class="e07-slot" id="e07-sl1"></div>
<div class="e07-card e07-soc" id="e07-tu">{av("tu", 176)}<b>Tú</b></div>
<div class="e07-card e07-soc" id="e07-yo">{av("yo", 176)}<b>Yo</b></div>
<div class="e07-link" id="e07-link"><i class="e07-lk" id="e07-lk"></i><span class="e07-lkp" id="e07-lkp">socios</span></div>'''

# ================================================================ 2 · un cliente nuevo (6.5–10.3)
AG_MINI = f'''<div class="e07-card" id="e07-agm">
  {logo(132)}<b class="e07-agmn">BizzGrowth</b>
  <div class="e07-agms">{av("tu", 66)}{av("yo", 66)}<span>Tú y yo</span></div>
</div>'''
CLIENTE = f'''<div class="e07-card" id="e07-cl">
  <span class="e07-nuevo" id="e07-nuevo">CLIENTE NUEVO</span>
  <div class="e07-clr"><span class="e07-ic hotel">{ico(I_HOTEL, 104, 3)}</span>
    <div class="e07-clx"><b class="e07-cln">Casa Marea</b><span class="e07-cls" id="e07-cls">Hotel Boutique</span></div></div>
</div>
<span class="e07-fl" id="e07-fl">{FLECHA_IZQ}</span>'''
DETALLES = f'''<div class="e07-card e07-dt" id="e07-d0"><span class="e07-ic hotel">{ico(I_CAMA, 54)}</span><b><span class="e07-mono">14</span> habitaciones</b></div>
<div class="e07-card e07-dt" id="e07-d1"><span class="e07-ic hotel">{ico(I_PIN, 54)}</span><b>Getsemaní · Cartagena</b></div>'''


# ================================================================ 3–4 · el problema → lo que quiere
def lineas(ws, cls=""):
    return "".join(f'<i class="e07-ln {cls}" style="width:{w}%"></i>' for w in ws)


TEL_VIEJO = f'''<div class="e07-scr viejo" id="e07-scr0">
  <div class="e07-load"><i id="e07-loadf"></i></div>
  <div class="e07-ovt">Casa Marea Hotel</div>
  <div class="e07-ovm">Inicio | Habitaciones | Galería | Contacto</div>
  <div class="e07-ovimg"><span class="e07-lento" id="e07-lento">{ico(I_LENTO, 50, 3)}</span></div>
  <div class="e07-ovl">{lineas([92, 80, 88, 60])}</div>
  <div class="e07-ovb">Reservar »</div>
</div>'''
TEL_NUEVO = f'''<div class="e07-scr nuevo" id="e07-scr1">
  <div class="e07-nhero"><b>Casa Marea</b><span>Hotel boutique · Getsemaní</span></div>
  <div class="e07-nform"><i>Llegada</i><i>Salida</i></div>
  <div class="e07-nbtn">Reservar</div>
  <div class="e07-nl">{lineas([86, 64])}</div>
  <span class="e07-nwa">{ico(I_WA, 30, 3.4)}</span>
</div>'''
WEB = f'''<div class="e07-card e07-pc" id="e07-w">
  <div class="e07-ph"><span class="e07-ic amb" id="e07-wic">{ico(I_WEB, 50)}</span>
    <div class="e07-phx"><b class="e07-sw"><span class="a" id="e07-wa">Web antigua</span><span class="b" id="e07-wb">Web nueva</span></b>
    <span class="e07-sub e07-sw"><span class="a" id="e07-wsa">~6 años · lenta en celular</span><span class="b" id="e07-wsb">rápida en celular</span></span></div></div>
  <div class="e07-tel"><div class="e07-telf">{TEL_VIEJO}{TEL_NUEVO}</div></div>
</div>'''
cals = "".join(f'<span class="e07-cal" id="e07-cal{k}"><span class="v0">{ico(I_CAL, 82, 3)}</span><span class="v1">{ico(I_CAL_OK, 82, 3)}</span></span>'
               for k in range(10))
RESERVAS = f'''<div class="e07-card e07-pc" id="e07-r">
  <div class="e07-ph"><span class="e07-ic amb" id="e07-ric">{ico(I_CAL, 50)}</span>
    <div class="e07-phx"><b class="e07-sw"><span class="a" id="e07-ra">Reservas</span><span class="b" id="e07-rb">Reservas directas</span></b>
    <span class="e07-sub e07-sw"><span class="a" id="e07-rsa">de cada 10</span><span class="b" id="e07-rsb">en su propia web</span></span></div>
    <div class="e07-big e07-sw"><span class="a amb" id="e07-r70"><span class="e07-mono">~70<span class="e07-pct">%</span></span><small>por Booking</small></span>
      <span class="b ver" id="e07-rok"><span class="e07-okc">{CHECK}</span><small>sin intermediario</small></span></div></div>
  <div class="e07-cals">{cals}</div>
  <div class="e07-sw e07-legw"><div class="e07-leg a" id="e07-leg"><span class="e07-lg0"><i></i>Booking</span><span class="e07-lg1"><i></i>Directas</span></div>
    <div class="e07-leg b" id="e07-leg2"><span class="e07-lg2"><i></i>Directas</span></div></div>
</div>'''
COMISIONES = f'''<div class="e07-card e07-pc" id="e07-c">
  <div class="e07-sw e07-cw">
    <div class="a" id="e07-ca">
      <div class="e07-ph"><span class="e07-ic amb">{ico(I_MONEDAS, 50)}</span>
        <div class="e07-phx"><b>Comisiones</b><span class="e07-sub">por cada reserva de Booking</span></div></div>
      <div class="e07-c18"><span class="e07-mono amb" id="e07-c18">~18<span class="e07-pct">%</span></span>
        <span class="e07-coins">{"".join(f'<i class="e07-coin" id="e07-coin{k}">$</i>' for k in range(3))}</span></div>
    </div>
    <div class="b" id="e07-cb">
      <div class="e07-ph"><span class="e07-ic">{ico(I_AGENTE, 50)}</span>
        <div class="e07-phx"><b>Agente de IA</b><span class="e07-sub">contesta sus redes</span></div></div>
      <div class="e07-redes">
        <span class="e07-red ig" id="e07-ig">{ico(I_IG, 40, 3.4)}<b>Instagram</b></span>
        <span class="e07-red wa" id="e07-wap">{ico(I_WA, 40, 3.4)}<b>WhatsApp</b></span>
      </div>
    </div>
  </div>
</div>'''
SLOTS3 = "".join(f'<div class="e07-slot e07-s3" id="e07-s3{k}"></div>' for k in range(3))

GRAF = f'''{HEAD}
<div class="e07-l" id="e07-L1">{AGENCIA}{SOCIOS}</div>
<div class="e07-l" id="e07-L2">{AG_MINI}{CLIENTE}{DETALLES}</div>
<div class="e07-l" id="e07-L3">{SLOTS3}{WEB}{RESERVAS}{COMISIONES}</div>'''

# ================================================================ VS Code (27.30–50.40): el mismo de v2_08
ARCH = [("em", "empresa.md"), ("nr", "notas_reunion.md"), ("pe", "propuesta_ejemplo.md"), ("ta", "tarifas.md")]
ARBOL = arbol("ar", [(0, n, f) for f, n in ARCH])
for f, n in ARCH:   # ✓ al final de cada fila (aparece cuando ella nombra el archivo)
    viejo = f'<span>{n}</span></div>'
    assert ARBOL.count(viejo) == 1
    ARBOL = ARBOL.replace(viejo, f'<span>{n}</span><i class="e07-ok" id="ok-{f}">{ci("check")}</i></div>')

# línea clave de cada archivo (se resalta al abrirlo)
CLAVE = {"nr": [1], "ta": [8, 9], "em": [3], "pe": [1]}
EDITORES = ""
for f, n in ARCH:
    ed = md_editor(f"ed{f}", leer(n).rstrip("\n"))
    for k in CLAVE[f]:
        viejo = f'id="ed{f}-L{k}"><span class="ln">{k}</span><span>'
        assert ed.count(viejo) == 1, (f, k)
        ed = ed.replace(viejo, f'id="ed{f}-L{k}"><span class="ln">{k}</span><span class="e07-key" id="sub-{f}{k}">')
    EDITORES += f'<div class="e07-ed" id="e07-ed-{f}">{ed}</div>'
EDITOR = f'<div class="e07-wm" id="e07-wm">{WATERMARK}</div>{EDITORES}'
# vista previa (un clic en el explorador): una sola pestaña, en cursiva, que cambia de archivo
TABS = "".join(tab(n, True, f"tb-{f}").replace('class="v-tab on"', 'class="v-tab on e07-pv"', 1) for f, n in ARCH)

ENTRADA = ('<div class="ccin" id="in"><div class="ccin-b"><span class="ccg">❯</span> <span class="caret e07-ca" id="in-c0"></span>'
           '<span class="ccg">Try "how does &lt;filepath&gt; work?"</span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')
FLOW = f'<div id="flow">{cc_banner()}{ENTRADA}</div>'
VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=470).replace("<em>zsh</em>", "<em>claude</em>", 1)
assert "<em>claude</em>" in VS
VS = VS.replace('<div class="v-tabs">', '<div class="v-tabs e07-vacio" id="e07-tabs">', 1)

PANTALLA = pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>' + CURSOR("cur"))

CUERPO = escena("s1", 0, CORTE, GRAF, grafica=True) + escena("s2", CORTE, round(DUR - CORTE, 2), PANTALLA)

CSS_PROPIO = r'''
/* ======================= gráfica ======================= */
.e07-l { position: absolute; inset: 0; }
.e07-mono { font-family: var(--mono); font-weight: 700; letter-spacing: -.03em; }
.e07-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 32px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 26px 50px -22px rgba(52, 58, 150, .26); }
.e07-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 32px; }
.e07-ic { width: 96px; height: 96px; flex: none; border-radius: 26px; background: #eceeff; color: #5a63e8; display: grid; place-items: center; }
.e07-ic.amb { background: #fbf0df; color: #d98a1c; }
.e07-ic.ver { background: #e3f1ea; color: #3f8f6b; }
.e07-ic.hotel { background: #e2f3f6; color: #2b7a8c; }
.e07-ic svg, .e07-fl svg, .e07-okc svg, .e07-red svg, .e07-nwa svg, .e07-lento svg, .e07-av svg { display: block; }
.amb { color: #d98a1c; } .ver { color: #3f8f6b; }
.e07-logo { display: grid; place-items: center; flex: none; background: linear-gradient(135deg, #8f9dff, #5bd0ff); color: #06070b;
  font-family: var(--font); font-weight: 800; letter-spacing: -.04em; line-height: 1; box-shadow: 0 18px 34px -16px rgba(91, 120, 255, .65); }
.e07-av { display: grid; place-items: center; border-radius: 50%; flex: none; }
.e07-av.tu { background: #eceeff; color: #5a63e8; }
.e07-av.yo { background: #e2f3f6; color: #2b7a8c; }
/* encabezado */
.e07-head { position: absolute; left: 96px; top: 54px; }
.e07-kw { position: relative; height: 56px; }
.e07-k { position: absolute; left: 0; top: 0; display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 999px;
  background: #eceeff; color: #4a52c9; font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; opacity: 0; }
#e07-k0 { opacity: 1; }
.e07-tw { position: relative; margin-top: 16px; height: 110px; }
.e07-t { position: absolute; left: 0; top: 0; font: 800 104px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; opacity: 0; }
#e07-t0 { opacity: 1; }
.e07-t em { font-style: normal; color: #5a63e8; } .e07-t em.amb { color: #d98a1c; } .e07-t em.ver { color: #3f8f6b; }
/* 1 · agencia */
#e07-ag { left: 96px; top: 272px; width: 1728px; height: 388px; padding: 0 56px; display: flex; align-items: center; gap: 54px; }
.e07-agx { display: flex; flex-direction: column; gap: 18px; }
.e07-agn { font: 800 124px/1 var(--font); letter-spacing: -.045em; color: var(--ink); }
.e07-agt { font: 700 46px var(--font); letter-spacing: -.02em; color: #4b5060; white-space: nowrap; }
.e07-agt em { --p: 0; font-style: normal; color: #5a63e8; background: linear-gradient(#5a63e8, #5a63e8) no-repeat 0 100% / calc(var(--p) * 1%) 5px;
  padding-bottom: 4px; }
.e07-svs { margin-left: auto; display: flex; flex-direction: column; gap: 18px; }
.e07-sv { display: flex; align-items: center; gap: 20px; opacity: 0; }
.e07-sv .e07-ic { width: 78px; height: 78px; border-radius: 22px; }
.e07-sv b { font: 800 36px var(--font); letter-spacing: -.025em; white-space: nowrap; }
#e07-sl0, #e07-tu { left: 96px; top: 700px; width: 520px; height: 290px; }
#e07-sl1, #e07-yo { left: 860px; top: 700px; width: 520px; height: 290px; }
.e07-soc { display: flex; align-items: center; gap: 40px; padding: 0 56px; opacity: 0; }
.e07-soc b { font: 800 96px/1 var(--font); letter-spacing: -.04em; }
.e07-link { position: absolute; left: 616px; top: 700px; width: 244px; height: 290px; display: grid; place-items: center; }
.e07-lk { position: absolute; left: 0; right: 0; top: 143px; height: 5px; border-radius: 3px; background: #5a63e8; transform: scaleX(0); }
.e07-lkp { position: relative; padding: 14px 26px; border-radius: 999px; background: #5a63e8; color: #fff; font: 800 36px var(--font);
  letter-spacing: -.01em; opacity: 0; box-shadow: 0 0 0 8px #f6f3ec; }
/* 2 · cliente nuevo */
#e07-agm { left: 96px; top: 272px; width: 520px; height: 388px; padding: 40px 44px; display: flex; flex-direction: column; gap: 22px; opacity: 0; }
.e07-agmn { font: 800 62px/1 var(--font); letter-spacing: -.04em; }
.e07-agms { margin-top: auto; display: flex; align-items: center; gap: 12px; }
.e07-agms .e07-av + .e07-av { margin-left: -22px; box-shadow: 0 0 0 5px #fff; }
.e07-agms span:last-child { margin-left: 10px; font: 800 36px var(--font); color: #4b5060; }
.e07-fl { position: absolute; left: 618px; top: 426px; width: 80px; height: 80px; border-radius: 50%; background: #1e2229; display: grid;
  place-items: center; z-index: 4; opacity: 0; box-shadow: 0 0 0 7px #f6f3ec; }
#e07-cl { left: 700px; top: 272px; width: 1124px; height: 388px; padding: 40px 52px; opacity: 0; }
.e07-nuevo { display: inline-flex; padding: 10px 22px; border-radius: 999px; background: #e3f1ea; color: #2f7a58; font: 800 26px var(--font);
  letter-spacing: .14em; }
.e07-clr { margin-top: 34px; display: flex; align-items: center; gap: 44px; }
.e07-clr .e07-ic { width: 170px; height: 170px; border-radius: 44px; }
.e07-clx { display: flex; flex-direction: column; gap: 14px; }
.e07-cln { font: 800 118px/1 var(--font); letter-spacing: -.045em; white-space: nowrap; }
.e07-cls { font: 700 48px var(--font); letter-spacing: -.02em; color: #2b7a8c; opacity: 0; }
.e07-dt { top: 700px; height: 200px; display: flex; align-items: center; gap: 30px; padding: 0 44px; opacity: 0; }
.e07-dt .e07-ic { width: 104px; height: 104px; border-radius: 28px; }
.e07-dt b { font: 800 50px var(--font); letter-spacing: -.03em; white-space: nowrap; }
#e07-d0 { left: 96px; width: 560px; } #e07-d1 { left: 700px; width: 680px; }
/* 3–4 · problema / lo que quiere */
#e07-s30, #e07-w { left: 96px; top: 272px; width: 560px; height: 718px; }
#e07-s31, #e07-r { left: 700px; top: 272px; width: 1124px; height: 388px; }
#e07-s32, #e07-c { left: 700px; top: 700px; width: 680px; height: 290px; }
.e07-s3 { opacity: 0; }
.e07-pc { padding: 34px 40px; opacity: 0; }
.e07-ph { display: flex; align-items: center; gap: 26px; }
.e07-ph .e07-ic { width: 92px; height: 92px; border-radius: 26px; }
.e07-phx { display: flex; flex-direction: column; gap: 6px; min-width: 0; }
.e07-phx > b { font: 800 50px/1.05 var(--font); letter-spacing: -.035em; white-space: nowrap; }
.e07-sub { font: 600 28px var(--font); color: #6b7078; white-space: nowrap; }
/* textos que cambian en su sitio: .a (problema) → .b (lo que quiere) */
.e07-sw { position: relative; display: grid; }
.e07-sw > .a, .e07-sw > .b { grid-area: 1 / 1; }
.e07-sw > .b { opacity: 0; }
/* teléfono */
.e07-tel { margin-top: 30px; display: flex; justify-content: center; }
.e07-telf { position: relative; width: 300px; height: 520px; border-radius: 44px; border: 12px solid #1e2229; background: #1e2229; overflow: hidden;
  box-shadow: 0 24px 40px -24px rgba(30, 34, 41, .55); }
.e07-scr { position: absolute; inset: 0; border-radius: 32px; overflow: hidden; padding: 30px 18px 18px; }
.e07-scr.viejo { background: #ebe6da; font-family: "Serif", serif; color: #5d564a; }
.e07-load { position: absolute; left: 0; right: 0; top: 0; height: 7px; background: #d8d1c2; }
.e07-load i { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; background: #d98a1c; transform-origin: 0 50%; transform: scaleX(.12); }
.e07-ovt { font-size: 30px; line-height: 1.05; text-align: center; color: #4e4639; }
.e07-ovm { margin-top: 10px; font-size: 12.5px; text-align: center; color: #3554a5; text-decoration: underline; white-space: nowrap; letter-spacing: -.02em; }
.e07-ovimg { margin-top: 16px; height: 170px; border: 2px solid #c9c0ae; display: grid; place-items: center;
  background: repeating-linear-gradient(45deg, #d6cebe 0 10px, #ddd6c8 10px 20px); }
.e07-lento { width: 78px; height: 78px; border-radius: 50%; background: rgba(255, 255, 255, .85); color: #d98a1c; display: grid; place-items: center; }
.e07-ovl { margin-top: 16px; display: flex; flex-direction: column; gap: 9px; }
.e07-ln { display: block; height: 9px; border-radius: 5px; background: #cbc3b3; }
.e07-ovb { margin: 16px auto 0; width: max-content; padding: 6px 14px; border: 2px outset #bdb4a2; background: #ddd5c4; font-size: 17px; color: #4e4639; }
.e07-scr.nuevo { background: #fff; padding: 0; opacity: 0; font-family: var(--font); }
.e07-nhero { height: 210px; padding: 34px 20px 0; background: linear-gradient(160deg, #5bd0ff, #2b7a8c 75%); color: #fff;
  display: flex; flex-direction: column; justify-content: flex-end; padding-bottom: 22px; }
.e07-nhero b { font: 800 38px/1 var(--font); letter-spacing: -.03em; }
.e07-nhero span { margin-top: 6px; font: 600 15px var(--font); opacity: .9; }
.e07-nform { margin: 18px 16px 0; display: flex; gap: 10px; }
.e07-nform i { flex: 1; font-style: normal; padding: 10px 10px; border-radius: 10px; border: 2px solid #e4e1da; font: 600 15px var(--font); color: #6b7078; }
.e07-nbtn { margin: 12px 16px 0; padding: 14px 0; border-radius: 12px; background: #3f8f6b; color: #fff; text-align: center; font: 800 22px var(--font); }
.e07-nl { margin: 18px 16px 0; display: flex; flex-direction: column; gap: 9px; }
.e07-nl .e07-ln { background: #ebe8e1; }
.e07-nwa { position: absolute; right: 14px; bottom: 14px; width: 56px; height: 56px; border-radius: 50%; background: #3f8f6b; color: #fff;
  display: grid; place-items: center; box-shadow: 0 8px 16px -6px rgba(63, 143, 107, .7); }
/* reservas */
#e07-r .e07-ph { height: 100px; }
.e07-big { margin-left: auto; }
.e07-big > span { display: flex; flex-direction: column; align-items: flex-end; }
.e07-big .e07-mono { font-size: 96px; line-height: .95; }
.e07-big small { font: 700 28px var(--font); white-space: nowrap; }
#e07-r70 { opacity: 0; }
.e07-okc { width: 92px; height: 92px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }
.e07-okc svg { width: 52px; height: 52px; }
.e07-cals { margin-top: 44px; display: flex; gap: 22px; }
.e07-cal { position: relative; width: 82px; height: 82px; color: #b9b2a5; opacity: 0; }
.e07-cal > span { position: absolute; inset: 0; }
.e07-cal .v1 { opacity: 0; color: #3f8f6b; }
.e07-legw { margin-top: 26px; }
.e07-leg { display: flex; font: 800 30px var(--font); opacity: 0; }
.e07-lg2 { color: #3f8f6b; } .e07-lg2 i { background: #3f8f6b; }
.e07-pct { margin-left: .06em; }
.e07-leg span { display: flex; align-items: center; gap: 12px; }
.e07-leg i { width: 22px; height: 22px; border-radius: 7px; }
.e07-lg0 { width: 728px; color: #d98a1c; } .e07-lg0 i { background: #d98a1c; }
.e07-lg1 { color: #8a8478; } .e07-lg1 i { background: #b9b2a5; }
/* comisiones → agente */
.e07-cw { height: 100%; }
.e07-c18 { margin-top: 18px; display: flex; align-items: center; gap: 30px; }
#e07-c18 { font-size: 92px; line-height: 1; opacity: 0; }
.e07-coins { position: relative; width: 200px; height: 90px; }
.e07-coin { position: absolute; top: 18px; width: 54px; height: 54px; border-radius: 50%; background: #e2a535; color: #fff; font: 800 28px var(--font);
  font-style: normal; display: grid; place-items: center; box-shadow: inset 0 -4px 0 rgba(0, 0, 0, .12); opacity: 0; }
#e07-coin0 { left: 0; } #e07-coin1 { left: 66px; } #e07-coin2 { left: 132px; }
.e07-chat { position: absolute; left: 0; top: 116px; width: 300px; display: flex; flex-direction: column; gap: 10px; }
.e07-bub { padding: 14px 16px; border-radius: 18px; display: flex; flex-direction: column; gap: 8px; opacity: 0; }
.e07-bub.in { width: 230px; background: #f1ede4; border-bottom-left-radius: 6px; }
.e07-bub.out { width: 250px; margin-left: 50px; background: #5a63e8; border-bottom-right-radius: 6px; }
.e07-bub .e07-ln { height: 10px; background: #cdc6b8; } .e07-bub .e07-ln.w { background: rgba(255, 255, 255, .75); }
.e07-redes { margin-top: 28px; display: flex; gap: 20px; }
.e07-red { display: flex; align-items: center; gap: 14px; padding: 14px 26px 14px 18px; border-radius: 20px; border: 2px solid #ebe5da;
  background: #fff; opacity: 0; }
.e07-red b { font: 800 36px var(--font); letter-spacing: -.02em; }
.e07-red.ig { color: #b04a86; } .e07-red.wa { color: #2f8a57; }
.e07-red b { color: var(--ink); }

/* ======================= VS Code (igual que v2_08) ======================= */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow { position:relative; }
#v-term .ccin-h { font-size:13px; }
#v-term .e07-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; display:inline-block; }
.e07-ed, .e07-wm { position:absolute; inset:0; overflow:hidden; }
.e07-ed { display:none; }
#v .v-tab.e07-pv { font-style: italic; display:none; }
#v .v-tabs.e07-vacio { background:#1f1f1f; border-bottom-color:transparent; }
.ar-f.e07-hov { background:#2a2d2e; }
.ex-sec.e07-hov { background:#2a2d2e; }
.ar-f > span { flex: 1; }
#v .ar.e07-grupo { border-radius:6px; box-shadow: inset 0 0 0 2px #3f8f6b; background: rgba(63,143,107,.10); }
.e07-ok { font-style:normal; width:16px; height:16px; margin-right:12px; border-radius:50%; background:#3f8f6b; color:#fff;
  display:grid; place-items:center; opacity:0; flex:none; }
.e07-ok .ci { font-size:12px; font-weight:700; }
/* línea clave: banda de comun4 (.hl) + subrayado de oro que se dibuja (--p de 0 a 100) */
.e07-key { --p:0; background: linear-gradient(#e2a535,#e2a535) no-repeat 0 100% / calc(var(--p) * 1%) 2px; padding-bottom:1px; }
'''

escribir("v2_07_agencia", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
