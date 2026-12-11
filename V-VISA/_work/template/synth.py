"""Synthesize background score + SFX for the study-visa reel.
Usage: python3 synth.py timeline.json out_music.wav out_sfx.wav
timeline.json: {"dur":..,"anchor":t_downbeat,"sections":[[t,name],...],"sfx":[[t,kind],...]}
"""
import json, sys
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(7)
TL = json.load(open(sys.argv[1]))
DUR = TL["dur"]
N = int(DUR * SR) + SR
BPM = 112.0
BEAT = 60 / BPM
ANCHOR = TL["anchor"]  # a downbeat lands exactly here

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def saw(f, d, det=0.0):
    t = tt(d); ph = rng.random()
    return 2 * ((t * f * (1 + det) + ph) % 1) - 1
def env_adsr(n, a, dcy, s, r):
    e = np.ones(n) * s
    A = min(n, int(a * SR)); D = min(n - A, int(dcy * SR)); R = min(n, int(r * SR))
    e[:A] = np.linspace(0, 1, A) if A else e[:A]
    e[A:A + D] = np.linspace(1, s, D)
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e
def add(buf, x, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:len(buf) - i]
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(x), 0] += x * g * l * 1.414
    buf[i:i + len(x), 1] += x * g * r * 1.414

# ---------- instruments ----------
def kick():
    t = tt(0.45); f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 7.5)
    x[:300] += rng.standard_normal(300) * np.linspace(.5, 0, 300)
    return np.tanh(x * 1.6)
def clap():
    out = np.zeros(int(0.35 * SR))
    for k, o in enumerate([0, .011, .022]):
        n = rng.standard_normal(int(0.3 * SR)) * np.exp(-tt(0.3) * (40 if k < 2 else 16))
        i = int(o * SR); out[i:i + len(n)] += n[:len(out) - i]
    return bp(out, 900, 5000) * 0.9
def hat(open_=False):
    d = 0.22 if open_ else 0.05
    n = rng.standard_normal(int(d * SR)) * np.exp(-tt(d) * (14 if open_ else 90))
    return hp(n, 7000, 4) * 0.6
def bass_note(m, d):
    f = mtof(m)
    x = saw(f, d) * .6 + np.sin(2 * np.pi * f * tt(d)) * .8
    x = lp(x, 500) * env_adsr(len(x), .005, .12, .65, .05)
    return np.tanh(x * 1.5) * .7
def pad_chord(ms, d, cut=1800):
    x = sum(saw(mtof(m), d, det) for m in ms for det in (-.006, 0, .007))
    x = lp(x / (len(ms) * 3), cut, 2) * env_adsr(int(d * SR), .35, .3, .85, .5)
    return x
def pluck(m, d=0.3, cut=3500):
    x = saw(mtof(m), d) * .7 + saw(mtof(m), d, .004) * .5
    x = lp(x, cut) * np.exp(-tt(d) * 11)
    return x
def riser(d):
    t = tt(d); n = rng.standard_normal(len(t))
    out = np.zeros(len(t)); seg = 2048
    for i in range(0, len(t), seg):
        fc = 400 + 7000 * (i / len(t)) ** 2
        out[i:i + seg] = bp(n[i:i + seg], fc * .7, min(fc * 1.3, 20000))
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / d) ** 2) / SR) * .25
    return (out * .8 + tone) * (t / d) ** 1.6
def impact():
    t = tt(2.2); f = 30 + 70 * np.exp(-t * 6)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    crash = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 2.8) * .35
    return np.tanh((boom + crash) * 1.4)
def whoosh(d=0.55, up=True):
    t = tt(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = 1024
    for i in range(0, len(t), seg):
        p = i / len(t); p = p if up else 1 - p
        fc = 300 + 5000 * p
        out[i:i + seg] = bp(n[i:i + seg], fc * .6, min(fc * 1.6, 19000))
    e = np.sin(np.pi * t / d) ** 2
    return out * e * 1.2
def stamp():
    t = tt(0.5); thud = np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t * 40)) / SR) * np.exp(-t * 14)
    slap = bp(rng.standard_normal(len(t)), 600, 4000) * np.exp(-t * 45)
    return np.tanh((thud * 1.2 + slap * .9) * 1.5)
def pop():
    t = tt(0.12); f = 500 + 900 * np.exp(-t * 60)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38) * .8
def ding(m=88):
    t = tt(1.2); f = mtof(m)
    x = sum(np.sin(2 * np.pi * f * h * t) * a for h, a in [(1, 1), (2.76, .35), (5.4, .15)])
    return x * np.exp(-t * 4.5) * .5
def tick():
    t = tt(0.25)
    x = np.sin(2 * np.pi * mtof(84) * t) * np.exp(-t * 30) + np.sin(2 * np.pi * mtof(91) * t) * np.exp(-t * 20) * .6
    return x * .6
def coin():
    t = tt(0.6)
    x = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(2637, 1), (3951, .6), (5274, .3)])
    x2 = np.zeros_like(x); d = int(.07 * SR); x2[d:] = x[:-d]
    return (x * np.exp(-t * 9) + x2 * np.exp(-t * 7) * .8) * .35
def type_clicks(d):
    out = np.zeros(int(d * SR)); t = 0
    while t < d - .05:
        c = hp(rng.standard_normal(600), 2500) * np.exp(-np.arange(600) / 90)
        i = int(t * SR); out[i:i + 600] += c[:len(out) - i]
        t += .06 + rng.random() * .05
    return out * .5
