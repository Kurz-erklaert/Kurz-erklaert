"""Illustrationen für den Stil 'text': pro Skript-ID sechs Zeichenfunktionen (Szene 0 bis 5), Zeichenfläche 760x760.
Nutzt die Icons aus icons.py. Die Merksatz-Szene (letzte) hat keine Illustration."""
import math
from icons import *


def pot(c, cx, cy, s, lid=False, t=0.0, steam=False, level=0.6, lid_off=0):
    c.line([(cx - 125 * s, cy - 40 * s), (cx - 165 * s, cy - 40 * s)], NAVY, 14 * s)
    c.line([(cx + 125 * s, cy - 40 * s), (cx + 165 * s, cy - 40 * s)], NAVY, 14 * s)
    c.rr(cx - 120 * s, cy - 70 * s, cx + 120 * s, cy + 90 * s, 22 * s, fill=STEEL, out=NAVY, w=9 * s)
    c.rr(cx - 108 * s, cy - 18 * s + (1 - level) * 70 * s, cx + 108 * s, cy + 80 * s, 14 * s, fill=WATER) if not lid else None
    if lid:
        c.rr(cx - 135 * s + lid_off, cy - 100 * s, cx + 135 * s + lid_off, cy - 64 * s, 14 * s, fill=GREY, out=NAVY, w=8 * s)
        c.ell(cx + lid_off, cy - 118 * s, 14 * s, fill=ORANGE)
    if steam:
        wavy(c, cx - 50 * s, cy - 100 * s, s, t, PUFF, n=4)
        wavy(c, cx + 40 * s, cy - 100 * s, s, t + 1, PUFF, n=4)


def plate(c, cx, cy, w, hot=0.0):
    c.rr(cx - w, cy, cx + w, cy + 34, 12, fill=lerp(GREY, RED, hot), out=NAVY, w=6)


def cabinet(c, cx, cy, s, gap=0.0):
    c.rr(cx - 120 * s, cy - 190 * s, cx + 120 * s, cy + 190 * s, 14 * s, fill=WOOD, out=NAVY, w=10 * s)
    c.line([(cx, cy - 185 * s), (cx, cy + 185 * s)], NAVY, 7 * s)
    c.ell(cx - 22 * s, cy, 9 * s, fill=NAVY); c.ell(cx + 22 * s, cy, 9 * s, fill=NAVY)


def wall(c, x0, y0, x1, y1, cold=0.0, mold=False):
    c.rr(x0, y0, x1, y1, 6, fill=lerp(GREY, SKY, cold), out=NAVY, w=6)
    if mold:
        for dx, dy, r in ((20, 80, 26), (60, 130, 18), (30, 160, 14), (80, 70, 12)):
            c.ell(x0 + dx, y0 + dy, r, fill=DARKG)


def bucket(c, cx, cy, s, fill=0.0):
    c.poly([(cx - 90 * s, cy - 80 * s), (cx + 90 * s, cy - 80 * s), (cx + 70 * s, cy + 90 * s), (cx - 70 * s, cy + 90 * s)], STEEL)
    if fill > 0:
        h = 150 * s * fill
        c.poly([(cx - 70 * s, cy + 90 * s - h), (cx + 70 * s, cy + 90 * s - h), (cx + 70 * s, cy + 90 * s), (cx - 70 * s, cy + 90 * s)], WATER)
    c.arc(cx, cy - 80 * s, 90 * s, 180, 360, NAVY, 8 * s)


def knob(c, cx, cy, s, ang):
    c.ell(cx, cy, 90 * s, fill=GREY, out=NAVY, w=9 * s)
    a = math.radians(ang)
    c.line([(cx, cy), (cx + 70 * s * math.cos(a), cy + 70 * s * math.sin(a))], ORANGE, 14 * s)
    c.ell(cx, cy, 14 * s, fill=NAVY)


def paper(c, cx, cy, s, out_=0.0):
    c.rr(cx - 60 * s + out_, cy - 80 * s, cx + 60 * s + out_, cy + 80 * s, 6 * s, fill=WHITE, out=NAVY, w=5 * s)


def bar(c, x, y, w, h, frac, col):
    c.rr(x, y, x + w, y + h, 12, fill=GREY, out=NAVY, w=4)
    c.rr(x, y, x + max(10, w * frac), y + h, 12, fill=col)


