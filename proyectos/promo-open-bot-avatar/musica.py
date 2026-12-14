#!/usr/bin/env python3
"""Música del promo (15 s, 120 BPM): Cymatics Skin "Neverland" (melodía en Fa mayor + sus dos baterías).
0–2 s: solo la melodía, con un pasa-bajos que se abre hasta el drop · 2 s: drop, entra la batería 1 ·
10 s: batería 2 · 14–15 s: todo se apaga. Salida: salida/musica.wav (48 kHz, estéreo, -14 LUFS)."""
import os
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, sosfilt_zi, resample_poly

SR, DUR = 48000, 15.0
SKIN = "/media/dikay/Archivos/Samples & Pressets/Cymatics - Skin Future Sample Pack/Cymatics - Skin Sample Pack/"
MEL = SKIN + "Melody Loops/Cymatics - Skin Neverland Melody Loop - 120 BPM F Maj .wav"
B1 = SKIN + "Drums - Loops/Full Drum Loops/Cymatics - Skin Neverland Full Drum Loop 1 - 120 BPM.wav"
B2 = SKIN + "Drums - Loops/Full Drum Loops/Cymatics - Skin Neverland Full Drum Loop 2 - 120 BPM.wav"
AQUI = os.path.dirname(os.path.abspath(__file__))


def cargar(p):
    y, sr = sf.read(p, dtype="float32", always_2d=True)
    return resample_poly(y, 160, 147, axis=0).astype("float32") if sr == 44100 else y


def poner(pista, y, t, gan_db=0.0):
    i = int(t * SR); n = min(len(y), len(pista) - i)
    pista[i:i + n] += y[:n] * 10 ** (gan_db / 20)


def barrido_pb(y, f0, f1, t1):
    """Pasa-bajos que se abre de f0 a f1 Hz (exponencial) durante los primeros t1 segundos, por bloques de 10 ms."""
    out = y.copy(); blk = int(0.01 * SR); n = int(t1 * SR)
    sos = butter(2, f0, "lowpass", fs=SR, output="sos"); zi = np.stack([sosfilt_zi(sos)] * 2, -1) * 0
    for a in range(0, n, blk):
        f = f0 * (f1 / f0) ** (a / n)
        sos = butter(2, f, "lowpass", fs=SR, output="sos")
        out[a:a + blk], zi = sosfilt(sos, y[a:a + blk], axis=0, zi=zi)
    return out


pista = np.zeros((int(DUR * SR), 2), "float32")
mel = cargar(MEL)[:int(DUR * SR)]
mel = barrido_pb(mel, 350, 16000, 2.0)
poner(pista, mel, 0.0, -1.0)
poner(pista, cargar(B1), 2.0, 0.0)
b2 = cargar(B2)[:int(4.5 * SR)]
poner(pista, b2, 10.0, 0.0)
# final: la batería se va en 13,9–14,6 s y todo en 14,2–15 s
t = np.arange(len(pista)) / SR
g = np.clip((15.0 - t) / 0.8, 0, 1) ** 1.5
pista *= g[:, None]
m = pyln.Meter(SR); l = m.integrated_loudness(pista)
pista *= 10 ** ((-14 - l) / 20)
pk = np.abs(resample_poly(pista, 4, 1, axis=0)).max()
if pk > 10 ** (-1.5 / 20): pista *= 10 ** (-1.5 / 20) / pk
sf.write(os.path.join(AQUI, "salida/musica.wav"), pista, SR, subtype="PCM_24")
print(f"musica.wav: {m.integrated_loudness(pista):.1f} LUFS, pico {20 * np.log10(np.abs(pista).max()):.1f} dBFS")
