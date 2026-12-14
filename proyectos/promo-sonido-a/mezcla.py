#!/usr/bin/env python3
"""Diseño de sonido del promo BizzSound (30 s, 120 BPM: 1 pulso = 15 fotogramas).
Todo sale del banco del usuario; nada sintetizado. Escribe salida/audio_final.wav, datos/datos.js (ondas reales
que dibuja el video), datos/espectro.png y salida/mezcla_onda.png (revisión).
Uso: python proyectos/promo-sonido-a/mezcla.py"""
import os, sys, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(f"{AQUI}/../..")
sys.path.insert(0, f"{RAIZ}/kit/herramientas")
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, spectrogram
from pedalboard import Pedalboard, Reverb, PitchShift, Compressor, Limiter, HighpassFilter, LowpassFilter, HighShelfFilter, PeakFilter, Delay
from sonido import cargar, tomas, rms50, SR
from PIL import Image

DUR = 30.0; N = int(DUR * SR)
S = "/media/dikay/Archivos/Sounds"; CY = "/media/dikay/Archivos/Samples & Pressets/Cymatics x Henry Fong - Artist Pack"
CUI = f"{S}/Boom Library - Casual UI/Designed"; NEO = f"{S}/Boom Library Neon"
F = {
 "sub": f"{CY}/FX/Impacts/Cymatics - Impact (Hook).wav", "cuerpo": f"{CY}/FX/Impacts/Cymatics - Impact (About).wav",
 "cola": f"{CY}/FX/Impacts/Cymatics - Impact (Cave).wav", "brillo": f"{CY}/FX/Impacts/Cymatics - Impact (Instant).wav",
 "ping": f"{CUI}/UIClick_CONFIRM-Imagination_B00M_CUDS.wav", "kick": f"{CY}/Drum One Shots/Kicks/Cymatics - Kick (Future).wav",
 "kick2": f"{CY}/Drum One Shots/Kicks/Cymatics - Kick (Era).wav", "clap": f"{CY}/Drum One Shots/Claps/Cymatics - Clap (Price).wav",
 "snap": f"{CY}/Drum One Shots/Snaps/Cymatics - Snap (Familiar).wav", "hat": f"{CY}/Drum One Shots/Hihats/Cymatics - Hihat (Often).wav",
 "hat2": f"{CY}/Drum One Shots/Hihats/Cymatics - Hihat (Mint).wav", "bajo": f"{CY}/Bass One Shots/Cymatics - Bass One Shot 01 - 132 BPM D.wav",
 "crash": f"{CY}/Drum One Shots/Crashes/Cymatics - Crash (One).wav",
 "sube": f"{CY}/FX/Noise Sweeps/Cymatics - Noise Sweep (Up2).wav", "baja": f"{CY}/FX/Noise Sweeps/Cymatics - Noise Sweep (Down1).wav",
 "tecla1": f"{CY}/Foley/Cymatics - Foley (Typing1).wav", "tecla2": f"{CY}/Foley/Cymatics - Foley (Typing2).wav",
 "w_rush": f"{CUI}/UIMvmt_WHOOSH NEUTRAL-Swiftrush_B00M_CUDS.wav", "w_viento": f"{CUI}/UIMvmt_WHOOSH NEUTRAL-Wind Blow_B00M_CUDS.wav",
 "w_rapido": f"{CUI}/UIMvmt_WHOOSH NEUTRAL -Speedster_B00M_CUDS.wav", "pop": f"{CUI}/UIMvmt_POP UP-Short Appearance_B00M_CUDS.wav",
 "clic": f"{CUI}/UIClick_CLICK-Woody_B00M_CUDS.wav", "encaje": f"{CUI}/UIMisc_MATCH-Align_B00M_CUDS.wav",
 "enter": f"{CUI}/UIClick_CONFIRM-Press Enter_B00M_CUDS.wav", "listo": f"{CUI}/UIClick_CONFIRM-Check_B00M_CUDS.wav",

 "ohat": f"{CY}/Drum One Shots/Open Hats/Cymatics - Open Hat (Air).wav", "tomp": f"{CY}/Drum One Shots/Toms/Cymatics - Tom (Place).wav",
 "tom": f"{CY}/Drum One Shots/Toms/Cymatics - Tom (Tent).wav", "tom2": f"{CY}/Drum One Shots/Toms/Cymatics - Tom (Boom).wav",
 "claves": f"{CY}/Drum One Shots/Percussion/Cymatics - Percussion (Claves).wav", "rim": f"{CY}/Drum One Shots/Rims/Cymatics - Rim (Tok).wav",
 "jam": f"{CY}/Drum One Shots/Percussion/Cymatics - Percussion (Jam).wav", "tomd": f"{CY}/Drum One Shots/Toms/Cymatics - Tom (Desk).wav",
 "snap2": f"{CY}/Drum One Shots/Snaps/Cymatics - Snap (Grip).wav",
 "w_suave": f"{CUI}/UIMvmt_WHOOSH NEUTRAL -Soft Blow_B00M_CUDS.wav", "w_cambio": f"{CUI}/UIMvmt_WHOOSH NEUTRAL -Player Swap_B00M_CUDS.wav",
 "w_swoop": f"{CUI}/UIMvmt_WHOOSH POSITIVE-Swift Swoop_B00M_CUDS.wav",
 "c_clasico": f"{CUI}/UIClick_CLICK-Classic_B00M_CUDS.wav", "c_tacky": f"{CUI}/UIClick_CLICK-Tacky_B00M_CUDS.wav",
 "c_obtur": f"{CUI}/UIClick_CLICK-Shutter Pop_B00M_CUDS.wav", "c_jugue": f"{CUI}/UIClick_CLICK-Playful_B00M_CUDS.wav",
 "p_tuto": f"{CUI}/UIMvmt_POP UP-Tutorial_B00M_CUDS.wav", "p_brillo": f"{CUI}/UIMvmt_POP UP-TwinkleTide_B00M_CUDS.wav", "p_frente": f"{CUI}/UIMvmt_POP UP-Upfront_B00M_CUDS.wav",
 "m_blop": f"{CUI}/UIMisc_MATCH-Bubble Blop_B00M_CUDS.wav", "m_corte": f"{CUI}/UIMisc_MATCH-Cute Cut_B00M_CUDS.wav",
 "m_agua": f"{CUI}/UIMisc_MATCH-Waterworld_B00M_CUDS.wav", "m_tick": f"{CUI}/UIMisc_MATCH-Tiny Tick_B00M_CUDS.wav",
}
_cache = {}
def crudo(k, toma=None):
    if (k, toma) not in _cache:
        y = cargar(F[k]); _cache[(k, toma)] = (tomas(y)[toma] if toma is not None else y).copy()
    return _cache[(k, toma)].copy()