def plane(d=3.0):
    t = tt(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = 2048
    for i in range(0, len(t), seg):
        p = i / len(t); fc = 500 + 1500 * np.sin(np.pi * p)
        out[i:i + seg] = bp(n[i:i + seg], fc * .5, fc * 1.5)
    hum = saw(110, d) * .15
    return (out + lp(hum, 800)) * np.sin(np.pi * t / d) ** 2 * .9
def swish_card(): return whoosh(0.32, True) * .7

# ---------- arrangement ----------
music = np.zeros((N, 2)); sfx = np.zeros((N, 2))
secs = TL["sections"]
def section_at(t):
    cur = secs[0][1]
    for s, nm in secs:
        if t >= s: cur = nm
    return cur
# progression Am F C G (vi IV I V) in C
PROG = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
ROOT = [45, 41, 36, 43]
ARP = [[69, 72, 76, 81], [65, 69, 72, 77], [67, 72, 76, 79], [67, 71, 74, 79]]
LEVEL = {  # kick, clap, hat, bass, pad, arp, padcut
    'intro':   (0, 0, .5, 0, 1, .6, 900),
    'full':    (1, 1, 1, 1, .8, .8, 2400),
    'light':   (1, 0, .8, .8, .8, .5, 1500),
    'break':   (0, 0, .3, 0, 1, .4, 800),
    'half':    (1, 1, .6, .8, .9, .3, 1300),
    'outro':   (1, 1, 1, 1, 1, .9, 3000),
    'end':     (0, 0, 0, 0, 0, 0, 800),
}
K_, C_, Hc, Ho = kick(), clap(), hat(), hat(True)
first_beat = ANCHOR - np.ceil(ANCHOR / BEAT / 4) * 4 * BEAT
b = 0
while True:
    tb = first_beat + b * BEAT
    if tb > DUR: break
    bar = b // 4; pos = b % 4; ch = bar % 4
    sec = section_at(max(tb, 0)); kk, cc, hh, bb, pp, aa, cut = LEVEL[sec]
    if tb + BEAT > 0:
        if kk:
            if sec == 'half': (pos == 0) and add(music, K_, tb, .9)
            else: add(music, K_, tb, .9)
        if cc and pos in (1, 3) and sec != 'half': add(music, C_, tb, .5 * cc)
        if cc and sec == 'half' and pos == 2: add(music, C_, tb, .5)
        if hh:
            add(music, Hc, tb, .09 * hh, .3); add(music, Ho, tb + BEAT / 2, .11 * hh, -.3)
            if sec in ('full', 'outro'): add(music, Hc, tb + BEAT * .75, .06, .3)
        if bb:
            for e in range(2):
                m = ROOT[ch] + (12 if (e == 1 and pos % 2 == 1) else 0)
                add(music, bass_note(m, BEAT / 2 * .9), tb + e * BEAT / 2, .55 * bb)
        if pp and pos == 0:
            add(music, pad_chord(PROG[ch], BEAT * 4 + .3, cut), tb, .32 * pp)
        if aa:
            for s in range(4 if sec not in ('break', 'intro') else 2):
                step = pos * 4 + s * (4 // (4 if sec not in ('break', 'intro') else 2))
                m = ARP[ch][step % 4] + (12 if step % 8 >= 4 else 0)
                add(music, pluck(m, .28, 2500 if sec != 'outro' else 4500), tb + s * BEAT / (4 if sec not in ('break', 'intro') else 2), .16 * aa, .4 if s % 2 else -.4)
    b += 1

# section transitions: risers + impacts
for t, kind in TL.get("music_fx", []):
    if kind == 'riser': add(music, riser(2.0), t - 2.0, .35)
    if kind == 'impact': add(music, impact(), t, .55)
    if kind == 'riser_short': add(music, riser(1.0), t - 1.0, .3)

# SFX
for t, kind in TL["sfx"]:
    if kind == 'whoosh': add(sfx, whoosh(), t - .15, .45)
    elif kind == 'stamp': add(sfx, stamp(), t, .9)
    elif kind == 'pop': add(sfx, pop(), t, .55, rng.uniform(-.3, .3))
    elif kind == 'card': add(sfx, swish_card(), t - .1, .35, rng.uniform(-.4, .4))
    elif kind == 'ding': add(sfx, ding(), t, .45)
    elif kind == 'ding2': add(sfx, ding(93), t, .45)
    elif kind == 'tick': add(sfx, tick(), t, .5)
    elif kind == 'coin': add(sfx, coin(), t, .45, rng.uniform(-.5, .5))
    elif kind == 'type': add(sfx, type_clicks(1.2), t, .5)
    elif kind == 'plane': add(sfx, plane(3.0), t, .55)
    elif kind == 'buzz':
        tz = tt(.35); add(sfx, np.tanh(saw(110, .35) * 2) * np.exp(-tz * 4) * .4 + saw(116, .35) * .15 * np.exp(-tz * 4), t, .5)

# fade end
fe = int((DUR - 2.0) * SR); fl = N - fe
music[fe:] *= np.linspace(1, 0, fl)[:, None] ** 2
for buf, path in ((music, sys.argv[2]), (sfx, sys.argv[3])):
    buf = buf[:int(DUR * SR)]
    pk = np.max(np.abs(buf)) + 1e-9
    buf = buf / pk * 0.89
    import wave
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((buf * 32767).astype('<i2').tobytes()); w.close()
print('ok', DUR)
