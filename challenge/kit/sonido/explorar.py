#!/usr/bin/env python3
"""Explora archivos de librería ANTES de meterlos al banco: separa sus variaciones y mide cada una.

Por variación imprime: duración, brillo (centroide), graves (<300 Hz), ataque, caída a -30/-50 dB,
ecos (delay), golpes (cuántos sonidos trae: tiene que ser 1) y tonalidad (solo importa en whooshes y flicks:
>25 dB = silba; los clics y pops de UI son tonales por diseño).
Uso: .venv/bin/python explorar.py archivo.wav [más archivos...]
     .venv/bin/python explorar.py "/media/dikay/Archivos/Sounds/Boom Library - Casual UI/Designed/UIClick_CONFIRM-*"
"""
import glob, os, sys
import numpy as np
from variaciones import variaciones, SR
from secos import analizar


def golpes(y, caida_db=-32, subida_db=-18):
    """Cuenta sonidos separados dentro de un one-shot: la envolvente tiene que caer por debajo de caida_db
    (relativo al pico) y volver a subir por encima de subida_db. Las ondulaciones de una burbuja no cuentan."""
    env = np.sqrt(np.convolve(y ** 2, np.ones(240) / 240, "same")) + 1e-9      # envolvente de 5 ms
    db = 20 * np.log10(env / env.max())
    n, abajo = 0, True
    for v in db:
        if abajo and v > subida_db:
            n += 1; abajo = False
        elif not abajo and v < caida_db:
            abajo = True
    return n


def tonalidad(y):
    """Diferencia en dB entre el pico espectral y la mediana (0–16 kHz): mide si un ruido 'silba'."""
    S = np.abs(np.fft.rfft(y * np.hanning(len(y)))); f = np.fft.rfftfreq(len(y), 1 / SR)
    S = 20 * np.log10(S[(f > 200) & (f < 16000)] + 1e-12)
    return float(S.max() - np.median(S))


def medir(y):
    S = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; f = np.fft.rfftfreq(len(y), 1 / SR)
    t30, t50, ecos = analizar(y)
    return dict(ms=len(y) / SR * 1000, brillo=(S * f).sum() / S.sum(), graves=S[f < 300].sum() / S.sum() * 100,
                ataque=int(np.argmax(np.abs(y))) / SR * 1000, t30=t30, t50=t50, ecos=ecos, golpes=golpes(y), tono=tonalidad(y))


if __name__ == "__main__":
    rutas = [p for a in sys.argv[1:] for p in (sorted(glob.glob(a)) or [a])]
    for p in rutas:
        vs = variaciones(p)
        print(f"\n{os.path.basename(p)} · {len(vs)} variaciones")
        for k, v in enumerate(vs):
            m = medir(v)
            alerta = " ".join(x for x, c in (("VARIOS", m["golpes"] > 1), ("ECO", m["ecos"]), ("GRAVE", m["graves"] > 25),
                                                ("LARGO", m["t50"] > 450), ("SILBA", m["tono"] > 25)) if c)
            print(f"  v{k + 1:<2d} {m['ms']:5.0f} ms · brillo {m['brillo'] / 1000:4.1f} kHz · graves {m['graves']:4.1f}% · ataque {m['ataque']:4.0f} ms"
                  f" · -30 dB {m['t30']:4.0f} · -50 dB {m['t50']:4.0f} ms · ecos {m['ecos']} · golpes {m['golpes']} · tono {m['tono']:4.1f}  {alerta}")
