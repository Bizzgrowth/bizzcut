#!/usr/bin/env python3
"""Motor de efectos de sonido del kit (rol: ingeniero de sonido de un editor profesional).

1. BANCO: separa los kits de las librerías de Jonathan (Boom Library, Epic Stock Media) en one-shots con su cola
   natural (variaciones.py) y los procesa por tipo: pasa-altos de 18 dB/oct (sin "golpe de mesa"), pasa-bajos
   (nada chirría), SECADO (sin delay ni reverb), fundidos y nivelado por sonoridad de la parte activa.
2. EVENTOS: el motor de animación emite eventos SEMÁNTICOS ("clic", "dialogo", "linea", "clawd_salta"…).
   PRESETS dice qué suena en cada uno (o si va en silencio, que a veces es lo profesional).
3. RALEO: separación mínima por tipo, fatiga por repetición, enmascarado por prioridad y densidad máxima,
   para que nunca suene a ametralladora. Las series diseñadas (contador) llevan "serie": true y se respetan.
4. MEZCLA por buses (ui, aparicion, accion, objeto, movimiento, personaje, teclado) con ganancia fija calibrada.
5. MÁSTER: pasa-altos 35 Hz, compresión suave, techo de pico real -1,5 dBTP (limitador solo si hace falta).

Uso:
  .venv/bin/python motor_sonido.py banco                                  # (re)construye banco/ (disco de librerías montado)
  .venv/bin/python motor_sonido.py mezclar cues.json DUR out.wav [--video in.mp4 --salida out.mp4] [--stems dir] [--informe]
  .venv/bin/python motor_sonido.py vetar pop_3 [...]                      # "el pop 3 no": queda fuera de la mezcla y del banco
  .venv/bin/python motor_sonido.py desvetar pop_3 [...]
  .venv/bin/python motor_sonido.py eventos                                # tabla evento → sonido (PRESETS)
Las cues las emite el motor de animación (Motor → window.__sonidos → render.js --audio) o un script (sonido_hook.py).
Sin música: la decide Dayanne en la edición.
"""
import glob, json, os, random, subprocess, sys
import numpy as np
import librosa
import pyloudnorm as pyln
import soundfile as sf
from pedalboard import Pedalboard, HighpassFilter, LowpassFilter, Compressor, Limiter, NoiseGate

SR = 48000
AQUI = os.path.dirname(os.path.abspath(__file__))
BANCO = os.path.join(AQUI, "banco")
VETADOS = os.path.join(BANCO, "VETADOS.json")

# ------------------------------------------------------------------ receta del banco
# Fuentes: librerías profesionales de Jonathan. Cada archivo trae varias variaciones: se separan por silencio
# CONSERVANDO su cola natural (variaciones.py) y después se secan. Nunca se usa el archivo entero.
LIB = "/media/dikay/Archivos/Sounds/"
CUI = LIB + "Boom Library - Casual UI/Designed/"
ESP = LIB + "Epic.Stock.Media.Puzzle.Game.(SCENE)-DISCOVER/_(WAVs)_16-Bit/"
ESB = LIB + "Epic.Stock.Media.Builder.Game.WAV-DISCOVER/_(WAVs)_16-Bit/_(WAVs)_UI/"
ESI = LIB + "Epic.Stock.Media.Builder.Game.WAV-DISCOVER/_(WAVs)_16-Bit/_(WAVs)_Items_And_Collections/"


def HP(f):
    """Pasa-altos de 18 dB/oct (3 etapas de 6 dB): el de pedalboard solo es de 6 dB/oct y dejaba pasar graves."""
    return [HighpassFilter(f), HighpassFilter(f), HighpassFilter(f)]


def LP(f):
    """Pasa-bajos de 12 dB/oct (2 etapas): con una sola etapa (6 dB/oct) seguía quedando mucha energía arriba de 15 kHz,
    la que "pica" en parlantes chicos y en el AAC del video."""
    return [LowpassFilter(f), LowpassFilter(f)]


