# Muestra lo que dice Dayanne entre A y B (segundos del montaje), con tiempos relativos a A: son los beats de una escena.
# Uso: python3 kit/montaje/ver.py linea.json A B
import json, sys

L = json.load(open(sys.argv[1]))
a, b = float(sys.argv[2]), float(sys.argv[3])
line, t0 = [], None
for s, e, w, k in L:
    if a - 0.05 <= s < b:
        if t0 is None or s - t0 > 3.0 or len(line) > 10:
            if line:
                print(' '.join(line))
            line, t0 = [f'[{s - a:6.2f}]'], s
        line.append(w)
print(' '.join(line))
