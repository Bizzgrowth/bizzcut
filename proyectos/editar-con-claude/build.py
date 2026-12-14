#!/usr/bin/env python3
"""Arma reel.html (capa de gráficos con alfa, 1080x1920) a partir de palabras.json.
Los videos de cámara (toma del Día 1) van en la placa de abajo (placa.py); esta capa deja ventanas transparentes.
Uso: python3 build.py   (después de tiempos.py)."""
import os, sys, json, html as H
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
sys.path.insert(0, os.path.expanduser("~/Documentos/bizzcut/challenge/kit/componentes"))
from componentes import escribir  # noqa: E402

PAL = json.load(open("palabras.json"))
INFO = json.load(open("assets/info.json"))
FIN = round(PAL[-1]["e"] + 0.95, 2)

# ---------------------------------------------------------------- subtítulos (estilo caso-cliente)
# (primera, última, clave_desde, clave_hasta, posición)
CAPS = [(0, 5, 5, 5, "abajo"), (6, 9, 8, 9, "arriba"), (10, 16, 16, 16, "arriba"), (17, 22, 22, 22, "arriba"),
        (23, 25, 25, 25, "arriba"), (26, 28, 28, 28, "arriba"), (29, 36, 35, 36, "arriba"), (37, 42, 39, 39, "arriba"),
        (43, 45, 45, 45, "arriba"), (46, 47, 47, 47, "arriba"), (48, 50, 50, 50, "arriba"), (51, 53, 53, 53, "arriba"),
        (54, 58, 57, 57, "arriba"), (59, 59, 59, 59, "arriba"), (60, 61, 60, 61, "arriba"), (62, 62, 62, 62, "arriba"),
        (63, 65, 65, 65, "arriba"), (66, 69, 68, 68, "arriba"), (70, 72, 72, 72, "arriba"), (73, 75, 75, 75, "arriba"),
        (76, 79, 79, 79, "arriba"), (80, 85, 80, 80, "abajo")]


def limpio(w, clave):
    return w.rstrip(".,:")


def caps_html():
    out = []
    for k, (a, b, ka, kb, pos) in enumerate(CAPS):
        sp = lambda i: f'<span class="wd" id="w{i}">{H.escape(limpio(PAL[i]["w"], ka <= i <= kb))}</span>'
        rel = " ".join(sp(i) for i in range(a, ka))
        cla = " ".join(sp(i) for i in range(ka, kb + 1))
        rem = " ".join(sp(i) for i in range(kb + 1, b + 1))
        cls = "cap cc-sub" + (" claro" if pos == "arriba" and not 54 <= a <= 69 else "")
        top = 360 if pos == "arriba" else 1330
        out.append(f'<div class="{cls}" id="cap{k}" style="left:540px;top:{top}px">'
                   + (f'<span class="l relleno">{rel}</span>' if rel else "")
                   + f'<span class="l clave"><span class="p">{cla}</span></span>'
                   + (f'<span class="l remate">{rem}</span>' if rem else "") + "</div>")
    return "".join(out)


# ---------------------------------------------------------------- escena 2: Claude Code
PEDIDO = "Edita estas tomas como reel: corta silencios y retomas, subtítulos con mi estilo y efectos."
letras = "".join(f'<span class="k">{H.escape(c)}</span>' for c in PEDIDO)
S2 = f'''<div class="L crema" id="s2"><div class="zcam" id="cm2">
 <div class="win" id="win"><div class="wbar"><div class="lights"><span class="r"></span><span class="y"></span><span class="g"></span></div>
  <div class="wtit">dayanne — claude — 80×24</div></div>
  <div class="wbody">
   <div class="tr"><span class="or"> ▐▛███▛█ </span>  <b>Claude Code</b> <span class="gr">v2.1.310</span></div>
   <div class="tr"><span class="or">▝▜██████▀</span>  <span class="gr">Opus 5.5 · Claude Pro</span></div>
   <div class="tr"><span class="or"> ▝▝   ▝▝ </span>  <span class="gr">~/Documentos/bizzcut</span></div>
   <div class="umsg" id="umsg"><span class="gt">&gt;</span> {H.escape(PEDIDO)}</div>
   <div class="out" id="out1"><span class="dot">●</span> <b>Bash</b>(python kit/herramientas/inventario.py tomas/)</div>
   <div class="out" id="out2"><span class="or" id="spg">✻</span> <span class="or">Editando el reel…</span></div>
   <div class="inbox" id="inbox"><span class="gt">&gt;</span><span class="typ" id="typ">{letras}</span><span class="caret" id="car"></span></div>
   <div class="hint" id="hint">? for shortcuts</div>
  </div></div></div></div>'''

