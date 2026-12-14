#!/usr/bin/env python3
"""Tutorial Estética: une las escenas renderizadas y les pone la voz continua (sin cortes ni silencios añadidos).
    python3 tutorial/herramientas/mezclar.py
- video: concat (-c copy) de video/salida/<escena>.mp4 en el orden de video/tiempos.json → maestro_mudo.mp4
- audio: voz intacta con 0,5 s de entrada (adelay) + efectos de interfaz de cada escena a −12 dB, en dos pasadas:
  mide la sonoridad integrada y aplica volume=(−14 − I) dB + alimiter=limit=0.84; AAC 192k 48 kHz; ~1 s de cola.
- salida: producto-estetica/salida/estetica_tutorial.mp4 y salida/tutorial_hoja_1fps.jpg (+ partes de 50 s para revisar)."""
import json, os, re, subprocess as sp, sys
AQ = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(AQ); V = os.path.join(T, "video"); P = os.path.dirname(T)
SAL = os.path.join(V, "salida"); LEAD = 0.5
VOZ = os.path.join(T, "voz", "voz.mp3"); OUT = os.path.join(P, "salida", "estetica_tutorial.mp4")
run = lambda *a, **k: sp.run(list(a), check=True, **k)
dur = lambda p: float(sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
tiempos = json.load(open(os.path.join(V, "tiempos.json")))
orden = list(tiempos)
durs, offs, o = [], [], 0.0
for n in orden:
    d = dur(os.path.join(SAL, n + ".mp4")); durs.append(d); offs.append(o)
    if abs(o - tiempos[n]["ini"]) > 0.02 or abs(d - tiempos[n]["dur"]) > 0.04:
        print(f"aviso: {n} empieza en {o:.3f} (esperado {tiempos[n]['ini']:.3f}), dura {d:.3f} (esperado {tiempos[n]['dur']:.3f})")
    o += d
total = o
open(os.path.join(SAL, "concat.txt"), "w").write("".join(f"file '{n}.mp4'\n" for n in orden))
mudo = os.path.join(SAL, "maestro_mudo.mp4")
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(SAL, "concat.txt"), "-an", "-c", "copy", mudo)
ins = ["-i", VOZ]; f = [f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay={int(LEAD * 1000)}:all=1[voz]"]; fx = []
for k, n in enumerate(orden):
    w = os.path.join(SAL, n + "_sfx.wav")
    if not os.path.exists(w):
        continue
    ins += ["-i", w]; j = len(ins) // 2 - 1
    f.append(f"[{j}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{durs[k]:.4f},adelay={int(round(offs[k] * 1000))}:all=1[s{k}]"); fx.append(f"[s{k}]")
if fx:
    f.append("".join(fx) + f"amix=inputs={len(fx)}:normalize=0:dropout_transition=0,volume=-12dB[fx]")
    f.append(f"[voz][fx]amix=inputs=2:normalize=0,apad,atrim=0:{total:.4f}[pre]")
else:
    f.append(f"[voz]apad,atrim=0:{total:.4f}[pre]")
os.makedirs(os.path.join(SAL, "mezcla"), exist_ok=True)
pre = os.path.join(SAL, "mezcla", "pre.wav"); fin = os.path.join(SAL, "mezcla", "final.wav")
run("ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[pre]", "-c:a", "pcm_s24le", pre)
def integrada(p):
    r = sp.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rindex("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))
i0, _ = integrada(pre)
g = -14.0 - i0
for _ in range(3):   # el limitador baja un poco la integrada: se corrige la ganancia hasta quedar en −14 ± 0,2
    run("ffmpeg", "-v", "error", "-y", "-i", pre, "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:attack=1:release=40:level=false,afade=t=out:st={total - 0.5:.3f}:d=0.5", "-c:a", "pcm_s24le", fin)
    i1, pk = integrada(fin)
    if abs(i1 + 14.0) <= 0.2:
        break
    g += -14.0 - i1
os.makedirs(os.path.dirname(OUT), exist_ok=True)
run("ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-t", f"{total:.4f}", "-movflags", "+faststart", OUT)
print(f"{OUT}\n  duración {dur(OUT):.3f} s · voz {i0:.1f} → {i1:.1f} LUFS (ganancia {g:+.1f} dB) · pico real {pk:.1f} dBTP")
# hoja de 1 foto por segundo
H = os.path.join(SAL, "hoja1")
if os.path.isdir(H):
    os.rename(H, f"/tmp/bizzcut-papelera/hoja1_tut_{os.getpid()}")
os.makedirs(H)
run("ffmpeg", "-v", "error", "-i", OUT, "-vf", "fps=1,scale=320:-1,drawtext=text='%{eif\\:t+0.5\\:d}':x=6:y=6:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6", "-start_number", "0", os.path.join(H, "%03d.jpg"))
N = len(os.listdir(H)); F = (N + 9) // 10
run("ffmpeg", "-v", "error", "-y", "-start_number", "0", "-i", os.path.join(H, "%03d.jpg"), "-vf", f"tile=10x{F}:padding=3:color=0x333333", "-frames:v", "1", "-q:v", "3", os.path.join(P, "salida", "tutorial_hoja_1fps.jpg"))
for p in range(0, (N + 49) // 50):
    sp.run(["ffmpeg", "-v", "error", "-y", "-start_number", str(p * 50), "-i", os.path.join(H, "%03d.jpg"), "-vf", "tile=10x5:padding=3:color=0x333333", "-frames:v", "1", "-q:v", "3", os.path.join(H, f"parte{p}.jpg")])
print(f"  {N} fotos → salida/tutorial_hoja_1fps.jpg")
