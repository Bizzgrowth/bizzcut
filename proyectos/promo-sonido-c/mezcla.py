#!/usr/bin/env python3
"""Sonido del promo BizzSound · opción C, v4 (app móvil). El banco sigue en banco/BizzPop. 30 s, 120 BPM (1 pulso = 15 fotogramas, 1 compás = 2 s).
Hasta 21 s solo hay efectos, todos sacados del propio banco (banco/BizzPop, por su ID). De 21 a 30 s, un interlude de
funk-rock tocado (bajo, guitarra funk, batería en vivo) armado con las pistas sueltas de un kit de la librería del usuario:
build 21-23, drop 23, relleno 27-28, remate 28,0 con la llamada a la acción y cola hasta 30,0.
Escribe salida/audio_final.wav, datos/datos.js (lo que se dibuja es lo que suena), datos/espec_*.png, datos/cues.json
y salida/mezcla_onda.png. Uso: python proyectos/promo-sonido-c/mezcla.py"""
import os, sys, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(f"{AQUI}/../..")
sys.path.insert(0, f"{RAIZ}/kit/herramientas")
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, spectrogram, butter, sosfilt
from pedalboard import Pedalboard, Reverb, Compressor, Limiter, HighpassFilter, LowpassFilter, PeakFilter, LowShelfFilter, HighShelfFilter
from sonido import cargar, rms50, SR
from PIL import Image

DUR = 30.0; N = int(DUR * SR); TMP = "/tmp/bizzcut-tmp"; os.makedirs(TMP, exist_ok=True)
CAT = json.load(open(f"{AQUI}/banco/catalogo.json")); POR_ID = {s["id"]: s for s in CAT["sonidos"]}
KIT = "/media/dikay/Archivos/Samples & Pressets/Nine.8.Audio.Rock.n.Roll.Empire.MULTiFORMAT/01 Tempo 120 Dbmin/01 "

# ---------- utilidades ----------
def fx(y, *plugins, cola=0.0):
    if cola: y = np.vstack([y, np.zeros((int(cola * SR), 2), "float32")])
    return Pedalboard(list(plugins))(np.ascontiguousarray(y.T), SR).T.astype("float32")
def recorta(y, maxs, fade=0.12):
    if len(y) > maxs * SR:
        y = y[:int(maxs * SR)].copy(); nf = min(int(fade * SR), len(y)); y[-nf:] *= (np.linspace(1, 0, nf) ** 2)[:, None]
    return y
