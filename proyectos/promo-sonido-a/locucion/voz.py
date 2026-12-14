#!/usr/bin/env python3
"""Versión con voz del promo BizzSound (no toca salida/promo_sonido.mp4 ni salida/audio_final.wav).

Toma una toma de ElevenLabs (mp3 + json con tiempos por carácter), la corta en frases por la energía real y coloca cada
frase en su hueco del video (sin pisar los golpes clave, el drop de 26,0 s ni el remate de 28,5 s). El CTA ("Comenta Sound y te lo enviamos por DM") sale de una toma aparte. Si una frase no cabe,
se comprime con rubberband como mucho un 10 % (sin cambiar el tono). Luego procesa la voz (EQ, de-esser, compresión,
sala corta), agacha la mezcla original debajo de la voz respetando los golpes, masteriza a -14 LUFS / ≤ -1 dBTP y hace
el mux con -c:v copy sobre salida/promo_sonido_mudo.mp4.

Uso:
  python locucion/voz.py armar   <toma.mp3> <toma_cta.mp3> <voz.wav>           # solo la pista de voz colocada (para revisar)
  python locucion/voz.py mezclar <toma.mp3> <toma_cta.mp3> <nombre> <N> [P8=toma_p8.mp3]  # → salida/voz/promo_voz_N_<nombre>.mp4 + .wav
"""
import os, sys, json, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfiltfilt
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from pedalboard import (Pedalboard, HighpassFilter, LowpassFilter, PeakFilter, HighShelfFilter, Compressor, Reverb, Limiter)

AQUI = os.path.dirname(os.path.abspath(__file__)); PROY = os.path.dirname(AQUI)
SAL = f"{PROY}/salida/voz"; SR = 48000; DUR = 30.0; N = int(DUR * SR)
TMP = tempfile.mkdtemp(prefix="voz_", dir=os.environ.get("TMPDIR"))

# (clave, texto con que empieza la frase en la toma, inicio en el reel, fin máximo en el reel)
FRASES = [
    ("P1",  "Claude",       0.30, 2.00),   # gancho, después del golpe 1 (0,10)
    ("P2",  "y editarlo",   2.05, 3.50),   # con el kick de "editarlo" (2,0)
    ("P3",  "Primero",      5.35, 7.95),   # después del ping que Claude escucha (4,5)
    ("P4",  "Después",      8.08, 9.55),   # entra la edición; deja limpios reverse / pitch / reverb / capas (9,5-14)
    ("P6",  "Tú le dices", 14.25, 16.95),  # terminal: tipeo del prompt
    ("P7",  "y lo acomoda", 17.05, 19.00), # línea de tiempo
    ("P8",  "Todo sale",   21.30, 24.90),  # BizzSound + contador (después del golpe 3, 21,0)
]
# El CTA sale de una toma aparte (mismo ajuste de voz, con previous_text para que siga la entonación)
FRASES_CTA = [
    ("P9a", "Comenta",      26.18, 27.40), # CTA, después del golpe del drop (26,0)
    ("P9b", "y te lo env",  26.90, 28.42), # termina antes del remate (28,5)
]
GOLPES = [0.10, 2.00, 4.00, 4.50, 8.00, 13.50, 21.00, 26.00, 28.50]   # aquí la música no se agacha

def carga(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "aresample=resampler=soxr:precision=28", "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "float32").copy()
def env_db(y, w=0.01):
    n = int(w * SR); return 20 * np.log10(np.sqrt(np.convolve(y ** 2, np.ones(n) / n, "same") + 1e-12))
def estira(seg, factor):
    """factor < 1 = más corto. rubberband conserva el tono."""
    if abs(factor - 1) < 0.003: return seg
    a, b = f"{TMP}/in.wav", f"{TMP}/out.wav"; sf.write(a, seg, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", f"rubberband=tempo={1 / factor:.5f}:pitch=1:transients=smooth:formant=preserved",
                    "-ar", str(SR), b], check=True)
    return sf.read(b, dtype="float32")[0]

