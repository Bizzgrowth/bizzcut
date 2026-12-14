#!/usr/bin/env python3
"""Placa de video (debajo de la capa de gráficos): las tomas reales de Dayanne del Día 1.
  1 · gancho: toma en crudo (plana) → a los 0,34 s crash zoom + color
  3 · tarjeta de la toma en crudo (960x540 en 60,500): primero el tramo con la retoma y el silencio, luego la toma buena
  7 · cierre a cámara con punch-in
Uso: python3 placa.py <salida.mp4>   (lee cortes.json y palabras.json que deja build.py)"""
import os, sys, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(AQUI, "cortes.json")))
PAL = json.load(open(os.path.join(AQUI, "palabras.json")))
TOMA = os.path.expanduser("~/Documentos/ai_challenge/Dia_01/Camera Recording - Oct 30, 2026 (1).mp4")
OUT = sys.argv[1]
FIN = C["fin"]
VERT = "crop=576:1024:650:56,scale=1080:1920:flags=lanczos,setsar=1"
GRADE = "eq=saturation=1.12:contrast=1.06:brightness=0.01"
PLANO = "eq=saturation=0.78:contrast=0.93"


def zoom(z):   # z: expresión del zoom en función de on (fotograma de salida del tramo)
    return f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"


ZA = 0.34
s1 = C["s1fin"] + 0.02
c3a, c3b, cut3 = C["s3"][0], C["s3"][1] + 0.02, C["cut3"]
s7 = C["s7"]
p7 = PAL[83]["s"] - 0.04            # punch-in en "quieres"
# (inicio en el reel, duración, inicio en la toma, filtro)
T = [(0, ZA, 2.7, f"{VERT},{PLANO}"),
     (ZA, s1 - ZA, 2.7 + ZA, f"{VERT},{zoom(f'if(lt(on,5),1+0.2*(1-pow(1-on/5,3)),1.2+0.03*(on-5)/{max(1, (s1 - ZA) * 30 - 5):.0f})')},{GRADE}"),
     (c3a, cut3 - c3a, 25.5, "scale=960:540:flags=lanczos,setsar=1," + GRADE),
     (cut3, c3b - cut3, 29.82, "scale=960:540:flags=lanczos,setsar=1," + GRADE),
     (s7, p7 - s7, 5.45, f"{VERT},{GRADE}"),
     (p7, FIN - p7 + 0.05, 5.45 + p7 - s7, f"{VERT},{zoom('1.12')},{GRADE}")]
POS = [(0, 0), (0, 0), (60, 500), (60, 500), (0, 0), (0, 0)]
args = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0xf6f3ec:s=1080x1920:r=30:d={FIN}"]
for ini, dur, src, _ in T:
    args += ["-ss", f"{src:.3f}", "-t", f"{dur + 0.1:.3f}", "-i", TOMA]
fc, prev = [], "0:v"
for k, ((ini, dur, src, f), (x, y)) in enumerate(zip(T, POS), 1):
    fc.append(f"[{k}:v]fps=30,{f},trim=duration={dur:.3f},setpts=PTS-STARTPTS+{ini:.3f}/TB[v{k}]")
    fc.append(f"[{prev}][v{k}]overlay={x}:{y}:eof_action=pass:enable='between(t,{ini:.3f},{ini + dur - 0.001:.3f})'[o{k}]")
    prev = f"o{k}"
args += ["-filter_complex", ";".join(fc), "-map", f"[{prev}]", "-t", f"{FIN}", "-r", "30", "-c:v", "libx264", "-crf", "12", "-preset", "fast",
         "-pix_fmt", "yuv420p", "-an", OUT]
subprocess.run(args, check=True)
print("placa →", OUT)
