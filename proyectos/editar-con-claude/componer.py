#!/usr/bin/env python3
"""Une la placa (tomas reales), la capa de gráficos con alfa y el sonido → reel final.
Uso: python3 componer.py <placa.mp4> <capa.mov> <sfx.wav> <salida.mp4> [voz.mp3]
Sin voz: solo efectos (versión provisional). Con voz: voz + efectos, máster a -14 LUFS y -1,5 dBTP.
Salida: H.264 High nivel 4.0, yuv420p, BT.709 completo, 30 fps, +faststart (lo que exige la RX 560)."""
import sys, json, subprocess
placa, capa, sfx, out = sys.argv[1:5]
voz = sys.argv[5] if len(sys.argv) > 5 else None
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", placa], capture_output=True, text=True).stdout)
args = ["ffmpeg", "-v", "error", "-y", "-i", placa, "-i", capa, "-i", sfx] + (["-i", voz] if voz else [])
v = ("[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp[p];[1:v]format=gbrap[c];[p][c]overlay=0:0:format=gbrp,"
     "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
     "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v]")
if voz:
    a = "[3:a]aresample=48000,volume=1.0[vz];[2:a]aresample=48000,volume=0.55[fx];[vz][fx]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
else:
    a = "[2:a]aresample=48000,alimiter=limit=0.84[a]"
args += ["-filter_complex", v + ";" + a, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-r", "30",
         "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out]
subprocess.run(args, check=True)
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                "stream=codec_name,profile,level,pix_fmt,width,height,color_primaries,color_transfer,color_space,r_frame_rate",
                                "-of", "json", out], capture_output=True, text=True).stdout)["streams"][0]
mal = [k for k, ok in [("h264 High", pr["codec_name"] == "h264" and pr["profile"] == "High"), ("nivel 4.0", pr["level"] == 40),
                       ("yuv420p", pr["pix_fmt"] == "yuv420p"), ("1080x1920", (pr["width"], pr["height"]) == (1080, 1920)),
                       ("30 fps", pr["r_frame_rate"] == "30/1")] + [(k, pr.get(k) == "bt709") for k in ("color_primaries", "color_transfer", "color_space")] if not ok]
if mal:
    sys.exit(f"✗ {out} NO cumple: {mal} · {pr}")
print(f"✓ {out}: H.264 High 4.0 · yuv420p · BT.709 · 1080x1920 · 30 fps")
