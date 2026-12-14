#!/usr/bin/env python3
"""tts.py <voice_id> <texto|@archivo> salida.mp3 --modelo M [--est 0.5 --sim 0.8 --estilo 0.3 --vel 1.0 --seed N --prev "texto anterior"]
Guarda salida.mp3 (44,1 kHz 128 kbps) y salida.json con tiempos por carácter. Imprime caracteres cobrados (cabecera)."""
import base64, json, os, sys, urllib.request, urllib.error
def key():   # la key se lee de ELEVENLABS_API_KEY o de ~/.config/elevenlabs.env (nunca del repo)
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k:
        for l in open(os.path.expanduser("~/.config/elevenlabs.env")):
            if l.startswith("ELEVENLABS_API_KEY="): k = l.split("=", 1)[1].strip()
    return k
a = sys.argv[1:]
def opt(n, d=None): return a[a.index("--" + n) + 1] if "--" + n in a else d
voz, texto, sal = a[0], a[1], a[2]
if texto.startswith("@"): texto = open(texto[1:]).read().strip()
modelo = opt("modelo", "eleven_multilingual_v2")
vs = {"stability": float(opt("est", 0.5)), "similarity_boost": float(opt("sim", 0.8))}
if opt("estilo") is not None: vs["style"] = float(opt("estilo"))
if opt("vel") is not None: vs["speed"] = float(opt("vel"))
if not modelo.startswith("eleven_v3"): vs["use_speaker_boost"] = True
body = {"text": texto, "model_id": modelo, "voice_settings": vs, "language_code": "es"}
if opt("seed"): body["seed"] = int(opt("seed"))
if opt("prev"): body["previous_text"] = opt("prev")
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voz}/with-timestamps?output_format=mp3_44100_128",
    data=json.dumps(body).encode(), headers={"xi-api-key": key(), "Content-Type": "application/json"})
try:
    resp = urllib.request.urlopen(req, timeout=240); r = json.load(resp)
except urllib.error.HTTPError as e:
    sys.exit(f"ElevenLabs {e.code}: {e.read().decode()[:600]}")
open(sal, "wb").write(base64.b64decode(r["audio_base64"]))
al = r.get("alignment") or {}
json.dump({"texto": texto, "modelo": modelo, "ajustes": vs, "caracteres": al.get("characters", []), "inicio": al.get("character_start_times_seconds", []),
           "fin": al.get("character_end_times_seconds", [])}, open(os.path.splitext(sal)[0] + ".json", "w"), ensure_ascii=False)
print(f"→ {sal} ({(al.get('character_end_times_seconds') or [0])[-1]:.2f} s) · cobrados: {resp.headers.get('character-cost') or resp.headers.get('x-character-count')}")
