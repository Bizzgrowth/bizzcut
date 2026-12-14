#!/usr/bin/env python3
"""Importa un video al proyecto: lo mide, lo pasa a SDR si viene en HDR (HLG/PQ de iPhone), crea el proxy para la vista
previa (H.264 4.0, BT.709, GOP corto para buscar rápido) y la forma de onda. Todo por CPU.
Después (salvo {"cadena": false}) encadena transcribir → analizar → agrupar.

    python importar.py <proyecto> '{"archivo": "/ruta/video.mov", "id": "bruto"}'
"""
import json, os, re, subprocess, sys
import numpy as np
from proyecto import args, carpeta, cargar, op, nota

TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
           "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.03:saturation=1.06")
X264 = ["-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]


def medir(ruta):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                            "stream=codec_type,width,height,r_frame_rate,color_transfer:stream_side_data=rotation:format=duration",
                                            "-of", "json", ruta]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    rot = next((abs(int(sd.get("rotation", 0))) for sd in v.get("side_data_list", []) if "rotation" in sd), 0)
    w, h = (v["height"], v["width"]) if rot in (90, 270) else (v["width"], v["height"])
    n, d = v["r_frame_rate"].split("/")
    return {"w": w, "h": h, "fps": round(int(n) / int(d), 3), "dur": float(j["format"]["duration"]),
            "hdr": v.get("color_transfer") in ("arib-std-b67", "smpte2084"), "trc": v.get("color_transfer"),
            "audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def correr(cmd, que):
    print(f"… {que}", flush=True)
    subprocess.run(cmd, check=True)


def ondas(ruta, salida, fps=100):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.abs(np.frombuffer(pcm, np.int16).astype(np.float32)) / 32768
    n = len(a) // (8000 // fps)
    picos = a[: n * (8000 // fps)].reshape(n, -1).max(axis=1) if n else np.zeros(0)
    picos = np.sqrt(picos / max(1e-6, np.percentile(picos, 99.5) if n else 1)).clip(0, 1)    # raíz: se ven también las partes bajas
    json.dump({"fps": fps, "picos": [round(float(v), 3) for v in picos]}, open(salida, "w"))


def main():
    nombre, a = args()
    archivo = os.path.abspath(a["archivo"])
    if not os.path.exists(archivo):
        raise SystemExit(f"✗ no existe {archivo}")
    p = cargar(nombre)
    base = re.sub(r"[^a-z0-9]+", "_", os.path.splitext(os.path.basename(archivo))[0].lower()).strip("_") or "medio"
    mid = a.get("id") or base
    while mid in p.get("medios", {}) and p["medios"][mid]["archivo"] != archivo:
        mid += "_2"
    dirm = os.path.join(carpeta(nombre), "medios")
    os.makedirs(dirm, exist_ok=True)
    info = medir(archivo)
    nota(nombre, f"importando {os.path.basename(archivo)}: {info['w']}x{info['h']} · {info['dur']:.1f} s{' · HDR (' + info['trc'] + ') → SDR' if info['hdr'] else ''}")

    uso = archivo                                      # el que usa la exportación a resolución completa
    if info["hdr"] or a.get("uso"):
        uso = a.get("uso") or os.path.join(dirm, f"{mid}.sdr.mp4")
        if not os.path.exists(uso):
            pre = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020," if info["trc"] == "arib-std-b67" else "zscale=tin=smpte2084:min=bt2020nc:pin=bt2020,"
            correr(["ffmpeg", "-v", "error", "-stats", "-y", "-i", archivo, "-vf", pre + TONEMAP, *X264, "-crf", "15", "-preset", "medium",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", uso], "pasando HDR → SDR a resolución completa (CPU)")
    proxy = os.path.join(dirm, f"{mid}.proxy.mp4")
    if not os.path.exists(proxy) or a.get("rehacer"):
        lado = "scale=-2:960" if info["h"] >= info["w"] else "scale=960:-2"
        correr(["ffmpeg", "-v", "error", "-stats", "-y", "-i", uso, "-vf", f"{lado}:flags=bicubic,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                *X264, "-crf", "23", "-preset", "veryfast", "-g", "10", "-keyint_min", "10", "-sc_threshold", "0", "-bf", "0",
                "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", proxy], "creando proxy de vista previa")
    print("… forma de onda", flush=True)
    ondas(uso, os.path.join(dirm, f"{mid}.ondas.json"))

    m = dict(p.get("medios", {}).get(mid, {}))
    m.update({"archivo": archivo, "uso": uso, "proxy": f"medios/{mid}.proxy.mp4", "ondas": f"medios/{mid}.ondas.json",
              "dur": round(info["dur"], 3), "w": info["w"], "h": info["h"], "fps": info["fps"], "hdr": info["hdr"]})
    m.setdefault("palabras", [])
    ops = [{"op": "fijar", "args": {"campo": f"medios.{mid}", "valor": m}}]
    if not any(t["medio"] == mid for t in p.get("tramos", [])):           # entra entero; los cortes los propone analizar
        ops.append({"op": "agregar", "args": {"tipo": "tramos", "obj": {"medio": mid, "in": 0, "out": round(info["dur"] - 1 / 30, 3),
                                                                     "escala": [[0, 1, ""]], "foco": [0.5, 0.42], "transicion": None}}})
    op(nombre, "lote", {"ops": ops}, f"importó {os.path.basename(archivo)} como «{mid}»")
    print(f"✓ medio «{mid}» listo (proxy {proxy})", flush=True)

    if a.get("cadena", True):
        aqui = os.path.dirname(os.path.abspath(__file__))
        for paso in ("transcribir", "analizar", "agrupar"):
            r = subprocess.run([sys.executable, "-u", os.path.join(aqui, f"{paso}.py"), nombre, json.dumps({"medio": mid})])
            if r.returncode:
                raise SystemExit(f"✗ falló {paso}")


if __name__ == "__main__":
    main()
