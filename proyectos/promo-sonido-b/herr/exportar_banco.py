"""Exporta el banco BizzFX completo (los 475 sonidos del catálogo) a banco/BizzFX/<carpeta>/BizzFX_<Tipo>_<Rasgo>_NN.wav.
Cada archivo: la toma del catálogo (la misma cuya onda sale en el video), WAV 48 kHz / 24 bit estéreo, sin silencio al
inicio ni al final (umbral −60 dBFS), fundido de 2 ms de entrada y 15 ms de salida, pico de muestra a −1 dBFS.
Máximo 20 s (ambientes y risers largos: los ambientes guardan el principio con fundido; los risers, el final, que es su pico).
No toca las librerías originales: solo las lee. Actualiza banco/catalogo.json con la ruta nueva de cada archivo.
Uso: .venv/bin/python proyectos/promo-sonido-b/herr/exportar_banco.py
"""
import json, os, sys, unicodedata
import numpy as np, soundfile as sf
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/kit/herramientas")
from sonido import cargar, tomas, SR

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANCO = f"{AQUI}/banco/BizzFX"
CARPETA = {"transiciones": "01_Transiciones", "whooshes": "02_Whooshes", "ui": "03_Clicks_UI", "pops": "04_Pops_Texto",
           "impactos": "05_Impactos", "risers": "06_Risers", "glitch": "07_Glitch", "organicos": "08_Organicos_Foley",
           "ambientes": "09_Ambientes", "ritmo": "10_Ritmo_OneShots", "tonos": "11_Tonos"}
TIPO = {"transiciones": "Transicion", "whooshes": "Whoosh", "ui": "Click", "pops": "Pop", "impactos": "Impacto", "risers": "Riser",
        "glitch": "Glitch", "organicos": "Foley", "ambientes": "Ambiente", "ritmo": "Golpe", "tonos": "Tono"}

def ascii_(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

def rasgo(nombre):
    """'Whoosh de energía 05' → 'Energia' · 'Clic de confirmación 03' → 'Confirmacion'"""
    pal = nombre.split()[1:-1]; pal = [p for p in pal if p not in ("de", "del")]
    return "".join(ascii_(p).capitalize() for p in pal) or "Base"

def recortar(y, umbral_db=-60):
    a = np.abs(y).max(1); thr = a.max() * 10 ** (umbral_db / 20); idx = np.where(a > thr)[0]
    if not len(idx): return y
    return y[max(0, idx[0] - int(0.001 * SR)):idx[-1] + int(0.005 * SR)]

def main():
    cat = json.load(open(f"{AQUI}/banco/catalogo.json"))
    os.makedirs(BANCO, exist_ok=True); usados = {}; conteo = {}
    for i, s in enumerate(cat["sonidos"]):
        c = s["categoria"]
        if c == "ui" and "POP UP" in s["origen"]: c = "pops"
        y = cargar(s["origen"]); t = tomas(y)[0]
        if len(t) > 20 * SR:
            t = t[-20 * SR:] if c == "risers" else t[:20 * SR]
            if c != "risers": k = SR; t[-k:] *= np.linspace(1, 0, k)[:, None] ** 2
        t = recortar(t)
        k = int(0.002 * SR); t[:k] *= np.linspace(0, 1, k)[:, None]
        k = min(int(0.015 * SR), len(t) // 4); t[-k:] *= np.linspace(1, 0, k)[:, None]
        t = t * (10 ** (-1 / 20) / (np.abs(t).max() + 1e-12))
        base = f"BizzFX_{TIPO[c]}_{rasgo(s['nombre'])}"; usados[base] = usados.get(base, 0) + 1
        rel = f"{CARPETA[c]}/{base}_{usados[base]:02d}.wav"; os.makedirs(f"{BANCO}/{CARPETA[c]}", exist_ok=True)
        sf.write(f"{BANCO}/{rel}", t.astype("float32"), SR, subtype="PCM_24")
        s["archivo"] = rel; s["carpeta"] = CARPETA[c]; s["duracion_origen"] = s.pop("duracion", s.get("duracion_origen"))
        s["duracion"] = round(len(t) / SR, 3); s["pico_dbfs"] = -1.0; s["nombre"] = f"{base.replace('BizzFX_', '').replace('_', ' ')} {usados[base]:02d}"
        conteo[CARPETA[c]] = conteo.get(CARPETA[c], 0) + 1
        print(i + 1, rel, f"{len(t)/SR:.2f}s", flush=True)
    cat["formato"] = "WAV 48 kHz / 24 bit estéreo, recortado, pico −1 dBFS"
    cat["por_carpeta"] = dict(sorted(conteo.items()))
    json.dump(cat, open(f"{AQUI}/banco/catalogo.json", "w"), ensure_ascii=False, indent=1)
    json.dump(cat, open(f"{BANCO}/catalogo.json", "w"), ensure_ascii=False, indent=1)
    print("TOTAL", sum(conteo.values()), cat["por_carpeta"])

main()
