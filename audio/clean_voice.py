#!/usr/bin/env python3
"""Make audio/voice.wav from audio/vinoth_aus.wav (original is never modified).
Removes the spoken line numbers ("1." ... "12.") that the recording contains between lines; everything else is kept as recorded.
Needs a whisper word-timing JSON of the original (medium model) at --timing. Usage: python3 audio/clean_voice.py --timing <json> [--out audio/voice.wav]"""
import json, re, sys, wave, pathlib, numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
src = ROOT / 'audio/vinoth_aus.wav'; out = ROOT / arg('--out', 'audio/voice.wav'); timing = json.loads(pathlib.Path(arg('--timing', '')).read_text())
w = wave.open(str(src)); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float64) / 32768
hop = int(.005 * sr); env = np.array([np.sqrt((x[i:i + hop] ** 2).mean() + 1e-12) for i in range(0, len(x) - hop, hop)])
def lowest(a, b):                                   # time of the quietest 5 ms between a and b
    i, j = int(a / .005), int(b / .005); return (i + int(np.argmin(env[i:j + 1]))) * .005
def bursts(a, b, th=-40, minsil=.03):               # speech bursts separated by >= 30 ms below -40 dB
    i, j = int(a / .005), int(b / .005); res, st, sil = [], None, 0
    for k in range(i, j):
        if env[k] > th: st = k if st is None else st; sil = 0; last = k
        elif st is not None:
            sil += 1
            if sil * .005 >= minsil: res.append((st * .005, (last + 1) * .005)); st = None
    if st is not None: res.append((st * .005, (last + 1) * .005))
    return res
env_db = 20 * np.log10(np.array([np.sqrt((x[i:i + hop] ** 2).mean() + 1e-12) for i in range(0, len(x) - hop, hop)]))
env_keep = env; env = env_db
cuts = []
words = [q for s in timing['segments'] for q in s['words']]
for q in words:
    if not re.fullmatch(r'\s*\d{1,2}\.\s*', q['word']): continue
    ws, we = q['start'], q['end']
    own = [(a, b) for a, b in bursts(ws - .7, we + .7) if (min(b, we + .05) - max(a, ws - .05)) > .6 * (we - ws) and b - a < .6 and abs((a + b) / 2 - (ws + we) / 2) < .2]
    if own: a, b = own[0]; cuts.append((a - .008, b + .008))                      # numeral is its own burst: cut exactly that burst
    else:                                                                         # merged with a neighbour
        def low(a, b): i, j = int(a / .005), int(b / .005); return (i + int(np.argmin(env[i:j + 1]))) * .005
        mb = [(a, b) for a, b in bursts(ws - .5, we + .4) if ws - .35 <= a <= ws + .05 and b > we]
        if mb: cuts.append((mb[0][0] - .008, low(we - .06, we + .06)))            # numeral starts the burst, next word follows without a gap
        else: cuts.append((low(ws - .1, ws + .03), low(we - .06, we + .03)))
env = env_keep
print('cutting', len(cuts), 'spoken numbers:', [(round(a, 2), round(b, 2)) for a, b in cuts])
keep, t = [], 0.0
for a, b in cuts: keep.append((t, a)); t = b
keep.append((t, len(x) / sr))
XF = int(.012 * sr); y = x[int(keep[0][0] * sr):int(keep[0][1] * sr)]
for a, b in keep[1:]:
    seg = x[int(a * sr):int(b * sr)]; f = np.linspace(0, 1, XF)
    y[-XF:] = y[-XF:] * (1 - f) + seg[:XF] * f; y = np.concatenate([y, seg[XF:]])
pcm = (np.clip(y, -1, 1) * 32767).astype('<i2')
tmp = out.with_suffix('.24k.wav')
with wave.open(str(tmp), 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(pcm.tobytes())
import subprocess; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', str(out)], check=True); tmp.unlink()
print('wrote', out, '%.2f s (original %.2f s)' % (len(y) / sr, len(x) / sr))
