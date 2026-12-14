import json, sys
import numpy as np
d, L = sys.argv[1], float(sys.argv[2]); top = int(sys.argv[3]) if len(sys.argv) > 3 else 12
B = json.load(open(f"barrido_{d}.json")); n = int(round(L * 5)) + 2
res = []
for i in range(len(B) - n):
    w = B[i:i + n]
    if any(x is None for x in w): continue
    bl = max(x[1] for x in w); yaw = max(x[4] for x in w)
    if bl >= (float(sys.argv[4]) if len(sys.argv) > 4 else 0.26) or yaw > 0.16: continue
    sm = np.mean([x[3] for x in w]); jaw = np.mean([x[2] for x in w])
    res.append((round(sm - 0.5 * bl - yaw, 3), w[0][0], round(bl, 2), round(sm, 2), round(jaw, 2), round(yaw, 2)))
res.sort(reverse=True); out = []
for r in res:
    if all(abs(r[1] - o[1]) > L + 1 for o in out): out.append(r)
    if len(out) >= top: break
for r in out: print(d, "t=%.1f score=%.2f blink=%.2f smile=%.2f jaw=%.2f yaw=%.2f" % (r[1], r[0], r[2], r[3], r[4], r[5]))
