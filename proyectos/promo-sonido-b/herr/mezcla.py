"""Mezcla del promo BizzFX (30 s, 90 BPM: un pulso cada 2/3 s = 20 fotogramas).
Todo sale de archivos reales del banco, procesados aquí (capas, EQ, compresión, reverb, pitch, reverse).
Escribe:
  salida/audio_final.wav   mezcla final (-14 LUFS, <= -1 dBTP)
  salida/stems/*.wav       un stem por grupo (para revisar)
  datos.js                 window.D: cues, formas de onda (picos/RMS) de lo que suena, análisis, espectrograma, medidor
Uso: .venv/bin/python proyectos/promo-sonido-b/herr/mezcla.py
"""
import json, os, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfilt
from pedalboard import (Pedalboard, Compressor, Reverb, PitchShift, HighpassFilter, LowpassFilter, LowShelfFilter,
                        HighShelfFilter, PeakFilter, Gain, Limiter, Delay)
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/kit/herramientas"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sonido import cargar, tomas

SR = 48000; DUR = 30.0; FPS = 30; B = 2 / 3          # pulso
AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = "/media/dikay/Archivos/Sounds"; C = "/media/dikay/Archivos/Samples & Pressets/Cymatics x Henry Fong - Artist Pack"
U = f"{S}/Boom Library - Casual UI/Designed"; M = f"{S}/Matter [Boom Library]"; N = f"{S}/Boom Library Neon"

_cache = {}
def toma(path, i=0, kit=True):
    k = (path, kit)
    if k not in _cache:
        y = cargar(path); _cache[k] = tomas(y) if kit else [y]
    ts = _cache[k]; return ts[i % len(ts)].copy()

def pb(y, *fx, cola=0.0):
    if cola: y = np.concatenate([y, np.zeros((int(cola * SR), 2), "float32")])
    return Pedalboard(list(fx))(y.T.astype("float32"), SR).T.astype("float32")

def nivel(y, db):                         # RMS 50 ms máximo a `db` dBFS
    m = (y ** 2).mean(1); w = int(0.05 * SR); r = np.sqrt(np.convolve(m, np.ones(w) / w, "same").max() + 1e-12)
    return (y * 10 ** (db / 20) / r).astype("float32")

