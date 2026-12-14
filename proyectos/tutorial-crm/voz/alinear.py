"""Alineación por texto entre dos listas de palabras [[ini, fin, texto], ...].

alinear(ref, nue, dur) -> (tiempos, emparejada): para cada palabra de `ref`, el [ini, fin] de su pareja en `nue`.
Se compara letra a letra sin tildes ni signos (así «GitClone» empareja con «git clone»). Las palabras sin pareja se
interpolan entre sus vecinas, proporcional a la referencia, y los tiempos nunca van hacia atrás."""
import difflib, unicodedata


def norm(x):
    x = unicodedata.normalize("NFD", x.lower())
    return "".join(c for c in x if c.isalnum())


def _letras(ws):
    out, de = "", []
    for i, w in enumerate(ws):
        n = norm(w[2]); out += n; de += [i] * len(n)
    return out, de


def _entera(de, ini, n):
    """¿El tramo [ini, ini+n) es exactamente una palabra completa?"""
    return n > 0 and (ini == 0 or de[ini - 1] != de[ini]) and (ini + n == len(de) or de[ini + n] != de[ini + n - 1]) and de[ini] == de[ini + n - 1]


def alinear(ref, nue, dur):
    la, da = _letras(ref); lb, db = _letras(nue)
    par = [None] * len(ref)
    for bl in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_matching_blocks():
        # coincidencias sueltas de 1-2 letras solo valen si son una palabra entera en ambos lados («y», «a», «en»)
        if bl.size < 3 and not (_entera(da, bl.a, bl.size) and _entera(db, bl.b, bl.size)):
            continue
        for k in range(bl.size):
            i, j = da[bl.a + k], db[bl.b + k]
            if par[i] is None:
                par[i] = [nue[j][0], nue[j][1]]
            else:
                par[i][1] = max(par[i][1], nue[j][1])
    emp = [p is not None for p in par]
    for i in range(len(ref)):
        if par[i] is None:
            a = max((k for k in range(i) if emp[k]), default=None)
            b = min((k for k in range(i + 1, len(ref)) if emp[k]), default=None)
            ta = par[a][1] if a is not None else 0.0
            tb = par[b][0] if b is not None else dur
            ra = ref[a][1] if a is not None else 0.0
            rb = ref[b][0] if b is not None else ref[-1][1]
            k_ = (tb - ta) / max(1e-6, rb - ra)
            ini = ta + (ref[i][0] - ra) * k_
            par[i] = [ini, ini + (ref[i][1] - ref[i][0]) * k_]
    m = 0.0
    for p in par:
        p[0] = max(p[0], m); p[1] = max(p[1], p[0]); m = p[0]
    return par, emp


def palabras_de_texto(texto, cps=14.0):
    """Palabras de referencia sintéticas a partir del texto (tiempos proporcionales a las letras)."""
    out, t = [], 0.0
    for w in texto.split():
        d = max(0.12, len(norm(w)) / cps)
        out.append([round(t, 3), round(t + d, 3), w])
        t += d + (0.35 if w[-1] in ".:;," else 0.04)
    return out