# ---------------------------------------------------------------- escena 3: cortar la toma en crudo
PX = 121.6
SEG = [("b0", 25.5, 25.95, "listo", "b"), ("g1", 25.95, 26.45, "0,5 s", "g"), ("b1", 26.45, 27.45, "yo en mi caso", "b"),
       ("r", 27.45, 28.4, "vamos a,", "r"), ("g2", 28.4, 29.8, "silencio 1,4 s", "g"),
       ("b3", 29.8, 32.85, "vamos a buscar unas páginas web como de referencia", "b")]
ONDA = INFO["onda"]


def seg_html():
    out = []
    for sid, a, b, txt, tipo in SEG:
        w = (b - a) * PX
        i0, i1 = int(round((a - 25.5) * PX / 6)), int(round((b - 25.5) * PX / 6))
        bars = "".join(f'<i style="height:{max(4, round(v * 96))}px"></i>' for v in ONDA[i0:i1])
        out.append(f'<div class="seg {tipo}" id="sg-{sid}" style="width:{w:.1f}px"><div class="in" style="width:{w:.1f}px">'
                   f'<div class="wav">{bars}</div><div class="blk"><span>{H.escape(txt)}</span></div>'
                   + ('<div class="tach" id="tach"></div><div class="lab" id="lab-r">retoma</div>' if tipo == "r" else "")
                   + '</div></div>')
    return "".join(out)


S3 = f'''<div class="L" id="s3">
 <div class="hole" id="hole"></div><div class="cover" id="cover3"></div>
 <div class="chip3" id="chip3a"><span class="rd">●</span> Toma en crudo · Día 1</div>
 <div class="chip3 ok" id="chip3b">★ Última toma buena</div>
 <div class="tlp" id="tlp"><div class="tlh"><span>toma_dia1.mov</span><span id="tlh-d">7,4 s</span></div>
  <div class="trk" id="trk">{seg_html()}<div class="phd" id="ph"></div></div></div></div>'''

# ---------------------------------------------------------------- escena 4: medir el estilo (measure_style real)
FICHA = [("Ritmo", "7,4 cortes/min · 192 palabras/min", "f1"), ("Subtítulos", "Inter 700 · 3 palabras · a 73 % de alto", "f2"),
         ("Colores", '<i style="background:#A460E1"></i><i style="background:#A3A4A2"></i><i style="background:#D05AF7"></i> acento #D05AF7', "f3")]
S4 = f'''<div class="L crema" id="s4">
 <div class="rc" id="rc0" style="background-image:url(assets/reel_a.jpg)"></div>
 <div class="rc" id="rc1" style="background-image:url(assets/reel_b.jpg)"></div>
 <div class="rc" id="rc2" style="background-image:url(assets/reel_c.jpg)"></div>
 <div class="scan" id="scan"></div>
 <div class="res" id="res"><div class="cap cc-sub mini"><span class="l relleno">con mi</span><span class="l clave"><span class="p">estilo</span></span></div></div>
 <div class="ficha" id="ficha"><div class="fh"><span class="mono vi">measure_style</span><span>ficha de estilo</span></div>
  {"".join(f'<div class="fr" id="{i}"><span class="fl">{l}</span><span class="fval">{v}</span></div>' for l, v, i in FICHA)}</div>
 <div class="okc" id="okc">✓ Estilo copiado</div></div>'''

