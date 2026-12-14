#!/usr/bin/env python3
"""Música original sintetizada desde cero (sin samples de terceros → 100 % propia, sin copyright ajeno).

Estilo por defecto = el medido en el reel de referencia (referencias/edicion-pieza-2/analisis.md §1.7):
109 BPM, 808 con caída de tono, hi-hat y caja; más tonal (solo acordes) al principio y en el cierre; cola grave al final.

    .venv/bin/python musica.py salida.wav --dur 31 [--bpm 109] [--semilla 7]
"""
import argparse
import numpy as np
from pedalboard import Pedalboard, Reverb, Compressor, Limiter, LowpassFilter, HighpassFilter, Gain
import soundfile as sf

SR = 48000
PC = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
hz = lambda nombre, oct_: 440 * 2 ** ((12 * (oct_ + 1) + PC[nombre] - 69) / 12)    # notación científica: A4 = 440 Hz


def env(n, a=0.005, d=0.3, curva=4.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-curva * np.maximum(0, t - a) / d)
    return e


def b808(f, dur=0.9):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = f * (1 + 1.6 * np.exp(-t / 0.035))                     # caída de tono típica del 808
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR)
    s = np.tanh(2.2 * s) * env(n, 0.002, dur * 0.55, 3.0)        # saturación suave para que se oiga en móvil
    return s


def bombo():
    n = int(0.35 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * np.cumsum(50 * (1 + 3 * np.exp(-t / 0.02))) / SR) * env(n, 0.001, 0.12, 5)
    return s + 0.15 * np.random.randn(n) * env(n, 0.0005, 0.004, 8)


def caja(rng):
    n = int(0.25 * SR); t = np.arange(n) / SR
    ruido = rng.standard_normal(n) * env(n, 0.001, 0.09, 5)
    tono = np.sin(2 * np.pi * 190 * t) * env(n, 0.001, 0.05, 6)
    return HighpassFilter(1200)(ruido.astype(np.float32), SR) * 0.9 + 0.5 * tono


def hat(rng, abierto=False):
    n = int((0.18 if abierto else 0.05) * SR)
    s = rng.standard_normal(n) * env(n, 0.0005, 0.06 if abierto else 0.012, 5)
    return HighpassFilter(7500)(s.astype(np.float32), SR)


def acorde(notas, dur):
    """Pad: sierras desafinadas por nota, filtradas (suave, cálido)."""
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for f in notas:
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            s += 2 * ((t * ff) % 1) - 1
    s /= len(notas) * 3
    e = np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.4)
    return LowpassFilter(1400)((s * e).astype(np.float32), SR)


def componer(dur, bpm=109, semilla=7):
    rng = np.random.default_rng(semilla)
    beat = 60 / bpm; compas = 4 * beat
    n = int((dur + 2) * SR)
    pad, bat, bajo = np.zeros(n), np.zeros(n), np.zeros(n)
    def poner(pista, s, t, g=1.0):
        i = int(t * SR); j = min(n, i + len(s))
        if i < n: pista[i:j] += g * s[: j - i]
    # progresión Am – F – C – G (un compás cada una)
    prog = [("A", [hz("A", 3), hz("C", 4), hz("E", 4)], hz("A", 1)), ("F", [hz("F", 3), hz("A", 3), hz("C", 4)], hz("F", 1)),
            ("C", [hz("C", 4), hz("E", 4), hz("G", 4)], hz("C", 2)), ("G", [hz("G", 3), hz("B", 3), hz("D", 4)], hz("G", 1))]
    compases = int(np.ceil(dur / compas)) + 1
    for c in range(compases):
        t0 = c * compas
        _, notas, raiz = prog[c % 4]
        poner(pad, acorde(notas, compas + 0.3), t0, 0.55)
        intro, cierre = c == 0, t0 > dur - 2 * compas
        if intro or cierre:                       # tonal al principio y al final (como la referencia)
            if cierre:
                poner(bajo, b808(raiz, compas * 0.95), t0, 0.8)
            continue
        # 808 y bombo: 1, "y" del 2, 3½ (patrón trap ligero)
        for b, g in ((0, 1.0), (1.5, 0.75), (2.5, 0.6)):
            poner(bajo, b808(raiz, beat * 1.4), t0 + b * beat, g)
            poner(bat, bombo(), t0 + b * beat, 0.7 * g)
        for b in (1, 3):                          # caja en 2 y 4
            poner(bat, caja(rng), t0 + b * beat, 0.55)
        for k in range(8):                        # hats en corcheas, con un redoble de semicorcheas al final de cada 2 compases
            poner(bat, hat(rng), t0 + k * beat / 2, 0.22 if k % 2 else 0.3)
        if c % 2 == 1:
            for k in range(4):
                poner(bat, hat(rng), t0 + 3 * beat + k * beat / 4, 0.18)
        poner(bat, hat(rng, True), t0 + 3.5 * beat, 0.12)
    pad = Pedalboard([Reverb(room_size=0.6, wet_level=0.25, dry_level=0.8), Gain(-2)])(pad.astype(np.float32), SR)
    bajo = Pedalboard([LowpassFilter(220), Compressor(threshold_db=-12, ratio=3)])(bajo.astype(np.float32), SR)
    bat = Pedalboard([Compressor(threshold_db=-14, ratio=2.5, attack_ms=3, release_ms=80)])(bat.astype(np.float32), SR)
    mezcla = 0.55 * pad + 0.9 * bajo + 0.8 * bat
    mezcla = mezcla[: int(dur * SR)]
    fade = int(0.04 * SR); mezcla[-fade:] *= np.linspace(1, 0, fade)   # corte final limpio (sin clic)
    mezcla = Pedalboard([HighpassFilter(30), Limiter(threshold_db=-1.5)])(mezcla.astype(np.float32), SR)
    return np.stack([mezcla, mezcla], axis=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("salida"); ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--bpm", type=float, default=109); ap.add_argument("--semilla", type=int, default=7)
    a = ap.parse_args()
    sf.write(a.salida, componer(a.dur, a.bpm, a.semilla), SR, subtype="PCM_24")
    print(f"{a.salida}: {a.dur:.1f} s a {a.bpm:g} BPM (sintetizada, propia)")
