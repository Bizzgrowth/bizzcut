# Tiempos de la voz continua (voz/voz.mp3): el texto (voz/texto.md) es la verdad y voz/voz.json (faster-whisper) da cuándo.
# Cada palabra del texto toma el tiempo de su pareja en whisper (alineadas por texto); las que no tienen pareja se
# interpolan. Las escenas se cortan en el hueco antes de su primera palabra. En el video la voz empieza en LEAD s.
import difflib, json, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
VOZ = os.path.join(AQUI, "..", "..", "voz")
LEAD, COLA, FPS = 0.5, 1.0, 30

# escena → las primeras palabras con las que empieza (en el texto)
CORTES = [
    ("t01_github", "Si vendes por WhatsApp"),
    ("t02_clonar", "lo clonamos desde"),
    ("t03_instalar", "Ahí mismo abrimos"),
    ("t04_nativa", "Lo abrimos. Esta"),
    ("t05_marca", "Ahora, a lo que"),
    ("t06_catalogo", "¿Y el catálogo?"),
    ("t07_agente", "Falta enseñarle"),
    ("t08_probar", "Y lo probamos"),
    ("t09_whatsapp", "Cuando todo está"),
    ("t10_cierre", "Y ya está."),
]


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def palabras_texto():
    t = open(os.path.join(VOZ, "texto.md"), encoding="utf-8").read()
    return [w for w in re.split(r"\s+", t.strip()) if norm(w)]


NUM = {"35": "treinta y cinco", "42": "cuarenta y dos", "40": "cuarenta"}


def whisper():
    out = []
    for sg in json.load(open(os.path.join(VOZ, "voz.json"))):
        for a, b, w, *_ in sg["w"]:
            w = w.strip()
            if re.fullmatch(r"\d+[.,]?", w) and w.strip(".,") in NUM:   # whisper escribe «35»: el texto dice «treinta y cinco»
                partes = NUM[w.strip(".,")].split(); d = (b - a) / len(partes)
                out += [[a + k * d, a + (k + 1) * d, p] for k, p in enumerate(partes)]
            else:
                out.append([a, b, w])
    return out


def alinear():
    tx = palabras_texto(); wh = whisper()
    A = [norm(w) for w in tx]; B = [norm(w[2]) for w in wh]
    t = [None] * len(tx)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            t[blk.a + k] = (wh[blk.b + k][0], wh[blk.b + k][1])
    # sin pareja: interpolar entre vecinos
    for i in range(len(t)):
        if t[i] is None:
            j = i
            while j < len(t) and t[j] is None: j += 1
            a = t[i - 1][1] if i > 0 else 0.0
            b = t[j][0] if j < len(t) else a + 0.4 * (j - i)
            n = j - i
            for k in range(n):
                t[i + k] = (a + (b - a) * k / n, a + (b - a) * (k + 1) / n)
    return [(round(a, 3), round(b, 3), w) for (a, b), w in zip(t, tx)], sum(1 for x in A if x) - sum(b.size for b in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks())


def dur_voz():
    import subprocess
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 os.path.join(VOZ, "voz.mp3")], capture_output=True, text=True).stdout)


def escenas():
    """{nombre: {ini, fin, dur, pal: [[ini, fin, palabra] en tiempo local]}} con cortes en cuadros enteros."""
    pal, _ = alinear()
    txt = [norm(w) for _, _, w in pal]
    idx = []
    for nombre, frase in CORTES:
        f = [norm(w) for w in frase.split()]
        i = next(i for i in range(len(txt)) if txt[i:i + len(f)] == f)
        idx.append(i)
    total = round((LEAD + dur_voz() + COLA) * FPS)
    cortes = [0]
    for i in idx[1:]:
        fin_prev, ini = pal[i - 1][1], pal[i][0]
        c = LEAD + ini - min(0.25, max(0.05, (ini - fin_prev) * 0.5))   # un poco antes de la primera palabra
        cortes.append(round(c * FPS))
    cortes.append(total)
    out = {}
    for k, (nombre, _) in enumerate(CORTES):
        a, b = cortes[k] / FPS, cortes[k + 1] / FPS
        hasta = idx[k + 1] if k + 1 < len(idx) else len(pal)
        out[nombre] = {"ini": round(a, 4), "fin": round(b, 4), "dur": round(b - a, 4), "cuadros": cortes[k + 1] - cortes[k],
                       "pal": [[round(LEAD + p[0] - a, 3), round(LEAD + p[1] - a, 3), p[2]] for p in pal[idx[k]:hasta]]}
    return out


if __name__ == "__main__":
    pal, sin = alinear()
    print("palabras del texto:", len(pal), "· sin pareja en whisper:", sin)
    for n, e in escenas().items():
        print(f"{n:14s} {e['ini']:7.2f} → {e['fin']:7.2f}  ({e['dur']:5.2f} s)  {' '.join(p[2] for p in e['pal'])[:90]}")
