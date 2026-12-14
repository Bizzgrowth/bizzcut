# 09 · Conecta tu WhatsApp. Real: Chatwoot local → «Números por QR» → nombre de la línea → QR real de Evolution API;
# la pantalla «¡Conectado!» es la interfaz real con el estado simulado (no se escaneó con un teléfono real).
# Ilustrativo: el teléfono (escaneo y chat), y la conversación (ficticia, creada en el Chatwoot local).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

R1 = ("¡Hola! Soy la asistente virtual del negocio 😊 Para un lanzamiento tenemos la Estrategia de lanzamiento y el Curso de redes "
      "sociales: uno lo hacemos contigo y en el otro aprendes a hacerlo tú. ¿Ya tienes fecha para lanzar?")
R2 = "¡Claro! Lo ideal es empezar con la Asesoría inicial, una conversación de 45 minutos para entender tu marca y armar el plan. ¿Qué día te queda mejor?"
MSGS = [("m1", "out", "¡Hola! Quiero lanzar mi tienda de ropa en redes. ¿Cómo me pueden ayudar?", "20:03"),
        ("m2", "in", R1, "20:03"), ("m3", "out", "En enero. ¿Podemos hablar esta semana?", "20:03"), ("m4", "in", R2, "20:03")]
TAPAS = "".join(f'<div class="tapa" id="tp{k}" style="left:524px;top:{y}px;width:702px;height:{h}px"></div>'
                for k, (y, h) in enumerate([(131, 92), (223, 125), (348, 67), (415, 107)]))
NOMBRE = ('<div class="nom"><span class="tw" id="tw-nom">WhatsApp · Ventas</span><span class="caret" id="nk"></span></div>')
capas = (capa("c0", "cw_00_bandeja.png")
         + capa("c1", "cw_02_numeros_qr.png", oculto=True)
         + capa("c2", "cw_04_nombre.png", oculto=True, extra=NOMBRE)
         + capa("c3", "cw_05_qr.png", oculto=True, extra=caja("q1", 548, 138, 211, 213))
         + capa("c4", "cw_06_conectado.png", oculto=True, extra=caja("q2", 538, 129, 460, 106, "ok"))
         + capa("c5", "cw_10_conversacion.png", oculto=True, extra=TAPAS + '<div class="tapa" style="left:524px;top:522px;width:702px;height:50px"></div>'
                + caja("q3", 528, 128, 698, 398)))
# VS Code con Claude Code (misma sesión del paso 3): activar la IA en la línea con el script del repo
B = (bloque("x0", tl_("") + w('<span class="dot ok">⏺</span> Listo: el CRM está corriendo con datos de prueba.', 2), oculto=False)
     + usuario("u1", ["activa la IA en la línea WhatsApp · Ventas"])
     + claude_texto("x1", f"Para que el agente atienda esa línea, la conecto con el script que trae el repo ({dato('ops/chatwoot/configurar.sh')}).")
     + herramienta("b1", "Bash", './ops/chatwoot/configurar.sh --bandeja "WhatsApp · Ventas"', []))
TRANS = cc_panel(B)
VS = armar_vs(arbol_repo(extra=[("f", ".env")]), "", tab("tb-rd", "README.md") + TABS_R, TRANS, modo="max").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
FONO = telefono("ph", wa_ajustes("w1") + wa_dispositivos("w2").replace('class="ph-scr wa-ios"', 'class="ph-scr wa-ios" style="opacity:0"')
                + wa_escaner("w3", "../assets/qr_real.png") + wa_dispositivos("w4", vinculado=True).replace('class="ph-scr wa-ios"', 'class="ph-scr wa-ios" style="opacity:0"')
                + wa_chat("w5", "Agencia Faro", MSGS), 1500, 106, 0.86)
cuerpo = escena("s", 0, duracion("09_whatsapp", 0.9, 1.4), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora="19:58")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="19:58")}</div>'
    + f'<div class="app" id="a-sf">{safari("sf", "localhost", capas, favicon=CW_FAV)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + FONO + titulo("tt", "EXTRA", "Conecta tu WhatsApp"))
CSS = """
.tapa { position: absolute; background: #fff; }
.nom { position: absolute; left: 545px; top: 163px; width: 446px; height: 29px; background: #fff; display: flex; align-items: center; padding-left: 5px;
       font: 400 13.2px var(--ui); color: #1f2937; }
.nom .caret { width: 1px; height: 16px; background: #111; margin-left: 1px; }
.wa-btn.on { background: #1a9e52; }
.io-row.on { background: #d1d1d6; }
"""
escribir_escena("09_whatsapp", cuerpo, CSS, cola=0.9, voz0=1.4)
