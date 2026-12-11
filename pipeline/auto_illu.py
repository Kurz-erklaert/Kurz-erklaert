"""Automatische Illustrationen für den Stil 'text': wählt je Szene ein Icon nach Stichwörtern im Skript.
get(sid) liefert 6 Zeichenfunktionen (Szene 0 bis 5); handgemachte Einträge in illu_specs.ILL haben Vorrang."""
import json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import illu_specs as I
from icons import *

sh = sceneF


def fridge(c, cx, cy, s, t=0.0, frost=False):
    c.rr(cx - 105 * s, cy - 190 * s, cx + 105 * s, cy + 190 * s, 24 * s, fill=(225, 232, 244), out=NAVY, w=9 * s)
    c.line([(cx - 105 * s, cy - 60 * s), (cx + 105 * s, cy - 60 * s)], NAVY, 7 * s)
    c.line([(cx + 70 * s, cy - 150 * s), (cx + 70 * s, cy - 90 * s)], NAVY, 9 * s)
    c.line([(cx + 70 * s, cy - 40 * s), (cx + 70 * s, cy + 40 * s)], NAVY, 9 * s)
    if frost:
        snow(c, cx - 30 * s, cy - 120 * s, 34 * s, ICE, 7 * s)


def oven(c, cx, cy, s, t=0.0):
    c.rr(cx - 150 * s, cy - 140 * s, cx + 150 * s, cy + 140 * s, 26 * s, fill=(70, 80, 105), out=NAVY, w=9 * s)
    c.rr(cx - 110 * s, cy - 70 * s, cx + 110 * s, cy + 100 * s, 14 * s, fill=lerp((30, 36, 52), ORANGE, 0.4 + 0.2 * math.sin(t * 3)))
    for k in (-90, -30, 30, 90):
        c.ell(cx + k * s, cy - 105 * s, 12 * s, fill=GREY)


def bulb(c, cx, cy, s, on=True):
    c.ell(cx, cy - 20 * s, 80 * s, fill=(255, 224, 120) if on else GREY, out=NAVY, w=8 * s)
    c.rr(cx - 36 * s, cy + 50 * s, cx + 36 * s, cy + 110 * s, 8 * s, fill=STEEL, out=NAVY, w=7 * s)
    if on:
        for a in range(0, 360, 45):
            r = math.radians(a)
            c.line([(cx + 105 * s * math.cos(r), cy - 20 * s + 105 * s * math.sin(r)), (cx + 135 * s * math.cos(r), cy - 20 * s + 135 * s * math.sin(r))], ORANGE, 8 * s)


def router(c, cx, cy, s, t=0.0):
    c.rr(cx - 140 * s, cy + 20 * s, cx + 140 * s, cy + 90 * s, 18 * s, fill=(70, 80, 105), out=NAVY, w=8 * s)
    for k in range(3):
        c.ell(cx - 60 * s + k * 60 * s, cy + 55 * s, 8 * s, fill=GREEN)
    for k in range(3):
        c.arc(cx, cy + 10 * s, (50 + 45 * k) * s, 215, 325, ORANGE if (t * 2) % 3 >= k else GREY, 12 * s)


def hud(c, text, size=56, w=420):
    pill(c, 380, 690, w, 84, text, size, NAVY, ORANGE)


# (Regex auf Szenentext + Thema, Zeichenfunktion (c, t))
RULES = [
    (r'schimmel|feucht|beschlag|kondens', lambda c, t: (I.wall(c, 120, 140, 640, 600, 0.5, mold=True), [drop(c, 250 + k * 90, 220 + ((t * 0.5 + k * 0.3) % 1) * 300, 0.8) for k in range(4)])),
    (r'rollladen|rollläden|rollo|vorhang', lambda c, t: I.rolladen(c, 220, 130, 540, 600, min(t / 1.5, 1))),
    (r'fenster|lüft|kipp', lambda c, t: (window(c, 380, 400, 1.5, open_=True), airflow(c, 140, 620, 400, t))),
    (r'heizung|heizkörper|thermostat|entlüft|heizen', lambda c, t: (radiator(c, 380, 420, 1.7, t), sparkle(c, 620, 220 + math.sin(t * 4) * 8, 30))),
    (r'trockner|flusen|schleuder', lambda c, t: I.drum(c, 380, 400, 1.4, 0.9)),
    (r'wasch|wäsche|trommel|eco|vorwäsche', lambda c, t: washer(c, 380, 400, 1.5, t)),
    (r'kühlschrank|gefrier|auftau|vereis|tiefkühl', lambda c, t: fridge(c, 380, 400, 1.5, t, frost=True)),
    (r'backofen|ofen|backen|vorheiz|umluft', lambda c, t: oven(c, 380, 400, 1.5, t)),
    (r'herd|kochplatte|restwärme|topf|deckel|pfanne|kochen', lambda c, t: (I.pot(c, 380, 430, 1.6, steam=True, t=t), I.plate(c, 380, 560, 220, 0.6))),
    (r'kocher|teewasser|kalk|tee\b', lambda c, t: kettle(c, 380, 400, 1.6, t, steam=True)),
    (r'dusch|warmwasser|bad\b', lambda c, t: (showerhead(c, 380, 200, 1.3, t), wavy(c, 330, 640, 1.5, t, (200, 195, 190), n=5))),
    (r'handy|akku|smartphone', lambda c, t: phone(c, 380, 390, 1.5, 0.35 + 0.6 * min(t / 3.0, 1))),
    (r'ladegerät|stecker|steckdose|standby|netzteil', lambda c, t: charger(c, 380, 400, 1.6, off=0.0)),
    (r'wlan|router|internet', lambda c, t: router(c, 380, 400, 1.6, t)),
    (r'fernseher|bildschirm|monitor|\btv\b', lambda c, t: tv(c, 380, 400, 1.6)),
    (r'spülmaschine|geschirr|spülen|tasse', lambda c, t: (cup(c, 380, 400, 1.6, t), [drop(c, 300 + k * 80, 200 + ((t * 0.6 + k * 0.3) % 1) * 160, 0.8) for k in range(3)])),
    (r'tür|zugluft|spalt', lambda c, t: (I.door(c, 380, 360, 1.3, gap=1.0), I.cold_arrows(c, 380, 620, 700, t, 2))),
    (r'schrank|möbel|regal', lambda c, t: I.cabinet(c, 380, 380, 1.2)),
    (r'baum|tanne|pflanze|stern|blume', lambda c, t: I.tree(c, 380, 380, 1.3, t=t)),
    (r'spiegel', lambda c, t: mirror(c, 380, 390, 1.6, 0.5)),
    (r'brille', lambda c, t: glasses(c, 380, 380, 1.5, fog=0.4)),
    (r'brötchen|brot|toast', lambda c, t: bun(c, 380, 400, 1.7, crumbs=True)),
    (r'apfel|obst|banane|zitrone', lambda c, t: apple(c, 380, 390, 2.0)),
    (r'\blicht|lampe|glühbirne|\bled\b|kerze', lambda c, t: bulb(c, 380, 380, 1.7)),
    (r'strom|kosten|energie|spar|euro|geld|teuer|rechnung|cent\b|münze', lambda c, t: (coins(c, 380, 520, 1.5, 4), bolt(c, 380, 250, 1.6))),
    (r'\bkalt|frost|\beis\b|glatt|schnee|winter', lambda c, t: (snow(c, 380, 380, 130, ICE, 14))),
    (r'sonne|hell|wärme|warm', lambda c, t: (sun(c, 380, 380, 110, t), wavy(c, 130, 640, 1.4, t, ORANGE, n=6))),
    (r'wasser|tropf|gieß|nass', lambda c, t: (I.bucket(c, 380, 520, 1.5, fill=min(t / 3, 1)), drop(c, 380, 150 + ((t * 0.7) % 1) * 150, 1.2))),
    (r'uhr|minute|zeit|täglich|stunde|sekunde|lang', lambda c, t: clock(c, 380, 380, 160, t=t * 0.5)),
]


