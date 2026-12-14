#!/usr/bin/env python3
"""Coloca cada subtítulo según dónde está la persona en ese momento y con el zoom que tiene el plano (el modelo del agente
para Pieza 2, el que mejor quedó): pecho en planos medios, hueco libre en planos abiertos, nunca la cara; zigzag entre
grupos de la misma toma; píldora o halo solo cuando el fondo lo pide. Usa kit/editor/colocacion.py.

    python colocar.py <proyecto> '{"solo": ["g3", "g4"]}'     (sin "solo": todos)
"""
import numpy as np
from proyecto import args, cargar, escala, grupos, op, ruta_medio, tramos
import colocacion as col

ZIGZAG = [0.0, 0.11, -0.09, 0.06, -0.12]


def main():
    nombre, a = args()
    p = cargar(nombre)
    W, H = p.get("ancho", 1080), p.get("alto", 1920)
    ts, gs = tramos(p), grupos(p)
    solo = set(a.get("solo") or [])
    vis = col.Vision()
    lote, z, prev_k = [], 0, None
    for gi, g in enumerate(gs):
        k = next((d["k"] for d in ts if d["e_in"] - 0.01 <= g["t0"] < d["e_out"]), None)
        if k is None:
            continue
        d = ts[k]
        if prev_k is None or ts[prev_k]["medio"] != d["medio"] or abs(d["in"] - ts[prev_k]["out"]) > 1.0:
            z = 0                                           # toma nueva: el zigzag vuelve al centro
        prev_k = k
        if solo and g["id"] not in solo:
            z += 1
            continue
        video = ruta_medio(nombre, p["medios"][d["medio"]])
        r0, r1 = max(0.0, g["t0"] - d["e_in"]), min(d["e_out"], g["v1"]) - d["e_in"]
        b0, b1 = d["in"] + r0, d["in"] + max(r0 + 0.05, r1)
        esc = col.escena(vis, video, sorted({b0, (b0 + b1) / 2, min(d["out"] - 0.03, b1)}))
        s = max(escala(d.get("escala"), tr) for tr in np.linspace(r0, max(r0, r1), 5))
        esc = col.transformar(esc, s, d.get("foco") or (0.5, 0.45))
        pos = col.colocar(esc, g, x_pref_dx=ZIGZAG[z % len(ZIGZAG)], alterno=gi, W=W, H=H)
        z += 1
        campos = {"x": pos["x"], "y_clave": pos["y_clave"], "alin": pos["alin"], "tam_clave": pos["tam_clave"],
                  "pildora": pos["pildora"], "halo": pos["halo"], "modo": pos["modo"]}
        lote.append({"op": "cambiar", "args": {"tipo": "grupos", "id": g["id"], "campos": campos}})
        print(f"  {g['t0']:6.2f}  {g['clave']:>18s}  x={pos['x']:4d} y={pos['y_clave']:4d} {pos['alin']:6s} {pos['modo']}", flush=True)
    op(nombre, "lote", {"ops": lote}, f"colocó {len(lote)} subtítulos según la persona y el zoom")
    print(f"✓ {len(lote)} subtítulos colocados", flush=True)


if __name__ == "__main__":
    main()
