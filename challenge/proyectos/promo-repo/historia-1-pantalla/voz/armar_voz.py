# Recorta cada línea (silencio inicial/final), la une con las pausas del guion y traslada los límites de palabra de edge-tts.
import json, subprocess, wave, numpy as np
SR = 48000
lin = [l.rstrip("\n").split("|", 1) for l in open("guion.txt", encoding="utf-8")]
lim = json.load(open("limites_edge.json"))
thr = 10 ** (-45 / 20)
pista, palabras, lineas, t = [], [], [], 0.0
for i, (g, txt) in enumerate(lin, 1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"lineas/{i:02d}.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16)
    loud = np.where(np.abs(a.astype(np.float32) / 32768) > thr)[0]
    i0 = max(0, loud[0] - int(0.02 * SR)); i1 = min(len(a), loud[-1] + int(0.05 * SR))
    a = a[i0:i1].copy()
    n = int(len(a) * 0.0) 
    fade = int(0.006 * SR); a[:fade] = (a[:fade] * np.linspace(0, 1, fade)).astype(np.int16); a[-fade:] = (a[-fade:] * np.linspace(1, 0, fade)).astype(np.int16)
    gap = float(g); pista.append(np.zeros(int(round(gap * SR)), np.int16)); t += int(round(gap * SR)) / SR
    ini = t; off = i0 / SR
    toks = txt.split(); wb = lim[str(i)]
    assert len(toks) == len(wb), (i, toks, wb)
    for tok, w in zip(toks, wb):
        palabras.append({"k": len(palabras), "w": tok, "s": round(ini + w["s"] - off, 3), "e": round(ini + w["s"] - off + w["d"], 3), "l": i})
    pista.append(a); t += len(a) / SR
    lineas.append({"i": i, "ini": round(ini, 3), "fin": round(t, 3), "txt": txt})
pista.append(np.zeros(int(1.2 * SR), np.int16))
p = np.concatenate(pista)
w = wave.open("voz_bruta.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(p.tobytes()); w.close()
json.dump(palabras, open("palabras.json", "w"), ensure_ascii=False, indent=0)
json.dump(lineas, open("lineas.json", "w"), ensure_ascii=False, indent=1)
# envolvente por fotograma (30 fps) para la onda y la boca
f = p.astype(np.float32) / 32768; nfr = int(len(f) / SR * 30) + 1
env = np.array([np.sqrt(np.mean(f[int(k * SR / 30):int((k + 1) * SR / 30)] ** 2)) if int(k * SR / 30) < len(f) else 0 for k in range(nfr)])
env = np.clip(env / np.percentile(env[env > 0.01], 95), 0, 1)
json.dump([round(float(x), 3) for x in env], open("envolvente.json", "w"))
print("duración", round(len(p) / SR, 3), "palabras", len(palabras))
