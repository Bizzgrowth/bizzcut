#!/usr/bin/env python3
"""Muestrario de audición: para que Jonathan elija DE OÍDO y pueda decir "el 3 no".

Cada sonido suena solo, en su casillero de 1 s (el pico cae a los 0,35 s del casillero), al MISMO nivel que tendría
en un video (perfil + ganancia fija del máster). El índice dice segundo → número → sonido → archivo de origen.

  .venv/bin/python muestrario.py banco [tipo ...]            # un WAV por tipo + todo.wav (el banco entero)
  .venv/bin/python muestrario.py candidatos TIPO "glob" ...  # alternativas de la librería, procesadas como TIPO
  .venv/bin/python muestrario.py eventos                     # cada evento del motor con su sonido (o su silencio)
  Agrega --video para un MP4 con el número en pantalla (render.js, nunca HyperFrames con GPU).
Salida: kit/sonido/muestrario/<nombre>.wav · .txt (índice) · .json · [.mp4]
Después: "el pop 3 no" → .venv/bin/python motor_sonido.py vetar pop_3
"""
import glob, json, os, subprocess, sys
import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from motor_sonido import (BANCO, SR, PERFIL, PRESETS, RECETA, GANANCIA_MASTER_DB, masterizar, procesar, unir_video,   # noqa: E402
                          resolver, _tramo_teclado)
SALIDA = os.path.join(AQUI, "muestrario")
CASILLERO, ANCLA = 1.0, 0.35
KIT = os.path.dirname(AQUI)


