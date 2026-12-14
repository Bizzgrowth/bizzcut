# La sesión de Claude Code en VS Code, de corrido (una sola conversación del paso 3 al cierre). Cada escena muestra lo
# anterior ya hecho (.prev) y anima lo suyo. Archivos y salidas reales de la adaptación hecha en tutorial/marca/
# (copia local, nunca subida): precios.json, partidas.mjs, config.js, _crm.scss, empresa.json, logo.png,
# pdf-presupuesto.ts, scripts/medina/configurar.mjs. Las salidas de los scripts salen de tutorial/registro/*.log.
import html as H
import os
import re
from base import *  # noqa: F403

REG = os.path.join(TUT, "registro")


def _log(nombre, filtro, n=4):
    p = os.path.join(REG, nombre)
    if not os.path.exists(p):
        return ["(pendiente)"]
    ls = [re.sub(r"\x1b\[[0-9;]*m", "", l.rstrip()) for l in open(p, encoding="utf-8")]
    return [H.escape(l.strip()) for l in ls if re.search(filtro, l)][:n]


def _limpio(nombre, filtro, n):
    """Líneas reales del registro sin comillas ni identificadores internos."""
    p = os.path.join(REG, nombre)
    ls = [re.sub(r"\x1b\[[0-9;]*m", "", l.strip()) for l in open(p, encoding="utf-8")]
    ls = [re.sub(r"\s*\([0-9a-f-]{36}\)", "", l).strip('",') for l in ls if re.search(filtro, l)]
    return [H.escape(l) for l in ls][:n]


def _desact():
    """Cuántas partidas de ejemplo desactivó partidas.mjs --reemplazar (del registro real)."""
    for l in _log("partidas_m2.log", r"desactivadas", 1):
        m = re.search(r"(\d+) partidas anteriores", l)
        if m:
            return m.group(1)
    return "?"


def dif(lineas):
    return "".join(tl_(f'      <span class="{"dif-q" if s == "-" else "dif-a"}"> {n:>3} {s} {H.escape(tx)} </span>') for n, s, tx in lineas)


def upd(gid, ruta, resumen, lineas=(), verbo="Update"):
    nombre = ruta.split("/")[-1]
    txt = f'Updated <b>{nombre}</b> with {resumen}' if verbo == "Update" else resumen
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'<span class="dot run" id="{gid}-d">⏺</span> <b>{verbo}</b>({ruta})')
            + f'<div class="h" id="{gid}-r">' + tl_(f'  <span class="gr">⎿</span>  {txt}') + dif(lineas) + '</div></div>')


PEDIDOS = {
    "instalar": "Instala este proyecto con Docker, con la empresa de ejemplo, el simulador de WhatsApp y el transcriptor de notas de voz",
    "precios": "@precios-pinturas-medina.txt Reemplaza las partidas de ejemplo por estas: preparación de superficie, estuco, pintura de muros y techos, por metro cuadrado",
    "marca": "Cambia el nombre a Pinturas Medina, usa este logo @marca-medina/isotipo.svg y estos colores (#14343C, #1D6F78, #E4A63D), y pon el logo también en el PDF del presupuesto",
    "etapas": "Las etapas de venta son: contacto, visita, presupuesto enviado, aprobado y en ejecución. Al enviar un presupuesto, avísame a la hora y escríbele al cliente a los 2 y a los 5 días",
    "agente": "Escríbele al agente qué datos pedir, en qué zonas trabajamos y cómo agendar la visita",
    "conectar": "Ya estoy conforme: conecta nuestro WhatsApp real y la clave de DeepSeek",
}

