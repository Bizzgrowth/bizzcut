# Junta las medidas de las capturas (puntos lógicos de la página de Safari) en escenas/medidas.json.
import json, os
A = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(A, "..", "capturas")
v = json.load(open(os.path.join(C, "vega", "entrar.json")))
r = json.load(open(os.path.join(C, "restrepo", "medidas.json")))
s = json.load(open(os.path.join(C, "restrepo", "simulador.json")))
MR = {"vega": {**v, "menu": {"exp": [70, 249, 101, 22], "con": [70, 331, 80, 22], "hon": [70, 451, 160, 22]}}}
MR["menu_r"] = {k[2:]: r[k] for k in r if k.startswith("m_")}
for k in ("tab_horario", "serv_ases", "serv_cab", "st1", "st4", "comp_nunca", "comp_pasar", "comp_cuando"):
    if r.get(k): MR[k] = r[k]
if r.get("comp_mientras"): MR["comp_pasar_alto"] = r["comp_mientras"][1] - r["comp_pasar"][1] - 4
MR["comp_y1"] = max(0, r["comp_nunca"][1] - 230)
MR["comp_y2"] = max(0, r["comp_pasar"][1] - 300)
D = 1506
mt, qt = r["con_meta_t"], r["con_qr_t"]
MR["con_meta"] = [mt[0] - 64, mt[1] - 24, D - (mt[0] - 64), (qt[1] - 24 - 16) - (mt[1] - 24)]
MR["con_qr"] = [qt[0] - 64, qt[1] - 24, D - (qt[0] - 64), 214]
MR["con_y"] = max(0, mt[1] - 90)
kt = r["claves_t"]
MR["claves"] = [kt[0] - 18, kt[1] - 20, D - (kt[0] - 18), 410]
MR["claves_y"] = max(0, kt[1] - 330)
MR["serv_y"] = max(0, r["serv_ases"][1] - 600)
MR["entrar_marca"] = [190, 380]
tx = s["texto"]
MR["sim"] = {"texto": tx, "enviar": s["enviar"], "frases": s["frases"], "cab_caja": [s["cab"][0] - 60, s["cab"][1] - 10, 420, (s["tel"][1] + s["tel"][3]) - s["cab"][1] + 20],
             "cam": [s["mensajes"][0] + s["mensajes"][2] / 2, s["mensajes"][1] + s["mensajes"][3] * 0.62]}
json.dump(MR, open(os.path.join(A, "medidas.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(MR, ensure_ascii=False)[:1500])