# tipo: fuentes [(archivo, variaciones o None)] · filtros · largo máximo en ms (o ("flick", ms) para movimiento) · uso.
# TODO se "seca": se corta antes del primer eco y antes de la cola de reverb, con fundido exponencial.
# Regla: un sonido de librería no se reutiliza en dos tipos distintos (cada acción tiene su sonido).
RECETA = {
    # --- interacción ---
    "clic":     dict(fuentes=[(CUI + "UIClick_CLICK-Shutter Pop_B00M_CUDS.wav", None), (CUI + "UIClick_CLICK-Tacky_B00M_CUDS.wav", [0]),
                              (ESB + "Builder_Game_Item_Click_2.wav", None)],
                     filtros=[*HP(180), *LP(14000)], largo=90, uso="clic del cursor (izquierdo, derecho, doble)"),
    "tecla":    dict(fuentes=[("teclas", "candidatos/tecla_3.mp3", 5)],
                     filtros=[*HP(320), *LP(9000)], largo=120, uso="una tecla suelta: Enter, ⌘V (grabación real CC0, seca)"),
    "linea":    dict(fuentes=[(ESP + "_(WAVs)_Accent/Puzzle_Game_Accent_Small_C_01.wav", None), (ESP + "_(WAVs)_Accent/Puzzle_Game_Accent_Small_C_02.wav", None),
                              (ESP + "_(WAVs)_Accent/Puzzle_Game_Accent_Small_B_03.wav", None)],
                     filtros=[*HP(900), *LP(11000)], largo=45, uso="sale una línea en la terminal (muy bajo, con raleo)"),
    "tic":      dict(fuentes=[(ESP + "_(WAVs)_Menu/Puzzle_Game_Button_01.wav", None), (ESP + "_(WAVs)_Menu/Puzzle_Game_Button_02.wav", None),
                              (ESB + "Builder_Game_Item_Click_1.wav", None)],
                     filtros=[*HP(300), *LP(14000)], largo=80, uso="contador, llegadas pequeñas"),
    # --- aparece algo ---
    "pop":      dict(fuentes=[(ESP + "_(WAVs)_UI/Puzzle_Game_UI_Pop_B_01.wav", None), (ESP + "_(WAVs)_UI/Puzzle_Game_UI_Pop_B_03.wav", None),
                              (ESP + "_(WAVs)_UI/Puzzle_Game_UI_Pop_B_04.wav", None), (ESP + "_(WAVs)_UI/Puzzle_Game_UI_Pop_04.wav", None)],
                     filtros=[*HP(200), *LP(14000)], largo=160, uso="algo aparece (tarjeta, chip, respuesta)"),
    "ventana":  dict(fuentes=[(ESP + "_(WAVs)_UI/Puzzle_Game_UI_Bubble_02.wav", None)],
                     filtros=[*HP(250), *LP(14000)], largo=220, uso="aparece una ventana, diálogo u hoja (sin whoosh)"),
    "icono":    dict(fuentes=[(CUI + "UIMvmt_POP UP-Classic Call_B00M_CUDS.wav", [0, 1, 3])],
                     filtros=[*HP(200), *LP(14000)], largo=160, uso="aparecen íconos o tarjetas en fila (sin cambio de tono)"),
    "archivo":  dict(fuentes=[(ESP + "_(WAVs)_Item/Puzzle_Game_Item_Select_01.wav", None), (ESP + "_(WAVs)_Item/Puzzle_Game_Item_Select_03.wav", None),
                              (ESP + "_(WAVs)_Menu/Puzzle_Game_Select_Bubble_03.wav", None)],
                     filtros=[*HP(300), *LP(13000)], largo=140, uso="se crea un archivo o aparece en el explorador"),
    # --- acciones con resultado ---
    "envio":    dict(fuentes=[(CUI + "UIMisc_MATCH-Bubble Blop_B00M_CUDS.wav", [1, 2])],
                     filtros=[*HP(250), *LP(14000)], largo=200, uso="enviar un mensaje o prompt"),
    "copiar":   dict(fuentes=[(ESP + "_(WAVs)_Accent/Puzzle_Game_Accent_Bubble_01.wav", None)],
                     filtros=[*HP(250), *LP(14000)], largo=200, uso="copiar o confirmar una acción chica"),
    "aceptar":  dict(fuentes=[(CUI + "UIClick_CONFIRM-I Like_B00M_CUDS.wav", [0, 1, 2])],
                     filtros=[*HP(300), *LP(13000)], largo=160, uso="aceptar un permiso de Claude Code"),
    "listo":    dict(fuentes=[(CUI + "UIMisc_MATCH-Crystal Drop_B00M_CUDS.wav", [1, 2, 3])],
                     filtros=[*HP(300), *LP(13000)], largo=200, uso="termina algo que se esperaba (descarga completa)"),
    "exito":    dict(fuentes=[(ESP + "_(WAVs)_Organic_UI/Puzzle_Game_Affirmation_Positive_UI_Button_1.wav", None),
                              (ESP + "_(WAVs)_Organic_UI/Puzzle_Game_Affirmation_Dry_Metal_UI_Button_1.wav", None)],
                     filtros=[*HP(200), *LP(11000)], largo=260, uso="logro grande (\"Ejecuta\")"),
    "error":    dict(fuentes=[(ESP + "_(WAVs)_Organic_UI/Puzzle_Game_Affirmation_Negative_UI_Button_1.wav", None),
                              (CUI + "UIMisc_DENY-No Way_B00M_CUDS.wav", [0, 1]), (CUI + "UIMisc_DENY-Nobody Home_B00M_CUDS.wav", [2])],
                     filtros=[*HP(300), *LP(12000)], largo=200, uso="algo sale mal (suave, nunca alarma)"),
    "zap":      dict(fuentes=[(CUI + "UIMisc_ZAP-Power Up_B00M_CUDS.wav", [0, 2])],
                     filtros=[*HP(200), *LP(11000)], largo=300, uso="energía, rayo"),
    # --- objetos (arrastrar y soltar) ---
    "agarrar":  dict(fuentes=[(ESI + "Builder_Game_Item_Pick_Up_Down_Small_1.wav", None), (ESI + "Builder_Game_Item_Pick_Up_Down_Small_3.wav", None)],
                     filtros=[*HP(400), *LP(12000)], largo=120, uso="se toma un ícono para arrastrarlo"),
    "soltar":   dict(fuentes=[(ESP + "_(WAVs)_Movement/Puzzle_Game_Lock_Small_01.wav", None), (ESP + "_(WAVs)_Movement/Puzzle_Game_Lock_Small_02.wav", None),
                              (ESP + "_(WAVs)_Movement/Puzzle_Game_Lock_Medium_01.wav", None)],
                     filtros=[*HP(350), *LP(12000)], largo=140, uso="se suelta en su destino (el arrastre en sí va en silencio)"),
    # --- movimiento: FLICK de aire (ataque inmediato y caída; nunca un swell que crece: suena a arrastre) ---
    "whip":     dict(fuentes=[(CUI + "UIMvmt_WHOOSH NEUTRAL-Swiftrush_B00M_CUDS.wav", None)],
                     filtros=[*HP(2500), *LP(12000)], largo=("flick", 110), uso="zoom grande, cambio de app (casi subliminal)"),
    "whoosh":   dict(fuentes=[(CUI + "UIMvmt_WHOOSH NEUTRAL-Rush Ripple_B00M_CUDS.wav", None), (CUI + "UIMvmt_WHOOSH NEUTRAL-Wind Slash_B00M_CUDS.wav", None)],
                     filtros=[*HP(1200), *LP(12000)], largo=("flick", 220), uso="transición grande entre bloques"),
    # --- Clawd ---
    "salto":    dict(fuentes=[(CUI + "UIClick_CLICK-Plop Star_B00M_CUDS.wav", [2])],
                     filtros=[*HP(250), *LP(14000)], largo=180, uso="Clawd despega (plop aprobado)"),
    "pose":     dict(fuentes=[(ESI + "Builder_Game_Item_Pick_Up_Down_Small_2.wav", None), (ESI + "Builder_Game_Item_Pick_Up_Down_Medium_3.wav", None)],
                     filtros=[*HP(150), *LP(12000)], largo=220, uso="Clawd se apoya o aterriza (la caída va en silencio)"),
    "aterriza": dict(fuentes=[(ESP + "_(WAVs)_Menu/Puzzle_Game_Menu_Impact_01.wav", None), (ESP + "_(WAVs)_Menu/Puzzle_Game_Menu_Impact_02.wav", None)],
                     filtros=[*HP(140), *LP(12000)], largo=260, uso="\"bombeo\" de una carpeta o tarjeta que recibe algo"),
}
# Excepciones revisadas a "un solo golpe por one-shot" (sonidos diseñados con textura interna, aprobados de oído).
TEXTURA_APROBADA = {"salto"}
# Tecleo: cama CONTINUA de una grabación real (MacBook Air, CC0), nunca tecla por tecla recortada.
TECLADO = ("candidatos/tecla_5.mp3", [*HP(320), LowpassFilter(7500), NoiseGate(threshold_db=-36, ratio=4, attack_ms=0.5, release_ms=18)])
NIVEL_RMS = -24.0   # dBFS de la parte activa de cada one-shot


