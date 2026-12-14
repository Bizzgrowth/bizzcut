"""Acceso de los scripts de motor/ a un proyecto del Estudio. Leen del servidor y escriben SOLO mandándole operaciones
(ops.js), así cada cambio queda con deshacer y se ve en vivo. Replica la matemática de web/linea.js."""
import json, os, sys, urllib.request

ESTUDIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(os.path.dirname(ESTUDIO), "kit")
URL = os.environ.get("ESTUDIO_URL", "http://127.0.0.1:4800")
AUTOR = os.environ.get("ESTUDIO_AUTOR", "IA")
ADELANTO = 2 / 30
sys.path.insert(0, os.path.join(KIT, "editor"))


def carpeta(nombre):
    return os.path.join(ESTUDIO, "proyectos", nombre)


def _api(ruta, cuerpo=None):
    req = urllib.request.Request(URL + ruta, data=None if cuerpo is None else json.dumps(cuerpo).encode(),
                                 headers={"Content-Type": "application/json"}, method="GET" if cuerpo is None else "POST")
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"✗ servidor: {json.loads(e.read()).get('error')}")


def cargar(nombre):
    try:
        return _api(f"/api/p/{nombre}")
    except urllib.error.URLError:            # sin servidor: solo lectura del archivo
        return json.load(open(os.path.join(carpeta(nombre), "proyecto.json")))


def op(nombre, operacion, args, nota=None):
    return _api(f"/api/p/{nombre}/op", {"op": operacion, "args": args, "autor": AUTOR, "nota": nota or operacion})


def nota(nombre, texto):
    print(texto, flush=True)
    try:
        _api(f"/api/p/{nombre}/nota", {"autor": AUTOR, "nota": texto})
    except Exception:
        pass


def args():
    return sys.argv[1], (json.loads(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else {})


# ---------------------------------------------------------------- línea de tiempo (igual que web/linea.js)
CURVAS = {"out": lambda u: 1 - (1 - u) ** 3, "inout": lambda u: 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2, "lineal": lambda u: u}


def tramos(p):
    fps, n, out = p.get("fps", 30), 0, []
    for k, t in enumerate(p.get("tramos", [])):
        largo = max(1, round(t["out"] * fps) - round(t["in"] * fps))
        out.append({**t, "k": k, "f_in": n, "f_out": n + largo, "e_in": n / fps, "e_out": (n + largo) / fps})
        n += largo
    return out


def duracion(p):
    ts = tramos(p)
    return ts[-1]["e_out"] if ts else 0


def a_editado(ts, medio, tb):
    for d in ts:
        if d["medio"] == medio and d["in"] - 0.02 <= tb <= d["out"] + 0.02:
            return d["e_in"] + min(max(tb - d["in"], 0), d["e_out"] - d["e_in"])
    return None


def escala(esc, tr):
    if not esc:
        return 1.0
    s = esc[0][1]
    for (t0, s0, *_), (t1, s1, cv) in zip(esc, esc[1:]):
        if tr >= t1:
            s = s1; continue
        if tr <= t0:
            break
        s = s0 if cv == "corte" else s0 + (s1 - s0) * CURVAS.get(cv, CURVAS["lineal"])((tr - t0) / max(1e-6, t1 - t0))
        break
    return s


def grupos(p):
    ts = tramos(p)
    out = []
    for g in p.get("subtitulos", {}).get("grupos", []):
        ws = p["medios"].get(g.get("medio"), {}).get("palabras", []) if g.get("medio") else []
        t0, t1 = g.get("t0"), g.get("t1")
        if ws and g.get("p0") is not None and g["p0"] < len(ws) and g["p1"] < len(ws):
            t0, t1 = a_editado(ts, g["medio"], ws[g["p0"]]["start"]), a_editado(ts, g["medio"], ws[g["p1"]]["end"])
        if t0 is not None and t1 is not None:
            out.append({**g, "t0": t0, "t1": t1})
    out.sort(key=lambda g: g["t0"])
    for i, g in enumerate(out):
        sig = out[i + 1] if i + 1 < len(out) else None
        g["v0"] = g["t0"] - ADELANTO
        g["v1"] = min(sig["t0"] - ADELANTO if sig else g["t1"] + 0.5, g["t1"] + 0.6)
    return out


def ruta_medio(nombre, m, clave="uso"):
    r = m.get(clave) or m.get("archivo")
    return r if os.path.isabs(r) else os.path.join(carpeta(nombre), r)
