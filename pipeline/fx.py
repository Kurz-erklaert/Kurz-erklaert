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
