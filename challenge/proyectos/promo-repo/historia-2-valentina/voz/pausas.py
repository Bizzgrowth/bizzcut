"""Acorta las pausas largas de la voz (edge-tts deja ~1 s entre frases). Uso: python3 pausas.py entrada.mp3 salida.wav"""
import subprocess, sys, re, numpy as np, wave
src, dst = sys.argv[1], sys.argv[2]
SR = 48000
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(pcm, np.int16).astype(np.float32)
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(v) for v in re.findall(r"silence_start: ([0-9.]+)", log)]
en = [float(v) for v in re.findall(r"silence_end: ([0-9.]+)", log)]
CAP = 0.5
LARGAS = {5: 0.5, 9: 0.9, 28: 0.8, 29: 1.0}   # pausa → duración: "el cursor… otra vez", antes del giro, antes de "volvió a dormir" y de la tarjeta
keep, pos = [], 0
for i, (a, b) in enumerate(zip(st, en)):
    L = b - a
    cap = LARGAS.get(i, CAP)
    if b >= len(x) / SR - 0.05:   # silencio final: dejar 0.3
        keep.append((pos, a + 0.3)); pos = None; break
    if L > cap:
        keep.append((pos, a + cap * 0.45)); pos = b - cap * 0.55
    elif i in LARGAS:   # alargar: se inserta silencio
        keep.append((pos, a + L / 2)); keep.append(("sil", cap - L)); pos = a + L / 2
if pos is not None: keep.append((pos, len(x) / SR))
y = np.concatenate([np.zeros(int(e * SR), np.float32) if s == "sil" else x[int(s * SR):int(e * SR)] for s, e in keep])
# fundidos de 8 ms en cada empalme para que no haya clics
w = wave.open(dst, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes()); w.close()
print(f"{len(st)} pausas · {len(x)/SR:.2f}s → {len(y)/SR:.2f}s")
for i, (a, b) in enumerate(zip(st, en)): print(i, round(a, 2), round(b - a, 2))
