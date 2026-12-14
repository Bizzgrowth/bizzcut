#!/usr/bin/env python3
"""Exporta la edición a MP4 final, todo por CPU salvo la capa de subtítulos (render.js por Vulkan, como el resto del kit):
1. subtítulos: la MISMA web/subtitulos.js de la vista previa → página → render.js --alfa → MOV con alfa;
2. montaje en MLT (kit/editor/mlt.py): tramos con su zoom y foco, capa de subtítulos, flashes, efectos de sonido;
3. máster de audio: voz limpia + música debajo, −15 LUFS / −1,5 dBTP en dos pasadas.
Salida: proyectos/<p>/salida/<p>_v<versión>.mp4 (H.264 High 4.0, BT.709, verificado).

    python exportar.py <proyecto> '{}'
"""
import json, os, subprocess
from proyecto import ESTUDIO, KIT, args, carpeta, cargar, duracion, grupos, nota, ruta_medio, tramos
from mlt import Edicion

F = 1 / 30
VOZ = "highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2"


def capa_subtitulos(nombre, p, gs, dur, salida):
    campos = ("id", "antes", "clave", "despues", "x", "y_clave", "alin", "tam_clave", "pildora", "halo", "v0", "v1")
    datos = [{k: g.get(k) for k in campos} for g in gs]
    W, H = p.get("ancho", 1080), p.get("alto", 1920)
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<style>html,body{{margin:0;width:{W}px;height:{H}px;background:transparent;overflow:hidden}}</style></head><body>
<div id="raiz" data-composition-id="subs" data-duration="{dur:.3f}" data-width="{W}" data-height="{H}" style="position:relative;width:{W}px;height:{H}px"></div>
<script src="../subtitulos.js"></script>
<script>
const G = {json.dumps(datos, ensure_ascii=False)};
document.fonts.load('800 100px Montserrat').then(() => document.fonts.load('600 50px Montserrat')).then(() => {{
  const s = Subtitulos.montar(document.getElementById('raiz'), G, {{ W: {W} }});
  window.__timelines = window.__timelines || {{}};
  window.__timelines.subs = {{ seek: t => s.en(t), duration: () => {dur:.3f} }};
}});
</script></body></html>"""
    pag = os.path.join(ESTUDIO, "web", "_capas", f"{nombre}.html")
    os.makedirs(os.path.dirname(pag), exist_ok=True)
    open(pag, "w").write(html)
    print("… subtítulos (render.js --alfa)", flush=True)
    subprocess.run(["node", os.path.join(KIT, "herramientas", "render.js"), os.path.join(ESTUDIO, "web"), f"_capas/{nombre}.html", salida, "--alfa"], check=True)


def main():
    nombre, a = args()
    p = cargar(nombre)
    ts, gs, dur = tramos(p), grupos(p), duracion(p)
    if not ts:
        raise SystemExit("✗ la edición está vacía")
    sal = os.path.join(carpeta(nombre), "salida")
    os.makedirs(sal, exist_ok=True)
    nota(nombre, f"exportando v{p.get('_version', 0)}: {dur:.2f} s, {len(ts)} tramos, {len(gs)} subtítulos")

    subs = os.path.join(sal, "subs.mov")
    if gs:
        capa_subtitulos(nombre, p, gs, round(dur + 0.2, 3), subs)

    e = Edicion(p.get("formato", "vertical"))
    video, capa, flash = e.pista(), e.pista(), e.pista()
    for d in ts:
        e.clip(video, ruta_medio(nombre, p["medios"][d["medio"]]), t=d["e_in"], src=(d["in"], d["in"] + (d["e_out"] - d["e_in"])),
               escala=d.get("escala") or [[0, 1, ""]], foco=tuple(d.get("foco") or (0.5, 0.5)))
    if gs:
        e.clip(capa, subs, t=0, src=(0, dur))
    for d in ts:
        if d.get("transicion") == "flash" and d["k"] > 0:
            e.color(flash, "#ffffffff", d["e_in"], 2 * F)
    for s in p.get("sonidos", []):
        if s["t"] < dur:
            e.sonido(s["nombre"], s["t"], db=s.get("db", 0))
    print("… montaje en MLT (CPU)", flush=True)
    crudo = e.render(os.path.join(sal, "mezcla.mp4"))

    # máster: la voz se limpia sola; la música entra debajo sin pasar por el compresor de la voz
    m = p.get("musica")
    entradas, filtro = ["-i", crudo], f"[0:a]{VOZ}[v]"
    if m and os.path.exists(m["archivo"]):
        desde = m.get("desde", 0)
        entradas += ["-i", m["archivo"]]
        filtro += (f";[1:a]atrim=0:{dur - desde:.3f},asetpts=PTS-STARTPTS,adelay={int(desde * 1000)}:all=1,volume={m.get('db', -15)}dB,"
                   f"afade=t=out:st={max(0, dur - 0.6):.3f}:d=0.6[m];[v][m]amix=inputs=2:normalize=0:duration=first[v2]")
        sal_a = "[v2]"
    else:
        sal_a = "[v]"
    lufs, tp = (p.get("maestro") or {}).get("lufs", -15), (p.get("maestro") or {}).get("tp", -1.5)
    med = subprocess.run(["ffmpeg", "-hide_banner", *entradas, "-filter_complex", filtro + f";{sal_a}loudnorm=I={lufs}:TP={tp}:LRA=7:print_format=json[o]",
                          "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True).stderr
    mm = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
    ln = (f"loudnorm=I={lufs}:TP={tp}:LRA=7:measured_I={mm['input_i']}:measured_TP={mm['input_tp']}:measured_LRA={mm['input_lra']}"
          f":measured_thresh={mm['input_thresh']}:offset={mm['target_offset']}:linear=true")
    final = os.path.join(sal, f"{nombre}_v{p.get('_version', 0)}.mp4")
    print("… máster de audio", flush=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", filtro + f";{sal_a}{ln}[o]", "-map", "0:v", "-map", "[o]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", final], check=True)
    for f in ("mezcla.mp4", "mezcla.mlt", "mezcla.perfil"):
        try:
            os.remove(os.path.join(sal, f))
        except FileNotFoundError:
            pass
    nota(nombre, f"exportado → {final}")
    print(f"✓ {final}", flush=True)


if __name__ == "__main__":
    main()
