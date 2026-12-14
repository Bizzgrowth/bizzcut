#!/usr/bin/env python3
"""Tutorial de Bizzgrowth Abogados: escenas → render (solo las que cambiaron, bajo rend.lock) → unión → voz continua
(0,5 s de entrada, 1 s de cola) + efectos de interfaz a −12 dB → −14 LUFS en dos pasadas (volume + alimiter 0,84) →
AAC 192k 48 kHz → salida/abogados_tutorial.mp4, salida/tutorial_hoja_1fps.jpg y tutorial/guion.md.
    python3 armar.py [--solo escena1,escena2]"""
import argparse, hashlib, json, os, re, subprocess as sp, sys

H = os.path.dirname(os.path.abspath(__file__))
TUT = os.path.dirname(H)
V = os.path.join(TUT, "video")
ESC = os.path.join(V, "salida", "esc")
SAL = os.path.join(os.path.dirname(TUT), "salida")
RENDER = "/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js"
LOCK = "/tmp/bizzcut-rend.lock"
sys.path.insert(0, os.path.join(V, "escenas"))
import comun as C  # noqa: E402

PANTALLA = {
    "01_github": ("GitHub: el README y la dirección", "Safari a pantalla completa: se carga github.com/Bizzgrowth/bizzgrowth-abogados directamente en el README; se marca «¿cómo va mi caso?», baja a «Instalación rápida» y «Adáptalo a tu estudio», vuelve al bloque de instalación, selecciona la línea «git clone …» y Cmd+C."),
    "02_clonar": ("Clonar", "Terminal sobre Safari: Cmd+V de la línea copiada, git clone con la salida real → cd + code . → VS Code con el repo."),
    "03_instalar": ("Instalar con Claude Code", "VS Code: se abre la terminal, claude, el pedido de la voz; lee el README y el guion de la demo, el instalador falla por la red de Docker, --subred, carga el estudio de ejemplo y entrega direcciones (las contraseñas quedan en .env, no se muestran)."),
    "04_panel": ("El panel original", "Safari: la entrada del panel (autorrelleno) → Inicio de Vega & Andrade → Expedientes por etapa → Consultas y audiencias → Honorarios por cobrar (capturas reales)."),
    "05_pregunta": ("¿Y si no es de abogados?", "La marca del estudio de ejemplo → Finder con la carpeta de Restrepo Contadores (logo, colores, servicios, equipo) → Vista rápida del logo."),
    "06_marca": ("Marca, nombres y etapas", "Claude Code: el pedido (marca, logo, colores; expedientes → procesos, audiencias → vencimientos), archivos reales que cambia, reconstruye el panel; segundo pedido con las etapas; el tablero real de Procesos con las cuatro etapas y la marca nueva."),
    "07_servicios": ("Servicios, asesoría y horarios", "Panel adaptado: Servicios activos con la Primera asesoría a $120.000 → Asesorías (las citas de hoy de cada contador) → Horario de los contadores."),
    "08_asistente": ("La asistente", "Claude Code: el pedido (documentos según el trámite, nunca opinar, pasar a un contador) → ia-restrepo.mjs → IA › Comportamiento: «Nunca hacer» y cuándo pasar a una persona."),
    "09_prueba": ("La prueba", "Simulador de WhatsApp del proyecto: Carla, clienta registrada, pregunta por su declaración de renta; Clara responde con la etapa «En revisión» y la próxima fecha (jueves 17 de diciembre, 10:00 a. m.)."),
    "10_whatsapp": ("WhatsApp y modelo de IA", "Claude Code: el pedido → WhatsApp y conexiones (QR o API oficial de Meta) → IA › Proveedores y claves (DeepSeek, sin ninguna clave a la vista) → Claude recuerda empezar sobre una base limpia."),
    "11_cierre": ("El resultado", "Restrepo Contadores: inicio, honorarios y pagos, procesos y la entrada con la marca."),
}


def log(*a):
    print(*a, flush=True)


