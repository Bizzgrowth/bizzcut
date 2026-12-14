"""Lo que se ve en cada escena del tutorial (para guion.md). Capturas reales del panel a 1440x900 CSS (2x)."""
PANTALLA = {
    "01_github": ("GitHub", "Safari a pantalla completa en el README de Bizzgrowth/bizzgrowth-estetica: lema resaltado, baja a «Qué dolores "
                  "resuelve» (consultas a cualquier hora) y a «Instalación rápida»; se selecciona la dirección del git clone y se copia (⌘C)."),
    "02_clonar": ("Clonar y abrir", "Terminal sobre Safari: git clone con su salida real, cd y code . → VS Code con el README abierto."),
    "03_instalar": ("Claude Code instala", "Terminal integrada de VS Code: arranca Claude Code y se escribe el pedido de la voz. Lee el README, "
                    "revisa Docker y Node, el instalador falla («all predefined address pools have been fully subnetted»), Claude lo "
                    "resuelve con --subred, carga la clínica de ejemplo y su asistente, y termina con Panel localhost:3000 (usuario "
                    "owner@crm.local), Bandeja localhost:3010 y dónde están las contraseñas (.env: SEED_OWNER_PASSWORD y "
                    "CHATWOOT_ADMIN_PASSWORD), sin mostrarlas."),
    "04_aura": ("Aura, la clínica de ejemplo", "⌘clic en localhost:3000 → Safari: entrada de Aura con el correo puesto, Entrar, y el Inicio "
                "del diseño nuevo (barra lateral completa). Resaltes en «Aura», «Citas de hoy» (citas), «Señas pendientes» (seña) y "
                "«Seguimientos para hoy» (sesión del paquete)."),
    "05_marca": ("Tu marca con Claude Code", "Del Inicio de Aura a VS Code: carpeta marca-serena/ con el logo (luego la paleta en «estos "
                 "tonos»). Se escribe el pedido con los dos adjuntos; Claude cambia los archivos reales del clon (negocio.json, "
                 "_colors.scss, _tema-estetica.scss, logo y favicon, entrar.component.html), reconstruye el panel y resume. En «ya» "
                 "vuelve a Safari: el Inicio de Serena Spa («Hola, Lucía», logo de hoja, verde eucalipto, Cormorant)."),
    "06_carta": ("Carta, equipo y horarios", "Foto de la carta de Serena Spa en VS Code con acercamientos en masajes, faciales, manicure, "
                 "precio, duración y paquetes. El pedido con la carta adjunta; Claude escribe y corre scripts/datos-serena.mjs (14 "
                 "servicios, 6 paquetes, 3 profesionales). En «la carga», Servicios con «Activos 14»; en «quién atiende», Agenda › "
                 "Horario de los profesionales (Daniela, Juliana, Valeria; lunes a sábado)."),
    "07_asistente": ("La asistente", "Pedido a Claude (tono, seña de $40.000, cuidados y regla médica) → scripts/ia-serena.mjs. En el panel, "
                     "cada cosa en su palabra: IA › Comportamiento (tono Cálido, Alma), Mensajes fijos › Agenda › «Pedir el abono» "
                     "(seña), Conocimiento › «Antes y después de un facial / masaje» (cuidados), y «Qué nunca hacer» + «Cuándo pasa a "
                     "una asesora» (médico → persona)."),
    "08_prueba": ("Prueba en IA › Probar", "Se escribe «Quiero un masaje relajante el sábado en la mañana» en la caja del cliente y se envía. "
                  "Respuesta en la interfaz real, armada con datos reales (sin clave del modelo en el equipo): $150.000 y 60 min del "
                  "catálogo, paquete de 4 a $540.000, horas libres reales de la agenda de la IA para el sábado 19 (9:00 y 11:30 a. m.) y "
                  "el mensaje fijo de la seña ($40.000). Resaltes en precio, horarios y seña."),
    "09_whatsapp": ("WhatsApp y la clave", "VS Code: pedido a Claude; instala sobre una base nueva (proyecto serena), conecta el número "
                    "«Serena Spa» con Evolution y Chatwoot y guarda el QR real, que se abre en VS Code en «código QR». En «Meta», "
                    "CRM › Conexiones (WhatsApp API oficial y la línea por QR). En «clave», IA › Proveedores y claves (DeepSeek). En "
                    "«Hazlo», el resumen: QR desde WhatsApp › Dispositivos vinculados y DEEPSEEK_API_KEY en .env (nunca se muestra)."),
    "10_cierre": ("Antes → después", "Cortina de Aura al Inicio de Serena Spa (rótulos Antes / Después); agenda, pagos y señas, próximas "
                  "sesiones (recordatorios) y la entrada con la marca (direccion@serenaspa.co); de noche (11:48 p. m.) el Inicio sigue "
                  "mostrando las citas que agenda la IA."),
}
