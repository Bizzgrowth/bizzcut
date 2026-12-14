"""Genera la voz por frase con edge-tts (en-US-AndrewMultilingualNeural) y guarda los tiempos por palabra (WordBoundary).
Uso: python3 voz/tts.py [rate]  → voz/frases/fNN.mp3 + voz/frases/fNN.json"""
import asyncio, json, os, sys
import edge_tts
AQUI = os.path.dirname(os.path.abspath(__file__))
VOZ = "en-US-AndrewMultilingualNeural"
RATE = sys.argv[1] if len(sys.argv) > 1 else "-2%"
lineas = [l.strip() for l in open(os.path.join(AQUI, "..", "guion.txt"), encoding="utf-8") if l.strip()]
# texto que se le da a la voz (si alguna palabra se pronuncia mal, se reescribe aquí; el guion queda igual)
PRON = json.load(open(os.path.join(AQUI, "pron.json"), encoding="utf-8")) if os.path.exists(os.path.join(AQUI, "pron.json")) else {}
os.makedirs(os.path.join(AQUI, "frases"), exist_ok=True)

async def una(k, txt):
    t = PRON.get(str(k), txt)
    c = edge_tts.Communicate(t, VOZ, rate=RATE, boundary="WordBoundary")
    audio, b = bytearray(), []
    async for ch in c.stream():
        if ch["type"] == "audio":
            audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            b.append(dict(w=ch["text"], t0=ch["offset"] / 1e7, t1=(ch["offset"] + ch["duration"]) / 1e7))
    open(os.path.join(AQUI, "frases", f"f{k:02d}.mp3"), "wb").write(audio)
    json.dump(dict(texto=txt, tts=t, palabras=b), open(os.path.join(AQUI, "frases", f"f{k:02d}.json"), "w"), ensure_ascii=False, indent=0)
    print(k, len(b), "palabras", round(b[-1]["t1"], 2) if b else 0, "s")

async def main():
    sel = [int(x) for x in os.environ.get("SOLO", "").split(",") if x]
    for k, l in enumerate(lineas):
        if not sel or k in sel:
            await una(k, l)
asyncio.run(main())