def fades(y, a=0.002, b=0.03):
    y = y.copy(); na, nb = int(a * SR), min(int(b * SR), len(y) // 3)
    if na: y[:na] *= np.linspace(0, 1, na)[:, None]
    if nb: y[-nb:] *= np.linspace(1, 0, nb)[:, None] ** 2
    return y

def largo(y, s, fade=0.12):
    y = y[:int(s * SR)].copy(); nf = min(int(fade * SR), len(y) // 2); y[-nf:] *= np.linspace(1, 0, nf)[:, None] ** 2; return y

def ataque(y):                            # índice donde la envolvente pasa el 30 % del pico
    a = np.abs(y).mean(1); return int(np.argmax(a > a.max() * 0.3))

def pico_idx(y):
    m = (y ** 2).mean(1); w = int(0.03 * SR); return int(np.argmax(np.convolve(m, np.ones(w), "same")))

def pan(y, p):                            # -1 izq … +1 der, ley de potencia constante
    a = (p + 1) * np.pi / 4; return (y * np.array([np.cos(a), np.sin(a)]) * np.sqrt(2)).astype("float32")

# ---------------------------------------------------------------- sonidos diseñados
F = {}   # nombre -> (audio, ruta(s), proceso)
def reg(nombre, y, rutas, proceso): F[nombre] = (fades(y), rutas, proceso); return F[nombre][0]

HIT_BOOST = f"{N}/NEON HIT LARGE Booster.wav"; SUB = f"{C}/FX/Impacts/Cymatics - Impact (Hook).wav"
BRILLO = f"{C}/FX/Impacts/Cymatics - Impact (Instant).wav"; TOMB = f"{C}/FX/Impacts/Cymatics - Impact (Tomb).wav"
PROTON = f"{N}/NEON HIT SMALL Proton Hit.wav"; TONAL = f"{N}/NEON HIT SMALL Tonal Flashover.wav"

def capas(cuerpo, sub_db=-17, brillo_db=-23, largo_s=2.2):
    """impacto + sub + brillo, alineados por el ataque, comprimidos juntos"""
    s = pb(toma(SUB, kit=False), LowpassFilter(160), HighpassFilter(28)); s = nivel(largo(s, largo_s, 0.5), sub_db)
    br = pb(toma(BRILLO, kit=False), HighpassFilter(2500), HighShelfFilter(8000, 3)); br = nivel(largo(br, 0.7, 0.3), brillo_db)
    n = max(len(cuerpo), len(s), len(br)) + 100; out = np.zeros((n, 2), "float32")
    for y in (cuerpo, s, br):
        d = ataque(cuerpo) - ataque(y)
        if d < 0: y = y[-d:]; d = 0
        out[d:d + len(y)] += y[:n - d]
    return pb(out, Compressor(-16, 3, 2, 120), Limiter(-1.5, 150))

# 1 · gancho
golpeA = reg("golpeA", capas(nivel(pb(toma(HIT_BOOST, 1), HighpassFilter(45), PeakFilter(300, -3, 1)), -13)),
             [HIT_BOOST, SUB, BRILLO], "capas: impacto + sub (LP 160 Hz) + brillo (HP 2,5 kHz); compresión 3:1; limitador")
rev = pb(toma(TOMB, kit=False), HighpassFilter(120), LowpassFilter(1800), Reverb(0.6, 0.4, 0.35, 0.8, 1.0), cola=0.6)[::-1]
rev = rev[-int(0.62 * SR):]; rev = nivel(rev, -19)
reg("swell", rev, [TOMB], "reverb (sala 0,6) y REVERSE cálido: crece hasta el corte; HP 120 Hz, LP 1,8 kHz (sin agudos)")
golpeB = reg("golpeB", nivel(pb(toma(PROTON, 2), HighpassFilter(70), PitchShift(2), Compressor(-14, 2.5, 3, 100)), -13),
             [PROTON], "pitch +2 st, HP 70 Hz, compresión 2,5:1")
TICK = f"{U}/UIMisc_MATCH-Tiny Tick_B00M_CUDS.wav"; ALIGN = f"{U}/UIMisc_MATCH-Align_B00M_CUDS.wav"; TACKY = f"{U}/UIClick_CLICK-Tacky_B00M_CUDS.wav"
for i, (p, v) in enumerate([(ALIGN, 0), (TICK, 1), (TACKY, 2)]):
    reg(f"encaje{i}", nivel(pb(toma(p, v), HighpassFilter(250)), -20), [p], "HP 250 Hz")
RISER1 = f"{C}/FX/Noise Sweeps/Cymatics - Noise Sweep (Up2).wav"
r1 = pb(toma(RISER1, kit=False), HighpassFilter(400), LowpassFilter(6000)); pk = pico_idx(r1); r1 = r1[max(0, pk - int(0.95 * SR)):pk + int(0.03 * SR)]
reg("riser1", nivel(r1, -26), [RISER1], "recorte de los últimos 0,95 s hasta el pico; HP 400 Hz, LP 6 kHz (más cálido)")
LUZ = f"{U}/UIMvmt_WHOOSH POSITIVE-Breeze Burst_B00M_CUDS.wav"
reg("whooshLuz", nivel(pb(toma(LUZ, 0), HighpassFilter(150), LowpassFilter(12000)), -20), [LUZ], "whoosh suave: HP 150 Hz, LP 12 kHz")

# 2 · banco
DROP = f"{C}/FX/Impacts/Cymatics - Impact (Bang).wav"
reg("caeBanco", capas(nivel(largo(pb(toma(DROP, kit=False), HighpassFilter(40), LowpassFilter(7000)), 1.6, 0.6), -14), sub_db=-21, brillo_db=-30),
    [DROP, SUB, BRILLO], "capas: impacto + sub + brillo; compresión 3:1")
DIG = f"{C}/Foley/Cymatics - Foley (Typing1).wav"; DIG2 = f"{C}/Foley/Cymatics - Foley (Typing2).wav"
# ráfaga de tecleo armada a mano con las dos tomas (tiempos y alturas escritos, nada al azar)
t1, t2 = toma(DIG, kit=False), toma(DIG2, kit=False); d = np.zeros((int(2.5 * SR), 2), "float32")
for k, (tt, which, st, g) in enumerate([(0.00, 1, 0, .8), (0.13, 2, 1, .7), (0.24, 1, -1, .9), (0.41, 2, 0, .6), (0.52, 1, 2, .8), (0.66, 2, -1, .7),
        (0.80, 1, 0, .9), (0.88, 2, 1, .6), (1.03, 1, -2, .8), (1.17, 2, 0, .7), (1.30, 1, 1, .9), (1.46, 2, -1, .6), (1.58, 1, 0, .8),
        (1.71, 2, 2, .6), (1.86, 1, -1, .7), (2.02, 2, 0, .5), (2.15, 1, 1, .45)]):
    hit = pb(t1 if which == 1 else t2, PitchShift(st)) if st else (t1 if which == 1 else t2)
    i = int(tt * SR); m = min(len(hit), len(d) - i); d[i:i + m] += pan(hit[:m], [-.35, .2, -.1, .35][k % 4]) * g
d = nivel(pb(d, HighpassFilter(300), LowpassFilter(9000), Reverb(0.2, 0.6, 0.08, 0.95, 1.0)), -30)
reg("datos", d, [DIG, DIG2], "ráfaga de tecleo (17 golpes de 2 tomas, pitch ±2 st y paneo escritos a mano); HP 300 Hz, LP 9 kHz, sala corta")
tk = pb(toma(TICK, 0), HighpassFilter(500))
for i in range(14):                                     # el contador: cada tick un semitono más agudo
    reg(f"tick{i}", nivel(pb(tk, PitchShift(i * 1.0)), -24 + i * 0.25), [TICK], f"pitch +{i} st (escala que sube con el contador)")
OK = f"{U}/UIClick_CONFIRM-Enter_B00M_CUDS.wav"
reg("listo", nivel(pb(toma(OK, 1), HighpassFilter(200), Reverb(0.35, 0.5, 0.18, 0.9, 1.0), cola=0.4), -18), [OK], "HP 200 Hz, reverb corta")
POP = f"{U}/UIMvmt_POP UP-Short Appearance_B00M_CUDS.wav"
for i in range(4): reg(f"pop{i}", nivel(pb(toma(POP, i), HighpassFilter(300)), -24), [POP], "HP 300 Hz")
ZIP = f"{M}/WHSH_WHOOSH SMALL-Flicker Zip_B00M_MATTER.wav"
reg("zip0", nivel(pb(toma(ZIP, 0), HighpassFilter(200), LowpassFilter(10000)), -21), [ZIP], "HP 200 Hz, LP 10 kHz (es el clip 'Whoosh' de la línea de tiempo)")
SUAVES = {"suave_blow": (f"{U}/UIMvmt_WHOOSH NEUTRAL -Soft Blow_B00M_CUDS.wav", 2), "suave_swoop": (f"{U}/UIMvmt_WHOOSH POSITIVE-Swift Swoop_B00M_CUDS.wav", 1),
          "suave_slide": (f"{U}/UIMvmt_WHOOSH NEUTRAL -Slippery Slide_B00M_CUDS.wav", 0), "suave_rush": (f"{U}/UIMvmt_WHOOSH NEUTRAL-Swiftrush_B00M_CUDS.wav", 1)}
for k, (p_, v) in SUAVES.items(): reg(k, nivel(pb(toma(p_, v), HighpassFilter(160), LowpassFilter(11000)), -20), [p_], "whoosh suave: HP 160 Hz, LP 11 kHz")

# 3 · escucha: el sonido analizado tal cual sale del banco (solo nivel)
orig = reg("original", nivel(pb(toma(TONAL, 0), HighpassFilter(30)), -14), [TONAL], "sin procesar (solo nivel), es el que Claude analiza")
for i in range(4): reg(f"dato{i}", nivel(pb(toma(TACKY, i), HighpassFilter(400), PitchShift([0, 3, 5, 7][i])), -22), [TACKY], f"HP 400 Hz, pitch +{[0,3,5,7][i]} st")

# 4 · edita (las cuatro versiones del mismo sonido)
v_rev = orig[::-1][-int(1.15 * SR):]; v_rev = nivel(v_rev, -14)
reg("v_reverse", v_rev, [TONAL], "REVERSE (últimos 1,15 s del sonido invertido)")
v_pitch = nivel(largo(pb(orig, PitchShift(-7)), 1.25), -14)
reg("v_pitch", v_pitch, [TONAL], "PITCH −7 semitonos")
v_rev2 = pb(orig, HighpassFilter(180), PeakFilter(2500, 4, 0.8), HighShelfFilter(9000, 4), Reverb(0.85, 0.35, 0.33, 0.75, 0.9),
            Delay(B / 2, 0.25, 0.18), cola=1.6)
v_rev2 = nivel(largo(v_rev2, 1.45, 0.35), -14)
reg("v_reverb", v_rev2, [TONAL], "EQ (HP 180 Hz, +4 dB a 2,5 kHz, +4 dB agudos) + reverb sala 0,85 + eco a 1/8 de pulso")
v_capas = capas(nivel(pb(orig, PitchShift(-3), LowShelfFilter(120, 3)), -16), sub_db=-16, brillo_db=-22)
v_capas = nivel(v_capas, -13)
reg("v_capas", v_capas, [TONAL, SUB, BRILLO], "CAPAS: el original a −3 st + sub + brillo; compresión 3:1; limitador")
CLICK = f"{U}/UIClick_CLICK-Classic_B00M_CUDS.wav"
for i in range(4): reg(f"chip{i}", nivel(pb(toma(CLICK, i), HighpassFilter(500)), -23), [CLICK], "HP 500 Hz")

# 5 · línea de tiempo: el pulso se arma con golpes del banco
KICK = f"{C}/Drum One Shots/Kicks/Cymatics - Kick (Era).wav"; SNAP = f"{C}/Drum One Shots/Snaps/Cymatics - Snap (Bite).wav"
HAT = f"{C}/Drum One Shots/Hihats/Cymatics - Hihat (Mint).wav"
reg("bombo", nivel(pb(toma(KICK, kit=False), HighpassFilter(30), Compressor(-12, 3, 1, 80)), -15), [KICK], "HP 30 Hz, compresión 3:1")
reg("chasquido", nivel(pb(toma(SNAP, kit=False), HighpassFilter(300), Reverb(0.3, 0.6, 0.2, 0.9, 1.0), cola=0.3), -19), [SNAP], "HP 300 Hz, reverb corta")
reg("platillo", nivel(pb(toma(HAT, kit=False), HighpassFilter(6000)), -26), [HAT], "HP 6 kHz")
RISER2 = f"{C}/FX/Risers/Cymatics - Riser (LaserBeam) - 132 BPM.wav"
r2 = pb(toma(RISER2, kit=False), HighpassFilter(250), LowpassFilter(7000)); pk2 = pico_idx(r2[:int(17.5 * SR)])
r2 = r2[max(0, pk2 - int(2.6 * SR)):pk2]; r2 = nivel(r2, -24); r2[:int(1.2 * SR)] *= np.linspace(0, 1, int(1.2 * SR))[:, None] ** 2
reg("riser2", r2, [RISER2], "recorte de 2,6 s hasta el pico; HP 250 Hz, LP 7 kHz; fundido de entrada")
for i in range(6): reg(f"encajeT{i}", nivel(pb(toma(ALIGN, i % 4), HighpassFilter(300), PitchShift([0, 2, 4, 5, 7, 9][i])), -22), [ALIGN], f"HP 300 Hz, pitch +{[0,2,4,5,7,9][i]} st")
SWOOSH = f"{M}/WHSH_WHOOSH MEDIUM-Diffused Air_B00M_MATTER.wav"
reg("aire", nivel(pb(toma(SWOOSH, 1), HighpassFilter(120), LowpassFilter(9000)), -20), [SWOOSH], "whoosh de aire: HP 120 Hz, LP 9 kHz")

# 6 · cierre
PING = f"{U}/UIMvmt_POP UP-Upfront_B00M_CUDS.wav"
pg = nivel(pb(toma(PING, 1), HighpassFilter(250), Reverb(0.35, 0.5, 0.15, 0.9, 1.0), cola=0.4), -20)
reg("ping", pg, [PING], "pop del texto: HP 250 Hz, reverb corta")

# ---------------------------------------------------------------- partitura
t0 = 0.0
CUES = []   # (t, sonido, ancla, db, pan, grupo, nota)
def c(t, s, ancla="inicio", db=0, p=0.0, g="fx", nota=""): CUES.append((round(t, 4), s, ancla, db, p, g, nota))
# gancho
c(0.03, "golpeA", db=0, g="golpes", nota="OYE")
c(1.333, "swell", "fin", db=0, g="fx", nota="crece hasta EDITA")
c(1.333, "golpeB", db=0, g="golpes", nota="EDITA")
c(2.20, "suave_blow", "pico", db=-1, p=-0.3, nota="whip a ACOMODA")
for i, t in enumerate([2.667, 2.889, 3.111]): c(t, f"encaje{i}", db=0, p=[-0.35, 0, 0.35][i], g="ui", nota="clip encaja")
c(4.0, "riser1", "fin", db=0, nota="sube al banco")
c(4.0, "whooshLuz", "pico", db=-3, nota="entra el muro")
# banco
c(4.0, "caeBanco", db=-1, g="golpes", nota="muro de ondas")
c(4.15, "datos", db=0, nota="el banco corre")
for i in range(14): c(4.25 + 1.65 * (1 - (1 - i / 13) ** 1.6), f"tick{i}", db=0, p=(-0.3 if i % 2 else 0.3), g="ui", nota="contador")
c(6.0, "listo", db=0, g="ui", nota="total del banco")
for i in range(8): c(6.6 + i * 0.12, f"pop{i % 4}", db=-2, p=-0.4 + i * 0.11, g="ui", nota="categoría")
c(8.55, "suave_swoop", "pico", db=0, nota="entra a un sonido")
# escucha
c(9.0, "original", db=0, g="golpes", nota="Claude oye el impacto")
for i in range(4): c(11.0 + i * 0.333, f"dato{i}", db=0, p=0.2, g="ui", nota="dato del análisis")
c(12.55, "suave_slide", "pico", db=-1, nota="pasa a edición")
# edita
for i, t in enumerate([12.85, 14.15, 15.45, 16.75]): c(t, f"chip{i}", db=0, p=0.25, g="ui", nota="se activa el efecto")
c(13.0, "v_reverse", db=0, g="golpes", nota="REVERSE")
c(14.30, "v_pitch", db=0, g="golpes", nota="PITCH −7")
c(15.60, "v_reverb", db=0, g="golpes", nota="EQ + REVERB")
c(16.90, "v_capas", db=0, g="golpes", nota="CAPAS")
c(18.0, "aire", "pico", db=0, nota="whip a la línea de tiempo")
c(17.98, "suave_rush", "pico", db=-6, p=0.3, nota="capa del whip")
# línea de tiempo: llegan los clips…
for i in range(6): c(18.25 + i * 0.18, f"encajeT{i}", db=0, p=-0.4 + i * 0.16, g="ui", nota="clip encaja en su pista")
# (el ritmo lo toca ahora la música: sus golpes se exportan a datos.js y son las notas que se dibujan)
c(24.667, "riser2", "fin", db=0, nota="sube al cierre")
c(23.95, "zip0", "pico", db=-3, nota="cámara sale de la línea")
# cierre
c(24.667, "v_capas", db=2, g="golpes", nota="DROP: el sonido que Claude diseñó")
c(26.0, "ping", db=0, p=0.15, nota="Comenta BIZZFX")

# ---------------------------------------------------------------- render
n = int(DUR * SR); grupos = {}; colocados = []
for t, s, ancla, db, p, g, nota in CUES:
    y = F[s][0]
    a = {"inicio": ataque(y), "pico": pico_idx(y), "fin": len(y), "cero": 0}[ancla]
    i0 = int(round(t * SR)) - a; y = pan(y, p) * 10 ** (db / 20)
    if g not in grupos: grupos[g] = np.zeros((n, 2), "float32")
    a0, b0 = max(0, i0), min(n, i0 + len(y)); grupos[g][a0:b0] += y[a0 - i0:b0 - i0]
    colocados.append(dict(t=t, sonido=s, inicio=round(i0 / SR, 4), dur=round(len(y) / SR, 3), grupo=g, nota=nota))

# balance de grupos y bus maestro
GAN = {"golpes": 0, "fx": 0, "ui": 0, "musica": 0}
# música (interludio 18,0–30,0) con ducking: baja cuando suenan los efectos (golpes, fx, ui), hasta −6 dB
import musica as MUS
mus, pistas_mus = MUS.componer()
sfx = sum(grupos[g] for g in ("golpes", "fx", "ui")).mean(1)
env = np.sqrt(np.convolve(sfx ** 2, np.ones(480) / 480, "same") + 1e-12); edb = 20 * np.log10(env)
red = np.clip((edb + 42) / 18, 0, 1)
g_ = np.empty_like(red); x = 0.0; at = np.exp(-1 / (0.005 * SR)); rl = np.exp(-1 / (0.220 * SR))
for i in range(0, len(red), 48):
    h = red[i]; x = at * x + (1 - at) * h if h > x else rl * x + (1 - rl) * h; g_[i:i + 48] = x
prof = np.full(n, 3.5); prof[int(24.6 * SR):int(30 * SR)] = 1.5          # en el drop la música casi no se agacha: el golpe y la banda pegan juntos
grupos["musica"] = mus * (10 ** (-prof * g_ / 20))[:, None]
os.makedirs(f"{AQUI}/salida/stems", exist_ok=True)
for k, y in pistas_mus.items(): sf.write(f"{AQUI}/salida/stems/musica_{k}.wav", y, SR, subtype="PCM_24")
mix = np.zeros((n, 2), "float32")
for g, y in grupos.items():
    y = y * 10 ** (GAN[g] / 20); sf.write(f"{AQUI}/salida/stems/{g}.wav", y, SR, subtype="PCM_24"); mix += y
mix = pb(mix, HighpassFilter(25), Compressor(-20, 1.8, 15, 200))

def tp(y): return 20 * np.log10(np.abs(resample_poly(y, 4, 1, axis=0)).max() + 1e-12)
med = pyln.Meter(SR)
th = -1.6
for _ in range(12):
    g = -14.0 - med.integrated_loudness(mix); m2 = mix * 10 ** (g / 20)
    m2 = pb(m2, Limiter(th, 60))
    m2 *= 10 ** ((-14.0 - med.integrated_loudness(m2)) / 20)
    if tp(m2) <= -1.05: break
    th -= 0.5
mix = m2
if tp(mix) > -1.05: mix *= 10 ** ((-1.05 - tp(mix)) / 20)
sf.write(f"{AQUI}/salida/audio_final.wav", mix, SR, subtype="PCM_24")
print(f"mezcla: {med.integrated_loudness(mix):.2f} LUFS · pico real {tp(mix):.2f} dBTP · pico muestra {20*np.log10(np.abs(mix).max()):.2f} dBFS · limitador {th:.1f}")

# ---------------------------------------------------------------- datos para el video (salen de lo que suena)
def onda(y, k, rms=False):
    m = y.mean(1); L = len(m) // k * k; m = m[:L].reshape(k, -1)
    return [round(float(v), 4) for v in (np.sqrt((m ** 2).mean(1)) if rms else np.abs(m).max(1))]

def onda_mm(y, k):          # mínimo/máximo por columna (para la onda de detalle)
    m = y.mean(1); L = len(m) // k * k; m = m[:L].reshape(k, -1); return [round(float(v), 4) for v in m.max(1)], [round(float(v), 4) for v in m.min(1)]

D = {"pulso": B, "cues": colocados}
# formas de onda de cada sonido que se ve (normalizadas al mismo pico para comparar antes/después con escala común)
ref = max(np.abs(F[s][0]).max() for s in ("original", "v_reverse", "v_pitch", "v_reverb", "v_capas"))
D["edita"] = {}
for s in ("original", "v_reverse", "v_pitch", "v_reverb", "v_capas"):
    y = F[s][0]; y2 = np.zeros((int(1.9 * SR), 2), "float32"); y2[:min(len(y), len(y2))] = y[:len(y2)]
    mx, mn = onda_mm(y2 / ref, 220); D["edita"][s] = {"max": mx, "min": mn, "dur": round(len(y) / SR, 3)}
for s in ("golpeA", "golpeB", "caeBanco"):
    y = F[s][0][:int(1.6 * SR)]; mx, mn = onda_mm(y / np.abs(y).max(), 160); D[s] = {"max": mx, "min": mn, "dur": round(len(F[s][0]) / SR, 3)}
for s in ("riser2", "aire", "encajeT0", "zip0"):
    y = F[s][0]; D.setdefault("clips", {})[s] = {"onda": onda(y / np.abs(y).max(), 40), "dur": round(len(y) / SR, 3)}

# análisis del sonido "original" (lo que Claude escucha)
y = F["original"][0]; m = y.mean(1); a = np.abs(m)
pk_i = int(np.argmax(a)); att_i = int(np.argmax(a > a.max() * 0.1)); att_end = int(np.argmax(a > a.max() * 0.9))
env = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same")); thr = env.max() * 10 ** (-50 / 20)
fin_i = len(env) - int(np.argmax(env[::-1] > thr))
seg = m[int(0.08 * SR):int(0.9 * SR)]; sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 1 << 17)); fr = np.fft.rfftfreq(1 << 17, 1 / SR)
band = (fr > 50) & (fr < 1500); f0 = float(fr[band][np.argmax(sp[band])])
nn = round(12 * np.log2(f0 / 440) + 69); nota = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"][nn % 12] + str(nn // 12 - 1)
raw = toma(TONAL, 0)   # pico del archivo original (dBFS), antes del nivel de mezcla
D["analisis"] = {"ataque_ms": round((att_end - att_i) / SR * 1000, 1), "t_ataque": round(att_end / SR, 3), "t_pico": round(pk_i / SR, 3),
                 "pico_dbfs": round(20 * np.log10(np.abs(raw).max()), 1), "duracion": round(fin_i / SR, 2), "f0": round(f0, 1), "nota": nota,
                 "centroide": round(float((sp * fr).sum() / sp.sum()))}
