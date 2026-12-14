#!/usr/bin/env python3
"""Editor de fondo sobre MLT (el motor de Kdenlive/Shotcut). Arma la edición como XML de MLT y la renderiza por CPU con melt.

Reglas aprendidas (no negociables):
- Nada de GPU: ni movit.*, ni filtros vaapi/vulkan/opencl. melt corre con QT_QPA_PLATFORM=offscreen.
- El perfil va por archivo (-profile ruta); melt ignora el <profile> del XML.
- Cámara: los zooms ENTRAN y SE QUEDAN quietos (keyframe discreto o una entrada corta y luego fijo). Nunca un zoom
  continuo, y nunca un zoom encima de un clip que ya trae su propio movimiento de cámara (los videos de soporte).
- Nada se deforma: cada clip llena su caja recortando (cover), nunca estirando.
- Los sonidos van a tiempo absoluto, una pista por sonido; encadenarlos con huecos los corre si el archivo es más corto.
- Salida: H.264 High 4.0, yuv420p, BT.709 completo (se verifica al final).

Uso:
    from mlt import Edicion
    e = Edicion("vertical")              # 1080x1920 (reels) o "horizontal" 1920x1080 (clases)
    v = e.pista()                        # pistas de video de abajo hacia arriba
    e.clip(v, "presentadora.mp4", t=0, src=(2.0, 6.5), caja=(0, 960, 1080, 960), zoom=[(3.0, 1.15)])
    e.sonido("pop_2", t=1.2)
    e.render("salida.mp4")
"""
import os, subprocess, json, html

FPS = 30
BANCO = "/home/dikay/Documentos/bizzcut/challenge/kit/sonido/banco"
PERFILES = {"vertical": (1080, 1920), "horizontal": (1920, 1080)}


def _p(nombre, valor):
    return f'<property name="{nombre}">{html.escape(str(valor), quote=False)}</property>'


def medir(ruta):
    """(ancho, alto, duración en s, tiene_audio) de un archivo."""
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                                             "-of", "json", ruta]))
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    return v.get("width"), v.get("height"), float(j["format"]["duration"]), any(s["codec_type"] == "audio" for s in j["streams"])


