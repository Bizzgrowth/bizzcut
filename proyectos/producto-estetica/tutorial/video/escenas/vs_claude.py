# VS Code con Claude Code para los pasos 5 a 9: la MISMA sesión del paso 3 (su historial queda arriba), el explorador con la
# carpeta marca-serena/ (logo, tonos y la foto de la carta), visor de imágenes de VS Code y los pedidos de la voz con lo que
# Claude hizo de verdad en el clon local (archivos y salidas reales: video/salida/serena_*.log y git diff del clon).
import os, sys, re, runpy; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F401,F403

M03 = runpy.run_path(os.path.join(AQUI, "03_instalar.py"), run_name="m03")
SAL = os.path.join(RAIZ, "salida")


def ya_hecho(html):
    """Bloques de una escena anterior, ya terminados: todo visible, puntos en verde (el error del paso 3 queda en rojo)."""
    html = html.replace(' class="h"', "").replace('class="h" ', "")
    html = html.replace('<span class="dot run" id="b1-d">', '<span class="dot err" id="b1-d">')
    return html.replace("dot run", "dot ok")


def renombrar_ids(html, pref):
    """Los ids del historial llevan prefijo para no chocar con los de la escena nueva."""
    return re.sub(r'id="([^"]+)"', lambda m: f'id="{pref}{m.group(1)}"', html)


def dif(lineas):
    return "".join(tl_(f'      <span class="{"dif-q" if s == "-" else "dif-a"}"> {n:>3} {s} {H.escape(tx)} </span>') for n, s, tx in lineas)


def upd(gid, ruta, nombre, resumen, lineas=()):
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>Update</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  Updated <b>{nombre}</b> with {resumen}') + dif(lineas) + '</div></div>')


def log_lineas(nombre, patron, n=3):
    p = os.path.join(SAL, nombre)
    if not os.path.exists(p):
        return []
    ls = [l.strip() for l in open(p, encoding="utf-8").read().splitlines() if re.search(patron, l)]
    return ls[-n:]


# ---------------------------------------------------------------- paso 5 · la marca
P05 = ("Cambia la marca a Serena Spa, con este logo y estos tonos @marca-serena/logo-serena.svg @marca-serena/tonos-serena.png. "
       "Donde dice tratamientos, pon servicios, y quita los módulos que no voy a usar")
FE = "frontend-crm/"
B05 = (usuario("u5", [P05])
       + herramienta("r5", "Read", "marca-serena/tonos-serena.png", ["Read image (1200x530)"])
       + upd("e51", FE + "public/assets/negocio.json", "negocio.json", "16 additions and 15 removals",
             [(4, "-", '"nombre": "Aura Clínica Estética",'), (4, "+", '"nombre": "Serena Spa",'),
              (10, "+", '"/panel/leads",'), (26, "-", '"PANEL.SERVICIOS": "Tratamientos",'), (26, "+", '"PANEL.SERVICIOS": "Servicios",')])
       + upd("e52", FE + "src/styles/settings/_colors.scss", "_colors.scss", "1 addition and 1 removal",
             [(14, "-", "$marca-acento: #3b82f6;"), (14, "+", "$marca-acento: #4f6f5e;   // Serena Spa: verde eucalipto")])
       + upd("e53", FE + "src/styles/settings/_tema-estetica.scss", "_tema-estetica.scss", "9 additions and 1 removal",
             [(458, "+", ".saludo__titulo, .cabecera-pagina__titulo { font-family: 'Cormorant Garamond', Georgia, serif; }")])
       + herramienta("w5", "Write", FE + "public/assets/marca-serena.svg", ["Wrote 6 lines · y el favicon con la misma hoja"])
       + upd("e54", FE + "src/app/paginas/entrar/entrar.component.html", "entrar.component.html", "6 additions and 6 removals")
       + herramienta("b5", "Bash", "docker compose up -d --build web", ["Container bizzgrowth-crm-web-1  Started"])
       + claude_texto("x5", "Listo: el panel ya es <b>Serena Spa</b>. 12 archivos: logo y favicon, acento verde eucalipto "
                      "(texto blanco con contraste 5,6:1), títulos en Cormorant Garamond, «Tratamientos» → «Servicios» "
                      "y 10 módulos ocultos (Leads, Inventario, Documentos, Promociones…)."))

