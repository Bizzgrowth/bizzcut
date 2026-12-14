#!/usr/bin/env python3
"""Entiende un medio: dónde está la persona (visión por CPU) y qué partes están muertas. Las partes muertas se PROPONEN
(descartes en estado "propuesto"); no se corta nada hasta que alguien las aprueba en la interfaz o con el CLI.

Reglas de corte medidas en el reel de referencia (referencias/edicion-pieza-2/analisis.md):
- se dejan 85 ms antes de la primera palabra y 155 ms después de la última;
- pausas de más de 350 ms se recortan hasta dejar ~240 ms;
- arranques en falso: frase empezada y repetida enseguida → se queda la última toma;
- muletillas sueltas (um, uh, eh…).

    python analizar.py <proyecto> '{"medio": "bruto", "solo": "cortes"|"vision"}'
"""
import json, os, re
import numpy as np
from proyecto import args, carpeta, cargar, op, nota, ruta_medio, tramos

ANTES, DESPUES, PAUSA_MAX = 0.085, 0.155, 0.35
MULETILLAS = {"um", "uh", "uhm", "umm", "erm", "eh", "ehm", "em", "mm", "mmm", "hmm", "ah", "eeh", "mmh"}
norm = lambda w: re.sub(r"[^\wáéíóúñü']", "", w.lower())


def vision(nombre, mid, m):
    from vision import persona
    nota(nombre, f"mirando dónde está la persona en «{mid}» (YuNet + MediaPipe por CPU)…")
    datos = persona(ruta_medio(nombre, m, "proxy"), cada=3)
    rel = f"medios/{mid}.caras.json"
    json.dump({"cada": 3, "datos": datos}, open(os.path.join(carpeta(nombre), rel), "w"))
    return rel, datos


def planos(nombre, m, umbral=0.3):
    """Cambios de plano del medio (otra toma pegada en el mismo archivo), en s de la fuente."""
    import subprocess
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", ruta_medio(nombre, m, "proxy"), "-an", "-vf", f"select='gt(scene,{umbral})',showinfo",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    return [round(float(t), 3) for t in re.findall(r"pts_time:([\d.]+)", r)]


def propuestas(ws, dur):
    props = []
    if not ws:
        return props
    if ws[0]["start"] - ANTES > 0.15:
        props.append((0.0, ws[0]["start"] - ANTES, "inicio: preparación antes de hablar", 0.9))
    i, n = 0, len(ws)
    claves = [norm(w["palabra"]) for w in ws]
    while i < n:
        # arranque en falso: lo dicho desde i se repite empezando en j (la toma buena es la última)
        mejor = None
        for j in range(i + 1, min(n, i + 16)):
            k = 0
            while j + k < n and i + k < j and claves[i + k] == claves[j + k]:
                k += 1
            if k >= 2 and k >= (j - i) - 1:
                mejor = (j, k)
        if mejor:
            j, k = mejor
            a = (ws[i - 1]["end"] + ws[i]["start"]) / 2 if i else max(0, ws[i]["start"] - ANTES)
            b = ws[j]["start"] - ANTES
            frase = " ".join(w["palabra"] for w in ws[i:j])
            props.append((a, b, f"arranque en falso: dice «{frase}» y lo repite", 0.75))
            i = j
            continue
        if claves[i] in MULETILLAS:
            a = ws[i - 1]["end"] + 0.03 if i else max(0, ws[i]["start"] - 0.05)
            b = ws[i + 1]["start"] - ANTES if i + 1 < n else ws[i]["end"] + 0.05
            if b > a:
                props.append((a, b, f"muletilla «{ws[i]['palabra']}»", 0.7))
        if i + 1 < n:
            gap = ws[i + 1]["start"] - ws[i]["end"]
            if gap > PAUSA_MAX:
                a, b = ws[i]["end"] + DESPUES, ws[i + 1]["start"] - ANTES
                if b - a > 0.08:
                    larga = gap > 1.2
                    props.append((a, b, f"pausa de {gap * 1000:.0f} ms → queda en ~240 ms" + (" (posible cambio de toma)" if larga else ""), 0.9 if larga else 0.85))
        i += 1
    if dur - (ws[-1]["end"] + DESPUES) > 0.1:
        props.append((ws[-1]["end"] + DESPUES, dur, "final: después de la última palabra", 0.9))
    # une solapes
    props.sort()
    out = []
    for a, b, mot, c in props:
        if out and a <= out[-1][1] + 0.02:
            pa, pb, pm, pc = out[-1]
            out[-1] = (pa, max(pb, b), pm if mot == pm else f"{pm} + {mot}", min(pc, c))
        else:
            out.append((a, b, mot, c))
    return [(round(a, 3), round(b, 3), m, c) for a, b, m, c in out if b - a > 0.05]


def main():
    nombre, a = args()
    p = cargar(nombre)
    mid = a.get("medio") or next(iter(p["medios"]))
    m = dict(p["medios"][mid])
    lote = []
    if a.get("solo") != "cortes":
        rel, datos = vision(nombre, mid, m)
        m["caras"] = rel
        m["planos"] = planos(nombre, m)
        print(f"… {len(m['planos'])} cambios de plano: {m['planos']}", flush=True)
        lote.append({"op": "fijar", "args": {"campo": f"medios.{mid}", "valor": m}})
        # foco de cada tramo de este medio = centro mediano de la cara dentro del tramo (si nadie lo fijó a mano)
        for d in tramos(p):
            if d["medio"] != mid or d.get("foco_manual"):
                continue
            cs = [x["cara"] for x in datos if x["cara"] and d["in"] * 30 <= x["f"] <= d["out"] * 30]
            if cs:
                fx = float(np.median([c[0] + c[2] / 2 for c in cs])); fy = float(np.median([c[1] + c[3] / 2 for c in cs]))
                lote.append({"op": "cambiar", "args": {"tipo": "tramos", "id": d["id"], "campos": {"foco": [round(fx, 3), round(fy, 3)]}}})
        con = sum(1 for x in datos if x["cara"])
        print(f"… visión: cara en {con}/{len(datos)} muestras", flush=True)
    if a.get("solo") != "vision":
        ws = m.get("palabras") or []
        if not ws:
            nota(nombre, f"«{mid}» no tiene transcripción: no puedo proponer cortes por palabras todavía")
        else:
            nuevas = propuestas(ws, m["dur"])
            previas = [d for d in p.get("descartes", []) if d["medio"] == mid]
            for d in previas:
                if d["estado"] == "propuesto":
                    lote.append({"op": "borrar", "args": {"tipo": "descartes", "id": d["id"]}})
            decididas = [d for d in previas if d["estado"] != "propuesto"]
            n = 0
            for a_, b_, mot, conf in nuevas:
                if any(min(b_, d["b"]) - max(a_, d["a"]) > 0.5 * (b_ - a_) for d in decididas):
                    continue                                   # ya lo decidió un humano: no se vuelve a proponer
                lote.append({"op": "agregar", "args": {"tipo": "descartes", "obj": {"medio": mid, "a": a_, "b": b_, "motivo": mot,
                                                                                   "confianza": conf, "estado": "propuesto"}}})
                n += 1
            total = sum(b_ - a_ for a_, b_, _, _ in nuevas)
            print(f"… {n} propuestas de corte ({total:.1f} s de {m['dur']:.1f} s)", flush=True)
    if lote:
        op(nombre, "lote", {"ops": lote}, f"analizó «{mid}»")
    print("✓ análisis listo", flush=True)


if __name__ == "__main__":
    main()
