#!/usr/bin/env python3
"""Find scene boundaries in the Kannada dub (kn/audio/dub_original.mp3) from its silences.
Each script scene's expected end is predicted from syllable counts + sentence pauses; a monotonic DP then snaps every boundary to a real
silence (preferring long ones). Writes kn/audio/boundaries.json: {"voice_start","voice_end","ends":[end time of scene 1..28]} and prints a report.
Usage: python3 -I kn/align_kn.py [--noise -40] [--min 0.25]"""
import json, re, subprocess, sys, pathlib
R = pathlib.Path(__file__).resolve().parent
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
noise, mind = arg('--noise', -36.0), arg('--min', 0.1)
dub = R / 'audio/voice_proc.wav'; LEAD = 0.3
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(dub)]))
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(dub), '-af', f'silencedetect=noise={noise}dB:d={mind}', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
sil = [(a, b) for a, b in zip(st, en)]                       # (start,end) gaps
v0 = sil[0][1] if sil and sil[0][0] < .05 else 0.0           # leading silence
v1 = st[-1] if len(st) > len(en) else (sil[-1][0] if sil and sil[-1][1] > dur - .15 else dur)
gaps = [g for g in sil if g[0] > v0 + .3 and g[1] < v1 - .3]
sb = json.load(open(R / 'design/storyboard.json')); sc = sb['scenes']
syl = lambda t: len(re.findall(r'[aeiou]+', re.sub(r'[^a-z ]', ' ', t.lower()))) + .35 * len(re.findall(r'aa|ee|oo|ii|uu', t.lower()))
brk = lambda t: len(re.findall(r'[.?!…,]', t))
S = [syl(s['voiceover']) for s in sc]; B = [brk(s['voiceover']) for s in sc]
tot_gap = sum(b - a for a, b in gaps); active = (v1 - v0) - tot_gap
a_syl = active / sum(S); avg_gap = tot_gap / max(1, len(gaps)); nb = sum(B)
exp = []; cs = cb = 0
for i in range(len(sc) - 1):
    cs += S[i]; cb += B[i]; exp.append(v0 + cs * a_syl + cb * (tot_gap / nb))
# DP over (boundary k, gap j): position cost + scene-length cost (each scene's length must match its syllable/pause prediction) - bonus for long gaps
mid = [(a + b) / 2 for a, b in gaps]; L = [b - a for a, b in gaps]
pred = [S[i] * a_syl + B[i] * (tot_gap / nb) for i in range(len(sc))]            # predicted seconds per scene
INF = 1e9; n = len(gaps); m = len(exp)
pos = lambda k, j: 1.6 * abs(mid[j] - exp[k]) - 1.2 * min(L[j], .9)
seg = lambda k, j0, j1: abs((mid[j1] - mid[j0]) - pred[k]) / max(2.0, pred[k]) * 14      # relative length error of scene k+1 (0-based k)
dp = [[INF] * n for _ in range(m)]; bk = [[-1] * n for _ in range(m)]
for j in range(n): dp[0][j] = pos(0, j) + abs(mid[j] - v0 - pred[0]) / max(3.0, pred[0]) * 6
for k in range(1, m):
    for j in range(k, n):
        best, bj = INF, -1
        for j0 in range(k - 1, j):
            c = dp[k - 1][j0] + seg(k, j0, j)
            if c < best: best, bj = c, j0
        dp[k][j] = best + pos(k, j); bk[k][j] = bj
j = min(range(n), key=lambda x: dp[m - 1][x] + abs((v1 - mid[x]) - pred[m]) / max(3.0, pred[m]) * 6); pick = [j]
for k in range(m - 1, 0, -1): j = bk[k][j]; pick.append(j)
pick = pick[::-1]
ends = [round(gaps[j][0] + min(.0, 0) + (gaps[j][1] - gaps[j][0]) / 2, 2) for j in pick]
json.dump(dict(lead=LEAD, voice_start=round(v0 + LEAD, 2), voice_end=round(dur + LEAD, 2), duration=round(dur, 2), ends=[round(e + LEAD, 2) for e in ends]), open(R / 'audio/boundaries.json', 'w'), indent=1)
print(f'dub {dur:.1f}s, speech {v0:.2f}-{v1:.2f}, {len(gaps)} gaps, {a_syl*1000:.0f} ms/syllable')
prev = v0
for i, e in enumerate(ends):
    print(f'scene {i+1:02d}: {prev:6.2f}-{e:6.2f} ({e-prev:5.2f}s, est {sc[i]["duration"]:5.2f}s)  gap {L[pick[i]]:.2f}s  expected end {exp[i]:.1f}  | {sc[i]["voiceover"][:48]}')
    prev = e
print(f'scene {len(sc):02d}: {prev:6.2f}-{v1:6.2f} ({v1-prev:5.2f}s)')
