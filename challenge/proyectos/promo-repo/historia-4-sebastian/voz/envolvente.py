"""Envolvente de la voz (RMS cada 10 ms, 0–1) → voz/env.json, para las ondas de las notas de voz."""
import json, os, subprocess, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(AQUI, "voz_raw.wav"), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32); w = 480; n = len(x) // w
e = np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, 1))
e = np.clip(e / np.percentile(e, 98), 0, 1) ** 0.7
json.dump([round(float(v), 3) for v in e], open(os.path.join(AQUI, "env.json"), "w"))
print(n, "valores")
