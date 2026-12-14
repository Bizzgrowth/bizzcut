"""Gradaciones y filtros del reel v3 (numpy/cv2, RGB uint8 -> RGB uint8). Los usan componer.py y material.py."""
import cv2
import numpy as np


def _curve(pts):
    x = np.arange(256, dtype=np.float32)
    xs, ys = zip(*pts)
    return np.clip(np.interp(x, xs, ys), 0, 255).astype(np.uint8)


def _lut3(img, r, g, b):
    out = np.empty_like(img)
    out[..., 0] = cv2.LUT(img[..., 0], r); out[..., 1] = cv2.LUT(img[..., 1], g); out[..., 2] = cv2.LUT(img[..., 2], b)
    return out


def _sat(img, s):
    f = img.astype(np.float32)
    l = f @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    return np.clip(l[..., None] + s * (f - l[..., None]), 0, 255).astype(np.uint8)


def _luma(img):
    return cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)


_vig = {}


def vineta(img, amount=0.25, size=0.95):
    h, w = img.shape[:2]
    k = (h, w, amount, size)
    if k not in _vig:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 * 0.6 + ((y - h / 2) / (h / 2)) ** 2) / (1.2 * size)
        _vig[k] = (1 - amount * np.clip(d, 0, 1.4) ** 2.2).astype(np.float32)[..., None]
    return np.clip(img.astype(np.float32) * _vig[k], 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- gradación base
def dia(img):
    """Día: cálida y limpia (piel dorada, blancos de ventana sin quemar)."""
    s = _curve([(0, 6), (40, 38), (128, 132), (200, 208), (255, 250)])
    r = _curve([(0, 8), (64, 70), (128, 138), (200, 212), (255, 253)])
    b = _curve([(0, 10), (64, 58), (128, 118), (200, 190), (255, 238)])
    out = _lut3(img, cv2.LUT(r, s), s, cv2.LUT(b, s))
    return vineta(_sat(out, 1.10), 0.22)


def noche(img):
    """Noche: morado elegante (menos magenta en la piel, negros profundos, brillo cálido en la cara)."""
    s = _curve([(0, 4), (30, 22), (128, 134), (210, 222), (255, 252)])
    r = _curve([(0, 6), (128, 134), (255, 255)])
    g = _curve([(0, 4), (128, 128), (255, 248)])
    b = _curve([(0, 14), (128, 120), (255, 236)])
    out = _lut3(img, cv2.LUT(r, s), cv2.LUT(g, s), cv2.LUT(b, s))
    return vineta(_sat(out, 0.92), 0.28)


# ---------------------------------------------------------------- filtros con nombre
def bn(img, grano=0.0, seed=0):
    l = _luma(img)
    l = cv2.LUT(l, _curve([(0, 0), (40, 18), (128, 128), (215, 236), (255, 255)]))
    if grano:
        rng = np.random.default_rng(seed)
        l = np.clip(l.astype(np.int16) + rng.normal(0, grano, l.shape).astype(np.int16), 0, 255).astype(np.uint8)
    return np.repeat(l[..., None], 3, 2)


def moody(img):
    out = _lut3(img, _curve([(0, 10), (128, 112), (255, 225)]), _curve([(0, 18), (128, 120), (255, 232)]),
                _curve([(0, 30), (128, 128), (255, 228)]))
    return vineta(_sat(out, 0.62), 0.45, 0.85)


def cine(img):
    """Cine cálido: teal & orange, contraste de película."""
    f = img.astype(np.float32) / 255
    l = (f @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
    sh = np.array([0.05, 0.22, 0.26], np.float32); hi = np.array([1.0, 0.72, 0.42], np.float32)
    tint = sh * (1 - l) + hi * l
    out = f * 0.62 + tint * l * 0.55
    out = np.clip((out - 0.5) * 1.18 + 0.52, 0, 1)
    return vineta((out * 255).astype(np.uint8), 0.35)


DUO_A = np.array([38, 14, 72], np.float32)      # sombras: morado profundo
DUO_B = np.array([255, 128, 60], np.float32)    # luces: naranja


def duotono(img, a=DUO_A, b=DUO_B):
    l = _luma(img).astype(np.float32) / 255
    l = np.clip((l - 0.08) / 0.84, 0, 1) ** 0.9
    return (a + (b - a) * l[..., None]).astype(np.uint8)


FILTROS = {"moody": moody, "bn": lambda i: bn(i, 6), "cine": cine, "duotono": duotono}


# ---------------------------------------------------------------- efectos del muro (sobre miniaturas)
def vhs(img, k=0):
    out = img.copy(); s = max(2, img.shape[1] // 90)
    out[..., 0] = np.roll(img[..., 0], s, 1); out[..., 2] = np.roll(img[..., 2], -s, 1)
    out[::3] = (out[::3] * 0.72).astype(np.uint8)
    return _sat(out, 1.25)


def glitch(img, k=0):
    out = vhs(img); h = img.shape[0]; rng = np.random.default_rng(k // 2)
    for _ in range(5):
        y = rng.integers(0, h - 12); hh = rng.integers(4, 18); dx = rng.integers(-24, 24)
        out[y:y + hh] = np.roll(out[y:y + hh], dx, 1)
    return out


def pixel(img, k=0):
    h, w = img.shape[:2]
    return cv2.resize(cv2.resize(img, (w // 14, h // 14), interpolation=cv2.INTER_AREA), (w, h), interpolation=cv2.INTER_NEAREST)


def termico(img, k=0):
    return cv2.cvtColor(cv2.applyColorMap(_luma(img), cv2.COLORMAP_INFERNO), cv2.COLOR_BGR2RGB)


def negativo(img, k=0):
    return 255 - img


def espejo(img, k=0):
    w = img.shape[1]; out = img.copy(); out[:, w // 2:] = img[:, :w - w // 2][:, ::-1]
    return out


def pop(img, k=0):
    q = (_sat(img, 1.8) // 64) * 64 + 32
    return q.astype(np.uint8)


def boceto(img, k=0):
    g = _luma(img); inv = 255 - g; bl = cv2.GaussianBlur(inv, (0, 0), 6)
    s = cv2.divide(g, 255 - bl, scale=256)
    return np.repeat(s[..., None], 3, 2)


def neon(img, k=0):
    e = cv2.Canny(cv2.GaussianBlur(_luma(img), (0, 0), 1.2), 40, 110)
    e = cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32)[..., None] / 255
    col = np.array([255, 70, 200], np.float32) * (1 - np.linspace(0, 1, img.shape[0])[:, None, None]) + np.array([60, 220, 255], np.float32) * np.linspace(0, 1, img.shape[0])[:, None, None]
    base = img.astype(np.float32) * 0.18
    return np.clip(base + e * col, 0, 255).astype(np.uint8)


def rayos(img, k=0):
    l = 255 - _luma(img)
    return _lut3(np.repeat(l[..., None], 3, 2), _curve([(0, 0), (255, 170)]), _curve([(0, 0), (255, 230)]), _curve([(0, 10), (255, 255)]))


def sepia(img, k=0):
    l = _luma(img).astype(np.float32)[..., None] / 255
    return np.clip(l * np.array([255, 215, 160]) + 10, 0, 255).astype(np.uint8)


def trama(img, k=0):
    """Semitono (puntos)."""
    h, w = img.shape[:2]; c = 7; g = _luma(img).astype(np.float32) / 255
    small = cv2.resize(g, (w // c, h // c), interpolation=cv2.INTER_AREA)
    out = np.full((h, w), 250, np.uint8)
    for yy in range(small.shape[0]):
        for xx in range(small.shape[1]):
            r = (1 - small[yy, xx]) * c * 0.75
            if r > 0.6: cv2.circle(out, (xx * c + c // 2, yy * c + c // 2), int(round(r)), 20, -1, cv2.LINE_AA)
    return np.repeat(out[..., None], 3, 2)


def ondas(img, k=0):
    h, w = img.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    mx = x + 7 * np.sin(y / 14 + k * 0.5); return cv2.remap(img, mx, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def ojo(img, k=0):
    h, w = img.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (x - w / 2) / (w / 2), (y - h / 2) / (h / 2); r = np.sqrt(nx * nx + ny * ny); f = 1 / (1 + 0.45 * r * r) ** 0.9
    return cv2.remap(img, nx * f * w / 2 + w / 2, ny * f * h / 2 + h / 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def caleido(img, k=0):
    h, w = img.shape[:2]; y0 = int(h * 0.42); q = img[y0:y0 + h // 2, :w // 2]; top = np.concatenate([q, q[:, ::-1]], 1)
    return cv2.resize(np.concatenate([top, top[::-1]], 0), (w, h))


def cian(img, k=0):
    return duotono(img, np.array([8, 30, 60], np.float32), np.array([120, 255, 240], np.float32))


def rosa(img, k=0):
    return duotono(img, np.array([60, 10, 50], np.float32), np.array([255, 170, 220], np.float32))


def lomo(img, k=0):
    return vineta(_sat(_lut3(img, _curve([(0, 0), (128, 140), (255, 255)]), _curve([(0, 0), (128, 128), (255, 250)]), _curve([(0, 30), (128, 110), (255, 220)])), 1.4), 0.8, 0.7)


def contraste(img, k=0):
    return _lut3(img, *[_curve([(0, 0), (70, 30), (128, 128), (190, 230), (255, 255)])] * 3)


def pastel(img, k=0):
    return _sat(_lut3(img, _curve([(0, 70), (255, 255)]), _curve([(0, 60), (255, 250)]), _curve([(0, 80), (255, 255)])), 0.7)


def rgbsplit(img, k=0):
    out = img.copy(); s = 6 + (k % 6)
    out[..., 0] = np.roll(img[..., 0], s, 1); out[..., 2] = np.roll(img[..., 2], -s, 0)
    return out


def posterbn(img, k=0):
    l = _luma(img); return np.repeat(np.where(l > 110, 245, 15).astype(np.uint8)[..., None], 3, 2)


def verde(img, k=0):
    return duotono(img, np.array([0, 20, 0], np.float32), np.array([120, 255, 120], np.float32))


def desenf(img, k=0):
    return cv2.GaussianBlur(img, (0, 0), 4)


def oro(img, k=0):
    return duotono(img, np.array([40, 20, 5], np.float32), np.array([255, 215, 120], np.float32))


MURO = [("DUOTONO", lambda i, k: duotono(i)), ("B/N", lambda i, k: bn(i)), ("VHS", vhs), ("GLITCH", glitch), ("PIXELADO", pixel),
        ("TÉRMICO", termico), ("NEGATIVO", negativo), ("ESPEJO", espejo), ("POP ART", pop), ("BOCETO", boceto), ("NEÓN", neon),
        ("RAYOS X", rayos), ("SEPIA", sepia), ("SEMITONO", trama), ("ONDAS", ondas), ("OJO DE PEZ", ojo), ("CALEIDOSCOPIO", caleido),
        ("CIAN", cian), ("ROSA", rosa), ("LOMO", lomo), ("CONTRASTE", contraste), ("PASTEL", pastel), ("RGB SPLIT", rgbsplit),
        ("CINE CÁLIDO", lambda i, k: cine(i)), ("MOODY", lambda i, k: moody(i)), ("PÓSTER", posterbn), ("MATRIX", verde),
        ("DESENFOQUE", desenf), ("DORADO", oro), ("ZOOM", None), ("SACUDIDA", None), ("CÁMARA LENTA", None)]


# ---------------------------------------------------------------- 16 efectos más para que el muro no repita
def _grano(img, k=0):
    rng = np.random.default_rng(k); n = rng.normal(0, 22, img.shape[:2]).astype(np.int16)[..., None]
    return np.clip(_sat(img, 0.85).astype(np.int16) + n, 0, 255).astype(np.uint8)


def _solar(img, k=0):
    return np.clip(np.where(img > 128, 255 - img, img).astype(np.int16) * 2, 0, 255).astype(np.uint8)


def _infra(img, k=0):
    f = img.astype(np.float32); out = np.stack([f[..., 1] * 1.1 + 40, f[..., 0] * 0.7, f[..., 2] * 0.9 + 30], -1)
    return np.clip(out, 0, 255).astype(np.uint8)


def _mosaico(img, k=0):
    h, w = img.shape[:2]; s = cv2.resize(img, (w // 2, h // 2)); return np.concatenate([np.concatenate([s, s], 1)] * 2, 0)


def _comic(img, k=0):
    e = cv2.Canny(cv2.GaussianBlur(_luma(img), (0, 0), 1.5), 50, 120); p = pop(img); p[e > 0] = 0; return p


def _destello(img, k=0):
    h, w = img.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.exp(-(((x - w * 0.85) / (w * 0.5)) ** 2 + ((y - h * 0.15) / (h * 0.35)) ** 2))[..., None]
    return np.clip(img.astype(np.float32) + g * np.array([255, 150, 60]) * 0.9, 0, 255).astype(np.uint8)


def _arcoiris(img, k=0):
    h = img.shape[0]; hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    hsv[..., 0] = ((np.arange(h)[:, None] * 180 // h + k * 6) % 180).astype(np.uint8); hsv[..., 1] = 200
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)


MURO += [("VIÑETA", lambda i, k: vineta(i, 0.9, 0.6)), ("GRANO", _grano), ("SOLARIZADO", _solar), ("INFRARROJO", _infra),
         ("NOCHE AZUL", lambda i, k: duotono(i, np.array([5, 10, 40], np.float32), np.array([140, 190, 255], np.float32))),
         ("SATURADO", lambda i, k: _sat(i, 2.2)), ("ESPEJO V", lambda i, k: np.concatenate([i[i.shape[0] // 2:][::-1], i[i.shape[0] // 2:]], 0)),
         ("DESVANECIDO", lambda i, k: _lut3(i, *[_curve([(0, 60), (255, 215)])] * 3)),
         ("ROJO", lambda i, k: duotono(i, np.array([30, 0, 0], np.float32), np.array([255, 90, 80], np.float32))),
         ("CÓMIC", _comic), ("MOSAICO", _mosaico), ("RETRO", lambda i, k: _sat(_lut3(i, _curve([(0, 40), (255, 250)]), _curve([(0, 30), (255, 230)]), _curve([(0, 20), (255, 190)])), 0.8)),
         ("DESTELLO", _destello), ("ARCOÍRIS", _arcoiris), ("CROMO", lambda i, k: cv2.cvtColor(cv2.applyColorMap(_luma(i), cv2.COLORMAP_BONE), cv2.COLOR_BGR2RGB)),
         ("TINTA", lambda i, k: duotono(i, np.array([10, 20, 70], np.float32), np.array([235, 235, 225], np.float32)))]
