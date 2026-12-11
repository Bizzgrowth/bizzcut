"""Inventario de TOMAS EN CRUDO: qué dice cada toma, qué frases se repitieron y cuál conviene usar.

Es el primer paso cuando llegan muchas tomas y "nada tiene sentido todavía". Transcribe cada toma una sola vez (queda en
caché: si se agregan tomas, solo transcribe las nuevas). Todo queda en <carpeta>/_inventario/:
    inventario.md   resumen por toma + todas las frases con su id y tiempos + grupos de frases repetidas
    frases.json     las mismas frases, para armar.py ("frases": ["A001#3", "A001#4"])
    tomas.jpg       una miniatura por toma (encuadre: cámara, pantalla, B-roll…)
    cache/          transcripciones por toma (no borrar: ahorra horas)

Uso (desde la raíz del repo, con el entorno activado):
    python kit/herramientas/inventario.py material/2026-12-sesion-clinica
    python kit/herramientas/inventario.py proyectos/<reel>/tomas --modelo medium

Marcas en inventario.md:
    ★  frase recomendada de su grupo (la última toma completa: suele ser la buena)
    ⟲  frase repetida en otra parte (ver su grupo G#)
    ✂  arranque falso: empieza igual que la frase siguiente y se corta
    ·· pausa larga antes de la frase (segundos)
"""
import argparse
import difflib
import io
import json
import pathlib
import re
import subprocess
import sys
import wave

import numpy as np

EXT = {".mov", ".mp4", ".m4v", ".mkv", ".avi", ".mts", ".webm"}
PAUSA_FRASE = 0.55       # un silencio así separa dos frases
MIN_PAL_GRUPO = 4        # frases más cortas no se agrupan (demasiado comunes)


def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate:stream_side_data=rotation",
                        "-of", "json", str(f)], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), {})
    a = any(s.get("codec_type") == "audio" for s in d.get("streams", []))
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        rot = int(sd.get("rotation", 0) or 0)
    w, h = v.get("width", 0), v.get("height", 0)
    if abs(rot) in (90, 270):
        w, h = h, w
    num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    fps = round(float(num) / float(den or 1), 2) if float(den or 1) else 0
    return {"dur": round(float(d.get("format", {}).get("duration", 0)), 2), "w": w, "h": h, "fps": fps, "audio": a}


def audio16k(f):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768


def transcribir(modelo, audio):
    segs, info = modelo.transcribe(audio, language="es", word_timestamps=True, beam_size=5, vad_filter=True,
                                   vad_parameters={"min_silence_duration_ms": 400})
    return [{"p": w.word.strip(), "d": round(w.start, 2), "h": round(w.end, 2)} for s in segs for w in (s.words or [])]


