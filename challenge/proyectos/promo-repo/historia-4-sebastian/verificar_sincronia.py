#!/usr/bin/env python3
"""Sincronía palabra → evento medida en el video final (sin reproductor): para cada evento, la zona de la pantalla donde
ocurre y la palabra que lo dispara. Busca el primer fotograma (de −0,17 s a +0,6 s alrededor de la palabra) en que esa zona cambia de
golpe entre fotogramas consecutivos y da la diferencia con el fotograma en que empieza la palabra (audible).
Uso: python3 verificar_sincronia.py salida/final.mp4 [hoja.jpg]"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "escenas"))
from comun import Escena, FPS  # noqa: E402

EV = [  # escena, palabra, evento, zona (x, y, w, h) en 1080x1920
    ("01_gancho", "fin de semana", "calendario pasa el fin de semana", (58, 300, 170, 190)),
    ("01_gancho", "y no sabe", "aparece el buscador", (820, 270, 70, 90)),
    ("02_jefa", "seis", "el minutero llega a las 6", (128, 590, 28, 40)),
    ("02_jefa", "entrar,", "punto 1 «Entrar» (inserto de la nota)", (220, 440, 300, 80)),
    ("02_jefa", "pedido", "punto 2 «Cargar un pedido»", (220, 552, 500, 80)),
    ("02_jefa", "cuarenta", "aparecen las 40 personas", (116, 830, 380, 180)),
    ("03_panico", "cámara.", "globo de la cámara tachada", (110, 310, 220, 180)),
    ("04_grabador", "traba.", "aviso «no responde»", (420, 520, 240, 80)),
    ("05_bus", "Saca", "sube el brazo con el celular", (300, 880, 220, 260)),
    ("05_bus", "notas", "burbuja de nota de voz", (80, 300, 330, 90)),
    ("06_celular", "Una", "nota «Paso 1» en la lista", (260, 470, 440, 100)),
    ("06_celular", "deja", "sale «Mover a»", (260, 900, 440, 200)),
    ("07_lunes", "notas", "se seleccionan las notas en la carpeta", (160, 440, 500, 80)),
    ("07_lunes", "salió", "primera pantalla grande", (100, 320, 700, 400)),
    ("08_tutorial", "correo", "se escribe el correo", (304, 578, 200, 34)),
    ("08_tutorial", "clave.", "se escribe la clave", (304, 690, 200, 30)),
    ("08_tutorial", "nuevo", "se abre «Nuevo pedido»", (930, 520, 100, 260)),
    ("08_tutorial", "cliente.", "se escribe el cliente", (500, 498, 160, 30)),
    ("08_tutorial", "tablero", "cambia al tablero", (300, 330, 700, 140)),
    ("08_tutorial", "semana.", "crecen las barras", (314, 700, 660, 110)),
    ("09_sincronia", "justo", "la primera palabra se une a su corte", (244, 676, 110, 34)),
    ("09_sincronia", "Ni una", "pista de cámara vacía", (240, 860, 660, 130)),
    ("10_jefa", "dos veces.", "contador «Visto 1 → 2 veces»", (236, 278, 56, 64)),
    ("10_jefa", "hablé.", "su nota de voz", (610, 300, 280, 80)),
    ("11_tarjeta", "Escríbenos", "botón «Escríbenos por DM»", (126, 1000, 720, 130)),
]


def fotogramas(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=540:960,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 960, 540)


def main():
    video = sys.argv[1]
    F = fotogramas(video)
    filas, peor = [], 0
    for esc, pal, desc, zona in EV:
        x, y, w, h = (v // 2 for v in zona)
        E = Escena(esc)
        tp = E.t0 + E.w(pal)
        fp = round(tp * FPS)
        a, b = max(1, fp - 5), min(len(F) - 1, fp + 18)   # ventana −0,17 s … +0,6 s
        d = [np.mean(np.abs(F[i, y:y + h, x:x + w].astype(np.int16) - F[i - 1, y:y + h, x:x + w].astype(np.int16))) for i in range(a, b)]
        base = np.median(np.array([np.mean(np.abs(F[i, y:y + h, x:x + w].astype(np.int16) - F[i - 1, y:y + h, x:x + w].astype(np.int16))) for i in range(max(1, fp - 40), fp - 20)]))
        umbral = max(2.0, base * 3 + 1.0)
        k = next((i for i, v in enumerate(d) if v > umbral), None)
        if k is None:
            filas.append(f"{esc:13s} «{pal}» → {desc}: SIN CAMBIO detectado (revisar)")
            continue
        fe = a + k
        dif = (fe - fp) / FPS
        peor = max(peor, abs(dif))
        filas.append(f"{esc:13s} «{pal:13s}» palabra f{fp:5d} ({tp:6.2f} s) · evento f{fe:5d} · {dif * 1000:+5.0f} ms · {desc}")
    print("\n".join(filas))
    print(f"desfase máximo |{peor * 1000:.0f}| ms")


main()
