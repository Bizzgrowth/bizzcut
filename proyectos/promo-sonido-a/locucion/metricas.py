#!/usr/bin/env python3
"""Métricas objetivas de una toma de voz: duración, F0 (mediana y variación en semitonos), dinámica,
picos, recorte digital, clics (saltos espectrales), ancho de banda. Uso: metricas.py a.mp3 [b.mp3 ...]"""
import sys, subprocess, json
import numpy as np
SR = 24000
def carga(p, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "float32").copy()
def f0_track(y, sr=SR, hop=0.01, win=0.04, fmin=70, fmax=420):
    n = int(win * sr); h = int(hop * sr); out = []
    lmin, lmax = int(sr / fmax), int(sr / fmin)
    rms_all = np.sqrt(np.mean(y ** 2)) + 1e-9
    for i in range(0, len(y) - n, h):
        f = y[i:i + n] * np.hanning(n)
        e = np.sqrt(np.mean(f ** 2))
        if e < rms_all * 0.35: out.append(np.nan); continue
        # YIN difference function
        d = np.array([np.sum((f[:n - lmax] - f[t:t + n - lmax]) ** 2) for t in range(lmax + 1)])
        cmnd = d[1:] * np.arange(1, lmax + 1) / (np.cumsum(d[1:]) + 1e-12)
        c = cmnd[lmin - 1:]
        k = np.argmax(c < 0.15) if np.any(c < 0.15) else -1
        if k < 0: out.append(np.nan); continue
        while k + 1 < len(c) and c[k + 1] < c[k]: k += 1
        out.append(sr / (k + lmin))
    return np.array(out)
def metricas(p):
    y = carga(p); dur = len(y) / SR
    f0 = f0_track(y); v = f0[~np.isnan(f0)]
    st = 12 * np.log2(v / np.median(v)) if len(v) else np.array([0])
    # quitar saltos de octava espurios
    st = st[np.abs(st) < 10]
    fr = int(0.02 * SR); e = np.sqrt(np.convolve(y ** 2, np.ones(fr) / fr, "same"))
    db = 20 * np.log10(e + 1e-9); voz = db > db.max() - 35
    # silencios internos > 0,25 s
    sil, run = [], 0
    for i, s in enumerate(~voz[::fr]):
        if s: run += 1
        else:
            if run * 0.02 > 0.25: sil.append(round(run * 0.02, 2))
            run = 0
    # clics / artefactos: flujo espectral positivo, outliers dentro de zona con voz
    n = 512; X = np.abs(np.array([np.fft.rfft(y[i:i + n] * np.hanning(n)) for i in range(0, len(y) - n, 256)])) + 1e-9
    L = np.log(X); flux = np.maximum(L[1:] - L[:-1], 0).mean(1)
    hf = X[:, int(6000 / (SR / n)):].sum(1) / X.sum(1)
    med, mad = np.median(flux), np.median(np.abs(flux - np.median(flux))) + 1e-9
    clics = int(np.sum((flux - med) / mad > 12))
    roll = np.percentile([np.searchsorted(np.cumsum(r ** 2) / np.sum(r ** 2), 0.97) * SR / n for r in X if r.sum() > X.sum(1).mean()], 50)
    return dict(archivo=p.split("/")[-1], dur=round(dur, 2), f0_med=round(float(np.median(v)), 1) if len(v) else 0,
                f0_var_st=round(float(np.std(st)), 2), f0_rango_st=round(float(np.percentile(st, 95) - np.percentile(st, 5)), 1),
                voz_pct=round(float(voz.mean()), 2), dyn_db=round(float(np.percentile(db[voz], 95) - np.percentile(db[voz], 10)), 1),
                pico=round(float(20 * np.log10(np.abs(y).max() + 1e-9)), 1), recortes=int(np.sum(np.abs(y) > 0.999)),
                clics=clics, rolloff97=int(roll), silencios=sil)
if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(metricas(p), ensure_ascii=False))
