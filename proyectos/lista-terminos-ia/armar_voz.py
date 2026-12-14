#!/usr/bin/env python3
"""Arma la locución final a partir de la toma 2 (ElevenLabs v3, estabilidad 0) y deja los tiempos para la animación.

La toma dice los términos seguidos (~0,6 s cada uno). Aquí se corta por los silencios reales entre palabras y cada
término se coloca en una rejilla fija (un término cada 1,2 s). El "¿Cuántas conoces?" hablado se quita: el reto va
solo en pantalla, con el contador. Nada se estira ni se acelera: solo se mueven los trozos y se agrega silencio.

Uso:  python proyectos/lista-terminos-ia/armar_voz.py
Deja: voz/voz_final.wav (48 kHz) · tiempos.js (window.TIEMPOS: segundo exacto de cada palabra en el reel)
"""
import json, os, subprocess
import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
TOMA = os.path.join(AQUI, "voz", "toma2.mp3")
SR = 48000
DUR = 15.0

al = json.load(open(os.path.join(AQUI, "voz", "toma2.json")))
ch, ini = al["caracteres"], al["inicio"]
txt = "".join(ch)

def inicio_de(palabra, desde=0):
    """Segundo (en la toma) de la primera letra de `palabra` (se salta ¿ ¡)."""
    i = txt.index(palabra, desde)
    while not txt[i].isalnum(): i += 1
    return ini[i], i

# Trozos de la toma: [desde, hasta] en s, cortados en el centro de los silencios reales (silencedetect -34 dB)
# y la palabra que manda el tiempo de cada trozo.
TROZOS = [
    ("gancho",      0.00, 3.28, "Si tu"),          # "Si tu negocio usa IA, tienes que conocer estas palabras."
    ("LLM",         4.17, 4.92, "LLM"),            # (3.28–4.17 es "¿Cuántas conoces?": se quita)
    ("Prompt",      4.92, 5.33, "Prompt"),
    ("Token",       5.33, 5.765, "Token"),
    ("Contexto",    5.765, 6.38, "Contexto"),
    ("Alucinación", 6.38, 7.19, "Alucinación"),
    ("RAG",         7.19, 7.605, "RAG"),
    ("Agente",      7.605, 8.48, "Agente"),
    ("MCP",         8.48, 9.12, "MCP"),
    ("cierre",      9.12, 10.80, "Cuántas sabías"),
]
# Dónde cae en el reel la palabra que manda cada trozo
DESTINO = {"gancho": 0.12, "cierre": 12.85}
T0, PASO = 3.55, 1.20
for k, (n, *_r) in enumerate(TROZOS[1:9]): DESTINO[n] = round(T0 + PASO * k, 3)

y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", TOMA, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, "float32")
sal = np.zeros(int(DUR * SR), "float32")
_w = int(0.010 * SR)
_rms = np.sqrt(np.convolve(y ** 2, np.ones(_w) / _w, "same") + 1e-12)
_db = 20 * np.log10(_rms)
def ataque(a, b, o_txt):
    """Primer instante, desde 0,12 s antes de lo que marca el JSON, en que la voz pasa de -36 dBFS (RMS de 10 ms)."""
    i = int(max(a, o_txt - 0.12) * SR)
    while i < int(b * SR) and _db[i] < -36: i += 1
    return i / SR
tiempos, palabras = {}, []
fin_prev = 0.0
for n, a, b, clave in TROZOS:
    o_txt, _ = inicio_de(clave if n != "cierre" else "Cuántas sabías", 0 if n != "cierre" else txt.index("MCP"))
    o = ataque(a, b, o_txt)                    # el ataque audible de la palabra (el JSON a veces marca el inicio en el silencio)
    corr = DESTINO[n] - o                      # desplazamiento toma → reel
    d0 = a + corr
    assert d0 >= fin_prev - 1e-6, f"{n} se monta sobre el trozo anterior ({d0:.3f} < {fin_prev:.3f})"
    seg = y[int(a * SR):int(b * SR)].copy()
    f = int(0.008 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    i0 = int(round(d0 * SR)); sal[i0:i0 + len(seg)] += seg
    fin_prev = d0 + (b - a)
    tiempos[n] = round(DESTINO[n], 3)
    # cada palabra del trozo con su segundo en el reel
    for m in __import__("re").finditer(r"[^\s\[\]]+", txt):
        if m.group().startswith("excited"): continue
        j = m.start()
        while j < m.end() and not txt[j].isalnum(): j += 1
        if j < m.end() and a <= (ini[j] + al["fin"][m.end() - 1]) / 2 < b:
            palabras.append({"p": m.group(), "t": round(ini[j] + corr, 3), "fin": round(al["fin"][m.end() - 1] + corr, 3)})
    print(f"{n:12s} toma {a:5.2f}-{b:5.2f}  → reel {d0:5.2f}-{fin_prev:5.2f}   «{clave}» en {DESTINO[n]:.2f}"
          f"  (JSON {o_txt:.3f} · ataque {o:.3f} · dif {1000 * (o - o_txt):+.0f} ms)")

sf.write(os.path.join(AQUI, "voz", "voz_final.wav"), np.repeat(sal[:, None], 2, 1), SR, subtype="PCM_24")
palabras.sort(key=lambda w: w["t"])
with open(os.path.join(AQUI, "tiempos.js"), "w") as fh:
    fh.write("// Generado por armar_voz.py: segundo del reel en que empieza cada término y cada palabra de la locución.\n")
    fh.write("window.TIEMPOS = " + json.dumps(tiempos, ensure_ascii=False) + ";\n")
    fh.write("window.PALABRAS = " + json.dumps(palabras, ensure_ascii=False) + ";\n")
print(f"última palabra termina en {palabras[-1]['fin']:.2f} s · {len(palabras)} palabras → tiempos.js")