def norm(t):
    t = t.lower()
    t = re.sub(r"[^\wáéíóúñü ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def sanear(palabras):
    """Whisper a veces estira una palabra corta hasta el inicio de la toma o hasta una pausa: se acota a lo razonable."""
    for w in palabras:
        letras = len(re.sub(r"[^\wáéíóúñü]", "", w["p"]))
        maximo = 0.12 + 0.11 * letras
        if w["h"] - w["d"] > maximo + 0.5:
            w["d"] = round(w["h"] - maximo, 2)
    return palabras


def frases_de(palabras, stem):
    palabras = sanear(palabras)
    out, actual = [], []
    for i, w in enumerate(palabras):
        actual.append(w)
        sig = palabras[i + 1] if i + 1 < len(palabras) else None
        # una frase termina en punto / signo de pregunta o en un silencio largo: así se agrupan bien las repetidas
        if sig is None or sig["d"] - w["h"] > PAUSA_FRASE or re.search(r"[.?!…]$", w["p"]):
            out.append(actual)
            actual = []
    frases = []
    for n, f in enumerate(out, 1):
        texto = " ".join(w["p"] for w in f)
        frases.append({"id": f"{stem}#{n}", "d": f[0]["d"], "h": f[-1]["h"], "texto": texto, "palabras": f})
    for i, fr in enumerate(frases):
        fr["pausa_antes"] = round(fr["d"] - frases[i - 1]["h"], 2) if i else round(fr["d"], 2)
    return frases


def agrupar(todas):
    """Frases repetidas (en la misma toma o en otras): mismas palabras en ≥ 70 %."""
    n = len(todas)
    padre = list(range(n))

    def raiz(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i
    toks = [norm(f["texto"]).split() for f in todas]
    for i in range(n):
        if len(toks[i]) < MIN_PAL_GRUPO:
            continue
        for j in range(i + 1, n):
            if len(toks[j]) < MIN_PAL_GRUPO or abs(len(toks[i]) - len(toks[j])) > max(len(toks[i]), len(toks[j])) * 0.6:
                continue
            sm = difflib.SequenceMatcher(None, toks[i], toks[j], autojunk=False)
            # una frase puede ser la versión cortada de la otra: se compara contra la más corta
            iguales = sum(b.size for b in sm.get_matching_blocks())
            if iguales / min(len(toks[i]), len(toks[j])) >= 0.7 and iguales >= MIN_PAL_GRUPO:
                padre[raiz(j)] = raiz(i)
    grupos = {}
    for i in range(n):
        grupos.setdefault(raiz(i), []).append(i)
    k = 0
    for miembros in grupos.values():
        if len(miembros) < 2:
            continue
        k += 1
        largo = max(len(toks[m]) for m in miembros)
        completas = [m for m in miembros if len(toks[m]) >= largo * 0.85]
        mejor = max(completas, key=lambda m: (todas[m]["orden_toma"], todas[m]["d"]))   # la última completa
        for m in miembros:
            todas[m]["grupo"] = f"G{k}"
            todas[m]["recomendada"] = m == mejor
    return k


def arranques_falsos(frases):
    for a, b in zip(frases, frases[1:]):
        ta, tb = norm(a["texto"]).split(), norm(b["texto"]).split()
        if 1 <= len(ta) < len(tb) and tb[:len(ta)] == ta[:len(tb)] and len(ta) <= 6:
            a["arranque_falso"] = True


def miniaturas(tomas, destino):
    from PIL import Image, ImageDraw, ImageFont
    fuentes = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"]
    ruta_f = next((f for f in fuentes if pathlib.Path(f).exists()), None)
    fnt = ImageFont.truetype(ruta_f, 16) if ruta_f else ImageFont.load_default()
    ims = []
    for t in tomas:
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(max(0.0, t["info"]["dur"] * 0.3)), "-i", str(t["archivo"]),
                            "-frames:v", "1", "-vf", "scale=180:320:force_original_aspect_ratio=decrease,pad=180:320:(ow-iw)/2:(oh-ih)/2",
                            "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True)
        if not r.stdout:
            continue
        im = Image.open(io.BytesIO(r.stdout)).convert("RGB")
        d = ImageDraw.Draw(im)
        txt = f"{t['stem']} · {t['info']['dur']:.0f}s"
        b = d.textbbox((4, 4), txt, font=fnt)
        d.rectangle((b[0] - 3, b[1] - 2, b[2] + 3, b[3] + 2), fill=(0, 0, 0))
        d.text((4, 4), txt, fill=(255, 255, 255), font=fnt)
        ims.append(im)
    if not ims:
        return
    cols = min(8, len(ims))
    filas = -(-len(ims) // cols)
    hoja = Image.new("RGB", (cols * 184, filas * 324), (25, 25, 25))
    for k, im in enumerate(ims):
        hoja.paste(im, ((k % cols) * 184 + 2, (k // cols) * 324 + 2))
    hoja.save(destino, quality=85)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("carpeta", help="carpeta con las tomas en crudo")
    ap.add_argument("--salida", help="dónde dejar el inventario (por defecto: <carpeta>/_inventario)")
    ap.add_argument("--modelo", default="large-v3-turbo", help="modelo de Whisper (large-v3-turbo por defecto; medium o small son más rápidos)")
    a = ap.parse_args()
    carpeta = pathlib.Path(a.carpeta).resolve()
    sal = pathlib.Path(a.salida).resolve() if a.salida else carpeta / "_inventario"
    (sal / "cache").mkdir(parents=True, exist_ok=True)
    archivos = sorted(f for f in carpeta.rglob("*") if f.suffix.lower() in EXT and not f.name.startswith(".") and "_inventario" not in f.parts)
    if not archivos:
        sys.exit(f"No hay videos en {carpeta}")
    stems = {}
    modelo = None
    tomas = []
    for k, f in enumerate(archivos):
        stem = f.stem.replace("#", "_")
        if stem in stems:                      # mismo nombre en subcarpetas distintas
            stem = f"{f.parent.name}_{stem}"
        stems[stem] = f
        cache = sal / "cache" / f"{stem}.json"
        firma = {"tam": f.stat().st_size, "mtime": int(f.stat().st_mtime), "modelo": a.modelo}
        datos = json.loads(cache.read_text()) if cache.exists() else None
        if not datos or datos.get("firma") != firma:
            info = probe(f)
            palabras = []
            if info["audio"]:
                if modelo is None:
                    from faster_whisper import WhisperModel
                    print(f"Cargando Whisper {a.modelo} (la primera vez lo descarga)…", file=sys.stderr)
                    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
                print(f"[{k + 1}/{len(archivos)}] transcribiendo {f.name} ({info['dur']:.0f} s)…", file=sys.stderr, flush=True)
                palabras = transcribir(modelo, audio16k(f))
            datos = {"firma": firma, "info": info, "palabras": palabras}
            cache.write_text(json.dumps(datos, ensure_ascii=False))
        else:
            print(f"[{k + 1}/{len(archivos)}] {f.name}: ya estaba en caché", file=sys.stderr)
        tomas.append({"stem": stem, "archivo": f, "info": datos["info"], "palabras": datos["palabras"], "orden": k})

    todas = []
    for t in tomas:
        t["frases"] = frases_de(t["palabras"], t["stem"])
        arranques_falsos(t["frases"])
        for fr in t["frases"]:
            fr["orden_toma"] = t["orden"]
            todas.append(fr)
    ngrupos = agrupar(todas)

    # frases.json (lo que usa armar.py)
    rel = lambda p: str(pathlib.Path(p).resolve())
    (sal / "frases.json").write_text(json.dumps({
        "tomas": {t["stem"]: {"archivo": rel(t["archivo"]), **t["info"]} for t in tomas},
        "frases": [{"id": fr["id"], "toma": fr["id"].split("#")[0], "d": fr["d"], "h": fr["h"], "texto": fr["texto"],
                    "grupo": fr.get("grupo"), "recomendada": fr.get("recomendada", False), "arranque_falso": fr.get("arranque_falso", False),
                    "palabras": fr["palabras"]} for fr in todas]}, ensure_ascii=False, indent=1))

    # inventario.md
    L = [f"# Inventario de tomas · {carpeta.name}", "",
         f"{len(tomas)} tomas · {sum(t['info']['dur'] for t in tomas) / 60:.1f} min de material · {len(todas)} frases · {ngrupos} grupos de frases repetidas", "",
         "Miniaturas: `tomas.jpg`. Ids de frase para `montaje.json`: `\"frases\": [\"A001#3\", \"A001#4\"]`.", "",
         "| Toma | Dur. | Formato | Voz | Empieza con |", "|---|---|---|---|---|"]
    for t in tomas:
        i = t["info"]
        voz = sum(w["h"] - w["d"] for w in t["palabras"])
        ini = " ".join(w["p"] for w in t["palabras"][:10]) or "(sin voz)"
        fmt = f"{i['w']}×{i['h']} {i['fps']:g}fps" + ("" if i["audio"] else " · sin audio")
        L.append(f"| {t['stem']} | {i['dur']:.1f} s | {fmt} | {100 * voz / max(i['dur'], .1):.0f} % | {ini} |")
    for t in tomas:
        L += ["", f"## {t['stem']}  ·  `{t['archivo'].name}`  ·  {t['info']['dur']:.1f} s", ""]
        if not t["frases"]:
            L.append("_(sin voz: B-roll o toma muda)_")
        for fr in t["frases"]:
            marcas = ""
            if fr.get("grupo"):
                marcas += f" {'★' if fr.get('recomendada') else '⟲'}{fr['grupo']}"
            if fr.get("arranque_falso"):
                marcas += " ✂"
            pausa = f" ··{fr['pausa_antes']:.1f}s" if fr["pausa_antes"] >= 1.5 else ""
            L.append(f"- `{fr['id']}` {fr['d']:7.2f}–{fr['h']:7.2f}{pausa}{marcas}  {fr['texto']}")
    if ngrupos:
        L += ["", "## Frases repetidas", "", "★ = recomendada (la última completa). Escúchalas si dudas: a veces la buena es otra.", ""]
        por = {}
        for fr in todas:
            if fr.get("grupo"):
                por.setdefault(fr["grupo"], []).append(fr)
        for g in sorted(por, key=lambda x: int(x[1:])):
            L.append(f"**{g}**")
            for fr in por[g]:
                L.append(f"- {'★' if fr.get('recomendada') else '  '} `{fr['id']}` {fr['texto']}")
            L.append("")
    (sal / "inventario.md").write_text("\n".join(L) + "\n")
    miniaturas(tomas, sal / "tomas.jpg")
    print(f"listo: {sal}/inventario.md · frases.json · tomas.jpg")


if __name__ == "__main__":
    main()
