"""Effekte für den Stil 'text' v2: Stimmungs-Hintergrund, Glühen, Strahlen, Partikel, Blitz.
Alles mit PIL/numpy, läuft ohne GPU."""
import math, random, re
import numpy as np
from PIL import Image

W, H = 1080, 1920
MOODS = {
    'kalt':   ((8, 30, 66), (4, 10, 26), (80, 170, 255)),
    'heiss':  ((72, 20, 14), (16, 6, 8), (255, 120, 45)),
    'energie': ((58, 46, 6), (14, 10, 4), (255, 205, 60)),
    'nass':   ((14, 40, 70), (6, 12, 26), (90, 200, 240)),
    'essen':  ((8, 56, 44), (4, 16, 16), (70, 230, 160)),
    'neutral': ((34, 18, 78), (8, 8, 24), (170, 110, 255)),
}
RULES = [
    ('energie', r'strom|kosten|energie|spar|euro|geld|teuer|rechnung|standby|ladegerät|steckdose|akku|handy'),
    ('kalt', r'kalt|kühl|frost|\beis\b|zugluft|winter|schimmel|lüft|fenster|tür|rollladen|rollläden'),
    ('heiss', r'heiz|warm|hitze|ofen|herd|kochen|topf|deckel|dusch|heizkörper|thermostat'),
    ('nass', r'wasch|wäsche|trockner|spül|wasser|feucht|beschlag|dampf'),
    ('essen', r'brot|brötchen|apfel|banane|obst|essen|lebensmittel|küche|kaffee|tee'),
]


def mood_for(text):
    for k, rx in RULES:
        if re.search(rx, text, re.I): return k
    return 'neutral'


def lerp(a, b, p): return tuple(int(a[i] + (b[i] - a[i]) * p) for i in range(3))


_cache = {}


def gradient(top, bot):
    k = ('g', top, bot)
    if k not in _cache:
        y = np.linspace(0, 1, H)[:, None, None] ** 1.2
        a = np.array(top, float)[None, None, :]; b = np.array(bot, float)[None, None, :]
        arr = (a + (b - a) * y) * np.ones((1, W, 1))
        yy, xx = np.mgrid[0:H, 0:W]
        v = 1 - 0.38 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2   # Vignette
        arr = arr * v[:, :, None]
        _cache[k] = Image.fromarray(arr.clip(0, 255).astype('uint8'), 'RGB')
    return _cache[k]


def glow(col, size=1100):
    k = ('glow', col, size)
    if k not in _cache:
        yy, xx = np.mgrid[0:size, 0:size]
        r = np.sqrt((xx - size / 2) ** 2 + (yy - size / 2) ** 2) / (size / 2)
        a = (np.clip(1 - r, 0, 1) ** 1.8 * 150).astype('uint8')
        im = Image.new('RGBA', (size, size), col + (0,)); im.putalpha(Image.fromarray(a, 'L'))
        _cache[k] = im
    return _cache[k]


def rays(col, size=1500, n=14):
    k = ('rays', col, size, n)
    if k not in _cache:
        yy, xx = np.mgrid[0:size, 0:size]
        ang = np.arctan2(yy - size / 2, xx - size / 2)
        r = np.sqrt((xx - size / 2) ** 2 + (yy - size / 2) ** 2) / (size / 2)
        a = ((np.sin(ang * n) > 0.15) * np.clip(1 - r, 0, 1) ** 1.2 * 46).astype('uint8')
        im = Image.new('RGBA', (size, size), col + (0,)); im.putalpha(Image.fromarray(a, 'L'))
        _cache[k] = im
    return _cache[k]


def dot(r, col):
    k = ('dot', r, col)
    if k not in _cache:
        s = r * 2; yy, xx = np.mgrid[0:s, 0:s]
        d = np.sqrt((xx - r) ** 2 + (yy - r) ** 2) / r
        a = (np.clip(1 - d, 0, 1) ** 1.3 * 120).astype('uint8')
        im = Image.new('RGBA', (s, s), col + (0,)); im.putalpha(Image.fromarray(a, 'L'))
        _cache[k] = im
    return _cache[k]


def particles(seed, n=22):
    rnd = random.Random(seed)
    return [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(40, 130), rnd.choice((10, 14, 20, 28)), rnd.uniform(0, 6.28)) for _ in range(n)]


