#!/usr/bin/env python3
"""Synthesize every SFX in /sfx (48 kHz mono 16-bit) + a seamless low-pulse pad loop. Needs numpy only.
Run: ../Desktop/video-editor/.venv/bin/python sfx/make_sfx.py"""
import numpy as np, wave, pathlib
SR = 48000
OUT = pathlib.Path(__file__).parent
rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(d * SR)) / SR

def write(name, x, peak_db=-3.0):
    x = np.asarray(x, np.float64); x = x - x.mean() * 0 
    x = x / (np.abs(x).max() + 1e-12) * 10 ** (peak_db / 20)
    n = min(int(.004 * SR), len(x) // 4)
    x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)          # click-free edges
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
    print(f"{name:10s} {len(x)/SR:5.2f} s  peak {peak_db} dBFS")

def svf_bandpass(x, fc, q):
    """state-variable filter, per-sample centre frequency fc (array); returns band-pass."""
    low = band = 0.0; y = np.empty_like(x); qinv = 1.0 / q
    f = 2 * np.sin(np.pi * np.minimum(fc, SR * .45) / SR)
    for i in range(len(x)):
        low += f[i] * band; high = x[i] - low - qinv * band; band += f[i] * high; y[i] = band
    return y

def env_sin2(n, peak_pos=.5):
    p = np.linspace(0, 1, n); a = np.where(p < peak_pos, p / peak_pos, (1 - p) / (1 - peak_pos)); return np.sin(a * np.pi / 2) ** 2

# ---- tick: soft dry click ----
t = t_(.05); tick = (np.sin(2 * np.pi * 2600 * t) * .6 + rng.standard_normal(len(t)) * .4) * np.exp(-t / .006); write("tick", tick, -10)
# ---- whoosh: band-passed noise sweeping 250 -> 4500 Hz, peak ~60% ----
n = int(.6 * SR); fc = np.geomspace(250, 4500, n); w = svf_bandpass(rng.standard_normal(n), fc, 1.6) * env_sin2(n, .6); write("whoosh", w, -6)
# ---- riser: noise sweep 200 -> 6000 Hz + tone 220 -> 1100 Hz, exponential build ----
n = int(1.6 * SR); fc = np.geomspace(200, 6000, n); r = svf_bandpass(rng.standard_normal(n), fc, 2.2)
ph = 2 * np.pi * np.cumsum(np.geomspace(220, 1100, n)) / SR; r = (r / np.abs(r).max() * .7 + np.sin(ph) * .25) * (np.linspace(0, 1, n) ** 2.2); write("riser", r, -8)
# ---- thud: pitch-dropping sine + low noise knock ----
t = t_(.45); f = 40 + 60 * np.exp(-t / .05); th = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .13) + svf_bandpass(rng.standard_normal(len(t)), np.full(len(t), 140), 1.0) * np.exp(-t / .02) * .5; write("thud", th, -4)
# ---- stamp: thud + 4 ms slap + woody knock at 190 Hz ----
t = t_(.5); f = 55 + 75 * np.exp(-t / .035); st = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .11)
slap = rng.standard_normal(len(t)) * np.exp(-t / .004) * .8; knock = np.sin(2 * np.pi * 190 * t) * np.exp(-t / .045) * .5; write("stamp", st + slap + knock, -4)
# ---- swell: Am9 pad crescendo + airy noise, soft landing ----
t = t_(2.4); sw = sum(np.sin(2 * np.pi * f0 * t + p) * a for f0, a, p in [(110, .5, 0), (164.8, .4, 1), (220, .45, 2), (261.6, .35, 3), (493.9, .2, 4)])
air = svf_bandpass(rng.standard_normal(len(t)), np.geomspace(500, 4000, len(t)), 1.2) * .25; e = np.sin(np.linspace(0, 1, len(t)) ** 1.6 * np.pi * .5) ** 2 * (1 - .35 * np.linspace(0, 1, len(t)) ** 3); write("swell", (sw + air) * e, -8)
# ---- extras used by storyboard cues ----
t = t_(.16); f = 280 + 760 * (1 - np.exp(-t / .02)); write("pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .035), -8)
t = t_(1.0); write("ding", (np.sin(2 * np.pi * 1318.5 * t) + .35 * np.sin(2 * np.pi * 2637 * t) + .15 * np.sin(2 * np.pi * 3951 * t)) * np.exp(-t / .22), -10)
t = t_(.06); write("click", (rng.standard_normal(len(t)) * np.exp(-t / .004) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t / .01)), -12)
t = t_(.35); write("coin", (np.sin(2 * np.pi * 2637 * t) * np.exp(-t / .12) + np.sin(2 * np.pi * 3520 * (t - .06)) * (t > .06) * np.exp(-np.clip(t - .06, 0, None) / .14)), -10)

# ---- pad bed: seamless 9.6 s loop at 100 BPM (every component has a whole number of cycles) ----
L = 9.6; n = int(L * SR); t = np.arange(n) / SR; snap = lambda f: round(f * L) / L
chord = [(55, .55), (82.4, .38), (110, .34), (130.8, .26), (164.8, .16), (246.9, .08)]            # Am(add9) low voicing
pad = np.zeros(n)
for k, (f0, a) in enumerate(chord):
    f0 = snap(f0)
    for det, dd in ((0, 1), (.31, .6)):                                                           # light detune chorus
        ff = snap(f0 + det * (k + 1) * .25)
        pad += a * dd * (np.sin(2 * np.pi * ff * t + k) + .25 * np.sin(2 * np.pi * 2 * ff * t + 2 * k))
lfo = 1 + .12 * np.sin(2 * np.pi * 2 / L * t) ; pad *= lfo                                          # slow breathing, 2 cycles
beat = 100 / 60; ph_ = (t * beat) % 1; pulse = np.sin(2 * np.pi * snap(55) * t) * np.exp(-ph_ / .16) * .9   # soft low "heartbeat" every beat
sub = pad / np.abs(pad).max() * .6 + pulse * .55
x = sub / np.abs(sub).max() * 10 ** (-3 / 20)
with wave.open(str(OUT / "pad_loop.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
print(f"pad_loop   {L} s seamless loop, 100 BPM, Am(add9)")