# ---------------------------------------------------------------- escena 5: galería de efectos (vistas previas reales)
MOS = "".join(f'<div class="mt" id="mt{i}" style="left:{60 + (i % 6) * 162}px;top:{470 + (i // 6) * 279}px;'
              f'background-image:url(assets/mos_{i:02d}.jpg)"></div>' for i in range(24))
FXC = [("whip", "whip"), ("crash-zoom", "crash-zoom"), ("zoom-blur", "zoom-blur"), ("punch-in", "punch-in"), ("bg-replace", "bg-replace")]
CARDS = "".join(f'<div class="fx" id="fx-{n}" style="background-image:url(assets/fx_{n}.png);background-size:{INFO[n]["n"] * 540}px 960px">'
                f'<span class="fxl">{lab}</span></div>' for n, lab in FXC)
S5 = f'''<div class="L viol" id="s5"><div class="luz" id="luz5"></div><div id="mos">{MOS}</div>{CARDS}
 <div class="macw" id="macw"><div class="wbar"><div class="lights"><span class="r"></span><span class="y"></span><span class="g"></span></div>
  <div class="wtit">Visual Studio Code — Claude Code</div></div><div class="macimg"></div></div></div>'''

# ---------------------------------------------------------------- escena 6: la voz clonada
FRASE = "“Este reel no lo edité yo…”"
S6 = f'''<div class="L crema" id="s6">
 <div class="txc" id="txc"><span class="mono tl6">texto</span><div class="fra">{"".join(f'<span class="lt">{H.escape(c)}</span>' for c in FRASE)}</div></div>
 <div class="mic" id="mic"><svg viewBox="0 0 24 24"><rect x="8.5" y="2.5" width="7" height="12" rx="3.5" fill="#2a1838"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3.5M8.5 21.5h7" stroke="#2a1838" stroke-width="1.8" fill="none" stroke-linecap="round"/></svg><div class="slash" id="slash"></div></div>
 <div class="wv" id="wv">{"".join(f'<i id="b{i}"></i>' for i in range(44))}</div>
 <div class="okc vz" id="vzc">texto → voz clonada</div></div>'''

S1 = '''<div class="L" id="s1"><div class="chip" id="chip1a"><span class="rd">●</span> Toma en crudo</div>
 <div class="chip vi" id="chip1b">✓ Editado por Claude Code</div><div class="strk" id="strk"></div></div>'''
S7 = '''<div class="L" id="s7"><div class="chip vi" id="chip7">✓ Editado por Claude Code</div>
 <div class="cmt" id="cmt"><span class="avt"></span><span class="ct">¿Qué video quieres que edite?</span></div></div>'''

CSS = open("reel.css", encoding="utf-8").read()
cuerpo = (f'<div id="R">{S1}{S3}{S2}{S4}{S5}{S6}{S7}<div class="L flash" id="flash"></div>{caps_html()}</div>')
js = "const PAL = " + json.dumps(PAL) + ";\nconst INFO = " + json.dumps({k: v for k, v in INFO.items() if k != "onda"}) \
     + ";\nconst FIN = " + str(FIN) + ";\nconst CAPS = " + json.dumps(CAPS) + ";\nconst SEG = " + json.dumps(SEG) + ";\n" \
     + open("reel_tl.js", encoding="utf-8").read()
os.makedirs("escenas", exist_ok=True)
open("escenas/reel.js", "w", encoding="utf-8").write(js)
escribir("reel", FIN, cuerpo, CSS, ancho=1080, alto=1920, alfa=True)
json.dump({"fin": FIN, "s3": [PAL[17]["s"] - 0.08, PAL[37]["s"] - 0.08], "s7": PAL[80]["s"] - 0.34, "cut3": PAL[29]["s"] - 0.04, "s1fin": PAL[6]["s"] - 0.08},
          open("cortes.json", "w"))
