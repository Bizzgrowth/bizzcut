"""Arma el reel desde las TOMAS EN CRUDO, según el montaje.json del proyecto.

Uso (desde la raíz del repo):
    python kit/herramientas/armar.py proyectos/<reel>/montaje.json --solo-corte   # paso 1: solo las tomas cortadas → salida/corte.mp4
    python kit/herramientas/armar.py proyectos/<reel>/montaje.json                # paso final: todo → salida/final.mp4
    python kit/herramientas/armar.py proyectos/<reel>/montaje.json --rapido       # igual, en calidad baja para revisar rápido

montaje.json (rutas relativas a la carpeta del montaje.json; tiempos en segundos):
{
  "tomas": [                                   // la pista principal, en orden: imagen + voz
    {"archivo": "tomas/A001.mov", "desde": 3.2, "hasta": 8.0},
    {"archivo": "tomas/A001.mov", "desde": 12.0, "hasta": 15.5, "zoom": 1.15},       // punch-in fijo
    {"archivo": "tomas/A002.mov", "desde": 0.5, "hasta": 6.0, "entrada": "destello"} // destello blanco en el corte
  ],
  "encima": [                                  // videos que tapan la imagen (la voz sigue): B-roll y escenas de gráficos
    {"video": "tomas/broll_celular.mov", "inicio": 16.0, "desde": 2.0, "dur": 8.0},
    {"video": "salida/escena_bandeja.mp4", "inicio": 24.0}
  ],
  "destellos": [54.0],                         // destellos blancos sueltos (en tiempo del reel)
  "capa": "salida/capa_subs.mov",              // subtítulos con alfa (render.js --alfa)
  "musica": {"archivo": "musica/cama.mp3", "db": -24},   // opcional: se baja sola cuando hay voz
  "audio": {"lufs": -14, "pico": -1.5},
  "salida": "salida/final.mp4"
}
"inicio" de "encima", "destellos" y los tiempos de los subtítulos son del REEL (después de cortar), no de las tomas.

CORTAR POR FRASES (con muchas tomas, después de inventario.py):
  "inventario": "inventario/frases.json",
  "tomas": [
    {"frases": ["A003#2", "A003#3"]},            // frases de una misma toma, en el orden que se quieran
    {"frases": "A005#1-A005#4", "zoom": 1.15},     // rango
    {"frases": ["A007#2"], "entrada": "destello"}
  ]
  Cada frase se corta pegada a la voz: el borde se ajusta con la energía del audio (no corta finales de palabra) y las
  pausas internas de más de "pausa_max" (0,40 s por defecto) se quitan. Entre frases queda un respiro natural (~0,2 s).
  Ajustes opcionales en la raíz o en cada toma: "pausa_max", "aire_antes" (0,06), "aire_despues" (0,14).
  Deja salida/corte_mapa.txt: qué frase cae en qué segundo del reel.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

import numpy as np

W, H, FPS = 1080, 1920, 30
LLENAR = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}"
H264 = ["-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart"]


def tiene_audio(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


def duracion(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return float(r.stdout.strip())


def rms_10ms(archivo, cache={}):
    if archivo not in cache:
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", archivo, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                           capture_output=True)
        x = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768
        n = len(x) // 160
        e = np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) if n else np.zeros(1)
        cache[archivo] = (e, max(float(np.percentile(e, 15)) * 3.0, 0.006))
    return cache[archivo]


def borde(archivo, t, direccion, limite, maximo):
    """Ajusta el borde de una frase a la voz real. Whisper suele alargar los finales y adelantar los inicios: primero
    recorta hacia adentro (hasta 0,4 s) si ahí no hay voz; si la voz sigue, extiende hacia afuera (hasta 'maximo')."""
    e, umbral = rms_10ms(archivo)
    # umbral bajo: las "s" finales y las respiraciones tienen poca energía y no se pueden comer
    hay_voz = lambda x: 0 <= int(x * 100) < len(e) and e[int(x * 100)] >= umbral * 0.5
    if not hay_voz(t) and not hay_voz(t - 0.01 * direccion):
        for k in range(1, 16 if direccion > 0 else 9):   # hacia adentro, poco: 0,15 s al final, 0,08 s al inicio
            x = t - 0.01 * k * direccion
            if hay_voz(x):
                return x
        return t
    k = 0
    while k * 0.01 < maximo:                         # hacia afuera: la voz sigue más allá de lo que marcó Whisper
        x = t + 0.01 * direccion
        if (direccion < 0 and x <= limite) or (direccion > 0 and x >= limite) or not hay_voz(x):
            break
        t = x
        k += 1
    return t


def expandir_frases(m, base):
    """Convierte las tomas {"frases": [...]} en tomas {"archivo", "desde", "hasta"} cortadas pegadas a la voz."""
    if not any("frases" in tm for tm in m["tomas"]):
        return m["tomas"], []
    if "inventario" not in m:
        sys.exit('montaje.json usa "frases": falta "inventario": "inventario/frases.json"')
    inv = json.loads((base / m["inventario"]).read_text())
    por_id = {f["id"]: f for f in inv["frases"]}
    orden = {f["id"]: k for k, f in enumerate(inv["frases"])}
    tomas = []
    for tm in m["tomas"]:
        if "frases" not in tm:
            tomas.append(tm)
            continue
        ids = tm["frases"]
        if isinstance(ids, str):
            rango = re.match(r"^(.+#\d+)-(.+#\d+)$", ids.strip())
            a, b = (rango.group(1), rango.group(2)) if rango else (ids.strip(), ids.strip())
            if a not in orden or b not in orden:
                sys.exit(f"rango de frases desconocido: {ids}")
            ids = [f["id"] for f in inv["frases"] if orden[a] <= orden[f["id"]] <= orden[b]]
        faltan = [i for i in ids if i not in por_id]
        if faltan:
            sys.exit(f"frases que no están en el inventario: {faltan}")
        pmax = tm.get("pausa_max", m.get("pausa_max", 0.40))
        a_ini = tm.get("aire_antes", m.get("aire_antes", 0.06))
        a_fin = tm.get("aire_despues", m.get("aire_despues", 0.14))
        primera = True
        for fid in ids:
            fr = por_id[fid]
            archivo = inv["tomas"][fr["toma"]]["archivo"]
            todas_pal = [w for f in inv["frases"] if f["toma"] == fr["toma"] for w in f["palabras"]]
            pal = fr["palabras"]
            # tramos de la frase separados por pausas internas largas
            tramos, act = [], [pal[0]]
            for w0, w1 in zip(pal, pal[1:]):
                if w1["d"] - w0["h"] > pmax:
                    tramos.append(act); act = []
                act.append(w1)
            tramos.append(act)
            for tr in tramos:
                k0 = todas_pal.index(tr[0]); k1 = todas_pal.index(tr[-1])
                lim_ini = todas_pal[k0 - 1]["h"] + 0.02 if k0 > 0 else 0.0
                lim_fin = todas_pal[k1 + 1]["d"] - 0.02 if k1 + 1 < len(todas_pal) else inv["tomas"][fr["toma"]]["dur"]
                d = max(lim_ini, borde(archivo, tr[0]["d"], -1, lim_ini, 0.25) - a_ini)
                h = min(lim_fin, borde(archivo, tr[-1]["h"], +1, lim_fin, 0.35) + a_fin)
                pieza = {"archivo": archivo, "desde": round(d, 3), "hasta": round(h, 3), "_frase": fid,
                         "_texto": " ".join(w["p"] for w in tr)}
                for k in ("zoom",):
                    if k in tm:
                        pieza[k] = tm[k]
                if primera and tm.get("entrada"):
                    pieza["entrada"] = tm["entrada"]
                primera = False
                tomas.append(pieza)
    return tomas, []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("montaje")
    ap.add_argument("--solo-corte", action="store_true", help="solo las tomas cortadas (para transcribir y medir tiempos)")
    ap.add_argument("--rapido", action="store_true", help="calidad baja, para revisar")
    a = ap.parse_args()
    mj = pathlib.Path(a.montaje).resolve()
    base = mj.parent
    m = json.loads(mj.read_text())
    ruta = lambda p: str((base / p).resolve())

    m["tomas"], _ = expandir_frases(m, base)
    entradas, filtros, cortes = [], [], []
    mapa = []
    vs, as_ = [], []
    t = 0.0
    for i, tm in enumerate(m["tomas"]):
        dur = tm["hasta"] - tm["desde"]
        if dur <= 0:
            sys.exit(f"toma {i + 1}: 'hasta' debe ser mayor que 'desde'")
        idx = sum(1 for e in entradas if e == "-i")
        entradas += ["-ss", str(tm["desde"]), "-t", f"{dur:.3f}", "-i", ruta(tm["archivo"])]
        z = tm.get("zoom", 1.0)
        zoom = f",scale=trunc(iw*{z}/2)*2:trunc(ih*{z}/2)*2,crop={W}:{H},setsar=1" if z != 1.0 else ""
        filtros.append(f"[{idx}:v]{LLENAR}{zoom},trim=duration={dur:.3f},setpts=PTS-STARTPTS[tv{i}]")
        if tiene_audio(ruta(tm["archivo"])):
            # fundidos de 12 ms en cada borde: sin clics en las uniones
            filtros.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={dur:.3f},asetpts=PTS-STARTPTS,"
                           f"afade=t=in:d=0.012,afade=t=out:st={max(0.0, dur - 0.012):.3f}:d=0.012[ta{i}]")
        else:
            filtros.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={dur:.3f}[ta{i}]")
        vs.append(f"[tv{i}]"); as_.append(f"[ta{i}]")
        if tm.get("entrada") == "destello" and t > 0:
            cortes.append(t)
        origen = tm.get("_frase") or f"{pathlib.Path(tm['archivo']).name} {tm['desde']:.2f}–{tm['hasta']:.2f}"
        mapa.append(f"{t:7.2f}–{t + dur:7.2f}  {origen}  {tm.get('_texto', '')}")
        t += dur
    total = t
    filtros.append(f"{''.join(v + a_ for v, a_ in zip(vs, as_))}concat=n={len(vs)}:v=1:a=1[v0][voz]")
    actual = "[v0]"

    if not a.solo_corte:
        for k, e in enumerate(m.get("encima", [])):
            idx = sum(1 for x in entradas if x == "-i")
            desde = e.get("desde", 0.0)
            dur = e.get("dur") or (duracion(ruta(e["video"])) - desde)
            entradas += ["-ss", str(desde), "-t", f"{dur:.3f}", "-i", ruta(e["video"])]
            fin = e["inicio"] + dur
            filtros.append(f"[{idx}:v]{LLENAR},setpts=PTS-STARTPTS+{e['inicio']}/TB[e{k}]")
            filtros.append(f"{actual}[e{k}]overlay=eof_action=pass:enable='between(t,{e['inicio']},{fin:.3f})'[ve{k}]")
            actual = f"[ve{k}]"
        for k, d in enumerate(sorted(cortes + m.get("destellos", []))):
            t0 = max(0.0, d - 0.08)
            filtros.append(f"color=white:s={W}x{H}:r={FPS}:d=0.24,format=rgba,fade=in:st=0:d=0.08:alpha=1,"
                           f"fade=out:st=0.1:d=0.14:alpha=1,setpts=PTS+{t0:.3f}/TB[f{k}]")
            filtros.append(f"{actual}[f{k}]overlay=eof_action=pass:enable='between(t,{t0:.3f},{t0 + 0.24:.3f})'[vf{k}]")
            actual = f"[vf{k}]"
        if m.get("capa"):
            idx = sum(1 for x in entradas if x == "-i")
            entradas += ["-i", ruta(m["capa"])]
            filtros.append(f"{actual}[{idx}:v]overlay=format=auto:eof_action=pass[vc]")
            actual = "[vc]"

    au = m.get("audio", {})
    voz = "[voz]"
    if m.get("musica") and not a.solo_corte:
        idx = sum(1 for x in entradas if x == "-i")
        entradas += ["-stream_loop", "-1", "-i", ruta(m["musica"]["archivo"])]
        db = m["musica"].get("db", -24)
        filtros.append(f"[voz]asplit[voz1][voz2]")
        filtros.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={total:.3f},volume={db}dB[mus]")
        filtros.append("[mus][voz2]sidechaincompress=threshold=0.04:ratio=5:attack=30:release=400[musb]")
        filtros.append("[voz1][musb]amix=inputs=2:duration=first:normalize=0[mezcla]")
        voz = "[mezcla]"
    filtros.append(f"{voz}loudnorm=I={au.get('lufs', -14)}:TP={au.get('pico', -1.5)}:LRA=11,aresample=48000[a]")
    filtros.append(f"{actual}format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]")

    salida = ruta("salida/corte.mp4" if a.solo_corte else m.get("salida", "salida/final.mp4"))
    pathlib.Path(salida).parent.mkdir(parents=True, exist_ok=True)
    calidad = ["-preset", "ultrafast", "-crf", "26"] if a.rapido else ["-preset", "medium", "-crf", "17"]
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-stats", "-y", *entradas, "-filter_complex", ";\n".join(filtros),
           "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-r", str(FPS), *H264, *calidad, "-c:a", "aac", "-b:a", "192k", salida]
    print(f"{len(m['tomas'])} tomas · {total:.2f} s → {salida}")
    subprocess.run(cmd, check=True)
    print(f"listo: {salida} ({total:.2f} s)")
    (pathlib.Path(salida).parent / "corte_mapa.txt").write_text("\n".join(mapa) + "\n")
    if a.solo_corte:   # lo que se espera oír: transcribir.py lo compara con lo que de verdad quedó
        esperado = [{"t": float(l.split("–")[0]), "texto": tm.get("_texto", "")} for l, tm in zip(mapa, m["tomas"])]
        (pathlib.Path(salida).parent / "corte_esperado.json").write_text(json.dumps(esperado, ensure_ascii=False))
    if a.solo_corte:
        print("Siguiente paso: transcribir este corte (kit/herramientas/transcribir.py). "
              f"La capa de subtítulos debe durar {total:.2f} s (data-duration en capa_subs.html).")


if __name__ == "__main__":
    main()
