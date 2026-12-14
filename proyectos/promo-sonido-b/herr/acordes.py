"""Escucha un loop musical: duración, compases y acorde dominante por tiempo (croma por FFT)."""
import sys, numpy as np, soundfile as sf
N = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
for p in sys.argv[2:]:
    y, sr = sf.read(p, always_2d=True); m = y.mean(1); bpm = float(sys.argv[1]) if sys.argv[1] != "auto" else None
    import re; bpm = bpm or float(re.search(r"(\d+) ?BPM", p, re.I).group(1))
    beat = 60 / bpm; nb = int(round(len(m) / sr / beat))
    print(f"\n{p.split('/')[-1]}  {len(m)/sr:.2f}s = {nb} tiempos ({nb/4:.2f} compases) a {bpm}")
    row = []
    for b in range(0, nb, 2):
        s = m[int(b * beat * sr):int((b + 2) * beat * sr)]
        if len(s) < 2048: break
        sp = np.abs(np.fft.rfft(s * np.hanning(len(s)))); fr = np.fft.rfftfreq(len(s), 1 / sr)
        k = (fr > 60) & (fr < 1200); c = np.zeros(12)
        np.add.at(c, (np.round(12 * np.log2(fr[k] / 440) + 69).astype(int)) % 12, sp[k] ** 2)
        top = np.argsort(c)[::-1][:3]; low = (fr > 35) & (fr < 160)
        bass = N[int(np.round(12 * np.log2(fr[low][np.argmax(sp[low])] / 440) + 69)) % 12]
        row.append(f"{b//4+1}.{b%4+1}:{'/'.join(N[i] for i in top)} b={bass}")
    print("  ".join(row))
