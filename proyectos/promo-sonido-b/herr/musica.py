"""Música del promo BizzFX: interludio boom-bap funk SOLO en la escena "Lo acomoda" (18,0 → 30,0). Antes de 18,0 solo efectos.
Todo se toca como en una MPC con one-shots reales, en Mi bemol menor a 90 BPM con swing de 16avos (62 %):
batería en vivo cortada golpe a golpe (bombo, caja fuerte y ghost notes, hi-hats, toms y crash de una sesión multipista),
clap, snap, hat abierto, mano y rim encima; bajo eléctrico real nota a nota (notas largas y púas de 16avo, afinadas como sampler);
acordes de piano llevados a la tonalidad como gancho. Sin sintetizadores, sin 808, sin arpegios.
Compases: 0,667 + k·2,667 s.

  18,0–19,33  anacrusa: acorde de V (Bb) filtrado, hi-hat y ghost notes que crecen; el bajo entra con Bb→B→Eb
  19,33–22,0  GROOVE i–VI (Ebm | Cb): bombo en 1, "y" del 2 y 3; caja en 2 y 4 con clap; ghost notes; bajo sincopado con octava
  22,0–24,0   SUBIDA iv–V (Abm → Bb): sin bombo, redoble de caja que pasa a fusas con toms, bajo cromático en octavas, pasa-altos
  24,0–24,67  hueco de un tiempo (riser de efectos) con anacrusa de caja
  24,67–27,33 DROP (logo) i–VI–V: crash, clap doblado, snaps, hat abierto, bajo más movido y respuesta aguda del piano
  27,33–30,0  REMATE: golpe en la tónica, break con iv–V y botón final en 29,33 (bombo, caja, crash, bajo y piano en Ebm) que muere en 30,0
"""
import numpy as np
from pedalboard import LowShelfFilter as LowShelf, Pedalboard, time_stretch, HighpassFilter, LowpassFilter, Reverb, Compressor, Gain, PitchShift, HighShelfFilter
import soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt

SR = 48000; BPM = 90; BEAT = 60 / BPM; BAR = 4 * BEAT; T0 = BEAT; DUR = 30.0
L = "/media/dikay/Archivos/Samples & Pressets"
BANDA = f"{L}/Nine 8 Audio - Rock'n'Roll Empire 2/04 Rock n Roll Empire 2 Tempo 090 Ebmin"

def leer(p):
    y, sr = sf.read(p, dtype="float32", always_2d=True); y = y[:, :2]
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    if sr != SR: y = resample_poly(y, SR, sr, axis=0).astype("float32")
    return y

def a_tempo(p, bpm_origen, mult=1):
    """time-stretch del loop a 90 BPM (mult=2: el loop se toca a doble tiempo, 16avos)"""
    y = leer(p); f = BPM * mult / bpm_origen
    return time_stretch(y.T.copy(), SR, stretch_factor=f, high_quality=True).T.astype("float32")

def rms_db(y):
    return 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-12)

def nivel_rms(y, db):
    return (y * 10 ** ((db - rms_db(y)) / 20)).astype("float32")

def en_rejilla(loop, compases_loop, a, b, n):
    """coloca el loop (periódico) en la rejilla de compases de la música, entre a y b segundos"""
    per = int(round(compases_loop * BAR * SR)); out = np.zeros((n, 2), "float32")
    loop = loop[:per] if len(loop) >= per else np.pad(loop, ((0, per - len(loop)), (0, 0)))
    ia, ib = int(round(a * SR)), min(n, int(round(b * SR)))
    pos = (np.arange(ia, ib) - int(round(T0 * SR))) % per
    out[ia:ib] = loop[pos]
    return out

def rampa(n, puntos):
    """envolvente lineal por tramos: [(t, valor), …]"""
    t = np.arange(n) / SR; ts, vs = zip(*puntos); return np.interp(t, ts, vs).astype("float32")

def fundidos(y, a, b, fi=0.01, fo=0.02):
    n = len(y); g = np.zeros(n, "float32"); ia, ib = int(a * SR), min(n, int(b * SR)); g[ia:ib] = 1
    k = int(fi * SR); g[ia:ia + k] *= np.linspace(0, 1, k)
    k = int(fo * SR); g[max(ia, ib - k):ib] *= np.linspace(1, 0, ib - max(ia, ib - k))
    return y * g[:, None]

