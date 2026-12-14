#!/usr/bin/env python3
"""Voz definitiva (un solo audio continuo, voz/web/audio_arm.mpeg + voz/web/transcripcion_whisper.json):
reparte el audio en escenas por la primera palabra de cada bloque y escribe video/tiempos.json (palabras relativas al
inicio de cada escena), video/voz.json (audio continuo) y video/bloques.json. El audio no se corta, acelera ni estira:
la escena i dura desde el corte i hasta el corte i+1 (cortes en el medio del silencio entre bloques)."""
import json, os, re, subprocess, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUD = f"{R}/voz/web/audio_arm.mpeg"
W = [[a, b, x.strip()] for s in json.load(open(f"{R}/voz/web/transcripcion_whisper.json")) for a, b, x, p in s["w"]]
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
# escena → primeras palabras del bloque (se busca la secuencia en la transcripción, en orden)
BLOQUES = [("01_gancho", "Y si tu inmobiliaria"), ("01b_presenta", "Hoy te voy"), ("01c_que_es", "Este ARM está"),
           ("01d_agenda", "Vamos a construirlo"), ("02_github", "Primero entramos a"), ("03_clonar", "Abrimos la terminal"),
           ("04_instalar", "Después abrimos la"), ("04b_whatsapp", "Ahora conectamos WhatsApp"), ("04c_chat", "Desde ese momento"),
           ("05_adaptar", "Ahora viene lo"), ("06_portal", "Este es el"), ("07_panel", "Y tu equipo"),
           ("08_conectar", "Por último elegimos"), ("08b_resultado", "El resultado"), ("09_cierre", "El repositorio es"),
           ("10_frase", "Porque el futuro")]
COLA = 1.4                      # lámina final tras la última palabra
wn = [norm(w[2]) for w in W]
idx, j = [], 0
for esc, frase in BLOQUES:
    q = [norm(x) for x in frase.split()]
    while wn[j:j + len(q)] != q:
        j += 1
        if j >= len(wn):
            raise SystemExit(f"no encuentro «{frase}»")
    idx.append(j); j += 1
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUD], capture_output=True, text=True).stdout)
fr = lambda t: round(round(t * 30) / 30, 4)          # cortes en fotogramas exactos (30 fps): sin deriva al unir escenas
cortes = [0.0] + [fr((W[i - 1][1] + W[i][0]) / 2) for i in idx[1:]] + [fr(W[-1][1] + COLA)]
tiempos, bloques = {}, []
for n, (esc, _) in enumerate(BLOQUES):
    a, b = cortes[n], cortes[n + 1]
    pal = [[round(w[0] - a, 3), round(w[1] - a, 3), w[2]] for w in W if a <= w[0] < b]
    dur = round(b - a, 4)
    tiempos[esc] = {"fin": round(dur - 0.45, 3), "dur": dur, "pal": pal, "texto": " ".join(p[2] for p in pal)}
    bloques.append({"escena": esc, "inicio": a, "fin": b, "texto": tiempos[esc]["texto"]})
    print(f"{esc:14s} {a:7.2f} → {b:7.2f}  ({dur:5.2f} s)  {tiempos[esc]['texto'][:70]}")
json.dump(tiempos, open(f"{R}/video/tiempos.json", "w"), ensure_ascii=False)
json.dump({"continuo": AUD, "duracion_audio": total}, open(f"{R}/video/voz.json", "w"), indent=1)
json.dump(bloques, open(f"{R}/video/bloques.json", "w"), ensure_ascii=False, indent=1)
