# Arma la copia "_soporte" de un día: el corte del usuario + los apoyos encima, con Dayanne en un recuadro en la esquina.
# El corte del usuario NO se toca: se copia a "destino", se importan los mp4 y se edita la copia.
#
# Uso: python3 kit/montaje/armar_soporte.py plan.json
#
# plan.json:
# {
#   "fuente":  "Dia_03/Dia_03.fcproj",              corte del usuario (solo lectura)
#   "destino": "Dia_03/dia_03_soporte.fcproj",      copia que se crea (pregunta antes de pisar una que exista: --pisar)
#   "apoyos_dir": "Dia_03/apoyos_v2",               mp4 de apoyo (se importan los que falten)
#   "linea":   "proyectos/dia-03-.../beats/linea.json",   palabras en tiempo de montaje (linea.py)
#   "camaras":   {"900011": 1060, "900012": 1000},  id de medio → centro horizontal de Dayanne en px (1920 de ancho)
#   "pantallas": {"900013": [20, 703, 380, 1063]},  tomas de pantalla con su cámara incrustada → burbuja x0,y0,x1,y1
#   "apoyos": [
#     {"mp4": "v2_01_gancho.mp4", "a": 5.3, "b": 42.0, "esq": "BR"},
#     {"mp4": "v2_12_crear_skill.mp4", "a": 750.4, "b": 806.83, "tramos": [[750.4, "BR"], [754.0, "TR"]]},
#     {"mp4": "v2_10_orquestar.mp4", "a": 661.0, "a_fijo": true, "b": 701.5, "esq": "BL", "off": 0}
#   ]
# }
#   a, b    segundos del montaje donde va el apoyo (se ajustan al silencio más cercano, ±0,6 s, salvo a_fijo / b_fijo)
#   esq     BR | BL | TR | TL (abajo/arriba, derecha/izquierda) · tramos = cambios de esquina dentro del apoyo
#   off     segundo del mp4 que suena en "a" (por defecto 0)
# Pistas de salida: V1 = Soportes · V2 vacía · V3 = Dayanne (cámaras y pantallas, con su audio enlazado en A1).
import copy, json, os, shutil, subprocess, sys, tempfile

T = 254016000000
FR = T // 30
W, H, BW, BH, M = 1920, 1080, 936, 700, 32   # caja de recorte en la fuente (936×700 → 468×350 a escala 50: nunca entre 33 y 50)


def fval(x):
    return {"value": {"Float": float(x)}}


def cargar_plan():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    plan = json.load(open(args[0]))
    base = os.path.dirname(os.path.abspath(args[0]))
    raiz = '/home/dikay/Documentos/bizzcut/challenge'
    ruta = lambda p: p if os.path.isabs(p) else os.path.join(raiz, p)
    for k in ('fuente', 'destino', 'apoyos_dir', 'linea'):
        plan[k] = ruta(plan[k])
    plan['camaras'] = {int(k): v for k, v in plan.get('camaras', {}).items()}
    plan['pantallas'] = {int(k): v for k, v in plan.get('pantallas', {}).items()}
    return plan


def preparar_copia(plan):
    src, dst = plan['fuente'], plan['destino']
    if os.path.abspath(src) == os.path.abspath(dst):
        raise SystemExit('destino = fuente: el corte del usuario no se toca')
    if os.path.exists(dst) and '--pisar' not in sys.argv:
        raise SystemExit(f'{dst} ya existe: pregúntale al usuario y vuelve a correr con --pisar')
    shutil.copy(src, dst)
    d = json.load(open(dst))
    ya = {it['name'] for it in d['project']['items'].values() if isinstance(it.get('kind'), dict) and 'Media' in it['kind']}
    faltan = [os.path.join(plan['apoyos_dir'], p['mp4']) for p in plan['apoyos'] if p['mp4'] not in ya]
    faltan = sorted(set(faltan))
    if faltan:
        with tempfile.NamedTemporaryFile('w', suffix='.jsonl', delete=False) as f:
            f.write(json.dumps({"id": "file.import", "params": {"paths": faltan}}) + '\n')
            f.write(json.dumps({"id": "file.save", "params": {}}) + '\n')
        subprocess.run(['filmcraft-cli', '--project', dst, 'run', f.name], check=True, stdout=subprocess.DEVNULL)
        print('importados', len(faltan), 'apoyos')


