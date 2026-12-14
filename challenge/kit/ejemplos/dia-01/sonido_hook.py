#!/usr/bin/env python3
"""Hook del Día 1 · sonido: cada acción con su sonido; movimiento = flick de aire corto (banco seco, sin delay ni reverb,
cambios de tono en calidad soxr). El hook no usa el Motor, por eso la hoja de eventos va a mano, con los MISMOS nombres
de evento que emite el motor (PRESETS en motor_sonido.py) y "serie": true en las series diseñadas (el raleo no las toca).
Tiempos idénticos a hook.js. Salida: Dia_01/01_Hook_con_audio.mp4 + 01_Hook_sfx.wav (pruebas de audio; no toca nada más).
Uso: kit/sonido/.venv/bin/python kit/ejemplos/dia-01/sonido_hook.py"""
import json, sys
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/sonido")
from motor_sonido import mezclar, unir_video

DIA = "/home/dikay/Documentos/bizzcut/challenge/Dia_01"
C = []
def ev(t, tipo, db=0, **k): C.append({"t": round(t, 4), "tipo": tipo, "db": db, **k})

# "¿Cuántas veces has abierto Claude… has pedido algo,"
texto = "Escríbeme un correo para un cliente que no me ha pagado"
tq = 0.4 + len(texto) * 0.032
ev(0.4, "escribir", dur=tq - 0.4 + 0.05)         # tecleo real (grabación seca)
ev(tq + 0.12, "envio")                            # enviar mensaje: blop
ev(tq + 0.62, "respuesta")                        # llega la respuesta
# "…copiado la respuesta y la has pegado en otro lado…"
ev(4.75, "copiar", pan=0.25)                      # Copiar: pop de confirmación
ev(5.42, "ventana", pan=0.35)                     # aparece la ventana de Mail (sin whoosh)
ev(6.3, "clic", pan=0.3)                          # clic en el correo
ev(6.75, "atajo")                                 # ⌘V: dos teclas reales (la V cae cuando aparece el texto)
# "…veinte veces al día?"
tc, gap = 7.6, 0.36
for k in range(1, 21):
    ev(tc, "tic", -2 + k * 0.08, tono=k * 0.15, serie=True); tc += gap; gap = max(0.075, gap * 0.86)
tg = 7.9
for j, g in enumerate([0.5, 0.42, 0.36, 0.3, 0.26, 0.22, 0.2]):
    if j < 3: ev(tg + 0.3, "whip", -7, pan=0.25)
    tg += g
# "Eso es usarla como un buscador con esteroides."
ev(11.05, "whip", -3)
ev(11.4, "pop")
ev(12.2, "zap")
for t in (12.56, 13.01): ev(t, "aterriza", -5)
# "…la IA no solo responde: ejecuta."
ev(14.35, "whip", -2, pan=-0.4)
ev(14.8, "pose", pan=0.4)                         # Clawd aterriza (cae en silencio)
ev(16.25, "whip", -6, pan=0.3)
for i in range(9): ev(16.0 + i * 0.18 + 0.4, "tic", -9, tono=-2 + (i % 3), pan=0.2 + (i % 3) * 0.15, serie=True)
for i, tono in enumerate((-2, 0, 2)): ev(17.92 + i * 0.08, "pop", -4, tono=tono, pan=0.2 + i * 0.2, serie=True)
ev(18.1, "salto", pan=0.4)                        # Clawd salta de alegría
ev(18.3, "exito", pan=0.3)                        # "Ejecuta"
ev(18.6, "pose", -4, pan=0.4)                     # y vuelve a apoyarse
# "Y eso es lo que vamos a montar hoy."
for i in range(3): ev(19.95 + i * 0.16, "icono", -1, pan=-0.3 + i * 0.3, serie=True)   # VS Code, Terminal, Claude
ev(20.6, "whoosh", -3)
ev(21.3, "salto", -3); ev(21.66, "pose", -6)      # saltito final

json.dump(C, open("/home/dikay/Documentos/bizzcut/challenge/kit/ejemplos/dia-01/hook.sonidos.json", "w"), indent=1)
wav = mezclar(C, 22.0, f"{DIA}/01_Hook_sfx.wav", informe=True)
unir_video(f"{DIA}/01_Hook.mp4", wav, f"{DIA}/01_Hook_con_audio.mp4")
