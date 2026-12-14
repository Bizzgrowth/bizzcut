#!/usr/bin/env python3
"""Barrido de ojos a 5 fps sobre tomas completas (recorte 608x1080 en x0). -> barrido_<D>.json  [[t, blink, jaw, smile, yaw] | null]"""
import json, subprocess, sys
import numpy as np
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/proyectos/editar-con-claude/v4")
from ojos import medir
R = "/home/dikay/Documentos/bizzcut/challenge/"
SRC = {"D1": "Dia_01/Camera Recording - Oct 30, 2026 (1).mp4", "D2": "Dia_02/Camera Recording - Oct 28, 2026.mp4",
       "D3": "Dia_03/Camera Recording - Oct 30, 2026 (2).mp4", "D4": "Dia_03/Camera Recording - Oct 30, 2026 (3).mp4",
       "D5": "Dia_04/Camera Recording - Oct 31, 2026.mp4", "D6": "Dia_05/Camera Recording - Oct 31, 2026 (1).mp4"}
X0 = {"D1": 690, "D2": 588, "D3": 716, "D4": 698, "D5": 464, "D6": 546}
for d in sys.argv[1:]:
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", R + SRC[d], "-vf", f"fps=5,crop=608:1080:{X0[d]}:0,scale=304:540", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = []; k = 0; sz = 304 * 540 * 3
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        m = medir(np.frombuffer(b, np.uint8).reshape(540, 304, 3))
        out.append([round(k / 5, 2), m["blink"], m["jaw"], m["smile"], m["yaw"]] if m else None); k += 1
    json.dump(out, open(f"barrido_{d}.json", "w")); print(d, len(out), flush=True)