# ------------------------------------------------------------------ perfil de mezcla por tipo
# db: nivel relativo · var_*: micro-variación (tono en semitonos, siempre soxr) · prio: 1 manda, 6 acompaña
# bus: familia · sep: separación mínima entre dos del mismo tipo (s); lo que llega antes se descarta (raleo).
PERFIL = {
    "clic":     dict(db=-10, var_db=0.8, var_tono=0.15, var_pan=0.12, prio=1, bus="ui", sep=0.06),
    "tecla":    dict(db=-17, var_db=0.8, var_tono=0.0, var_pan=0.05, prio=2, bus="ui", sep=0.05),
    "linea":    dict(db=-27, var_db=1.0, var_tono=0.0, var_pan=0.1, prio=5, bus="ui", sep=0.14),
    "tic":      dict(db=-15, var_db=0.6, var_tono=0.2, var_pan=0.1, prio=4, bus="ui", sep=0.06),
    "pop":      dict(db=-12, var_db=0.8, var_tono=0.15, var_pan=0.15, prio=2, bus="aparicion", sep=0.06),
    "ventana":  dict(db=-13, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=2, bus="aparicion", sep=0.25),
    "icono":    dict(db=-12, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=3, bus="aparicion", sep=0.06),
    "archivo":  dict(db=-15, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=3, bus="aparicion", sep=0.12),
    "envio":    dict(db=-12, var_db=0.5, var_tono=0.0, var_pan=0.05, prio=2, bus="accion", sep=0.2),
    "copiar":   dict(db=-12, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=2, bus="accion", sep=0.2),
    "aceptar":  dict(db=-15, var_db=0.5, var_tono=0.0, var_pan=0.05, prio=2, bus="accion", sep=0.3),
    "listo":    dict(db=-17, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=3, bus="accion", sep=0.4),
    "exito":    dict(db=-15, var_db=0.5, var_tono=0.0, var_pan=0.0, prio=3, bus="accion", sep=0.4),
    "error":    dict(db=-17, var_db=0.5, var_tono=0.0, var_pan=0.0, prio=3, bus="accion", sep=0.4),
    "zap":      dict(db=-17, var_db=0.5, var_tono=0.2, var_pan=0.0, prio=4, bus="accion", sep=0.3),
    "agarrar":  dict(db=-20, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=4, bus="objeto", sep=0.2),
    "soltar":   dict(db=-15, var_db=0.5, var_tono=0.0, var_pan=0.1, prio=3, bus="objeto", sep=0.2),
    "whip":     dict(db=-24, var_db=0.6, var_tono=0.0, var_pan=0.2, prio=5, bus="movimiento", sep=0.3),
    "whoosh":   dict(db=-21, var_db=0.6, var_tono=0.0, var_pan=0.1, prio=5, bus="movimiento", sep=0.5),
    "salto":    dict(db=-14, var_db=0.5, var_tono=0.0, var_pan=0.05, prio=3, bus="personaje", sep=0.2),
    "pose":     dict(db=-12, var_db=0.5, var_tono=0.0, var_pan=0.05, prio=3, bus="personaje", sep=0.2),
    "aterriza": dict(db=-13, var_db=0.8, var_tono=0.15, var_pan=0.1, prio=3, bus="personaje", sep=0.15),
    "teclado":  dict(db=-29, var_db=0.0, var_tono=0.0, var_pan=0.05, prio=6, bus="teclado", sep=0.0),
}
# Ganancia de cada bus (dB). Todo en 0: la jerarquía la da PERFIL. Sirve para subir o bajar una familia entera.
BUSES = {"ui": 0.0, "aparicion": 0.0, "accion": 0.0, "objeto": 0.0, "movimiento": 0.0, "personaje": 0.0, "teclado": 0.0}

