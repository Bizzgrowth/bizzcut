#!/usr/bin/env python3
"""Control de calidad del sonido (sin oír): lo que Jonathan rechazó, medido.

  .venv/bin/python calidad.py banco                        # cada one-shot del banco
  .venv/bin/python calidad.py mezcla pista.wav [cues.json]  # una pista mezclada (y su sincronía con las cues)

Banco: SECO (sin ecos ni cola de reverb), UN SOLO SONIDO por archivo, sin clipping, sin graves de "golpe de mesa",
sin agudos de aliasing (>15 kHz), fundidos limpios, sin DC, movimiento = flick (pico al principio y sin silbido)
y ningún sonido de librería repetido en dos tipos.
Mezcla: pico real ≤ -1,5 dBTP, sin clipping, ningún tramo de 3 s por encima de -20 LUFS (debajo de una voz), sin aliasing, densidad
razonable y sonidos anclados al fotograma (desfase entre la cue y el pico del sonido).
Sale con código 1 si algo falla (sirve antes de entregar).
"""
import glob, json, os, sys
import numpy as np
import soundfile as sf
import pyloudnorm as pyln
from secos import analizar

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from motor_sonido import BANCO, SR, TEXTURA_APROBADA, TECHO_DBTP, pico_real, resolver, ralear   # noqa: E402

GRAVES_MAX = {"clic": 5, "tecla": 8, "tic": 5, "linea": 5, "aterriza": 40, "pose": 25}   # % de energía < 300 Hz
GRAVES_DEFECTO = 15
AGUDOS_MAX = -15        # dB de energía por encima de 15 kHz (más = "pica" o chirría). El hook aprobado da -18 dB.
CORTO_MAX = -20         # LUFS de corto plazo (3 s) como máximo: los efectos van debajo de una voz de ~-16 LUFS
DENSIDAD_MAX = 8        # sonidos sueltos por segundo (sin contar series diseñadas); más es ametralladora


def golpes(y):
    """Sonidos separados dentro de un archivo: la envolvente (10 ms) cae por debajo de -30 dB del pico durante ≥8 ms
    y vuelve a subir por encima de -15 dB. Las ondulaciones naturales de una burbuja no cuentan."""
    env = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, "same")) + 1e-9
    db = 20 * np.log10(env / env.max())
    n, abajo, bajo = 0, True, 0
    for v in db:
        if v < -30:
            bajo += 1
            if bajo >= int(0.008 * SR):
                abajo = True
        else:
            bajo = 0
        if abajo and v > -15:
            n += 1; abajo = False
    return n


def espectro(y):
    S = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; f = np.fft.rfftfreq(len(y), 1 / SR)
    return S, f