# espectrograma: 96 columnas × 40 bandas logarítmicas (60 Hz–16 kHz), en dB normalizados 0–1
L = min(len(m), int(1.9 * SR)); hop = L // 96; win = 4096; bordes = np.geomspace(60, 16000, 41)
fr2 = np.fft.rfftfreq(win, 1 / SR); cols = []
for k in range(96):
    s0 = k * hop; fr_ = m[s0:s0 + win]
    if len(fr_) < win: fr_ = np.pad(fr_, (0, win - len(fr_)))
    ps = np.abs(np.fft.rfft(fr_ * np.hanning(win))) ** 2
    cols.append([float(ps[(fr2 >= bordes[j]) & (fr2 < bordes[j + 1])].mean() + 1e-12) for j in range(40)])
E = 10 * np.log10(np.nan_to_num(np.array(cols), nan=1e-12) + 1e-12); E = np.clip((E - (E.max() - 70)) / 70, 0, 1)
D["espectro"] = [[round(float(v), 2) for v in col] for col in E]
# medidor: RMS por fotograma de la mezcla final, L y R, en dBFS
fr_n = int(DUR * FPS); hs = SR // FPS
D["medidor"] = [[round(float(20 * np.log10(np.sqrt((mix[i * hs:(i + 1) * hs, ch] ** 2).mean()) + 1e-9)), 1) for ch in (0, 1)] for i in range(fr_n)]
mx, mn = onda_mm(mix / np.abs(mix).max(), 300); D["mezcla"] = {"max": mx, "min": mn}
D["groove"] = MUS.componer.eventos
D["meta"] = {"lufs": round(med.integrated_loudness(mix), 1), "tp": round(tp(mix), 1), "sonidos_usados": len({s for _, s, *_ in CUES}), "cues": len(CUES)}
# banco
cat = json.load(open(f"{AQUI}/banco/catalogo.json"))
D["banco"] = {"total": cat["total"], "por_categoria": cat["por_categoria"],
              "muro": [{"n": s["nombre"], "c": s["categoria"], "o": [round(v, 2) for v in s["onda"][::2]]} for s in cat["sonidos"]]}
el = next(i for i, s in enumerate(cat["sonidos"]) if s["origen"] == TONAL)
D["banco"]["elegido"] = {"i": el, "id": cat["sonidos"][el]["id"], "nombre": cat["sonidos"][el]["nombre"]}
open(f"{AQUI}/datos.js", "w").write("window.D = " + json.dumps(D, ensure_ascii=False, separators=(",", ":"), default=float) + ";\n")
json.dump({"efectos": {k: {"rutas": v[1], "proceso": v[2]} for k, v in F.items() if k in {q[1] for q in CUES}}, "musica": MUS.FUENTES}, open(f"{AQUI}/salida/sonidos_usados.json", "w"), ensure_ascii=False, indent=1, default=float)
json.dump(colocados, open(f"{AQUI}/salida/cues.json", "w"), ensure_ascii=False, indent=1, default=float)
print("análisis:", D["analisis"]); print("cues:", len(CUES), "· sonidos:", len(F))
