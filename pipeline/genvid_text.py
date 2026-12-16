"""Textvideo (Stil 'text', dunkel, 1080x1920, 30 fps): Wörter erscheinen im Takt der Stimme, Schlüsselwörter orange.
Aufruf: python3 pipeline/genvid_text.py <skript-id> [...]   braucht audio/<id>.mp3 und audio/<id>.json (pipeline/genvoice3.py)
Ausgabe: videos/<id>.mp4 (ohne Normalisierung, danach agenten/normalisiere_ton.py)."""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

FD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts', 'inter') + '/'
W, H, FPS = 1080, 1920, 30
BG, FG, DIM, ACC, CHIP, RED = (8, 10, 16), (232, 238, 248), (70, 78, 98), (255, 170, 50), (34, 40, 62), (214, 69, 60)
TOP, BOT = 470, 1230          # Textbereich (Cover legt ab y=1236 den Titel darüber)
_f = {}
try:
    sys_path = __import__('sys').path; sys_path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import auto_illu
except Exception as e:
    print('Illustrationen nicht verfügbar:', e); auto_illu = None
IL_TOP, IL_SIZE, TXT_TOP, TXT_BOT = 215, 860, 1000, 1500


def font(w, s):
    k = (w, s)
    if k not in _f: _f[k] = ImageFont.truetype(FD + f'Inter-{w}.otf', s)
    return _f[k]


def norm(w): return re.sub(r'[^\wäöüßÄÖÜ]', '', w).lower()


def load(sid):
    s = json.load(open(f'plan/skripte/{sid}.json', encoding='utf-8'))
    a = json.load(open(f'audio/{sid}.json'))
    text, al = a['text'], a['alignment']
    st, en = al['character_start_times_seconds'], al['character_end_times_seconds']
    pos = 0; scenes = []
    for sc in s['scenes']:
        t = ' '.join(sc['zeilen']); i = text.index(t, pos); pos = i + len(t)
        words = []; j = i
        for w in t.split(' '):
            k = text.index(w, j); words.append((w, st[k], en[k + len(w) - 1])); j = k + len(w)
        scenes.append({'words': words, 'key': {norm(x) for x in sc.get('schluesselwoerter', [])}, 'start': st[i], 'end': en[pos - 1]})
    for n, sc in enumerate(scenes):   # Szene reicht bis zum Start der nächsten
        sc['t0'] = 0.0 if n == 0 else scenes[n]['start'] - 0.12
        sc['t1'] = scenes[n + 1]['start'] - 0.12 if n + 1 < len(scenes) else en[-1] + 0.5
    return s, scenes, en[-1] + 0.5


def layout(d, words, maxh):
    for size in range(96, 52, -4):
        f = font('ExtraBold', size); lines = [[]]; x = 0
        sp = d.textlength(' ', font=f)
        for i, (w, a, b) in enumerate(words):
            ww = d.textlength(w, font=f)
            if x and x + ww > 940: lines.append([]); x = 0
            lines[-1].append((i, w, x, ww)); x += ww + sp
        if len(lines) * int(size * 1.2) <= maxh: break
    return f, lines, int(size * 1.2)