def trozos(toma, FRASES=FRASES, hasta=None):
    """Corta la toma en frases: del ataque audible al final audible (+ cola de 60 ms), cortes en los silencios reales."""
    al = json.load(open(toma.rsplit(".", 1)[0] + ".json")); txt = "".join(al["caracteres"]); ini, fin = al["inicio"], al["fin"]
    y = carga(toma); db = env_db(y); umbral = db.max() - 40
    pos, desde = [], 0
    for _, clave, *_r in FRASES:
        i = txt.index(clave, desde); pos.append(i); desde = i + 1
    if hasta: pos.append(txt.index(hasta, desde))   # la toma principal sigue con el CTA viejo: se corta antes
    out, prev = [], 0.0
    for n, (k, clave, t0, t1) in enumerate(FRASES):
        i = pos[n]; j = (pos[n + 1] if n + 1 < len(pos) else len(txt)) - 1
        while j > i and not txt[j].isalnum(): j -= 1
        nxt = ini[pos[n + 1]] if n + 1 < len(pos) else len(y) / SR
        a = int(max(prev, ini[i] - 0.15) * SR)
        while a < len(db) and db[a] < umbral: a += 1
        b = int(min(fin[j] + 0.35, nxt - 0.02) * SR)
        while b > a and db[b] < umbral: b -= 1
        a0 = max(int(prev * SR), a - int(0.025 * SR)); b0 = min(len(y), b + int(0.06 * SR))
        seg = y[a0:b0].copy(); f1, f2 = int(0.008 * SR), int(0.04 * SR)
        seg[:f1] *= np.linspace(0, 1, f1); seg[-f2:] *= np.linspace(1, 0, f2) ** 1.5
        out.append(dict(k=k, seg=seg, pre=(a - a0) / SR, dur=(b - a) / SR, t0=t0, t1=t1, toma_ini=a / SR, toma_fin=b / SR, texto=txt[i:j + 1]))
        prev = b0 / SR
    return out

def armar(toma, toma_cta, cambios=None):
    """cambios: {"P8": "otra_toma.mp3"} para sacar una frase de una toma aparte (si en la principal salió mal)."""
    tz = trozos(toma, hasta="Comenta") + trozos(toma_cta, FRASES_CTA)
    for k, p in (cambios or {}).items():
        n = [t["k"] for t in tz].index(k); tz[n] = trozos(p, [f for f in FRASES if f[0] == k])[0]
    voz = np.zeros(N + SR, "float32"); log = []
    gap9 = min(0.15, max(0.04, tz[-1]["toma_ini"] - tz[-2]["toma_fin"]))
    for n, t in enumerate(tz):
        t0, t1, f = t["t0"], t["t1"], 1.0
        if t["k"] == "P9a":            # el CTA va en bloque: si no cabe entero antes del remate, se comprimen las dos partes igual
            total = t["dur"] + gap9 + tz[n + 1]["dur"]
            f = min(1.0, (tz[n + 1]["t1"] - t0) / total); tz[n + 1]["f"] = f
        elif t["k"] == "P9b":
            f = t["f"]; t0 = max(t0, log[-1]["fin"] + gap9 * f)
        if t["k"] != "P9b" and t["k"] != "P9a" and t["dur"] > t1 - t0: f = (t1 - t0) / t["dur"]
        if f < 0.90: raise SystemExit(f"{t['k']} no cabe: {t['dur']:.2f} s en {t1 - t0:.2f} s (haría falta {100 * (1 - f):.0f} %)")
        seg = estira(t["seg"], f)
        i = int(round((t0 - t["pre"] * f) * SR)); voz[i:i + len(seg)] += seg
        log.append(dict(k=t["k"], texto=t["texto"], ini=round(t0, 3), fin=round(t0 + t["dur"] * f, 3), dur=round(t["dur"] * f, 3),
                        hueco=[t["t0"], t1], compresion_pct=round(100 * (1 - f), 1)))
    return voz[:N], log