# ------------------------------------------------------------------ eventos semánticos → sonido
# Lo que emite el motor de animación. None = SILENCIO por diseño (el clic que lo provoca ya suena, o sería ruido).
# Una lista expande el evento en varios sonidos ({"dt": desfase en s}). Un tipo del banco usado como evento pasa directo.
PRESETS = {
    # cursor
    "clic":            ("clic", {}),
    "clic_derecho":    ("clic", {"db": -1}),
    "doble_clic":      [("clic", {}), ("clic", {"dt": 0.2, "db": -2})],
    "hover":           None,                       # pasar por encima: silencio
    "mano":            None,
    # teclado
    "escribir":        ("teclado", {}),            # cama continua durante el tramo (dur)
    "enter":           ("tecla", {"db": 3}),
    "atajo":           [("tecla", {"dt": -0.09, "db": -3}), ("tecla", {})],    # ⌘V, ⌘C: dos teclas
    # menús y diálogos
    "menu":            None,                       # abrir menú: lo carga el clic
    "menu_item":       None,                       # resaltar ítem
    "seleccion":       None,                       # seleccionar fila o ícono: lo carga el clic
    "dialogo":         ("ventana", {}),
    "ventana":         ("ventana", {}),
    "cerrar":          None,                       # cerrar: lo carga el clic
    # terminal y Claude Code
    "linea":           ("linea", {}),
    "spinner":         None,                       # pensando: silencio; suena lo que llega después
    "permiso":         ("aceptar", {}),
    "archivo":         ("archivo", {}),
    "respuesta":       ("pop", {"db": -6}),
    # apps y navegador
    "cambiar_app":     ("whip", {"db": -3}),
    "carga":           None,                       # barra de Safari: silencio
    "descarga":        None,                       # empieza la descarga: lo carga el clic
    "descarga_lista":  ("listo", {}),
    # cámara
    "zoom":            ("whip", {"db": -8}),       # solo zooms grandes (el motor ya filtra ≥0,3 de escala)
    "zoom_suave":      None,
    # arrastrar y soltar
    "agarrar":         ("agarrar", {}),
    "arrastre":        None,                       # el trayecto va en silencio (un whoosh aquí sonaba a arrastre)
    "soltar":          ("soltar", {}),
    # resultados
    "contador":        ("tic", {"serie": True}),
    # Clawd
    "clawd_aterriza":  ("pose", {}),               # cae en silencio y se apoya
    "clawd_salta":     ("salto", {}),
    "clawd_apoya":     ("pose", {"db": -4}),
    "clawd_camina":    None,
    "clawd_parpadea":  None,
    "clawd_flota":     None,
    "clawd_piensa":    None,
}

# ------------------------------------------------------------------ raleo (anti-ametralladora)
RALEO = dict(
    fatiga_ventana=0.7,   # mismo tipo repetido dentro de esta ventana…
    fatiga_db=1.0,        # …baja 1 dB por repetición
    fatiga_max=4.0,       # hasta -4 dB
    mascara_ventana=0.09, # un evento de prioridad más alta a menos de 90 ms tapa al más bajo…
    mascara_db=6.0,       # …que baja 6 dB
    mov_choque=0.15,      # un flick de movimiento a menos de 150 ms de un evento más importante se descarta
    densidad_ventana=0.3, # en 300 ms…
    densidad_max=3,       # …como mucho 3 one-shots (se descarta el de menor prioridad)
    union_teclado=0.12,   # dos tramos de tecleo separados por menos de esto se unen en uno
)

