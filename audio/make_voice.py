#!/usr/bin/env python3
"""Placeholder-but-humanised Indian-English voice from macOS `say`, one file per storyboard line, placed on a timeline.
Usage: python3 audio/make_voice.py [--voice Rishi] [--rate 178] [--out audio/voice.wav]
Writes audio/lines/line_XX.wav, audio/voice.wav and audio/voice_timeline.json (exact start/end of every line)."""
import json, re, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
arg = lambda k, d: sys.argv[sys.argv.index('--' + k) + 1] if '--' + k in sys.argv else d
VOICE, RATE, OUT = arg('voice', 'Rishi'), int(arg('rate', 178)), ROOT / arg('out', 'audio/voice.wav')
SR = 48000
sc = json.loads((ROOT / 'design/storyboard.json').read_text())['scenes']
run = lambda *a: subprocess.run(a, check=True, capture_output=True)
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout)
(ROOT / 'audio/lines').mkdir(exist_ok=True)

def phrase(text, i):
    t = text.replace('Vinoth', 'Vinoth')
    t = re.sub(r',\s', ', [[slnc 170]] ', t)           # breathe at commas
    t = re.sub(r':\s', ': [[slnc 220]] ', t)
    t = re.sub(r'([.?!])\s+(?=\S)', r'\1 [[slnc 330]] ', t)   # sentence gaps inside a line
    rate = RATE + (-8 if '?' in text else 0) + (4 if i % 3 == 1 else 0)   # a little rate variation, slower on questions
    return f'[[rate {rate}]] ' + t

# humanise: warmth + presence, gentle compression, de-ess, tiny room, level
CHAIN = ('highpass=f=85,lowpass=f=11000,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.1:g=2,'
         'deesser=i=0.35,acompressor=threshold=-22dB:ratio=2.6:attack=6:release=140:makeup=3,'
         'aecho=0.85:0.9:22|41:0.10|0.06,loudnorm=I=-18:TP=-3:LRA=7')
tl, lines = [], []
for i, s in enumerate(sc):
    aiff = ROOT / f'audio/lines/line_{s["id"]:02d}.aiff'; wav = ROOT / f'audio/lines/line_{s["id"]:02d}.wav'
    run('say', '-v', VOICE, '-o', str(aiff), phrase(s['voiceover'], i))
    run('ffmpeg', '-y', '-i', str(aiff), '-af', 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,areverse,' + CHAIN,
        '-ar', str(SR), '-ac', '1', str(wav))
    aiff.unlink(); lines.append((s['id'], wav, dur(wav), s['voiceover']))

# timeline: line i starts LEAD after the previous line ends; extra air after questions and before the call to action
t = 0.30; GAP = {5: .30, 8: .45, 11: .35}
for sid, wav, d, text in lines:
    tl.append(dict(id=sid, start=round(t, 3), end=round(t + d, 3), text=text, file=str(wav.relative_to(ROOT))))
    t += d + .22 + GAP.get(sid, 0)
total = tl[-1]['end'] + 0.9
inputs = []; flt = []
for k, e in enumerate(tl):
    inputs += ['-i', str(ROOT / e['file'])]; flt.append(f'[{k}]adelay={int(e["start"] * 1000)}:all=1[a{k}]')
flt.append(''.join(f'[a{k}]' for k in range(len(tl))) + f'amix=inputs={len(tl)}:normalize=0,apad=whole_dur={total:.3f}[o]')
run('ffmpeg', '-y', *inputs, '-filter_complex', ';'.join(flt), '-map', '[o]', '-ar', str(SR), '-ac', '1', '-t', f'{total:.3f}', '-c:a', 'pcm_s16le', str(OUT))
(ROOT / 'audio/voice_timeline.json').write_text(json.dumps(dict(voice=VOICE, total=round(total, 3), lines=tl), indent=2))
print(VOICE, 'total %.2f s' % total); [print(e['id'], e['start'], e['end']) for e in tl]