# ---------- procesado de la voz ----------
def deesser(y, f_lo=5200, umbral_db=-30, ratio=3.0, tope_db=6.0):
    """De-esser de banda partida: comprime solo 5,2 kHz+ cuando la sibilancia sobresale (como mucho tope_db)."""
    sos = butter(4, f_lo, "highpass", fs=SR, output="sos"); hi = sosfiltfilt(sos, y); lo = y - hi
    e = np.sqrt(uniform_filter1d(hi ** 2, int(0.004 * SR)) + 1e-12); edb = 20 * np.log10(e)
    gr = np.clip((umbral_db - edb) * (1 - 1 / ratio), -tope_db, 0); gr = uniform_filter1d(maximum_filter1d(gr * -1, int(0.006 * SR)) * -1, int(0.004 * SR))
    return (lo + hi * 10 ** (gr / 20)).astype("float32"), float(-gr.min())
def procesa_voz(v):
    pre = Pedalboard([HighpassFilter(85), PeakFilter(170, 1.2, 0.8),     # cuerpo / calidez
                      PeakFilter(420, -1.8, 1.1),                         # menos caja
                      PeakFilter(3300, 1.5, 0.9),                         # presencia
                      HighShelfFilter(10500, 1.5)])                       # aire
    v = pre(v[None, :], SR)[0]
    # nivel de trabajo antes del compresor: picos de voz a -6 dBFS
    v = v * (10 ** (-6 / 20) / (np.abs(v).max() + 1e-9))
    v, gr_s = deesser(v, umbral_db=-28)
    comp = Pedalboard([Compressor(threshold_db=-20, ratio=2.5, attack_ms=8, release_ms=110)])
    vc = comp(v[None, :], SR)[0]
    # sala corta y muy sutil (send con filtro), pre-delay 18 ms
    send = Pedalboard([HighpassFilter(350), LowpassFilter(7000),
                       Reverb(room_size=0.22, damping=0.55, wet_level=1.0, dry_level=0.0, width=0.85)])(np.vstack([vc, vc]), SR)
    pd = int(0.018 * SR); send = np.pad(send, ((0, 0), (pd, 0)))[:, :len(vc)]
    st = np.vstack([vc, vc]) + send * 10 ** (-19 / 20)
    return st.T.astype("float32"), gr_s

def actividad(vst):
    """1 donde habla la voz (con look-ahead 50 ms, ataque 40 ms, relajación 280 ms), 0 donde no."""
    m = vst.mean(1); e = np.sqrt(uniform_filter1d(m ** 2, int(0.02 * SR)) + 1e-12); db = 20 * np.log10(e)
    on = (db > db.max() - 32).astype("float32")
    on = maximum_filter1d(on, int(0.30 * SR))                 # puentea micro-pausas dentro de la frase
    la = int(0.05 * SR); on = np.concatenate([on[la:], np.zeros(la, "float32")])  # look-ahead
    g = np.zeros_like(on); a, r = np.exp(-1 / (0.04 * SR)), np.exp(-1 / (0.28 * SR)); s = 0.0
    for i, x in enumerate(on):   # seguidor de envolvente con ataque / relajación distintos
        s = a * s + (1 - a) * x if x > s else r * s + (1 - r) * x; g[i] = s
    return g

def mide(y):
    p = f"{TMP}/med.wav"; sf.write(p, y, SR, subtype="PCM_24")
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    r = r[r.rfind("Summary:"):]
    return dict(I=float(r.split("I:")[1].split()[0]), LRA=float(r.split("LRA:")[1].split()[0]), TP=float(r.split("Peak:")[1].split()[0]))