def dur(p):
    return float(sp.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def orden():
    return [n for n, _ in json.load(open(os.path.join(V, "escenas", "cortes.json")))]


def construir(ns):
    for n in ns:
        sp.run([sys.executable, os.path.join(V, "escenas", n + ".py")], cwd=V, check=True, stdout=sp.DEVNULL)


def renderizar(ns):
    os.makedirs(ESC, exist_ok=True)
    for n in ns:
        h = hashlib.sha1(open(os.path.join(V, n + ".html"), "rb").read()).hexdigest()
        hp, mp4 = os.path.join(ESC, n + ".hash"), os.path.join(ESC, n + ".mp4")
        if os.path.exists(mp4) and os.path.exists(hp) and open(hp).read().strip() == h:
            continue
        log(f"  render {n} …")
        with open(os.path.join(ESC, n + ".log"), "w") as lg:
            r = sp.run(["nice", "-n", "15", "ionice", "-c3", "flock", LOCK, "node", RENDER, ".", n + ".html",
                        os.path.join("salida", "esc", n + ".mp4"), "--workers", "1", "--audio"], cwd=V, stdout=lg, stderr=sp.STDOUT)
        if r.returncode:
            sys.exit(f"FALLO el render de {n} (ver video/salida/esc/{n}.log)")
        open(hp, "w").write(h)


def lufs(p):
    r = sp.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = r[r.rindex("Integrated loudness"):]
    return float(re.search(r"I:\s+(-?[\d.]+)", i).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+)", i).group(1))


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def armar(ns):
    cortes = C.cortes()
    durs = [dur(os.path.join(ESC, n + ".mp4")) for n in ns]
    offs = [sum(durs[:k]) for k in range(len(ns))]; total = sum(durs)
    for n, o, d in zip(ns, offs, durs):
        s0, d0 = cortes[n]
        if abs(o - s0) > 0.04 or abs(d - d0) > 0.04:
            log(f"  aviso: {n} empieza en {o:.3f} (esperado {s0:.3f}) y dura {d:.3f} (esperado {d0:.3f})")
    lst = os.path.join(ESC, "concat.txt")
    open(lst, "w").write("".join(f"file '{n}.mp4'\n" for n in ns))
    mudo = os.path.join(V, "salida", "maestro_mudo.mp4")
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", mudo], check=True)
    ins = ["-i", os.path.join(TUT, "voz", "voz.mp3")]
    filt = [f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay={int(C.LEAD * 1000)}:all=1[voz]"]
    for k, n in enumerate(ns):
        ins += ["-i", os.path.join(ESC, n + "_sfx.wav")]
        filt.append(f"[{k + 1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{durs[k]:.4f},adelay={int(round(offs[k] * 1000))}:all=1[s{k}]")
    K = len(ns)
    filt.append("".join(f"[s{i}]" for i in range(K)) + f"amix=inputs={K}:normalize=0:dropout_transition=0,volume=-12dB[fx]")
    filt.append(f"[voz][fx]amix=inputs=2:normalize=0:dropout_transition=0,apad,atrim=0:{total:.4f}[pre]")
    os.makedirs(os.path.join(TUT, "registro", "mezcla"), exist_ok=True)
    pre = os.path.join(TUT, "registro", "mezcla", "pre.wav"); fin = os.path.join(TUT, "registro", "mezcla", "final.wav")
    sp.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(filt), "-map", "[pre]", "-c:a", "pcm_s24le", pre], check=True)
    i1, _ = lufs(pre)
    g = -14.0 - i1
    af = f"volume={g:.2f}dB,alimiter=limit=0.84:attack=1:release=40:level=false,aresample=48000"
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", af, "-c:a", "pcm_s24le", fin], check=True)
    i2, _ = lufs(fin)
    if abs(i2 + 14) > 0.3:     # el limitador bajó algo: una pasada más con la diferencia
        g += -14.0 - i2
        af = f"volume={g:.2f}dB,alimiter=limit=0.84:attack=1:release=40:level=false,aresample=48000"
        sp.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", af, "-c:a", "pcm_s24le", fin], check=True)
    os.makedirs(SAL, exist_ok=True)
    out = os.path.join(SAL, "abogados_tutorial.mp4")
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-ar", "48000", "-t", f"{total:.4f}", "-movflags", "+faststart", out], check=True)
    n_f = int(total) + 1; cols = 10; filas = (n_f + cols - 1) // cols
    vf = ("fps=1,scale=320:-1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
          "text='%{pts\\:gmtime\\:0\\:%M\\\\\\:%S}':x=6:y=6:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=3,"
          f"tile={cols}x{filas}:padding=3:color=white")
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", vf, "-frames:v", "1", "-q:v", "4", os.path.join(SAL, "tutorial_hoja_1fps.jpg")], check=True)
    guion(ns, offs, durs, total)
    return out, total


def guion(ns, offs, durs, total):
    lista = json.load(open(os.path.join(V, "escenas", "cortes.json")))
    texto = open(os.path.join(TUT, "voz", "texto.md")).read().split()
    s = ["# Tutorial · Bizzgrowth Abogados adaptado a Restrepo Contadores — guion narrado\n\n"
         "Voz: Dayanne (`voz/voz.mp3`, texto en `voz/texto.md`). Video: `../salida/abogados_tutorial.mp4` (16:9, 30 fps).\n"
         "La adaptación es real: copia local del repo en `tutorial/marca/` (rama local `restrepo-contadores`, nunca subida), "
         "construida y capturada; la prueba usa el simulador de WhatsApp del proyecto.\n\n"
         "Tiempos del video final; el texto es lo que dice la voz en cada escena.\n"]
    for k, (n, i0) in enumerate(lista):
        i1 = lista[k + 1][1] if k + 1 < len(lista) else len(texto)
        tit, pan = PANTALLA[n]
        s.append(f"\n## {mmss(offs[k])} – {mmss(offs[k] + durs[k])} · {tit}\n\n**Voz:** {' '.join(texto[i0:i1])}\n\n*En pantalla:* {pan}\n")
    s.append(f"\nDuración total: {mmss(total)}.\n")
    open(os.path.join(TUT, "guion.md"), "w").write("".join(s))


def medir(out):
    v = json.loads(sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", out]))["streams"]
    vs = next(s for s in v if s["codec_type"] == "video"); au = next(s for s in v if s["codec_type"] == "audio")
    i, tp = lufs(out)
    log(f"  {vs['width']}x{vs['height']} {vs['r_frame_rate']} {vs['codec_name']} level {vs['level']} "
        f"{vs.get('color_primaries')}/{vs.get('color_transfer')}/{vs.get('color_space')}/{vs.get('color_range')} · "
        f"{au['codec_name']} {int(au.get('bit_rate', 0)) // 1000} kb/s {au['sample_rate']} Hz · {i} LUFS · pico {tp} dBTP · {dur(out):.2f} s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--solo", default=""); ap.add_argument("--sin-mezcla", action="store_true")
    o = ap.parse_args()
    ns = orden()
    sel = [x for x in o.solo.split(",") if x] or ns
    log("1. escenas"); construir(sel)
    log("2. render"); renderizar(sel)
    if not o.sin_mezcla:
        log("3. mezcla"); out, total = armar(ns); medir(out); log(f"listo: {out} ({mmss(total)})")
