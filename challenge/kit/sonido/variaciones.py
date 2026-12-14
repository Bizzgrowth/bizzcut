"""Separa archivos de librería (varias variaciones por archivo) en one-shots completos, con su cola natural.
Uso como módulo: variaciones(path) → lista de arrays mono 48 kHz."""
import numpy as np, librosa, soundfile as sf
SR = 48000

def cargar(path):
    y, sr = sf.read(path, dtype="float32", always_2d=True)
    m = y.mean(1)
    return librosa.resample(m, orig_sr=sr, target_sr=SR) if sr != SR else m

def variaciones(path, umbral_db=-50, silencio_ms=120, cola_db=-62):
    y = cargar(path)
    pk = np.abs(y).max() + 1e-12
    env = np.convolve(np.abs(y), np.ones(240) / 240, "same")          # envolvente de 5 ms
    act = env > pk * 10 ** (umbral_db / 20)
    # regiones activas separadas por al menos silencio_ms
    regiones, i, n, gap = [], 0, len(y), int(silencio_ms * SR / 1000)
    while i < n:
        if not act[i]: i += 1; continue
        a = i; j = i
        while j < n:
            if act[j]: j += 1; continue
            k = j
            while k < n and not act[k] and k - j < gap: k += 1
            if k - j >= gap or k >= n: break
            j = k
        regiones.append((a, j)); i = j + 1
    out = []
    for a, b in regiones:
        # extender la cola hasta que la envolvente cae a cola_db del pico de la región (sin cortar la reverberación)
        rp = env[a:b].max()
        c = b
        while c < n and env[c] > rp * 10 ** (cola_db / 20) and c - b < SR * 2: c += 1
        seg = y[max(0, a - int(0.004 * SR)): c].copy()
        if len(seg) < int(0.02 * SR) or rp < pk * 0.05: continue
        nf = min(int(0.02 * SR), len(seg) // 4)
        seg[:int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))     # entrada de 2 ms (sin clic digital)
        seg[-nf:] *= np.linspace(1, 0, nf) ** 2                        # el final ya está casi en silencio
        out.append(seg)
    return out

if __name__ == "__main__":
    import sys
    B = "/media/dikay/Archivos/"
    for line in open("candidatos_lib.txt"):
        rol, p = line.strip().split("|", 1)
        vs = variaciones(B + p)
        res = []
        for v in vs:
            S = np.abs(np.fft.rfft(v * np.hanning(len(v)))) ** 2; f = np.fft.rfftfreq(len(v), 1 / SR)
            res.append(f"{len(v)/SR*1000:.0f}ms/{(S*f).sum()/S.sum()/1000:.1f}k/{S[f<250].sum()/S.sum()*100:.0f}%")
        print(f"{rol:8s} {len(vs):2d} var | {p.split('/')[-1][:44]:44s} | {' '.join(res[:8])}")
