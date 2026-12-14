import sys, json, cv2, numpy as np
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/proyectos/editar-con-claude/v4"); from ojos import medir
meta = json.load(open("muro/muro.json")); malos = []
for m in meta:
    a = np.load(f"muro/teja_{m['k']:02d}.npy"); vals = []
    for j in range(0, len(a), 3):
        r = medir(cv2.resize(a[j], (432, 768))); vals.append(r["blink"] if r else None)
    v = [x for x in vals if x is not None]; mx = max(v) if v else None
    print(m["k"], m["toma"], m["t"], m["efecto"], "max", mx, "sin cara", sum(x is None for x in vals), flush=True)
    if mx is None or mx >= 0.35: malos.append(m["k"])
print("MALOS", malos)
