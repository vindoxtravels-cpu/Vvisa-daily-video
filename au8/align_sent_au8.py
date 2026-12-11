#!/usr/bin/env python3
"""Two-level sync: (1) script sentence ends <-> long pauses in the dub via monotonic DP (predicted by syllables), (2) scenes inside a sentence split by syllables.
Writes au8/audio/boundaries.json (times include LEAD).  python3 -I au8/align_sent_au8.py [--noise -20] [--long 0.28]"""
import json, re, subprocess, sys, pathlib
R = pathlib.Path(__file__).resolve().parent; LEAD = 0.3
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
noise, longg = arg('--noise', -20.0), arg('--long', 0.28)
dub = R / 'audio/voice_proc.wav'
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(dub)]))
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(dub), '-af', f'silencedetect=noise={noise}dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
gaps = [(a, b) for a, b in zip(st, en) if a > .3 and b < dur - .3]
syl = lambda t: len(re.findall(r'[aeiou]+', re.sub(r'[^a-z ]', ' ', t.lower()))) + .35 * len(re.findall(r'aa|ee|oo|ii|uu', t.lower())) + .6 * len(re.findall(r'\d', t))
sc = json.load(open(R / 'design/storyboard.json'))['scenes']
# units = scene texts; mark which scene ends close a sentence
ends_sent = [bool(re.search(r'[.?!]["”)]?\s*$', s['voiceover'])) for s in sc]; ends_sent[-1] = True
S = [syl(s['voiceover']) for s in sc]; tot = sum(S)
v0, v1 = 0.19, dur
cum = 0; exp_sent = []; sent_idx = []
for i, s in enumerate(S):
    cum += s
    if ends_sent[i] and i < len(sc) - 1: exp_sent.append(v0 + (v1 - v0) * cum / tot); sent_idx.append(i)
cand = [((a + b) / 2, b - a) for a, b in gaps if b - a >= longg]
n, m = len(cand), len(exp_sent); INF = 1e9
print(f'{len(gaps)} gaps, {n} long (>= {longg}s), {m} sentence ends to place')
# DP: place each sentence end on a long pause (or skip to predicted position at a cost), monotonic; penalise implausible sentence lengths
exp_len = [exp_sent[0] - v0] + [exp_sent[k] - exp_sent[k - 1] for k in range(1, m)]
opts = [[(c[0], -1.5 * min(c[1], .8)) for c in cand] + [(exp_sent[k], 2.5)] for k in range(m)]   # last option: no pause, use prediction
dp = [[INF] * len(opts[k]) for k in range(m)]; bk = [[0] * len(opts[k]) for k in range(m)]
for j, (t, c) in enumerate(opts[0]): dp[0][j] = c + 1.2 * abs(t - exp_sent[0]) / max(1, exp_sent[0] - v0) * 6 + abs((t - v0) - exp_len[0]) / max(2, exp_len[0]) * 8
for k in range(1, m):
    for j, (t, c) in enumerate(opts[k]):
        best, bj = INF, 0
        for j0, (t0, _) in enumerate(opts[k - 1]):
            if t <= t0 + .4: continue
            v = dp[k - 1][j0] + abs((t - t0) - exp_len[k]) / max(2, exp_len[k]) * 8
            if v < best: best, bj = v, j0
        dp[k][j] = best + c + 1.2 * abs(t - exp_sent[k]) / 6; bk[k][j] = bj
j = min(range(len(opts[m - 1])), key=lambda x: dp[m - 1][x]); pick = [j]
for k in range(m - 1, 0, -1): j = bk[k][j]; pick.append(j)
pick = pick[::-1]; sent_t = [opts[k][pick[k]][0] for k in range(m)]
# split scenes inside each sentence by syllables
ends = []; a = v0; si = 0
bounds = sent_t + [v1]; first = 0
for k, bt in enumerate(bounds):
    last = sent_idx[k] if k < m else len(sc) - 1
    grp = list(range(first, last + 1)); gs = sum(S[i] for i in grp); t = a
    for i in grp[:-1]: t += (bt - a) * S[i] / gs; ends.append(round(t + LEAD, 2))
    if k < m: ends.append(round(bt + LEAD, 2))
    a = bt; first = last + 1
assert len(ends) == len(sc) - 1, (len(ends), len(sc))
json.dump(dict(lead=LEAD, voice_end=round(dur + LEAD, 2), ends=ends), open(R / 'audio/boundaries.json', 'w'), indent=1)
d = [ends[0]] + [ends[i] - ends[i - 1] for i in range(1, len(ends))]
print('scene length min/max', round(min(d), 2), round(max(d), 2), '| placed on pauses:', sum(1 for k in range(m) if pick[k] < n), 'of', m)
