#!/usr/bin/env python3
"""Video final del tutorial de Bizzgrowth Constructora (voz de Dayanne intacta y continua).

    python3 video/mezclar.py            # tiempos → escenas → render de lo que cambió → unión → mezcla → mp4 + hoja 1 fps

1. tiempos.py: palabras del texto con los tiempos de voz/voz.json (+0,5 s de aire) y ventanas de escena
2. escenas/*.py → HTML; render solo de las que cambiaron (hash), una a una bajo rend.lock, --workers 1 --audio
3. unión sin recodificar; voz continua (adelay 0,5 s, cola 1 s) + efectos de interfaz a -12 dB
4. -14 LUFS en dos pasadas (volume medido + alimiter=limit=0.84), AAC 192k 48 kHz
5. salida/constructora_tutorial.mp4 y salida/tutorial_hoja_1fps.jpg"""
import hashlib, json, os, re, subprocess as sp, sys

V = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(V)
P = os.path.dirname(T)
ESC = os.path.join(V, "salida", "esc")
RENDER = "/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js"
LOCK = "/tmp/bizzcut-rend.lock"
VOZ = os.path.join(T, "voz", "voz.mp3")
LEAD = 0.5


def log(*a):
    print(*a, flush=True)


def dur(p):
    return float(sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True, check=True).stdout)


def lufs(p):
    r = sp.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    s = r.stderr[r.stderr.rindex("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))


def huella(n):
    """Hash de la escena: su HTML, su JS y las imágenes que usa (tamaño y fecha), para re-renderizar si algo cambió."""
    html = open(os.path.join(V, n + ".html"), "rb").read()
    hs = hashlib.sha1(html)
    js = os.path.join(V, "escenas", n + ".js")
    if os.path.exists(js):
        hs.update(open(js, "rb").read())
    for ref in sorted(set(re.findall(rb'src="([^"]+)"', html + (open(js, "rb").read() if os.path.exists(js) else b"")))):
        f = os.path.join(V, ref.decode())
        if os.path.isfile(f):
            st = os.stat(f); hs.update(f"{ref.decode()}{st.st_size}{st.st_mtime_ns}".encode())
    return hs.hexdigest()


def main():
    sp.run([sys.executable, os.path.join(V, "tiempos.py")], check=True, stdout=sp.DEVNULL)
    esc = json.load(open(os.path.join(V, "escenas.json")))
    orden = list(esc)
    for n in orden:
        sp.run([sys.executable, os.path.join(V, "escenas", n + ".py")], cwd=V, check=True, stdout=sp.DEVNULL)
    os.makedirs(ESC, exist_ok=True)
    solo = sys.argv[1:] or None
    for n in orden:
        h = huella(n)
        hp, mp4 = os.path.join(ESC, n + ".hash"), os.path.join(ESC, n + ".mp4")
        if os.path.exists(mp4) and os.path.exists(hp) and open(hp).read().strip() == h:
            continue
        log(f"  render {n} …")
        with open(os.path.join(ESC, n + ".log"), "w") as lg:
            r = sp.run(["flock", LOCK, "nice", "-n", "15", "ionice", "-c3", "node", RENDER, ".", n + ".html",
                        os.path.join("salida", "esc", n + ".mp4"), "--workers", "1", "--audio"], cwd=V, stdout=lg, stderr=sp.STDOUT)
        if r.returncode:
            sys.exit(f"FALLO el render de {n} (ver {lg.name})")
        open(hp, "w").write(h)
    durs = [dur(os.path.join(ESC, n + ".mp4")) for n in orden]
    offs = [sum(durs[:k]) for k in range(len(orden))]
    total = sum(durs)
    for n, o, d in zip(orden, offs, durs):
        a, b = esc[n]
        if abs(o - a) > 0.02 or abs(d - (b - a)) > 0.04:
            log(f"  aviso: {n} empieza en {o:.3f} (esperado {a:.3f}) y dura {d:.3f} (esperado {b - a:.3f})")
    open(os.path.join(ESC, "concat.txt"), "w").write("".join(f"file '{n}.mp4'\n" for n in orden))
    mudo = os.path.join(V, "salida", "maestro_mudo.mp4")
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(ESC, "concat.txt"), "-c", "copy", mudo], check=True)
    # voz intacta (sin filtros), 0,5 s de aire delante; efectos de interfaz de cada escena en su sitio, a -12 dB
    ins = ["-i", VOZ]
    filt = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(LEAD * 1000)}:all=1,apad,atrim=0:{total:.4f}[voz]"]
    k_ = 0
    for k, n in enumerate(orden):
        w = os.path.join(ESC, n + "_sfx.wav")
        if not os.path.exists(w):
            continue
        k_ += 1
        ins += ["-i", w]
        filt.append(f"[{k_}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{durs[k]:.4f},adelay={int(round(offs[k] * 1000))}:all=1[s{k_}]")
    if k_:
        filt.append("".join(f"[s{i}]" for i in range(1, k_ + 1)) + f"amix=inputs={k_}:normalize=0:dropout_transition=0,volume=-12dB[fx]")
        filt.append(f"[voz][fx]amix=inputs=2:normalize=0,atrim=0:{total:.4f}[pre]")
    else:
        filt.append("[voz]anull[pre]")
    os.makedirs(os.path.join(V, "salida", "mezcla"), exist_ok=True)
    pre = os.path.join(V, "salida", "mezcla", "pre.wav")
    fin = os.path.join(V, "salida", "mezcla", "final.wav")
    sp.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(filt), "-map", "[pre]", "-c:a", "pcm_s24le", pre], check=True)
    i1, _ = lufs(pre)
    gan = -14.0 - i1
    for _ in range(4):   # el limitador baja un poco el promedio: se corrige la ganancia hasta quedar en -14 ± 0,1
        sp.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", f"volume={gan:.2f}dB,alimiter=limit=0.84:attack=1:release=40:level=false,aresample=48000",
                "-c:a", "pcm_s24le", fin], check=True)
        i2, pk = lufs(fin)
        if abs(i2 + 14.0) <= 0.1:
            break
        gan += -14.0 - i2
    out = os.path.join(P, "salida", "constructora_tutorial.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-ar", "48000", "-t", f"{total:.4f}", "-movflags", "+faststart", out], check=True)
    i3, pk3 = lufs(out)
    # hoja de contacto, un cuadro por segundo con su tiempo
    n_f = int(total) + 1
    filas = (n_f + 11) // 12
    vf = ("fps=1,scale=320:-1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
          "text='%{eif\\:t\\:d}s':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=4,"
          f"tile=12x{filas}:padding=3:color=white")
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", vf, "-frames:v", "1", "-q:v", "4", os.path.join(P, "salida", "tutorial_hoja_1fps.jpg")], check=True)
    log(f"listo: {out} · {total:.2f} s · voz {i1:.1f} → {i2:.1f} LUFS (pico {pk:.1f} dBFS) · mp4 {i3:.1f} LUFS")
    json.dump({"orden": orden, "offs": offs, "durs": durs, "total": total, "lufs": i3}, open(os.path.join(V, "salida", "montaje.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