def main():
    plan = cargar_plan()
    preparar_copia(plan)
    LINEA = json.load(open(plan['linea']))
    CAM, SCREEN = plan['camaras'], plan['pantallas']

    def corte_en_silencio(t, rango=0.6):
        """Hueco entre palabras más cercano a t (segundos del montaje), redondeado a fotograma."""
        mejor, dist = t, 9
        for k in range(len(LINEA) - 1):
            e, s2 = LINEA[k][1], LINEA[k + 1][0]
            if s2 >= e:
                m = (e + s2) / 2
                if abs(m - t) < dist and abs(m - t) <= rango:
                    mejor, dist = m, abs(m - t)
        return round(mejor * 30) / 30

    def efectos_esquina(item, esq):
        if item in SCREEN:   # toma de pantalla: queda solo su burbuja, en su sitio y a escala 100
            x0, y0, x1, y1 = SCREEN[item]
            crop = dict(left=x0 / W * 100, right=(W - x1) / W * 100, top=y0 / H * 100, bottom=(H - y1) / H * 100, radius=22)
            pos, esc = (960.0, 540.0), 100.0
        elif item in CAM:
            cx = CAM[item]
            l = cx - BW / 2
            crop = dict(left=l / W * 100, right=(W - l - BW) / W * 100, top=(H - BH) / H * 100, bottom=0.0, radius=44)
            tx = (W - M - 234) if esq[1] == 'R' else (M + 234)
            ty = (H - M - 175) if esq[0] == 'B' else (M + 175)
            pos = (tx - (cx - 960) * 0.5, ty - ((H - BH + H) / 2 - 540) * 0.5)
            esc = 50.0
        else:
            raise SystemExit(f'medio {item} sin entrada en "camaras" ni en "pantallas"')
        rc = {"effect": "rounded_crop", "enabled": True, "params": {"border": fval(0), "border_color": {"value": {"Color": [1.0, 1.0, 1.0, 1.0]}},
              "bottom": fval(crop['bottom']), "feather": fval(0), "left": fval(crop['left']), "radius": fval(crop['radius']),
              "right": fval(crop['right']), "top": fval(crop['top'])}}
        ds = {"effect": "drop_shadow", "enabled": True, "params": {"color": {"value": {"Color": [0.0, 0.0, 0.0, 1.0]}}, "direction": fval(180),
              "distance": fval(10), "only": {"value": {"Bool": False}}, "opacity": fval(30), "softness": fval(48)}}
        return rc, ds, pos, esc

    def aplicar_esquina(clip, esq):
        rc, ds, pos, esc = efectos_esquina(clip['item'], esq)
        efs = [e for e in clip['effects'] if e.get('effect') not in ('rounded_crop', 'drop_shadow')]
        for e in efs:
            if e.get('effect') == 'motion':
                e['params']['position'] = {"value": {"Vec2": {"x": float(pos[0]), "y": float(pos[1])}}}
                e['params']['scale'] = fval(esc)
        clip['effects'] = [rc, ds] + efs

    d = json.load(open(plan['destino']))
    nid = d['project']['next_id']
    S = next(it['kind']['Sequence'] for it in d['project']['items'].values() if isinstance(it.get('kind'), dict) and 'Sequence' in it['kind'])
    llenas = [t for t in S['video_tracks'] if t['items']]
    if len(llenas) != 1:
        raise SystemExit(f'se esperaba el corte en UNA pista de video y hay {len(llenas)} con clips')
    vt, at = llenas[0], S['audio_tracks'][0]
    V = sorted(vt['items'], key=lambda c: c['start'])
    A = {c['link']: c for c in at['items'] if c.get('link') is not None}   # video y audio enlazados comparten el MISMO 'link'

    def nuevo_id():
        nonlocal nid
        nid += 1
        return nid

    def partir(t):
        nonlocal V
        for c in V:
            if c['start'] < t < c['start'] + c['duration']:
                a = A.get(c['link'])
                corte = t - c['start']
                c2 = copy.deepcopy(c); c2['id'] = nuevo_id()
                pares = [(c, c2)]
                if a is not None:
                    a2 = copy.deepcopy(a); a2['id'] = nuevo_id(); pares.append((a, a2))
                    c2['link'] = a2['link'] = nuevo_id()
                for x, x2 in pares:
                    x2['start'] = x['start'] + corte
                    x2['source_in'] = x['source_in'] + int(corte * x['speed'])
                    x2['duration'] = x['duration'] - corte
                    x['duration'] = corte
                V.append(c2)
                if a is not None:
                    A[a2['link']] = a2
                V = sorted(V, key=lambda c: c['start'])
                return

    APO = plan['apoyos']
    # 1) cortes de V3 (y su audio) en los bordes de cada apoyo y en cada cambio de esquina, siempre en silencios
    for p in APO:
        p['A'] = p['a'] if p.get('a_fijo') else corte_en_silencio(p['a'])
        p['B'] = p['b'] if p.get('b_fijo') else corte_en_silencio(p['b'])
        for t in [p['A'], p['B']] + [corte_en_silencio(t) for t, _ in p.get('tramos', [])[1:]]:
            partir(int(round(t * 30)) * FR)

    # 2) esquinas
    for p in APO:
        tramos = p.get('tramos') or [[p['A'], p['esq']]]
        tramos = [[corte_en_silencio(t) if k else p['A'], e] for k, (t, e) in enumerate(tramos)]
        for c in V:
            s = c['start'] / T
            if p['A'] - 1e-3 <= s < p['B'] - 1e-3:
                aplicar_esquina(c, [e for t, e in tramos if t - 1e-3 <= s][-1])

    # 3) apoyos en V1 (si el mp4 se acaba antes del tramo, el resto congela su último fotograma con frame_hold nativo)
    medios = {it['name']: int(k) for k, it in d['project']['items'].items() if isinstance(it.get('kind'), dict) and 'Media' in it['kind']}
    plantilla = [e for e in V[0]['effects'] if e.get('effect') in ('motion', 'opacity', 'time_remap')]
    sop = []
    for p in APO:
        item = medios[p['mp4']]
        ini, fin = int(round(p['A'] * 30)) * FR, int(round(p['B'] * 30)) * FR
        off = p.get('off', 0) + (p['A'] - p['a'])
        efs = copy.deepcopy(plantilla)
        for e in efs:
            if e['effect'] == 'motion':
                e['params']['position'] = {"value": {"Vec2": {"x": 960.0, "y": 540.0}}}
                e['params']['scale'] = fval(100)
        nfr = round(d['project']['items'][str(item)]['kind']['Media']['info']['duration'] / FR)
        src0 = max(0, int(round(off * 30)))
        quiere, tiene = (fin - ini) // FR, nfr - src0
        base = {"label": "Iris", "reverse": False, "enabled": True, "link": None, "group": None, "markers": [],
                "gain_db": 0.0, "frame_hold": None, "scale_to_frame": False, "item": item, "name": p['mp4']}
        if quiere <= tiene:
            sop.append(dict(base, id=nuevo_id(), start=ini, duration=fin - ini, source_in=src0 * FR, speed=1.0, effects=efs))
        else:
            sop.append(dict(base, id=nuevo_id(), start=ini, duration=tiene * FR, source_in=src0 * FR, speed=1.0, effects=efs))
            resto = quiere - tiene
            sop.append(dict(base, id=nuevo_id(), start=ini + tiene * FR, duration=resto * FR, source_in=max(0, nfr - resto) * FR,
                            speed=1.0, frame_hold=(nfr - 1) * FR, effects=copy.deepcopy(efs)))
            print(f'  {p["mp4"]}: congela {resto} fotogramas al final')

    v1 = copy.deepcopy(vt); v1['id'] = nuevo_id(); v1['name'] = 'Soportes'; v1['items'] = sop
    v2 = copy.deepcopy(vt); v2['id'] = nuevo_id(); v2['name'] = 'Video 2'; v2['items'] = []
    vt['name'] = 'Dayanne'; vt['items'] = V
    at['items'] = sorted(list(A.values()) + [c for c in at['items'] if c.get('link') is None], key=lambda c: c['start'])
    S['video_tracks'] = [v1, v2, vt]
    d['project']['next_id'] = nid + 1

    # 4) verificación
    def bajo_apoyo(t):
        return any(c['start'] <= t < c['start'] + c['duration'] for c in sop)
    malos = []
    for c in V:
        en_esq = any(e.get('effect') == 'rounded_crop' for e in c['effects'])
        medio = c['start'] + c['duration'] // 2
        if en_esq and not (bajo_apoyo(c['start']) and bajo_apoyo(c['start'] + c['duration'] - 1)):
            malos.append(f'recuadro sin apoyo debajo en {c["start"] / T:.2f}s')
        if not en_esq and bajo_apoyo(medio):
            malos.append(f'cámara a pantalla completa tapa un apoyo en {c["start"] / T:.2f}s')
    links_v = {c['link'] for c in V if c.get('link') is not None}
    links_a = {c['link'] for c in at['items'] if c.get('link') is not None}
    if links_v != links_a:
        malos.append(f'enlaces video/audio desparejos: {len(links_v ^ links_a)}')
    json.dump(d, open(plan['destino'], 'w'), ensure_ascii=False, separators=(",", ":"))
    print('listo', plan['destino'], '· apoyos', len(sop), '· clips de Dayanne', len(V))
    for p in APO:
        print(f"  {p['mp4']:30s} {p['A']:8.2f}–{p['B']:8.2f}  {p.get('tramos') or p['esq']}")
    if malos:
        print('\n✗ REVISAR:\n  ' + '\n  '.join(malos))
        sys.exit(2)
    print('✓ sin recuadros sueltos, sin apoyos tapados y con audio enlazado')


main()
