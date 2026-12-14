# Palabras del texto (voz/texto.md) con los tiempos de voz/voz.json, en tiempo de VIDEO (voz + LEAD s de aire).
# Escribe video/palabras.json y video/escenas.json (ventana de cada escena, cortes en los silencios entre párrafos).
import json, os, sys
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/proyectos/tutorial-crm/voz")
from alinear import alinear, palabras_de_texto
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAD, COLA = 0.5, 1.0
texto = open(os.path.join(T, "voz/texto.md"), encoding="utf-8").read()
parr = [p.strip() for p in texto.split("\n\n") if p.strip() and not p.startswith("#")]
nue = [[a, b, t.strip()] for s in json.load(open(os.path.join(T, "voz/voz.json"))) for a, b, t, _ in s["w"]]
ref, idx = [], []
for k, p in enumerate(parr):
    for wd in palabras_de_texto(p):
        ref.append(wd); idx.append(k)
# tiempos de referencia continuos
t = 0
for r in ref:
    d = r[1] - r[0]; r[0] = t; r[1] = t + d; t += d + 0.05
DUR = 122.36
par, emp = alinear(ref, nue, DUR)
pal = [[round(a + LEAD, 3), round(b + LEAD, 3), r[2]] for (a, b), r in zip(par, ref)]
json.dump(pal, open(os.path.join(T, "video/palabras.json"), "w"), ensure_ascii=False)
print("sin pareja:", [ref[i][2] for i, e in enumerate(emp) if not e])
ini = {}
for k in range(len(parr)):
    ws = [p for p, j in zip(pal, idx) if j == k]
    ini[k] = (ws[0][0], ws[-1][1])
    print(k + 1, round(ws[0][0], 2), round(ws[-1][1], 2), parr[k][:60])
cl = next(p for p in pal if p[2].startswith("clonamos"))
cortes = [0, round(cl[0] - 0.35, 2)]
for k in [1, 3, 4, 5, 6, 7, 8, 9, 10, 11]:
    cortes.append(round((ini[k][1] + ini[k + 1][0]) / 2, 2))
# el resumen final de la instalación se queda hasta «Ya en el panel»
pan = next(p for p in pal if p[2] == 'panel')
cortes[3] = round(pan[0] - 0.1, 2)
# el PDF de la prueba se queda hasta «…que atiende»
atd = next(p for p in pal if p[2] == 'atiende')
cortes[9] = round(atd[0] - 0.1, 2)
cortes.append(round(DUR + LEAD + COLA, 2))
nombres = ["t01_github", "t02_clonar", "t03_instalar", "t04_panel", "t05_partidas", "t06_precios", "t07_marca", "t08_etapas",
           "t09_prueba", "t10_agente", "t11_conectar", "t12_cierre"]
# cuadros enteros
cortes = [round(round(c * 30) / 30, 4) for c in cortes]
esc = {n: [cortes[i], cortes[i + 1]] for i, n in enumerate(nombres)}
json.dump(esc, open(os.path.join(T, "video/escenas.json"), "w"), indent=1)
for n, (a, b) in esc.items(): print(n, a, b, round(b - a, 2))