def armar(items, nombre, video=False):
    """items: [(etiqueta, origen, tipo, señal mono o None = silencio, db extra)] → WAV + índice (+ MP4)."""
    os.makedirs(SALIDA, exist_ok=True)
    dur = len(items) * CASILLERO + 0.6
    st = np.zeros((2, int(dur * SR)), np.float32)
    indice = []
    for i, (etiq, org, tipo, y, db) in enumerate(items):
        t = i * CASILLERO + ANCLA
        indice.append(dict(n=i + 1, segundo=round(t, 2), sonido=etiq, tipo=tipo, origen=org))
        if y is None:
            continue
        pk = int(np.argmax(np.abs(y))) if tipo != "teclado" else int(0.1 * SR)
        g = 10 ** ((PERFIL[tipo]["db"] + db) / 20)
        a = int(t * SR) - pk
        b = min(st.shape[1], a + len(y))
        st[:, max(0, a):b] += (y[max(0, -a):b - a] * g)[np.newaxis, :] * np.cos(np.pi / 4)
    st, _ = masterizar(st)
    wav = os.path.join(SALIDA, f"{nombre}.wav")
    sf.write(wav, st.T, SR, subtype="PCM_24")
    with open(os.path.join(SALIDA, f"{nombre}.txt"), "w") as f:
        f.write(f"Muestrario «{nombre}» · cada sonido en su casillero de {CASILLERO:g} s · ganancia fija del máster ({GANANCIA_MASTER_DB:+.0f} dB)\n")
        f.write("Para descartar uno: kit/sonido/.venv/bin/python kit/sonido/motor_sonido.py vetar <sonido>\n\n")
        f.write("  nº  segundo  sonido            origen\n")
        for r in indice:
            f.write(f"  {r['n']:>2}  {r['segundo']:6.2f} s  {r['sonido']:<17s} {r['origen']}\n")
    json.dump(indice, open(os.path.join(SALIDA, f"{nombre}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"muestrario {nombre}: {len(items)} sonidos · {dur:.1f} s → {wav}")
    if video:
        hacer_video(nombre, indice, dur, wav)
    return wav


def hacer_video(nombre, indice, dur, wav):
    """Tarjetas con el número y el nombre de cada sonido, renderizadas con render.js (GPU por Vulkan, nivel 4.0)."""
    sys.path.insert(0, os.path.join(KIT, "componentes"))
    from componentes import pagina, escena
    fuentes = os.path.join(SALIDA, "fonts")
    if not os.path.exists(fuentes):
        os.symlink(os.path.join(KIT, "recursos", "fonts"), fuentes)
    tarjetas = "".join(
        f'<div class="layer mu" id="m{r["n"]}" style="gap:26px;opacity:0"><div class="kicker">{nombre.upper()} · {r["segundo"]:.2f} s</div>'
        f'<div class="big">{r["n"]}</div><div class="sub">{r["sonido"]}</div>'
        f'<div style="font-size:26px;color:#6b6f76">{r["origen"]}</div></div>' for r in indice)
    js = "Motor.iniciar(\"escena\", (M) => {\n" + "".join(
        f'  M.tl.set("#m{r["n"]}", {{ opacity: 1 }}, {r["segundo"] - ANCLA:.2f}); M.tl.set("#m{r["n"]}", {{ opacity: 0 }}, {r["segundo"] - ANCLA + CASILLERO:.2f});\n'
        for r in indice) + "}, { sonido: false });\n"
    html = os.path.join(SALIDA, f"{nombre}.html")
    open(html, "w").write(pagina("escena", round(dur, 2), escena("s", 0, round(dur, 2), tarjetas, grafica=True), js))
    mudo = os.path.join(SALIDA, f".{nombre}_mudo.mp4")
    subprocess.run(["node", os.path.join(KIT, "herramientas", "render.js"), SALIDA, f"{nombre}.html", mudo, "--workers", "2"], check=True)
    unir_video(mudo, wav, os.path.join(SALIDA, f"{nombre}.mp4"))
    os.remove(mudo); os.remove(html)


def _origen():
    try:
        return json.load(open(os.path.join(BANCO, "ORIGEN.json")))
    except OSError:
        return {}


def del_banco(tipos):
    org = _origen()
    vet = set(json.load(open(os.path.join(BANCO, "VETADOS.json")))) if os.path.exists(os.path.join(BANCO, "VETADOS.json")) else set()
    todos = []
    for tipo in tipos:
        items = []
        for p in sorted(glob.glob(os.path.join(BANCO, f"{tipo}_*.wav")), key=lambda p: int(p.rsplit("_", 1)[1][:-4])):
            n = os.path.basename(p)[:-4]
            y, _ = sf.read(p, dtype="float32")
            items.append((n + (" (vetado)" if n in vet else ""), org.get(n, "?"), tipo, y, 0))
        todos += items
        if items:
            armar(items, tipo)
    return todos


def candidatos(tipo, patrones, video=False):
    from variaciones import variaciones
    items = []
    for pat in patrones:
        for f in sorted(glob.glob(pat)):
            for k, v in enumerate(variaciones(f)):
                items.append((f"{tipo} alt {len(items) + 1}", f"{os.path.basename(f)} · variación {k + 1}", tipo, procesar(tipo, v), 0))
    return armar(items, f"candidatos_{tipo}", video)


def eventos(video=False):
    """Cada evento semántico del motor, en el orden de PRESETS, con el sonido que le toca (o su silencio)."""
    import random
    org, items, rnd = _origen(), [], random.Random(3)
    for ev in PRESETS:
        son, sil, _ = resolver([{"t": 0.0, "tipo": ev, "dur": 0.6}])
        if sil or not son:
            items.append((ev, "silencio por diseño", "clic", None, 0)); continue
        # varios sonidos (doble clic, atajo): se suman en una sola señal respetando su desfase
        partes = []
        for s in son:
            if s["tipo"] == "teclado":
                y = _tramo_teclado(s, rnd)
                partes.append((s["t"] + 0.1, y, PERFIL["teclado"]["db"] + s.get("db", 0), "cama de tecleo"))
                continue
            p = sorted(glob.glob(os.path.join(BANCO, f"{s['tipo']}_*.wav")))[0]
            y, _ = sf.read(p, dtype="float32")
            partes.append((s["t"], y, PERFIL[s["tipo"]]["db"] + s.get("db", 0), os.path.basename(p)[:-4]))
        t0 = min(t - int(np.argmax(np.abs(y))) / SR for t, y, _, _ in partes)
        largo = max(t - t0 + len(y) / SR for t, y, _, _ in partes)
        mezcla = np.zeros(int(largo * SR) + 1, np.float32)
        for t, y, db, _ in partes:
            a = int((t - t0 - int(np.argmax(np.abs(y))) / SR) * SR)
            mezcla[a:a + len(y)] += y * 10 ** (db / 20)
        # se normaliza a "0 dB de perfil" para que armar() no aplique otro nivel encima
        ref = son[0]["tipo"]
        items.append((ev, " + ".join(n for *_, n in partes), ref, mezcla / 10 ** (PERFIL[ref]["db"] / 20), 0))
    return armar(items, "eventos", video)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--video"]; video = "--video" in sys.argv
    if not a or a[0] == "banco":
        tipos = a[1:] or list(RECETA)
        todos = del_banco(tipos)
        if len(a) <= 1:
            armar(todos, "todo", video)
    elif a[0] == "candidatos":
        candidatos(a[1], a[2:], video)
    elif a[0] == "eventos":
        eventos(video)
