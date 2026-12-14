#!/usr/bin/env python3
"""tutorial/guion.md: lo que dice la voz en cada escena (tiempos del video final) y lo que se ve."""
import json, os
V = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(V)
ESC = json.load(open(os.path.join(V, "escenas.json")))
PAL = json.load(open(os.path.join(V, "palabras.json")))
TIT = {
    "t01_github": ("Paso 1 · GitHub: el README y copiar la dirección",
                   "Safari a pantalla completa: se escribe github.com/Bizzgrowth/bizzgrowth-constructora y abre directamente en el README real; resalte del título y de la fila «Los presupuestos se hacen de noche en Excel»; baja a «Instalación rápida», acerca el bloque y se selecciona la dirección del git clone (⌘C)."),
    "t02_clonar": ("Paso 2 · Clonar y abrir en VS Code",
                   "Terminal sobre Safari (GitHub detrás, en el README): git clone con su salida real (2594 objetos) → cd bizzgrowth-constructora && code . → VS Code con el repo."),
    "t03_instalar": ("Paso 3 · Instalar con Claude Code",
                     "VS Code con el README y la terminal integrada: claude → el pedido → lee el README (resalte del párrafo del transcriptor whisper) → revisa Docker → instalador → el transcriptor no arranca (descarga cortada) → lo reinicia → resumen con las direcciones y dónde están las contraseñas (SEED_OWNER_EMAIL / SEED_OWNER_PASSWORD en .env, sin mostrarlas)."),
    "t04_panel": ("El panel de ejemplo: Constructora Horizonte",
                  "Safari: inicio de sesión con autorrelleno → Inicio → Pipeline → Visitas técnicas → Presupuesto por audio → Obras, con clics en el menú lateral."),
    "t05_partidas": ("El corazón: partidas y precios",
                     "Partidas y precios del ejemplo (resalte de la lista con su precio) → Presupuesto por audio, con los precios unitarios que salen de esa lista → de vuelta a Partidas y precios, el cursor en «Importar precios»."),
    "t06_precios": ("Paso 4 · Tus partidas y precios (Pinturas Medina)",
                    "VS Code con la lista de precios del pintor (precios-pinturas-medina.txt, en pesos); se le pasa a Claude con @ y se escribe el pedido al ritmo de la voz."),
    "t07_marca": ("Paso 5 · Tu marca",
                  "Claude carga las 22 partidas (precios.json, partidas.mjs --reemplazar, salida real); se abre el logo marca-medina/isotipo.svg y se escribe el pedido de la marca."),
    "t08_etapas": ("Paso 6 · Etapas y seguimiento",
                   "Claude aplica la marca (config.js, colores, empresa.json, logo del PDF); el pedido de las etapas se escribe etapa por etapa al decirlas; Claude las crea con scripts/medina/configurar.mjs → Safari: el pipeline «Pintura» y, en «Presupuesto enviado», sus recordatorios (aviso a la hora, seguimiento a los 2 y a los 5 días)."),
    "t09_prueba": ("Paso 7 · La prueba: nota de voz del maestro",
                   "Simulador de WhatsApp en Safari (localhost:4301): chat de Wilson Rincón, maestro → clip → nota de voz de la sala (0:13) → la respuesta real del CRM: lo que entendió, las partidas con los precios nuevos y las dos preguntas → su respuesta y el borrador ajustado → se escribe «Aprobar» → «Listo, presupuesto P-0136… También se lo envié a Marcela Rojas por WhatsApp» con su PDF → el PDF real con el logo de Pinturas Medina."),
    "t10_agente": ("Paso 8 · El agente de WhatsApp",
                   "VS Code: el pedido → Claude actualiza las instrucciones de Lina, la asistente, y las publica → Safari: Inteligencia artificial › Comportamiento, con los datos que pide, las zonas y cómo agenda resaltados al decirlos."),
    "t11_conectar": ("Paso 9 · WhatsApp real y clave de IA",
                     "VS Code: el pedido → Evolution crea la instancia y el QR real de vinculación se abre grande en el editor → Safari: Inteligencia artificial › Modelo y claves, con DeepSeek como servicio principal → Claude recomienda una base limpia y deja la clave en .env enmascarada (sk-••••)."),
    "t12_cierre": ("Cierre: antes y después",
                   "La misma pantalla de Presupuesto por audio pasa del ejemplo (Constructora Horizonte, en dólares) a Pinturas Medina (pesos, partidas de pintura) y termina en el PDF con el logo."),
}


def mmss(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


out = ["# Tutorial · Bizzgrowth Constructora — guion narrado", "",
       "Voz: Dayanne (ElevenLabs; texto de `tutorial/voz/texto.md`, audio `tutorial/voz/voz.mp3`, intacto y continuo). "
       "Video: `salida/constructora_tutorial.mp4` (16:9, 1920×1080, 30 fps). Marca adaptada de ejemplo: Pinturas Medina (Bogotá, COP).", "",
       "Tiempos del video final (la voz empieza en 0:00.5); el texto es lo que dice la voz en cada escena.", ""]
for n, (a, b) in ESC.items():
    voz = " ".join(x for s, e, x in PAL if a - 0.05 <= s < b)
    tit, pant = TIT[n]
    out += [f"## {mmss(a)} – {mmss(b)} · {tit}", "", f"**Voz:** {voz}", "", f"*En pantalla:* {pant}", ""]
open(os.path.join(T, "guion.md"), "w", encoding="utf-8").write("\n".join(out))
print(os.path.join(T, "guion.md"))
