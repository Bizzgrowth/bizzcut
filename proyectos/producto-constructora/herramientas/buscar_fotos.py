# Busca fotos de dominio público (CC0 / PDM) en Openverse y baja miniaturas para elegir.
import json, sys, os, urllib.request, urllib.parse
q, pref = sys.argv[1], sys.argv[2]
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fotos_obra", os.environ.get("CAND","candidatas"))
url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "license": "cc0,pdm", "page_size": 20, "mature": "false", **({"source": sys.argv[3]} if len(sys.argv) > 3 else {})})
d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8.5.0"}), timeout=30))
out = []
for k, r in enumerate(d.get("results", [])):
    w, h = r.get("width") or 0, r.get("height") or 0
    if w and w < 1000: continue
    out.append({"k": f"{pref}{k:02d}", "id": r["id"], "lic": r["license"], "src": r["source"], "w": w, "h": h, "titulo": (r.get("title") or "")[:70], "url": r["url"], "thumb": r.get("thumbnail")})
json.dump(out, open(os.path.join(dst, pref + ".json"), "w"), indent=1, ensure_ascii=False)
for o in out:
    try:
        open(os.path.join(dst, o["k"] + ".jpg"), "wb").write(urllib.request.urlopen(urllib.request.Request(o["thumb"], headers={"User-Agent": "curl/8.5.0"}), timeout=30).read())
    except Exception as e:
        print("x", o["k"], e)
    print(o["k"], o["lic"], o["src"], o["w"], o["h"], o["titulo"])
