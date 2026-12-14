#!/usr/bin/env python3
"""Arma los subtítulos de un medio a partir de su transcripción: grupos de 1–4 palabras que se reemplazan enteros, con
UNA palabra clave (la de más carga: sustantivo, verbo, número) que va grande y amarilla; el resto, de apoyo.
Es un primer borrador mecánico: la IA (o tú) afina las claves después. Reemplaza los grupos anteriores de ese medio.

    python agrupar.py <proyecto> '{"medio": "bruto", "max_palabras": 4}'
"""
import re
from proyecto import args, cargar, op

VACIAS = set("""a an the and or but so of to in on at for with by from as is are was were be been it its it's that this
these those i you he she we they me my your our their his her them us do does did not no yes if then than there here
just very really also too what which who whom how when where why can could would should will shall may might must
have has had having am i'm you're we're they're don't isn't aren't either neither before after about into over
under each any anyone anything some get got let one two then because while until once only own same such both
el la los las un una unos unas y o pero de del al a en con por para que se lo le les su sus es son fue era ser
como más muy ya mi tu tus mis nos me te este esta estos estas ese esa eso esto hay no sí si""".split())
CORTE = re.compile(r"[.,!?;:…]$")
norm = lambda w: re.sub(r"[^\wáéíóúñü']", "", w.lower())


def peso(w):
    n = norm(w)
    if not n or n in VACIAS:
        return 0
    return len(n) + (4 if any(ch.isdigit() for ch in n) else 0) + (2 if CORTE.search(w) else 0)


def grupos(ws, max_pal=4, max_car=22, pausa=0.3):
    out, cur = [], []
    for i, w in enumerate(ws):
        if cur and (len(cur) >= max_pal or sum(len(ws[j]["palabra"]) + 1 for j in cur) + len(w["palabra"]) > max_car
                    or w["start"] - ws[cur[-1]]["end"] > pausa):
            out.append(cur); cur = []
        cur.append(i)
        if CORTE.search(w["palabra"]):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    unidos = []                                     # una palabra vacía sola ("it.") se pega al grupo anterior
    for g in out:
        if unidos and len(g) <= 2 and max(peso(ws[i]["palabra"]) for i in g) == 0 and len(unidos[-1]) + len(g) <= 5:
            unidos[-1] = unidos[-1] + g
        else:
            unidos.append(g)
    return unidos


def main():
    nombre, a = args()
    p = cargar(nombre)
    mid = a.get("medio") or next(iter(p["medios"]))
    ws = p["medios"][mid].get("palabras") or []
    if not ws:
        raise SystemExit(f"✗ «{mid}» no tiene transcripción")
    lote = [{"op": "borrar", "args": {"tipo": "grupos", "id": g["id"]}} for g in p.get("subtitulos", {}).get("grupos", []) if g.get("medio") == mid]
    W, H = p.get("ancho", 1080), p.get("alto", 1920)
    for idx in grupos(ws, a.get("max_palabras", 4)):
        pesos = [peso(ws[i]["palabra"]) for i in idx]
        # clave: la palabra (o el par de palabras seguidas con carga, p. ej. "long lead") que más pesa
        cands = [(pesos[j], j, j) for j in range(len(idx))]
        cands += [((pesos[j] + pesos[j + 1]) * 0.75, j, j + 1) for j in range(len(idx) - 1)
                  if pesos[j] and pesos[j + 1] and len(ws[idx[j]]["palabra"]) + len(ws[idx[j + 1]]["palabra"]) <= 15]
        _, k, k1 = max(cands)
        txt = lambda js: " ".join(ws[idx[j]]["palabra"] for j in js)
        lote.append({"op": "agregar", "args": {"tipo": "grupos", "obj": {
            "medio": mid, "p0": idx[0], "p1": idx[-1], "antes": txt(range(0, k)), "clave": txt(range(k, k1 + 1)),
            "despues": txt(range(k1 + 1, len(idx))), "x": W // 2, "y_clave": round(H * 0.6), "alin": "centro", "tam_clave": 118}}})
    op(nombre, "lote", {"ops": lote}, f"armó {len(lote) - sum(1 for o in lote if o['op'] == 'borrar')} subtítulos de «{mid}»")
    print("✓ subtítulos armados (posición provisional: usa Colocar subtítulos)", flush=True)


if __name__ == "__main__":
    main()
