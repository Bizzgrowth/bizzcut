"""medir_f0.py a.mp3 [...]: F0 (autocorrelación) → mediana Hz, desviación en semitonos, rango p10-p90, % sonoro."""
import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); sr = 16000; hop = 160; win = 640
    f0 = []
    for i in range(0, len(x) - win, hop):
        w = x[i:i+win] * np.hanning(win)
        if np.sqrt(np.mean(w**2)) < 0.01: continue
        ac = np.correlate(w, w, "full")[win-1:]
        lo, hi = sr // 400, sr // 120
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] / (ac[0] + 1e-9) > 0.45: f0.append(sr / k)
    f0 = np.array(f0); st = 12 * np.log2(f0 / np.median(f0))
    print(f"{f}: mediana {np.median(f0):.0f} Hz · desv {st.std():.2f} st · p10-p90 {np.percentile(st,90)-np.percentile(st,10):.2f} st · tramas {len(f0)}")
