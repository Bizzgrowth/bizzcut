#!/usr/bin/env python3
"""Transcribe un medio con marcas de tiempo por palabra (Whisper medium por CPU, en motor/.venv-whisper).

    python transcribir.py <proyecto> '{"medio": "bruto", "idioma": "auto"}'
"""
import json, os, subprocess, tempfile, wave
import numpy as np
from proyecto import args, cargar, op, nota, ruta_medio

AQUI = os.path.dirname(os.path.abspath(__file__))
PYW = os.path.join(AQUI, ".venv-whisper", "bin", "python")


def ajustar(palabras, wav):
    """Whisper estira las palabras dentro de los silencios: se recorta cada una a donde de verdad hay voz (energía en
    ventanas de 10 ms sobre el piso de ruido). Así las pausas y el arranque se miden bien para proponer cortes."""
    with wave.open(wav) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = len(x) // 160
    rms = np.sqrt((x[: n * 160].reshape(n, 160) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    umbral = max(np.percentile(db, 10) + 12, np.percentile(db, 95) - 38)
    voz = db > umbral
    out = []
    for p in palabras:
        a, b = int(p["start"] * 100), max(int(p["start"] * 100) + 1, int(p["end"] * 100))
        mid = (a + b) // 2
        while a < mid and a < n and not voz[a]:
            a += 1
        while b > mid + 1 and b - 1 < n and not voz[b - 1]:
            b -= 1
        out.append({**p, "start": round(a / 100, 3), "end": round(max(b, a + 3) / 100, 3)})
    return out


def main():
    nombre, a = args()
    p = cargar(nombre)
    mid = a.get("medio") or next(iter(p["medios"]))
    m = p["medios"][mid]
    with tempfile.TemporaryDirectory() as tmp:
        wav, js = os.path.join(tmp, "a.wav"), os.path.join(tmp, "p.json")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ruta_medio(nombre, m), "-ac", "1", "-ar", "16000", wav], check=True)
        nota(nombre, f"transcribiendo «{mid}» ({m.get('dur', 0):.0f} s de audio, Whisper medium por CPU)…")
        subprocess.run([PYW, "-u", os.path.join(AQUI, "whisper_cli.py"), wav, js, a.get("idioma", "auto")],
                       check=True, env={**os.environ, "HF_HUB_OFFLINE": os.environ.get("HF_HUB_OFFLINE", "0")})
        r = json.load(open(js))
        r["palabras"] = ajustar(r["palabras"], wav)
    m = dict(cargar(nombre)["medios"][mid])
    m["palabras"], m["idioma"] = r["palabras"], r["idioma"]
    op(nombre, "fijar", {"campo": f"medios.{mid}", "valor": m}, f"transcribió «{mid}»: {len(r['palabras'])} palabras ({r['idioma']})")
    print(f"✓ {len(r['palabras'])} palabras", flush=True)


if __name__ == "__main__":
    main()
