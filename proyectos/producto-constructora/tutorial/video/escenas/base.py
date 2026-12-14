# Tutorial extendido de Bizzgrowth Constructora (16:9, voz real de Dayanne, una sola toma continua).
# Reutiliza las piezas aprobadas del tutorial de Bizzgrowth CRM (tutorial-crm/video/escenas: Safari, Terminal, VS Code,
# Claude Code, resaltes y rótulos v3) y el teléfono/WhatsApp del video de producto de Constructora.
# Tiempos: el video = la voz desplazada LEAD s (aire inicial). Cada escena cubre una ventana [t0, t1) del video y sus
# palabras van en PAL con tiempos relativos a la escena: w("palabra", k) = inicio de la k-ésima palabra que empieza así.
import json
import os
import sys

CRM = "/home/dikay/Documentos/bizzcut/proyectos/tutorial-crm/video/escenas"
sys.path.insert(0, CRM)
AQUI_T = os.path.dirname(os.path.abspath(__file__))
RAIZ_T = os.path.dirname(AQUI_T)            # tutorial/video
TUT = os.path.dirname(RAIZ_T)               # tutorial/
os.chdir(RAIZ_T)
from v3_comun import *  # noqa: E402,F401,F403
import v3_comun as _v3  # noqa: E402

LEAD = 0.5
FECHA_T = "lun 14 dic"
ESC = json.load(open(os.path.join(RAIZ_T, "escenas.json"), encoding="utf-8"))   # nombre → [t0, t1] (video)
PALABRAS = json.load(open(os.path.join(RAIZ_T, "palabras.json"), encoding="utf-8"))  # [[ini, fin, texto]] (video)
FAV_H = '<img src="assets/favicon_horizonte.svg" style="width:14px;height:14px;border-radius:3px" alt=""/>'
FAV_M = '<img src="assets/favicon_medina.svg" style="width:14px;height:14px;border-radius:3px" alt=""/>'
E = 1.25


def L(v):
    """CSS px de la captura (zoom 125 %) → px lógicos de la página."""
    return round(v * E, 1)


def ventana(nombre):
    t0, t1 = ESC[nombre]
    return t0, t1


def duracion_t(nombre):
    t0, t1 = ventana(nombre)
    return round(round((t1 - t0) * 30) / 30, 4)


AYUDA_W = r"""
const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → su final. */
function w(q, k = 1, fin = false) {
  const qq = _n(q); let c = 0;
  const exacta = PAL.some((p) => _n(p[2]) === qq);   // si la palabra existe tal cual, solo cuenta esa (no «si» → «simulador»)
  for (const p of PAL) { const n = _n(p[2]); if (exacta ? n === qq : n.startsWith(qq)) { c++; if (c === k) return fin ? p[1] : p[0]; } }
  throw new Error("palabra no encontrada: " + q + " #" + k);
}
const wf = (q, k = 1) => w(q, k, true);
"""


def escribir_t(nombre, cuerpo, css="", js=None):
    """Escribe <nombre>.html: cabecera de tiempos (palabras de su ventana) + ayudas + escenas/<nombre>.anim.js."""
    t0, t1 = ventana(nombre)
    dur = duracion_t(nombre)
    pal = [[round(a - t0, 3), round(b - t0, 3), x] for a, b, x in PALABRAS if a >= t0 - 0.05 and a < t1]
    cab = (f"const DUR = {dur};\nconst PAL = {json.dumps(pal, ensure_ascii=False)};\n"
           "const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];\n")
    anim = "\n".join(open(os.path.join(CRM, f), encoding="utf-8").read() for f in ("_ayuda.js", "v3_ayuda.js"))
    cuerpo_js = open(os.path.join(AQUI_T, nombre + ".anim.js"), encoding="utf-8").read()
    if "JS_PREV_AQUI;" in cuerpo_js:
        from sesion import JS_PREV
        cuerpo_js = cuerpo_js.replace("JS_PREV_AQUI;", JS_PREV)
    for k, v in (js or {}).items():
        cuerpo_js = cuerpo_js.replace(k, v)
    anim += AYUDA_W + cuerpo_js
    open(os.path.join(AQUI_T, nombre + ".js"), "w", encoding="utf-8").write(cab + anim)
    escribir(nombre, dur, cuerpo, CSS_BASE + CSS3 + css)
    return dur


def safari_t(sid, dominio, capas, favicon=None, hora="15:40", menubar_id="m"):
    return (menubar(menubar_id, "Safari", SAFARI_MENUS, fecha=FECHA_T, hora=hora)
            + f'<div class="app" id="{sid}-app">{safari(sid, dominio, capas, favicon=favicon)}</div>')


# ---------------------------------------------------------------- el clon real (raíz actual del repositorio en GitHub)
import comun as _comun  # noqa: E402
_comun.RAIZ_REPO = [("d", ".github"), ("d", "agente-ia"), ("d", "backend"), ("d", "bitacora-obra"), ("d", "contratos"), ("d", "docs"),
                    ("d", "e2e"), ("d", "frontend-crm"), ("d", "meta-simulador"), ("d", "ops"), ("d", "scripts"),
                    ("f", ".dockerignore"), ("f", ".env.example"), ("f", ".gitattributes"), ("f", ".gitignore"), ("f", ".gitleaks.toml"),
                    ("f", "AVISOS-DE-TERCEROS.md"), ("f", "CONTRIBUTING.md"), ("f", "docker-compose.yml"), ("f", "instalar.sh"),
                    ("f", "LICENSE"), ("f", "README.md"), ("f", "SECURITY.md")]
CARPETA = "BIZZGROWTH-CONSTRUCTORA"
README_C = open(os.path.join(RAIZ_T, "assets", "README_actual.md"), encoding="utf-8").read().splitlines()
GH_URL_C = "github.com/Bizzgrowth/bizzgrowth-constructora"


def arbol_c(extra=(), sel=None):
    return arbol_repo(extra=extra, sel=sel, carpeta=CARPETA)


def vs_c(arbol_html, editor_html, tabs_html, trans_html=None, modo="rest"):
    if trans_html:
        trans_html = trans_html.replace("dayanne@MacBook-Pro bizzgrowth-crm %", "dayanne@MacBook-Pro bizzgrowth-constructora %")
    return armar_vs(arbol_html, editor_html, tabs_html, trans_html, modo=modo).replace("<span>ai-challenge</span>", "<span>bizzgrowth-constructora</span>")


# ---------------------------------------------------------------- capturas del panel (menú lateral de 370 px lógicos)
def cap3(cid, ruta, oculto=False, extra="", alto=None, fijo=None):
    """Captura real dentro del área de página de Safari. fijo: la captura normal de la misma pantalla, cuyo menú lateral
    y barra de migas quedan quietos mientras la página baja."""
    return capa(cid, ruta, oculto=oculto, alto=alto, extra=extra, fijo=fijo, lado=370, barra=76)


def hl(rid, x, y, w_, h_):
    """Resalte en coordenadas lógicas de la captura (1536 de ancho)."""
    return resalte(rid, x, y, w_, h_)


# el PDF real del presupuesto aprobado en la prueba (página 1, 200 ppp), como lo muestra Safari: hoja de 900 px a 318, 24
PDF_IMG = "assets/pdf_medina_p0136.png"   # copia fija: capturar.js recorta los PNG de capturas/m
PDF_LOGO_HL = (365, 64, 412, 132)          # logo + nombre de la empresa en la cabecera del PDF
