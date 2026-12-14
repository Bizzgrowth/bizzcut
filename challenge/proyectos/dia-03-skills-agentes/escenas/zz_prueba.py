import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
from componentes import *  # noqa
from comun3 import *  # noqa
DUR = 4
arb = arbol("v", [(0, ".claude/", "cl"), (1, "skills/", "sk"), (2, "facturar/", "fa"), (3, "SKILL.md", "skm"), (0, "docs/", "docs"), (1, "contexto-inicial.md", "ctx"),
                  (0, "facturas/", "fac"), (1, "registro.csv", "reg"), (0, "CLAUDE.md", "cmd"), (0, "clientes.csv", "cli"), (0, "empresa.md", "emp"), (0, "Facturacion.md", "fmd"), (0, "tarifas.md", "tar")])
term = cc_banner() + cc_user("u1", "Factura a Clínica Sonríe la gestión de redes sociales de octubre y tres horas de soporte técnico.", False) \
    + cc_tool("t1", "Skill", "facturar", "Successfully loaded skill", False) + cc_tool("t2", "Read", "clientes.csv", "Read 7 lines", False) \
    + cc_txt("x1", "Factura emitida: <b>FOL-2026-0017</b> a Clínica Sonríe S.A.S.", False) + cc_input("in")
ed = md_editor("e", leer("tarifas.md"))
v = vscode_dk("v", arb, ed, tab("tarifas.md", True), term, panel_h=380)
L1 = f'<div class="layer" id="l1">{pantalla("c1", barra("b1") + app(v))}</div>'
L2 = f'<div class="layer" id="l2">{pantalla("c2", barra("b2", "Chrome") + app(chrome("ch", "localhost:3020", folio("fo", "dash", folio_dashboard("fo")))))}</div>'
L3 = f'<div class="layer" id="l3">{pantalla("c3", barra("b3", "Chrome") + app(chrome("ch2", "localhost:3020/facturas", folio("fo2", "fac", folio_facturas("fo2")))))}</div>'
L4 = f'<div class="layer" id="l4">{pantalla("c4", barra("b4", "Chrome") + app(chrome("ch3", "file:///Users/dayanne/Documents/Facturación - Marketing/facturas/FOL-2026-0017.html", factura("fx", **F17), "FOL-2026-0017.html", None)))}</div>'
escribir("zz_prueba", DUR, escena("s", 0, DUR, L1 + L2 + L3 + L4), css_extra=CSS3)
