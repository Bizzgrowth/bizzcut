import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 05 · El pedido al orquestador (bloque 5 del guion, 04:00–06:00) · misma sesión que 04 (11:48).
# VS Code: brief_hotel.md arriba, Claude Code abajo (panel restaurado). Se escribe el pedido (texto exacto del guion, una idea
# por línea con Shift+Enter) → marcas en el orden de "Fíjate en tres cosas": cada tarea con SU carpeta (terracota) →
# "tres agentes a la vez" (salvia) → "Antes de lanzarlos, muéstrame el plan" (dorado) → "pásale todo a un revisor" →
# Enter → clic real en "Maximize Panel Size" → Read ×2 + Bash(find entrega) → el plan real de run1 (acortado): intro →
# tabla de los tres agentes (zoom sostenido, recuadro fila por fila) → Fase 2: revisor → "Lo que les voy a indicar de
# entrada" (la idea "para que los tres agentes no los resuelvan cada uno a su manera") → "¿Lo lanzo así?" → se escribe "Dale."
import html as H
import runpy

_C = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "04_proyecto.py"), run_name="d5_comun")
globals().update({k: v for k, v in _C.items() if not k.startswith("__")})

DUR = 88
HORA = "11:48"

# ---------------------------------------------------------------- caja del prompt: el pedido por líneas, con sus tramos marcables
ETIQ = {3: [("lb-car", "car", "1 tarea · 1 carpeta"), ("lb-vez", "vez", "a la vez")], 4: [("lb-oro", "oro", "el plan antes")],
        5: [("lb-rev", "rev", "revisor")]}


def tramo(tid, txt, marca):
    tw = f'<span class="tw" id="tw-{tid}">{H.escape(txt)}</span>'
    return f'<span class="pz pz-{marca}" id="mk-{tid}">{tw}</span>' if marca else tw


LINEAS = {1: [("1", PEDIDO[0], None)], 2: [("2", PEDIDO[1], None)], 3: TRAMOS3, 4: [("4", PEDIDO[3], "oro")],
          5: [("5a", "Cuando terminen, ", None), ("5r", "pásale todo a un revisor", "rev"),
              ("5b", " que compare los tres entregables con el brief y me diga si algo no cuadra.", None)]}
assert "".join(t for _, t, _ in LINEAS[5]) == PEDIDO[4]


def linea_in(k):
    lb = ""
    if k in ETIQ:
        lb = '<span class="lbw">' + "".join(f'<span class="lb lb-{c}" id="{i}">{t}</span>' for i, c, t in ETIQ[k]) + '</span>'
    return (f'<div class="tr w pw pl h" id="pl-{k}" style="padding-left:2ch;text-indent:-2ch">{"❯ " if k == 1 else "  "}'
            + "".join(tramo(*x) for x in LINEAS[k]) + f'<span class="caret h" id="ck-{k}"></span>{lb}</div>')


ENTRADA = entrada("".join(linea_in(k) for k in range(1, 6))
                  + f'<div class="tr h" id="in-dale">❯ <span class="tw" id="tw-dale">{DALE}</span><span class="caret"></span></div>')

SPIN = spin_block(["Thinking…", "Reading…", "Planning…"])
TRANS = ('<div id="flow"><div class="fbox" id="fbox"></div>' + banner() + usuario("u1", PEDIDO) + LEE + plan() + SPIN + ENTRADA + '</div>')

TABS = tab("tb-br", "brief_hotel.md") + TABS_R
EDITOR = editor_md("br", "brief_hotel.md", BRIEF)
VS = armar_vs(arbol(abierta=True, clases={"x-br": "act"}), EDITOR, TABS, TRANS, modo="rest")

cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CURSOR("cur")))

COL = {"car": "#d9653b", "tar": "#d9653b", "vez": "#3f8f6b", "oro": "#e2a535", "rev": "#2b7a8c"}


def rgba(hexc, a):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return f"rgba({r},{g},{b},{a})"


CSS_PZ = ""
for k, c in COL.items():
    a = {"oro": .34, "car": .20, "tar": .09}.get(k, .14)
    bar = "transparent" if k == "tar" else c
    CSS_PZ += (f".pz-{k} {{ background-image: linear-gradient({bar},{bar}), linear-gradient({rgba(c, a)},{rgba(c, a)}); }}\n"
               f".lb-{k} {{ background: {c}; }}\n")

CSS = CSS_COMUN + """
.term .w.pw { width: 92ch; }
.cc-in { margin-top: 0; }
.pz { --p: 0; background-repeat: no-repeat; background-position: 0 100%, 0 0;
      background-size: calc(var(--p) * 1%) 2px, calc(var(--p) * 1%) 100%; padding-bottom: 2px; }
.pz-oro { background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%; }
.pz.b { font-weight: 700; }
.pl { position: relative; }
.lbw { position: absolute; left: calc(100% + 2ch); top: 50%; transform: translateY(-50%); text-indent: 0;
       display: flex; flex-direction: column; align-items: flex-start; gap: 4px; }
.lb { display: inline-block; font: 700 10px/15px var(--font); color: #fff; padding: 0 8px; border-radius: 8px;
      letter-spacing: .02em; opacity: 0; white-space: nowrap; }
""" + CSS_PZ

escribir("05_pedido_plan", DUR, cuerpo, css_extra=CSS)
