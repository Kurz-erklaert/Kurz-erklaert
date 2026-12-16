"""Eigene Soundeffekte (kein Fremdmaterial, keine Lizenzfragen): Whoosh, Pop, Ding. Reine Synthese mit numpy."""
import wave
import numpy as np

SR = 44100


def _env(n, a=0.005, d=8.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t * d)


def pop(f0=520, dur=0.14, vol=0.9):
    n = int(SR * dur); t = np.arange(n) / SR
    f = f0 * (1 + 1.6 * np.exp(-t * 40))
    return vol * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 22)


def whoosh(dur=0.32, vol=0.5):
    n = int(SR * dur); rnd = np.random.RandomState(7)
    x = rnd.randn(n)
    k = np.exp(-np.linspace(0, 1, 40)); x = np.convolve(x, k / k.sum(), 'same') * 4
    t = np.linspace(0, 1, n)
    for _ in range(2):   # wandernder Tiefpass: wird heller zum Ende
        x = np.cumsum(x) * 0.02 * (1 - t) + x * t * 0.5
    x -= x.mean(); x /= max(1e-6, np.abs(x).max())
    return vol * x * np.sin(np.pi * t) ** 1.5


def ding(f=1320, dur=0.45, vol=0.55):
    n = int(SR * dur); t = np.arange(n) / SR
    return vol * (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * _env(n, 0.003, 7)


def tick(vol=0.5):
    return pop(900, 0.07, vol)


def build(path, total, events):
    """events: Liste (zeit_s, art). Schreibt eine Mono-WAV der Länge total."""
    n = int(SR * (total + 1)); out = np.zeros(n)
    for t, kind in events:
        s = {'whoosh': whoosh(), 'pop': pop(), 'ding': ding(), 'tick': tick()}[kind]
        i = max(0, int(t * SR)); out[i:i + len(s)] += s[:max(0, n - i)]
    out = np.clip(out, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32000).astype('<i2').tobytes())