class Edicion:
    def __init__(self, formato="vertical", fondo="#ff000000"):
        self.W, self.H = PERFILES[formato]
        self.formato = formato
        self.prod, self.pistas, self.trans, self.n = [], [], [], 0
        self.fin = 0                      # último fotograma usado
        self.fondo = fondo

    # ---------- utilidades ----------
    def f(self, seg):
        return int(round(seg * FPS))

    def _id(self, pre):
        self.n += 1
        return f"{pre}{self.n}"

    def pista(self, audio=False):
        """Nueva pista (de abajo hacia arriba). Devuelve su índice."""
        self.pistas.append({"items": [], "audio": audio})
        return len(self.pistas) - 1

    def _poner(self, pista, ini, xml_entry, largo):
        self.pistas[pista]["items"].append((ini, largo, xml_entry))
        self.fin = max(self.fin, ini + largo)

    def _caja_cover(self, ancho, alto, caja):
        """Recorte centrado para que un clip ancho x alto llene la caja sin deformarse. Devuelve (izq, der, arriba, abajo) en px fuente."""
        cx, cy, cw, ch = caja
        r_src, r_box = ancho / alto, cw / ch
        if r_src > r_box:                                  # sobra ancho: recorta los lados
            nuevo = alto * r_box
            lado = (ancho - nuevo) / 2
            return int(lado), int(lado), 0, 0
        nuevo = ancho / r_box                              # sobra alto: recorta arriba/abajo
        lado = (alto - nuevo) / 2
        return 0, 0, int(lado), int(lado)

    # ---------- piezas ----------
    def clip(self, pista, ruta, t, src, caja=None, zoom=(), foco=(0.5, 0.5), volumen=1.0, recorte=None, seguir=None, acerca=1.0, escala=None):
        """Clip de video en la pista, desde t (s de la línea de tiempo), tomando src=(in, out) en s del archivo.
        caja=(x, y, w, h) donde se ve (por defecto, toda la pantalla); se llena recortando, sin deformar.
        recorte=(izq, der, arriba, abajo) en px fuente para elegir qué parte se ve (si no, centrado).
        zoom=[(t_relativo, escala), ...]: cada zoom ENTRA en 4 fotogramas y se QUEDA fijo hasta el siguiente (1.0 = sin zoom).
        foco=(fx, fy) punto del cuadro (0–1) hacia el que se hace el zoom.
        seguir=ruta .foco.json (lo escribe render.js): el encuadre sigue la acción (cursor/caret) como un camarógrafo:
          quieto mientras la acción está en la zona segura, y un solo movimiento suave cuando va a salirse (mira adelante).
        acerca=escala extra sobre "llenar la caja" para que la interfaz se lea (1.0 = solo llenar).
        escala=[(t_rel, s, curva), ...]: zoom con curva. curva: "corte" (salta y se queda), "out" (frena al llegar, p. ej.
          asentamiento tras un flash), "inout", "lineal" (Ken Burns lento). El primer punto fija la escala inicial."""
        ancho, alto, dur, tiene_audio = medir(ruta)
        pid = self._id("p")
        self.prod.append(f'<producer id="{pid}">{_p("resource", ruta)}</producer>')
        a, b = self.f(src[0]), self.f(src[1]) - 1
        caja = caja or (0, 0, self.W, self.H)
        if seguir:
            filtros = self._camarografo(seguir, a, b, ancho, alto, caja, acerca)
            filtros += f'<filter mlt_service="qtcrop">{_p("rect", " ".join(map(str, caja)))}{_p("circle", 0)}</filter>'
            largo = b - a + 1
            self._poner(pista, self.f(t), f'<entry producer="{pid}" in="{a}" out="{b}">{filtros}</entry>', largo)
            return self.f(t) + largo
        izq, der, arr, aba = recorte or self._caja_cover(ancho, alto, caja)
        filtros = (f'<filter mlt_service="crop">{_p("left", izq)}{_p("right", der)}{_p("top", arr)}{_p("bottom", aba)}</filter>')
        x, y, w, h = caja
        # los keyframes de un filtro de clip cuentan desde el fotograma de ENTRADA del archivo fuente (a), no desde el inicio del clip
        kf = [f"{a}={x} {y} {w} {h} 1"]
        for tz, s in zoom:
            fz = a + self.f(tz)
            zw, zh = w * s, h * s
            zx, zy = x - (zw - w) * foco[0], y - (zh - h) * foco[1]
            kf.append(f"{max(fz - 1, a)}={kf[-1].split('=')[1]}")      # sostiene el encuadre anterior hasta aquí
            kf.append(f"{fz + 3}={zx:.0f} {zy:.0f} {zw:.0f} {zh:.0f} 1")  # entra en 4 fotogramas y se queda
        if escala:
            kf = self._kf_escala(escala, a, b, x, y, w, h, foco)
        # qtblend (el "Transformar" de Kdenlive, por CPU): el affine de MLT no anima keyframes desde un clip
        filtros += f'<filter mlt_service="qtblend">{_p("rect", ";".join(kf))}{_p("distort", 1)}{_p("rotation", 0)}</filter>'
        if caja != (0, 0, self.W, self.H) or zoom or escala:
            filtros += f'<filter mlt_service="qtcrop">{_p("rect", f"{x} {y} {w} {h}")}{_p("circle", 0)}</filter>'
        if tiene_audio and volumen != 1.0:
            filtros += f'<filter mlt_service="volume">{_p("gain", volumen)}</filter>'
        largo = b - a + 1
        self._poner(pista, self.f(t), f'<entry producer="{pid}" in="{a}" out="{b}">{filtros}</entry>', largo)
        return self.f(t) + largo

    CURVAS = {"out": lambda u: 1 - (1 - u) ** 3, "inout": lambda u: 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2,
              "lineal": lambda u: u}

    def _kf_escala(self, escala, a, b, x, y, w, h, foco):
        """Keyframes de rect para una lista [(t_rel, escala, curva)], muestreando la curva cada 2 fotogramas."""
        def rect(sc):
            zw, zh = w * sc, h * sc
            return f"{x - (zw - w) * foco[0]:.1f} {y - (zh - h) * foco[1]:.1f} {zw:.1f} {zh:.1f} 1"
        t0, s0, _ = escala[0]
        kf = {a: rect(s0)}
        prev_f, prev_s = a + self.f(t0), s0
        for t1, s1, curva in escala[1:]:
            f1 = min(a + self.f(t1), b)
            if curva == "corte":
                kf[max(f1 - 1, prev_f)] = rect(prev_s)
                kf[f1] = rect(s1)
            else:
                kf[prev_f] = rect(prev_s)
                n = max(1, f1 - prev_f)
                for k in range(2, n, 2):
                    kf[prev_f + k] = rect(prev_s + (s1 - prev_s) * self.CURVAS[curva](k / n))
                kf[f1] = rect(s1)
            prev_f, prev_s = f1, s1
        return [f"{f}={r}" for f, r in sorted(kf.items())]

    def color(self, pista, color, t, dur):
        """Bloque de color sólido (p. ej. flash blanco de 2 fotogramas: color="#ffffffff", dur=2/30)."""
        pid = self._id("c")
        largo = max(1, self.f(dur))
        self.prod.append(f'<producer id="{pid}">{_p("mlt_service", "color")}{_p("resource", color)}{_p("length", largo)}</producer>')
        self._poner(pista, self.f(t), f'<entry producer="{pid}" in="0" out="{largo - 1}"/>', largo)

    ACCIONES = {"clic", "doble_clic", "clic_derecho", "escribir", "atajo", "enter", "menu_item", "seleccion", "arrastre", "soltar"}

    def _camarografo(self, ruta_foco, a, b, ancho, alto, caja, acerca, antes=0.45, dur_mov=0.4, margen=0.06):
        """Keyframes de qtblend que encuadran la caja como un camarógrafo: encuadra la ZONA de cada acción del motor
        (clic, escritura, atajo, enter…), llega `antes` s antes de que ocurra con un movimiento suave de `dur_mov` s,
        y se queda quieto entre acciones. No persigue al cursor cuando está estacionado.
        Sin eventos (videos ajenos), cae a seguir el foco por fotograma con zona muerta."""
        d = json.load(open(ruta_foco))
        foco, eventos = d["foco"], d.get("eventos", [])
        k = d["w"] / ancho                                   # foco en px de 1920x1080 → px del archivo
        bx, by, bw, bh = caja
        s = max(bw / ancho, bh / alto) * acerca              # llena la caja (cover) y acerca
        DW, DH = ancho * s, alto * s
        lim = lambda v, hi: max(0.0, min(hi, v))
        pt = lambda v: (v["p"] if isinstance(v, dict) else v)
        def zn(v):
            """La pieza más grande de la cadena que cabe entera en la ventana (con margen); si ninguna cabe, la más chica."""
            z = v.get("z") if isinstance(v, dict) else None
            if not z:
                return None
            cadena = z if isinstance(z[0], list) else [z]
            caben = [c for c in cadena if c[2] / k * s <= bw * (1 - 2 * margen) and c[3] / k * s <= bh * (1 - 2 * margen)]
            return caben[-1] if caben else cadena[0]

        def encuadre(v):
            """Desplazamiento que encuadra la zona (si cabe) con el punto de acción dentro."""
            px, py = pt(v)[0] / k * s, pt(v)[1] / k * s
            z = zn(v)
            if z:
                zx, zy, zw, zh = (c / k * s for c in z)
                cx = zx + zw / 2 if zw <= bw * (1 - 2 * margen) else min(max(px, zx + bw / 2 - bw * margen), zx + zw - bw / 2 + bw * margen)
                cy = zy + zh / 2 if zh <= bh * (1 - 2 * margen) else py
            else:
                cx, cy = px, py
            ox, oy = cx - bw / 2, cy - bh * 0.48
            ox = min(max(ox, px - bw * (1 - margen * 2)), px - bw * margen * 2)   # la acción nunca queda al borde
            oy = min(max(oy, py - bh * (1 - margen * 2)), py - bh * margen * 2)
            return lim(ox, DW - bw), lim(oy, DH - bh)

        def dentro(off, v):
            px, py = pt(v)[0] / k * s - off[0], pt(v)[1] / k * s - off[1]
            if not (bw * margen <= px <= bw * (1 - margen) and bh * margen <= py <= bh * (1 - margen)):
                return False
            z = zn(v)
            if z:
                zx, zy, zw, zh = (c / k * s for c in z)
                if zw <= bw and zh <= bh:                       # si la zona cabe, debe verse entera
                    return zx - off[0] >= 0 and zy - off[1] >= 0 and zx + zw - off[0] <= bw and zy + zh - off[1] <= bh
            return True

        # objetivos: (fotograma de la acción, foco en ese fotograma); escribir largo = varios objetivos siguiendo el caret
        objetivos = []
        for e in eventos:
            if e["tipo"] not in self.ACCIONES:
                continue
            ts = [e["t"]] + ([e["t"] + u * 0.5 for u in range(1, int((e.get("dur") or 0) / 0.5) + 1)] if e["tipo"] == "escribir" else [])
            for t in ts:
                f = self.f(t) + (2 if e["tipo"] != "escribir" else 0)
                if a <= f <= b and f < len(foco) and foco[f]:
                    objetivos.append((f, foco[f]))
        if not objetivos:                                      # sin eventos: cada cambio de foco asentado es un objetivo
            objetivos = [(f, foco[f]) for f in range(a, min(b + 1, len(foco)), 10) if foco[f]]
        primero = objetivos[0][1] if objetivos else next((v for v in foco[a:b + 1] if v), None)
        off = encuadre(primero) if primero else ((DW - bw) / 2, (DH - bh) / 2)
        ease = lambda u: 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2
        kf, libre, n = {a: off}, a, max(2, self.f(dur_mov))
        for f, v in objetivos:
            if dentro(off, v):
                continue
            nuevo = encuadre(v)
            ini = max(libre, f - self.f(antes))                  # llega antes de la acción, sin pisar el movimiento anterior
            kf[ini] = off
            for u in range(1, n + 1):
                e = ease(u / n)
                kf[min(ini + u, b)] = (off[0] + (nuevo[0] - off[0]) * e, off[1] + (nuevo[1] - off[1]) * e)
            off, libre = nuevo, ini + n + 1
        kf[b] = off
        rect = ";".join(f"{f}={bx - ox:.1f} {by - oy:.1f} {DW:.1f} {DH:.1f} 1" for f, (ox, oy) in sorted(kf.items()) if a <= f <= b)
        return f'<filter mlt_service="qtblend">{_p("rect", rect)}{_p("distort", 1)}{_p("rotation", 0)}</filter>'

    def texto(self, pista, txt, t, dur, caja, tam=64, color="#ffffffff", contorno="#ff000000", grosor=6, familia="Inter", peso=800):
        pid = self._id("t")
        self.prod.append(f'<producer id="{pid}">{_p("mlt_service", "color")}{_p("resource", "#00000000")}{_p("length", self.f(dur) + 1)}</producer>')
        x, y, w, h = caja
        fil = (f'<filter mlt_service="qtext">{_p("argument", txt)}{_p("family", familia)}{_p("size", tam)}{_p("weight", peso)}'
               f'{_p("fgcolour", color)}{_p("olcolour", contorno)}{_p("outline", grosor)}{_p("bgcolour", "#00000000")}'
               f'{_p("geometry", f"{x} {y} {w} {h}")}{_p("halign", "center")}{_p("valign", "middle")}</filter>')
        largo = self.f(dur)
        self._poner(pista, self.f(t), f'<entry producer="{pid}" in="0" out="{largo - 1}">{fil}</entry>', largo)

    def sonido(self, nombre, t, db=0.0):
        """Efecto del banco a tiempo absoluto, en su propia pista de audio."""
        ruta = nombre if os.path.isabs(nombre) else os.path.join(BANCO, nombre + ".wav")
        dur = medir(ruta)[2]
        pid = self._id("s")
        self.prod.append(f'<producer id="{pid}">{_p("resource", ruta)}</producer>')
        pista = self.pista(audio=True)
        largo = max(1, self.f(dur))
        fil = f'<filter mlt_service="volume">{_p("gain", round(10 ** (db / 20), 4))}</filter>' if db else ""
        self._poner(pista, self.f(t), f'<entry producer="{pid}" in="0" out="{largo - 1}">{fil}</entry>', largo)

    # ---------- salida ----------
    def xml(self):
        total = self.fin
        out = [f'<producer id="fondo">{_p("mlt_service", "color")}{_p("resource", self.fondo)}{_p("length", total)}</producer>'] + self.prod
        listas = [f'<playlist id="pl0"><entry producer="fondo" in="0" out="{total - 1}"/></playlist>']
        for i, p in enumerate(self.pistas, start=1):
            cur, cuerpo = 0, ""
            for ini, largo, ent in sorted(p["items"]):
                if ini < cur:
                    raise ValueError(f"pista {i}: un clip empieza en el fotograma {ini} pero el anterior termina en {cur} (se pisan)")
                if ini > cur:
                    cuerpo += f'<blank length="{ini - cur}"/>'
                cuerpo += ent
                cur = ini + largo
            listas.append(f'<playlist id="pl{i}">{cuerpo}</playlist>')
        trac = ['<tractor id="edicion">'] + [f'<track producer="pl{i}"/>' for i in range(len(listas))]
        for i, p in enumerate(self.pistas, start=1):
            if not p["audio"]:
                trac.append(f'<transition mlt_service="qtblend">{_p("a_track", 0)}{_p("b_track", i)}{_p("always_active", 1)}</transition>')
            trac.append(f'<transition mlt_service="mix">{_p("a_track", 0)}{_p("b_track", i)}{_p("sum", 1)}{_p("always_active", 1)}</transition>')
        trac.append("</tractor>")
        return '<?xml version="1.0" encoding="utf-8"?>\n<mlt LC_NUMERIC="C" producer="edicion">\n' + "\n".join(out + listas + trac) + "\n</mlt>\n"

    def guardar(self, ruta_mlt):
        open(ruta_mlt, "w").write(self.xml())
        return ruta_mlt

    def render(self, salida, crf=18):
        """Renderiza por CPU con melt y verifica la salida (H.264 High 4.0, yuv420p, BT.709, fotogramas exactos)."""
        base = os.path.splitext(salida)[0]
        mlt = self.guardar(base + ".mlt")
        perfil = base + ".perfil"
        open(perfil, "w").write(f"description={self.formato}\nframe_rate_num={FPS}\nframe_rate_den=1\nwidth={self.W}\nheight={self.H}\n"
                                f"progressive=1\nsample_aspect_num=1\nsample_aspect_den=1\ndisplay_aspect_num={self.W}\n"
                                f"display_aspect_den={self.H}\ncolorspace=709\n")
        env = dict(os.environ, QT_QPA_PLATFORM="offscreen")
        subprocess.run(["melt", "-quiet", "-profile", perfil, mlt, "-consumer", f"avformat:{salida}", "vcodec=libx264", "vprofile=high",
                        "level=40", "pix_fmt=yuv420p", f"crf={crf}", "preset=medium", "color_primaries=bt709", "colorspace=bt709",
                        "x264-params=colorprim=bt709:transfer=bt709:colormatrix=bt709", "acodec=aac", "ab=192k", "real_time=-4"],
                       check=True, env=env)
        v = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                                                "stream=width,height,level,pix_fmt,color_primaries,color_transfer,color_space,nb_read_packets",
                                                "-of", "json", salida]))["streams"][0]
        mal = [k for k, ok in [("tamaño", (v["width"], v["height"]) == (self.W, self.H)), ("nivel", v["level"] == 40),
                               ("pix_fmt", v["pix_fmt"] == "yuv420p"),
                               ("color", all(v.get(c) == "bt709" for c in ("color_primaries", "color_transfer", "color_space"))),
                               ("fotogramas", int(v["nb_read_packets"]) == self.fin)] if not ok]
        if mal:
            raise SystemExit(f"✗ {salida} no cumple: {', '.join(mal)} → {v}")
        print(f"✓ {salida}: {self.W}x{self.H} · H.264 4.0 · BT.709 · {self.fin} fotogramas")
        return salida
