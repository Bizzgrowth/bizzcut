#!/usr/bin/env python3
"""Mezcla del reel v3: voz a -14 LUFS, música 18 dB por debajo (y baja 4 dB más cuando ella habla), SFX sutiles.
Uso: python mezcla.py  ->  audio/mezcla.wav (48 kHz estéreo, 22,8 s) + audio/mezcla.json (eventos)"""
import json, os, subprocess
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR, FIN = 48000, 22.8
NS = int(SR * FIN)
BANCO = "/home/dikay/Documentos/bizzcut/challenge/kit/sonido/banco/"


def leer(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def lufs(x):
    p = subprocess.run(["ffmpeg", "-v", "info", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    s = p[p.rfind("Summary"):]
    i = float(s.split("I:")[1].split("LUFS")[0]); tp = float(s.split("Peak:")[1].split("dBFS")[0])
    return i, tp


db = lambda d: 10 ** (d / 20)

# ---------------------------------------------------------------- voz
voz = leer("../voz/voz_reel.mp3")[:NS]
voz = np.pad(voz, ((0, NS - len(voz)), (0, 0)))
iv, _ = lufs(voz); voz *= db(-14 - iv)
# envolvente de la voz para el ducking (ventana 60 ms, ataque rápido, suelta en 250 ms)
env = np.sqrt(np.convolve((voz ** 2).mean(1), np.ones(int(SR * 0.06)) / int(SR * 0.06), "same"))
habla = (20 * np.log10(env + 1e-9) > -38).astype(np.float32)
duck = np.zeros(NS, np.float32); a_up, a_dn = 1 - np.exp(-1 / (SR * 0.03)), 1 - np.exp(-1 / (SR * 0.25)); v = 0.0
for i in range(0, NS, 48):          # cada 1 ms
    tgt = habla[i]; v += ((a_up if tgt > v else a_dn) * 48) * (tgt - v); duck[i:i + 48] = v

# ---------------------------------------------------------------- música
mus = leer("audio/musica.mp3")[:NS]; mus = np.pad(mus, ((0, NS - len(mus)), (0, 0)))
im, _ = lufs(mus); mus *= db(-14 - 18 - im)
mus *= db(-4 * duck)[:, None]
f = int(SR * 0.04); mus[:f] *= np.linspace(0, 1, f)[:, None]; g = int(SR * 0.35); mus[-g:] *= np.linspace(1, 0.35, g)[:, None]

# ---------------------------------------------------------------- SFX: (t, archivo, dB de pico)
E = [(0.00, "audio/obturador.mp3", -17), (1.50, "audio/grave.mp3", -15), (1.74, BANCO + "whip_2.wav", -19),
     (2.48, BANCO + "pop_2.wav", -22), (3.33, BANCO + "soltar_1.wav", -20), (4.82, BANCO + "teclado_cama.wav", -30),
     (5.58, BANCO + "envio_1.wav", -21), (6.24, BANCO + "listo_1.wav", -21), (6.70, BANCO + "whoosh_3.wav", -20),
     (7.40, "audio/tijera.mp3", -19), (7.50, "audio/tijera.mp3", -22), (8.10, BANCO + "pop_1.wav", -21),
     (9.03, "audio/grave.mp3", -17), (9.86, BANCO + "whoosh_5.wav", -18), (10.64, BANCO + "whoosh_1.wav", -23),
     (11.13, BANCO + "pop_3.wav", -22), (12.31, BANCO + "whip_1.wav", -21),
     (12.48, BANCO + "clic_1.wav", -24), (12.62, BANCO + "clic_1.wav", -24), (12.76, BANCO + "clic_1.wav", -24), (12.94, BANCO + "aceptar_1.wav", -22),
     (13.38, BANCO + "whoosh_2.wav", -21), (14.22, "audio/grave.mp3", -16), (14.97, BANCO + "whoosh_4.wav", -19),
     (15.20, BANCO + "pop_1.wav", -25), (15.32, BANCO + "pop_3.wav", -25), (15.46, BANCO + "pop_1.wav", -25), (15.78, BANCO + "whip_1.wav", -22), (16.54, "audio/glitch.mp3", -20), (17.00, BANCO + "zap_1.wav", -27),
     (20.30, "audio/sello.mp3", -16), (20.70, BANCO + "whip_3.wav", -22), (21.10, BANCO + "pop_2.wav", -20), (22.00, BANCO + "pop_4.wav", -21)]
E += [(t, BANCO + "tic_2.wav", -27) for t in (6.04, 6.20, 6.36)]                          # tool calls de Reel Studio (S4)
E += [(t, BANCO + "tic_1.wav", -28) for t in (9.60, 9.67, 9.74, 9.81)]                    # marcas de transición (S5)
E += [(13.56 + k * 0.066, BANCO + "tic_1.wav", -27) for k in range(10)]                    # contador
E += [(t, BANCO + "tic_2.wav", -26) for t in (19.40, 19.54, 19.68, 19.82, 19.96, 20.10)]    # filas revisadas (S9)
sfx = np.zeros((NS, 2), np.float32); cache = {}
for t, p, pk in E:
    if p not in cache: cache[p] = leer(p)
    x = cache[p].copy()
    if "teclado" in p: x = x[:int(SR * 0.7)]; x[-int(SR * 0.15):] *= np.linspace(1, 0, int(SR * 0.15))[:, None]
    x *= db(pk) / max(1e-6, np.abs(x).max())
    i = int(t * SR); n = min(len(x), NS - i)
    if n > 0: sfx[i:i + n] += x[:n]
# los SFX bajan 3 dB más donde hay palabra (que no tapen la voz)
sfx *= db(-3 * duck)[:, None]

def limitar(x, techo=db(-2.0)):
    """Limitador con anticipación de 5 ms y suelta de 80 ms (sin distorsión)."""
    g = np.minimum(1, techo / (np.abs(x).max(1) + 1e-9))
    k = int(SR * 0.005); gm = np.array([g[max(0, i - k):i + k + 1].min() for i in range(0, len(g), 48)]).repeat(48)[:len(g)]
    out = np.empty_like(gm); v = 1.0; rel = 1 - np.exp(-1 / (SR * 0.08))
    for i in range(len(gm)):
        v = gm[i] if gm[i] < v else v + rel * (gm[i] - v); out[i] = v
    return x * out[:, None]

mix = voz + mus + sfx
for _ in range(3):
    il, tp = lufs(mix); mix *= db(-14 - il); mix = limitar(mix)
il, tp = lufs(mix)
print(f"voz {lufs(voz)[0]:.1f} LUFS · música {lufs(mus)[0]:.1f} · sfx {lufs(sfx)[0]:.1f} · mezcla {il:.1f} LUFS, pico real {tp:.1f} dBTP")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", "audio/mezcla.wav"], input=mix.astype(np.float32).tobytes(), check=True)
json.dump([{"t": t, "sfx": os.path.basename(p), "pico_db": pk} for t, p, pk in E], open("audio/mezcla.json", "w"), indent=1)
