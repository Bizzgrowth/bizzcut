# VS Code + Claude Code para el tutorial (patrón del Día 3: transcript en el panel maximizado).
import html as H
from comun import *  # noqa: F403
from componentes import CI, ci, tl_, RULE  # noqa: E402

CI.update({"markdown": "eb1d"})
G = '<span class="gr">'
OK = '<span class="dot ok">●</span>'
MD_IC = ci("markdown", "ic-md")
FILE_IC = ci("file", "ic-f")
CHEV_D = f'<span class="tws">{ci("chev-r")}</span>'
JSON_IC = '<i class="ic-js">{}</i>'

CSS_VS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ic-md { color: #519aba; font-size: 15px !important; } .ic-f { color: #8a8a8a; font-size: 15px !important; }
.ic-js { font: 700 11px var(--mono); color: #cbcb41; width: 16px; text-align: center; font-style: normal; }
.v-tab { position: relative; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 4px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc .ci { font-size: 12px; } .bc-s { display: inline-flex; padding: 0 1px; color: #8a8a8a; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; right: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; white-space: pre; }
.ml .t { flex: 1; min-width: 0; overflow: hidden; margin-right: 106px; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.ml.del { background: #ffe1e1; } .ml.add { background: #dcf5e1; }
.md-h { color: #0451a5; font-weight: 700; } .md-b { font-weight: 700; } .md-l { color: #a31515; } .md-c { color: #8a8a8a; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; background: #fff; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
.term .w { white-space: pre-wrap; width: 150ch; padding-left: 2ch; text-indent: -2ch; overflow-wrap: anywhere; }
.dfr { color: #b42318; } .dfa { color: #1a7f37; }
.dl-del { background: #ffebe9; } .dl-add { background: #e6ffec; }
"""


def fila(fid, nivel, icono, nombre, extra=""):
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}">{icono}<span class="ex-n">{nombre}</span></div>'


CARPETAS = [".github", "apps", "docs", "infra", "packages", "scripts"]
ARCHIVOS = [".dockerignore", ".gitignore", ".gitleaks.toml", ".pre-commit-config.yaml", "biome.json", "CONTRIBUTING.md",
            "LICENSE", "NOTICE", "package-lock.json", "package.json", "README.md", "SECURITY.md", "tsconfig.base.json"]


def icono(n):
    return MD_IC if n.endswith(".md") else JSON_IC if n.endswith(".json") else FILE_IC


def arbol(raiz="BIZZGROWTH-ARM", extra_archivos=(), sel=None):
    filas = "".join(fila(f"x-{i}", 0, CHEV_D, n) for i, n in enumerate(CARPETAS))
    arch = sorted(list(ARCHIVOS) + list(extra_archivos), key=lambda s: s.lower().lstrip("."))
    arch = [a for a in arch if a.startswith(".")] + [a for a in arch if not a.startswith(".")]
    filas += "".join(fila("x-" + a.replace(".", "_"), 0, icono(a), a, " f" + (" sel" if a == sel else "")) for a in arch)
    return (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
            f'<div class="ex-sec on">{ci("chev-d")}<b>{raiz}</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
            f'<div class="ex-tree">{filas}</div>'
            f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


def md_linea(x):
    e = H.escape(x)
    if x.startswith("#"):
        return f'<span class="md-h">{e}</span>'
    if x.startswith("!["):
        return f'<span class="md-l">{e}</span>'
    if x.startswith("<"):
        return f'<span class="md-c">{e}</span>'
    return e.replace("**", "")


def editor_texto(eid, ruta_bc, nombre, lineas, ic=MD_IC, fmt=md_linea, clases=None):
    clases = clases or {}
    filas = "".join(f'<div class="ml {clases.get(i + 1, "")}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span><span class="t">{fmt(x)}</span></div>'
                    for i, x in enumerate(lineas))
    mini = "".join(f'<i style="width:{min(len(x), 150) * .6:.1f}px"></i>' for x in lineas)
    bc = "".join(f'<span>{p}</span><span class="bc-s">{ci("chev-r")}</span>' for p in ruta_bc)
    return (f'<div class="ed2" id="{eid}"><div class="bc">{bc}<span class="bc-f">{ic}{nombre}</span></div>'
            f'<div class="ed-view"><div class="mdc" id="{eid}-code">{filas}</div><div class="mm">{mini}</div></div></div>')


def tab(tid, nombre, ic=MD_IC):
    return (f'<div class="v-tab on" id="{tid}">{ic}<span>{nombre}</span><i class="ci tx">&#x{CI["close"]};</i></div>'
            f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')


# ---------------------------------------------------------------- Claude Code
def dot(i):
    return f'<span class="dot run" id="{i}">●</span>'


def w(html, cls="", tid=""):
    return tl_(html, ("w " + cls).strip(), tid)


def herramienta(gid, nombre, arg, resultado_lineas, did=None):
    d = dot(did) if did else OK
    res = "".join(tl_(("  " + G + "└</span>  " if i == 0 else "     ") + r, "", f"{gid}-r{i}") for i, r in enumerate(resultado_lineas))
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'{d} <b>{nombre}</b>({arg})', "", f"{gid}-1")
            + f'<div class="h" id="{gid}-res">{res}</div></div>')


_Q = {" ": "0000", "█": "1111", "▐": "0101", "▌": "1010", "▛": "1110", "▜": "1101", "▝": "0100", "▘": "1000", "▀": "1100", "▄": "0011"}
_ARTE = [" ▐▛███▛█ ", "▝▜██████▀", " ▝▝   ▝▝ "]


def banner(version="2.1.310", ruta="~/Documents/bizzgrowth-arm"):
    rects = ""
    for f, linea in enumerate(_ARTE):
        for c, ch in enumerate(linea):
            q = _Q[ch]
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                if q[k] == "1":
                    rects += f'<rect x="{2 * c + dx}" y="{2 * f + dy}" width="1.06" height="1.06"/>'
    svg = f'<svg class="cl-svg" viewBox="0 0 18 6" preserveAspectRatio="none" shape-rendering="crispEdges" fill="#d77757">{rects}</svg>'
    gr = '<span style="color:#666">'
    return (tl_("") + tl_(f'<span class="cl-logo">{svg}</span>{" " * 11}<b>Claude Code</b> {gr}v{version}</span>')
            + tl_(f'{" " * 11}{gr}Opus 5.5 · Claude Pro</span>') + tl_(f'{" " * 11}{gr}{ruta}</span>'))


def caja_prompt(ask_id, texto):
    return ('<div id="t-inw">' + tl_("")
            + input_box(f'❯ <span class="tw" id="{ask_id}">{texto}</span><span class="caret"></span>', "t-in") + '</div>')
