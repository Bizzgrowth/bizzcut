# One-line objective summary per take: length, tempo, when sound starts, how the last 10 s compare to the first 10 s.
import sys, numpy as np, librosa
for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=22050, mono=True); d = len(y) / sr
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr); tempo = float(np.atleast_1d(tempo)[0])
    rms = librosa.feature.rms(y=y)[0]; t = librosa.times_like(rms, sr=sr); db = 20 * np.log10(rms + 1e-9)
    first = t[np.argmax(rms > rms.max() * .05)]
    seg = lambda a, b: db[(t >= a) & (t < b)].mean()
    # chroma similarity of the opening 8 s vs the 8 s before the tail goes quiet
    ch = librosa.feature.chroma_cqt(y=y, sr=sr); tc = librosa.times_like(ch, sr=sr)
    loud = t[db > db.max() - 30]; end = loud[-1] if len(loud) else d
    a = ch[:, (tc >= first) & (tc < first + 8)].mean(1); b = ch[:, (tc >= end - 8) & (tc < end)].mean(1)
    sim = float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))
    print(f'{f.split("/")[-1]:18s} {d:5.1f}s {tempo:5.1f}BPM start {first:4.1f}s  first10 {seg(0,10):6.1f}dB  last10 {seg(d-10,d):6.1f}dB  audible-until {end:5.1f}s  open/close chroma sim {sim:.2f}')
