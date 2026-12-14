#!/usr/bin/env python3
"""Versión sin voz (tiempos provisionales): une las escenas (-c copy) y pone solo los efectos de interfaz, bajos, en el
tiempo de cada escena. Sin música ni normalización (no hay voz que nivelar). Salida: salida/bidstimate_sin_voz.mp4."""
import glob, json, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = f"{R}/video"; S = f"{R}/salida"; os.makedirs(S, exist_ok=True)
run = lambda *a: subprocess.run(list(a), check=True)
esc = sorted(os.path.basename(p)[:-3] for p in glob.glob(f"{V}/escenas/[0-9]*.py"))
meta = {e: json.load(open(f"{V}/meta/{e}.json")) for e in esc}
ini, t0 = {}, 0.0
for e in esc:
    ini[e] = t0; t0 += meta[e]["dur"]
TOTAL = t0
lst = f"{V}/salida/concat.txt"
open(lst, "w").write("".join(f"file '{V}/salida/{e}.mp4'\n" for e in esc))
mudo = f"{V}/salida/mudo.mp4"
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", mudo)
ins, fs = ["-f", "lavfi", "-t", f"{TOTAL:.3f}", "-i", "anullsrc=r=48000:cl=stereo"], []
for e in esc:
    sfx = f"{V}/salida/{e}_sfx.wav"
    if os.path.exists(sfx):
        n = 1 + len(fs); ins += ["-i", sfx]; d = int(round(ini[e] * 1000))
        fs.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-14dB,adelay={d}|{d}[s{n}]")
st = "".join(f"[s{i + 1}]" for i in range(len(fs)))
cad = ";".join(fs) + f";[0:a]{st}amix=inputs={len(fs) + 1}:normalize=0,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[a]"
fin = f"{S}/bidstimate_sin_voz.mp4"
run("ffmpeg", "-v", "error", "-y", "-i", mudo, *ins, "-filter_complex", cad, "-map", "0:v", "-map", "[a]",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", fin)
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", fin], capture_output=True, text=True).stdout)
vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
me = subprocess.run(["ffmpeg", "-hide_banner", "-i", fin, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", me)[-1]; TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", me)[-1]
print(f"{fin}\n  {vs['width']}x{vs['height']} {vs['r_frame_rate']} {vs['codec_name']} {vs.get('profile')} nivel {vs.get('level')} "
      f"{vs.get('color_primaries')}/{vs.get('color_transfer')}/{vs.get('color_space')}/{vs.get('color_range')} · "
      f"{float(pr['format']['duration']):.2f} s (escenas {TOTAL:.2f} s) · efectos {I} LUFS, pico {TP} dBTP")
