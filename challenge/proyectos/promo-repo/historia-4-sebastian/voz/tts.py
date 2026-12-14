#!/usr/bin/env python3
"""Voz de «Las notas de voz de Sebastián» con edge-tts, frase por frase.
guion.txt: VOZ|texto|pausa_después (N narrador Brian, J jefa Ava, S Sebastián Andrew).
Cada frase se sintetiza aparte (tiempos por palabra de WordBoundary), se recorta su silencio de los bordes
y se pega con la pausa indicada → voz/voz_raw.wav (48 kHz mono) y voz/palabras.json (w, t0, t1, voz, frase).
Uso: python3 voz/tts.py [rate_narrador]"""
import asyncio, json, os, subprocess, sys
import numpy as np
import edge_tts

AQUI = os.path.dirname(os.path.abspath(__file__))
PROY = os.path.dirname(AQUI)
SR = 48000
VOCES = {"N": ("en-US-BrianMultilingualNeural", sys.argv[1] if len(sys.argv) > 1 else "-2%"),
         "J": ("en-US-AvaMultilingualNeural", "+0%"),
         "S": ("en-US-AndrewMultilingualNeural", "+0%")}
CACHE = os.path.join(AQUI, "frases")
MAXP = 0.32   # pausa interna máxima (s)
os.makedirs(CACHE, exist_ok=True)


async def sintetizar(k, voz, texto):
    v, rate = VOCES[voz]
    mp3 = os.path.join(CACHE, f"{k:02d}_{voz}.mp3")
    js = mp3[:-4] + ".json"
    clave = f"{v}|{rate}|{texto}"
    if os.path.exists(js) and json.load(open(js)).get("clave") == clave:
        return mp3, json.load(open(js))["w"]
    for intento in range(5):
        try:
            com = edge_tts.Communicate(texto, v, rate=rate, boundary="WordBoundary")
            pal, audio = [], b""
            async for ch in com.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    pal.append([ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]])
            break
        except Exception as e:
            print("  reintento", k, e); await asyncio.sleep(2)
    open(mp3, "wb").write(audio)
    json.dump({"clave": clave, "w": pal}, open(js, "w"), ensure_ascii=False)
    return mp3, pal


def leer(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def bordes(x):
    """Primer y último instante con voz (ventanas de 10 ms sobre -45 dBFS)."""
    w = int(0.01 * SR)
    n = len(x) // w
    e = np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, 1))
    on = np.where(e > 10 ** (-45 / 20))[0]
    return on[0] * w / SR, (on[-1] + 1) * w / SR


async def main():
    lineas = [l.rstrip("\n").split("|") for l in open(os.path.join(PROY, "guion.txt"), encoding="utf-8") if l.strip()]
    out, pal, t = [], [], 0.0
    for k, (voz, texto, pausa) in enumerate(lineas):
        mp3, w = await sintetizar(k, voz, texto)
        x = leer(mp3)
        a, b = bordes(x)
        a = max(0, a - 0.03); b = min(len(x) / SR, b + 0.06)
        seg = x[int(a * SR):int(b * SR)].copy()
        f = int(0.006 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        # pausas internas (comas) de más de MAXP s: se acortan a MAXP quitando silencio real del medio
        w = [[p0 - a, p1 - a, tx] for p0, p1, tx in w]
        for i in range(len(w) - 2, -1, -1):
            g0, g1 = w[i][1] + 0.04, w[i + 1][0] - 0.03
            if g1 - g0 > MAXP:
                c0, c1 = int((g0 + 0.05) * SR), int((g1 - (MAXP - 0.05 - 0.07)) * SR)
                if c1 > c0 and np.sqrt(np.mean(seg[c0:c1] ** 2)) < 10 ** (-42 / 20):
                    q = int(0.004 * SR)
                    seg = np.concatenate([seg[:c0 - q] , seg[c0 - q:c0] * np.linspace(1, 0, q), seg[c1:c1 + q] * np.linspace(0, 1, q), seg[c1 + q:]])
                    d = (c1 - c0) / SR
                    for j in range(i + 1, len(w)):
                        w[j][0] -= d; w[j][1] -= d
                    b -= d
        a = 0.0
        # palabras del texto (con su puntuación) ↔ WordBoundary (sin puntuación), en orden
        tok = texto.split()
        if len(tok) != len(w):
            print(f"  ! frase {k}: {len(tok)} palabras en el texto, {len(w)} en WordBoundary: {[x[2] for x in w]}")
        j = 0
        for tk in tok:
            limpio = "".join(c for c in tk.lower() if c.isalnum())
            while j < len(w) and "".join(c for c in w[j][2].lower() if c.isalnum()) not in limpio and limpio not in "".join(c for c in w[j][2].lower() if c.isalnum()):
                j += 1
            if j >= len(w):
                raise SystemExit(f"frase {k}: no casa «{tk}»")
            pal.append(dict(w=tk, t0=round(t + w[j][0] - a, 3), t1=round(t + min(w[j][1], b) - a, 3), voz=voz, frase=k))
            j += 1
        out.append(seg); t += len(seg) / SR
        p = float(pausa)
        out.append(np.zeros(int(p * SR), np.float32)); t += p
    y = np.concatenate(out)
    st = np.clip(y * 32767, -32768, 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", os.path.join(AQUI, "voz_raw.wav")], input=st.tobytes(), check=True)
    json.dump(pal, open(os.path.join(AQUI, "palabras.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(pal)} palabras · {t:.2f} s")

asyncio.run(main())
