"""Mide cada golpe de una grabación: brillo, graves, ataque, caída y ruido. Uso: .venv/bin/python medir.py archivo..."""
import sys
import numpy as np, librosa

SR = 48000

def golpes(path, max_golpes=40):
    y, _ = librosa.load(path, sr=SR, mono=True)
    on = librosa.onset.onset_detect(y=y, sr=SR, backtrack=True, units="samples", delta=0.12)
    env = np.abs(y)
    piso = 20 * np.log10(np.percentile(env, 20) + 1e-9)
    out = []
    for o in on[:max_golpes]:
        w = y[o:o + int(0.25 * SR)]
        if len(w) < 2400: continue
        pk = int(np.argmax(np.abs(w))); pdb = 20 * np.log10(np.abs(w[pk]) + 1e-9)
        if pdb < piso + 18: continue                       # golpe débil frente al ruido
        seg = w[:int(0.06 * SR)]
        S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / SR)
        cent = float((S * f).sum() / (S.sum() + 1e-12)); graves = float(S[f < 300].sum() / (S.sum() + 1e-12))
        e = librosa.feature.rms(y=w, frame_length=240, hop_length=48)[0]; edb = 20 * np.log10(e + 1e-9); ip = int(np.argmax(edb))
        caida = next((i for i in range(ip, len(edb)) if edb[i] < edb[ip] - 30), len(edb)) - ip
        out.append(dict(t=o / SR, pico=pdb, centroide=cent, graves=graves, ataque_ms=pk / SR * 1000, caida_ms=caida * 48 / SR * 1000, piso=piso))
    return out

if __name__ == "__main__":
    for p in sys.argv[1:]:
        g = golpes(p)
        if not g: print(f"{p}: sin golpes claros"); continue
        m = lambda k: float(np.median([x[k] for x in g]))
        print(f"{p.split('/')[-1]:16s} golpes={len(g):2d}  brillo={m('centroide'):5.0f}Hz  graves={m('graves')*100:4.1f}%  "
              f"ataque={m('ataque_ms'):4.1f}ms  caída={m('caida_ms'):5.0f}ms  pico-piso={m('pico')-g[0]['piso']:4.1f}dB")
