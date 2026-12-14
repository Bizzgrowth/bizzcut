#!/usr/bin/env python3
"""Une las escenas renderizadas (video/salida/NN_*.mp4) en salida/bizzgrowth_estetica.mp4, mudo (sin pista de audio),
sin recodificar, y comprueba duración, H.264 nivel 4.0 y etiquetas BT.709."""
import glob, json, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = f"{R}/video"; S = f"{R}/salida"; os.makedirs(S, exist_ok=True)
esc = sorted(os.path.basename(p)[:-3] for p in glob.glob(f"{V}/escenas/[0-9]*.py"))
lst = f"{V}/salida/concat.txt"
open(lst, "w").write("".join(f"file '{V}/salida/{e}.mp4'\n" for e in esc))
fin = f"{S}/bizzgrowth_estetica.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-map", "0:v", "-c", "copy", "-an",
                "-movflags", "+faststart", fin], check=True)
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", fin],
                               capture_output=True, text=True).stdout)
vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
esperado = sum(json.load(open(f"{V}/meta/{e}.json"))["dur"] for e in esc)
print(json.dumps({"archivo": fin, "duracion": float(pr["format"]["duration"]), "esperado": round(esperado, 3),
                  "audio": any(s["codec_type"] == "audio" for s in pr["streams"]),
                  "codec": vs["codec_name"], "perfil": vs.get("profile"), "nivel": vs.get("level"),
                  "tam": f'{vs["width"]}x{vs["height"]}', "fps": vs["r_frame_rate"], "pix": vs.get("pix_fmt"),
                  "color": [vs.get("color_range"), vs.get("color_space"), vs.get("color_transfer"), vs.get("color_primaries")]},
                 ensure_ascii=False, indent=1))