def prueba_remuestreo():
    """El cambio de tono del mezclador tiene que ser soxr: un tono de 9 kHz subido 2 semitonos no puede dejar imágenes
    (aliasing = "raspado"). Con interpolación lineal aparecen a -30/-40 dB; con soxr quedan por debajo de -90 dB."""
    import librosa
    t = np.arange(SR // 2) / SR; y = (0.5 * np.sin(2 * np.pi * 9000 * t)).astype(np.float32)
    f2 = 2 ** (2 / 12)
    z = librosa.resample(y, orig_sr=int(SR * f2), target_sr=SR, res_type="soxr_hq")
    S, f = espectro(z[2000:-2000]); objetivo = 9000 * f2
    fuera = S[np.abs(f - objetivo) > 300].sum() / S.sum()
    db = 10 * np.log10(fuera + 1e-15)
    fuente = open(os.path.join(AQUI, "motor_sonido.py")).read()
    lineal = "linear" in fuente or "np.interp" in fuente
    ok = db < -60 and not lineal
    print(f"{'ok   ' if ok else 'FALLA'} remuestreo de tono: energía fuera del tono {db:.0f} dB{' · el mezclador usa interpolación lineal' if lineal else ''}")
    return 0 if ok else 1


def revisar_banco():
    origen = json.load(open(os.path.join(BANCO, "ORIGEN.json")))
    fallos, filas = 0, []
    for p in sorted(glob.glob(os.path.join(BANCO, "*.wav"))):
        nombre = os.path.basename(p)[:-4]; tipo = nombre.rsplit("_", 1)[0]
        y, sr = sf.read(p, dtype="float32")
        if y.ndim > 1:
            y = y.mean(1)
        S, f = espectro(y)
        graves = S[f < 300].sum() / S.sum() * 100
        agudos = 10 * np.log10(S[f > 15000].sum() / S.sum() + 1e-12)
        pico = 20 * np.log10(np.abs(y).max() + 1e-12)
        mal = []
        if nombre != "teclado_cama":
            t30, t50, ecos = analizar(y, sr)
            g = golpes(y)
            if ecos:
                mal.append(f"ecos={ecos}")
            if t50 > 450:
                mal.append(f"cola {t50:.0f} ms")
            if g != 1 and tipo not in TEXTURA_APROBADA:
                mal.append(f"{g} sonidos")
            if graves > GRAVES_MAX.get(tipo, GRAVES_DEFECTO):
                mal.append(f"graves {graves:.0f}%")
            if abs(y[0]) > 0.003 or abs(y[-1]) > 0.003:
                mal.append("sin fundido")
            if tipo in ("whip", "whoosh"):
                env = np.abs(y); ip = int(np.argmax(np.convolve(env, np.ones(96) / 96, "same")))
                if ip > len(y) * 0.25:
                    mal.append("swell (pico tarde)")
                Sd = 20 * np.log10(np.sqrt(S[(f > 200) & (f < 16000)]) + 1e-12)
                if Sd.max() - np.median(Sd) > 25:
                    mal.append("silba")
            extra = f"{len(y) / SR * 1000:4.0f} ms · -50 dB en {t50:4.0f} ms · ecos {ecos} · sonidos {g}"
        else:
            extra = f"{len(y) / SR:4.1f} s de cama continua"
        if pico > -1.0:
            mal.append(f"pico {pico:.1f} dBFS")
        if agudos > AGUDOS_MAX:
            mal.append(f"pica: >15 kHz {agudos:.0f} dB")
        if abs(float(y.mean())) > 1e-3:
            mal.append("DC")
        fallos += bool(mal)
        filas.append(f"{'FALLA' if mal else 'ok   '} {nombre:14s} {extra} · graves {graves:4.1f}% · >15k {agudos:4.0f} dB · pico {pico:5.1f}  {' · '.join(mal)}")
    usados = {}
    for k, o in origen.items():
        usados.setdefault(o, set()).add(k.rsplit("_", 1)[0])
    rep = {o: t for o, t in usados.items() if len(t) > 1}
    print("\n".join(filas))
    if rep:
        fallos += 1
        print("FALLA mismo sonido en dos tipos:", rep)
    print(f"\nbanco: {len(filas)} archivos · {fallos} con problemas")
    return fallos


def revisar_mezcla(wav, cues_json=None):
    st, sr = sf.read(wav, dtype="float32", always_2d=True)
    st = st.T
    tp = pico_real(st); pk = 20 * np.log10(np.abs(st).max() + 1e-12)
    med = pyln.Meter(sr)
    lufs = med.integrated_loudness(st.T)
    # sonoridad de corto plazo (ventanas de 3 s): con ganancia fija una escena con pocos sonidos da un integrado bajo y está
    # bien; lo que no puede pasar es que un tramo suba hasta competir con la voz (~-16 LUFS)
    w, h = 3 * sr, sr // 2
    corto = max((med.integrated_loudness(st[:, i:i + w].T) for i in range(0, max(1, st.shape[1] - w), h)), default=-70)
    m = st.mean(0); S, f = espectro(m)
    agudos = 10 * np.log10(S[f > 16000].sum() / S.sum() + 1e-12)
    env = np.sqrt(np.convolve(m ** 2, np.ones(240) / 240, "same")) + 1e-9
    import librosa
    on = librosa.onset.onset_detect(y=m, sr=sr, units="time", delta=0.2)
    dens = max((np.sum((on >= t) & (on < t + 1)) for t in np.arange(0, len(m) / sr, 0.25)), default=0)
    mal = []
    if tp > TECHO_DBTP + 0.1:
        mal.append(f"pico real {tp:.1f} dBTP")
    if pk >= -0.1:
        mal.append("clipping")
    if corto > CORTO_MAX:
        mal.append(f"un tramo llega a {corto:.1f} LUFS (compite con la voz)")
    if cues_json:   # con la hoja de eventos se cuentan solo los sonidos sueltos: una serie diseñada (contador) no es ametralladora
        son, _, _ = resolver(json.load(open(cues_json)))
        son, _ = ralear(son)
        ts = np.array([s["t"] for s in son if not s.get("serie") and s["tipo"] != "teclado"])
        dens = max((int(np.sum((ts >= t) & (ts < t + 1))) for t in np.arange(0, len(m) / sr, 0.25)), default=0)
    if agudos > AGUDOS_MAX:
        mal.append(f"agudos >16 kHz {agudos:.0f} dB (pica o aliasing)")
    if dens > DENSIDAD_MAX:
        mal.append(f"densidad {dens} golpes en 1 s (ametralladora)")
    if np.abs(st[:, :48]).max() > 0.01 or np.abs(st[:, -48:]).max() > 0.01:
        mal.append("sin fundido al inicio o al final")
    print(f"{'FALLA' if mal else 'ok   '} {os.path.basename(wav)} · {lufs:.1f} LUFS (máx 3 s: {corto:.1f}) · pico real {tp:.1f} dBTP · pico {pk:.1f} dBFS"
          f" · >16 kHz {agudos:.0f} dB · máx {dens} golpes/s  {' · '.join(mal)}")
    if cues_json:   # sincronía: el pico de cada sonido tiene que caer en su cue (el motor ancla al pico)
        des = []
        for s in son:
            if s["tipo"] == "teclado":
                continue
            a, b = int((s["t"] - 0.04) * sr), int((s["t"] + 0.04) * sr)
            if a < 0 or b > len(env):
                continue
            des.append((a + int(np.argmax(env[a:b]))) / sr - s["t"])
        if des:
            d = np.abs(des)
            bien = np.mean(d <= 1 / 30) * 100
            print(f"      sincronía: {len(des)} sonidos · desfase mediano {np.median(d) * 1000:.1f} ms · {bien:.0f}% dentro de un fotograma (33 ms)")
            if bien < 80:
                mal.append("sincronía")
    return int(bool(mal))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "banco":
        sys.exit(1 if revisar_banco() + prueba_remuestreo() else 0)
    elif a[0] == "mezcla":
        sys.exit(revisar_mezcla(a[1], a[2] if len(a) > 2 else None))