def pick(text):
    for rx, fn in RULES:
        if re.search(rx, text, re.I):
            return fn
    return None


def keyword_card(word):
    def f(c, t):
        sparkle(c, 560, 260 + math.sin(t * 4) * 8, 40); sparkle(c, 200, 400, 28); sparkle(c, 520, 520, 22)
        pill(c, 380, 390, 560, 150, word, 78, NAVY, ORANGE)
    return f


ACCENTS = [
    (r'\bkalt|\bkühl|frost|\beis\b|zugluft|winter', lambda c, t: snow(c, 620, 140, 48, ICE, 9)),
    (r'warm|heiß|hitze|sonne', lambda c, t: sun(c, 620, 140, 44, t)),
    (r'strom|kosten|energie|spar|euro|geld|teuer', lambda c, t: coins(c, 640, 190, 0.7, 3)),
    (r'minute|zeit|täglich|stunde|sekunde|lang|nacht', lambda c, t: clock(c, 630, 150, 52, t=t * 0.5)),
    (r'wasser|tropf|nass|feucht|dampf', lambda c, t: [drop(c, 580 + k * 36, 100 + ((t * 0.6 + k * 0.3) % 1) * 90, 0.7) for k in range(3)]),
    (r'sauber|frisch|neu|ganz|richtig|besser|hilft|helfen', lambda c, t: sparkle(c, 620, 150 + math.sin(t * 4) * 8, 34)),
    (r'\bnie\b|\bkein|\bnicht\b|\bstatt\b|\bohne\b', lambda c, t: (c.line([(560, 100), (680, 220)], RED, 18), c.line([(680, 100), (560, 220)], RED, 18))),
]


def accent(txt, n):
    for rx, fn in ACCENTS:
        if re.search(rx, txt, re.I):
            return fn
    return (lambda c, t: sparkle(c, 620, 150 + math.sin(t * 4) * 8, 34)) if n % 2 else None


def get(sid):
    if sid in I.ILL:
        return I.ILL[sid]
    s = json.load(open(f'plan/skripte/{sid}.json', encoding='utf-8'))
    topic = s.get('thema', '')
    base = pick(topic)
    out = []; last = None
    for n in range(6):
        sc = s['scenes'][n]
        txt = ' '.join(sc['zeilen']) + ' ' + (s['bildideen'][n] if n < len(s.get('bildideen', [])) else '')
        fn = pick(txt) or base
        if fn is None:
            kws = sc.get('schluesselwoerter') or [sc['zeilen'][0].split()[0]]
            fn = keyword_card(kws[0].strip('.,:?!'))
        if fn is last and base is not None and fn is not base:
            pass
        last = fn
        extra = []
        a = accent(txt, n)
        if a and n > 0: extra.append(a)
        kws = sc.get('schluesselwoerter') or []
        if kws and n in (1, 2, 3, 4, 5):
            extra.append(lambda c, t, w=kws[0].strip('.,:?!'): pill(c, 380, 700, max(240, 38 * len(w) + 90), 78, w, 48, NAVY, ORANGE))
        if n == 0 and s.get('variante') == 'A':
            extra.append(lambda c, t: pill(c, 380, 90, 400, 84, 'Fehler?', 54, RED, WHITE))
        if 3 <= n <= 5:
            extra.append(lambda c, t, k=n - 2: badge(c, k, t))
        out.append(sh(lambda c, t, fn=fn, extra=tuple(extra): (fn(c, t), [e(c, t) for e in extra])))
    return out
