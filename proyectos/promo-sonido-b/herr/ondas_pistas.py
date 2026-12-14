"""Ondas reales por pista para la línea de tiempo de "acomoda" (solo lee salida/stems; no toca el audio).
Escribe ondas.js → window.O = {ventana:[t0,t1], pistas:{nombre:{max:[...], min:[...]}}, golpes:{nombre:[t,...]}}."""
import json, numpy as np, soundfile as sf, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
T0, T1, N = 19.333, 24.667, 320
PISTAS = {"BOMBO": ["musica_bombo"], "CAJA": ["musica_caja"], "HI-HAT": ["musica_hat", "musica_platillos"],
          "BAJO": ["musica_bajo"], "PIANO": ["musica_piano"], "EFECTOS": ["fx"]}
def env(nombres):
    y = None
    for n in nombres:
        a, sr = sf.read(R / "salida/stems" / f"{n}.wav", dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
        y = a if y is None else y + a
    seg = y[int(T0 * sr):int(T1 * sr)]; k = len(seg) // N
    b = seg[:k * N].reshape(N, k); mx, mn = b.max(1), b.min(1)
    pk = max(np.abs(mx).max(), np.abs(mn).max(), 1e-6)
    return {"max": [round(float(v / pk), 3) for v in mx], "min": [round(float(v / pk), 3) for v in mn]}
O = {"ventana": [T0, T1], "pistas": {k: env(v) for k, v in PISTAS.items()}}
(R / "ondas.js").write_text("window.O = " + json.dumps(O, separators=(",", ":")) + ";\n")
print({k: len(v["max"]) for k, v in O["pistas"].items()})
