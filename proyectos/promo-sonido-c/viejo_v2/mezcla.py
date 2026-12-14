#!/usr/bin/env python3
"""Diseño de sonido del promo BizzPop (opción C, 30 s, 150 BPM: 1 pulso = 0,4 s = 12 fotogramas).
Los efectos van solos hasta 19,2 s; ahí entra un interlude de guitarra y palmas (build, drop en 20,8 y remate en 27,2 con el CTA). Criterio: sonidos que caben en un reel de verdad
(pops, clics, obturador, swishes, dings, tecleo, monedas, un riser corto, percusión seca). SIN cama ni ambiente:
entre sonido y sonido hay silencio. Nada sintetizado: todo sale de las librerías del usuario.
Escribe salida/audio_final.wav, datos/datos.js (las ondas que dibuja el video), datos/cues.json y salida/mezcla_onda.png.
Uso: python proyectos/promo-sonido-c/mezcla.py"""
import os, sys, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(f"{AQUI}/../..")
sys.path.insert(0, f"{RAIZ}/kit/herramientas")
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly
from pedalboard import Pedalboard, PitchShift, Limiter, HighpassFilter, LowpassFilter, HighShelfFilter, PeakFilter, Delay, Compressor
from sonido import cargar, tomas, rms50, SR

TMP = "/tmp/bizzcut-tmp/_c_med.wav"
DUR = 30.0; N = int(DUR * SR)
S = "/media/dikay/Archivos/Sounds"; SP = "/media/dikay/Archivos/Samples & Pressets"
CUI = f"{S}/Boom Library - Casual UI/Designed"; PZ = f"{S}/Epic.Stock.Media.Puzzle.Game.(SCENE)-DISCOVER/_(WAVs)_16-Bit"
BD = f"{S}/Epic.Stock.Media.Builder.Game.WAV-DISCOVER/_(WAVs)_16-Bit"; HF = f"{SP}/Cymatics x Henry Fong - Artist Pack"
F = {
 "pop_c4": f"{PZ}/_(WAVs)_UI/Puzzle_Game_UI_Pop_03.wav", "pop_g4": f"{PZ}/_(WAVs)_UI/Puzzle_Game_UI_Pop_01.wav",
 "pop_5": f"{PZ}/_(WAVs)_UI/Puzzle_Game_UI_Pop_05.wav",
 "popt1": f"{PZ}/_(WAVs)_UI/Puzzle_Game_UI_Pop_Tiny_01.wav", "popt2": f"{PZ}/_(WAVs)_UI/Puzzle_Game_UI_Pop_Tiny_02.wav",
 "popt3": f"{PZ}/_(WAVs)_UI/Puzzle_Game_UI_Pop_Tiny_03.wav",

 "clic": f"{CUI}/UIClick_CLICK-Classic_B00M_CUDS.wav", "obturador": f"{CUI}/UIClick_CLICK-Shutter Pop_B00M_CUDS.wav",
 "tic": f"{BD}/_(WAVs)_UI/Builder_Game_Metal_Tab_Click_2_Soft.wav",
 "madera1": f"{PZ}/_(WAVs)_Menu/Puzzle_Game_Menu_Click_Wood_01.wav", "madera3": f"{PZ}/_(WAVs)_Menu/Puzzle_Game_Menu_Click_Wood_03.wav",
 "w_desliza": f"{CUI}/UIMvmt_WHOOSH NEUTRAL -Slippery Slide_B00M_CUDS.wav", "w_swoop": f"{CUI}/UIMvmt_WHOOSH POSITIVE-Swift Swoop_B00M_CUDS.wav",
 "w_suave": f"{CUI}/UIMvmt_WHOOSH NEUTRAL -Soft Blow_B00M_CUDS.wav", "swish": f"{PZ}/_(WAVs)_Menu/Puzzle_Game_Menu_Whoosh_03.wav",

 "tecla1": f"{HF}/Foley/Cymatics - Foley (Typing1).wav", "tecla2": f"{HF}/Foley/Cymatics - Foley (Typing2).wav", "tap": f"{HF}/Foley/Cymatics - Foley (Tap).wav",
 "monedas": f"{BD}/_(WAVs)_Items_And_Collections/Builder_Game_Coins_Multiple_1.wav",


 "kick": f"{HF}/Drum One Shots/Kicks/Cymatics - Kick (Pick).wav", "clap": f"{HF}/Drum One Shots/Claps/Cymatics - Clap (Crispy).wav",
 "snap": f"{HF}/Drum One Shots/Snaps/Cymatics - Snap (Things).wav", "hat": f"{HF}/Drum One Shots/Hihats/Cymatics - Hihat (Case).wav",
 "rim": f"{HF}/Drum One Shots/Rims/Cymatics - Rim (Tok).wav",
 "crash_a": f"{HF}/Drum One Shots/Crashes/Cymatics - Crash (Words).wav", "crash_b": f"{HF}/Drum One Shots/Crashes/Cymatics - Crash (One).wav",
 "imp_a": f"{HF}/FX/Impacts/Cymatics - Impact (About).wav", "imp_b": f"{HF}/FX/Impacts/Cymatics - Impact (Instant).wav",
 "ride": f"{HF}/Drum One Shots/Rides/Cymatics - Ride (Roof).wav",
 "rev_liq": f"{PZ}/_(WAVs)_Movement/Puzzle_Game_Shift_Liquid_Reverse_01.wav", "w_puzzle": f"{PZ}/_(WAVs)_Whoosh/Puzzle_Game_Whoosh_04.wav",

 "cepillo": f"{HF}/Foley/Cymatics - Foley (BrushClicks).wav", "sordo": f"{HF}/Foley/Cymatics - Foley (Thump).wav",
 "pagina": f"{BD}/_(WAVs)_UI/Builder_Game_Switch_Lever_or_Page_Turn.wav",
 "claves": f"{HF}/Drum One Shots/Percussion/Cymatics - Percussion (Claves).wav", "palos": f"{HF}/Drum One Shots/Percussion/Cymatics - Percussion (Sticks).wav",
 "mano": f"{HF}/Drum One Shots/Percussion/Cymatics - Percussion (HandDrum).wav", "jam": f"{HF}/Drum One Shots/Percussion/Cymatics - Percussion (Jam).wav",
 "corpus": f"{HF}/Drum One Shots/Percussion/Cymatics - Percussion (Corpus).wav", "ritual": f"{HF}/Drum One Shots/Percussion/Cymatics - Percussion (Ritual).wav",
 "tom": f"{HF}/Drum One Shots/Toms/Cymatics - Tom (Place).wav", "ohat": f"{HF}/Drum One Shots/Open Hats/Cymatics - Open Hat (Air).wav",
}
GUITARRA = "/media/dikay/Archivos/Samples & Pressets/Cymatics - Millenium Sample Pack/Melody Loops/Dry Guitar Loops/Cymatics - Millenium Guitar Loop 10 - 150 BPM A Maj.wav"   # música: no es parte del banco
_c = {}
def crudo(k, toma=None):
    if (k, toma) not in _c:
        y = cargar(F[k]); _c[(k, toma)] = (tomas(y)[toma] if toma is not None else y)
    return _c[(k, toma)].copy()