def frame(d, t, scenes, total, kicker, last, im=None, ill=None):
    n = max(i for i, sc in enumerate(scenes) if t >= sc['t0'])
    sc = scenes[n]
    # Kopf
    tw = d.textlength('Kurz erklärt: Alltag', font=font('SemiBold', 34))
    d.rounded_rectangle([60, 150, 60 + tw + 60, 222], radius=36, fill=CHIP)
    d.text((90, 186), 'Kurz erklärt: Alltag', font=font('SemiBold', 34), fill=FG, anchor='lm')
    top, bot = (TXT_TOP, TXT_BOT) if (ill and n < last) else (TOP, BOT)
    if ill and n < last:
        a = min(1, (t - sc['t0']) / 0.3); k = 0.8 + 0.2 * min(1, (t - sc['t0']) / 0.4)
        pic = ill[n](max(0, t - sc['t0'])); sz = int(IL_SIZE * k)
        pic = pic.resize((sz, sz), Image.BILINEAR)
        if a < 1: pic.putalpha(pic.getchannel('A').point(lambda v: int(v * a)))
        im.paste(pic, ((W - sz) // 2, IL_TOP + (IL_SIZE - sz) // 2), pic)
    if n == 0 and kicker and not ill:
        kw = d.textlength(kicker, font=font('ExtraBold', 44))
        d.rounded_rectangle([60, 250, 60 + kw + 64, 330], radius=40, fill=RED)
        d.text((92, 290), kicker, font=font('ExtraBold', 44), fill=(255, 255, 255), anchor='lm')
    if ill and n < last:      # Kurzmodus: höchstens drei Wörter gleichzeitig, groß, im Takt der Stimme
        ws = sc['words']; groups = []; cur = []
        for i, w in enumerate(ws):
            if cur and (len(cur) >= 3 or sum(len(ws[j][0]) for j in cur) + len(w[0]) > 20): groups.append(cur); cur = []
            cur.append(i)
            if w[0][-1] in '.:,?!': groups.append(cur); cur = []
        if cur: groups.append(cur)
        act = [g for g in groups if ws[g[0]][1] <= t + 0.02] or [groups[0]]
        g = act[-1]; txt = ' '.join(ws[i][0] for i in g)
        size = 120
        while d.textlength(txt, font=font('ExtraBold', size)) > 960 and size > 60: size -= 4
        f = font('ExtraBold', size); age2 = t - ws[g[0]][1]
        pop = int(18 * (1 - min(1, max(0, age2) / 0.15)) ** 2)
        tw = sum(d.textlength(ws[i][0] + ' ', font=f) for i in g) - d.textlength(' ', font=f)
        x = (W - tw) / 2; yb = 1240 + pop
        for i in g:
            w = ws[i][0]
            col = ACC if norm(w) in sc['key'] else FG
            d.text((x, yb), w, font=f, fill=col, anchor='ls'); x += d.textlength(w + ' ', font=f)
        d.rounded_rectangle([60, 1750, W - 60, 1762], radius=6, fill=CHIP)
        d.rounded_rectangle([60, 1750, 60 + max(12, int((W - 120) * min(1, t / total))), 1762], radius=6, fill=ACC)
        tw0 = d.textlength('Kurz erklärt: Alltag', font=font('SemiBold', 34))
        d.rounded_rectangle([60, 150, 60 + tw0 + 60, 222], radius=36, fill=CHIP)
        d.text((90, 186), 'Kurz erklärt: Alltag', font=font('SemiBold', 34), fill=FG, anchor='lm')
        return
    f, lines, lh = layout(d, sc['words'], (bot - top))
    block = len(lines) * lh
    y0 = top + (bot - top - block) // 2
    age = t - sc['t0']
    slide = int(40 * (1 - min(1, age / 0.25)) ** 2)      # kurzes Hochgleiten
    if n == last:
        d.rounded_rectangle([40, y0 - 40 + slide, W - 40, y0 + block + 30 + slide], radius=40, fill=(18, 22, 34), outline=ACC, width=5)
    if 3 <= n <= 5 and not ill:      # Schritt-Plakette über dem Text
        cx, cy = 130, y0 - 110 + slide
        d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=ACC)
        d.text((cx, cy + 4), str(n - 2), font=font('ExtraBold', 84), fill=BG, anchor='mm')
        d.text((cx + 90, cy + 4), 'von 3', font=font('SemiBold', 40), fill=DIM, anchor='lm')
    for li, ln in enumerate(lines):
        y = y0 + li * lh + slide
        for (i, w, x, ww) in ln:
            ws, we = sc['words'][i][1], sc['words'][i][2]
            if t < ws: col = DIM
            elif norm(w) in sc['key']: col = ACC
            else: col = FG
            xx = 70 + x
            d.text((xx, y + int(lh * 0.82)), w, font=f, fill=col, anchor='ls')
    # Fortschrittsbalken
    d.rounded_rectangle([60, 1750, W - 60, 1762], radius=6, fill=CHIP)
    d.rounded_rectangle([60, 1750, 60 + max(12, int((W - 120) * min(1, t / total))), 1762], radius=6, fill=ACC)


import math, fx, sfx
SIZE_IL = 1000
REAL = os.environ.get('LOOK') == 'real'


def eob(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def stext(d, xy, txt, f, fill, anchor='ls', sw=9):
    d.text(xy, txt, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))


def segments(sc):
    """Teilt eine Szene alle ~2,3 s in Unterschnitte (neuer Zoom/Blitz), damit alle 2 bis 3 s etwas passiert."""
    a, b = sc['t0'], sc['t1']; n = max(1, round((b - a) / 2.3)); step = (b - a) / n
    return [a + i * step for i in range(n)] + [b]


def frame2(t, sid, s, scenes, total, ill, mood, ps):
    top, bot, gcol = fx.MOODS[mood]
    n = max(i for i, sc in enumerate(scenes) if t >= sc['t0']); sc = scenes[n]; last = len(scenes) - 1
    age = t - sc['t0']
    tint = fx.lerp(gcol, ACC, 0.45) if n % 2 == 0 and n else gcol
    im = fx.gradient(top, bot).copy()
    cx0, cy0 = W // 2, 690
    # Schütteln beim Szenenstart
    amp = 16 * math.exp(-age * 11) * (1.6 if n == 0 else 1)
    ox, oy = int(amp * math.sin(age * 70)), int(amp * math.cos(age * 55))
    g = fx.glow(tint); gs = int(1100 * (1 + 0.05 * math.sin(t * 2.2)))
    gi = g.resize((gs, gs), Image.BILINEAR); im.paste(gi, (cx0 - gs // 2 + ox, cy0 - gs // 2 + oy), gi)
    rr = fx.rays(tint).rotate(t * 7, resample=Image.BILINEAR)
    im.paste(rr, (cx0 - 750 + ox, cy0 - 750 + oy), rr)
    fx.draw_particles(im, ps, t, tint)
    d = ImageDraw.Draw(im)
    # Kopf
    tw = d.textlength('Kurz erklärt: Alltag', font=font('SemiBold', 34))
    d.rounded_rectangle([60, 150, 60 + tw + 60, 222], radius=36, fill=(0, 0, 0, 0) if False else (20, 24, 40))
    d.text((90, 186), 'Kurz erklärt: Alltag', font=font('SemiBold', 34), fill=FG, anchor='lm')
    # Schnitte im Szeneninneren
    seg = segments(sc); si = max(i for i in range(len(seg) - 1) if t >= seg[i]); sage = t - seg[si]
    if n < last and ill:
        pop = eob(min(1, sage / 0.35)); big = 1.0 if si == 0 else 0.0
        zoom = (0.55 + 0.45 * pop) * (1.0 + 0.10 * min(1, (t - seg[si]) / 2.3)) * (1.0 + (0.08 if si % 2 else 0.0))
        wob = math.sin(t * 1.7) * 2.2 + (5 if si % 2 else -5) * (1 - min(1, sage / 0.4))
        bob = math.sin(t * 2.4) * 14
        pic = ill[n](max(0, t - sc['t0']))
        sz = int(SIZE_IL * zoom); pic = pic.resize((sz, sz), Image.BILINEAR).rotate(wob, resample=Image.BILINEAR, expand=False)
        # weicher Schatten
        px, py = cx0 - sz // 2 + ox, cy0 - sz // 2 + oy
        if REAL:      # realistischerer Look (Licht, Schatten, Spiegelung, Filmkorn), per Umgebungsvariable LOOK=real
            pic = fx.shade(pic)
            fx.floor_and_reflection(im, pic, px, py, bob)
        im.paste(pic, (px, py + int(bob)), pic)
        d = ImageDraw.Draw(im)
        if n == 0 and s.get('variante') == 'A':    # Aufkleber
            st = 1 + 0.06 * math.sin(t * 7); lab = 'FEHLER?'; f = font('ExtraBold', int(64 * st))
            w2 = d.textlength(lab, font=f) + 80
            st_im = Image.new('RGBA', (int(w2) + 20, 130), (0, 0, 0, 0)); sd = ImageDraw.Draw(st_im)
            sd.rounded_rectangle([10, 10, w2 + 10, 120], radius=30, fill=(222, 50, 44), outline=(255, 255, 255), width=6)
            sd.text((w2 / 2 + 10, 66), lab, font=f, fill=(255, 255, 255), anchor='mm')
            st_im = st_im.rotate(-7, resample=Image.BILINEAR, expand=True)
            sc_in = eob(min(1, age / 0.4)); sw_ = max(1, int(st_im.width * sc_in)); sh_ = max(1, int(st_im.height * sc_in))
            st_im = st_im.resize((sw_, sh_), Image.BILINEAR)
            im.paste(st_im, (110, 250), st_im); d = ImageDraw.Draw(im)
        if 3 <= n <= 5:      # Schritt-Plakette
            p2 = eob(min(1, age / 0.35)); r = int(78 * p2)
            if r > 0:
                cx, cy = 150, 390
                d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(255, 255, 255))
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACC)
                d.text((cx, cy + 4), str(n - 2), font=font('ExtraBold', int(100 * p2)), fill=BG, anchor='mm')
                stext(d, (cx + 112, cy + 4), 'von 3', font('ExtraBold', 44), FG, 'lm', 6)
    # Text im Takt der Stimme
    if n < last:
        ws = sc['words']; groups = []; cur = []
        for i, w in enumerate(ws):
            if cur and (len(cur) >= 3 or sum(len(ws[j][0]) for j in cur) + len(w[0]) > 18): groups.append(cur); cur = []
            cur.append(i)
            if w[0][-1] in '.:,?!': groups.append(cur); cur = []
        if cur: groups.append(cur)
        act = [gg for gg in groups if ws[gg[0]][1] <= t + 0.02] or [groups[0]]
        gg = act[-1]; words = [ws[i][0] for i in gg]
        a2 = t - ws[gg[0]][1]; pp = eob(min(1, max(0, a2) / 0.22)); scale = 0.78 + 0.22 * pp
        size = int(150 * scale)
        while sum(d.textlength(w + ' ', font=font('ExtraBold', size)) for w in words) > 980 and size > 60: size -= 4
        f = font('ExtraBold', size); spw = d.textlength(' ', font=f)
        tw = sum(d.textlength(w, font=f) for w in words) + spw * (len(words) - 1)
        x = (W - tw) / 2 + ox; yb = 1380 + oy
        for w in words:
            ww = d.textlength(w, font=f)
            if norm(w) in sc['key']:
                d.rounded_rectangle([x - 18, yb - size * 0.86, x + ww + 18, yb + size * 0.2], radius=26, fill=ACC)
                d.text((x, yb), w, font=f, fill=BG, anchor='ls')
            else:
                stext(d, (x, yb), w, f, (255, 255, 255), 'ls', int(size * 0.07))
            x += ww + spw
    else:   # Merksatz: drei Schlagwörter als Chips
        words = s.get('merksatz_woerter', [])
        stext(d, (W // 2 + ox, 330 + oy), 'Merk dir:', font('ExtraBold', 110), (255, 255, 255), 'mm', 10)
        times = []
        for w in words:
            tt = next((a for (x, a, b) in sc['words'] if norm(x) == norm(w)), sc['t0'] + 0.6 + 0.5 * len(times)); times.append(tt)
        y = 520
        for w, tt in zip(words, times):
            if t < tt - 0.05: y += 270; continue
            p3 = eob(min(1, (t - tt + 0.05) / 0.3)); f = font('ExtraBold', 96)
            ww = d.textlength(w.strip('.,'), font=f) + 110; hh = int(190 * p3)
            cyy = y + 95 + oy
            d.rounded_rectangle([W / 2 - ww / 2 * p3, cyy - hh / 2, W / 2 + ww / 2 * p3, cyy + hh / 2], radius=50, fill=ACC, outline=(255, 255, 255), width=6)
            if p3 > 0.6: d.text((W / 2, cyy + 4), w.strip('.,'), font=f, fill=BG, anchor='mm')
            y += 270
        pulse = 1 + 0.05 * math.sin(t * 6)
        stext(d, (W // 2, 1500), 'Speichern für später', font('ExtraBold', int(70 * pulse)), (255, 255, 255), 'mm', 7)
    # Fortschritt
    d.rounded_rectangle([60, 1750, W - 60, 1768], radius=9, fill=(20, 24, 40))
    d.rounded_rectangle([60, 1750, 60 + max(14, int((W - 120) * min(1, t / total))), 1768], radius=9, fill=ACC)
    # Blitz bei Szenen- und Schnittstart
    fa = max(0.0, 1 - age / 0.14) * (0.5 if n else 0.0)
    fb = max(0.0, 1 - sage / 0.10) * 0.18 if si else 0.0
    im = fx.flash(im, max(fa, fb), tint)
    return fx.grain(im, t) if REAL else im


def render(sid):
    s, scenes, total = load(sid)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'audio/{sid}.mp3'], capture_output=True, text=True).stdout)
    total = min(total, dur)
    kicker = {'A': 'Fehler?', 'M': 'Mythos?'}.get(s.get('variante'), '')
    od = os.environ.get('OUTDIR', 'videos'); out = f'{od}/{sid}.mp4'; tmp = f'{od}/{sid}_tmp.mp4'
    last = len(scenes) - 1
    ev = []
    for n_, sc_ in enumerate(scenes):
        if n_: ev += [(sc_['t0'], 'whoosh'), (sc_['t0'] + 0.12, 'pop')]
        if 3 <= n_ <= 5: ev.append((sc_['t0'] + 0.15, 'ding'))
        if n_ < len(scenes) - 1:
            ev += [(x, 'tick') for x in segments(sc_)[1:-1]]
        else:
            for w_ in s.get('merksatz_woerter', []):
                ev.append((next((a for (x, a, b) in sc_['words'] if norm(x) == norm(w_)), sc_['t0'] + 0.8), 'pop'))
    wav = f'{od}/{sid}_sfx.wav'; sfx.build(wav, total, ev)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', f'audio/{sid}.mp3', '-i', wav, '-filter_complex', '[1:a]volume=1.0[v];[2:a]volume=0.4[s];[v][s]amix=inputs=2:duration=first:normalize=0[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24' if REAL else '20', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    last = len(scenes) - 1
    ill = auto_illu.get(sid) if auto_illu else None
    mood = fx.mood_for(s.get('thema', '') + ' ' + ' '.join(' '.join(x['zeilen']) for x in s['scenes'][:3]))
    ps = fx.particles(sid)
    for fr in range(int(total * FPS)):
        if ill:
            im = frame2(fr / FPS, sid, s, scenes, total, ill, mood, ps)
        else:
            im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
            frame(d, fr / FPS, scenes, total, kicker, last, im, None)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    if os.path.exists(wav): os.remove(wav)
    if p.returncode == 0: os.replace(tmp, out); print(sid, 'ok', round(total, 1), 's')
    else: print(sid, 'FEHLER')


if __name__ == '__main__':
    for a in sys.argv[1:]: render(a)