# ---------------------------------------------------------------- paso 6 · la carta, el equipo y sus horarios
P06 = ("Carga mi carta de servicios con precio, duración y paquetes @marca-serena/carta-serena.jpg. "
       "Atienden Valeria (masajes), Daniela (faciales) y Juliana (manos y pies), con el horario del pie de la carta")
_dat = log_lineas("serena_datos.log", r"^\s*\d+ (citas|señas)$") or ["33 citas", "17 señas"]
B06 = (usuario("u6", [P06])
       + herramienta("r6", "Read", "marca-serena/carta-serena.jpg", ["Read image (1600x1200)"])
       + herramienta("w6", "Write", "scripts/datos-serena.mjs", ["Wrote 460 lines: 14 servicios, 6 paquetes, 3 profesionales con su horario"])
       + herramienta("b6", "Bash", "node scripts/datos-serena.mjs", ["Servicios… Profesionales… Agenda de la IA…", " · ".join(_dat) + " · Listo."])
       + claude_texto("x6", "Cargué la carta: <b>14 servicios</b> con precio y duración, <b>6 paquetes</b> y el equipo con su horario "
                      "(lunes a viernes, y sábados de 8:00 a 14:00)."))

# ---------------------------------------------------------------- paso 7 · la asistente
P07 = "Enséñale a la asistente nuestro tono, la seña de $40.000, los cuidados de cada servicio y que lo médico pase a una persona"
B07 = (usuario("u7", [P07])
       + herramienta("w7", "Write", "scripts/ia-serena.mjs", ["Wrote 76 lines: tono, seña, 8 temas de conocimiento y la regla médica"])
       + herramienta("b7", "Bash", "node scripts/ia-serena.mjs", ["Comportamiento… Mensajes fijos… Conocimiento… Publicar…", "Listo."])
       + claude_texto("x7", "La asistente de Serena Spa ya está publicada: habla cálido y cercano, pide la seña de $40.000, "
                      "conoce los cuidados de cada servicio y pasa a una persona cualquier pregunta médica."))

# ---------------------------------------------------------------- paso 9 · salir en vivo
P09 = ("Conecta mi WhatsApp por código QR, deja lista la opción de la API oficial de Meta y activa el modelo de IA con mi clave. "
       "Hazlo sobre una base nueva, sin los datos de la clínica de ejemplo")
B09 = (usuario("u9", [P09])
       + herramienta("b91", "Bash", "./instalar.sh --completo --subred 10.84.0.0/24   <span class=\"gr\"># base nueva: proyecto serena</span>",
                     ["<b>Bizzgrowth CRM está en marcha</b>"])
       + herramienta("b92", "Bash", "./ops/evolution/conectar-numero.sh \"Serena Spa\"",
                     ["[ok] instancia creada · bandeja «Serena Spa» en Chatwoot"])
       + herramienta("b93", "Bash", "curl -sH \"apikey: $EVO_CLAVE\" localhost:8080/instance/connect/qr-02873d8f | jq -r .base64 …",
                     ["QR de vinculación en marca-serena/qr-serena.png (vence en unos segundos; se renueva solo)"])
       + claude_texto("x9", "Listo, sobre una base nueva y sin la clínica de ejemplo. Escanea el QR desde WhatsApp › Dispositivos "
                      "vinculados. Para la API oficial de Meta: CRM › Conexiones › WhatsApp. Tu clave va en <b>.env</b> → "
                      "<b>DEEPSEEK_API_KEY</b> (yo no la veo) y luego <b>docker compose --profile completo up -d --force-recreate llm agente</b>."))

HIST = {"05": "", "06": B05, "07": B05 + B06, "09": B05 + B06 + B07}
NUEVO = {"05": B05, "06": B06, "07": B07, "09": B09}
PROMPT = {"05": P05, "06": P06, "07": P07, "09": P09}