def draw_particles(im, ps, t, col):
    for x0, y0, sp, r, ph in ps:
        y = (y0 - t * sp) % (H + 80) - 40
        x = x0 + math.sin(t * 0.9 + ph) * 26
        sprite = dot(r, col)
        im.paste(sprite, (int(x - r), int(y - r)), sprite)


def flash(im, p, col=(255, 255, 255)):
    if p <= 0: return im
    return Image.blend(im, Image.new('RGB', im.size, col), min(1, p))


# ---------- Realistischer Look: Licht, Tiefe, Boden, Spiegelung, Filmkorn ----------
from PIL import ImageFilter

_L = np.array([-0.5, -0.62, 0.6]); _L = _L / np.linalg.norm(_L)
_Hv = _L + np.array([0, 0, 1.0]); _Hv = _Hv / np.linalg.norm(_Hv)


def shade(pic, k=11.0):
    """Gibt dem flachen Icon Volumen: weiche Kanten, Licht von links oben, Glanzpunkt, Randlicht, Verlauf von oben nach unten."""
    w = pic.width; sm = 360
    a = pic.getchannel('A')
    ah = np.asarray(a.resize((sm, sm), Image.BILINEAR).filter(ImageFilter.GaussianBlur(7)), float) / 255
    gy, gx = np.gradient(ah)
    nx, ny, nz = -gx * k * 6, -gy * k * 6, np.ones_like(ah)
    ln = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2); nx, ny, nz = nx / ln, ny / ln, nz / ln
    diff = np.clip(nx * _L[0] + ny * _L[1] + nz * _L[2], 0, 1)
    spec = np.clip(nx * _Hv[0] + ny * _Hv[1] + nz * _Hv[2], 0, 1) ** 28
    yy = np.linspace(0, 1, sm)[:, None]
    fac = (0.74 + 0.5 * diff) * (1.12 - 0.26 * yy)
    up = lambda m: np.asarray(Image.fromarray((np.clip(m, 0, 2) * 127.5).astype('uint8')).resize((w, w), Image.BILINEAR), float) / 127.5
    f = up(fac)[:, :, None]; sp = up(spec * 1.0)[:, :, None]
    rgb = np.asarray(pic.convert('RGB'), float)
    out = np.clip(rgb * f + sp * 120, 0, 255).astype('uint8')
    res = Image.fromarray(out, 'RGB').convert('RGBA'); res.putalpha(a)
    return res


def floor_and_reflection(im, pic, x, y, bob):
    """Boden unter dem Objekt: weicher Kontaktschatten und verblassende Spiegelung."""
    bb = pic.getchannel('A').getbbox()
    if not bb: return
    l, t, r, b = bb; cx = x + (l + r) // 2; by = y + b
    sw = int((r - l) * 1.0); sh = 70
    shd = Image.new('RGBA', (sw + 120, sh + 80), (0, 0, 0, 0))
    ImageDraw_ = __import__('PIL.ImageDraw', fromlist=['ImageDraw'])
    ImageDraw_.Draw(shd).ellipse([60, 40, sw + 60, 40 + sh], fill=(0, 0, 0, int(120 - min(60, bob * 1.5))))
    shd = shd.filter(ImageFilter.GaussianBlur(22))
    im.paste(shd, (cx - shd.width // 2, by - 28), shd)
    crop = pic.crop((l, t, r, b)).transpose(Image.FLIP_TOP_BOTTOM)
    hh = min(crop.height, 170)
    crop = crop.crop((0, 0, crop.width, hh))
    fade = np.tile(np.linspace(0.26, 0, hh)[:, None], (1, crop.width))
    al = (np.asarray(crop.getchannel('A'), float) * fade).astype('uint8')
    crop.putalpha(Image.fromarray(al, 'L'))
    crop = crop.filter(ImageFilter.GaussianBlur(2.5))
    im.paste(crop, (cx - crop.width // 2, by + 18), crop)


def grain(im, t, amp=3):
    rnd = np.random.RandomState(int(t * 30) % 97)
    g = rnd.randn(H // 4, W // 4) * amp
    g = np.asarray(Image.fromarray(np.clip(g + 128, 0, 255).astype('uint8'), 'L').resize((W, H), Image.BILINEAR), float) - 128
    arr = np.asarray(im, float) + g[:, :, None]
    return Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGB')