RES = {}
RES["instalar"] = (
    herramienta("i-r1", "Read", "README.md", ["Read 190 lines"])
    + claude_texto("i-x1", "El transcriptor es el servicio <b>whisper</b> del perfil completo. Reviso Docker y corro el instalador con el simulador.")
    + herramienta("i-b0", "Bash", "docker --version && docker compose version", ["Docker version 28.4.0, build d8eb465", "Docker Compose version v2.39.2"])
    + herramienta("i-b1", "Bash", "./instalar.sh --completo --simulador && node scripts/horizonte/partidas.mjs && node scripts/horizonte/configurar.mjs", [
        "==> construyendo y levantando la plataforma completa", "<b>Bizzgrowth CRM está en marcha</b>",
        "Servicios: 47 partidas · Pipeline «Remodelación» · 12 leads de ejemplo"])
    + herramienta("i-b2", "Bash", "docker compose ps whisper", [
        '<span class="t-err">whisper   Restarting (1) 6 seconds ago</span>',
        '<span class="t-err">LocalEntryNotFoundError: connection timed out (Systran/faster-whisper-small)</span>'])
    + claude_texto("i-x2", "El transcriptor no arrancó: se cortó la descarga de su modelo (unos 500 MB). Lo reinicio para que la retome.")
    + herramienta("i-b3", "Bash", "docker compose --profile completo up -d whisper && docker compose logs whisper --tail 2", [
        'INFO:     Application startup complete.', 'INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)'])
    + claude_texto("i-x3", "Listo, todo en marcha:<br>"
                   "   Panel        <b>http://localhost:3000</b><br>"
                   "   Simulador    <b>http://localhost:4301</b><br>"
                   "   Chatwoot     <b>http://localhost:3010</b><br>"
                   "Usuario: el de <b>SEED_OWNER_EMAIL</b>; la contraseña está en <b>.env</b>, en <b>SEED_OWNER_PASSWORD</b>."))
RES["precios"] = (
    herramienta("p-r1", "Read", "precios-pinturas-medina.txt", ["Read 36 lines"])
    + upd("p-w1", "backend/datos/horizonte/precios.json", "Wrote 22 partidas en 7 capítulos (precio = material + mano de obra, COP)", [
        (3, "+", '"codigo": "PS02", "descripcion": "Lijado y limpieza de muros y techos",'),
        (4, "+", '"unidad": "m²", "material": 800, "mano_obra": 2700'),
        (21, "+", '"codigo": "PM01", "descripcion": "Pintura de muros en vinilo tipo 1, dos manos"')], verbo="Write")
    + upd("p-e1", "scripts/horizonte/partidas.mjs", "--reemplazar: desactiva las de ejemplo")
    + herramienta("p-b1", "Bash", "node scripts/horizonte/partidas.mjs --reemplazar", [  # partidas.mjs --reemplazar sobre la instalación de ejemplo: 47 partidas + 2 tipos de obra + la consulta inicial
        "Servicios: 50 partidas anteriores desactivadas", "Servicios: 24 creados, 0 actualizados, 1 sin cambios (de 25)."])
    + claude_texto("p-x1", f"Listo: <b>22 partidas</b> de Pinturas Medina por m² (preparación, estuco, muros, techos, fachadas, puertas y rejas); las 47 de ejemplo quedaron desactivadas."))
RES["marca"] = (
    upd("m-e1", "frontend-crm/public/config.js", "3 additions and 3 removals", [
        (10, "-", "nombre: 'Constructora Horizonte',"), (10, "+", "nombre: 'Pinturas Medina',"),
        (12, "+", "logo: 'marca/medina-isotipo.svg',"), (15, "+", "moneda: { codigo: 'COP', decimales: 0, locale: 'es-CO' },")])
    + upd("m-e2", "frontend-crm/src/styles/settings/_crm.scss", "11 additions and 11 removals", [
        (52, "-", "--crm-naranja: #ea580c;"), (52, "+", "--crm-naranja: #1d6f78;"), (57, "+", "--crm-grafito: #14343c;"),
        (60, "+", "--crm-fuente-titulos: 'Plus Jakarta Sans', 'Inter', system-ui;")])
    + upd("m-e3", "backend/datos/horizonte/empresa.json", "NIT, Bogotá, COP sin decimales e IVA 19 %", [
        (3, "+", '"nombre": "Pinturas Medina S.A.S.",'), (16, "+", '"iva_pct": 19,')])
    + herramienta("m-b1", "Bash", "npx svgexport marca-medina/isotipo.svg backend/datos/horizonte/logo.png 512:512", ["backend/datos/horizonte/logo.png  512×512"])
    + upd("m-e4", "backend/src/modulos/presupuestos-obra/pdf-presupuesto.ts", "pesos sin decimales y fecha es-CO; el logo sale de datos/horizonte/logo.png")
    + herramienta("m-b2", "Bash", "docker compose up -d --build api web", ["Container constructora-medina-api-1  Started", "Container constructora-medina-web-1  Started"])
    + claude_texto("m-x1", "Listo: panel y PDF de <b>Pinturas Medina</b>: rodillo y ola ocre, petróleo #14343C, Plus Jakarta Sans e Inter, pesos colombianos e IVA 19 %. 37 archivos."))
