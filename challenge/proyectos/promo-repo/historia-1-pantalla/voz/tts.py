# Genera cada línea del guion con edge-tts (es-MX-JorgeNeural, -4 %) y guarda los límites de palabra exactos.
import asyncio, json, edge_tts
lineas = [l.rstrip("\n").split("|", 1) for l in open("guion.txt", encoding="utf-8")]
async def una(i, txt):
    c = edge_tts.Communicate(txt, "es-MX-JorgeNeural", rate="-4%", boundary="WordBoundary")
    audio = bytearray(); wb = []
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary": wb.append({"t": ch["text"], "s": ch["offset"] / 1e7, "d": ch["duration"] / 1e7})
    open(f"lineas/{i:02d}.mp3", "wb").write(audio)
    return wb
async def main():
    out = {}
    for i, (g, txt) in enumerate(lineas, 1):
        out[i] = await una(i, txt)
    json.dump(out, open("limites_edge.json", "w"), ensure_ascii=False, indent=0)
asyncio.run(main())
