# Conversación de Sara (ficticia) tal como quedó en el Chatwoot local: lo que escribe la clienta y lo que responde Clara
# (textos de la IA según scripts/ia-aura.mjs, con el precio del catálogo y las franjas libres reales del sábado 19).
M1 = "Hola! ¿cuánto sale el láser de axilas? ¿tienen turno el sábado?"
M2 = ("¡Hola! Soy Clara, de Aura Clínica Estética ✨ La depilación láser de axilas cuesta <b>$90.000</b> por sesión, o "
      "<b>$480.000</b> el paquete de 6 sesiones. Este sábado 19 tengo libre a las <b>10:00 a. m.</b>, <b>10:30 a. m.</b> y "
      "<b>11:30 a. m.</b> ¿Cuál te queda mejor?")
M3 = "La de las 10:30. Soy Sara Valencia, cédula 1020456789, tengo 29 años"
M4 = ("¡Listo, Sara! Te aparté el sábado 19 a las 10:30 a. m. Para dejar tu cita confirmada pedimos una seña de "
      "<b>$50.000</b>, que se descuenta del valor del tratamiento. Puedes transferir a la cuenta de ahorros de Aura Clínica "
      "Estética (cuenta 457-238901-16) y enviarme aquí la foto del comprobante. Recuerda rasurar la zona 24 h antes, sin cera ni sol.")
M5 = '<img class="wa-foto" src="assets/comprobante.png" alt=""/>'
M6 = "¡Gracias! Recibí tu comprobante. Recepción lo valida y tu cita queda confirmada; te aviso por aquí."
MENSAJES = [("m1", "out", M1, "22:34"), ("m2", "in", M2, "22:34"), ("m3", "out", M3, "22:35"), ("m4", "in", M4, "22:35"),
            ("m5", "out", M5, "22:35"), ("m6", "in", M6, "22:35")]