RES["etapas"] = (
    upd("e-w1", "scripts/medina/configurar.mjs", "Wrote 696 lines: negocio, pipeline «Pintura», recordatorios, agenda e IA", verbo="Write")
    + herramienta("e-b1", "Bash", "node scripts/medina/configurar.mjs", _limpio("configurar_m.log", r"Pipeline «|Recordatorios|Presupuesto enviado: ", 5))
    + claude_texto("e-x1", "Pipeline <b>«Pintura»</b>: Contacto › Visita › Presupuesto enviado › Aprobado › En ejecución. En «Presupuesto enviado» "
                   "te aviso a la hora y el cliente recibe seguimiento a los 2 y a los 5 días."))
RES["agente"] = (
    upd("a-e1", "scripts/medina/configurar.mjs", "las instrucciones de Lina, la asistente: qué pedir, zonas y cómo agendar", [
        (166, "+", "Pide: ambiente y medidas, si hay humedad o fisuras, color y fecha deseada."),
        (172, "+", "Zonas: Usaquén, Cedritos, Chicó, Chapinero, Suba, Niza, Chía y Cajicá."),
        (178, "+", "Ofrece la visita técnica gratis con los horarios libres del maestro.")])
    + herramienta("a-b1", "Bash", "node scripts/medina/configurar.mjs", _limpio("configurar_m.log", r"^5\. IA|conocimiento:", 2))
    + claude_texto("a-x1", "Publicado en <b>Inteligencia artificial</b>: Lina pide los datos de la obra, solo agenda en tus zonas y aparta la visita en la agenda de Wilson."))
RES["conectar"] = (
    herramienta("c-b1", "Bash", "curl -s -X POST localhost:8080/instance/create -H \"apikey: $EVO_CLAVE\" -d '{\"instanceName\":\"pinturas-medina\",\"integration\":\"WHATSAPP-BAILEYS\",\"qrcode\":true}'",
                ["Evolution: instancia «pinturas-medina» creada, esperando el QR"])
    + herramienta("c-b2", "Bash", "curl -s -H \"apikey: $EVO_CLAVE\" localhost:8080/instance/connect/pinturas-medina | jq -r .base64 | base64 -d &gt; marca-medina/qr-medina.png",
                  ["QR de vinculación en marca-medina/qr-medina.png (vence en unos segundos; se renueva solo)"])
    + claude_texto("c-x0", "Escanéalo con el celular de la empresa: <b>WhatsApp › Dispositivos vinculados › Vincular un dispositivo</b>.")
    + claude_texto("c-x1", "Mejor sobre una base limpia: reinstalo sin los datos de ejemplo (los teléfonos son inventados) y cargo solo tus partidas, marca, etapas e IA.")
    + upd("c-e1", ".env", "DEEPSEEK_API_KEY (pegada por ti en el archivo; no la escribo en el chat)", [(88, "+", "DEEPSEEK_API_KEY=sk-••••••••••••••••")])
    + claude_texto("c-x2", "DeepSeek queda como servicio principal en <b>Inteligencia artificial › Modelo y claves</b>."))

ORDEN = ["instalar", "precios", "marca", "etapas", "agente", "conectar"]


def flujo(hechos, anima, pedido, zsh=False):
    """hechos: pasos ya terminados (visibles); anima: pasos cuyo resultado se anima en esta escena (sin su pedido si ya
    estaba en hechos). pedido: paso cuyo pedido se escribe en la caja (su mensaje #u-<paso> aparece al dar Enter)."""
    out = ""
    for k in ORDEN:
        if k in hechos:
            out += f'<div class="prev">{usuario("u-" + k, [PEDIDOS[k]], oculto=False)}{RES[k]}</div>'
        elif k == pedido:
            out += usuario("u-" + k, [PEDIDOS[k]]) + (RES[k] if k in anima else "")
        elif k in anima:
            out += f'<div class="prev">{usuario("u-" + k, [PEDIDOS[k]], oculto=False)}</div>' + RES[k]
    return cc_panel(out, zsh=zsh, prompt=PEDIDOS.get(pedido, ""), ruta="~/bizzgrowth-constructora")