def drum(c, cx, cy, s, fill=0.0, t=0):
    c.rr(cx - 150 * s, cy - 160 * s, cx + 150 * s, cy + 160 * s, 30 * s, fill=(70, 80, 105), out=NAVY, w=10 * s)
    c.ell(cx, cy + 10 * s, 105 * s, fill=(30, 36, 52), out=NAVY, w=8 * s)
    if fill > 0:
        c.ell(cx, cy + 10 * s, 95 * s * fill, fill=lerp((90, 120, 190), WHITE, 0.3))


def rolladen(c, x0, y0, x1, y1, p):
    c.rr(x0, y0, x1, y1, 8, fill=SKY, out=NAVY, w=8)
    h = (y1 - y0) * p
    for k in range(int(h // 22)):
        c.rr(x0, y0 + k * 22, x1, y0 + k * 22 + 18, 4, fill=lerp(GREY, WHITE, 0.3), out=NAVY, w=3)


def cold_arrows(c, x, y0, y1, t, n=3):
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1
        yy = y0 + (y1 - y0) * k / max(1, n - 1)
        c.line([(x - 60 + ph * 80, yy), (x + 20 + ph * 80, yy)], ICE, 12)


def heat_arrows(c, x, y, t, n=3, up=True):
    for k in range(n):
        ph = (t * 0.7 + k / n) % 1
        yy = y - ph * 140 if up else y + ph * 140
        c.line([(x + (k - 1) * 60, yy), (x + (k - 1) * 60, yy - 40)], ORANGE, 12)


sh = sceneF

ILL = {
 's3_20_kippfenster': [
  sh(lambda c, t: (window(c, 380, 400, 1.5, open_=True), clock(c, 600, 170, 60, t=t * 0.3), sparkle(c, 140, 250, 28))),
  sh(lambda c, t: (window(c, 380, 410, 1.5), c.line([(250, 245), (510, 245)], NAVY, 6), airflow(c, 520, 640, 300, t * 0.3))),
  sh(lambda c, t: (window(c, 380, 410, 1.5, mist=min(t / 2, 1), mold=True), snow(c, 640, 150, 50, ICE, 9))),
  sh(lambda c, t: (radiator(c, 380, 480, 1.6, 0), hand(c, 380, 250, 1.1, wr=-0.3 * min(t, 1)), badge(c, 1, t))),
  sh(lambda c, t: (window(c, 380, 400, 1.5, open_=True), airflow(c, 140, 620, 400, t), pill(c, 380, 690, 330, 80, '3–5 Min.', 50, NAVY, ORANGE), badge(c, 2, t))),
  sh(lambda c, t: (clock(c, 380, 360, 150, t=t * 0.5), pill(c, 380, 640, 330, 80, '3–4× am Tag', 46, NAVY, ORANGE), badge(c, 3, t))),
 ],
 's3_14_fensterdichtung': [
  sh(lambda c, t: (window(c, 380, 400, 1.5), cold_arrows(c, 120, 260, 520, t), snow(c, 640, 150, 50, ICE, 9))),
  sh(lambda c, t: (window(c, 380, 400, 1.5), heat_arrows(c, 640, 540, t, up=False), wavy(c, 130, 640, 1.4, t, ORANGE, n=6))),
  sh(lambda c, t: (c.rr(150, 300, 610, 460, 20, fill=SKY, out=NAVY, w=9), c.rr(150, 440, 610, 480, 10, fill=(90, 90, 100)), cold_arrows(c, 380, 520, 640, t, 2))),
  sh(lambda c, t: (window(c, 380, 400, 1.5), paper(c, 250, 400, 0.9, out_=min(t, 1) * -0), badge(c, 1, t))),
  sh(lambda c, t: (window(c, 380, 400, 1.5), paper(c, 250 - min(t, 1.5) * 40, 400, 0.9, ), glass(c, 560, 250, 1.1, 0.5), badge(c, 2, t))),
  sh(lambda c, t: (rolladen(c, 200, 140, 560, 560, min(t / 1.5, 1)), pill(c, 380, 650, 360, 80, 'nachts zu', 50, NAVY, ORANGE), badge(c, 3, t))),
 ],
 's3_13_schrankwand': [
  sh(lambda c, t: (wall(c, 120, 120, 640, 620, 0.3, mold=True), cabinet(c, 380, 380, 1.1), pill(c, 380, 90, 400, 84, 'Fehler?', 54, RED, WHITE))),
  sh(lambda c, t: (wall(c, 90, 150, 200, 600, 0.9), cabinet(c, 360, 380, 1.1), snow(c, 140, 110, 44, ICE, 8))),
  sh(lambda c, t: (wall(c, 90, 150, 200, 600, 0.9, mold=True), cabinet(c, 360, 380, 1.1), [drop(c, 215, 250 + ((t * 0.5 + k * 0.3) % 1) * 280, 0.7) for k in range(3)], heat_arrows(c, 600, 560, t))),
  sh(lambda c, t: (wall(c, 90, 150, 200, 600, 0.9), cabinet(c, 360 + 40 * min(t, 1), 380, 1.1), pill(c, 380, 660, 360, 80, '≈ 10 cm', 52, NAVY, ORANGE), badge(c, 1, t))),
  sh(lambda c, t: (wall(c, 90, 150, 200, 600, 0.9), wall(c, 560, 150, 670, 600, 0.0), cabinet(c, 420 + (130 * min(t / 1.5, 1)), 380, 0.9), badge(c, 2, t))),
  sh(lambda c, t: (window(c, 250, 380, 1.1, open_=True), radiator(c, 530, 450, 1.0, t), airflow(c, 100, 400, 380, t), badge(c, 3, t))),
 ],
 's3_21_schleudern': [
  sh(lambda c, t: (drum(c, 380, 400, 1.4, 1.0), coins(c, 380, 640, 1.2, 3), pill(c, 380, 90, 400, 84, 'Fehler?', 54, RED, WHITE))),
  sh(lambda c, t: (drum(c, 380, 400, 1.4, 0.9), [drop(c, 300 + k * 80, 150 + ((t * 0.7 + k * 0.3) % 1) * 120, 0.7) for k in range(3)])),
  sh(lambda c, t: (bar(c, 150, 220, 460, 60, 0.95, RED), bar(c, 150, 400, 460, 60, 0.3, GREEN), pill(c, 380, 160, 280, 60, 'Trockner', 36, NAVY, ORANGE), pill(c, 380, 340, 280, 60, 'Schleudern', 36, NAVY, ORANGE), bolt(c, 380, 580, 1.4))),
  sh(lambda c, t: (knob(c, 380, 380, 1.6, 200 + 100 * min(t / 1.5, 1)), pill(c, 380, 650, 360, 80, '1400 U/min', 46, NAVY, ORANGE), badge(c, 1, t))),
  sh(lambda c, t: (drum(c, 380, 400, 1.4, 0.8), badge(c, 2, t))),
  sh(lambda c, t: (window(c, 560, 380, 1.1, open_=True), c.line([(120, 250), (360, 250)], NAVY, 10), [c.rr(150 + k * 70, 260, 200 + k * 70, 400, 8, fill=lerp(SKY, WHITE, 0.3), out=NAVY, w=4) for k in range(3)], badge(c, 3, t))),
 ],
 's3_10_ecoprogramm': [
  sh(lambda c, t: (washer(c, 380, 400, 1.5, t), sparkle(c, 620, 200 + math.sin(t * 4) * 8, 30), pill(c, 380, 90, 260, 80, 'ECO', 52, GREEN, BG))),
  sh(lambda c, t: (clock(c, 380, 360, 160, t=t * 0.4), pill(c, 380, 640, 400, 80, '3 Std. 30 Min.', 46, NAVY, ORANGE))),
  sh(lambda c, t: (bolt(c, 250, 330, 2.0, RED), wavy(c, 520, 560, 1.4, t, ORANGE, n=5), pill(c, 380, 90, 420, 80, 'Aufheizen', 50, NAVY, ORANGE))),
  sh(lambda c, t: (knob(c, 380, 360, 1.6, 150 + 60 * min(t / 1.0, 1)), pill(c, 380, 640, 260, 80, 'ECO', 56, GREEN, BG), badge(c, 1, t))),
  sh(lambda c, t: (drum(c, 380, 400, 1.4, 0.85), badge(c, 2, t))),
  sh(lambda c, t: (pill(c, 380, 280, 300, 130, '30 °C', 80, NAVY, ORANGE), snow(c, 380, 520, 60, ICE, 10), badge(c, 3, t))),
 ],
 's3_03_topfdeckel': [
  sh(lambda c, t: (pot(c, 380, 430, 1.6, steam=True, t=t), plate(c, 380, 560, 220, 0.6), pill(c, 380, 90, 400, 84, 'Fehler?', 54, RED, WHITE))),
  sh(lambda c, t: (pot(c, 300, 450, 1.3, steam=True, t=t), pot(c, 620, 560, 0.6, lid=True))),
  sh(lambda c, t: (pot(c, 380, 450, 1.5, steam=True, t=t), heat_arrows(c, 380, 250, t), wavy(c, 130, 650, 1.4, t, ORANGE, n=6))),
  sh(lambda c, t: (pot(c, 380, 470, 1.5, lid=True, lid_off=int(200 * max(0.0, 1 - t / 1.0))), badge(c, 1, t))),
  sh(lambda c, t: (pot(c, 380, 400, 1.3), plate(c, 380, 520, 190, 0.7), c.ell(380, 580, 8, fill=NAVY), badge(c, 2, t))),
  sh(lambda c, t: (pot(c, 380, 420, 1.3, level=0.2), drop(c, 380, 150 + ((t * 0.7) % 1) * 100, 1.0), pill(c, 380, 660, 330, 80, 'wenig Wasser', 46, NAVY, ORANGE), badge(c, 3, t))),
 ],
 's3_16_duschwasser': [
  sh(lambda c, t: (showerhead(c, 380, 200, 1.3, t), wavy(c, 330, 640, 1.5, t, (200, 195, 190), n=5))),
  sh(lambda c, t: (c.rr(250, 140, 510, 580, 40, fill=(70, 80, 105), out=NAVY, w=10), c.ell(380, 300, 70, fill=ORANGE), bolt(c, 380, 300, 1.3, BG), drop(c, 380, 520, 1.3))),
  sh(lambda c, t: (bar(c, 150, 220, 460, 60, min(t / 2, 1), WATER), bar(c, 150, 400, 460, 60, min(t / 2, 1), RED), pill(c, 380, 160, 280, 60, 'Wasser', 36, NAVY, ORANGE), pill(c, 380, 340, 280, 60, 'Energie', 36, NAVY, ORANGE))),
  sh(lambda c, t: (bucket(c, 380, 520, 1.5, fill=min(t / 3, 1)), showerhead(c, 380, 140, 0.9, t), clock(c, 600, 300, 60, t=t), badge(c, 1, t))),
  sh(lambda c, t: (showerhead(c, 380, 250, 1.4, t * 0.5), sparkle(c, 600, 160, 34), pill(c, 380, 650, 300, 80, 'Sparkopf', 50, NAVY, ORANGE), badge(c, 2, t))),
  sh(lambda c, t: (knob(c, 380, 360, 1.5, 300 - 120 * min(t / 1.0, 1)), drop(c, 600, 200, 1.0), pill(c, 380, 650, 360, 80, 'abdrehen', 50, NAVY, ORANGE), badge(c, 3, t))),
 ],
}


# ---------- Dezember-Themen (11.12.2026) ----------
GREENT = (60, 150, 90); BROWN = (150, 105, 70)


def tree(c, cx, cy, s, needles=1.0, t=0.0, drop_needles=False):
    c.rr(cx - 16 * s, cy + 150 * s, cx + 16 * s, cy + 215 * s, 4 * s, fill=BROWN)
    for k, (w, y) in enumerate(((150, 120), (115, 40), (80, -40))):
        col = lerp((150, 130, 80), GREENT, needles)
        c.poly([(cx - w * s, cy + y * s + 50 * s), (cx + w * s, cy + y * s + 50 * s), (cx, cy + y * s - 70 * s)], col)
    c.ell(cx, cy - 120 * s, 10 * s, fill=ORANGE)
    if drop_needles:
        for k in range(6):
            ph = (t * 0.5 + k / 6) % 1
            c.line([(cx - 130 * s + k * 52 * s, cy + 80 * s + ph * 140 * s), (cx - 124 * s + k * 52 * s, cy + 92 * s + ph * 140 * s)], GREENT, 5 * s)


def stand(c, cx, cy, s, water=0.5):
    c.rr(cx - 90 * s, cy, cx + 90 * s, cy + 80 * s, 14 * s, fill=(190, 60, 55), out=NAVY, w=7 * s)
    c.rr(cx - 76 * s, cy + 80 * s * (1 - water), cx + 76 * s, cy + 74 * s, 8 * s, fill=WATER) if water > 0 else None
    c.rr(cx - 16 * s, cy - 120 * s, cx + 16 * s, cy + 8 * s, 4 * s, fill=BROWN)


def saw(c, cx, cy, s, t=0.0):
    x = math.sin(t * 8) * 18 * s
    c.rr(cx - 130 * s + x, cy - 22 * s, cx + 100 * s + x, cy + 22 * s, 6 * s, fill=STEEL, out=NAVY, w=5 * s)
    c.rr(cx + 100 * s + x, cy - 34 * s, cx + 170 * s + x, cy + 34 * s, 14 * s, fill=ORANGE, out=NAVY, w=6 * s)


def can(c, cx, cy, s, t=0.0):
    c.rr(cx - 80 * s, cy - 50 * s, cx + 60 * s, cy + 80 * s, 16 * s, fill=WATER, out=NAVY, w=8 * s)
    c.line([(cx + 60 * s, cy + 10 * s), (cx + 150 * s, cy - 60 * s)], NAVY, 12 * s)
    for k in range(3):
        ph = (t * 0.8 + k * 0.3) % 1
        drop(c, cx + 165 * s, cy - 40 * s + ph * 150 * s, 0.6 * s)


def rack(c, cx, cy, s, gaps=False):
    c.line([(cx - 150 * s, cy + 160 * s), (cx - 90 * s, cy - 90 * s), (cx + 90 * s, cy - 90 * s), (cx + 150 * s, cy + 160 * s)], STEEL, 10 * s)
    c.line([(cx - 120 * s, cy + 30 * s), (cx + 120 * s, cy + 30 * s)], STEEL, 8 * s)
    xs = (-70, 0, 70) if gaps else (-95, -60, -25, 10, 45, 80)
    for i, x in enumerate(xs):
        c.rr(cx + x * s - 22 * s, cy - 85 * s, cx + x * s + 22 * s, cy - 10 * s, 6 * s, fill=lerp(SKY, WHITE, 0.2 * (i % 3)), out=NAVY, w=4 * s)


def moon(c, cx, cy, s):
    c.ell(cx, cy, 60 * s, fill=(250, 235, 170))
    c.ell(cx + 30 * s, cy - 14 * s, 54 * s, fill=BG)


def door(c, cx, cy, s, gap=0.0):
    c.rr(cx - 110 * s, cy - 220 * s, cx + 110 * s, cy + 190 * s, 8 * s, fill=WOOD, out=NAVY, w=9 * s)
    c.ell(cx + 70 * s, cy, 10 * s, fill=NAVY)
    c.rr(cx - 110 * s, cy + 190 * s, cx + 110 * s, cy + 190 * s + max(6, 26 * gap) * s, 2 * s, fill=ICE)


def curtain(c, x0, y0, x1, y1):
    c.rr(x0, y0, x1, y1, 10, fill=(150, 70, 90), out=NAVY, w=6)
    for k in range(5):
        c.line([(x0 + (x1 - x0) * (k + 0.5) / 5, y0 + 10), (x0 + (x1 - x0) * (k + 0.5) / 5, y1 - 10)], (110, 45, 65), 5)


ILL.update({
 's3_27_waeschetrocknen': [
  sh(lambda c, t: (rack(c, 330, 420, 1.3), wall(c, 560, 200, 700, 560, 0.4, mold=True), pill(c, 380, 90, 400, 84, 'Fehler?', 54, RED, WHITE))),
  sh(lambda c, t: (window(c, 520, 400, 1.2), rack(c, 190, 450, 0.8), pill(c, 380, 690, 300, 80, 'zu', 52, RED, WHITE))),
  sh(lambda c, t: (rack(c, 380, 520, 1.1), [drop(c, 220 + k * 70, 330 - ((t * 0.6 + k * 0.3) % 1) * 200, 0.8) for k in range(5)], wall(c, 120, 120, 640, 150, 0.8))),
  sh(lambda c, t: (washer(c, 380, 400, 1.5, t * 2), badge(c, 1, t))),
  sh(lambda c, t: (rack(c, 380, 420, 1.5, gaps=True), badge(c, 2, t))),
  sh(lambda c, t: (window(c, 380, 400, 1.5, open_=True), airflow(c, 140, 620, 400, t), badge(c, 3, t))),
 ],
 's3_30_rolllaeden': [
  sh(lambda c, t: (window(c, 380, 420, 1.5), moon(c, 600, 150, 0.9), [c.line([(520 + k * 40 + ((t * 0.6 + k * 0.3) % 1) * 90, 400 + k * 60), (570 + k * 40 + ((t * 0.6 + k * 0.3) % 1) * 90, 400 + k * 60)], RED, 12) for k in range(3)])),
  sh(lambda c, t: (window(c, 380, 420, 1.5), heat_arrows(c, 380, 450, t), snow(c, 620, 150, 50, ICE, 9))),
  sh(lambda c, t: (rolladen(c, 220, 130, 540, 600, min(t / 1.5, 1)), heat_arrows(c, 380, 760, 0, 0) if False else None)),
  sh(lambda c, t: (rolladen(c, 220, 200, 540, 620, 1.0), moon(c, 600, 120, 0.8), badge(c, 1, t))),
  sh(lambda c, t: (curtain(c, 190, 120, 340, 560), radiator(c, 520, 470, 1.1, t), c.line([(340, 400), (440, 400)], RED, 10), badge(c, 2, t))),
  sh(lambda c, t: (window(c, 380, 430, 1.4, open_=True), sun(c, 560, 160, 70, t), badge(c, 3, t))),
 ],
 's3_25_weihnachtsbaum': [
  sh(lambda c, t: (tree(c, 380, 380, 1.3, needles=0.6, t=t, drop_needles=True), pill(c, 380, 90, 400, 84, 'Fehler?', 54, RED, WHITE))),
  sh(lambda c, t: (stand(c, 380, 560, 1.5, water=0.0), tree(c, 380, 330, 1.0, needles=0.5), pill(c, 380, 90, 360, 80, 'zu wenig Wasser', 44, NAVY, ORANGE))),
  sh(lambda c, t: (stand(c, 380, 520, 1.5, water=max(0.1, 0.7 - t * 0.12)), tree(c, 380, 280, 1.0))),
  sh(lambda c, t: (saw(c, 380, 380, 1.3, t), c.rr(260, 430, 500, 470, 4, fill=BROWN), badge(c, 1, t))),
  sh(lambda c, t: (can(c, 380, 380, 1.6, t), badge(c, 2, t))),
  sh(lambda c, t: (tree(c, 220, 380, 0.9), radiator(c, 600, 480, 0.9, t), c.line([(340, 350), (440, 350)], ORANGE, 12), badge(c, 3, t))),
 ],
 's3_28_tuerzugluft': [
  sh(lambda c, t: (door(c, 380, 360, 1.3, gap=1.0), cold_arrows(c, 380, 620, 700, t, 2), snow(c, 640, 140, 44, ICE, 8))),
  sh(lambda c, t: (c.rr(120, 380, 640, 450, 10, fill=WOOD, out=NAVY, w=6), c.rr(120, 450, 640, 480, 4, fill=(18, 22, 34)), cold_arrows(c, 380, 520, 640, t, 3))),
  sh(lambda c, t: (door(c, 380, 360, 1.3, gap=1.0), heat_arrows(c, 380, 640, t, up=False), wavy(c, 130, 640, 1.3, t, ORANGE, n=5))),
  sh(lambda c, t: (door(c, 380, 340, 1.3, gap=1.0), paper(c, 380, 640, 0.7, 0), badge(c, 1, t))),
  sh(lambda c, t: (door(c, 380, 340, 1.3, gap=0.2), c.rr(200, 590, 560, 650, 28, fill=(150, 70, 90), out=NAVY, w=7), badge(c, 2, t))),
  sh(lambda c, t: (door(c, 380, 340, 1.3, gap=0.0), c.rr(270, 545, 490, 575, 4, fill=GREY), [c.line([(280 + k * 14, 575), (280 + k * 14, 592)], ORANGE, 5) for k in range(16)], badge(c, 3, t))),
 ],
})
