# Pasa las transcripciones de cada toma a tiempos del MONTAJE (la secuencia del .fcproj que recortó el usuario).
# Uso: python3 kit/montaje/linea.py proyecto.fcproj tomas.json salida/linea.json
#   tomas.json = {"<id del medio>": "ruta/transcripcion.json", ...}   (ids: `filmcraft-cli --project P inspect project`)
# Salida: [[ini, fin, palabra, id_medio], ...] ordenada, en segundos del montaje. Sirve para:
#   - escribir las escenas de apoyo al ritmo de lo que ella dice (ver.py)
#   - cortar en silencios al cambiar de esquina (armar_soporte.py)
import json, sys

T = 254016000000
P, TOMAS, OUT = sys.argv[1:4]
d = json.load(open(P))
seq = next(it['kind']['Sequence'] for it in d['project']['items'].values()
           if isinstance(it.get('kind'), dict) and 'Sequence' in it['kind'])
tr = {int(k): json.load(open(v)) for k, v in json.load(open(TOMAS)).items()}
out = []
for vt in seq['video_tracks']:
    for c in vt['items']:
        if c['item'] not in tr:
            continue
        s, du, a, sp = c['start'] / T, c['duration'] / T, c['source_in'] / T, c.get('speed', 1.0) or 1.0
        for seg in tr[c['item']]:
            for w in seg['w']:
                m = (w[0] + w[1]) / 2
                if a <= m < a + du * sp:
                    out.append([round(s + max(0, w[0] - a) / sp, 2), round(s + min(du * sp, w[1] - a) / sp, 2), w[2].strip(), c['item']])
out.sort()
json.dump(out, open(OUT, 'w'), ensure_ascii=False)
print(len(out), 'palabras →', OUT)
