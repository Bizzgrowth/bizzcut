# Marcas de tiempo por palabra de voz.mp3 con faster-whisper (mismo formato que voz.json del brief).
import json, sys
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(__import__("numpy").frombuffer(__import__("subprocess").check_output(["ffmpeg","-v","error","-i",sys.argv[1],"-f","s16le","-ac","1","-ar","16000","-"]),"int16").astype("float32")/32768, language="es", word_timestamps=True, vad_filter=False, beam_size=5)
out = [{"s": round(s.start, 3), "e": round(s.end, 3), "t": s.text.strip(),
        "w": [[round(w.start, 3), round(w.end, 3), w.word.strip(), round(w.probability, 3)] for w in s.words]} for s in segs]
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
print(len(out), out[-1]["e"])
