"""Compara los tiempos de inicio de cada palabra (WordBoundary de edge-tts, voz/palabras.json) con los de whisper sobre la voz armada."""
import json, re, difflib, statistics as st, os
A = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(A, "palabras.json")))
W = [x for s in json.load(open(os.path.join(A, "voz_whisper.json"))) for x in s["w"]]
n = lambda s: re.sub(r"[^\wáéíóúñü]", "", s.lower())
a, b = [n(p["w"]) for p in P], [n(w[2]) for w in W]
d = []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == "equal":
        d += [(P[i1 + k]["w"], W[j1 + k][0] - P[i1 + k]["t0"]) for k in range(i2 - i1)]
    else:
        print("distinto:", [p["w"] for p in P[i1:i2]], "↔", [w[2] for w in W[j1:j2]])
ds = [abs(x) for _, x in d]
print(f"{len(d)}/{len(P)} palabras emparejadas · |Δ| mediana {st.median(ds) * 1000:.0f} ms · p90 {sorted(ds)[int(len(ds) * .9)] * 1000:.0f} ms · máx {max(ds) * 1000:.0f} ms")
for w, x in d:
    if abs(x) > 0.15: print("  >150 ms:", w, round(x, 3))