def filtro_variable(y, cortes, tipo="lowpass", bloque=0.05):
    """filtro que se mueve: se procesa por bloques con frecuencia de corte interpolada (fundido cruzado)"""
    n = len(y); out = np.zeros_like(y); h = int(bloque * SR); ventana = np.hanning(2 * h)[:, None]
    for s in range(-h, n, h):
        a, b = max(0, s), min(n, s + 2 * h)
        if b <= a: continue
        fc = float(np.interp((s + h) / SR, *zip(*cortes)))
        sos = butter(2, fc, tipo, fs=SR, output="sos")
        seg = sosfilt(sos, y[max(0, a - 4096):b], axis=0)[a - max(0, a - 4096):]
        out[a:b] += seg * ventana[a - s:b - s]
    return out.astype("float32")

# ---------------------------------------------------------------- sampler (todo se toca como en una MPC: one-shots reales)
CY = f"{L}/Cymatics x Henry Fong - Artist Pack/Drum One Shots"
KEYS = f"{L}/MOONBOY - Project Genesis/MOONBOY - Project Genesis Pt. 1/Key - One Shots"
ONE = {"clap": f"{CY}/Claps/Cymatics - Clap (Drummer).wav", "snap": f"{CY}/Snaps/Cymatics - Snap (Smile).wav",
       "ohat": f"{CY}/Open Hats/Cymatics - Open Hat (Brad).wav", "mano": f"{CY}/Percussion/Cymatics - Percussion (HandDrum).wav",
       "rim": f"{CY}/Rims/Cymatics - Rim (FullBody).wav",
       "p_Dmin": f"{KEYS}/MOONBOY - Genesis Piano One Shot - Dmin.wav", "p_CMaj": f"{KEYS}/MOONBOY - Genesis Piano One Shot - CMaj.wav",
       "p_Gmin": f"{KEYS}/MOONBOY - Genesis Piano One Shot - Gmin.wav", "p_C7sus4": f"{KEYS}/MOONBOY - Genesis Piano One Shot - C7sus4.wav"}
FUENTES = {**{k: f"{BANDA}/04 {k}.wav" for k in ("Kick", "Snare", "HiHats", "Cymbals", "Tom 1", "Tom 2", "Tom 3 and 4", "Bass")}, **ONE}
S16 = BEAT / 4; SWING = 0.62                      # 16avos con swing (62 %): el 16avo par se atrasa ~1 fotograma

def onsets(y, umbral=0.08, sep=0.09):
    m = np.abs(y).mean(1); w = int(0.004 * SR); e = np.convolve(m, np.ones(w) / w, "same"); out, last = [], -10 ** 9
    for i in range(0, len(e), int(0.002 * SR)):
        if e[i] > umbral * e.max() and e[i] > 2.0 * e[max(0, i - int(0.02 * SR))] and i - last > sep * SR: out.append(i); last = i
    return out

def corte(y, i, largo, fo=0.03):
    a = max(0, i - int(0.003 * SR)); z = y[a:a + int(largo * SR)].copy(); k = min(len(z), int(fo * SR))
    z[-k:] *= np.linspace(1, 0, k)[:, None] ** 2; return z

def tono(y, st):
    """repitch de sampler (cambia la duración, como una MPC)"""
    if abs(st) < 1e-6: return y
    r = 2 ** (st / 12); return resample_poly(y, 1000, int(round(1000 * r)), axis=0).astype("float32")

