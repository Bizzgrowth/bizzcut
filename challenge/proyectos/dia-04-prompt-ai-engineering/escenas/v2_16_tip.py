import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_16 · Tip: que la IA mejore tu prompt · tramo 463.00–486.20 del montaje · 23.20 s · Esquina de Dayanne: TR (toda la escena)
#  Gráfica (0–2.75, fondo liso): el rótulo "Tip" con su bombillo, que se enciende con "tipsazo" (1.38). Corte seco.
#  VS Code oscuro (2.75–23.20), el mismo de v2_10/v2_14, con CLAUDE.md abierto y Claude Code en una sesión NUEVA:
#    3.70  se escribe la primera frase del prompt EXACTO de v4_run5 ("Escribe un mensaje de seguimiento…")
#    9.40  la segunda frase, tramo a tramo con su voz, resaltada en oro mientras se escribe; zoom sostenido (hasta 14.5)
#   14.55  Enter → spinner → Bash(ls -la; grep…) → Bash(cat CLAUDE.md …) → 15.95 la respuesta real de v4_run5, acortada
#   17.84  "identificar información que aún falta": zoom a "Lo que necesito saber" (Canal · Cuándo se envía · Quién firma ·
#          ¿Tú o usted?)
#   20.45  "organizar tus instrucciones y mejora esa solicitud": se sube por la terminal hasta "Tu prompt mejorado" y se
#          marcan sus huecos ([día], [canal], [nombre], [tú/usted], [Opcional:]); quieta desde ~22 hasta el final
import json

from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 23.20
CORTE = 2.75
AQUI = os.path.dirname(os.path.abspath(__file__))
E = H.escape

# ================================================================ datos reales (corridas v4: MAPA_V2.md, sección "⚠️ v4")
PROMPT_REAL = json.load(open(os.path.join(AQUI, "..", "capturas", "corridas", "v4_prompts.json"), encoding="utf-8"))["v4_run5"]
RUN5 = open(os.path.join(AQUI, "..", "capturas", "corridas", "v4_run5.txt"), encoding="utf-8").read()
# el prompt, partido en los tramos que ella va diciendo (unidos dan el texto exacto)
TRAMOS = ["Escribe un mensaje de seguimiento para Valentina por si no nos responde la propuesta esta semana. ",
          "Antes de ejecutar esta tarea, ", "mejora mi prompt ", "y dime qué información necesitas para hacerlo correctamente."]
assert "".join(TRAMOS) == PROMPT_REAL, "el prompt debe ser exactamente v4_run5"


def real(*trozos):
    """Cada trozo mostrado tiene que estar tal cual en la respuesta real (se acorta, no se inventa)."""
    for t in trozos:
        assert t in RUN5, "no está en v4_run5: " + t


# ---- respuesta real de v4_run5, acortada (capturas/corridas/v4_run5.txt)
INTRO = ("Revisé <code>notas_reunion.md</code> y la propuesta en <code>propuestas/propuesta-casa-marea.html</code>, "
         "así que ya tengo el contexto.")
real("Revisé `notas_reunion.md` y la propuesta en `propuestas/propuesta-casa-marea.html`, así que ya tengo el contexto.")

HUECOS = ["[día]", "[canal]", "[nombre]", "[tú/usted]", "[Opcional:]"]
_hk = iter(range(1, len(HUECOS) + 1))


def hueco(t):
    return f'<b class="e16-hu" id="hu{next(_hk)}">{E(t)}</b>'


CITA = [  # párrafos del bloque citado (se quitan párrafos y frases enteras, no se cambian)
    ("Escribe un mensaje de seguimiento para Valentina Ríos (gerente general de Casa Marea Hotel Boutique) por si no responde a "
     f"la propuesta que le enviamos el 30 de octubre de 2026. Se enviaría el {hueco(HUECOS[0])} por {hueco(HUECOS[1])} "
     f"y lo firma {hueco(HUECOS[2])}."),
    "<b>Objetivo:</b> que agende la llamada de 20 minutos con su socio o que nos diga si tiene dudas.",
    (f"<b>Tono:</b> cercano y directo, tratándola de {hueco(HUECOS[3])}. "
     "Que sea corto, sin presionar y sin repetir toda la propuesta."),
    (f"<b>Entrega:</b> el mensaje listo para copiar. {hueco(HUECOS[4])} "
     "un segundo mensaje más breve por si tampoco responde al primero."),
]
real("> Escribe un mensaje de seguimiento para Valentina Ríos (gerente general de Casa Marea Hotel Boutique) por si no responde a la propuesta que le enviamos el 30 de octubre de 2026. Se enviaría el **[día]** por **[canal]** y lo firma **[nombre]**.",
     "> **Objetivo:** que agende la llamada de 20 minutos con su socio o que nos diga si tiene dudas.",
     "> **Tono:** cercano y directo, tratándola de **[tú/usted]**. Que sea corto, sin presionar y sin repetir toda la propuesta.",
     "> **Entrega:** el mensaje listo para copiar. **[Opcional:]** un segundo mensaje más breve por si tampoco responde al primero.")

