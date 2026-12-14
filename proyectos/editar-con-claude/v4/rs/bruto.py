#!/usr/bin/env python3
"""Bruto 9:16 con las 14 tomas (D1-D6) para el proyecto de Reel Studio: recorte centrado en ella (la persona del fondo
de las tomas nocturnas queda fuera), 1080x1920, 30 fps, con su audio. -> rs/tomas_dayanne.mp4 + rs/tomas/toma_NN.mp4"""
import os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = "/home/dikay/Documentos/bizzcut/challenge/"
SRC = {"D1": "Dia_01/Camera Recording - Oct 30, 2026 (1).mp4", "D2": "Dia_02/Camera Recording - Oct 28, 2026.mp4",
       "D3": "Dia_03/Camera Recording - Oct 30, 2026 (2).mp4", "D4": "Dia_03/Camera Recording - Oct 30, 2026 (3).mp4",
       "D5": "Dia_04/Camera Recording - Oct 31, 2026.mp4", "D6": "Dia_05/Camera Recording - Oct 31, 2026 (1).mp4"}
T = [("D1", 2.0, 4.6, 692), ("D2", 4.0, 4.4, 588), ("D3", 58.0, 4.5, 716), ("D4", 16.0, 4.4, 698), ("D5", 22.0, 4.2, 574),
     ("D6", 59.0, 4.3, 546), ("D1", 52.0, 4.4, 690), ("D2", 91.0, 4.4, 614), ("D3", 144.0, 4.2, 716), ("D4", 424.0, 4.5, 648),
     ("D5", 140.0, 4.3, 546), ("D6", 309.0, 4.2, 438), ("D4", 450.0, 4.3, 614), ("D1", 463.4, 4.4, 720)]
os.makedirs("tomas", exist_ok=True)
lista = []
for k, (d, s, dur, x0) in enumerate(T, 1):
    o = f"tomas/toma_{k:02d}.mp4"
    if not os.path.exists(o):
        subprocess.run(["nice", "-n", "15", "ionice", "-c3", "ffmpeg", "-v", "error", "-y", "-ss", f"{s}", "-i", R + SRC[d], "-t", f"{dur}",
                        "-vf", f"fps=30,crop=608:1080:{x0}:0,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p",
                        "-af", "aresample=48000", "-ac", "2", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-profile:v", "high", "-level:v", "4.0",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", o], check=True)
    lista.append(f"file '{os.path.abspath(o)}'")
open("tomas/lista.txt", "w").write("\n".join(lista) + "\n")
subprocess.run(["nice", "-n", "15", "ionice", "-c3", "ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "tomas/lista.txt",
                "-c", "copy", "-movflags", "+faststart", "tomas_dayanne.mp4"], check=True)
print("ok")