def golpes_de(stem, n=1, largo=0.35, cual="mediano"):
    y = leer(FUENTES[stem]); on = onsets(y); pk = [np.abs(y[i:i + int(0.03 * SR)]).max() for i in on]
    orden = np.argsort(pk); idx = {"mediano": orden[len(orden) // 2:len(orden) // 2 + n], "fuerte": orden[::-1][:n], "suave": orden[:n]}[cual]
    return [corte(y, on[j], largo) for j in idx]

def componer():
    """Interludio de "Lo acomoda" (18,0 → 30,0): boom-bap funk en Mi bemol menor a 90 BPM con swing.
    Batería en vivo cortada en one-shots (bombo, caja con ghost notes, hi-hats, toms), clap y snap encima,
    bajo eléctrico real tocado nota a nota (sincopado, octavas y notas de paso) y acordes de piano como gancho.
    Progresión: i–VI (groove) · iv–V (subida) · i–VI–V (drop) · remate V→i."""
    n = int(DUR * SR); P = {}; EV = []
    def pon(pista, t, y, db=0.0, pan=0.0, nota=None):
        if t < 0 or t >= DUR: return
        g = 10 ** (db / 20); L_, R_ = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
        if pista not in P: P[pista] = np.zeros((n, 2), "float32")
        i = int(round(t * SR)); m = min(len(y), n - i); P[pista][i:i + m] += y[:m] * g * np.array([L_, R_], "float32")
        if nota is not None: EV.append([round(t, 4), pista, nota])
    def paso(t0, k): return t0 + k * S16 + (2 * (SWING - 0.5) * S16 if k % 2 else 0)
    # ---- kit
    kick = golpes_de("Kick", 1, 0.45, "fuerte")[0]; kick = Pedalboard([HighpassFilter(35), LowShelf(80, 3)])(kick.T, SR).T
    sn = golpes_de("Snare", 1, 0.5, "fuerte")[0]; ghost = Pedalboard([LowpassFilter(5000)])(golpes_de("Snare", 1, 0.25, "suave")[0].T, SR).T
    hats = golpes_de("HiHats", 2, 0.16, "mediano"); hats = [Pedalboard([HighpassFilter(5000)])(h.T, SR).T for h in hats]
    toms = [golpes_de(k, 1, 0.5, "fuerte")[0] for k in ("Tom 1", "Tom 2", "Tom 3 and 4")]
    crash = leer(FUENTES["Cymbals"]); crash = corte(crash, onsets(crash, 0.3)[0], 2.4, fo=1.2)
    clap, snap, ohat, mano, rim = (leer(ONE[k]) for k in ("clap", "snap", "ohat", "mano", "rim"))
    clap = Pedalboard([HighpassFilter(250), Reverb(0.3, 0.5, 0.12, 0.9, 1.0)])(np.pad(clap, ((0, SR // 3), (0, 0))).T, SR).T
    ohat = corte(Pedalboard([HighpassFilter(4000)])(ohat.T, SR).T, 0, 0.6, fo=0.3)
    # ---- bajo: notas reales del bajo eléctrico de la sesión (largas y púas de 16avo), afinadas como sampler
    bj = leer(FUENTES["Bass"])
    LARGAS = {39: corte(bj, int(0.105 * SR), 0.9), 35: corte(bj, int(2.624 * SR), 1.0), 46: corte(bj, int(3.687 * SR), 1.2)}
    PUA = corte(bj, int(1.013 * SR), 0.105, fo=0.02); PUA_N = 42
    def bajo(nota, pasos):
        dur = pasos * S16
        if dur <= S16 * 1.2: y = tono(PUA, nota - PUA_N)
        else: base = min(LARGAS, key=lambda b: abs(b - nota)); y = tono(LARGAS[base], nota - base)
        return corte(y, 0, min(len(y) / SR, dur * (0.97 if pasos > 1 else 0.9)), fo=0.025)
    # ---- piano: acordes llevados a Mi bemol menor
    pcache = {}
    def piano(acorde, largo=None):
        src, st = {"Ebm": ("p_Dmin", 1), "Cb": ("p_CMaj", -1), "Abm": ("p_Gmin", 1), "Bb": ("p_CMaj", -2), "Eb7sus": ("p_C7sus4", 3)}[acorde]
        if (acorde, largo) not in pcache:
            y = tono(leer(ONE[src]), st); y = Pedalboard([HighpassFilter(160), LowpassFilter(9000)])(y.T, SR).T
            pcache[(acorde, largo)] = corte(y, 0, min(len(y) / SR, largo), fo=0.06) if largo else y
        return pcache[(acorde, largo)]
    E2, Gb2, Ab2, Bb2, B1, Db2, D2, Eb3, Db3, Bb1, Ab1, A1, A2, B2, C2 = 39, 42, 44, 46, 35, 37, 38, 51, 49, 34, 32, 33, 45, 47, 36

    def bateria(t0, pasos=16, kick_p=(0, 6, 10), lleno=False):
        for k in range(pasos):
            t = paso(t0, k)
            if k in kick_p: pon("bombo", t, kick, -1 if k == 0 else -3, nota="bombo")
            if k in (4, 12): pon("caja", t, sn, 0, nota="caja"); pon("caja", t, clap, -5, 0.1)
            if k in (2, 7, 9, 15) or (lleno and k in (11, 14)): pon("caja", t, ghost, -15 if k != 15 else -12, -0.1, nota="ghost")
            if k % 2 == 0 or k in (7, 13) or lleno:
                acento = k % 4 == 2
                pon("hat", t, hats[k % 2], -6 if acento else (-14 if k % 2 else -10), 0.3, nota="hat")
            if k in ((6, 14) if lleno else (14,)): pon("hat", t, ohat, -12, -0.25, nota="hat abierto")
            if k in (3, 11): pon("perc", t, mano, -14, -0.35)
            if lleno and k in (5, 13): pon("perc", t, snap, -12, 0.35)

    # 18,0 – 19,33  entrada (2 tiempos sobre el V): acorde de Bb filtrado, hat y ghost notes que crecen hacia el 1
    t0 = 18.0
    pon("piano", paso(t0, 0), piano("Bb"), -8, nota="Bb")
    pon("piano", paso(t0, 6), piano("Bb", 0.3), -10, nota="Bb")
    for k in range(8):
        pon("hat", paso(t0, k), hats[k % 2], -18 + k, 0.3)
        if k >= 4: pon("caja", paso(t0, k), ghost, -20 + (k - 4) * 2.5, -0.1)
    pon("bajo", paso(t0, 6), bajo(Bb1, 1), -3, nota="Bb1"); pon("bajo", paso(t0, 7), bajo(B1, 1), -5, nota="B1")   # nota de paso al Eb

    # 19,33 – 22,0  GROOVE · Ebm | Cb
    G = 19.333
    bateria(G)
    for k, nota, d in [(0, E2, 3), (3, Eb3, 1), (5, Gb2, 1), (6, Bb2, 2), (8, B1, 2), (10, B1, 1), (11, Db2, 1), (13, D2, 1), (14, E2, 1), (15, Gb2, 1)]:
        pon("bajo", paso(G, k), bajo(nota, d), 0 if d > 1 else -2, nota=str(nota))
    for k, ac, db in [(0, "Ebm", -9), (3, "Ebm", -6), (7, "Cb", -6), (10, "Cb", -8), (14, "Cb", -9)]:
        pon("piano", paso(G, k), piano(ac, 0.45), db, 0.15, nota=ac)

    # 22,0 – 24,0  SUBIDA (3 tiempos) · Abm → Bb: sin bombo, redoble de caja y toms que acelera, bajo cromático
    U = 22.0
    for k in range(12):
        t = paso(U, k); pon("caja", t, sn if k % 2 == 0 else ghost, -12 + k * 0.9, [-0.2, 0.2][k % 2], nota="redoble")
        if k >= 8: pon("caja", t + S16 / 2, ghost, -10 + (k - 8), 0, nota="redoble")
    for i, k in enumerate((8, 9, 10, 11)): pon("toms", paso(U, k), toms[min(2, i)], -6 + i, [-0.4, -0.15, 0.15, 0.4][i], nota="tom")
    for k, nota in enumerate([Ab1, Ab2, Ab1, Ab2, A1, A2, Bb1, Bb2, Bb1, Bb2, B1, B2]): pon("bajo", paso(U, k), bajo(nota, 1), -3 + k * 0.2, nota=str(nota))
    pon("piano", paso(U, 0), piano("Abm", 0.5), -7, nota="Abm"); pon("piano", paso(U, 3), piano("Abm", 0.3), -8, nota="Abm")
    pon("piano", paso(U, 6), piano("Bb"), -6, nota="Bb")
    pon("hat", paso(U, 0), ohat, -14, -0.25)
    # 24,0 – 24,67 hueco de un tiempo (solo el riser de los efectos) y una anacrusa de caja
    pon("caja", paso(24.0, 2), sn, -9, nota="anacrusa"); pon("caja", paso(24.0, 3), sn, -6, nota="anacrusa")

    # 24,67 – 27,33  DROP (logo) · Ebm | Cb · Bb: todo, con crash, clap doblado y el bajo más movido
    D = 24.667
    pon("platillos", D, crash, -4, -0.2, nota="crash")
    bateria(D, kick_p=(0, 6, 10, 11), lleno=True)
    for k, nota, d in [(0, E2, 2), (2, Eb3, 1), (3, Db3, 1), (5, Bb2, 1), (6, Gb2, 1), (7, E2, 1), (8, B1, 2), (10, B2, 1), (11, B1, 1),
                       (12, Bb1, 2), (14, Bb2, 1), (15, A2, 1)]:
        pon("bajo", paso(D, k), bajo(nota, d), 0 if d > 1 else -1.5, nota=str(nota))
    for k, ac, db in [(0, "Ebm", -6), (3, "Ebm", -5), (6, "Ebm", -8), (7, "Cb", -5), (10, "Cb", -6), (12, "Bb", -6), (14, "Bb", -7)]:
        pon("piano", paso(D, k), piano(ac, 0.45), db, 0.15, nota=ac)
    for k in (10, 11): pon("piano", paso(D, k), tono(piano("Cb", 0.25), 12), -12, -0.3, nota="gancho")    # respuesta aguda

    # 27,33 – 30,0  REMATE: golpe en la tónica, break de dos tiempos con el V, y botón final en 29,33 que muere en 30,0
    R = 27.333
    pon("bombo", R, kick, 0, nota="bombo"); pon("platillos", R, crash, -5, 0.2, nota="crash")
    pon("bajo", R, bajo(E2, 7), 0, nota=str(E2)); pon("piano", R, piano("Ebm"), -5, nota="Ebm")
    pon("hat", paso(R, 4), hats[0], -14, 0.3); pon("perc", paso(R, 6), rim, -12, -0.3, nota="rim")
    pon("piano", paso(R, 8), piano("Abm", 0.3), -7, nota="Abm"); pon("bajo", paso(R, 8), bajo(Ab1, 2), -2, nota=str(Ab1))
    pon("piano", paso(R, 11), piano("Bb", 0.3), -6, nota="Bb"); pon("bajo", paso(R, 11), bajo(Bb1, 1), -2, nota=str(Bb1))
    pon("caja", paso(R, 13), ghost, -12); pon("caja", paso(R, 14), sn, -8, nota="caja"); pon("caja", paso(R, 15), sn, -5, nota="caja")
    F_ = 29.333
    pon("bombo", F_, kick, 1, nota="bombo"); pon("caja", F_, sn, -1, nota="caja"); pon("caja", F_, clap, -3)
    pon("platillos", F_, crash, -3, nota="crash"); pon("bajo", F_, bajo(E2, 6), 1, nota=str(E2))
    pon("piano", F_, piano("Ebm"), -4, nota="Ebm"); pon("piano", F_, piano("Eb7sus"), -10, -0.2)

    # ---- mezcla de la banda
    pr = {"bombo": [HighpassFilter(30), Compressor(-14, 4, 2, 90)], "caja": [Compressor(-16, 3, 3, 80), Reverb(0.2, 0.6, 0.07, 1.0, 1.0)],
          "hat": [HighpassFilter(4500)], "perc": [HighpassFilter(200)], "toms": [Compressor(-16, 3, 5, 100)], "platillos": [HighpassFilter(300)],
          "bajo": [HighpassFilter(35), LowpassFilter(3500), Compressor(-18, 4, 5, 120)],
          "piano": [Compressor(-20, 2.5, 8, 150), Reverb(0.45, 0.5, 0.16, 0.9, 1.0)]}
    for k in P: P[k] = Pedalboard(pr.get(k, []))(P[k].T, SR).T.astype("float32")
    P["piano"] = filtro_variable(P["piano"], [(18.0, 1400), (19.2, 3500), (19.33, 16000), (30, 16000)], "lowpass")
    sub = [k for k in P if k not in ("caja", "toms")]                       # la subida se abre con un pasa-altos (menos la caja)
    for k in sub: P[k] = filtro_variable(P[k], [(21.9, 25), (22.0, 60), (23.9, 900), (24.0, 25), (30, 25)], "highpass")
    NIV = {"bombo": -14, "caja": -20, "hat": -24, "perc": -27, "toms": -20, "platillos": -24, "bajo": -16, "piano": -19}
    REF = {k: (19.333, 27.333) for k in P}; REF["toms"] = (22.0, 24.0)
    mus = np.zeros((n, 2), "float32")
    for k, y in P.items():
        a, b = (int(x * SR) for x in REF[k]); seg = y[a:b]; act = np.abs(seg).mean(1) > 1e-4
        r = 20 * np.log10(np.sqrt((seg[act] ** 2).mean()) + 1e-12) if act.any() else -120
        P[k] = y * 10 ** ((NIV[k] - r) / 20); mus += P[k]
    mus = Pedalboard([Compressor(-16, 2.5, 8, 120)])(mus.T, SR).T
    f = rampa(n, [(0, 1), (29.45, 1), (30.0, 0)]) ** 2; mus *= f[:, None]          # el botón final muere en 30,0
    componer.eventos = sorted(EV)
    return mus.astype("float32"), {k: v * f[:, None] for k, v in P.items()}

if __name__ == "__main__":
    m, p = componer(); sf.write("/tmp/bizzcut-tmp/musica_sola.wav", m, SR, subtype="PCM_24")
    print("ok", rms_db(m))