LISTA = [  # (título, una línea real recortada; <i> = cursiva del Markdown real)
    ("Canal:", "¿WhatsApp o correo? <i>Propongo WhatsApp, corto y en 4 o 5 líneas.</i>"),
    ("Cuándo se envía:", "<i>propongo el martes 3 de noviembre en la mañana.</i>"),
    ("Quién firma:", "¿Cuál de los dos y con qué nombre?"),
    ("¿Tú o usted?", "<i>Propongo tú, como en la propuesta.</i>"),
    ("Llamada:", "¿le damos dos horarios concretos o le preguntamos cuándo puede?"),
    ("Fecha límite:", "¿le mencionamos que necesitamos la aprobación a más tardar el 6 de noviembre?"),
    ("Su socio:", "¿sabemos cómo se llama?"),
    ("Lo que pasó después del envío:", "¿se mandó hoy y por qué medio?"),
    ("Segundo mensaje:", "¿quieres también uno de respaldo?"),
]
for k, (t, x) in enumerate(LISTA, 1):
    real(f"{k}. **{t}**")
real("¿WhatsApp o correo? *Propongo WhatsApp, corto y en 4 o 5 líneas", "*propongo el martes 3 de noviembre en la mañana.*",
     "¿Cuál de los dos y con qué nombre?", "*Propongo tú, como en la propuesta.*",
     "¿le damos dos horarios concretos o le preguntamos cuándo puede?",
     "¿le mencionamos que necesitamos la aprobación a más tardar el 6 de noviembre", "¿sabemos cómo se llama?",
     "¿se mandó hoy y por qué medio?", "¿quieres también uno de respaldo")
CIERRE = "Cuando me respondas, escribo el mensaje."
real(CIERRE, "## Tu prompt mejorado", "## Lo que necesito saber")

# herramientas reales (comandos acortados; se omite el tercer Bash, que solo extraía texto de la propuesta);
# 11 y 241 = líneas reales de cada salida en v4_run5.jsonl
B1 = ("ls -la; grep -ril \"valentina\" .", 'total 32\n     <span class="ccg">… +10 lines (ctrl+o to expand)</span>')
B2 = ("cat CLAUDE.md empresa.md notas_reunion.md tarifas.md; …",
      '# BizzGrowth · Guía para trabajar con nosotros\n     <span class="ccg">… +240 lines (ctrl+o to expand)</span>')
real('ls -la; grep -ril \\"valentina\\" .', "cat CLAUDE.md empresa.md notas_reunion.md tarifas.md; ls propuestas",
     "# BizzGrowth · Guía para trabajar con nosotros")

RESP = (f'<div class="e16-p" id="a-in">{INTRO}</div>'
        '<div class="e16-h" id="h-pm">Tu prompt mejorado</div>'
        '<div class="e16-cita" id="cita">' + "".join(f'<div class="e16-cp" id="cp{k}">{p}</div>' for k, p in enumerate(CITA, 1)) + '</div>'
        '<div class="e16-h" id="h-ln">Lo que necesito saber</div>'
        '<div class="e16-ls" id="ls">'
        + "".join(f'<div class="e16-q" id="q{k}"><span class="e16-n">{k}.</span><span><b>{E(t)}</b> {x}</span></div>'
                  for k, (t, x) in enumerate(LISTA, 1))
        + '</div>'
        f'<div class="e16-p e16-ci" id="a-ci">{CIERRE}</div>')

# ================================================================ gráfica "Tip"
BOMBILLO = '''<svg class="e16-bsvg" width="200" height="200" viewBox="0 0 64 64" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path id="e16-bfill" d="M32 10c-9.4 0-17 7.3-17 16.4 0 6 3.2 10.4 6.9 13.6 1.7 1.5 2.6 3.4 2.6 5.5V47h15v-1.5c0-2.1.9-4 2.6-5.5
    3.7-3.2 6.9-7.6 6.9-13.6C49 17.3 41.4 10 32 10z" fill="#fff" stroke="#1e2229" stroke-width="3.4"/>
  <path d="M25 52.5h14M27.5 58h9" stroke="#1e2229" stroke-width="3.4"/>
  <path d="M28 47V36.5c0-2.2 1.8-4 4-4s4 1.8 4 4V47" stroke="#1e2229" stroke-width="2.6" opacity=".5"/>
</svg>'''
RAYOS = "".join(f'<i class="e16-ray" style="transform:rotate({a}deg)"></i>' for a in (-80, -40, 0, 40, 80))
GRAF = f'''<div class="e16-tip" id="e16-tip">
  <div class="e16-bulb" id="e16-bulb"><span class="e16-glow" id="e16-glow"></span><span class="e16-rays" id="e16-rays">{RAYOS}</span>{BOMBILLO}</div>
  <div class="e16-tt">
    <span class="e16-k">DÍA 4 · PROMPT ENGINEERING</span>
    <b class="e16-big" id="e16-big">Tip</b>
    <span class="e16-sub" id="e16-sub">Que la IA <em>mejore tu prompt</em></span>
  </div>
</div>'''

