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


def render(sid):
    s, scenes, total = load(sid)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'audio/{sid}.mp3'], capture_output=True, text=True).stdout)
    total = min(total, dur)
    kicker = {'A': 'Fehler?', 'M': 'Mythos?'}.get(s.get('variante'), '')
    out = f'videos/{sid}.mp4'; tmp = f'videos/{sid}_tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', f'audio/{sid}.mp3', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    last = len(scenes) - 1
    for fr in range(int(total * FPS)):
        im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
        frame(d, fr / FPS, scenes, total, kicker, last, im, auto_illu.get(sid) if auto_illu else None)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, out); print(sid, 'ok', round(total, 1), 's')
    else: print(sid, 'FEHLER')


if __name__ == '__main__':
    for a in sys.argv[1:]: render(a)
