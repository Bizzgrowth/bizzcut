# Une las escenas (sin recodificar), pone la voz continua (0,5 s de entrada, cola de 1 s) a −14 LUFS en dos pasadas
# (volume + alimiter=limit=0.84), AAC 192k 48 kHz → salida/ecommerce_tutorial.mp4 (de producto-ecommerce).
import json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "escenas"))
import tiempos
ESC = list(tiempos.escenas())
VOZ = os.path.join(AQUI, "..", "voz", "voz.mp3")
OUT = os.path.normpath(os.path.join(AQUI, "..", "..", "salida", "ecommerce_tutorial.mp4"))
TMP = "/tmp/bizzcut-tmp/ecom_final"
os.makedirs(TMP, exist_ok=True)
lista = os.path.join(TMP, "lista.txt")
open(lista, "w").write("".join(f"file '{os.path.join(AQUI, 'salida', 'escenas', e + '.mp4')}'\n" for e in ESC))
mudo = os.path.join(TMP, "mudo.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", mudo], check=True)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mudo], capture_output=True, text=True).stdout)


def medir(filtro):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", VOZ, "-af", filtro + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    return i, tp


base = f"adelay=500|500,apad=whole_dur={dur:.3f},aresample=48000"
i0, _ = medir(base)
g = -14.0 - i0
for _ in range(3):
    f = f"{base},volume={g:.2f}dB,alimiter=limit=0.84:level=false"
    i1, tp = medir(f)
    if abs(i1 + 14.0) < 0.15: break
    g += -14.0 - i1
print(f"voz: {i0:.2f} LUFS → {i1:.2f} LUFS (ganancia {g:+.2f} dB, pico {tp:.2f} dBFS)")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mudo, "-i", VOZ, "-filter_complex", f"[1:a]{f}[a]", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{dur:.3f}", "-movflags", "+faststart", OUT], check=True)
print(OUT, round(dur, 2), "s")
