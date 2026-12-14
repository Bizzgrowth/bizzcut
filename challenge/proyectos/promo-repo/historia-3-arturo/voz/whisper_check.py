"""Transcribe cada frase (o un wav) con faster-whisper y compara con el guion. Uso: .venv python voz/whisper_check.py [archivos...]"""
import sys, glob, json, subprocess, numpy as np, re, os
from faster_whisper import WhisperModel
def cargar(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
m = WhisperModel(os.environ.get("WM", "medium"), device="cpu", compute_type="int8")
fs = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(__file__), "frases", "f*.mp3")))
out = {}
for f in fs:
    segs, _ = m.transcribe(cargar(f), language="es", word_timestamps=True, beam_size=5, vad_filter=False,
                           initial_prompt="Arturo, contador, panadera, ferretería, hoja de cálculo, feed, DM.")
    ws = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    out[os.path.basename(f)] = ws
    print(os.path.basename(f), "→", " ".join(w[2] for w in ws))
if len(fs) == 1 and fs[0].endswith(".wav"):
    json.dump([{"w": [list(x) for x in v]} for v in out.values()], open(os.path.join(os.path.dirname(__file__), "voz_whisper.json"), "w"), ensure_ascii=False)
