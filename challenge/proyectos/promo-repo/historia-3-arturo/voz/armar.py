"""Une las frases de edge-tts con pausas diseñadas → voz/voz_cruda.wav (48 kHz mono) y voz/palabras.json (tiempos desde el inicio de la voz).
Los tiempos salen de los eventos WordBoundary de edge-tts (exactos) desplazados por los cortes; whisper solo los verifica."""
import json, os, subprocess, re, numpy as np, wave
AQUI = os.path.dirname(os.path.abspath(__file__))
SR = 48000
guion = [l.strip() for l in open(os.path.join(AQUI, "..", "guion.txt"), encoding="utf-8") if l.strip()]
PAUSA = {0: 0.50, 1: 0.40, 2: 0.80, 3: 0.40, 4: 0.55, 5: 0.30, 6: 0.40, 7: 0.65, 8: 0.50, 9: 0.30, 10: 0.50, 11: 0.85}
EXTRA = {(2, "grabar"): 0.28, (2, "borra"): 0.22, (7, "exacta"): 0.10, (11, "sonríe"): 0.12}   # silencio extra tras esa palabra
COLA = 0.12   # cola de cada frase tras su última palabra

def leer(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def fundido(x, ms=8):
    n = min(len(x) // 2, int(ms / 1000 * SR))
    if n:
        x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x

partes, palabras, t = [], [], 0.0
for k, linea in enumerate(guion):
    d = json.load(open(os.path.join(AQUI, "frases", f"f{k:02d}.json"), encoding="utf-8"))
    x = leer(os.path.join(AQUI, "frases", f"f{k:02d}.mp3"))
    P = d["palabras"]
    gw = linea.split()
    assert len(gw) == len(P), (k, len(gw), len(P), gw, [p["w"] for p in P])
    a = max(0.0, P[0]["t0"] - 0.03)
    # trozos entre cortes de silencio extra
    cortes = [a]
    for i, p in enumerate(P[:-1]):
        e = EXTRA.get((k, re.sub(r"\W", "", p["w"])))
        if e:
            mid = (p["t1"] + P[i + 1]["t0"]) / 2
            cortes.append((mid, e))
    fin = min(len(x) / SR, P[-1]["t1"] + COLA)
    pos = a; desp = 0.0; segs = []
    marcas = []   # (tiempo local de origen, desplazamiento acumulado)
    for c in cortes[1:]:
        mid, e = c
        segs.append(fundido(x[int(pos * SR):int(mid * SR)].copy()))
        segs.append(np.zeros(int(e * SR), np.float32))
        marcas.append((mid, e))
        pos = mid
    segs.append(fundido(x[int(pos * SR):int(fin * SR)].copy()))
    y = np.concatenate(segs)
    for w, p in zip(gw, P):
        extra = sum(e for m, e in marcas if m < p["t0"])
        palabras.append(dict(w=w, t0=round(t + p["t0"] - a + extra, 3), t1=round(t + p["t1"] - a + extra, 3), frase=k))
    partes.append(y)
    t += len(y) / SR
    if k in PAUSA:
        partes.append(np.zeros(int(PAUSA[k] * SR), np.float32)); t += PAUSA[k]
v = np.concatenate(partes)
w = wave.open(os.path.join(AQUI, "voz_cruda.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(v * 32767, -32768, 32767).astype(np.int16).tobytes()); w.close()
json.dump(palabras, open(os.path.join(AQUI, "palabras.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(palabras)} palabras · {len(v) / SR:.2f} s")
