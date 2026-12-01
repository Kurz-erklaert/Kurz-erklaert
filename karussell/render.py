"""Rendert ein Karussell (plan/karussells/<id>.json) zu JPGs 1080x1350 in karussell/<id>/NN.jpg.
Aufruf: python3 karussell/render.py plan/karussells/<id>.json [...]"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont

FD = '/usr/share/fonts/opentype/inter/'
W, H = 1080, 1350
BG, FG, MUT, ACC, CARD = (8, 10, 16), (232, 238, 248), (140, 150, 170), (255, 170, 50), (22, 27, 40)
RED = (214, 69, 60)


def font(w, s):
    return ImageFont.truetype(FD + f'Inter-{w}.otf', s)


def wrap(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def fit(d, text, weight, start, minsize, maxw, maxlines):
    s = start
    while True:
        f = font(weight, s); ls = wrap(d, text, f, maxw)
        if (len(ls) <= maxlines and all(d.textlength(x, font=f) <= maxw for x in ls)) or s <= minsize:
            return f, ls, s
        s -= 4


def chip(d, xy, text, f, fill, fg):
    x, y = xy; tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 56, y + 68], radius=34, fill=fill)
    d.text((x + 28, y + 34), text, font=f, fill=fg, anchor='lm')


def dots(d, i, n):
    r, gap = 8, 30; x0 = W / 2 - (n - 1) * gap / 2
    for k in range(n):
        d.ellipse([x0 + k * gap - r, H - 70 - r, x0 + k * gap + r, H - 70 + r], fill=ACC if k == i else (60, 68, 88))


def slide(fo, i, n):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    typ = fo.get('typ', 'punkt')
    chip(d, (60, 70), 'Kurz erklärt: Alltag', font('SemiBold', 30), (34, 40, 62), FG)
    if typ == 'cover':
        if fo.get('kicker'):
            chip(d, (60, 190), fo['kicker'], font('ExtraBold', 38), RED, (255, 255, 255))
        f, ls, s = fit(d, fo['titel'], 'ExtraBold', 132, 70, 930, 5)
        lh = int(s * 1.12); y = 420
        d.rounded_rectangle([60, y - 6, 76, y + lh * len(ls) - 20], radius=8, fill=ACC)
        for k, ln in enumerate(ls):
            d.text((110, y + k * lh), ln, font=f, fill=ACC if k == len(ls) - 1 else FG, anchor='lt')
        if fo.get('text'):
            f2 = font('Medium', 44)
            for k, ln in enumerate(wrap(d, fo['text'], f2, 900)):
                d.text((60, y + lh * len(ls) + 50 + k * 60), ln, font=f2, fill=MUT)
        d.text((W - 60, 104), 'Wischen  →', font=font('SemiBold', 38), fill=MUT, anchor='rm')
    elif typ == 'schluss':
        d.text((60, 230), 'Merk dir', font=font('ExtraBold', 40), fill=ACC)
        f, ls, s = fit(d, fo['titel'], 'ExtraBold', 110, 60, 940, 5)
        lh = int(s * 1.14); y = 330
        for k, ln in enumerate(ls):
            d.text((60, y + k * lh), ln, font=f, fill=FG, anchor='lt')
        yy = y + lh * len(ls) + 40
        if fo.get('text'):
            f2 = font('Medium', 46)
            for k, ln in enumerate(wrap(d, fo['text'], f2, 940)):
                d.text((60, yy + k * 62), ln, font=f2, fill=MUT)
        d.rounded_rectangle([60, H - 330, W - 60, H - 190], radius=36, fill=CARD)
        d.text((W / 2, H - 260), 'Speichern, damit du es wiederfindest', font=font('Bold', 40), fill=FG, anchor='mm')
    else:
        if fo.get('nr'):
            d.text((60, 190), str(fo['nr']), font=font('ExtraBold', 260), fill=ACC)
            ty = 520
        else:
            ty = 260
        f, ls, s = fit(d, fo['titel'], 'ExtraBold', 96, 56, 940, 3)
        lh = int(s * 1.14)
        for k, ln in enumerate(ls):
            d.text((60, ty + k * lh), ln, font=f, fill=FG, anchor='lt')
        yy = ty + lh * len(ls) + 40
        f2 = font('Medium', 46)
        for k, ln in enumerate(wrap(d, fo.get('text', ''), f2, 940)):
            d.text((60, yy + k * 64), ln, font=f2, fill=MUT)
    dots(d, i, n)
    return im


def render(path):
    c = json.load(open(path, encoding='utf-8')); out = os.path.join('karussell', c['id'])
    os.makedirs(out, exist_ok=True); n = len(c['folien'])
    for i, fo in enumerate(c['folien']):
        slide(fo, i, n).save(os.path.join(out, f'{i + 1:02d}.jpg'), quality=92)
    print(c['id'], n, 'Folien ->', out)


if __name__ == '__main__':
    for p in sys.argv[1:]: render(p)