def nivel(y, db=0.0):
    y = y * (10 ** (-18 / 20) / (rms50(y).max() + 1e-9)) * 10 ** (db / 20)
    ni = int(0.002 * SR); y[:ni] *= np.linspace(0, 1, ni)[:, None]
    nf = min(int(0.02 * SR), len(y) // 4); y[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return y.astype("float32")
def bp(i, hp=60, lp=None, db=0.0, maxs=None, fade=0.12, extra=(), cola=0.0):
    """Un sonido del banco BizzPop por su ID, filtrado y nivelado."""
    y = cargar(f"{AQUI}/banco/{POR_ID[i]['archivo']}")
    y = fx(y, HighpassFilter(hp), *([LowpassFilter(lp)] if lp else []), *extra, cola=cola)
    if maxs: y = recorta(y, maxs, fade)
    return nivel(y, db)
def suma(*ys):
    out = np.zeros((max(len(y) for y in ys), 2), "float32")
    for y in ys: out[:len(y)] += y
    return out
def pico(y): return int(np.argmax(rms50(y)))

mix = np.zeros((N + SR * 4, 2), "float32"); CUES = []; USADOS = {}
def pon(t, y, que="", db=0.0, pan=0.0, ancla="inicio", ids=(), bus=None):
    bus = mix if bus is None else bus
    g = 10 ** (db / 20); i = int(round(t * SR))
    if ancla == "pico": i -= pico(y)
    if ancla == "fin": i -= len(y)
    L, R = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    a = max(0, -i); i = max(0, i); seg = y[a:] * g * np.array([L, R], "float32")
    if a: nfi = min(int(0.08 * SR), len(seg)); seg[:nfi] *= np.linspace(0, 1, nfi)[:, None]
    bus[i:i + len(seg)] += seg[:len(bus) - i]
    if que: CUES.append([round(t, 3), que])
    for k in ids: USADOS.setdefault(k, []).append(round(t, 2))
def cinta(y, largo=0.55):
    """Tape stop: la velocidad cae de 1 a 0 en `largo` s (el tono baja con ella), como una cinta que se frena."""
    n = int(largo * SR); r = (1 - np.linspace(0, 1, n)) ** 1.6; pos = np.cumsum(r); pos = pos[pos < len(y) - 1]
    i0 = np.floor(pos).astype(int); f = (pos - i0)[:, None]; out = y[i0] * (1 - f) + y[i0 + 1] * f
    out = fx(out.astype("float32"), LowpassFilter(5000)); nf = int(0.06 * SR); out[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return out.astype("float32")
def varispeed(y, st):
    """Pitch como en cinta: baja el tono y alarga el sonido (lo que se ve en la onda)."""
    from fractions import Fraction
    fr = Fraction(2 ** (-st / 12)).limit_denominator(200)
    return resample_poly(y, fr.numerator, fr.denominator, axis=0).astype("float32")

# ---------- los sonidos (todos del banco) ----------
HERO = "BP-0297"                                                                             # Golpe de corte cálido 01
hero = bp(HERO, hp=45, maxs=2.4, fade=0.9, db=-3)
# cada versión dura 1,35 s como máximo: no se pisan entre sí (una operación cada 1,5 s)
hero_rev = nivel(fx(bp(HERO, hp=60, maxs=1.25, fade=0.7), LowpassFilter(9000))[::-1].copy(), -5)
hero_pitch = nivel(recorta(varispeed(bp(HERO, hp=45, maxs=1.8, fade=0.9), -5), 1.35, 0.45), -3)
hero_eq = nivel(recorta(fx(bp(HERO, hp=45, maxs=2.0, fade=0.9), LowpassFilter(900), LowpassFilter(900), LowShelfFilter(160, 3)), 1.35, 0.45), -3)
capa_w = bp("BP-0139", hp=120, lp=9000, maxs=1.4, db=-6)                                    # whoosh grave
capa_h = recorta(hero.copy(), 1.6, 0.7)
capa_s = bp("BP-0514", hp=300, db=-8, cola=0.4, extra=[Reverb(room_size=0.35, wet_level=0.18, dry_level=0.9)])   # snap
CAPA_T = 0.5                                                                                  # en la capa, el golpe cae a 0,5 s
def capas_suma():
    out = np.zeros((int(2.2 * SR), 2), "float32")
    for y, t, anc in [(capa_w, CAPA_T, "pico"), (capa_h, CAPA_T, "inicio"), (capa_s, CAPA_T, "inicio")]:
        i = int(t * SR) - (pico(y) if anc == "pico" else 0); seg = y[:len(out) - i]; out[i:i + len(seg)] += seg
    return fx(out, Compressor(threshold_db=-16, ratio=2.2, attack_ms=10, release_ms=150))
capas = capas_suma()

# ---------- la partitura de efectos (0-21 s) ----------
T = dict(hero=0.50, escucha=3.5, datos=[4.0, 4.5, 5.0, 5.5], edita=7.0, ops=[7.5, 9.0, 10.5, 12.0], acomoda=13.5,
         tipeo=13.7, enter=14.6, clips=[15.0, 15.75, 16.5, 17.25, 18.0, 18.6], cinta=19.9, revela=20.0,
         build=21.0, drop=23.0, cta=25.0, pop=25.5, relleno=27.0, remate=28.0)
# GANCHO: un reverse cálido que crece hasta el golpe que Claude escucha
rev0 = bp("BP-0010", hp=60, lp=1400, db=-9)                                                 # transición reverse cálida (platillo al revés, sin agudos)
pon(T["hero"], rev0, "reverse cálido hasta el golpe", ancla="fin", ids=["BP-0010"])
pon(T["hero"], hero, "EL GOLPE · Claude lo escucha (BP-0297)", ids=[HERO])
pon(2.2, bp("BP-0206", hp=600, lp=7000, db=-15), "tic · 'escuchando'", pan=0.3, ids=["BP-0206"])
# corte 1 → ESCUCHA: whoosh limpio con su pico en el corte
pon(T["escucha"], bp("BP-0111", hp=200, lp=11000, db=-9), "TRANSICIÓN · whoosh", ancla="pico", ids=["BP-0111"])
for t, (i, db, pan, que) in zip(T["datos"], [("BP-0227", -12, -0.25, "dato · pico"), ("BP-0259", -13, 0.25, "dato · ataque"),
                                            ("BP-0217", -11, -0.2, "dato · tono"), ("BP-0250", -12, 0.2, "dato · duración")]):
    pon(t, bp(i, hp=300, db=db), que, pan=pan, ids=[i])
# corte 2 → EDITA: riser de aire corto que llega al corte + golpe corto
sube = bp("BP-0174", hp=500, lp=9000); sube = sube[max(0, pico(sube) - int(0.75 * SR)):pico(sube) + int(0.02 * SR)].copy()
nfi = int(0.35 * SR); sube[:nfi] *= (np.linspace(0, 1, nfi) ** 2)[:, None]
pon(T["edita"], nivel(sube, -11), "TRANSICIÓN · riser de aire corto", ancla="fin", ids=["BP-0174"])
pon(T["edita"], bp("BP-0293", hp=80, db=-9), "golpe corto en el corte", ids=["BP-0293"])
# EDITA: botón + el golpe procesado
for t, (clic, que, y) in zip(T["ops"], [("BP-0183", "REVERSE", hero_rev), ("BP-0179", "PITCH −5", hero_pitch),
                                       ("BP-0242", "EQ · paso bajo 900 Hz", hero_eq), ("BP-0228", "CAPAS · whoosh + golpe + snap", capas)]):
    pon(t, bp(clic, hp=400, db=-13), "clic · " + que, pan=0.2, ids=[clic])
    pon(t + 0.12, y, que, ids=[HERO])
pon(T["ops"][1] + 0.04, bp("BP-0220", hp=500, db=-17), "perilla", pan=0.35, ids=["BP-0220"])
for i in ("BP-0139", "BP-0514"): USADOS.setdefault(i, []).append(T["ops"][3])
# corte 3 → ACOMODA: swish
pon(T["acomoda"] - 0.04, bp("BP-0095", hp=250, db=-9), "TRANSICIÓN · swish", ancla="pico", ids=["BP-0095"])
# ACOMODA: Claude escribe, Enter, y cada clip cae al fotograma con su sonido
PROMPT = "ponle sonido a los cortes"
tec = bp("BP-0622", hp=300, db=-15); tec2 = bp("BP-0623", hp=300, db=-15)
for j, t in enumerate(np.arange(T["tipeo"], T["tipeo"] + len(PROMPT) / 30 - 0.1, 0.24)):   # ráfagas de tecleo reales, alternadas
    pon(t, (tec, tec2)[j % 2], "tecleo" if j == 0 else "", pan=[-0.15, 0.15][j % 2], ids=[("BP-0622", "BP-0623")[j % 2]])
pon(T["enter"], bp("BP-0338", hp=300, maxs=0.6, db=-12), "Enter · confirmación", ids=["BP-0338"])
rev_clip = bp("BP-0009", hp=60, lp=1300); rev_clip = rev_clip[-int(0.75 * SR):].copy(); rev_clip[:int(0.2 * SR)] *= np.linspace(0, 1, int(0.2 * SR))[:, None] ** 2
riser = bp("BP-0172", hp=150, lp=9000); ipk = pico(riser); riser = riser[max(0, ipk - int(1.3 * SR)):ipk].copy()
riser[:int(0.5 * SR)] *= (np.linspace(0, 1, int(0.5 * SR)) ** 2)[:, None]
CLIPS = [  # (ID, nombre que se ve, sonido, ancla, db, pista)
 ("BP-0251", "Obturador", bp("BP-0251", hp=300, db=-8), "inicio", 0, 0),
 ("BP-0282", "Pop de texto", bp("BP-0282", hp=250, db=-9), "inicio", 0, 1),
 ("BP-0100", "Swish", bp("BP-0100", hp=250, db=-9), "pico", 0, 0),
 ("BP-0009", "Reverse cálido", nivel(rev_clip, -9), "fin", 0, 1),
 ("BP-0315", "Golpe sordo", bp("BP-0315", hp=50, db=-7), "inicio", 0, 0),
 ("BP-0172", "Riser corto", nivel(riser, -10), "inicio", 0, 1),
]
for t, (i, nom, y, anc, db, _) in zip(T["clips"], CLIPS):
    pon(t, y, f"clip · {nom} ({i})", ancla=anc, db=db, ids=[i])
# tape stop: el riser se frena justo cuando la cámara se aleja
cola_riser = bp("BP-0172", hp=150, lp=9000); cola_riser = cola_riser[ipk - int(0.05 * SR):ipk + int(1.5 * SR)].copy()
pon(T["cinta"], nivel(cinta(cola_riser, 0.6), -10), "TRANSICIÓN · tape stop (el riser se frena)", ids=["BP-0172"])

# ---------- la música: interlude de funk-rock con las pistas sueltas del kit (120 BPM) ----------
mus = np.zeros_like(mix)
_st = {}
def pista(n):
    if n not in _st: _st[n] = cargar(KIT + n + ".wav")
    return _st[n]
def trozo(n, a, b, fi=0.004, fo=0.004):
    y = pista(n)[int(a * SR):int(b * SR)].copy(); ni, no = int(fi * SR), int(fo * SR)
    if ni: y[:ni] *= np.linspace(0, 1, ni)[:, None]
    if no: y[-no:] *= np.linspace(1, 0, no)[:, None]
    return y
BANDA = ["Kick", "Snare", "Cymbals", "Tom 1", "Tom 2", "Tom 3 and 4", "Bass", "Funk Guitar", "Dist Guitar 2", "Dist Guitar 3"]
GAN = {"Kick": 0, "Snare": -1, "Cymbals": -3, "Tom 1": -1, "Tom 2": -1, "Tom 3 and 4": -1, "Bass": 0, "Funk Guitar": 1.5, "Dist Guitar 2": -15, "Dist Guitar 3": -16, "HiHats": -2}
def coloca(t, n, a, b, db=0.0, pan=0.0, **kw): pon(t, trozo(n, a, b, **kw), "", db=GAN.get(n, 0) + db, pan=pan, bus=mus)
# BUILD 21-23 (compás 4 del kit, sin bombo ni bajo): guitarra funk y hi-hats con un paso alto que se abre, redoble de toms al final
b0 = T["build"]; build = np.zeros((int(2.0 * SR), 2), "float32")
for n in ["Funk Guitar", "HiHats", "Snare", "Tom 1", "Tom 2", "Tom 3 and 4"]:
    y = trozo(n, 6.0, 8.0) * 10 ** ((GAN[n] + {"Snare": -6, "HiHats": -3}.get(n, 0)) / 20); build[:len(y)] += y
k = np.linspace(0, 1, len(build)); corte = 900 * (1 - k) ** 2 + 30           # paso alto que baja de 930 Hz a 30 Hz
alta = np.zeros_like(build)
for j in range(0, len(build), 2400):                                            # filtro por bloques de 50 ms (rampa suave)
    seg = build[max(0, j - 4800):j + 2400]; sos = butter(2, corte[j], "highpass", fs=SR, output="sos"); alta[j:j + 2400] = sosfilt(sos, seg, axis=0)[-len(build[j:j + 2400]):]
build = alta * (0.35 + 0.65 * k[:, None] ** 1.3)
pon(b0, build.astype("float32"), "MÚSICA · build: guitarra funk + hi-hats que se abren, redoble de toms", bus=mus)
rev_plat = trozo("Cymbals", 8.0, 9.6, fo=0.3)[::-1].copy(); rev_plat = fx(rev_plat, LowpassFilter(3500)); rev_plat[:int(0.8 * SR)] *= np.linspace(0, 1, int(0.8 * SR))[:, None] ** 2
pon(T["drop"], rev_plat, "", ancla="fin", db=-4, bus=mus)
# DROP 23-27 (compases 5 y 6 del kit, la banda completa)
for n in BANDA: coloca(T["drop"], n, 8.0, 12.0, pan={"Dist Guitar 2": -0.35, "Dist Guitar 3": 0.35, "Funk Guitar": 0.12}.get(n, 0.0))
CUES.append([T["drop"], "MÚSICA · drop: bajo, guitarra funk, batería en vivo"])
# bajada de aire al pasar a la llamada a la acción (25,0)
pon(T["cta"], bp("BP-0154", hp=400, lp=8000, maxs=1.6, fade=0.8, db=-14), "TRANSICIÓN · bajada de aire (a la llamada a la acción)", bus=mus, ids=["BP-0154"])
pon(T["pop"], bp("BP-0270", hp=200, db=-8), "POP · el clip de la palabra cae", ids=["BP-0270"])
# RELLENO 27-28: la segunda mitad del último compás del kit (el redoble de toms que vuelve al inicio)
for n in BANDA: coloca(T["relleno"], n, 15.0, 16.0, pan={"Dist Guitar 2": -0.35, "Dist Guitar 3": 0.35, "Funk Guitar": 0.12}.get(n, 0.0))
# REMATE 28,0: el primer golpe del kit (bombo, platillo, bajo y acorde) que queda sonando hasta 30,0
rem = np.zeros((int(2.0 * SR), 2), "float32")
for n, largo in [("Kick", 0.5), ("Snare", 0.25), ("Cymbals", 2.0), ("Bass", 0.5), ("Funk Guitar", 0.25), ("Dist Guitar 2", 0.5), ("Dist Guitar 3", 0.5)]:
    y = trozo(n, 0.0, largo, fo=min(0.3, largo * 0.5)) * 10 ** (GAN[n] / 20); rem[:len(y)] += y
rem = fx(rem, Reverb(room_size=0.78, damping=0.45, wet_level=0.3, dry_level=0.9, width=1.0), cola=0.2)[:int(2.0 * SR)]
nf = int(1.3 * SR); rem[-nf:] *= (np.linspace(1, 0, nf) ** 2)[:, None]
pon(T["remate"], rem, "MÚSICA · remate: golpe final de la banda con cola hasta 30,0", bus=mus)
pon(T["remate"], bp(HERO, hp=45, maxs=1.8, fade=1.0, db=-10), "", bus=mus, ids=[HERO])      # el golpe del inicio, por debajo: cierra el círculo
# la banda va unida (pegamento) y se mezcla
mus = fx(mus, HighpassFilter(32), Compressor(threshold_db=-18, ratio=2.0, attack_ms=20, release_ms=120))
# buses: los efectos y la banda se limitan por separado (la batería en vivo y los clics tienen picos muy altos) y la banda
# queda ~3 LU por encima de los efectos, para que el interlude empuje sin tapar lo de antes
def db_pico(y): return 20 * np.log10(np.abs(y).max() + 1e-12)
mix = fx(mix, Limiter(threshold_db=db_pico(mix) - 7, release_ms=50))
mus = fx(mus, Limiter(threshold_db=db_pico(mus) - 6, release_ms=90))
MT = pyln.Meter(SR); l_efx = MT.integrated_loudness(mix[:int(21 * SR)]); l_mus = MT.integrated_loudness(mus[int(21 * SR):N])
mix += mus * 10 ** ((l_efx + 2.5 - l_mus) / 20)
print(f"buses: efectos {l_efx:.1f} LUFS (0-21 s) · banda {l_mus:.1f} -> {l_efx + 2.5:.1f} LUFS (21-30 s)")

# ---------- máster: -14 LUFS, pico real <= -1 dBTP ----------
m = mix[:N].copy(); nf = int(0.25 * SR); m[-nf:] *= np.linspace(1, 0, nf)[:, None] ** 2
m = fx(m, HighpassFilter(28), LowpassFilter(18500), Compressor(threshold_db=-22, ratio=1.6, attack_ms=15, release_ms=160))
def ebu(y):
    sf.write(f"{TMP}/_c_med.wav", y, SR, subtype="PCM_24")
    r = subprocess.run(["ffmpeg", "-nostats", "-i", f"{TMP}/_c_med.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    r = r[r.rfind("Summary:"):]; return float(r.split("I:")[1].split()[0]), float(r.split("Peak:")[1].split()[0])
g = 10 ** ((-14 - pyln.Meter(SR).integrated_loudness(m)) / 20)
for _ in range(10):
    pre = m * g; out = fx(pre, Limiter(threshold_db=-2.5, release_ms=80))
    tp = 20 * np.log10(np.abs(resample_poly(out, 4, 1, axis=0)).max())
    if tp > -1.8: out *= 10 ** ((-1.8 - tp) / 20)          # margen para el AAC
    l, tpf = ebu(out)
    if abs(l + 14) < 0.06 and tpf <= -1.6: break
    g *= 10 ** ((-14 - l) / 20)
if l > -14.05:                                                                       # si quedó por encima, se baja (baja también el pico)
    out *= 10 ** ((-14 - l) / 20); l, tpf = ebu(out)
_p = np.abs(pre).max(1); _f = _p[:len(_p)//4800*4800].reshape(-1, 4800).max(1)
_r = np.sqrt((pre.mean(1)[:len(_p)//24000*24000].reshape(-1, 24000) ** 2).mean(1))
print("pico por 0,5 s (dBFS):", " ".join(f"{i*0.5:.1f}:{20*np.log10(_f[i*5:i*5+5].max()+1e-9):.0f}/{20*np.log10(_r[i]+1e-9):.0f}" for i in range(60)))
_o = np.abs(out).max(1); _g = _o[:len(_o)//24000*24000].reshape(-1, 24000).max(1); _q = _p[:len(_p)//24000*24000].reshape(-1, 24000).max(1)
print("reducción del limitador por 0,5 s (dB):", " ".join(f"{i*0.5:.1f}:{20*np.log10(_q[i]/(_g[i]+1e-12)):.1f}" for i in range(60) if _q[i] > 1e-4))
print(f"antes del limitador: pico {20*np.log10(np.abs(pre).max()):.1f} dBFS · reducción máx ≈ {20*np.log10(np.abs(pre).max()/np.abs(out).max()):.1f} dB · {l:.2f} LUFS, {tpf:.2f} dBTP")
os.makedirs(f"{AQUI}/salida", exist_ok=True); sf.write(f"{AQUI}/salida/audio_final.wav", out, SR, subtype="PCM_24")

# ---------- datos para el video ----------
def minmax(y, n, dur=None, ref=None):
    mm = y.mean(1); L = int((dur or len(mm) / SR) * SR); mm = np.pad(mm, (0, max(0, L - len(mm))))[:L]
    mm = mm[:L // n * n].reshape(n, -1); k = ref or (np.abs(mm).max() + 1e-9)
    return [[round(float(a / k), 3), round(float(b / k), 3)] for a, b in zip(mm.min(1), mm.max(1))]
def barras(y, n, dur=None, ref=None):
    mm = np.abs(y).max(1); L = int((dur or len(mm) / SR) * SR); mm = np.pad(mm, (0, max(0, L - len(mm))))[:L]
    e = mm[:L // n * n].reshape(n, -1).max(1); return [round(float(v), 3) for v in e / (ref or e.max() + 1e-9)]
def por_fotograma(y, t0, t1):
    r = []
    for f in range(int(round(t0 * 30)), int(round(t1 * 30))):
        s = y[f * SR // 30:(f + 1) * SR // 30]; db = 10 * np.log10((s ** 2).mean() + 1e-12); r.append(round(float(np.clip((db + 48) / 44, 0, 1)), 3))
    return r
# análisis del golpe tal como suena en la mezcla final (ventana de 2,0 s desde el golpe)
VH = 2.6; h = out[int(T["hero"] * SR):int((T["hero"] + VH) * SR)]; hm = h.mean(1)
env = np.sqrt(np.convolve(hm ** 2, np.ones(96) / 96, "same")); ipk = int(env.argmax()); pk = env[ipk]
i10 = int(np.argmax(env > pk * 0.1)); i90 = int(np.argmax(env > pk * 0.9)); fin = np.flatnonzero(env > pk * 10 ** (-40 / 20))[-1]
Sx = np.abs(np.fft.rfft(hm * np.hanning(len(hm)), 1 << 17)); fr = np.fft.rfftfreq(1 << 17, 1 / SR); kk = (fr > 40) & (fr < 4000); f0 = float(fr[kk][Sx[kk].argmax()])
NOT = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]; nn = int(round(69 + 12 * np.log2(f0 / 440)))
i70 = i10 + int(np.argmax(env[i10:] > pk * 0.7))                                 # ataque: del 10 % al primer momento en que llega al 70 %
analisis = dict(pico_db=round(float(20 * np.log10(np.abs(h).max())), 1), ataque_ms=round((i70 - i10) / SR * 1000), dur_s=round((fin - i10) / SR, 2),
                tono_hz=round(f0), nota=f"{NOT[nn % 12]}{nn // 12 - 1}", lufs=round(float(pyln.Meter(SR).integrated_loudness(np.vstack([h, h]))), 1))
print("golpe:", analisis)
def espec(y, nombre, dur, ancho=900, alto=300, corte=None):
    """Espectrograma (40 Hz - 16 kHz, log) en tinta cálida sobre transparente; lo que pasa del corte queda casi borrado."""
    ym = y.mean(1)[:int(dur * SR)]; ym = np.pad(ym, (0, max(0, int(dur * SR) - len(ym))))
    f_, t_, Sp = spectrogram(ym, SR, nperseg=2048, noverlap=2048 - 192, window="hann"); db = 10 * np.log10(Sp + 1e-14)
    db = np.clip((db - REF_DB + 70) / 70, 0, 1); fy = np.geomspace(16000, 40, alto); xi = np.linspace(0, len(t_) - 1, ancho).astype(int); yi = np.searchsorted(f_, fy).clip(0, len(f_) - 1)
    img = db[yi][:, xi]; a = (np.clip(img * 1.35 - 0.1, 0, 1) ** 1.25 * 235)
    rgb = np.zeros((alto, ancho, 3)); rgb[...] = [42, 38, 34]
    Image.fromarray(np.dstack([rgb, a[..., None]]).astype("uint8"), "RGBA").save(f"{AQUI}/datos/{nombre}.png")
REF_DB = 10 * np.log10(spectrogram(hero.mean(1), SR, nperseg=2048, noverlap=2048 - 192)[2].max())
espec(hero, "espec_golpe", VH); espec(hero_eq, "espec_eq", VH)
ref = float(np.abs(hero).max())
VE = 1.4
edit = dict(ventana=VE, original=minmax(hero, 480, VE, ref), reverse=minmax(hero_rev, 480, VE, ref), pitch=minmax(hero_pitch, 480, VE, ref),
            eq=minmax(hero_eq, 480, VE, ref), capas=dict(w=minmax(capa_w[max(0, pico(capa_w) - int(CAPA_T * SR)):], 480, VE, ref), h=minmax(np.pad(capa_h, ((int(CAPA_T * SR), 0), (0, 0))), 480, VE, ref),
            s=minmax(np.pad(capa_s, ((int(CAPA_T * SR), 0), (0, 0))), 480, VE, ref), suma=minmax(capas, 480, VE, float(np.abs(capas).max()) * 0.95)))
# los clips de la línea de tiempo: su forma real y su posición en el reel (en s de la línea de tiempo del reel)
clips = []
for t, (i, nom, y, anc, db, pista_) in zip(T["clips"], CLIPS):
    d = len(y) / SR; a = {"inicio": 0, "pico": pico(y) / SR, "fin": d}[anc]
    clips.append(dict(id=i, n=nom, pista=pista_, t=t, a=round(a, 3), d=round(d, 3), b=barras(y, max(8, int(d * 46)))))
# el banco: conteos reales y una selección de filas con su onda
porcat = CAT["categorias"]; filas = []
for c in porcat:
    xs = [s for s in CAT["sonidos"] if s["categoria"] == c]; filas += [[s["id"], s["nombre"], c, s["duracion_s"], s["onda"]] for s in xs[::max(1, len(xs) // 5)][:5]]
D = dict(T=T, bpm=120, analisis=analisis, hero=dict(id=HERO, nombre=POR_ID[HERO]["nombre"], cat=POR_ID[HERO]["categoria"], mm=minmax(hero, 900, VH)),
         edit=edit, clips=clips, prompt=PROMPT, total=CAT["total"], categorias=porcat, filas=filas,
         pop=dict(id="BP-0270", b=barras(bp("BP-0270", hp=200), 40)),
         meter=dict(L=por_fotograma(out[:, :1], 0, 30), R=por_fotograma(out[:, 1:], 0, 30)), mini=barras(out, 240),
         usados={k: dict(nombre=POR_ID[k]["nombre"], cat=POR_ID[k]["categoria"], t=v) for k, v in sorted(USADOS.items())})
open(f"{AQUI}/datos/datos.js", "w").write("window.D=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";")
json.dump(sorted(CUES), open(f"{AQUI}/datos/cues.json", "w"), ensure_ascii=False, indent=0)
# revisión: onda + espectrograma de la mezcla y medición EBU R128
w = f"{AQUI}/salida/audio_final.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-filter_complex",
  "color=c=white:s=1800x360[bg];[0:a]asplit[a][b];[a]showwavespic=s=1800x360:split_channels=1:colors=0x2a2622|0xc8361d[w];[bg][w]overlay=format=auto:shortest=1[w2];[b]showspectrumpic=s=1800x520:legend=0:scale=log:fscale=log[s];[w2][s]vstack",
  "-frames:v", "1", "-update", "1", f"{AQUI}/salida/mezcla_onda.png"], check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", w, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print(r[r.rfind("Summary:"):])