def fx(y, *plugins, cola=0.0):
    if cola: y = np.vstack([y, np.zeros((int(cola * SR), 2), "float32")])
    return Pedalboard(list(plugins))(np.ascontiguousarray(y.T), SR).T.astype("float32")
def recorta(y, maxs, fade=0.12):
    if len(y) > maxs * SR:
        y = y[:int(maxs * SR)].copy(); nf = min(int(fade * SR), len(y)); y[-nf:] *= (np.linspace(1, 0, nf) ** 2)[:, None]
    return y
def nivel(y, db=0.0):
    y = y * (10 ** (-18 / 20) / rms50(y).max()) * 10 ** (db / 20)
    ni = int(0.002 * SR); y[:ni] *= np.linspace(0, 1, ni)[:, None]
    nf = min(int(0.03 * SR), len(y) // 4); y[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return y.astype("float32")
def son(k, toma=None, hp=80, lp=None, maxs=None, db=0.0, st=0, extra=(), cola=0.0, fade=0.12):
    y = crudo(k, toma); ch = [HighpassFilter(hp)] + ([LowpassFilter(lp)] if lp else []) + ([PitchShift(st)] if st else []) + list(extra)
    y = fx(y, *ch, cola=cola)
    if maxs: y = recorta(y, maxs, fade)
    return nivel(y, db)
def suma(*ys):
    out = np.zeros((max(len(y) for y in ys), 2), "float32")
    for y in ys: out[:len(y)] += y
    return out

mix = np.zeros((N + SR * 4, 2), "float32"); CUES = []
def pon(t, y, que="", db=0.0, pan=0.0, ancla="inicio"):
    g = 10 ** (db / 20); i = int(round(t * SR))
    if ancla == "pico": i -= int(np.argmax(rms50(y)))
    L, R = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    a = max(0, -i); i = max(0, i); seg = y[a:] * g * np.array([L, R], "float32")
    mix[i:i + len(seg)] += seg[:len(mix) - i]; CUES.append([round(t, 3), que])

# ---------- los sonidos, ya procesados ----------
ping_largo = son("ping", 0, hp=150, lp=12000, maxs=1.7, fade=0.5, db=-3)                    # el que Claude "escucha"
ping = son("ping", 0, hp=150, lp=12000, maxs=0.9, fade=0.35, db=-4)                         # "antes"
ping_rev = nivel(ping[::-1].copy(), -4)                                                      # reverse
ping_pitch = son("ping", 0, hp=150, lp=12000, maxs=0.9, fade=0.35, db=-3, st=-7)            # pitch -7 st
ping_rvb = recorta(son("ping", 0, hp=350, lp=11000, maxs=0.9, fade=0.35, db=-4, cola=2.0,
    extra=[PeakFilter(900, -3, 1.0), HighShelfFilter(6000, 3), Reverb(room_size=0.88, damping=0.35, wet_level=0.42, dry_level=0.7, width=1.0)]), 2.3, 0.6)
def ping_nota(st, maxs=0.45):
    return son("ping", 0, hp=300, lp=10000, maxs=maxs, fade=0.25, db=-9, st=st, cola=0.5,
               extra=[Delay(0.25, 0.25, 0.22), Reverb(room_size=0.5, wet_level=0.18, dry_level=0.85)])
sub = son("sub", hp=42, lp=220, maxs=1.1, fade=0.6, db=-4)
cuerpo = son("cuerpo", hp=110, lp=6000, maxs=1.3, fade=0.6, db=-3, extra=[PeakFilter(300, -2, 1.0)])
cola = son("cola", hp=450, maxs=1.6, fade=0.9, db=-7, cola=0.8, extra=[Reverb(room_size=0.7, wet_level=0.3, dry_level=0.8)])
brillo = son("brillo", hp=1800, maxs=1.0, fade=0.6, db=-8)
impacto = suma(sub, cuerpo)
capas = fx(suma(impacto, cola, brillo), Compressor(threshold_db=-14, ratio=2.5, attack_ms=12, release_ms=140))
golpe1 = suma(recorta(impacto.copy(), 0.9, 0.5) * 0.7, nivel(ping_largo, -21))
kick = son("kick", hp=40, db=-5); kick2 = son("kick2", hp=40, db=-8)
clap = son("clap", hp=250, db=-7, cola=0.4, extra=[Reverb(room_size=0.3, wet_level=0.14, dry_level=0.9)])
snap = son("snap", hp=300, db=-7); hat = son("hat", hp=3000, db=-13); hat2 = son("hat2", hp=3500, db=-16)
def bajo(st=0): return son("bajo", hp=45, lp=3500, maxs=0.23, fade=0.05, db=-6, st=st)
sube = son("sube", hp=400, db=-8);
cola_rev = nivel(son("cola", hp=350, maxs=1.5, fade=0.8)[::-1].copy(), -9)                   # reverse: crece hacia el golpe
w_rush = son("w_rush", 0, hp=200, db=-6); w_viento = son("w_viento", 1, hp=160, maxs=1.3, db=-7); w_viento2 = son("w_viento", 3, hp=160, maxs=1.3, db=-9)
w_rapido = son("w_rapido", 0, hp=300, db=-7)
def pop(i=0, st=0, db=-9): return son("pop", i % 4, hp=200, st=st, db=db)
def clic(i=2, db=-9): return son("clic", i % 4, hp=400, db=db)
def encaje(i, st): return son("encaje", i % 4, hp=300, st=st, db=-9)
enter = son("enter", 1, hp=200, maxs=0.6, db=-8); listo = son("listo", 1, hp=300, maxs=0.9, db=-6)
tecla = [son("tecla1", hp=300, db=-14), son("tecla2", hp=300, db=-14)]

def succion(k, largo=1.1, lp=1300, db=-9, toma=None):
    """Transición tipo reverse sin agudos: el sonido con su cola de reverb, invertido y con paso bajo; termina en el corte."""
    y = son(k, toma, hp=60, cola=largo + 0.3, extra=[Reverb(room_size=0.8, damping=0.6, wet_level=0.6, dry_level=0.5)])
    y = y[:int(largo * SR)][::-1].copy(); y = fx(y, LowpassFilter(lp), LowpassFilter(lp)); nfi = int(largo * 0.6 * SR); y[:nfi] *= (np.linspace(0, 1, nfi) ** 2)[:, None]
    y[-int(0.012 * SR):] *= np.linspace(1, 0, int(0.012 * SR))[:, None]
    return (y * (10 ** (-18 / 20) / rms50(y).max()) * 10 ** (db / 20)).astype("float32")
def hasta(t, y, que): pon(t - len(y) / SR, y, que)
SUAVE = lambda k, i, db=-9: son(k, i, hp=120, lp=7000, maxs=1.3, db=db)
def var(k, i=0, db=-9, hp=250): return son(k, i % 4, hp=hp, db=db)
# ---------- la partitura (segundos) ----------
B = 0.5
# sin cama de ambiente: el usuario la quitó porque tapa los sonidos reales; el silencio entre golpes es parte del diseño
# GANCHO 0-4
pon(0.10, golpe1, "golpe 1: Claude ya puede oír"); pon(2.00, kick, "y editarlo"); pon(2.00, snap, "")
hasta(1.98, succion("tom2", 0.6, db=-8), "reverse corto"); pon(2.0, var("c_obtur", 1, -8), "")
for i, t in enumerate([2.5, 2.75, 3.0]): pon(t, var(["c_clasico", "c_tacky", "c_obtur"][i], i, -7), "corte", pan=[-0.5, 0, 0.5][i])
pon(3.93, SUAVE("w_suave", 0), "whoosh suave", ancla="pico"); hasta(3.97, succion("tom", 1.1), "transición reverse 1")
# ESCUCHA 4-8
pon(4.00, kick2, "aterriza"); pon(4.00, pop(0), "")
T_HERO = 4.5; pon(T_HERO, ping_largo, "Claude escucha el ping")
for i, t in enumerate([6.25, 6.5, 6.75, 7.0]): pon(t, var(["p_tuto", "m_blop", "p_brillo", "p_frente"][i], i, -9, 200), "dato " + str(i), pan=[-0.3, 0.3, -0.3, 0.3][i])
pon(7.93, SUAVE("w_viento", 1, -10), "whoosh viento", ancla="pico"); hasta(7.97, succion("kick2", 1.0, 1100), "transición reverse 2")
# EDICIÓN 8-14
pon(8.00, kick, "edición"); pon(8.00, snap, "", db=-2)
pon(8.5, ping, "antes"); pon(9.5, var("c_clasico", 1, -11), ""); pon(9.5, ping_rev, "reverse")
pon(10.5, var("c_jugue", 0, -11), ""); pon(10.5, ping_pitch, "pitch -7"); pon(11.5, var("c_tacky", 2, -11), ""); pon(11.5, ping_rvb, "EQ + reverb")
pon(12.5, recorta(impacto.copy(), 0.24, 0.1), "capa impacto", db=-5, pan=-0.4); pon(12.75, recorta(cola.copy(), 0.24, 0.1), "capa cola", db=2)
pon(13.0, recorta(brillo.copy(), 0.24, 0.1), "capa brillo", db=2, pan=0.4); pon(13.5, recorta(capas.copy(), 1.5, 0.7), "capas juntas", db=-1)
hasta(13.48, succion("clap", 0.5, 1600, -9), "reverse corto"); pon(13.93, SUAVE("w_cambio", 0, -8), "whoosh cambio", ancla="pico"); hasta(13.97, succion("cuerpo", 1.0, 1200), "transición reverse 3")
# TERMINAL + LÍNEA DE TIEMPO 14-21
pon(14.0, pop(2), "terminal")
PROMPT = "ponle sonido a este video"; T_TIPEO = 14.2
for i in range(0, len(PROMPT), 3): pon(T_TIPEO + i / 30, tecla[(i // 3) % 2], "", pan=[-0.2, 0.15, 0.25, -0.1][(i // 3) % 4])
pon(15.25, enter, "enter")
PISTAS = [["Kick", "#8f9dff", []], ["Clap", "#ffa3dc", []], ["Hi-hat", "#5bd0ff", []], ["Bajo", "#7c6cf0", []], ["Perc", "#ff8fcf", []], ["FX", "#39b8f0", []]]
for i in range(6): pon(15.5 + i * 0.25, var(["m_tick", "m_corte", "c_clasico", "clic", "m_blop", "encaje"][i], i, -8), "encaja pista " + PISTAS[i][0], pan=-0.4 + i * 0.16)
T0 = 17.0
def clip(p, t, y, db=0.0, pan=0.0, vis=None):
    pon(t, y, PISTAS[p][0], db=db, pan=pan); PISTAS[p][2].append([round(t - T0, 4), y if vis is None else vis])
for k in range(8):
    clip(0, T0 + k * B, kick)
    clip(2, T0 + k * B + 0.25, hat, pan=0.25)
    clip(3, T0 + k * B + 0.25, bajo([0, 0, 0, 3, 0, 0, 5, 3][k]))
for k in range(4): clip(1, T0 + 0.5 + k, clap, pan=-0.15)
for j in range(1, 4): clip(2, T0 + 3.5 + j * 0.125, hat2, pan=0.25) if j != 2 else None
for (t, pan), k in zip([(0.125, -0.4), (0.75, 0.4), (1.375, -0.4), (2.125, 0.4), (2.75, -0.4), (3.375, 0.4)], ["claves", "rim", "jam", "tomd", "snap2", "claves"]): clip(4, T0 + t, son(k, hp=200, db=-15 if k == "snap2" else -9, cola=0.25, extra=[Reverb(room_size=0.25, wet_level=0.12, dry_level=0.9)]), pan=pan)
w_sw = SUAVE("w_swoop", 0, -10); ipk = int(np.argmax(rms50(w_sw))); clip(5, T0 + 2.0 - ipk / SR, w_sw)
sube = fx(sube, LowpassFilter(9000)); sube_c = sube[max(0, int(np.argmax(rms50(sube))) - int(1.5 * SR)):].copy(); nfi = int(0.5 * SR); sube_c[:nfi] *= np.linspace(0, 1, nfi)[:, None] ** 2
clip(5, T0 + 4.0 - 1.5, sube_c, db=-1)
# BANCO 21-26
hasta(20.97, succion("tom2", 1.0, 1200), "transición reverse 4"); pon(20.93, SUAVE("w_suave", 2, -10), "whoosh suave", ancla="pico"); pon(21.0, recorta(impacto.copy(), 0.8, 0.45), "golpe 3: BizzSound", db=-3); pon(21.0, var("p_frente", 1, -7, 200), "")
T_CUENTA = (21.2, 23.0)
for i in range(18): pon(21.2 + i * 0.1, var(["c_clasico", "m_tick", "c_tacky"][i % 3], i, -17 + i * 0.4, 300), "", pan=-0.5 + i / 17)
pon(23.0, listo, "contador llega");
for i in range(9): pon(23.25 + i * 0.25, var(["pop", "m_blop", "p_tuto", "c_jugue", "m_corte", "m_agua", "p_brillo", "c_clasico", "p_frente"][i], i, -10, 200), "categoría " + str(i), pan=[-0.35, 0.35][i % 2])
sube_d = sube[max(0, int(np.argmax(rms50(sube))) - int(2.2 * SR)):].copy(); nfi = int(0.8 * SR); sube_d[:nfi] *= np.linspace(0, 1, nfi)[:, None] ** 2
pon(26.0, fx(sube_d, LowpassFilter(8000)), "riser de aire", db=-3, ancla="pico"); hasta(25.98, succion("cuerpo", 1.7, 1400, -7), "transición reverse larga")
# CIERRE 26-30
golpe4 = fx(suma(capas, nivel(ping_largo, -20)), Reverb(room_size=0.5, wet_level=0.1, dry_level=0.95), cola=0.8)
pon(26.0, recorta(golpe4, 2.2, 1.2), "golpe 4: cierre", db=-3.5)
pon(27.0, var("p_tuto", 2, -8, 200), "y te lo mostramos"); pon(26.3, var("c_obtur", 2, -9), "pastilla"); pon(27.2, SUAVE("w_suave", 3, -13), "sube el comentario")
PALABRA = "SOUND"; T_COM = 27.5
TECLAS = 9   # el audio aprobado se hizo con "BIZZSOUND" (9 teclas); la palabra pasó a SOUND sin tocar el audio
for i in range(TECLAS): pon(T_COM + i * 0.08, tecla[i % 2], "", db=1, pan=[-0.15, 0.15][i % 2])
pon(28.5, listo, "enviar")


# ---------- la música: un pulso hecho con one-shots del banco que crece y remata en 28,5 s (el logo gira) ----------
# Arranca en el ritmo de la línea de tiempo (17 s, que se ve en pantalla y no se toca) y sigue hasta el final. Antes de 17 s solo hay efectos.
musica = np.zeros_like(mix)
def mus(t, y, db=0.0, pan=0.0):
    g = 10 ** (db / 20); i = int(round(t * SR)); L, R = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    seg = y * g * np.array([L, R], "float32"); musica[i:i + len(seg)] += seg[:len(musica) - i]
def acorde(t):   # i · VI · III · VII en semitonos sobre el bajo; cierra VI → VII → i
    for lim, st in [(2, 0), (4, -4), (6, 3), (8, -2), (10, 0), (12, -4), (14, 3), (16, -2), (17, 0), (21, 0), (23, 0), (25, -4), (26, -2), (27, -4), (28.5, -2)]:
        if t < lim: return st
    return 0
_bj = {}
def bj(st, largo=0.23):
    if (st, largo) not in _bj: _bj[(st, largo)] = son("bajo", hp=45, lp=3500, maxs=largo, fade=min(0.3, largo * 0.4), db=-6, st=st)
    return _bj[(st, largo)]
ohat = son("ohat", hp=3000, maxs=0.35, fade=0.2, db=-15); crash = son("crash", hp=450, maxs=1.5, fade=1.2, db=-9)
toms = [son(k, hp=70, db=-8) for k in ("tomd", "tomp", "tom2", "tom")]
def tramo(a, b, kick_db=None, hat_db=None, clap_db=None, bajo_db=None, abierto_db=None, bajo_en=(0.25,)):
    t = a
    while t < b - 1e-6:
        k = int(round(t / B))
        if kick_db is not None: mus(t, kick, kick_db)
        if hat_db is not None: mus(t + 0.25, hat, hat_db, 0.25)
        if abierto_db is not None: mus(t + 0.25, ohat, abierto_db, -0.2)
        if clap_db is not None and k % 2 == 1: mus(t, clap, clap_db, -0.15)
        if bajo_db is not None:
            for d in bajo_en: mus(t + d, bj(acorde(t + d)), bajo_db)
        t += B
# 21-25 sigue el ritmo de la línea de tiempo, más lleno (hi-hat abierto + progresión de bajo)
tramo(21.5, 25.0, kick_db=-2, hat_db=-2, clap_db=-3, bajo_db=-1, abierto_db=-3)
mus(21.0, bj(0, 0.45), -1)
# 25-26 build up: se va el kick, redoble de claps y toms que acelera hacia el drop (26,0 s)
tramo(25.0, 26.0, hat_db=-2, bajo_db=-3)
for i, t in enumerate([25.0, 25.25, 25.5, 25.625, 25.75, 25.875]): mus(t, clap, -10 + i * 1.4, [-0.3, 0.3][i % 2])
for i, t in enumerate([25.5, 25.625, 25.75, 25.875]): mus(t, toms[i], -5 + i, [-0.4, -0.15, 0.15, 0.4][i])
# 26-28,5 drop: lo más lleno; redoble y remate en la tónica cuando gira el logo (28,5 s), con cola hasta 30,0
tramo(26.0, 27.5, kick_db=-1, hat_db=-1, clap_db=-2, bajo_db=0, abierto_db=-2, bajo_en=(0.0, 0.25))
tramo(27.5, 28.5, kick_db=-1, bajo_db=0, bajo_en=(0.0, 0.25))
for i, t in enumerate([27.5, 27.75, 28.0, 28.125, 28.25, 28.375]): mus(t, clap, -9 + i * 1.3, [-0.3, 0.3][i % 2])
for i, t in enumerate([28.0, 28.125, 28.25, 28.375]): mus(t, toms[i], -5 + i, [-0.4, -0.15, 0.15, 0.4][i])
REMATE = 28.5
mus(REMATE, kick, 1); mus(REMATE, recorta(impacto.copy(), 1.0, 0.7), -3); mus(REMATE, crash, 0); mus(REMATE, bj(0, 1.1), 1)
mus(REMATE, fx(clap, Reverb(room_size=0.6, wet_level=0.25, dry_level=0.9), cola=0.9), -2)
# niveles por tramo (dB) y agachada bajo el sonido que se analiza y bajo los "antes/después"
env = np.ones(len(musica), "float32")
def gana(a, b, db, r=0.08):
    i, j, n = int(a * SR), int(b * SR), int(r * SR); g = 10 ** (db / 20); env[i:j] *= g
    env[i:i + n] = np.linspace(env[i - 1] if i else 1, env[i + n], n); 
for a, b, db in [(21, 26, -2.5), (26, 31, -1)]: gana(a, b, db)
from scipy.ndimage import uniform_filter1d
env = uniform_filter1d(env, int(0.06 * SR))
mix += musica * env[:, None]
CUES.append([REMATE, "remate musical: tónica + crash"])

# ---------- máster ----------
m = mix[:N].copy(); nf = int(0.5 * SR); m[-nf:] *= np.linspace(1, 0, nf)[:, None] ** 2
m = fx(m, HighpassFilter(30), Compressor(threshold_db=-20, ratio=1.8, attack_ms=15, release_ms=160))
def ebu(y):
    sf.write("/tmp/bizzcut-tmp/_a_med.wav", y, SR, subtype="PCM_24")
    r = subprocess.run(["ffmpeg", "-nostats", "-i", "/tmp/bizzcut-tmp/_a_med.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    r = r[r.rfind("Summary:"):]; return float(r.split("I:")[1].split()[0]), float(r.split("Peak:")[1].split()[0])
g = 10 ** ((-14 - pyln.Meter(SR).integrated_loudness(m)) / 20)
for _ in range(8):
    pre = m * g; out = fx(pre, Limiter(threshold_db=-3.0, release_ms=90))
    tp = 20 * np.log10(np.abs(resample_poly(out, 4, 1, axis=0)).max())
    if tp > -1.2: out *= 10 ** ((-1.2 - tp) / 20)
    l, tpf = ebu(out)
    if abs(l + 14) < 0.08: break
    g *= 10 ** ((-14 - l) / 20)
_p = np.abs(pre).max(1); _f = _p[:len(_p)//4800*4800].reshape(-1, 4800).max(1)
print("tramos >-3 dBFS antes del limitador:", [(round(i/10,1), round(float(20*np.log10(v)),1)) for i, v in enumerate(_f) if v > 0.7])
print(f"antes del limitador: pico {20*np.log10(np.abs(pre).max()):.1f} dBFS · después: {l:.2f} LUFS, pico real {tpf:.2f} dBTP")
os.makedirs(f"{AQUI}/salida", exist_ok=True); sf.write(f"{AQUI}/salida/audio_final.wav", out, SR, subtype="PCM_24")
G = float(np.abs(out).max() / (np.abs(pre).max() + 1e-9))

# ---------- datos para el video: lo que se dibuja es lo que suena ----------
def barras(y, n, ventana=None, ref=None):
    mm = np.abs(y).max(1); L = int((ventana or len(mm) / SR) * SR); mm = np.pad(mm, (0, max(0, L - len(mm))))[:L]
    e = mm[:L // n * n].reshape(n, -1).max(1); return [round(float(v), 3) for v in e / (ref or e.max() + 1e-9)]
def minmax(y, n):
    mm = y.mean(1); mm = mm[:len(mm) // n * n].reshape(n, -1); k = np.abs(mm).max() + 1e-9
    return [[round(float(a / k), 3), round(float(b / k), 3)] for a, b in zip(mm.min(1), mm.max(1))]
def por_fotograma(y, t0, t1):
    out_ = []
    for f in range(int(round(t0 * 30)), int(round(t1 * 30))):
        s = y[f * SR // 30:(f + 1) * SR // 30]; db = 10 * np.log10((s ** 2).mean() + 1e-12); out_.append(round(float(np.clip((db + 50) / 44, 0, 1)), 3))
    return out_
# análisis del ping tal como quedó en la mezcla final
h = out[int(T_HERO * SR):int((T_HERO + 1.75) * SR)]; hm = h.mean(1)
env = np.sqrt(np.convolve(hm ** 2, np.ones(96) / 96, "same")); ipk = int(env.argmax()); pk = env[ipk]
i10 = int(np.argmax(env > pk * 0.1)); i90 = int(np.argmax(env > pk * 0.9))
fin = np.flatnonzero(env > pk * 10 ** (-40 / 20))[-1]
Sx = np.abs(np.fft.rfft(hm * np.hanning(len(hm)), 1 << 17)); fr = np.fft.rfftfreq(1 << 17, 1 / SR); kk = (fr > 80) & (fr < 8000); f0 = float(fr[kk][Sx[kk].argmax()])
NOTAS = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]; nn = int(round(69 + 12 * np.log2(f0 / 440)))
hero = dict(t=T_HERO, dur_vista=1.75, mm=minmax(h, 420), env=por_fotograma(out, T_HERO, T_HERO + 1.75),
            pico_db=round(float(20 * np.log10(np.abs(h).max())), 1), t_pico=round(ipk / SR, 4), ataque_ms=round((i90 - i10) / SR * 1000, 1),
            dur_s=round((fin - i10) / SR, 2), tono_hz=round(f0), nota=f"{NOTAS[nn % 12]}{nn // 12 - 1}")
print("ping:", {k: v for k, v in hero.items() if k not in ("mm", "env")})
# espectrograma del ping (80 Hz - 16 kHz, log) con la paleta de la marca sobre transparente
f_, t_, Sp = spectrogram(hm, SR, nperseg=2048, noverlap=2048 - 160, window="hann"); db = 10 * np.log10(Sp + 1e-14); db = np.clip((db - db.max() + 72) / 72, 0, 1)
W, H = 840, 260; fy = np.geomspace(16000, 80, H); xi = np.linspace(0, len(t_) - 1, W).astype(int); yi = np.searchsorted(f_, fy).clip(0, len(f_) - 1)
img = db[yi][:, xi]; cols = np.array([[91, 208, 255], [143, 157, 255], [255, 120, 205]], float)
pos = np.clip(img * 2, 0, 2); a = np.floor(np.minimum(pos, 1.999)).astype(int); fr_ = (pos - a)[..., None]
rgb = cols[a] * (1 - fr_) + cols[np.minimum(a + 1, 2)] * fr_
Image.fromarray(np.dstack([rgb, (np.clip(img * 1.5 - 0.12, 0, 1) ** 0.8 * 255)[..., None]]).astype("uint8"), "RGBA").save(f"{AQUI}/datos/espectro.png")
VE = 2.3; refe = float(np.abs(ping_rvb).max())
ref_c = float(np.abs(capas).max())
pistas = []
for nombre, color, cl in PISTAS:
    pistas.append(dict(n=nombre, c=color, clips=[dict(t=t, d=round(min(len(y) / SR, 4 - t), 3), b=barras(y[:int(min(len(y) / SR, 4 - t) * SR)], max(6, min(60, int(min(len(y) / SR, 4 - t) * 40))))) for t, y in cl]))
D = dict(
 bpm=120, golpe1=dict(t=0.10, dur=1.9, b=barras(golpe1, 96, 1.9)), hero=hero,
 edit=dict(ventana=VE, antes=barras(ping, 72, VE, refe), reverse=barras(ping_rev, 72, VE, refe), pitch=barras(ping_pitch, 72, VE, refe), reverb=barras(ping_rvb, 72, VE, refe)),
 capas=dict(impacto=barras(impacto, 48, 1.5, ref_c), cola=barras(cola, 48, 1.5, ref_c), brillo=barras(brillo, 48, 1.5, ref_c), suma=barras(capas, 72, 1.5, ref_c)),
 pistas=pistas, t0=T0, n_clips=sum(len(p["clips"]) for p in pistas), prompt=PROMPT, t_tipeo=T_TIPEO, palabra=PALABRA, t_com=T_COM,
 mix=dict(mini=barras(out, 146), L=por_fotograma(out[:, :1], 0, 30), R=por_fotograma(out[:, 1:], 0, 30)),
 cues=[c_ for c_ in CUES if c_[1]],
)
open(f"{AQUI}/datos/datos.js", "w").write("window.D=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";")
json.dump(D["cues"], open(f"{AQUI}/datos/cues.json", "w"), ensure_ascii=False, indent=0)
# revisión: onda + espectrograma de la mezcla y medición EBU R128
w = f"{AQUI}/salida/audio_final.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-filter_complex",
  "[0:a]asplit[a][b];[a]showwavespic=s=1800x360:split_channels=1:colors=0x5b6cff|0xff6ac0[w];[b]showspectrumpic=s=1800x520:legend=0:scale=log:fscale=log[s];[w]pad=1800:360:0:0:white[w2];[w2][s]vstack",
  f"{AQUI}/salida/mezcla_onda.png"], check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", w, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print(r[r.rfind("Summary:"):])