def fx(y, *pl, cola=0.0):
    if cola: y = np.vstack([y, np.zeros((int(cola * SR), 2), "float32")])
    return Pedalboard(list(pl))(np.ascontiguousarray(y.T), SR).T.astype("float32")
def recorta(y, maxs, fade=0.1):
    if len(y) > maxs * SR:
        y = y[:int(maxs * SR)].copy(); nf = min(int(fade * SR), len(y)); y[-nf:] *= (np.linspace(1, 0, nf) ** 2)[:, None]
    return y
def limpia(y, db=-55):
    """Quita el silencio del inicio y la cola por debajo de -55 dB: nada queda sonando de más."""
    e = rms50(y); k = np.flatnonzero(e > e.max() * 10 ** (db / 20)); m = np.abs(y).max(1); a = int(np.argmax(m > m.max() * 0.02))
    return y[max(0, a - 48):min(len(y), k[-1] + int(0.05 * SR))]
CRESTA = 9.0                                                                                   # dB de pico sobre el RMS de 50 ms que se dejan pasar
def nivel(y, db=0.0):
    y = y * (10 ** (-18 / 20) / rms50(y).max())
    thr = 10 ** ((-18 + CRESTA) / 20)                                                          # recorte suave de transientes (x4 para no ensuciar)
    if np.abs(y).max() > thr * 0.8:
        n0 = len(y); u = resample_poly(y, 4, 1, axis=0); u = thr * np.tanh(u / thr); y = resample_poly(u, 1, 4, axis=0)[:n0]
    y = y * 10 ** (db / 20)
    ni = min(int(0.002 * SR), len(y) // 8); y[:ni] *= np.linspace(0, 1, ni)[:, None]
    nf = min(int(0.03 * SR), len(y) // 4); y[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return y.astype("float32")
def son(k, toma=None, hp=90, lp=None, maxs=None, db=0.0, st=0, extra=(), cola=0.0, fade=0.1):
    y = crudo(k, toma); ch = [HighpassFilter(hp)] + ([LowpassFilter(lp)] if lp else []) + ([PitchShift(st)] if st else []) + list(extra)
    y = limpia(fx(y, *ch, cola=cola))
    if maxs: y = recorta(y, maxs, fade)
    return nivel(y, db)
def suma(*ys):
    o = np.zeros((max(len(y) for y in ys), 2), "float32")
    for y in ys: o[:len(y)] += y
    return o
mix = np.zeros((N + SR * 4, 2), "float32"); CUES = []
def pon(t, y, que="", db=0.0, pan=0.0, ancla="inicio"):
    g = 10 ** (db / 20); i = int(round(t * SR))
    if ancla == "pico": i -= int(np.argmax(rms50(y)))
    L, R = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    a = max(0, -i); i = max(0, i); seg = y[a:] * g * np.array([L, R], "float32")
    mix[i:i + len(seg)] += seg[:len(mix) - i]
    if que: CUES.append([round(t, 3), que])

# ---------- los sonidos ya procesados (todo seco y corto) ----------
from scipy.signal import butter, sosfilt
def sin_agudos(y, f):                                                                          # paso bajo de 36 dB/oct: el "reverse apagado" de los reels
    return sosfilt(butter(6, f, "low", fs=SR, output="sos"), y, axis=0).astype("float32")
def reverse(k, largo, lp=1300, st=0, db=-2, toma=None):
    """Transición de reel: el sonido al revés, sin agudos, que crece hasta el corte y se apaga en seco."""
    y = son(k, toma, hp=220, maxs=largo, fade=largo * 0.8, db=0)[::-1].copy()
    y = sin_agudos(y, lp)
    if st: y = fx(y, PitchShift(st))[:len(y)]
    nf = int(0.025 * SR); y[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return nivel(y, db)
def swell(k, lp=1500, db=-2, maxs=None):
    """Un reverse que ya viene hecho: se le quitan los agudos y se corta justo después de su pico."""
    y = sin_agudos(son(k, hp=240, db=0), lp); ip = int(np.argmax(rms50(y))) + int(0.04 * SR); y = y[:ip].copy()
    if maxs and len(y) > maxs * SR: y = y[-int(maxs * SR):].copy(); nfi = int(0.15 * SR); y[:nfi] *= np.linspace(0, 1, nfi)[:, None]
    nf = int(0.025 * SR); y[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return nivel(y, db)
pop_c4 = son("pop_c4", hp=120, db=-2); pop_g4 = son("pop_g4", hp=150, db=-4); pop_5 = son("pop_5", hp=150, maxs=0.45, fade=0.15, db=-4)
popt = [son("popt1", hp=200, db=-6), son("popt2", hp=180, db=-6), son("popt3", hp=250, db=-6)]
clic = [son("clic", i, hp=250, db=-7) for i in range(3)]
obtur = son("obturador", 1, hp=300, db=-4); obtur2 = son("obturador", 3, hp=300, db=-5)
tic = son("tic", hp=300, db=-12); tap = son("tap", hp=300, db=-12); cepillo = son("cepillo", hp=600, lp=9000, db=-13)
def madera(i, st): return son(["madera1", "madera3"][i % 2], hp=180, st=st, db=-8)
w_suave = son("w_suave", 2, hp=200, lp=4000, db=-6); w_suave0 = son("w_suave", 0, hp=200, lp=4000, db=-6)
w_swoop = son("w_swoop", 1, hp=200, lp=6000, maxs=1.0, fade=0.3, db=-7); w_swoop3 = son("w_swoop", 3, hp=240, lp=6000, maxs=0.9, fade=0.35, db=-7)
w_desliza = son("w_desliza", 1, hp=300, lp=5000, db=-7); w_puzzle = son("w_puzzle", hp=160, lp=7000, db=-6)
swish = son("swish", hp=200, lp=8000, db=-6); swish_corto = recorta(son("swish", hp=300, lp=8000, st=4, db=-8), 0.24, 0.1)
tecla = [son("tecla1", hp=300, db=-13), son("tecla2", hp=300, db=-13), tap * 0.9]
monedas = son("monedas", hp=900, lp=11000, db=-9, extra=[HighShelfFilter(8000, -4)])
pagina = son("pagina", hp=300, lp=9000, maxs=0.3, fade=0.1, db=-7); sordo = son("sordo", hp=60, lp=4000, db=-4)
kick = son("kick", hp=38, maxs=0.32, fade=0.08, db=-2); clap = son("clap", hp=250, lp=9000, maxs=0.35, db=-7)
bombo = son("kick", hp=36, lp=160, maxs=0.38, fade=0.15, db=-1)                               # golpe bajo y redondo para aterrizar un corte
snap = son("snap", hp=300, maxs=0.3, db=-7); rim = son("rim", hp=300, maxs=0.2, db=-9)
claves = son("claves", hp=300, db=-7); palos = son("palos", hp=250, db=-9); mano = son("mano", hp=120, db=-7); jam = son("jam", hp=200, db=-8)
tom = son("tom", hp=60, maxs=0.4, fade=0.15, db=-5); ohat = son("ohat", hp=3000, lp=11000, maxs=0.2, fade=0.1, db=-15); hat = son("hat", hp=3000, maxs=0.1, fade=0.04, db=-17)
def ding(st=0, db=-3):                                                                         # ding natural: dos golpes de percusión afinada (nada de tonos de juego)
    a = son("corpus", hp=200, st=st, db=0); b_ = son("ritual", hp=400, st=st, db=-5); y = np.zeros((int(0.12 * SR) + max(len(a), len(b_)), 2), "float32")
    y[:len(a)] += a; i = int(0.11 * SR); y[i:i + len(b_)] += b_; return nivel(y, db)
# las transiciones: cada una con una fuente distinta
rev1 = reverse("crash_a", 0.75, lp=1300, db=0)                  # platillo al revés, sin agudos
rev2 = reverse("imp_a", 0.75, lp=1100, db=-1)                   # golpe al revés, sin agudos
crash_o = son("crash_b", hp=250, maxs=0.76, fade=0.5, db=-5)    # el sonido que se edita en pantalla
crash_r = nivel(crash_o[::-1].copy(), -5)
crash_lp = nivel(sin_agudos(crash_r, 1300), -1)
crash_pt = nivel(fx(sin_agudos(crash_r, 1300), PitchShift(-4))[:len(crash_r)], -1)
rev3 = crash_pt[-int(0.55 * SR):].copy(); rev3[:int(0.1 * SR)] *= np.linspace(0, 1, int(0.1 * SR))[:, None]   # el mismo que se acaba de editar
rev4 = reverse("ride", 0.8, lp=1400, db=-1)                      # ride al revés, sin agudos
rev_ev = reverse("crash_a", 0.7, lp=1500, st=-3, db=-2)         # el de la transición dentro del reel
rev_liq = nivel(sin_agudos(son("rev_liq", hp=200), 2500), -6)

# ---------- la partitura: todo cae en la rejilla de 0,4 s (150 BPM) ----------
B = 0.4
def transicion(Tc, rev, whoosh, que, golpe=bombo, db_w=-3):
    pon(Tc - (len(rev) / SR - 0.025), rev, "TRANSICIÓN · " + que); pon(Tc, whoosh, "", db=db_w, ancla="pico")
    if golpe is not None: pon(Tc, golpe, "", db=-4)
# 1 · GANCHO 0-3,2
T_G = [0.04, 0.4, 0.8, 1.6, 2.0, 2.4]
pon(T_G[0], popt[1], "pop · Claude", db=3, pan=-0.2); pon(T_G[1], tap, "tap · ya", db=6, pan=0.2)
oye = suma(claves, nivel(mano, -22)); pon(T_G[2], oye, "claves + tambor de mano · oye", db=3)
pon(T_G[3], clic[0], "clic · y le pone", pan=-0.3); pon(T_G[4], obtur, "obturador · sonido"); pon(T_G[5], pop_5, "pop + snap · a tu reel", db=1); pon(T_G[5], snap, "", db=-2)
transicion(3.2, rev1, w_suave, "platillo en reverse sin agudos + whoosh suave + bombo")
# 2 · LO OYE 3,2-6,4
T_HERO = 3.6; pon(T_HERO, pop_c4, "Claude escucha el pop de texto", db=1)
T_DATOS = [4.4, 4.8, 5.2]
for i, (t, y) in enumerate(zip(T_DATOS, [tic, cepillo, tap])): pon(t, y, ["tic", "cepillo", "tap"][i] + " · dato " + str(i + 1), db=2, pan=[-0.3, 0, 0.3][i])
T_TONO = 5.6; pon(T_TONO, pop_c4, "el pop otra vez (el tono)", db=-1)
transicion(6.4, rev2, w_swoop, "golpe en reverse sin agudos + whoosh", golpe=sordo)
# 3 · LO EDITA 6,4-11,2: un platillo se convierte en la transición de un reel
T_ED = [6.8, 7.6, 8.4, 9.2]
pon(T_ED[0], crash_o, "platillo original")
pon(T_ED[1], clic[1], "", db=-5); pon(T_ED[1], crash_r, "reverse")
pon(T_ED[2], clic[2], "", db=-5); pon(T_ED[2], crash_lp, "sin agudos (paso bajo 1,3 kHz)")
pon(T_ED[3], clic[1], "", db=-5); pon(T_ED[3], crash_pt, "pitch -4")
T_CAPAS = [10.0, 10.2, 10.4]
c_rev = rev3[-int(0.18 * SR):].copy(); c_rev[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))[:, None]
c_who = recorta(w_desliza.copy()[int(np.argmax(rms50(w_desliza))) - int(0.1 * SR):], 0.18, 0.08); c_who[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]
pon(T_CAPAS[0], c_rev, "capa 1 · reverse", pan=-0.4); pon(T_CAPAS[1], c_who, "capa 2 · whoosh", db=-2); pon(T_CAPAS[2], bombo, "capa 3 · bombo", db=-3, pan=0.3)
T_JUNTA = 11.2 - (len(rev3) / SR - 0.025)                                                     # las tres juntas SON la transición a la escena siguiente
transicion(11.2, rev3, w_desliza, "las tres capas juntas: reverse + whoosh + bombo")
# 4 · EL REEL 11,2-20,8
PROMPT = "ponle sonido a mi reel"; T_TIPEO = 11.5; CPS = 30
for i in range(0, len(PROMPT), 2): pon(T_TIPEO + i / CPS, tecla[(i // 2) % 3], "tecleo" if i == 0 else "", pan=[-0.2, 0.15, 0.25, -0.1][(i // 2) % 4])
T_ENTER = 12.4; pon(T_ENTER, clic[0], "clic · enter", db=2)
T_CAE = [12.6 + i * 0.1 for i in range(6)]
for i, t in enumerate(T_CAE): pon(t, madera(i, [0, -2, 3, 0, -3, 2][i]), "encaja clip " + str(i + 1), pan=-0.4 + i * 0.16)
T0, T1 = 13.6, 20.0                                                                           # el playhead recorre la línea de tiempo
EV = [14.0, 15.2, 16.4, 17.6, 18.8, 19.6]
CLIPS = []
def clip(t, y, nombre, que, db=0.0, pan=0.0, ancla="inicio"):
    if ancla == "fin": ini = t - (len(y) / SR - 0.025)
    else: ini = t - (int(np.argmax(rms50(y))) / SR if ancla == "pico" else 0)
    pon(ini, y, que, db=db, pan=pan); CLIPS.append([round(ini - T0, 4), y, nombre])
clip(EV[0], suma(obtur2, nivel(sordo, -22)), "obturador", "CORTE · obturador + golpe sordo", db=2)
txt = np.zeros((int(0.62 * SR), 2), "float32")
for j, (o, k) in enumerate([(0, "popt1"), (0.2, "popt3"), (0.4, "pop_g4")]):
    y = son(k, hp=200, db=-5); a = int(o * SR); txt[a:a + len(y)] += y[:len(txt) - a]
clip(EV[1], txt, "pop ×3", "TEXTO · tres pops distintos", db=1)
clip(EV[2], swish, "swish", "ZOOM · swish", db=1, ancla="pico")
tr = np.zeros((len(rev_ev) + int(0.5 * SR), 2), "float32"); tr[:len(rev_ev)] += rev_ev
ipw = int(np.argmax(rms50(w_swoop3))); a = len(rev_ev) - int(0.025 * SR) - ipw; tr[a:a + len(w_swoop3)] += (w_swoop3 * 0.7)[:len(tr) - a]
tr = recorta(tr, len(rev_ev) / SR + 0.4, 0.3); TR_FIN = len(rev_ev) / SR - 0.025
pon(EV[3] - TR_FIN, tr, "TRANSICIÓN · reverse sin agudos + whoosh", db=1); CLIPS.append([round(EV[3] - TR_FIN - T0, 4), tr, "reverse + whoosh"])
clip(EV[4], suma(pop_g4, nivel(jam, -20)), "pop", "STICKER · pop + golpe de mano", db=2)
clip(EV[5], ding(0), "ding", "NOTIFICACIÓN · ding de percusión afinada", db=1)

# ---------- MÚSICA: interlude de guitarra y palmas (150 BPM, La mayor). Build 19,2 · drop 20,8 · remate 27,2 ----------
mus = np.zeros_like(mix)
def m(t, y, db=0.0, pan=0.0):
    g = 10 ** (db / 20); i = int(round(t * SR)); L, R = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    seg = y * g * np.array([L, R], "float32"); mus[i:i + len(seg)] += seg[:len(mus) - i]
gt = cargar(GUITARRA); gt = fx(gt, HighpassFilter(70), PeakFilter(2400, 3.0, 0.8), HighShelfFilter(6000, 2.0))   # presencia: que se oiga en el celular
gt = gt[:int(6.4 * SR)] * (10 ** (-17 / 20) / np.sqrt((gt ** 2).mean()))
BAR = 1.6; T_BUILD, T_DROP, T_REMATE = 19.2, 20.8, 27.2
# build (1 compás): el último compás de la guitarra, apagado y abriéndose, con palos que aceleran y un tom de entrada
pre = gt[int(3 * BAR * SR):int(4 * BAR * SR)].copy(); n4 = len(pre) // 4
pre = np.vstack([sin_agudos(pre[k * n4:(k + 1) * n4], f) for k, f in enumerate([500, 900, 1600, 3000])])      # el filtro se abre pulso a pulso
pre *= np.linspace(0.25, 1.0, len(pre))[:, None] ** 1.5; m(T_BUILD, pre, -2)
for i, t in enumerate([0, 0.4, 0.8, 1.0, 1.2, 1.3, 1.4, 1.5]): m(T_BUILD + t, palos, -8 + i * 1.1, [-0.3, 0.3][i % 2])
m(T_BUILD + 1.2, tom, -4, -0.2); m(T_BUILD + 1.4, tom, -2, 0.2)
# drop (4 compases = el loop entero): bombo sincopado, palmas en 2 y 4, claves y tambor de mano entre medio
m(T_DROP, gt, 0)
RITMO = []
for c in range(4):
    t0 = T_DROP + c * BAR
    for q in (0, 0.6, 0.8): m(t0 + q, kick, -3); RITMO.append([round(t0 + q, 3), "k"])       # 1 · "y" del 2 · 3
    for q in (0.4, 1.2): m(t0 + q, clap, -1, -0.1); m(t0 + q, snap, -4, 0.15); RITMO.append([round(t0 + q, 3), "c"])
    for q in (0.2, 1.0, 1.4): m(t0 + q, claves, -7, 0.3)
    for q in (0.3, 0.7, 1.1, 1.5): m(t0 + q, mano, -9, -0.3)
    for q in np.arange(0, BAR, 0.2): m(t0 + q, hat, -2 if int(round(q / 0.2)) % 2 else -6, 0.2)
    if c == 1: m(t0 + 1.4, ohat, 0, -0.2)
    if c == 3:                                                                                 # redoble hacia el remate
        for i, q in enumerate([0.8, 1.0, 1.2, 1.3, 1.4, 1.5]): m(t0 + q, tom if i % 2 == 0 else palos, -5 + i * 0.8, [-0.3, 0.3][i % 2])
# remate: el primer acorde del loop, que se deja sonar y se apaga antes de 30,0
fin_g = gt[:int(2.3 * SR)].copy(); k0 = int(0.38 * SR); fin_g[k0:] *= (np.linspace(1, 0, len(fin_g) - k0) ** 1.6)[:, None]
m(T_REMATE, fin_g, 1); m(T_REMATE, kick, 0); m(T_REMATE, clap, -1); m(T_REMATE, son("crash_b", hp=400, lp=9000, maxs=1.6, fade=1.3, db=-13), 0)
mus = fx(mus, Compressor(threshold_db=-16, ratio=2.2, attack_ms=12, release_ms=120)) * 10 ** (-6.0 / 20)
CUES += [[T_BUILD, "MÚSICA · build: guitarra apagada que se abre + palos + toms"], [T_DROP, "MÚSICA · drop: guitarra + bombo, palmas, claves y tambor de mano"], [T_REMATE, "MÚSICA · remate: acorde final + bombo + palma + platillo"]]

# 5 · EL BANCO 20,8-27,2 (sobre el drop)
transicion(20.8, rev4, w_puzzle, "ride en reverse sin agudos + whoosh", golpe=None)
T_MARCA = 20.8
T_CUENTA = (20.8, 22.4); NT = 16
for i in range(NT): pon(T_CUENTA[0] + i * 0.1, [tic, tap, cepillo, rim][i % 4], "contador: tic, tap, cepillo, rim" if i == 0 else "", db=-7 + i * 0.3, pan=-0.5 + i / (NT - 1))
pon(T_CUENTA[1], monedas, "monedas · total", db=0)
m_rev = rev1[-int(0.2 * SR):].copy(); m_rev[:int(0.06 * SR)] *= np.linspace(0, 1, int(0.06 * SR))[:, None]
MUESTRA = [("transición", m_rev, 1), ("swish", swish_corto, 2), ("reverse", recorta(rev_liq.copy(), 0.2, 0.05), 1), ("clic", clic[2], 2), ("pop", pop_g4, 0),
           ("golpe sordo", sordo, 0), ("ding", recorta(ding(5), 0.2, 0.08), 0), ("pop + mano", suma(popt[0], nivel(jam, -20)), 1), ("monedas", recorta(monedas.copy(), 0.2, 0.1), 1),
           ("snap", snap, 1), ("página", recorta(pagina.copy(), 0.2, 0.08), 2)]
T_CAT = [22.8 + i * 0.2 for i in range(len(MUESTRA))]                                          # una carpeta cada medio pulso
assert len(MUESTRA) == len(json.load(open(f"{AQUI}/banco/catalogo.json"))["categorias"])
for i, (t, (n, y, d)) in enumerate(zip(T_CAT, MUESTRA)): pon(t, recorta(y.copy(), 0.2, 0.06), "carpeta " + str(i + 1) + " · " + n, db=d - 1, pan=[-0.35, 0.35][i % 2])
# 6 · CIERRE 27,2-30
T_CTA = T_REMATE
PALABRA = "POP"; T_COM = [27.6, 27.8, 28.0]
for i, t in enumerate(T_COM): pon(t, tecla[i % 3], "tecla · " + PALABRA[i], db=5, pan=[-0.15, 0, 0.15][i])
T_ENVIA = 28.4; pon(T_ENVIA, popt[0], "pop + swish · enviar", db=3); pon(T_ENVIA + 0.02, swish_corto, "", db=-1)
T_FIN = 28.8; pon(T_FIN, ding(5), "ding · y te lo mostramos", db=0)
mix += mus

# ---------- máster: solo pasa-altos y limitador (no hay cama que pegar) ----------
m = mix[:N].copy(); nf = int(0.35 * SR); m[-nf:] *= np.linspace(1, 0, nf)[:, None] ** 2
m = fx(m, HighpassFilter(30))
def ebu(y):
    sf.write(TMP, y, SR, subtype="PCM_24")
    r = subprocess.run(["ffmpeg", "-nostats", "-i", TMP, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    r = r[r.rfind("Summary:"):]; return float(r.split("I:")[1].split()[0]), float(r.split("Peak:")[1].split()[0])
g = 10 ** ((-14 - pyln.Meter(SR).integrated_loudness(m)) / 20)
for _ in range(10):
    pre = m * g; out = fx(pre, Limiter(threshold_db=-3.0, release_ms=60))
    tp = 20 * np.log10(np.abs(resample_poly(out, 4, 1, axis=0)).max())
    if tp > -1.2: out *= 10 ** ((-1.2 - tp) / 20)
    l, tpf = ebu(out)
    if abs(l + 14) < 0.08: break
    g *= 10 ** ((-14 - l) / 20)
red = 20 * np.log10(np.abs(pre).max() / (np.abs(out).max() + 1e-9))
print(f"entra al limitador con pico {20*np.log10(np.abs(pre).max()):.1f} dBFS (reduce hasta {red:.1f} dB) · sale {l:.2f} LUFS, pico real {tpf:.2f} dBTP")
os.makedirs(f"{AQUI}/salida", exist_ok=True); sf.write(f"{AQUI}/salida/audio_final.wav", out, SR, subtype="PCM_24")
# silencio real entre sonidos: cuánto del tiempo está por debajo de -60 dBFS
e = rms50(out); print(f"silencio (< -60 dBFS): {100 * float((e < 1e-3).mean()):.0f} % del tiempo · piso entre sonidos: {20*np.log10(np.percentile(e, 20) + 1e-9):.0f} dBFS")

# ---------- datos para el video: lo que se dibuja es lo que suena ----------
def barras(y, n, ventana=None, ref=None):
    mm = np.abs(y).max(1); L = int((ventana or len(mm) / SR) * SR); mm = np.pad(mm, (0, max(0, L - len(mm))))[:L]
    e = mm[:L // n * n].reshape(n, -1).max(1); return [round(float(v), 3) for v in e / (ref or e.max() + 1e-9)]
def minmax(y, n):
    mm = y.mean(1); mm = mm[:len(mm) // n * n].reshape(n, -1); k = np.abs(mm).max() + 1e-9
    return [[round(float(a / k), 3), round(float(b / k), 3)] for a, b in zip(mm.min(1), mm.max(1))]
def por_fotograma(y, t0, t1):
    o = []
    for f in range(int(round(t0 * 30)), int(round(t1 * 30))):
        s = y[f * SR // 30:(f + 1) * SR // 30]; db = 10 * np.log10((s ** 2).mean() + 1e-12); o.append(round(float(np.clip((db + 54) / 46, 0, 1)), 2))
    return o
VH = 0.5                                                                                       # ventana del pop en pantalla (s)
h = out[int(T_HERO * SR):int((T_HERO + VH) * SR)]; hm = h.mean(1)
env = np.sqrt(np.convolve(hm ** 2, np.ones(96) / 96, "same")); ipk = int(env.argmax()); pk = env[ipk]
i10 = int(np.argmax(env > pk * 0.1)); i90 = int(np.argmax(env > pk * 0.9)); fin = int(np.flatnonzero(env > pk * 10 ** (-40 / 20))[-1])
Sx = np.abs(np.fft.rfft(hm * np.hanning(len(hm)), 1 << 17)); fr = np.fft.rfftfreq(1 << 17, 1 / SR); kk = (fr > 80) & (fr < 8000); f0 = float(fr[kk][Sx[kk].argmax()])
NOTAS = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]; nn = int(round(69 + 12 * np.log2(f0 / 440)))
hero = dict(t=T_HERO, ventana=VH, mm=minmax(h, 300), pico_db=round(float(20 * np.log10(np.abs(h).max())), 1), t_pico=round(ipk / SR, 4),
            t_ini=round(i10 / SR, 4), ataque_ms=round((i90 - i10) / SR * 1000, 1), dur_s=round((fin - i10) / SR, 2), t_fin=round(fin / SR, 4),
            tono_hz=round(f0), nota=f"{NOTAS[nn % 12]}{nn // 12 - 1}")
print("pop:", {k: v for k, v in hero.items() if k != "mm"})
VE = 0.8; refe = float(max(np.abs(x).max() for x in (crash_o, crash_r, crash_lp, crash_pt)))
VC = 0.18; VJ = 0.8; junta = out[int(T_JUNTA * SR):int((T_JUNTA + VJ) * SR)]
clips = [dict(t=t, d=round(len(y) / SR, 3), n=nom, b=barras(y, max(8, min(40, int(len(y) / SR * 44))))) for t, y, nom in CLIPS]
cat = json.load(open(f"{AQUI}/banco/catalogo.json"))
en_cat = {c["origen"]: c for c in cat["sonidos"]}
hero["id"] = en_cat[F["pop_c4"]]["id"]; hero["nombre"] = en_cat[F["pop_c4"]]["nombre"]
fuera = sorted(k for k, v in F.items() if v not in en_cat)
print("sonidos del video que NO están en el catálogo:", fuera or "ninguno")
D = dict(
 T=dict(g=T_G, hero=T_HERO, datos=T_DATOS, tono=T_TONO, ed=T_ED, capas=T_CAPAS, junta=T_JUNTA, vj=VJ, tipeo=T_TIPEO, cps=CPS, enter=T_ENTER, cae=T_CAE,
        t0=T0, t1=T1, ev=EV, build=T_BUILD, drop=T_DROP, remate=T_REMATE, marca=T_MARCA, cuenta=T_CUENTA, cat=T_CAT, com=T_COM, envia=T_ENVIA, fin=T_FIN, ritmo=RITMO),
 hero=hero, heroB=barras(h, 72, VH),
 edit=dict(ventana=VE, v=[barras(x, 72, VE, refe) for x in (crash_o, crash_r, crash_lp, crash_pt)]),
 capas=dict(ventana=VC, v=[barras(x, 30, VC) for x in (c_rev, c_who, bombo[:int(VC * SR)])], suma=barras(junta, 60, VJ)),
 clips=clips, prompt=PROMPT, palabra=PALABRA, total=cat["total"], categorias=cat["categorias"],
 nivel=por_fotograma(out, 0, 30), mini=barras(out, 150), cues=CUES,
)
os.makedirs(f"{AQUI}/datos", exist_ok=True)
open(f"{AQUI}/datos/datos.js", "w").write("window.D=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";")
json.dump(CUES, open(f"{AQUI}/datos/cues.json", "w"), ensure_ascii=False, indent=0)
w = f"{AQUI}/salida/audio_final.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-filter_complex",
  "[0:a]asplit[a][b];[a]showwavespic=s=1800x360:split_channels=1:colors=0xff5a26|0x0e8f5c[w];[b]showspectrumpic=s=1800x520:legend=0:scale=log:fscale=log[s];[w]pad=1800:360:0:0:white[w2];[w2][s]vstack",
  f"{AQUI}/salida/mezcla_onda.png"], check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", w, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print(r[r.rfind("Summary:"):])
if "--diag" in sys.argv:
    for k, v in sorted(globals().copy().items()):
        if isinstance(v, np.ndarray) and v.ndim == 2 and v.shape[1] == 2 and k not in ("mix", "m", "pre", "out", "h", "txt", "sube"):
            print(f"  {k:12s} dur {len(v)/SR:5.2f}s cresta {20*np.log10(np.abs(v).max()/ (rms50(v).max()+1e-9)):5.1f} dB pico {20*np.log10(np.abs(v).max()):6.1f}")
    e2 = rms50(pre); pkf = np.abs(pre).max(1)
    for s in range(0, 30):
        a = pre[s * SR:(s + 1) * SR]; ee = e2[s * SR:(s + 1) * SR]
        print(f"  seg {s:2d}: pico {20*np.log10(np.abs(a).max()+1e-9):6.1f} dBFS · rms min {20*np.log10(ee.min()+1e-9):6.1f}  ganancia g={20*np.log10(g):.1f}")
