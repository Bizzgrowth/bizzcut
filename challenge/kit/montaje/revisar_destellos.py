# Busca "glitches" en mp4: una zona que cambia de golpe y vuelve a su estado anterior en menos de medio segundo
# (algo que aparece y desaparece), y saltos secos de un fotograma. Sin abrir reproductores.
# Uso: python3 kit/montaje/revisar_destellos.py salida/*.mp4
# Cada aviso es (segundo, fotogramas que duró, zonas afectadas). Revisar los avisos con una hoja de fotogramas:
#   ffmpeg -i X.mp4 -vf "select='between(n\,N-1\,N+12)',scale=640:-1,tile=4x4" -vsync vfr -frames:v 1 hoja.jpg
# (por número de fotograma: con -ss antes de -i la hoja puede salir de otro segundo).
# Un pulso o un clic intencional también aparece: lo que importa es que tenga sentido con lo que se narra.
import subprocess, sys
import numpy as np

W, H, TS = 192, 108, 6


def fotogramas(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


for p in sys.argv[1:]:
    f = fotogramas(p)
    n = len(f)
    t = f.reshape(n, H // TS, TS, W // TS, TS).mean(axis=(2, 4))
    vuelve, secos = [], []
    i = 1
    while i < n - 1:
        m0 = np.abs(t[i] - t[i - 1]) > 18
        if m0.sum() >= 2:
            for k in range(1, 16):
                if i + k >= n:
                    break
                atras = (np.abs(t[i + k] - t[i - 1]) < 4) & m0
                if atras.sum() >= max(2, 0.8 * m0.sum()):
                    vuelve.append((round(i / 30, 2), k, int(m0.sum())))
                    i += k
                    break
        i += 1
    d = (np.abs(np.diff(t, axis=0)) > 20).sum(axis=(1, 2))
    for j in range(1, n - 2):
        if d[j] >= 3 and d[j - 1] < 2 and d[j + 1] < 2:
            secos.append((round((j + 1) / 30, 2), int(d[j])))
    print(f'{p.split("/")[-1]} · {n} fotogramas')
    print('  aparece y vuelve:', vuelve[:30] or 'nada')
    print('  saltos secos:   ', secos[:30] or 'nada')
