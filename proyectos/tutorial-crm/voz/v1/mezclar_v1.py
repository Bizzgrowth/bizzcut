"""Mezcla final: voz por escena (EQ, de-esser, compresión suave, sin reverb) + efectos de interfaz muy bajos,
-16 LUFS integrados y pico real <= -1 dBTP (loudnorm en dos pasadas + limitador)."""
import json, os, re, subprocess as sp
AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(AQ, "..", "video")
man = json.load(open(os.path.join(V, "salida", "manifiesto.json")))
orden = sorted(man)
off, ins, filt = 0.0, [], []
for k, n in enumerate(orden):
    ins += ["-i", os.path.join(AQ, "tomas", n + ".mp3")]
    d = int(round((off + man[n]["voz0"]) * 1000))
    filt.append(f"[{k}:a]aresample=48000,highpass=f=75,equalizer=f=220:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.4:g=1.5,"
                f"deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,adelay={d}:all=1[v{k}]")
    off += man[n]["dur"]
total = off
sfx = os.path.join(V, "salida", "esc", "sfx_todo.wav")
# efectos: las pistas de cada escena una detrás de otra
lst = os.path.join(V, "salida", "esc", "sfx.txt")
open(lst, "w").write("".join(f"file '{n}_sfx.wav'\n" for n in orden))
sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "48000", "-ac", "2", sfx], check=True)
ins += ["-i", sfx]
k = len(orden)
filt.append("".join(f"[v{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0:dropout_transition=0,pan=stereo|c0=c0|c1=c0[voz]")
filt.append(f"[{k}:a]volume=-9dB[fx]")
filt.append(f"[voz][fx]amix=inputs=2:normalize=0,atrim=0:{total:.3f}[pre]")
base = ";".join(filt)
pre = os.path.join(AQ, "mezcla", "pre.wav")
sp.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", base, "-map", "[pre]", "-c:a", "pcm_s24le", pre], check=True)
r = sp.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S).group(0))
fin = os.path.join(AQ, "mezcla", "final.wav")
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.85:attack=2:release=50:level=false,aresample=48000")
sp.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", af, "-c:a", "pcm_s24le", fin], check=True)
print("total", round(total, 2), "medido antes", m["input_i"], m["input_tp"])
