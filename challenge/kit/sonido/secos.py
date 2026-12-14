"""Diagnóstico de delay (ecos) y reverb (cola) de un sonido. Uso: .venv/bin/python secos.py archivos..."""
import sys, numpy as np, soundfile as sf, librosa
SR = 48000
def analizar(y, sr=SR):
    if y.ndim > 1: y = y.mean(1)
    if sr != SR: y = librosa.resample(y, orig_sr=sr, target_sr=SR)
    env = np.sqrt(np.convolve(y ** 2, np.ones(240) / 240, "same")) + 1e-9      # envolvente 5 ms
    db = 20 * np.log10(env / env.max()); ip = int(np.argmax(db))
    # caída: primer punto tras el pico a -30 / -50 dB
    t30 = next((i for i in range(ip, len(db)) if db[i] < -30), len(db)) - ip
    t50 = next((i for i in range(ip, len(db)) if db[i] < -50), len(db)) - ip
    # ecos: re-subidas de ≥6 dB después de haber caído (picos secundarios por encima de -30 dB)
    ecos, minimo = 0, 0
    for i in range(ip + 240, min(len(db), ip + t50 + 1)):
        minimo = min(minimo, db[i])
        if db[i] > -30 and db[i] - minimo > 6:
            ecos += 1; minimo = db[i]
    return t30 / SR * 1000, t50 / SR * 1000, ecos
if __name__ == "__main__":
    for p in sys.argv[1:]:
        y, sr = sf.read(p, dtype="float32")
        a, b, e = analizar(y, sr)
        tag = ("DELAY " if e else "") + ("REVERB" if b > 450 else "")
        print(f"{p.split('/')[-1][:46]:46s} -30dB en {a:5.0f} ms · -50dB en {b:5.0f} ms · ecos={e}  {tag}")
