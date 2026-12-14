#!/usr/bin/env python3
"""Catálogo real de BizzPop (opción C, v3): sonidos de editor de reels profesional (clics y UI limpios, pops de texto, whooshes
y swishes, reverse y risers cortos, impactos suaves para cortes, confirmaciones, percusión y foley). Nada sci-fi ni bélico, y
nada de juego ni caricatura (v3 quitó monedas, logros, boings, poofs, burbujas, dings de juego y jingles; ver FUERA).
Recorre las librerías del usuario SIN tocarlas y arma el producto en banco/BizzPop/: una carpeta por caso de uso,
cada toma en su propio WAV (48 kHz / 24 bit, recortado, pico a -1 dBFS) con nombre propio. Escribe además
banco/catalogo.json (con la ruta nueva y la de origen), banco/BizzPop/LEEME.md y datos/muro.js (el muro del video).
Uso: python proyectos/promo-sonido-c/catalogo.py"""
import os, glob, json, re, sys, shutil, unicodedata
import numpy as np, soundfile as sf
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__))
S = "/media/dikay/Archivos/Sounds"; SP = "/media/dikay/Archivos/Samples & Pressets"
CUI = f"{S}/Boom Library - Casual UI/Designed"
PZ = f"{S}/Epic.Stock.Media.Puzzle.Game.(SCENE)-DISCOVER/_(WAVs)_16-Bit"
BD = f"{S}/Epic.Stock.Media.Builder.Game.WAV-DISCOVER/_(WAVs)_16-Bit"
VG = f"{S}/Cymatics.Video.Game.Sample.Pack.Vol.1.WAV"
HF = f"{SP}/Cymatics x Henry Fong - Artist Pack"
MI = f"{SP}/Cymatics - Millenium Sample Pack"; SK = f"{SP}/Cymatics - Skin Future Sample Pack/Cymatics - Skin Sample Pack"
# (carpeta, expresión sobre el nombre, categoría, tipo)   · la primera regla que toca un archivo se lo queda
TRANSICIONES = [  # (carpeta, expresión): se exportan también al revés y sin agudos, listas para un corte
 (f"{HF}/Drum One Shots/Crashes", r"."), (f"{HF}/Drum One Shots/Rides", r"."), (f"{HF}/Drum One Shots/Open Hats", r"."),
 (f"{MI}/Drums - One Shots/Cymbals/**", r"Crash|Ride|Open"), (f"{HF}/FX/Impacts", r"Instant|Hook|About|Claps|Bang|Cave"),
 (f"{HF}/Drum One Shots/Claps", r"."), (f"{HF}/Drum One Shots/Toms", r"."),
]
REGLAS = [
 # --- Pops de texto
 (CUI, r"^UIMvmt_POP UP", "Pops de texto", "Pop"),
 (f"{PZ}/_(WAVs)_UI", r"UI_Pop", "Pops de texto", "Pop"),
 (f"{HF}/Drum One Shots/Percussion", r"\(Pop\)", "Pops de texto", "Pop"),
 # --- Impactos suaves (para cortes)
 (f"{HF}/FX/Impacts", r"Instant|Hook|About|Claps|Bang|Cave", "Impactos suaves", "Golpe de corte"),
 (f"{PZ}/_(WAVs)_Menu", r"Menu_Impact", "Impactos suaves", "Golpe corto"),
 (f"{PZ}/_(WAVs)_Organic_UI", r"Leather|Tile_Hit|Hollow", "Impactos suaves", "Golpe orgánico"),
 (f"{BD}/_(WAVs)_Tools", r"Hammer_Wood_Single", "Impactos suaves", "Golpe de madera"),
 (f"{BD}/_(WAVs)_UI", r"Bass_Tap", "Impactos suaves", "Bombo suave"),
 (f"{HF}/Foley", r"Thump|Punch", "Impactos suaves", "Golpe sordo"),
 # --- Clics y UI
 (CUI, r"^UIClick_CLICK-Shutter", "Clics y UI", "Obturador"), (CUI, r"^UIClick_CLICK", "Clics y UI", "Clic"),
 (f"{PZ}/_(WAVs)_Menu", r"Button|Click_Wood", "Clics y UI", "Clic"),
 (f"{PZ}/_(WAVs)_Organic_UI", r"Button|Place|Pipe|Tap|Wood", "Clics y UI", "Clic orgánico"),
 (f"{BD}/_(WAVs)_UI", r"Click|Tab|Button|Switch_(Tiny|Sliding|\d)|Slot", "Clics y UI", "Clic"),
 (f"{PZ}/_(WAVs)_Movement", r"Lock_(Small|Medium)", "Clics y UI", "Encaje"),
 # --- Notificaciones
 (CUI, r"^UIClick_CONFIRM", "Notificaciones", "Confirmación"),
 (CUI, r"^UIMisc_DENY", "Notificaciones", "Error"),
 # --- Whooshes y swishes
 (CUI, r"^UIMvmt_WHOOSH", "Whooshes y swishes", "Whoosh"),
 (f"{PZ}/_(WAVs)_Whoosh", r".", "Whooshes y swishes", "Whoosh"), (f"{PZ}/_(WAVs)_Menu", r"Whoosh", "Whooshes y swishes", "Swish"),
 (f"{PZ}/_(WAVs)_Movement", r"(Whoosh|Swipe|Slide|Swish)(?!.*Reverse)", "Whooshes y swishes", "Swish"),
 (f"{BD}/_(WAVs)_Weapons", r"Light_Swing|Whip", "Whooshes y swishes", "Swish"),
 (f"{BD}/_(WAVs)_Material_Breaks", r"Tile_Slide", "Whooshes y swishes", "Deslizar"),
 # --- Reverse y risers (transiciones)
 (f"{PZ}/_(WAVs)_Movement", r"Reverse", "Reverse y risers", "Reverse"),
 (f"{PZ}/_(WAVs)_Effect", r"Mechanical_Reverse", "Reverse y risers", "Reverse grave"),
 (f"{HF}/FX/Noise Sweeps", r"Up", "Reverse y risers", "Riser de aire"), (f"{HF}/FX/Noise Sweeps", r"Down", "Reverse y risers", "Bajada de aire"),
 (f"{MI}/FX/Risers", r".", "Reverse y risers", "Riser"), (f"{MI}/FX/Downlifters", r".", "Reverse y risers", "Bajada"),
 # --- Percusión para música
 (f"{HF}/Drum One Shots/Kicks", r".", "Percusión", "Kick"), (f"{HF}/Drum One Shots/Claps", r".", "Percusión", "Clap"),
 (f"{HF}/Drum One Shots/Snaps", r".", "Percusión", "Snap"), (f"{HF}/Drum One Shots/Hihats", r".", "Percusión", "Hi-hat"),
 (f"{HF}/Drum One Shots/Open Hats", r".", "Percusión", "Open hat"), (f"{HF}/Drum One Shots/Rims", r".", "Percusión", "Rim"),
 (f"{HF}/Drum One Shots/Snares", r".", "Percusión", "Snare"), (f"{HF}/Drum One Shots/Toms", r".", "Percusión", "Tom"),
 (f"{HF}/Drum One Shots/Percussion", r".", "Percusión", "Percusión"), (f"{HF}/Drum One Shots/Crashes", r".", "Percusión", "Crash"),
 (f"{HF}/Drum One Shots/Rides", r".", "Percusión", "Ride"),
 (f"{MI}/Drums - One Shots/Kicks", r".", "Percusión", "Kick"), (f"{MI}/Drums - One Shots/Claps", r".", "Percusión", "Clap"),
 (f"{MI}/Drums - One Shots/Snares", r".", "Percusión", "Snare"), (f"{MI}/Drums - One Shots/Cymbals/**", r".", "Percusión", "Platillo"),
 (f"{SK}/Drums - One Shots/**", r".", "Percusión", "Golpe"),
 # --- Foley
 (f"{HF}/Foley", r"Typing|Keys", "Foley", "Tecleo"),
 (f"{HF}/Foley", r"Brush|Can|Click|Crunch|Cutlery|Drop|Fork|Lid|Pans|Puddle|Pull|Rattle|Splashes|Tap|Water|Zipper|FootStep|Fall", "Foley", "Foley"),
 (f"{BD}/_(WAVs)_Door", r"Door_(Open|Close)(_Wood)?_\d", "Foley", "Puerta"),
 (f"{BD}/_(WAVs)_UI", r"Page_Turn", "Foley", "Página"),
 (f"{BD}/_(WAVs)_Items_And_Collections", r"Liquid_(Drip|Pour_\d)|Water_(Bubble|Splash)|Pick_Up_Down_Small", "Foley", "Líquido y objetos"),
]
# Nombres de la librería de UI que suenan a juego o caricatura (se quedan fuera aunque su carpeta entre)
FUERA = re.compile(r"Chunky Monkey|Peep Show|Playful|Plop Star|Drip|Tap Tune|Bubble|Cheers|Flubber|Gamechanger|I Like|Imagination|"
                   r"Rocket|Money|Power ?Up|Splash Of|Wobble|Wind Up|Gloopy|Nobody Home|Rejacked|Twinkle|Sizzle|Skeleton|Incanto|"
                   r"Reward|Treasure|Winning|Whistler|Flipster|Player Swap|Silly|Boing|Coin|Magic|Musical|Bell|Mysterious|Chirp", re.I)