# ---------------------------------------------------------------- explorador y visor de imágenes
IMG_IC = '<i class="ci ic-img">&#x' + CI.get("file-media", "eaea") + ';</i>'
ARCH_MARCA = [("logo-serena.svg", "logo"), ("tonos-serena.png", "tonos"), ("carta-serena.jpg", "carta"), ("qr-serena.png", "qr")]


def arbol(abierta=True, sel=None, qr=False):
    a = arbol_repo(extra=[("d", "marca-serena")])
    fila = '<div class="ex-r d0" id="x-marca-serena"><span class="tws">' + ci("chev-r") + '</span><span class="ex-n">marca-serena</span></div>'
    assert fila in a
    if abierta:
        hijos = "".join(f'<div class="ex-r f1{" act" if n == sel else ""}" id="x-ms-{k}"{"" if k != "qr" or qr else " style=\'display:none\'"}>{IMG_IC}<span class="ex-n">{n}</span></div>' for n, k in ARCH_MARCA)
        a = a.replace(fila, fila.replace(ci("chev-r"), ci("chev-d")) + hijos)
    return a


def visor(vid, src, w_, h_, oculto=False, extra=""):
    """Visor de imágenes de VS Code: la imagen centrada sobre el fondo del editor (extra: recuadros sobre la imagen)."""
    st = "opacity:0;" if oculto else ""
    return (f'<div class="vimg" id="{vid}" style="{st}"><div style="position:relative;width:{w_}px;height:{h_}px">'
            f'<img src="{src}" style="width:{w_}px;height:{h_}px;display:block" alt=""/>{extra}</div></div>')


def tabs_img(activa):
    return "".join(tab(f"tb-{k}", n, icono=IMG_IC, prev=False, activa=(k == activa), oculto=(k != activa)) for n, k in ARCH_MARCA) + TABS_R


def vs_paso(paso, editor_html, tabs_html, modo="rest", sel=None, panel_h=None):
    hist = renombrar_ids(ya_hecho(M03["B"] + HIST[paso]), "h-")
    trans = cc_panel(hist + NUEVO[paso], prompt=PROMPT[paso])
    vs = armar_vs(arbol(sel=sel), editor_html, tabs_html, trans, modo=modo)
    if panel_h:
        vs = vs.replace(f'id="v-panel" style="height:{PANEL_H}px"', f'id="v-panel" style="height:{panel_h}px"', 1)
    return vs.replace("<span>ai-challenge</span>", "<span>bizzgrowth-estetica</span>")


CSS_VS = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
.url { color: #4aa3ff; text-decoration: underline; }
.dif-q, .dif-a { display: inline-block; min-width: 70ch; }
.vimg { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: #fff; }
.ic-img { color: #a074c4; font-size: 15px !important; }
.v-edc { position: relative; overflow: hidden; }
"""

FAV_AURA = '<img src="assets/fav-aura.svg" style="width:14px;height:14px" alt=""/>'
FAV_SERENA = '<img src="assets/fav-serena.svg" style="width:14px;height:14px" alt=""/>'


def alta(cid, ruta, fijo, oculto=True, extra=""):
    """Captura alta que se desplaza bajo la barra lateral quieta (tomada de la captura normal de la misma pantalla)."""
    return capa(cid, ruta, oculto=oculto, extra=extra, fijo=fijo, lado=216, barra=0)


def safari_serena(capas, dominio="localhost"):
    return safari("sf", dominio, capas, favicon=FAV_SERENA)


# ---------------------------------------------------------------- recuadros y desplazamientos medidos en las capturas
_CAJAS_P = os.path.join(AQUI, "cajas.json")
CAJAS_TODAS = json.load(open(_CAJAS_P, encoding="utf-8")) if os.path.exists(_CAJAS_P) else {}


def cj(escena_, clave):
    return tuple(CAJAS_TODAS.get(escena_, {}).get(clave, (0, 0, 10, 10)))


def scr_js(escena_):
    """<script> con los desplazamientos (SCR.clave, en lógicos) de la escena."""
    return f'<script>var SCR = {json.dumps(CAJAS_TODAS.get(escena_, {}).get("scr", {}))};</script>'
