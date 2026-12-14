"""Transcripción con marcas por palabra (faster-whisper, MIT; modelo Whisper medium, MIT). Corre en su propio entorno uv:
    uv run --with faster-whisper==1.2.1 python whisper_cli.py audio.wav salida.json [idioma|auto]"""
import json, sys, wave
import numpy as np
from faster_whisper import WhisperModel

audio, salida = sys.argv[1], sys.argv[2]
idioma = None if len(sys.argv) < 4 or sys.argv[3] == "auto" else sys.argv[3]
modelo = WhisperModel("medium", device="cpu", compute_type="int8")
with wave.open(audio) as w:      # WAV 16 kHz mono de transcribir.py; sin PyAV (su API cambió)
    pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
segs, info = modelo.transcribe(pcm, language=idioma, word_timestamps=True, vad_filter=False, beam_size=5,
                               condition_on_previous_text=False)
palabras = []
for s in segs:
    for w in s.words or []:
        t = w.word.strip()
        if t:
            palabras.append({"palabra": t, "start": round(w.start, 3), "end": round(w.end, 3), "prob": round(w.probability, 3)})
            print(f"  {w.start:6.2f} {t}", flush=True)
json.dump({"idioma": info.language, "palabras": palabras}, open(salida, "w"), ensure_ascii=False)
