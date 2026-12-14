#!/usr/bin/env python3
"""Cámara automática con el estilo medido en el reel de referencia (lo que el agente aplicó a Pieza 2):
- arranque: empuje hacia la cara (1,0 → 1,2 en 0,6 s, frenando);
- idea nueva (cambio de plano detectado, salto grande en la fuente o cambio de medio): flash blanco de 2 f + asentamiento 106 → 100 % en 0,4 s;
- jump cut dentro de la misma idea: cambia de encuadre (alterna abierto ↔ cerrado 115 %) para disimular el corte;
- planos abiertos (cara < 8 % del alto): se trabaja más cerca (×1,3);
- la cámara entra y se queda quieta: nunca flota.
Respeta los tramos con "camara_manual". Pone un golpe corto en cada flash y aire al empuje inicial (sonidos "auto").

    python camara.py <proyecto> '{"flashes": true, "sonidos": true}'
"""
import json, os
import numpy as np
from proyecto import args, carpeta, cargar, op, tramos

SALTO_IDEA = 1.5      # s de fuente saltados entre tramos para considerarlo otra idea (además de los cambios de plano)


def alto_cara(p, d):
    m = p["medios"][d["medio"]]
    if not m.get("caras"):
        return None
    datos = json.load(open(os.path.join(carpeta(p["nombre"]), m["caras"])))["datos"]
    hs = [x["cara"][3] for x in datos if x["cara"] and d["in"] * 30 <= x["f"] <= d["out"] * 30]
    return float(np.median(hs)) if hs else None


def main():
    nombre, a = args()
    p = cargar(nombre)
    ts = tramos(p)
    lote, flashes, prev_s = [], [], 1.0
    for d in ts:
        k = d["k"]
        prev = ts[k - 1] if k else None
        cortes = p["medios"][d["medio"]].get("planos") or []
        otra_toma = bool(prev) and any(prev["out"] - 0.1 <= c <= d["in"] + 0.1 for c in cortes)
        nueva = k == 0 or prev["medio"] != d["medio"] or otra_toma or d["in"] - prev["out"] > SALTO_IDEA or d["in"] < prev["out"] - 0.05
        fh = alto_cara(p, d)
        base = 1.3 if fh is not None and fh < 0.08 else 1.0
        if k == 0:
            esc, tr = [[0, base, ""], [0.6, round(base * 1.2, 3), "out"]], None
        elif nueva:
            esc, tr = [[0, round(base * 1.06, 3), ""], [0.4, base, "out"]], ("flash" if a.get("flashes", True) else None)
        else:
            s = round(base * 1.15, 3) if prev_s < base * 1.1 else base
            esc, tr = [[0, s, ""]], None
        if d.get("camara_manual"):
            prev_s = (d.get("escala") or [[0, 1, ""]])[-1][1]
            continue
        prev_s = esc[-1][1]
        if tr == "flash":
            flashes.append(d["e_in"])
        lote.append({"op": "cambiar", "args": {"tipo": "tramos", "id": d["id"], "campos": {"escala": esc, "transicion": tr}}})
    if a.get("sonidos", True):
        for s in p.get("sonidos", []):
            if s.get("auto"):
                lote.append({"op": "borrar", "args": {"tipo": "sonidos", "id": s["id"]}})
        for t in flashes:
            lote.append({"op": "agregar", "args": {"tipo": "sonidos", "obj": {"nombre": "clic_4", "t": round(t, 3), "db": -9, "auto": True}}})
        if ts:
            lote.append({"op": "agregar", "args": {"tipo": "sonidos", "obj": {"nombre": "whoosh_3", "t": 0, "db": -14, "auto": True}}})
    op(nombre, "lote", {"ops": lote}, f"cámara automática: {len(ts)} tramos, {len(flashes)} flashes")
    print(f"✓ cámara en {len(ts)} tramos · {len(flashes)} flashes", flush=True)


if __name__ == "__main__":
    main()
