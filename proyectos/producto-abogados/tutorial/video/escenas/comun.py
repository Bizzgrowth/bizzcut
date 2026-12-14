# Tutorial de Bizzgrowth Abogados (16:9, voz continua de Dayanne). Mismas piezas aprobadas del tutorial del CRM (v3):
# pantallas de Mac reales a pantalla completa (Safari, Terminal, VS Code con Claude Code), capturas reales al 125 %.
#
# Tiempos: voz/voz.json (whisper) alineado con voz/texto.md. Los índices de palabra son GLOBALES (los del texto, ver
# escenas/cortes.json). En el JS de cada escena, t(i) / tf(i) = inicio / fin de la palabra i en el tiempo de la escena.
import json
import os
import sys

CRM = "/home/dikay/Documentos/bizzcut/proyectos/tutorial-crm"
# Este archivo también se llama comun: se aparta un momento para que v3_comun cargue el comun del tutorial del CRM.
_YO = sys.modules.pop("comun", None)
sys.path.insert(0, os.path.join(CRM, "voz"))
sys.path.insert(0, os.path.join(CRM, "video", "escenas"))
import comun as _crm  # noqa: E402
from v3_comun import *  # noqa: E402,F401,F403
from alinear import alinear, palabras_de_texto  # noqa: E402
sys.modules["_comun_crm"] = _crm
if _YO is not None:
    sys.modules["comun"] = _YO
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)                                  # tutorial/video
TUT = os.path.dirname(RAIZ)                                   # tutorial/
REPO_AB = os.path.join(TUT, "..", "repo")
VOZ_DIR = os.path.join(TUT, "voz")
CRM_ESC = os.path.join(CRM, "video", "escenas")
LEAD = 0.5          # silencio antes de la voz
COLA = 1.0          # aire al final
FECHA_T = "lun 14 dic"
GH_AB = "github.com/Bizzgrowth/bizzgrowth-abogados"
FAV_VEGA = '<img src="assets/vega.svg" style="width:14px;height:14px;border-radius:3px" alt=""/>'
FAV_RC = '<img src="assets/marca-restrepo.svg" style="width:14px;height:14px;border-radius:3px" alt=""/>'
SIM_FAV = ('<svg width="14" height="14" viewBox="0 0 16 16"><circle cx="8" cy="8" r="8" fill="#25d366"/>'
           '<path d="M4.6 11.6l.6-2.1A3.6 3.6 0 1 1 6.6 11z" fill="#fff"/></svg>')


def _texto():
    return open(os.path.join(VOZ_DIR, "texto.md"), encoding="utf-8").read()


def _voz_json():
    for n in ("voz.json", "voz_propia.json"):
        f = os.path.join(VOZ_DIR, n)
        if os.path.exists(f):
            return json.load(open(f))
    raise SystemExit("falta voz/voz.json")


_PAL = None


def palabras():
    """[[ini, fin, palabra]] de cada palabra del texto (índice global), en segundos de la VOZ."""
    global _PAL
    if _PAL is None:
        ref = palabras_de_texto(_texto())
        vj = _voz_json()
        w = [[a, b, t.strip()] for sg in vj for a, b, t, _ in sg["w"]]
        par, _ = alinear(ref, w, vj[-1]["e"])
        _PAL = [[round(a, 3), round(b, 3), ref[i][2]] for i, (a, b) in enumerate(par)]
    return _PAL


def voz_dur():
    import subprocess
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                          os.path.join(VOZ_DIR, "voz.mp3")]).decode())


def cortes():
    """{nombre: (inicio en el video, duración)}: cada escena empieza a mitad del silencio antes de su primera palabra."""
    pal = palabras()
    lista = json.load(open(os.path.join(AQUI, "cortes.json")))
    ini = []
    for k, (nombre, i0) in enumerate(lista):
        if k == 0:
            ini.append(0.0)
        else:
            a = pal[i0 - 1][1]; b = pal[i0][0]
            ini.append(round(round((LEAD + (a + b) / 2) * 30) / 30, 4))
    fin_total = round(round((LEAD + voz_dur() + COLA) * 30) / 30, 4)
    out = {}
    for k, (nombre, _) in enumerate(lista):
        f = ini[k + 1] if k + 1 < len(lista) else fin_total
        out[nombre] = (ini[k], round(f - ini[k], 4))
    return out


def escribir_t(nombre, cuerpo, css=""):
    """Escribe <nombre>.html (cwd = video/) con la cabecera de tiempos (palabras globales en el tiempo de la escena)
    + _ayuda.js y v3_ayuda.js del tutorial del CRM + escenas/<nombre>.anim.js."""
    s0, dur = cortes()[nombre]
    pal = [[round(LEAD + a - s0, 3), round(LEAD + b - s0, 3), x] for a, b, x in palabras()]
    mr = os.path.join(AQUI, "medidas.json")
    MR = json.load(open(mr)) if os.path.exists(mr) else {}
    cab = (f"const VOZ0 = 0, DUR = {dur};\nconst PAL = {json.dumps(pal, ensure_ascii=False)};\nconst MR = {json.dumps(MR)};\n"
           "const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];\n")
    anim = "\n".join(open(os.path.join(d, f), encoding="utf-8").read()
                     for d, f in ((CRM_ESC, "_ayuda.js"), (CRM_ESC, "v3_ayuda.js"))
                     + ((AQUI, "ab_ayuda.js"),) * ("URLS(" in open(os.path.join(AQUI, nombre + ".anim.js"), encoding="utf-8").read())
                     + ((AQUI, nombre + ".anim.js"),))
    open(os.path.join(AQUI, nombre + ".js"), "w", encoding="utf-8").write(cab + anim)
    escribir(nombre, dur, cuerpo, CSS_BASE + CSS3 + css)
    return dur


def dur_de(nombre):
    return cortes()[nombre][1]


def safari_t(sid, dominio, capas, favicon=None, hora="9:12", menubar_id="m"):
    return (menubar(menubar_id, "Safari", SAFARI_MENUS, fecha=FECHA_T, hora=hora)
            + f'<div class="app" id="{sid}-app">{safari(sid, dominio, capas, favicon=favicon)}</div>')


# ---------------------------------------------------------------- VS Code con el repo de Bizzgrowth Abogados
RAIZ_AB = [("d", ".github"), ("d", "agente-ia"), ("d", "backend"), ("d", "contratos"), ("d", "docs"), ("d", "e2e"),
           ("d", "frontend-crm"), ("d", "meta-simulador"), ("d", "ops"), ("d", "scripts"), ("f", ".dockerignore"),
           ("f", ".env.example"), ("f", ".gitignore"), ("f", ".gitleaks.toml"), ("f", "AVISOS-DE-TERCEROS.md"),
           ("f", "CONTRIBUTING.md"), ("f", "docker-compose.yml"), ("f", "instalar.sh"), ("f", "LICENSE"), ("f", "README.md"),
           ("f", "SECURITY.md")]


def arbol_ab(extra=(), sel=None):
    _crm.RAIZ_REPO[:] = RAIZ_AB
    return arbol_repo(extra=extra, sel=sel, carpeta="BIZZGROWTH-ABOGADOS")


def readme_ab(n=None):
    l = open(os.path.join(REPO_AB, "README.md"), encoding="utf-8").read().splitlines()
    return l[:n] if n else l


def vs_ab(arbol, editor, tabs, panel=None, modo="sin"):
    v = armar_vs(arbol, editor, tabs, panel, modo=modo)
    return v.replace("<span>ai-challenge</span>", "<span>bizzgrowth-abogados</span>")
