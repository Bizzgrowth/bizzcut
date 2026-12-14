# Escena 12 · VS Code oscuro con la terminal integrada viva: correr un script y ver la salida con resultado resaltado.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 10
CODIGO = [
    '<span class="k">import</span> csv',
    '',
    '<span class="k">def</span> <span class="a">total_por_mes</span>(ruta):',
    '    meses = {}',
    '    <span class="k">with</span> open(ruta) <span class="k">as</span> f:',
    '        <span class="k">for</span> fila <span class="k">in</span> csv.DictReader(f):',
    '            mes = fila[<span class="s">"fecha"</span>][:7]',
    '            meses[mes] = meses.get(mes, 0) + float(fila[<span class="s">"monto"</span>])',
    '    <span class="k">return</span> meses',
    '',
    'resumen = total_por_mes(<span class="s">"ventas.csv"</span>)',
    '<span class="k">for</span> mes, total <span class="k">in</span> resumen.items():',
    '    print(<span class="s">f"{mes}  ${total:,.0f}"</span>)',
]
ED = '<div class="code">' + "".join(f'<div class="cl"><span class="ln">{i + 1}</span><span>{c}</span></div>' for i, c in enumerate(CODIGO)) + '</div>'
TAB = f'<div class="v-tab on"><i class="ci ic-html">&#x{CI["file-code"]};</i>informe.py{ci("close")}</div>'
TERM = terminal_vivo("vt", carpeta="informe-ventas", fs=12.5, oscuro=True)
escribir("12_vscode", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Code", VSCODE_MENUS, fecha="lun 9 nov")
    + f'<div class="app">{vscode("v", explorer("folder", ["informe.py", "ventas.csv"], "INFORME-VENTAS"), ED, TAB, panel_html=TERM, panel_h=290, title="informe-ventas", oscuro=True)}</div>'
    + CURSOR("cur"))))
