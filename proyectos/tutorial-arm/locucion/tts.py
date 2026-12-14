#!/usr/bin/env python3
"""tts.py <texto|@archivo> salida.mp3 [--modelo M] [--est 0.45] [--sim 0.88] [--estilo 0.28] [--prev "..."] [--next "..."] [--seed N]
Voz de Dayanne (ElevenLabs). La key se lee del entorno (ELEVENLABS_API_KEY), nunca de archivos del proyecto.
Guarda salida.mp3 + salida.json (tiempos por carácter) y suma lo cobrado en gasto.log."""
import base64, json, os, sys, time, urllib.request, urllib.error

VOZ = "AhekHjUBPLXe4SvccrQL"
a = sys.argv[1:]
def opt(n, d=None): return a[a.index("--" + n) + 1] if "--" + n in a else d
texto, sal = a[0], a[1]
if texto.startswith("@"): texto = open(texto[1:]).read().strip()
modelo = opt("modelo", "eleven_multilingual_v2")
key = os.environ.get("ELEVENLABS_API_KEY")
if not key: sys.exit("falta ELEVENLABS_API_KEY (set -a; . ~/.config/elevenlabs.env; set +a)")
if modelo.startswith("eleven_v3") or modelo.startswith("eleven_v4"):
    vs = {"stability": float(opt("est", 0.5)), "similarity_boost": float(opt("sim", 0.88))}
else:
    vs = {"stability": float(opt("est", 0.45)), "similarity_boost": float(opt("sim", 0.88)),
          "style": float(opt("estilo", 0.28)), "use_speaker_boost": True}
body = {"text": texto, "model_id": modelo, "voice_settings": vs, "language_code": "es"}
if opt("seed"): body["seed"] = int(opt("seed"))
if opt("prev") and not modelo.startswith("eleven_v"): body["previous_text"] = opt("prev")
if opt("next") and not modelo.startswith("eleven_v"): body["next_text"] = opt("next")
fmt = opt("formato", "mp3_44100_192")
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}/with-timestamps?output_format={fmt}",
                             data=json.dumps(body).encode(), headers={"xi-api-key": key, "Content-Type": "application/json"})
try:
    resp = urllib.request.urlopen(req, timeout=240); r = json.load(resp)
except urllib.error.HTTPError as e:
    sys.exit(f"ElevenLabs {e.code}: {e.read().decode()[:600]}")
open(sal, "wb").write(base64.b64decode(r["audio_base64"]))
al = r.get("alignment") or {}
json.dump({"texto": texto, "modelo": modelo, "ajustes": vs, "caracteres": al.get("characters", []),
           "inicio": al.get("character_start_times_seconds", []), "fin": al.get("character_end_times_seconds", [])},
          open(os.path.splitext(sal)[0] + ".json", "w"), ensure_ascii=False)
costo = resp.headers.get("character-cost") or resp.headers.get("x-character-count") or str(len(texto))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gasto.log"), "a") as g:
    g.write(f"{time.strftime('%H:%M:%S')}\t{costo}\t{len(texto)}\t{modelo}\t{os.path.basename(sal)}\n")
print(f"→ {sal} ({(al.get('character_end_times_seconds') or [0])[-1]:.2f} s) · cobrados: {costo}")