def mezclar(toma, toma_cta, nombre, num, cambios=None, duck_db=8.0, voz_sobre_lu=float(os.environ.get("VOZ_LU", 7.0))):
    os.makedirs(SAL, exist_ok=True)
    bed, sr = sf.read(f"{PROY}/salida/audio_final.wav", dtype="float32"); assert sr == SR and len(bed) == N, (sr, len(bed))
    voz, log = armar(toma, toma_cta, cambios)
    vst, gr_s = procesa_voz(voz)
    act = actividad(vst)
    # protección de golpes: en [t-0,03, t+0,15] (el ataque) la música no baja más de 1 dB
    lim = np.ones(N, "float32") * duck_db
    for t in GOLPES:
        i, j = int((t - 0.03) * SR), int((t + 0.15) * SR); lim[max(0, i):j] = 1.0
    lim = uniform_filter1d(lim, int(0.03 * SR))
    g_bed = 10 ** (-(act * lim) / 20)
    bed_d = bed * g_bed[:, None]
    # nivel de la voz: su sonoridad (en los tramos con voz) queda voz_sobre_lu por encima de la música agachada
    met = pyln.Meter(SR, block_size=0.4)
    habla = act > 0.6
    Lv = met.integrated_loudness(vst[habla]); Lb = met.integrated_loudness(bed_d[habla])
    gv = 10 ** ((Lb + voz_sobre_lu - Lv) / 20); vst = vst * gv
    mix = bed_d + vst
    # máster: -14 LUFS integrados, pico real ≤ -1 dBTP (limitador + verificación con sobremuestreo x4)
    g = 10 ** ((-14 - pyln.Meter(SR).integrated_loudness(mix)) / 20)
    for _ in range(10):
        out = Pedalboard([Limiter(threshold_db=-2.0, release_ms=80)])((mix * g).T.copy(), SR).T
        tp = 20 * np.log10(np.abs(resample_poly(out, 4, 1, axis=0)).max())
        if tp > -1.2: out = out * 10 ** ((-1.2 - tp) / 20)
        m = mide(out)
        if abs(m["I"] + 14) < 0.06 and m["TP"] <= -1.0: break
        g *= 10 ** ((-14 - m["I"]) / 20)
    wav = f"{SAL}/promo_voz_{num}_{nombre}.wav"; sf.write(wav, out, SR, subtype="PCM_24")
    mp4 = f"{SAL}/promo_voz_{num}_{nombre}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{PROY}/salida/promo_sonido_mudo.mp4", "-i", wav, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", "-shortest", mp4], check=True)
    # pista de voz sola (ya procesada y con el mismo nivel que en la mezcla) para revisar con whisper
    sf.write(f"{SAL}/tomas/voz_colocada_{num}_{nombre}.wav", vst * g, SR, subtype="PCM_24")
    # agachada real en cada tramo y en los golpes
    duck_real = {f"{t:.2f}": round(float(20 * np.log10(g_bed[int(t * SR)])), 1) for t in GOLPES}
    snr = met.integrated_loudness(vst[habla] * g) - met.integrated_loudness(bed_d[habla] * g)
    info = dict(toma=os.path.basename(toma), toma_cta=os.path.basename(toma_cta), cambios={k: os.path.basename(v) for k, v in (cambios or {}).items()}, frases=log, master=m, deesser_max_db=round(gr_s, 1), voz_sobre_musica_LU=round(snr, 1),
                agachada_max_db=round(float(20 * np.log10(g_bed.min())), 1), agachada_en_golpes=duck_real, mp4=mp4, wav=wav)
    json.dump(info, open(f"{SAL}/tomas/mezcla_{num}_{nombre}.json", "w"), ensure_ascii=False, indent=1)
    return info

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "armar":
        v, log = armar(a[1], a[2], dict(x.split("=", 1) for x in a[4:])); sf.write(a[3], v, SR, subtype="PCM_24")
        for l in log: print(l)
    elif a[0] == "mezclar":
        print(json.dumps(mezclar(a[1], a[2], a[3], a[4], dict(x.split("=", 1) for x in a[5:])), ensure_ascii=False, indent=1))
