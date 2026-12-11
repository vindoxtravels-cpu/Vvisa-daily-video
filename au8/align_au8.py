#!/usr/bin/env python3
"""Word-level alignment of the Hinglish script to the dub.
Whisper (language=hi) writes Devanagari; the script is Roman. Both are reduced to a rough consonant skeleton and aligned with a banded
Needleman-Wunsch, so every script word gets a time. Outputs:
  au8/audio/voice.json   whisper-style {segments:[{words:[{word,start,end}]}]} using the SCRIPT's words (times include LEAD s of lead-in)
  au8/audio/alignment_report.txt
Usage: python3 -I au8/align_au8.py"""
import json, re, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent; LEAD = 0.3
wj = json.load(open(R / 'audio/orig16.json'))
W = [dict(w=x['word'].strip(), s=x['start'], e=x['end']) for seg in wj['segments'] for x in seg.get('words', []) if x['word'].strip()]
sb = json.load(open(R / 'design/storyboard.json')); sc = sb['scenes']
SW = [dict(w=w, scene=s['id']) for s in sc for w in s['voiceover'].split()]
# ---------- skeletons ----------
DEV = {}
for chars, c in [('कखगघक़ख़ग़', 'k'), ('चछजझ', 'c'), ('टठडढतथदधड़ढ़', 't'), ('नणम', 'n'), ('पफबभफ़', 'p'), ('रऱ', 'r'), ('ल', 'l'), ('व', 'v'), ('शषसज़', 's'), ('ह', 'h')]:
    for ch in chars: DEV[ch] = c
def sk_dev(w):
    w = w.replace('क्ष', 'ks').replace('ज्ञ', 'gk')
    out = ''.join(DEV.get(ch, 'n' if ch == 'ं' else '') for ch in w)
    return re.sub(r'(.)\1+', r'\1', out)
def sk_lat(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    w = re.sub(r'(sh)', 's', w); w = re.sub(r'ch', 'c', w); w = re.sub(r'(kh|gh|th|dh|bh|ph)', lambda m: m.group(1)[0], w); w = w.replace('ng', 'n').replace('x', 'ks').replace('q', 'k')
    fold = dict(g='k', d='t', b='p', f='p', j='c', z='s', w='v', m='n'); w = ''.join(fold.get(ch, ch) for ch in w if ch not in 'aeiouy')
    return re.sub(r'(.)\1+', r'\1', w)
def lev(a, b):
    if a == b: return 0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1): cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]
def sim(a, b):
    if not a or not b: return .15
    return 1 - lev(a, b) / max(len(a), len(b))
A = [sk_lat(x['w']) for x in SW]; B = [sk_dev(x['w']) if re.search(r'[ऀ-ॿ]', x['w']) else sk_lat(x['w']) for x in W]
isnum = [bool(re.search(r'\d', x['w'])) for x in SW]
N, M = len(A), len(B); band = 160; GAP = -.55
NEG = -1e9; sc_ = {}
def score(i, j): return .3 if isnum[i] else 2.2 * sim(A[i], B[j]) - 1
# banded NW
H = [dict() for _ in range(N + 1)]; P = [dict() for _ in range(N + 1)]
ctr = lambda i: int(i * M / N)
for j in range(0, min(M, band) + 1): H[0][j] = j * GAP; P[0][j] = 'L'
for i in range(1, N + 1):
    c = ctr(i)
    for j in range(max(0, c - band), min(M, c + band) + 1):
        best, mv = NEG, None
        if j > 0 and (i - 1) in range(N + 1) and (j - 1) in H[i - 1]:
            v = H[i - 1][j - 1] + score(i - 1, j - 1)
            if v > best: best, mv = v, 'D'
        if j in H[i - 1]:
            v = H[i - 1][j] + GAP
            if v > best: best, mv = v, 'U'
        if (j - 1) in H[i]:
            v = H[i][j - 1] + GAP
            if v > best: best, mv = v, 'L'
        if mv: H[i][j] = best; P[i][j] = mv
i, j = N, max(H[N], key=lambda x: H[N][x]); match = [None] * N
while i > 0:
    mv = P[i].get(j)
    if mv == 'D': match[i - 1] = j - 1; i -= 1; j -= 1
    elif mv == 'U': i -= 1
    else: j -= 1
# ---------- times ----------
t0 = [None] * N; t1 = [None] * N
for i, jj in enumerate(match):
    if jj is not None: t0[i], t1[i] = W[jj]['s'], W[jj]['e']
known = [i for i in range(N) if t0[i] is not None]
nm = len(known)
for a, b in zip([-1] + known, known + [N]):          # interpolate unmatched words between matched neighbours
    ta = t1[a] if a >= 0 else W[0]['s']; tb = t0[b] if b < N else W[-1]['e']
    gap = b - a - 1
    for k in range(gap):
        x = a + 1 + k; t0[x] = ta + (tb - ta) * k / gap; t1[x] = ta + (tb - ta) * (k + .85) / gap
for i in range(1, N):                                 # keep monotonic
    t0[i] = max(t0[i], t0[i - 1] + .02); t1[i] = max(t1[i], t0[i] + .05)
words = [dict(word=SW[i]['w'], start=round(t0[i] + LEAD, 3), end=round(t1[i] + LEAD, 3), scene=SW[i]['scene'], matched=match[i] is not None) for i in range(N)]
json.dump(dict(segments=[dict(words=[dict(word=w['word'], start=w['start'], end=w['end']) for w in words])], per_scene=words), open(R / 'audio/voice.json', 'w'))
# scene boundaries: gap between last word of scene k and first word of k+1 -> midpoint, snapped to a real silence if close
dub = R / 'audio/voice_proc.wav'
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(dub), '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
sil = [((a + b) / 2, b - a) for a, b in zip(st, en)]
first = {}; last = {}
for i, w in enumerate(words): first.setdefault(w['scene'], i); last[w['scene']] = i
ends = []
for s in sc[:-1]:
    a = words[last[s['id']]]['end'] - LEAD; b = words[first[s['id'] + 1]]['start'] - LEAD; m = (a + b) / 2
    cand = [(abs(sm - m), sm) for sm, L in sil if a - .35 <= sm <= b + .35]
    ends.append(round((min(cand)[1] if cand else m) + LEAD, 2))
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(dub)]))
json.dump(dict(lead=LEAD, voice_end=round(dur + LEAD, 2), ends=ends), open(R / 'audio/boundaries.json', 'w'), indent=1)
bad = [w for w in words if not w['matched']]
rep = [f'script words {N}, whisper words {M}, matched {nm} ({100*nm/N:.0f}%), voice {dur:.1f}s']
prev = 0.0
for k, s in enumerate(sc):
    e = ends[k] if k < len(ends) else dur + LEAD
    rep.append(f"scene {s['id']:03d} {prev:7.2f}-{e:7.2f} ({e-prev:4.1f}s) {s['voiceover'][:60]}"); prev = e
(R / 'audio/alignment_report.txt').write_text('\n'.join(rep))
print(rep[0]); print('longest scenes:', sorted([(round(ends[k] - (ends[k - 1] if k else 0), 1), k + 1) for k in range(len(ends))])[-6:], 'shortest:', sorted([(round(ends[k] - (ends[k - 1] if k else 0), 1), k + 1) for k in range(len(ends))])[:6])
