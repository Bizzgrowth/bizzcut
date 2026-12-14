"""Arma el catálogo real del banco BizzFX: curado de las librerías del usuario, analizado archivo por archivo.
Salida: banco/catalogo.json (id, nombre propio, categoría, origen, duración, tono/carácter, onda de 64 puntos)."""
import glob, json, os, re, sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/kit/herramientas")
from sonido import tomas
SR = 48000
S = "/media/dikay/Archivos/Sounds"; C = "/media/dikay/Archivos/Samples & Pressets/Cymatics x Henry Fong - Artist Pack"
U = f"{S}/Boom Library - Casual UI/Designed"; M = f"{S}/Matter [Boom Library]"; N = f"{S}/Boom Library Neon"
def G(p):
    d, f = os.path.split(p); return sorted(glob.glob(os.path.join(glob.escape(d), f)))
FUENTES = [  # (categoría, patrón)
 ("ui", f"{U}/UIClick_*.wav"), ("ui", f"{U}/UIMisc_MATCH*.wav"), ("ui", f"{U}/UIMisc_DENY*.wav"), ("ui", f"{U}/UIMvmt_POP UP*.wav"),
 ("whooshes", f"{U}/UIMvmt_WHOOSH*.wav"), ("whooshes", f"{M}/WHSH_*.wav"), ("whooshes", f"{M}/SWSH_*.wav"), ("whooshes", f"{N}/NEON WHOOSH*.wav"),
 ("impactos", f"{M}/DSGNImpt_*.wav"), ("impactos", f"{M}/SCIImpt_*.wav"), ("impactos", f"{N}/NEON HIT*.wav"), ("impactos", f"{C}/FX/Impacts/*.wav"),
 ("risers", f"{C}/FX/Risers/*.wav"), ("risers", f"{C}/FX/Noise Sweeps/*Up*.wav"), ("risers", f"{M}/*ABILITY CHARGE*.wav"),
 ("glitch", f"{N}/NEON ZAP*.wav"), ("glitch", f"{U}/UIMisc_ZAP*.wav"), ("glitch", f"{M}/DSGNGran_*.wav"),
 ("organicos", f"{C}/Foley/*.wav"),
 ("ambientes", f"{N}/NEON AMBIENCE*.wav"), ("ambientes", f"{M}/AMBDsgn_*.wav"),
 ("transiciones", f"{N}/NEON MOVEMENT*.wav"), ("transiciones", f"{C}/FX/Noise Sweeps/*Down*.wav"), ("transiciones", f"{U}/MAGPoof_*.wav"),
 ("tonos", f"{N}/NEON PING*.wav"), ("tonos", f"{C}/Drum One Shots/Experimental/*.wav"),
 ("ritmo", f"{C}/Drum One Shots/Kicks/*.wav"), ("ritmo", f"{C}/Drum One Shots/Snaps/*.wav"), ("ritmo", f"{C}/Drum One Shots/Hihats/*.wav"), ("ritmo", f"{C}/Drum One Shots/Claps/*.wav"),
]
FUERA = ["Toilet", "Gore", "Scream"]
NOMBRE = {"ui": "Clic", "whooshes": "Whoosh", "impactos": "Impacto", "risers": "Riser", "glitch": "Glitch", "organicos": "Foley",
          "ambientes": "Ambiente", "transiciones": "Transición", "tonos": "Tono", "ritmo": "Golpe"}