JS_PREV = r"""
// lo ya hecho de la sesión: visible, con sus puntos en verde (el error del transcriptor queda en rojo)
document.querySelectorAll(".prev .h").forEach((e) => e.classList.remove("h"));
document.querySelectorAll(".prev .dot.run").forEach((e) => (e.className = "dot ok"));
{ const e = document.querySelector(".prev #i-b2-d"); if (e) e.className = "dot err"; }
"""

CSS_SES = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
.dif-q, .dif-a { display: inline-block; min-width: 70ch; }
"""


def partir_pedido(html_vs, pedido_txt, corte):
    """Divide el texto de la caja en dos tramos que se escriben por separado (#tw-p1 y #tw-p2)."""
    a, b = pedido_txt[:corte], pedido_txt[corte:]
    viejo = f'<span class="tw" id="tw-p">{H.escape(pedido_txt)}</span>'
    assert viejo in html_vs, "no está la caja"
    return html_vs.replace(viejo, f'<span class="tw" id="tw-p1">{H.escape(a)}</span><span class="tw" id="tw-p2">{H.escape(b)}</span>')


EXTRA_C = [("f", "precios-pinturas-medina.txt"), ("d", "marca-medina")]
IC_TXT = f'<i class="ci ic-g">&#x{CI.get("file", "eb60")};</i>'
PRECIOS_TXT = open(os.path.join(RAIZ_T, "assets", "precios-pinturas-medina.txt"), encoding="utf-8").read().splitlines()


def arbol_marca(sel=None, abierta=False):
    """Explorador con la lista de precios y la carpeta marca-medina (abierta: con isotipo.svg dentro)."""
    a = arbol_c(extra=EXTRA_C, sel=sel)
    fila = '<div class="ex-r d0" id="x-marca-medina">'
    assert fila in a
    if abierta:
        a = a.replace(fila + f'<span class="tws">{ci("chev-r")}</span>', fila + f'<span class="tws">{ci("chev-d")}</span>')
        i = a.index(fila)
        j = a.index("</div>", i) + 6
        hijo = (f'<div class="ex-r f0{" act" if sel == "isotipo.svg" else ""}" id="x-isotipo" style="padding-left:38px">'
                f'<i class="ci ic-svg">&#x{CI.get("file-media", CI.get("file", "eb60"))};</i><span class="ex-n">isotipo.svg</span></div>')
        a = a[:j] + hijo + a[j:]
    return a


def vista_imagen(iid, img, nombre, oculto=True):
    """Vista previa de imagen de VS Code: la imagen centrada sobre el fondo del editor, con su tamaño abajo."""
    return (f'<div class="imgp" id="{iid}" style="{"display:none" if oculto else ""}"><div class="imgp-bc">{nombre}</div>'
            f'<div class="imgp-c"><img src="{img}" alt=""/></div></div>')


CSS_IMG = """
.v-edc { position: relative; }
.imgp { position: absolute; inset: 0; background: #fff; z-index: 3; }
.imgp-bc { height: 22px; padding-left: 14px; font: 12px var(--ui); color: #616161; display: flex; align-items: center; }
.imgp-c { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; display: flex; align-items: center; justify-content: center;
          background-color: #fff; background-image: linear-gradient(45deg, #f3f3f3 25%, transparent 25%), linear-gradient(-45deg, #f3f3f3 25%, transparent 25%),
          linear-gradient(45deg, transparent 75%, #f3f3f3 75%), linear-gradient(-45deg, transparent 75%, #f3f3f3 75%);
          background-size: 16px 16px; background-position: 0 0, 0 8px, 8px -8px, -8px 0; }
.imgp-c img { width: 150px; height: 150px; box-shadow: 0 1px 6px rgba(0,0,0,.12); border-radius: 30px; }
.ic-svg { color: #b07fd8; font-size: 15px !important; }
"""
