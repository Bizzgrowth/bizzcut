#!/usr/bin/env python3
"""Arma la entrega: une las escenas (salida/<escena>.mp4, -c copy), coloca la voz (video/voz.json) en el tiempo de cada
escena, efectos de interfaz muy bajos, cadena de voz (EQ suave, de-esser, compresión ligera) y loudnorm a −16 LUFS / −1,5 dBTP.
Salidas: salida/tutorial_arm.mp4, salida/hoja.jpg (un cuadro cada 5 s), salida/miniatura.png, guion.md."""
import glob, json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = f"{R}/video"; S = f"{R}/salida"; os.makedirs(S, exist_ok=True)
run = lambda *a, **k: subprocess.run(list(a), check=True, **k)
esc = sorted(os.path.basename(p)[:-3] for p in glob.glob(f"{V}/escenas/[0-9]*.py"))
meta = {e: json.load(open(f"{V}/meta/{e}.json")) for e in esc}
voz = json.load(open(f"{V}/voz.json"))
t0, ini = 0.0, {}
for e in esc:
    ini[e] = t0; t0 += meta[e]["dur"]
TOTAL = t0
# 1 · video mudo
lst = f"{V}/salida/concat.txt"
open(lst, "w").write("".join(f"file '{V}/salida/{e}.mp4'\n" for e in esc))
mudo = f"{V}/salida/mudo.mp4"
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", mudo)
# 2 · audio: voz definitiva continua (sin cortar, acelerar ni estirar; las escenas se cortaron en sus silencios),
# solo limpieza suave (pasa-altos 70 Hz) + efectos de interfaz muy bajos; luego loudnorm a −16 LUFS / −1 dBTP.
ins = ["-i", voz["continuo"]]
fs = []
for e in esc:
    sfx = f"{V}/salida/{e}_sfx.wav"
    if os.path.exists(sfx):
        n = len(ins) // 2; ins += ["-i", sfx]
        d = int(round(ini[e] * 1000))
        fs.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-18dB,adelay={d}|{d}[s{n}]")
st = "".join(x[x.rindex("["):] for x in fs)
# v3: el video termina tras "…te dejo el enlace en la descripción." (se quita "Porque el futuro…"). La voz acaba en
# 141,58 s y la frase siguiente empieza en 141,80 s: fundido de 0,3 s sobre la caída final y corte en 141,76 s; luego
# silencio hasta el final (cola de ~1,5 s sobre la página del repo).
CORTE, FUNDE = 141.76, 141.45
cad = (f"[0:a]atrim=0:{CORTE},asetpts=PTS-STARTPTS,afade=t=out:st={FUNDE}:d={CORTE - FUNDE:.2f},"
       "aresample=48000,highpass=f=70,aformat=channel_layouts=stereo[vz]")
cad += (";" + ";".join(fs) + f";[vz]{st}amix=inputs={len(fs) + 1}:normalize=0[mx]") if fs else ";[vz]anull[mx]"
cad += f";[mx]apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[pre]"
pre = f"{V}/salida/mezcla_pre.wav"
run("ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", cad, "-map", "[pre]", "-ar", "48000", pre)
med = subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-16:TP=-1.2:LRA=11:print_format=json", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
m = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
ln = (f"loudnorm=I=-16:TP=-1.2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.87:level=false,aresample=48000")
fin = f"{S}/tutorial_arm.mp4"
run("ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", pre, "-filter_complex", f"[1:a]{ln}[a]", "-map", "0:v", "-map", "[a]",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", "-shortest", fin)
# 3 · verificación
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", fin], capture_output=True, text=True).stdout)
vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]; au = [s for s in pr["streams"] if s["codec_type"] == "audio"][0]
me = subprocess.run(["ffmpeg", "-hide_banner", "-i", fin, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", me)[-1]; TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", me)[-1]
print(f"{fin}\n  {vs['width']}x{vs['height']} {vs['r_frame_rate']} {vs['codec_name']} {vs.get('profile')} nivel {vs.get('level')} "
      f"{vs.get('color_primaries')}/{vs.get('color_transfer')}/{vs.get('color_space')}/{vs.get('color_range')}\n"
      f"  audio {au['codec_name']} {int(au.get('bit_rate', 0)) // 1000} kb/s {au['sample_rate']} Hz · duración {float(pr['format']['duration']):.2f} s\n"
      f"  sonoridad integrada {I} LUFS · pico verdadero {TP} dBTP")
# 4 · hoja de contacto (un cuadro cada 5 s) y guion con tiempos
hd = f"{V}/salida/hoja"; os.makedirs(hd, exist_ok=True)
for f in glob.glob(f"{hd}/*.jpg"): os.remove(f)
run("ffmpeg", "-v", "error", "-y", "-i", fin, "-vf", "fps=1/5,scale=384:-1", f"{hd}/%03d.jpg")
n = len(glob.glob(f"{hd}/*.jpg")); cols = 6; filas = (n + cols - 1) // cols
run("ffmpeg", "-v", "error", "-y", "-i", f"{hd}/%03d.jpg", "-vf", f"tile={cols}x{filas}:padding=4:color=0x333333", "-frames:v", "1", "-q:v", "3", f"{S}/hoja.jpg")
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
bl = [x for x in json.load(open(f"{V}/bloques.json")) if x["escena"] != "10_frase"]   # v3: sin la frase final
bl[-1]["fin"] = TOTAL
g = ["# ARM · tutorial (narración con tiempos)", "",
     f"Duración total: {mm(TOTAL)} ({TOTAL:.1f} s). Voz definitiva: voz/web/audio_arm.mpeg (continua, sin cortes ni cambios de velocidad).",
     "Tiempos = inicio y fin de cada escena en salida/tutorial_arm.mp4; texto según la transcripción con tiempos por palabra.", ""]
for x in bl:
    g += [f"**{mm(x['inicio'])} – {mm(x['fin'])}** · `{x['escena']}`", "", x["texto"].replace("Cloud Code", "Claude Code").replace("Cloud lee", "Claude lee"), ""]
open(f"{R}/guion.md", "w").write("\n".join(g))
print("  hoja:", f"{S}/hoja.jpg", f"({n} cuadros)", "· guion:", f"{R}/guion.md")
