# Pasa las fotos y medidas de la sesión 5 a capturas/restrepo (lo viejo va a la papelera, no se borra nada).
import json, os, shutil, sys, time
H = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(H, "..", "capturas")
N, V = os.path.join(C, sys.argv[1] if len(sys.argv) > 1 else "restrepo5"), os.path.join(C, "restrepo")
FUERA = tuple(sys.argv[2].split(",")) if len(sys.argv) > 2 else ()
PAP = "/tmp/bizzcut-papelera/restrepo_" + time.strftime("%H%M%S"); os.makedirs(PAP, exist_ok=True)
for f in sorted(os.listdir(N)):
    if not f.endswith(".png") or (FUERA and f.startswith(FUERA)): continue
    if os.path.exists(os.path.join(V, f)): shutil.move(os.path.join(V, f), os.path.join(PAP, f))
    shutil.copy2(os.path.join(N, f), os.path.join(V, f)); print("foto", f)
m = json.load(open(os.path.join(V, "medidas.json"))); shutil.copy2(os.path.join(V, "medidas.json"), os.path.join(PAP, "medidas.json"))
n = json.load(open(os.path.join(N, "medidas.json")))
m.update({k: v for k, v in n.items() if v and not (FUERA and k.startswith(FUERA))}); json.dump(m, open(os.path.join(V, "medidas.json"), "w"), indent=1)
print("medidas", {k: n[k] for k in n})
