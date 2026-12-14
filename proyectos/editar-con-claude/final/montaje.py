#!/usr/bin/env python3
"""Base del reel final: cortes rápidos de las tomas de cámara de Dayanne (Día 1) en 9:16, con la voz clonada como audio.
Uso: python3 montaje.py  ->  montaje.mp4 + cortes.txt (tiempos de cada corte)."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "/home/dikay/Documentos/bizzcut/challenge/Dia_01/Camera Recording - Oct 30, 2026 (1).mp4"
# (inicio en la toma, duración): sonrisas y gestos sin hablar primero; tramos hablando de 1,2 s como máximo
C = [(2.40, .85), (54.30, .80), (436.0, 1.2), (4.36, .73), (440.0, .95), (6.05, 1.05), (444.5, .9), (55.4, .9), (447.0, .85),
     (449.0, 1.0), (57.2, .8), (432.0, 1.0), (433.6, 1.1), (438.0, 1.1), (442.0, 1.0), (456.5, 1.0), (459.0, 1.05), (452.4, 1.05),
     (461.3, 1.0), (463.0, 1.0), (464.2, 1.1), (465.45, 2.3)]
args = ["ffmpeg", "-v", "error", "-y"]
for s, d in C:
    args += ["-ss", f"{s:.3f}", "-t", f"{d + 0.2:.3f}", "-i", F]
args += ["-i", "../voz/voz_reel.mp3"]
fc, t, cuts = [], 0, []
for i, (s, d) in enumerate(C):
    n = round(d * 30)
    fc.append(f"[{i}:v]fps=30,trim=end_frame={n},setpts=PTS-STARTPTS,crop=608:1080:636:0,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[v{i}]")
    t += n / 30; cuts.append(round(t, 3))
fc.append("".join(f"[v{i}]" for i in range(len(C))) + f"concat=n={len(C)}:v=1:a=0[v]")
tot = cuts[-1]
fc.append(f"[{len(C)}:a]aresample=48000,apad,atrim=end={tot:.3f}[a]")
args += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "montaje.mp4"]
subprocess.run(args, check=True)
open("cortes.txt", "w").write(" ".join(map(str, cuts[:-1])))
print("total", tot, "cortes", cuts[:-1])