NOTAS = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]
ORDEN = ["Transiciones", "Whooshes y swishes", "Reverse y risers", "Clics y UI", "Pops de texto", "Impactos suaves", "Notificaciones",
         "Percusión", "Foley"]
PROD = "BizzPop"; DEST = f"{AQUI}/banco/{PROD}"; TMP = f"{DEST}/_tmp"; SR = 48000
def limpio(t): return re.sub(r"[^A-Za-z0-9]+", "_", unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()).strip("_")
def nota(f):
    n = int(round(69 + 12 * np.log2(f / 440))); return f"{NOTAS[n % 12]}{n // 12 - 1}"
def trabaja(a):
    """Un archivo de origen -> una o varias tomas exportadas (WAV 48 kHz / 24 bit, recortadas, pico -1 dBFS) + sus medidas."""
    idx, path, cat, tipo, modo = a
    sys.path.insert(0, os.path.abspath(f"{AQUI}/../../kit/herramientas"))
    from sonido import cargar, tomas
    from scipy.signal import butter, sosfilt
    out = []
    try:
        mono = sf.info(path).channels == 1
        y = cargar(path)
        if len(y) > 14 * SR: return out                                 # loops y camas largas: fuera
        ts = tomas(y) if "B00M" in path else [y]
        for k, t in enumerate(ts):
            m = np.abs(t).max(1); pk = m.max()
            if pk < 1e-4: continue
            env = np.convolve(m, np.ones(480) / 480, "same")
            a0 = max(0, int(np.argmax(m > pk * 0.01)) - 96); viv = np.flatnonzero(env > pk * 10 ** (-60 / 20)); b0 = min(len(t), viv[-1] + int(0.03 * SR))
            t = t[a0:b0].copy()
            if modo == "reverse":                                       # transición lista: al revés, sin agudos, crece hasta el corte
                L = min(len(t), int(1.2 * SR)); t = t[:L].copy(); t[-int(L * 0.7):] *= (np.linspace(1, 0, int(L * 0.7)) ** 1.5)[:, None]
                t = sosfilt(butter(6, 1300, "low", fs=SR, output="sos"), t[::-1].copy(), axis=0).astype("float32")
            dur = len(t) / SR
            if not (0.03 < dur <= 9): continue
            n1 = min(48, len(t) // 8); t[:n1] *= np.linspace(0, 1, n1)[:, None]
            n2 = min(int(0.02 * SR), len(t) // 4); t[-n2:] *= np.linspace(1, 0, n2)[:, None]
            t = t / (np.abs(t).max() + 1e-12) * 10 ** (-1 / 20)
            if mono: t = t[:, :1]
            tmp = f"{TMP}/{idx:05d}_{k}.wav"; sf.write(tmp, t, SR, subtype="PCM_24")
            mm = t.mean(1); L = min(len(mm), SR * 4); S2 = np.abs(np.fft.rfft(mm[:L] * np.hanning(L))) ** 2; f = np.fft.rfftfreq(L, 1 / SR)
            cen = float((S2 * f).sum() / (S2.sum() + 1e-20)); kk = (f > 60) & (f < 5000); fp = float(f[kk][S2[kk].argmax()]); tonal = S2[kk].max() / (S2[kk].mean() + 1e-20) > 400
            nb = 20; am = np.abs(mm); e2 = am[:len(am) // nb * nb].reshape(nb, -1).max(1)
            car = "grave" if cen < 250 else "cálido" if cen < 900 else "redondo" if cen < 2200 else "brillante" if cen < 5500 else "cristal"
            out.append(dict(tmp=tmp, categoria=cat, tipo=tipo, origen=path, toma=k + 1, duracion_s=round(dur, 2), canales=1 if mono else 2, caracter=car,
                            centroide_hz=round(cen), tono=(f"{nota(fp)} · {fp:.0f} Hz" if tonal else None), pico_dbfs=-1.0,
                            onda=[round(float(v), 2) for v in np.sqrt(e2 / (e2.max() + 1e-9))]))
    except Exception as e:
        print("ERR", path, e, file=sys.stderr)
    return out
def lista(carpeta, rx, vistos=None):
    rec = carpeta.endswith("/**"); base = carpeta[:-3] if rec else carpeta
    fs = sorted(glob.glob(glob.escape(base) + ("/**/*.wav" if rec else "/*.wav"), recursive=True))
    return [p for p in fs if re.search(rx, os.path.basename(p)) and (vistos is None or p not in vistos) and not FUERA.search(os.path.basename(p)) and "__MACOSX" not in p and not os.path.basename(p).startswith("._")]
if __name__ == "__main__":
    if os.path.isdir(DEST): shutil.rmtree(DEST)
    os.makedirs(TMP)
    trabajos = []; vistos = set()
    for carpeta, rx in TRANSICIONES: trabajos += [(len(trabajos) + i, p, "Transiciones", "Transición reverse", "reverse") for i, p in enumerate(lista(carpeta, rx))]
    for carpeta, rx, cat, tipo in REGLAS:
        fs = lista(carpeta, rx, vistos); vistos.update(fs); trabajos += [(len(trabajos) + i, p, cat, tipo, "normal") for i, p in enumerate(fs)]
    with Pool(8) as pool: res = [r for rs in pool.map(trabaja, trabajos, chunksize=4) for r in rs]
    res.sort(key=lambda r: (ORDEN.index(r["categoria"]), r["tipo"], r["caracter"], r["origen"], r["toma"]))
    cuenta = {}; cat = []
    for i, r in enumerate(res):
        base = f"{r['tipo']} {r['caracter']}"; cuenta[base] = cuenta.get(base, 0) + 1
        carpeta = f"{ORDEN.index(r['categoria']) + 1:02d}_{limpio(r['categoria'].replace(' y ', ' '))}"
        archivo = f"{carpeta}/{PROD}_{limpio(r['tipo'].title())}_{limpio(r['caracter'].title())}_{cuenta[base]:02d}.wav"
        os.makedirs(f"{DEST}/{carpeta}", exist_ok=True); os.replace(r.pop("tmp"), f"{DEST}/{archivo}")
        cat.append(dict(id=f"BP-{i + 1:04d}", nombre=f"{base} {cuenta[base]:02d}", archivo=f"{PROD}/{archivo}", **r))
    os.rmdir(TMP)
    porcat = {c: sum(1 for x in cat if x["categoria"] == c) for c in ORDEN}
    carpetas = {c: f"{ORDEN.index(c) + 1:02d}_{limpio(c.replace(' y ', ' '))}" for c in ORDEN}
    json.dump(dict(producto=PROD, total=len(cat), formato="WAV 48 kHz / 24 bit, pico -1 dBFS", categorias=porcat, carpetas=carpetas, sonidos=cat),
              open(f"{AQUI}/banco/catalogo.json", "w"), ensure_ascii=False, indent=1)
    muro = dict(total=len(cat), categorias=porcat, s=[[c["nombre"], ORDEN.index(c["categoria"]), c["duracion_s"], c["onda"]] for c in cat])
    open(f"{AQUI}/datos/muro.js", "w").write("window.MURO=" + json.dumps(muro, ensure_ascii=False, separators=(",", ":")) + ";")
    peso = sum(os.path.getsize(f"{AQUI}/banco/{c['archivo']}") for c in cat) / 1e6; seg = sum(c["duracion_s"] for c in cat)
    USO = {"Transiciones": "reverse cálidos, sin agudos, que crecen hasta el corte (ponlos terminando justo en el corte)", "Whooshes y swishes": "movimiento: zooms, textos que entran, paneos",
           "Reverse y risers": "subidas cortas y reverses para anticipar un cambio", "Clics y UI": "botones, cortes secos, obturador de cámara, encajes",
           "Pops de texto": "pops limpios para textos, subtítulos y elementos que aparecen", "Impactos suaves": "golpes bajos y redondos para aterrizar un corte o un título",
           "Notificaciones": "confirmaciones y alertas de interfaz, cortas y limpias", "Percusión": "kicks, claps, snaps, hats y platillos para armar ritmo o acentuar con música",
           "Foley": "tecleo, llaves, puertas, líquidos, páginas y objetos cotidianos"}
    L = [f"# {PROD}", "", f"Banco de efectos de sonido para reels, tutoriales, vlogs y promos. **{len(cat)} sonidos** en {len(ORDEN)} carpetas, ordenadas por caso de uso.", "",
         "## Formato", "", "- WAV, 48 kHz, 24 bit (mono o estéreo según el sonido).", "- Recortados al inicio y al final, con fundidos cortos para que no hagan clic.",
         "- Normalizados con el pico a −1 dBFS: baja el volumen en tu editor, no lo subas.", f"- Duración total: {seg / 60:.1f} min · peso: {peso:.0f} MB.", "",
         "## Contenido", "", "| Carpeta | Sonidos | Para qué |", "|---|---:|---|"]
    L += [f"| `{carpetas[c]}` | {porcat[c]} | {USO[c]} |" for c in ORDEN] + [f"| **Total** | **{len(cat)}** | |", "",
         "## Nombres", "", f"`{PROD}_<Tipo>_<Carácter>_<NN>.wav`. El carácter sale del análisis del sonido: Grave, Calido, Redondo, Brillante o Cristal.",
         "El detalle de cada archivo (duración, tono, carácter) está en `../catalogo.json`.", "",
         "## Qué no trae (a propósito)", "", "Nada que suene a videojuego o a caricatura: sin monedas, logros, premios, boings, poofs, burbujas, dings de juego ni jingles.",
         "Tampoco efectos sci-fi ni bélicos. La versión anterior tenía 999 sonidos; se quitaron 376 por esa razón (ver `FUERA` en `catalogo.py`).", "",
         "## Antes de vender", "", "Esta versión está armada con sonidos de librerías comerciales con licencia de uso, no de reventa. Sirve para editar videos propios y de clientes,",
         "pero **no se puede vender ni redistribuir tal cual**, ni siquiera procesada. Para venderla hay que reemplazar cada archivo por uno propio o con licencia de redistribución.",
         "`../catalogo.json` guarda el `origen` de cada sonido para hacer ese reemplazo uno por uno.", ""]
    open(f"{DEST}/LEEME.md", "w").write("\n".join(L))
    print(len(cat), f"{peso:.0f} MB", porcat)
