#!/usr/bin/env python3
"""Escucha "a ojo" candidatos del banco: tomas, duración, pico, centroide, tono y reparto grave/medio/agudo."""
import sys, glob, os
sys.path.insert(0, "kit/herramientas")
import numpy as np, soundfile as sf
from sonido import cargar, tomas, SR
def tono(m):
    n = min(len(m), SR); x = m[:n] * np.hanning(n)
    S = np.abs(np.fft.rfft(x, 1 << 16)); f = np.fft.rfftfreq(1 << 16, 1 / SR)
    k = (f > 40) & (f < 4000); return f[k][S[k].argmax()]
def info(p):
    y = cargar(p); ts = tomas(y); out = []
    for i, t in enumerate(ts[:6]):
        m = t.mean(1); S = np.abs(np.fft.rfft(m)) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR)
        tot = S.sum() + 1e-20; cen = (S * f).sum() / tot
        lo = S[f < 150].sum() / tot; hi = S[f > 5000].sum() / tot
        pk = np.abs(t).max(); ipk = np.abs(m).argmax() / SR
        out.append(f"   #{i} dur {len(t)/SR:5.2f}s pico {20*np.log10(pk+1e-9):6.1f}dB @{ipk:4.2f}s cen {cen:6.0f}Hz tono {tono(m):6.0f}Hz grave {lo*100:3.0f}% agudo {hi*100:3.0f}%")
    return f"{os.path.basename(p)}  [{len(y)/SR:.1f}s, {len(ts)} tomas]\n" + "\n".join(out)
for pat in sys.argv[1:]:
    for p in sorted(glob.glob(pat)):
        try: print(info(p))
        except Exception as e: print(p, "ERR", e)
