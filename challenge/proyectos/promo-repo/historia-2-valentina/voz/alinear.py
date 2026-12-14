"""Une las palabras del guion con los tiempos de whisper (corrige lo que oyó mal). → voz/palabras.json"""
import json, re, difflib
g = open("guion.txt", encoding="utf-8").read().split()
w = [x for s in json.load(open("voz/voz_whisper.json")) for x in s["w"]]
norm = lambda s: re.sub(r"[^\wáéíóúñü]", "", s.lower())
a, b = [norm(x) for x in g], [norm(x[2]) for x in w]
out = [None] * len(g)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == "equal" or (i2 - i1) == (j2 - j1):
        for k in range(i2 - i1): out[i1 + k] = [w[j1 + k][0], w[j1 + k][1]]
    else:
        print("difiere:", g[i1:i2], [x[2] for x in w[j1:j2]])
        if j2 > j1:   # reparte el tramo de whisper entre las palabras del guion
            t0, t1 = w[j1][0], w[j2 - 1][1]
            for k in range(i2 - i1): out[i1 + k] = [t0 + (t1 - t0) * k / (i2 - i1), t0 + (t1 - t0) * (k + 1) / (i2 - i1)]
for k in range(len(g)):   # palabras que whisper no oyó: entre la anterior y la siguiente
    if out[k] is None:
        p = out[k - 1][1]; n = next(out[j][0] for j in range(k + 1, len(g)) if out[j])
        out[k - 1][1] = p - (p - out[k - 1][0]) * 0.35; out[k] = [out[k - 1][1], p]
        print("insertada:", g[k], out[k])
json.dump([{"w": x, "t0": round(t[0], 3), "t1": round(t[1], 3)} for x, t in zip(g, out)], open("voz/palabras.json", "w"), ensure_ascii=False, indent=0)
print(len(g), "palabras")
