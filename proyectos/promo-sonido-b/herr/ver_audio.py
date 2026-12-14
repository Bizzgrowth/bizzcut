"""Imagen de revisión de la mezcla: onda, espectrograma, stems y momentos-clave (cues)."""
import json, sys, numpy as np, soundfile as sf, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A = "/home/dikay/Documentos/bizzcut/proyectos/promo-sonido-b/salida"
y, sr = sf.read(f"{A}/audio_final.wav"); m = y.mean(1); t = np.arange(len(m)) / sr
cues = json.load(open(f"{A}/cues.json")); grupos = ["golpes", "fx", "ui", "ritmo", "ambiente"]
fig, ax = plt.subplots(3 + len(grupos), 1, figsize=(22, 16), sharex=True, gridspec_kw={"height_ratios": [2, 2, 1.2] + [0.7] * len(grupos)})
ax[0].plot(t[::20], y[::20, 0], lw=.4, c="#5b6cff"); ax[0].plot(t[::20], -y[::20, 1], lw=.4, c="#ff5fb8", alpha=.7)
ax[0].set_ylim(-1, 1); ax[0].axhline(10 ** (-1 / 20), c="r", lw=.5); ax[0].axhline(-10 ** (-1 / 20), c="r", lw=.5); ax[0].set_ylabel("L / −R")
ax[1].specgram(m, NFFT=2048, Fs=sr, noverlap=1536, cmap="magma", vmin=-130); ax[1].set_yscale("symlog", linthresh=200); ax[1].set_ylim(30, 20000); ax[1].set_ylabel("Hz")
w = sr // 30; r = [20 * np.log10(np.sqrt((m[i:i + w] ** 2).mean()) + 1e-9) for i in range(0, len(m) - w, w)]
ax[2].plot(np.arange(len(r)) / 30, r, c="k", lw=.8); ax[2].set_ylim(-60, 0); ax[2].set_ylabel("RMS/fot")
for i, g in enumerate(grupos):
    s, _ = sf.read(f"{A}/stems/{g}.wav"); s = s.mean(1)
    ax[3 + i].plot(np.arange(len(s))[::40] / sr, s[::40], lw=.4, c="#333"); ax[3 + i].set_ylabel(g); ax[3 + i].set_ylim(-1, 1)
for c in cues:
    for a in ax[:1]: a.axvline(c["t"], c="#999", lw=.4)
    ax[0].text(c["t"], .92, c["nota"][:14], fontsize=6, rotation=90, va="top")
for x in np.arange(0, 30.01, 2 / 3): ax[2].axvline(x, c="#ddd", lw=.4)
ax[-1].set_xlim(0, 30); ax[-1].set_xticks(np.arange(0, 31, 1)); plt.tight_layout(); plt.savefig(f"{A}/revision_audio.png", dpi=80); print("ok")