# ================================================================ VS Code oscuro (igual que v2_10/v2_14), sesión nueva
ARBOL = arbol("ar", [(0, "propuestas/", "pr"), (1, "propuesta-casa-marea.html", "cm"), (1, "propuesta-puente-norte.html", "pn"),
                     (0, "CLAUDE.md", "cl"), (0, "empresa.md", "em"), (0, "notas_reunion.md", "nr"),
                     (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
assert 'class="ar-f" id="ar-cl"' in ARBOL
ARBOL = ARBOL.replace('class="ar-f" id="ar-cl"', 'class="ar-f e16-act" id="ar-cl"', 1)   # el archivo abierto en el editor
TABS = tab("CLAUDE.md", True, "tb-cl") + tab("notas_reunion.md", False, "tb-nr")
EDITOR = f'<div class="e16-ed">{md_editor("ed", leer("CLAUDE.md").rstrip(chr(10)))}</div>'

PIEZAS = (f'<span class="tw" id="p0">{E(TRAMOS[0])}</span><span class="e16-oro" id="oro">'
          + "".join(f'<span class="tw" id="p{k}">{E(t)}</span>' for k, t in enumerate(TRAMOS[1:], 1)) + '</span>')
ENTRADA = (f'<div class="ccin e16-in" id="in"><div class="ccin-b e16-inb"><span class="ccg e16-pr">❯</span>'
           f'<span class="e16-txt" id="in-txt"><span class="caret e16-ca" id="in-c0"></span>'
           f'<span id="in-ph" class="ccg">Try "how does &lt;filepath&gt; work?"</span>'
           f'{PIEZAS}<span class="caret e16-ca e16-oc" id="in-c"></span></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')

SPIN = (f'<div class="e16-spin h" id="spl">{spinner("sp", "Pondering…")}'
        ' <span class="ccg">(esc to interrupt)</span></div>')


def usuario(uid, texto):
    """Mensaje del usuario ya enviado (fondo gris), con sangría colgante como el CLI; la frase del tip, en oro suave."""
    a, b = E(TRAMOS[0]), E("".join(TRAMOS[1:]))
    assert texto == TRAMOS[0] + "".join(TRAMOS[1:])
    return (f'<div class="ccu e16-u h" id="{uid}"><span class="ccg">❯</span>'
            f'<span class="e16-ut">{a}<span class="e16-oro2" id="oro2">{b}</span></span></div>')


FLOW = ('<div id="flow">' + cc_banner()
        + usuario("u1", PROMPT_REAL)
        + cc_tool("b1", "Bash", *B1)
        + cc_tool("b2", "Bash", *B2)
        + cc_txt("ans", RESP)
        + SPIN + ENTRADA + "</div>")

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=470).replace("<em>zsh</em>", "<em>claude</em>", 1)
assert "<em>claude</em>" in VS
PANTALLA = pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>')

CUERPO = (escena("s1", 0, CORTE, GRAF, grafica=True)
          + escena("s2", CORTE, round(DUR - CORTE, 2), PANTALLA + nota_desc("pdesc")))

CSS_PROPIO = r"""
/* ======================= gráfica "Tip" ======================= */
.e16-tip { position:absolute; left:0; right:0; top:0; bottom:0; display:flex; align-items:center; justify-content:center; gap:84px;
  padding-top:40px; }
.e16-bulb { position:relative; width:390px; height:390px; flex:none; border-radius:104px; background:#fff; border:2px solid #ebe5da;
  display:grid; place-items:center; box-shadow:0 2px 0 rgba(30,34,41,.03), 0 40px 70px -30px rgba(176,137,58,.5); }
.e16-bsvg { position:relative; z-index:2; display:block; margin-top:-6px; }
.e16-glow { position:absolute; left:50%; top:46%; width:220px; height:220px; margin:-110px 0 0 -110px; border-radius:50%;
  background:radial-gradient(circle, rgba(226,165,53,.55) 0%, rgba(226,165,53,0) 70%); opacity:0; z-index:1; }
.e16-rays { position:absolute; left:50%; top:46%; width:0; height:0; z-index:1; opacity:0; }
.e16-ray { position:absolute; left:-5px; top:-150px; width:10px; height:32px; border-radius:5px; background:#e2a535;
  transform-origin:5px 150px; }
.e16-tt { display:flex; flex-direction:column; align-items:flex-start; }
.e16-k { display:inline-flex; padding:13px 28px; border-radius:999px; background:#eceeff; color:#4a52c9;
  font:800 28px var(--font); letter-spacing:.14em; white-space:nowrap; }
.e16-big { font:800 300px/300px var(--font); letter-spacing:-.05em; color:var(--ink); margin:6px 0 38px -12px; height:300px; }
.e16-sub { font:700 60px/1.1 var(--font); letter-spacing:-.02em; color:#5b6070; white-space:nowrap; }
.e16-sub em { font-style:normal; color:#1e2229; background:linear-gradient(transparent 64%, rgba(226,165,53,.42) 64%); padding:0 6px; }
/* ======================= VS Code (igual que v2_10/v2_14) ======================= */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow { position:relative; will-change:transform; }
#v-term .ccin-h { font-size:13px; }
.e16-inb { display:flex; gap:1ch; }
.e16-pr { flex:none; }
.e16-txt { flex:1; white-space:pre-wrap; }
.e16-oc { display:none; }
#v-term .e16-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; display:inline-block; }
#v-term .e16-ca.e16-oc { display:none; }
.e16-ed { position:absolute; inset:0; overflow:hidden; }
.ar-f.e16-act { background:#37373d; }
.e16-u { display:flex; gap:1ch; }
.e16-u.h { display:none; }
.e16-u > .ccg { flex:none; }
.e16-ut { flex:1; white-space:pre-wrap; }
#v-term .ccu { margin:10px 0 6px; }
#v-term .cct { margin-top:10px; }
#v-term .ccx { line-height:22px; margin-top:10px; }
#v-term .ccx code { color:#b9a6ff; }
.e16-spin { margin-top:10px; display:flex; gap:6px; align-items:center; }
.e16-spin.h { display:none; }
#spl .sgw { width:12px; height:22px; } #spl .sg { font-size:17px; line-height:22px; }
/* la frase del tip: el fondo de oro avanza con cada tecla; al terminar, subrayado y letra clara */
.e16-oro { --a:.30; background:rgba(226,165,53,var(--a)); -webkit-box-decoration-break:clone; box-decoration-break:clone;
  padding:1px 0 3px; box-shadow: inset 0 -3px 0 rgba(226,165,53,var(--u, 0)); }
.e16-oro2 { background:rgba(226,165,53,.16); -webkit-box-decoration-break:clone; box-decoration-break:clone; color:#f3dfb4; }
/* respuesta (Markdown del CLI: títulos en negrita, cita con barra, lista numerada) */
.e16-p { white-space:normal; }
.e16-h { margin-top:14px; font-weight:700; color:#ffffff; }
.e16-cita { margin-top:8px; }
.e16-cp { position:relative; padding-left:3ch; color:#d4d4d4; white-space:normal; }
.e16-cp + .e16-cp { margin-top:8px; }
.e16-cp::before { content:""; position:absolute; left:6px; top:-4px; bottom:-4px; width:3px; background:#5a5a5a; }
.e16-cp code { color:#b9a6ff; }
.e16-hu { position:relative; color:#ffffff; border-radius:3px; background:rgba(226,165,53,var(--h, 0));
  box-shadow: 0 0 0 2px rgba(226,165,53,calc(var(--h, 0) * 2)); -webkit-box-decoration-break:clone; box-decoration-break:clone; }
.e16-ls { margin-top:8px; width:fit-content; }
.e16-q { position:relative; display:flex; gap:1ch; white-space:nowrap; }
.e16-q + .e16-q { margin-top:2px; }
.e16-q::before { content:""; position:absolute; left:-10px; right:-12px; top:-1px; bottom:-1px; border-radius:4px;
  background:rgba(226,165,53,.16); box-shadow: inset 3px 0 0 #e2a535; opacity:var(--q, 0); }
.e16-q > * { position:relative; }
.e16-n { color:#d4d4d4; }
.e16-q i { font-style:italic; color:#c8c8c8; }
.e16-q b { color:#ffffff; }
.e16-ci { margin-top:12px; }
/* nota de la descripción: abajo a la derecha (arriba a la derecha está Dayanne) */
#pdesc { top:auto; bottom:40px; right:40px; opacity:1; }
"""

escribir("v2_16_tip", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
