"""Escucha "a ojo": duración, tomas, pico, RMS, ataque, centroide y frecuencia dominante de cada archivo."""
import sys, numpy as np, soundfile as sf
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/kit/herramientas")
from sonido import tomas, SR, cargar
def f0(y):
    m = y.mean(1); n = min(len(m), SR); seg = m[:n] * np.hanning(n)
    sp = np.abs(np.fft.rfft(seg, 1 << 17)); fr = np.fft.rfftfreq(1 << 17, 1 / SR)
    k = (fr > 30) & (fr < 2000); return fr[k][np.argmax(sp[k])], (sp * fr).sum() / sp.sum()
for p in sys.argv[1:]:
    try: y = cargar(p)
    except Exception as e: print("ERR", p, e); continue
    ts = tomas(y); a = np.abs(y).mean(1)
    pk = 20*np.log10(np.abs(y).max()+1e-9); rms = 20*np.log10(np.sqrt((y**2).mean())+1e-9)
    att = np.argmax(a > a.max()*0.5)/SR*1000; fd, cen = f0(ts[0])
    print(f"{len(y)/SR:5.2f}s tomas={len(ts):2d} [{', '.join(f'{len(t)/SR:.2f}' for t in ts[:5])}] pk={pk:5.1f} rms={rms:5.1f} att={att:5.0f}ms f0={fd:6.0f} cen={cen:6.0f}  {p.split('/')[-1]}")
