#!/usr/bin/env python3
"""Build out/mix.wav: voice on top, SFX at scene cuts, ducked pad bed, soft tick per caption word, -14 LUFS / TP <= -1.5 dBFS.
Usage: python3 audio/make_mix.py [--voice audio/voice.wav] [--out out/mix.wav]
  (run `node audio/make_events.mjs` first; needs numpy + ffmpeg)
Without a voice file it writes out/mix_preview_novoice.wav at design levels (NOT normalised) and says so."""
import json, re, subprocess, sys, wave, pathlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent; SR = 48000; FPS = 30
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
voice_path = pathlib.Path(arg("--voice", ROOT / "audio/voice.wav")); out_path = pathlib.Path(arg("--out", ROOT / "out/mix.wav"))
ev = json.loads((ROOT / arg("--events", "audio/events.json")).read_text())

def ff(args, data=None):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-v", "error"] + args, input=data, capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode()); 
    return r.stdout
def f32(b): return np.frombuffer(b, "<f4").astype(np.float64)
def read_wav(p):
    with wave.open(str(p)) as w: return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768
def decode(p): return f32(ff(["-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]))
def encode_raw(x): return x.astype("<f4").tobytes()
def measure(args_in, data=None):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + args_in + ["-af", "ebur128=peak=true", "-f", "null", "-"], input=data, capture_output=True)
    s = r.stderr.decode().split("Summary:")[-1]
    g = lambda pat: float(re.search(pat, s).group(1))
    return dict(lufs=g(r"I:\s+(-?[\d.]+) LUFS"), lra=g(r"LRA:\s+(-?[\d.]+) LU"), tp=g(r"Peak:\s+(-?[\d.]+) dBFS"))
def lufs_of(x): return measure(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"], encode_raw(x))["lufs"]
db = lambda d: 10 ** (d / 20)

have_voice = voice_path.exists()
voice = decode(voice_path) if have_voice else None
T = ev["total"] if not have_voice else max(ev["total"], len(voice) / SR + .6)
N = int(round(T * SR)); mix_t = np.arange(N) / SR
def place(track, sig, t0, gain=1.0):
    i = int(round(t0 * SR)); a, b = max(i, 0), min(i + len(sig), len(track))
    if b > a: track[a:b] += sig[a - i:b - i] * gain

# ---------- SFX ----------
S = {p.stem: read_wav(p) for p in (ROOT / "sfx").glob("*.wav") if p.stem != "pad_loop"}
peak_t = {k: np.argmax(np.convolve(np.abs(v), np.ones(240) / 240, "same")) / SR for k, v in S.items()}
sfx = np.zeros(N)
def hit(name, t, peak_dbfs, rep=1, gap=0):       # place a file so its peak lands at peak_dbfs (pre-bus)
    for r in range(rep): place(sfx, S[name], t + r * gap, db(peak_dbfs - 20 * np.log10(np.abs(S[name]).max())))
CUE = {   # storyboard cue -> (sound, peak dBFS pre-bus, repeats, gap s)
 "whoosh-soft": ("whoosh", -22, 1, 0), "card-slide": ("whoosh", -24, 1, 0), "sweep": ("whoosh", -25, 1, 0), "pop": ("pop", -24, 1, 0), "bubble-pop": ("pop", -24, 1, 0),
 "tick-run": ("tick", -30, 5, .09), "type-tick": ("tick", -30, 3, .07), "ding": ("ding", -26, 1, 0), "stamp": ("stamp", -14, 1, 0), "stamp-soft": ("stamp", -20, 1, 0),
 "unlock-click": ("click", -24, 1, 0), "click": ("click", -26, 1, 0), "coin-drop": ("coin", -24, 1, 0), "sum-chime": ("ding", -24, 3, .12)}
for c in ev["sfx"]:
    s, pk, rep, gap = CUE[c["cue"]]; rep, gap = c.get("rep", rep), c.get("gap", gap)
    if c["cue"] == "sum-chime":                      # rising arpeggio: pitch by resampling the ding
        for r, ratio in enumerate((1.0, 1.26, 1.5)): place(sfx, np.interp(np.arange(0, len(S["ding"]) - 1, ratio), np.arange(len(S["ding"])), S["ding"]), c["t"] + r * gap, db(pk - 20 * np.log10(np.abs(S["ding"]).max())))
    else: hit(s, c["t"], pk, rep, gap)
for c in ev["cuts"]:                                  # cut whooshes: PEAK lands 3 frames before the cut
    place(sfx, S["whoosh"], c["t"] - 3 / FPS - peak_t["whoosh"], db(-16 - 20 * np.log10(np.abs(S["whoosh"]).max())))
first = ev["scene_starts"][0]["t"]; last = ev["scene_starts"][-1]["t"]
hit("thud", first + .02, -14)                                                    # opener hit
hit("riser", last - 1.6 - 3 / FPS, -24); hit("swell", last, -24); hit("thud", last, -16)   # riser into the end card
rng = np.random.default_rng(3)
for k, tk in enumerate(ev["ticks"]):                                              # very soft tick per caption word
    tone = S["tick"] * (1 + 0.0); hit("tick", tk["t"], -40 + rng.uniform(-1.5, 0))

# ---------- music bed ----------
loop = read_wav(ROOT / "sfx/pad_loop.wav"); reps = int(np.ceil(N / len(loop))) + 1
music = np.tile(loop, reps)[:N]
music *= db(-27 - lufs_of(music[: len(loop)]))                                    # bed = -27 LUFS at intensity 5
lvl = np.zeros(N)                                                                  # per-scene intensity -> dB (1.2 dB per step), 0.4 s ramps
for s in ev["intensity"]:
    a, b = int(s["start"] * SR), min(int(s["end"] * SR), N); lvl[a:b] = 1.2 * (s["level"] - 5)
lvl[int(ev["intensity"][-1]["end"] * SR):] = lvl[int(ev["intensity"][-1]["start"] * SR)]
k = int(.4 * SR); lvl = np.convolve(np.pad(lvl, (k // 2, k // 2), "edge"), np.ones(k) / k, "valid")[:N]
music *= 10 ** (lvl / 20)
music *= np.clip(mix_t / .6, 0, 1) * np.clip((T - mix_t) / 1.2, 0, 1)             # fade in 0.6 s / out 1.2 s
music = f32(ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "highpass=f=120,equalizer=f=1732:t=q:w=0.87:g=-3", "-f", "f32le", "-"], encode_raw(music)))  # 120 Hz HP, -3 dB @ 1-3 kHz

# ---------- ducking (9 dB under voice) ----------
DUCK_DB = -9.0
if have_voice:
    v = np.pad(voice, (0, N - len(voice)))[:N]
    ref = lufs_of(voice); v *= db(-18 - ref)                                      # voice sits at -18 LUFS before the bus normalise
    env = np.sqrt(np.convolve(v ** 2, np.ones(int(.03 * SR)) / int(.03 * SR), "same"))
    present = env > db(-52)
    tgt = np.where(present, DUCK_DB, 0.0)
    ds = tgt[::48]; gs = np.empty(len(ds)); cur = 0.0                              # one-pole smoothing at 1 kHz control rate
    att, rel = 1 - np.exp(-48 / (.04 * SR)), 1 - np.exp(-48 / (.35 * SR))
    for i, x in enumerate(ds):
        cur += (att if x < cur else rel) * (x - cur); gs[i] = cur
    g = np.interp(np.arange(N), np.arange(len(gs)) * 48, gs)
    music *= 10 ** (g / 20); print(f"ducking: music down {-g.min():.1f} dB max, voice present {present.mean()*100:.0f}% of the time")
else:
    v = np.zeros(N)

bus = v + sfx + music
if not have_voice:
    peak = np.abs(bus).max(); p = out_path.with_name("mix_preview_novoice.wav")
    p.parent.mkdir(parents=True, exist_ok=True)
    ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", "-c:a", "pcm_s24le", "-y", str(p)], encode_raw(bus))
    m = measure(["-i", str(p)])
    print(f"NO VOICE FILE ({voice_path}). Wrote {p} at design levels, not normalised: {m['lufs']} LUFS, true peak {m['tp']} dBFS, LRA {m['lra']} LU")
    sys.exit(0)

# ---------- normalise: two-pass loudnorm to -14 LUFS / -1.5 dBTP, then verify ----------
raw = encode_raw(bus); src = ["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]
p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + src + ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], input=raw, capture_output=True).stderr.decode()
j = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
      "aresample=48000")
out_path.parent.mkdir(parents=True, exist_ok=True)
ff(src + ["-af", af, "-ac", "2", "-c:a", "pcm_s24le", "-y", str(out_path)], raw)
m = measure(["-i", str(out_path)])
for _ in range(2):                                   # loudnorm can fall back to dynamic mode and miss -14: trim with plain gain (true peak has ~10 dB of room)
    if abs(m["lufs"] - (-14.0)) <= 0.15: break
    g = -14.0 - m["lufs"]
    ff(["-i", str(out_path), "-af", f"volume={g:.2f}dB", "-c:a", "pcm_s24le", "-y", str(out_path) + ".g.wav"])
    pathlib.Path(str(out_path) + ".g.wav").replace(out_path); m = measure(["-i", str(out_path)])
if m["tp"] > -1.5:                                   # safety: tighten with a true-peak limiter and re-measure
    ff(["-i", str(out_path), "-af", "alimiter=limit=0.82:level=false:attack=3:release=60", "-c:a", "pcm_s24le", "-y", str(out_path) + ".lim.wav"])
    pathlib.Path(str(out_path) + ".lim.wav").replace(out_path); m = measure(["-i", str(out_path)])
print(f"{out_path}: {m['lufs']} LUFS integrated, true peak {m['tp']} dBFS, LRA {m['lra']} LU, {T:.2f} s, 48 kHz stereo 24-bit")