# Ganancia FIJA (como una consola calibrada): el mismo clic suena igual en todos los videos.
# Calibrada con el hook del Día 1 → ~-24 LUFS, debajo de una voz (~-16 LUFS). No se normaliza por clip.
GANANCIA_MASTER_DB = 20.0
TECHO_DBTP = -1.5


# ================================================================== banco
def _cargar(p):
    y, _ = librosa.load(os.path.join(AQUI, p), sr=SR, mono=True)
    return y.astype(np.float32)


def _nivelar(y):
    act = y[np.abs(y) > np.abs(y).max() * 0.05]
    rms = np.sqrt(np.mean(act ** 2)) if len(act) else 1e-9
    y = y * 10 ** (NIVEL_RMS / 20) / (rms + 1e-12)
    pk = np.abs(y).max()
    return y * (10 ** (-3 / 20) / pk) if pk > 10 ** (-3 / 20) else y   # nunca más de -3 dBFS de pico


def secar(v, max_ms):
    """Deja solo el golpe: corta antes del primer eco (rebote ≥6 dB por encima de -30 dB, ≥25 ms tras el pico), antes de que
    la cola baje de -50 dB o al llegar a max_ms; fundido exponencial de salida. ("flick", ms): arranca en el pico y cae."""
    env = np.sqrt(np.convolve(v ** 2, np.ones(96) / 96, "same")) + 1e-9           # envolvente de 2 ms
    db = 20 * np.log10(env / env.max()); ip = int(np.argmax(db))
    if isinstance(max_ms, tuple) and max_ms[0] == "flick":                         # flick: arranca en el pico y cae
        a = max(0, ip - int(0.008 * SR)); y = v[a:a + int(max_ms[1] * SR / 1000)].copy()
        fi = int(0.008 * SR); y[:fi] *= np.sin(np.linspace(0, np.pi / 2, fi)) ** 2
        y[fi:] *= np.exp(np.linspace(0, -6.5, len(y) - fi))
        return y
    corte = min(len(v), ip + int(max_ms * SR / 1000)); minimo = 0
    for i in range(ip + int(0.025 * SR), corte):                                   # los ecos llegan ≥25 ms después del golpe
        minimo = min(minimo, db[i])
        if (db[i] - minimo >= 6 and db[i] > -30) or db[i] < -50:                   # eco real (rebote fuerte) o cola extinguida
            corte = i; break
    y = v[:corte].copy()
    fo = max(int(0.008 * SR), min(int(0.03 * SR), len(y) // 3)); y[-fo:] *= np.exp(np.linspace(0, -7, fo))
    fi = min(int(0.001 * SR), len(y) // 8); y[:fi] *= np.sin(np.linspace(0, np.pi / 2, fi)) ** 2   # entrada de 1 ms: sin clic digital
    return y


def teclas_sueltas(ruta, n):
    """Teclas aisladas de una grabación real de teclado: las de más silencio antes y después, cada una con su cola completa
    (hasta -45 dB o 120 ms, y siempre antes de la tecla siguiente). Así un Enter suena a tecla de verdad, no a clic de UI."""
    y = _cargar(ruta)
    env = np.sqrt(np.convolve(y ** 2, np.ones(240) / 240, "same")) + 1e-9; db = 20 * np.log10(env / env.max())
    on = librosa.onset.onset_detect(y=y, sr=SR, backtrack=True, units="samples", delta=0.1)
    cand = []
    for k, o in enumerate(on):
        if o < 2400 or o + int(0.15 * SR) > len(y):
            continue
        pk = db[o:o + int(0.02 * SR)].max(); pre = db[o - int(0.03 * SR):o - 120].max(); post = db[o + int(0.07 * SR):o + int(0.15 * SR)].max()
        sig = on[k + 1] if k + 1 < len(on) else len(y)
        cand.append((min(pk - pre, pk - post), o, sig, pk))
    out = []
    for _, o, sig, pk in sorted(cand, reverse=True)[:n]:
        a = max(0, o - int(0.002 * SR)); fin = min(sig - int(0.003 * SR), a + int(0.12 * SR))
        ip = a + int(np.argmax(np.abs(y[a:fin])))
        c = next((i for i in range(ip, fin) if db[i] < pk - 45), fin)
        out.append((o / SR, y[a:c].copy()))
    return [v for _, v in sorted(out)]                                             # en orden de la grabación


def fuentes_de(tipo):
    """[(origen legible, one-shot crudo)] de un tipo de RECETA, respetando los vetados."""
    from variaciones import variaciones
    vet = set(_vetados().values())
    out = []
    for f in RECETA[tipo]["fuentes"]:
        if f[0] == "teclas":
            for k, v in enumerate(teclas_sueltas(f[1], f[2])):
                out.append((f"{os.path.basename(f[1])} · tecla aislada {k + 1}", v))
            continue
        archivo, idx = f
        for k, v in enumerate(variaciones(archivo)):
            if idx is None or k in idx:
                out.append((f"{os.path.basename(archivo)} · variación {k + 1}", v))
    return [(o, v) for o, v in out if o not in vet]


def procesar(tipo, v):
    """Cadena del banco para un one-shot crudo: filtros del tipo → secado → nivelado."""
    r = RECETA[tipo]
    return _nivelar(secar(Pedalboard(r["filtros"])(v[np.newaxis, :].astype(np.float32), SR)[0], r["largo"]))


def construir_banco():
    os.makedirs(BANCO, exist_ok=True)
    for f in glob.glob(os.path.join(BANCO, "*.wav")):
        os.remove(f)
    resumen, origen = {}, {}
    for tipo in RECETA:
        n = 0
        for org, v in fuentes_de(tipo):
            n += 1
            sf.write(os.path.join(BANCO, f"{tipo}_{n}.wav"), procesar(tipo, v), SR, subtype="PCM_24")
            origen[f"{tipo}_{n}"] = org
        resumen[tipo] = n
    y = Pedalboard(TECLADO[1])(_cargar(TECLADO[0])[np.newaxis, :], SR)[0]
    sf.write(os.path.join(BANCO, "teclado_cama.wav"), _nivelar(y), SR, subtype="PCM_24")
    origen["teclado_cama"] = f"{os.path.basename(TECLADO[0])} · grabación completa (cama continua)"
    usados = {}
    for k, o in origen.items():                                                    # regla: nada se repite entre tipos
        usados.setdefault(o, []).append(k)
    rep = {o: ks for o, ks in usados.items() if len({k.rsplit("_", 1)[0] for k in ks}) > 1}
    json.dump(origen, open(os.path.join(BANCO, "ORIGEN.json"), "w"), ensure_ascii=False, indent=1)
    print("banco:", resumen, "+ teclado_cama")
    if rep:
        print("OJO, un mismo sonido en dos tipos:", rep)


def _vetados():
    try:
        return json.load(open(VETADOS))
    except (OSError, ValueError):
        return {}


def vetar(nombres, quitar=False):
    """Veta (o desveta) sonidos del banco por nombre ("pop_3"). Se guarda su ORIGEN, así el veto sobrevive a reconstruir el banco."""
    origen = json.load(open(os.path.join(BANCO, "ORIGEN.json"))); vet = _vetados()
    for n in nombres:
        if quitar:
            vet.pop(n, None); print("desvetado:", n)
        elif n in origen:
            vet[n] = origen[n]; print(f"vetado: {n} ({origen[n]})")
        else:
            print("no existe en el banco:", n)
    json.dump(vet, open(VETADOS, "w"), ensure_ascii=False, indent=1)


# ================================================================== eventos → sonidos (presets + raleo)
def resolver(cues):
    """Traduce eventos semánticos a sonidos del banco. Devuelve (sonidos, silencios por diseño, desconocidos)."""
    out, silencio, desconocidos = [], [], []
    for c in cues:
        ev = c["tipo"]
        if ev in PRESETS:
            p = PRESETS[ev]
            if p is None:
                silencio.append(c); continue
            gesto = isinstance(p, list)                   # un gesto de varios sonidos (doble clic, ⌘V) no se ralea por dentro
            for tipo, extra in (p if gesto else [p]):
                s = {**c, **{k: v for k, v in extra.items() if k not in ("db", "dt")}, "tipo": tipo, "evento": ev}
                if gesto:
                    s["serie"] = True
                s["db"] = c.get("db", 0) + extra.get("db", 0)
                s["t"] = c["t"] + extra.get("dt", 0)
                out.append(s)
        elif ev in PERFIL:
            out.append({**c, "evento": ev})
        else:
            desconocidos.append(c)
    return sorted(out, key=lambda s: s["t"]), silencio, desconocidos


def ralear(sonidos):
    """Raleo de editor: separación mínima por tipo, fatiga por repetición, enmascarado por prioridad, densidad máxima
    y unión de tramos de tecleo. Las series diseñadas ("serie": true) no se ralean ni se fatigan.
    Devuelve (sonidos que quedan, informe de cambios)."""
    R, informe = RALEO, []
    pf = lambda s: PERFIL[s["tipo"]]
    # 1) tecleo: unir tramos que se tocan
    camas, resto = [s for s in sonidos if s["tipo"] == "teclado"], [s for s in sonidos if s["tipo"] != "teclado"]
    unidas = []
    for s in sorted(camas, key=lambda s: s["t"]):
        if unidas and s["t"] <= unidas[-1]["t"] + unidas[-1].get("dur", 0.5) + R["union_teclado"]:
            u = unidas[-1]; u["dur"] = max(u.get("dur", 0.5), s["t"] + s.get("dur", 0.5) - u["t"]); informe.append(("unido", s))
        else:
            unidas.append(dict(s))
    # 2) separación mínima por tipo
    quedan, ult = [], {}
    for s in resto:
        if not s.get("serie") and s["tipo"] in ult and s["t"] - ult[s["tipo"]] < pf(s)["sep"] - 1e-6:
            informe.append(("separación", s)); continue
        ult[s["tipo"]] = s["t"]; quedan.append(dict(s))
    # 3) fatiga por repetición (mismo tipo encadenado)
    racha = {}
    for s in quedan:
        t0, n = racha.get(s["tipo"], (-9, 0))
        n = n + 1 if s["t"] - t0 < R["fatiga_ventana"] else 0
        racha[s["tipo"]] = (s["t"], n)
        if n and not s.get("serie"):
            s["db"] = s.get("db", 0) - min(R["fatiga_max"], n * R["fatiga_db"]); informe.append((f"fatiga -{min(R['fatiga_max'], n * R['fatiga_db']):.0f} dB", s))
    # 4) enmascarado por prioridad (una serie es decorativa: no tapa a nadie)
    descartar = set()
    for i, s in enumerate(quedan):
        cerca = [o for o in quedan if o is not s and not o.get("serie") and pf(o)["prio"] < pf(s)["prio"] and abs(o["t"] - s["t"]) < R["mov_choque"]]
        if pf(s)["bus"] == "movimiento" and cerca:
            descartar.add(i); informe.append(("choque con " + cerca[0]["tipo"], s)); continue
        if any(abs(o["t"] - s["t"]) < R["mascara_ventana"] for o in cerca) and not s.get("serie"):
            s["db"] = s.get("db", 0) - R["mascara_db"]; informe.append((f"tapado por {cerca[0]['tipo']} -{R['mascara_db']:.0f} dB", s))
    quedan = [s for i, s in enumerate(quedan) if i not in descartar]
    # 5) densidad máxima: una serie del mismo tipo cuenta como UN gesto y nunca se descarta
    fuera = set()
    for i, s in enumerate(quedan):
        vent = [j for j, o in enumerate(quedan) if j not in fuera and s["t"] <= o["t"] < s["t"] + R["densidad_ventana"]]
        cuenta = lambda v: len({("serie", quedan[j]["tipo"]) if quedan[j].get("serie") else j for j in v})
        while cuenta(vent) > R["densidad_max"]:
            cand = [j for j in vent if not quedan[j].get("serie")]
            if not cand:
                break
            j = max(cand, key=lambda j: (pf(quedan[j])["prio"], quedan[j]["t"]))
            fuera.add(j); vent.remove(j); informe.append(("densidad", quedan[j]))
    quedan = [s for i, s in enumerate(quedan) if i not in fuera]
    return sorted(unidas + quedan, key=lambda s: s["t"]), informe


# ================================================================== mezcla
_cache = {}


def _muestra(p):
    if p not in _cache:
        y, _ = sf.read(p, dtype="float32")
        _cache[p] = (y, int(np.argmax(np.abs(y))))
    return _cache[p]


def _opciones(tipo):
    vet = set(_vetados())
    return [o for o in sorted(glob.glob(os.path.join(BANCO, f"{tipo}_*.wav"))) if os.path.basename(o)[:-4] not in vet]


def _tramo_teclado(c, rnd):
    """Tramo continuo de tecleo real con fundidos de 40/90 ms (nada cortado), elegido entre los más parejos de la grabación."""
    cama, _ = _muestra(os.path.join(BANCO, "teclado_cama.wav"))
    d = int(c.get("dur", 0.5) * SR)
    w = int(0.125 * SR); vrms = np.array([np.sqrt(np.mean(cama[i:i + w] ** 2)) for i in range(0, len(cama) - w, w)])
    nv = max(1, -(-d // w)); vdb = 20 * np.log10(vrms + 1e-9)
    tramos = sorted(range(max(1, len(vdb) - nv)), key=lambda i: -vdb[i:i + nv].min())[:3]
    off = rnd.choice(tramos) * w
    y = cama[off:off + d].copy(); fi, fo = min(int(0.04 * SR), len(y) // 3), min(int(0.09 * SR), len(y) // 3)
    y[:fi] *= np.sin(np.linspace(0, np.pi / 2, fi)) ** 2; y[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2
    return y


def pico_real(st):
    """Pico real (dBTP) medido con sobremuestreo x4 (soxr)."""
    return 20 * np.log10(np.abs(librosa.resample(st, orig_sr=SR, target_sr=SR * 4, res_type="soxr_hq")).max() + 1e-12)


def colocar(sonidos, dur, semilla=11):
    """Coloca cada sonido en su muestra exacta (anclado a su pico) en el bus que le toca. Devuelve {bus: estéreo}."""
    rnd = random.Random(semilla)
    n = int((dur + 2) * SR)
    buses = {b: np.zeros((2, n), np.float32) for b in BUSES}
    ultimo = {}
    for c in sonidos:
        tipo = c["tipo"]; pf = PERFIL[tipo]
        if tipo == "teclado":
            y, pk = _tramo_teclado(c, rnd), 0
        else:
            ops = _opciones(tipo)
            if not ops:
                continue
            p = rnd.choice([o for o in ops if o != ultimo.get(tipo)] or ops); ultimo[tipo] = p   # nunca la misma dos veces seguidas
            y, pk = _muestra(p)
        tono = c.get("tono", 0) + rnd.uniform(-1, 1) * pf["var_tono"]
        if abs(tono) > 0.01:   # remuestreo soxr de alta calidad (la interpolación lineal producía aliasing: sonaba a raspado)
            f = 2 ** (tono / 12)
            y = librosa.resample(y, orig_sr=int(SR * f), target_sr=SR, res_type="soxr_hq").astype(np.float32); pk = int(pk / f)
        g = 10 ** ((pf["db"] + c.get("db", 0) + BUSES[pf["bus"]] + rnd.uniform(-1, 1) * pf["var_db"]) / 20)
        pan = float(np.clip(c.get("pan", 0) + rnd.uniform(-1, 1) * pf["var_pan"], -0.8, 0.8))
        gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        ini = int(round(c["t"] * SR)) - (pk if c.get("ancla", "pico") == "pico" else 0)
        a, b = max(0, ini), min(n, ini + len(y))
        if b <= a:
            continue
        seg = y[a - ini:b - ini] * g
        buses[pf["bus"]][0, a:b] += seg * gl; buses[pf["bus"]][1, a:b] += seg * gr
    return buses


def masterizar(st):
    """Pasa-altos 35 Hz + compresión suave + ganancia FIJA + techo de pico real (limitador solo si hace falta) + fundidos de 10 ms."""
    st = Pedalboard([HighpassFilter(35), Compressor(threshold_db=-20, ratio=2.0, attack_ms=4, release_ms=120)])(st, SR)
    st = st * 10 ** (GANANCIA_MASTER_DB / 20)
    limitado = False
    if pico_real(st) > TECHO_DBTP:
        st = Pedalboard([Limiter(threshold_db=TECHO_DBTP - 1.0, release_ms=60)])(st, SR); limitado = True
        tp = pico_real(st)
        if tp > TECHO_DBTP:
            st = st * 10 ** ((TECHO_DBTP - tp) / 20)
    k = int(0.01 * SR); st[:, :k] *= np.linspace(0, 1, k); st[:, -k:] *= np.linspace(1, 0, k)
    return st, limitado


def mezclar(cues, dur, salida, semilla=11, stems=None, informe=False):
    sonidos, silencio, desconocidos = resolver(cues)
    sonidos, cambios = ralear(sonidos)
    buses = colocar(sonidos, dur, semilla)
    n = int(round(dur * SR))
    st, limitado = masterizar(sum(buses.values())[:, :n].copy())
    sf.write(salida, st.T, SR, subtype="PCM_24")
    lufs = pyln.Meter(SR).integrated_loudness(st.T)
    print(f"mezcla: {len(cues)} eventos → {len(sonidos)} sonidos · {len(silencio)} en silencio por diseño · {len(cambios)} ajustes de raleo"
          f" · {lufs:.1f} LUFS · pico real {pico_real(st):.1f} dBTP{' · limitador actuó' if limitado else ''} → {salida}")
    if desconocidos:
        print("  eventos sin preset ni tipo (no suenan):", sorted({c["tipo"] for c in desconocidos}))
    if informe:
        for motivo, s in cambios:
            print(f"  {s['t']:7.3f} s  {s.get('evento', s['tipo']):14s} → {s['tipo']:9s} {motivo}")
    if stems:   # pistas por bus para el editor (misma ganancia fija; sumadas ≈ la mezcla antes de compresor y techo)
        os.makedirs(stems, exist_ok=True)
        for b, x in buses.items():
            if np.abs(x).max() > 0:
                sf.write(os.path.join(stems, f"{os.path.basename(salida)[:-4]}_{b}.wav"), (x[:, :n] * 10 ** (GANANCIA_MASTER_DB / 20)).T, SR, subtype="PCM_24")
        print("  stems por bus →", stems)
    return salida


def unir_video(video, wav, salida):
    """Copia el video tal cual (nivel 4.0 intacto) y le agrega el audio en AAC 48 kHz."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", salida], check=True)
    print("video con audio →", salida)


def tabla_eventos():
    for ev, p in PRESETS.items():
        if p is None:
            print(f"  {ev:16s} silencio")
        else:
            print(f"  {ev:16s} " + " + ".join(f"{t}{'' if not x else ' ' + json.dumps(x)}" for t, x in (p if isinstance(p, list) else [p])))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "banco":
        construir_banco()
    elif a[0] == "mezclar":
        cues = json.load(open(a[1])); dur = float(a[2]); out = a[3]
        mezclar(cues, dur, out, stems=a[a.index("--stems") + 1] if "--stems" in a else None, informe="--informe" in a)
        if "--video" in a:
            unir_video(a[a.index("--video") + 1], out, a[a.index("--salida") + 1])
    elif a[0] in ("vetar", "desvetar"):
        vetar(a[1:], quitar=a[0] == "desvetar")
    elif a[0] == "eventos":
        tabla_eventos()
