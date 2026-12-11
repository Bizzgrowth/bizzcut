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
"""
import argparse
import json
import pathlib
import subprocess
import sys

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

    entradas, filtros, cortes = [], [], []
    vs, as_ = [], []
    t = 0.0
    for i, tm in enumerate(m["tomas"]):
        dur = tm["hasta"] - tm["desde"]
        if dur <= 0:
            sys.exit(f"toma {i + 1}: 'hasta' debe ser mayor que 'desde'")
        idx = sum(1 for e in entradas if e == "-i")
        entradas += ["-ss", str(tm["desde"]), "-t", f"{dur:.3f}", "-i", ruta(tm["archivo"])]
        z = tm.get("zoom", 1.0)
        zoom = f",scale=iw*{z}:ih*{z},crop={W}:{H}" if z != 1.0 else ""
        filtros.append(f"[{idx}:v]{LLENAR}{zoom},trim=duration={dur:.3f},setpts=PTS-STARTPTS[tv{i}]")
        if tiene_audio(ruta(tm["archivo"])):
            filtros.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={dur:.3f},asetpts=PTS-STARTPTS[ta{i}]")
        else:
            filtros.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={dur:.3f}[ta{i}]")
        vs.append(f"[tv{i}]"); as_.append(f"[ta{i}]")
        if tm.get("entrada") == "destello" and t > 0:
            cortes.append(t)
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
    if a.solo_corte:
        print("Siguiente paso: transcribir este corte (kit/herramientas/transcribir.py). "
              f"La capa de subtítulos debe durar {total:.2f} s (data-duration en capa_subs.html).")


if __name__ == "__main__":
    main()
