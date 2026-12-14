"""Mira stems multipista: duración, actividad (dB RMS) por compás y nota del bajo por medio compás."""
import sys, glob, os, numpy as np, soundfile as sf
N = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
d, bpm = sys.argv[1], float(sys.argv[2]); bar = 4 * 60 / bpm
for p in sorted(glob.glob(os.path.join(glob.escape(d), "*.wav"))):
    y, sr = sf.read(p, always_2d=True); m = y.mean(1); nb = int(len(m) / sr / bar)
    act = "".join(" .:-=+*#%@"[min(9, max(0, int((20 * np.log10(np.sqrt((m[int(i*bar*sr):int((i+1)*bar*sr)]**2).mean()) + 1e-9) + 50) / 5)))] for i in range(nb))
    print(f"{os.path.basename(p):22s} {len(m)/sr:6.1f}s {nb:3d} compases |{act}|")
    if "Bass" in p or "Funk" in p:
        row = []
        for h in range(min(nb * 2, 48)):
            s = m[int(h*bar/2*sr):int((h+1)*bar/2*sr)]
            if np.sqrt((s**2).mean()) < 1e-3: row.append("-"); continue
            sp = np.abs(np.fft.rfft(s*np.hanning(len(s)))); fr = np.fft.rfftfreq(len(s), 1/sr); k = (fr > 35) & (fr < (300 if "Bass" in p else 1500))
            c = np.zeros(12); np.add.at(c, (np.round(12*np.log2(fr[k]/440)+69).astype(int)) % 12, sp[k]**2)
            row.append(N[int(np.argmax(c))] if "Bass" in p else "/".join(N[i] for i in np.argsort(c)[::-1][:3]))
        print("   ", " ".join(row))