PAL = [("tonal|tone", "tonal"), ("glass|crystal|ice|refraction|prism", "cristal"), ("metal|alloy|clang|pan|can|pipe|keys|armour|shield", "metálico"), ("electric|volt|zap|arc|spark|fuse|discharge", "eléctrico"),
 ("plasma|energy|power|ion|proton|neutron|photon|atom", "de energía"), ("digital|data|digit|pixel|binary|cyber|screen", "digital"), ("air|wind|blow|breeze|breathe", "de aire"),
 ("water|splash|puddle|liquid|fluid|drip|bubble|wobble", "líquido"), ("space|orbit|celestial|nebula|void|cosmo", "espacial"), ("bass|low|thump|sub|growl", "grave"),
 ("laser|beam|ray", "láser"), ("magic|charm|wizz|tinker|incanto|sorcery", "mágico"), ("speed|fast|swift|rush|zip|flash|light", "veloz"), ("soft|tiny|little|small|drop", "suave"),
 ("stutter|tremor|tremol|flutter|glitch|corrupt", "entrecortado"), ("swarm|particle|grain|cluster|swirl", "granular"), ("rise|riser|up|charge|swell", "ascendente"),
 ("down|fall|drain|deactivate", "descendente"), ("confirm|ok|yes|check|pass|enter", "de confirmación"), ("deny|no|stop", "de error"), ("kick", "de bombo"), ("snap", "de chasquido"),
 ("hihat", "de platillo"), ("clap", "de palmas"), ("wood|tap|click|drum", "seco")]
def nota(f):
    n = round(12 * np.log2(f / 440) + 69); return ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"][n % 12] + str(n // 12 - 1)
def analizar(p):
    info = sf.info(p); y, sr = sf.read(p, frames=int(min(info.frames, info.samplerate * 14)), dtype="float32", always_2d=True)
    y = y[:, :2]
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    if sr != SR: y = resample_poly(y, SR, sr, axis=0).astype("float32")
    t = tomas(y)[0] if len(y) < SR * 14 or True else y
    m = np.abs(t).mean(1); k = max(1, len(m) // 64); w = m[: k * 64].reshape(64, k).max(1); w = w / (w.max() + 1e-9)
    seg = t.mean(1)[: SR]; sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 1 << 16)); fr = np.fft.rfftfreq(1 << 16, 1 / SR)
    cen = float((sp * fr).sum() / (sp.sum() + 1e-9)); band = (fr > 60) & (fr < 2000); f0 = float(fr[band][np.argmax(sp[band])])
    ton = float(sp[band].max() / (np.median(sp[band]) + 1e-9))
    car = "grave" if cen < 900 else "brillante" if cen > 4500 else "medio"
    return dict(duracion=round(info.frames / info.samplerate, 2), toma=round(len(t) / SR, 2), centroide_hz=round(cen),
                tono=(f"{round(f0)} Hz · {nota(f0)}" if ton > 40 else None), caracter=car, onda=[round(float(v), 3) for v in w])
def adjetivo(p, car):
    base = re.sub(r"[_\-()]", " ", os.path.basename(p).lower()).replace("b00m", "").replace("cymatics", "")
    return next((es for pat_, es in PAL if re.search(r"\b(" + pat_ + r")", base)), car)
def renombrar(ruta):
    c = json.load(open(ruta)); n = {}
    for s in c["sonidos"]:
        adj = adjetivo(s["origen"], s["caracter"]); k = (s["categoria"], adj); n[k] = n.get(k, 0) + 1
        s["nombre"] = f"{NOMBRE[s['categoria']]} {adj} {n[k]:02d}"
    json.dump(c, open(ruta, "w"), ensure_ascii=False, indent=1)
def main():
    if "--renombrar" in sys.argv: return renombrar(sys.argv[1])
    out = []; vistos = set(); cuenta = {}
    for cat, pat in FUENTES:
        for p in G(pat):
            if p in vistos or any(x in p for x in FUERA): continue
            vistos.add(p); base = os.path.basename(p).lower()
            try: a = analizar(p)
            except Exception as e: print("salto", p, e); continue
            adj = adjetivo(p, a["caracter"])
            cuenta[cat] = cuenta.get(cat, 0) + 1
            clave = (cat, adj); n = sum(1 for o in out if (o["categoria"], o["_adj"]) == clave) + 1
            out.append(dict(id=f"BZ-{cat[:3].upper()}-{cuenta[cat]:03d}", nombre=f"{NOMBRE[cat]} {adj} {n:02d}", categoria=cat, origen=p, _adj=adj, **a))
            print(len(out), out[-1]["id"], out[-1]["nombre"], a["duracion"], flush=True)
    for o in out: o.pop("_adj")
    res = dict(banco="BizzFX", total=len(out), por_categoria=cuenta, sonidos=out)
    json.dump(res, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
    print("TOTAL", len(out), cuenta)
main()
